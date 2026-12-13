#!/usr/bin/env python3
"""조치 판정 리포트 — 조치일 앞뒤 같은 길이 구간의 GSC 클릭·노출을 글별로 비교해 reports/에 남긴다.
  python3 tools/kp_verdict.py --action 2026-12-13 --days 14 --label yakgwa-restore \
      --pages yakgwa-korean-traditional-dessert-revival,korail-strike
  --pages 를 생략하면 사이트 전체와 클릭 상위 20편만 본다.
키·기준일 규격은 tools/gsc_pull.py 와 같다(GSC_SA_JSON, 기준일 = 오늘 − 3일).
뒤 구간이 아직 다 차지 않았으면 찬 날수만큼만 앞뒤를 맞춰 비교하고 그 사실을 적는다.
"""
import argparse, collections, datetime as dt, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gsc_pull as G

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--site", default="https://koreaplug.com/")
    ap.add_argument("--action", required=True, help="조치일 YYYY-MM-DD")
    ap.add_argument("--days", type=int, default=14)
    ap.add_argument("--label", default="action")
    ap.add_argument("--pages", default="")
    ap.add_argument("--out", default="reports")
    a = ap.parse_args()
    act = dt.date.fromisoformat(a.action)
    end = dt.date.today() - dt.timedelta(days=3)
    n = min(a.days, (end - act).days)          # 조치 다음 날부터 센 날수
    if n < 3:
        sys.exit(f"뒤 구간이 {n}일뿐입니다 — 기준일({end})이 조치일+3일을 넘은 뒤에 다시 실행하세요")
    post = (act + dt.timedelta(days=1), act + dt.timedelta(days=n))
    pre = (act - dt.timedelta(days=n), act - dt.timedelta(days=1))
    g = G.GSC(a.site, G.token(G.load_key()), post[1])
    rows = g.query((post[1] - pre[0]).days + 1, ["page", "date"])
    agg = collections.defaultdict(lambda: [0, 0, 0, 0])   # pre clicks, pre impr, post clicks, post impr
    for r in rows:
        page, d = r["keys"]
        if "#" in page:
            continue
        d = dt.date.fromisoformat(d)
        j = 0 if pre[0] <= d <= pre[1] else 2 if post[0] <= d <= post[1] else None
        if j is None:
            continue
        s = page.replace(a.site, "").strip("/") or "(home)"
        agg[s][j] += r["clicks"]; agg[s][j + 1] += r["impressions"]
    def line(name, v):
        ctr = lambda c, i: f"{100 * c / i:.2f}%" if i else "—"
        chg = f"{100 * (v[2] / v[0] - 1):+.0f}%" if v[0] else "—"
        return f"| {name} | {v[0]} → {v[2]} ({chg}) | {v[1]} → {v[3]} | {ctr(v[0], v[1])} → {ctr(v[2], v[3])} |"
    total = [sum(v[k] for v in agg.values()) for k in range(4)]
    watched = [s.strip().strip("/") for s in a.pages.split(",") if s.strip()]
    top = sorted(agg, key=lambda s: -(agg[s][0] + agg[s][2]))[:20]
    rest = [sum(v[k] for s, v in agg.items() if s not in watched) for k in range(4)]
    out = [f"# KoreaPlug 조치 판정 — {a.label}", "",
           f"- 조치일 {act} · 앞 {pre[0]}~{pre[1]} · 뒤 {post[0]}~{post[1]} (각 {n}일, 목표 {a.days}일) · 기준일 {end}",
           f"- 실행일 {dt.date.today()}" + ("" if n == a.days else f" · ⚠️ 뒤 구간이 {n}일만 찼다 — {a.days}일 판정은 {act + dt.timedelta(days=a.days + 3)} 이후"),
           "", "| 대상 | 클릭 | 노출 | CTR |", "|---|---|---|---|", line("사이트 전체", total)]
    if watched:
        out.append(line("조치 대상 제외 나머지(대조)", rest))
        out += ["", "## 조치 대상 글", "", "| 글 | 클릭 | 노출 | CTR |", "|---|---|---|---|"]
        out += [line(s, agg.get(s, [0, 0, 0, 0])) for s in watched]
    out += ["", "## 클릭 상위 20편", "", "| 글 | 클릭 | 노출 | CTR |", "|---|---|---|---|"] + [line(s, agg[s]) for s in top]
    out += ["", "읽는 법: 조치 대상 글의 증감을 '나머지(대조)'의 증감과 나란히 본다. 사이트 전체가 같이 움직였으면 조치 효과가 아니다. 클릭 10 미만인 글은 증감률로 판단하지 않는다.", ""]
    os.makedirs(a.out, exist_ok=True)
    path = os.path.join(a.out, f"KoreaPlug-Verdict-{a.label}-{dt.date.today()}.md")
    open(path, "w", encoding="utf-8").write("\n".join(out))
    print("\n".join(out[:12])); print("→", path)

if __name__ == "__main__":
    main()
