#!/usr/bin/env python3
"""수익 연구소 문서의 '자료 G. 매일 갱신되는 숫자' 표를 만든다 (14번 STEP 2-B).
  python3 blog/tools/revenue_digest.py     # {CR}에서 실행. 마크다운 표 하나를 출력한다
읽기만 한다. 파일이 없거나 모양이 다르면 그 줄에 '자료 없음'을 적고 넘어간다. 숫자를 짐작해 채우지 않는다."""
import datetime as dt, glob, json, os, re, statistics as st

CR = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
P = lambda *a: os.path.join(CR, *a)
J = lambda p: json.load(open(p, encoding="utf-8"))
last = lambda pat: sorted(glob.glob(P(pat)))[-1]
won = lambda n: f"{n:,}원"
ROWS = []

def row(name):
    def deco(f):
        try: now, base = f()
        except Exception as e: now, base = f"자료 없음 ({type(e).__name__})", "-"
        ROWS.append((name, str(now).replace("|", "/").replace("\n", " "), str(base)))
    return deco

def connect(folder):
    c = J(last(f"{folder}/radar/실적_누적_*.json"))
    d = [json.loads(l) for l in open(P(folder, "radar", "실적_일별.jsonl"), encoding="utf-8") if l.strip()]
    end = dt.datetime.strptime(d[-1]["date"], "%Y%m%d")
    wk = [x for x in d if (end - dt.datetime.strptime(x["date"], "%Y%m%d")).days < 7]
    sold = [f"{s['name'][:18]} {s['units']}개 {won(s['revenue'])}" for x in wk for s in x["sales"] if s.get("direct")]
    rev = sum(p.get("revenue") or 0 for p in c["products"])
    return (f"누적 클릭 {c['clicks']} · 주문 {c['orders']} · 수수료 {won(rev)}. 최근 7일 클릭 +{sum(x['clicks'] for x in wk)} · 주문 +{sum(x['orders'] for x in wk)}"
            + (f" · 직접 판매 {', '.join(sold)}" if sold else ""), f"{end:%Y-%m-%d}")

@row("ironeye 쇼핑커넥트")
def _(): return connect("naver_blog")
@row("wishnote_ 쇼핑커넥트")
def _(): return connect("kids_blog")

@row("ironeye 글 조회")
def _():
    f = last("naver_blog/radar/*_perf5d.md"); r = re.findall(r"\| (\d{4}-\d\d-\d\d) \| (.*?) \| (\d+)( \(집계 중\))? \|", open(f, encoding="utf-8").read())
    full = [(d, t, int(n)) for d, t, n, w in r if not w][:10]; top = sorted(((d, t, int(n)) for d, t, n, w in r[:14]), key=lambda x: -x[2])[:3]
    return (f"5일이 다 찬 최근 {len(full)}편 평균 {st.mean(x[2] for x in full):.1f}회. 최근 14편 중 상위: " + ", ".join(f"{t.split('(')[0].strip()} {n}회" for d, t, n in top), os.path.basename(f)[:8])

@row("0and1life 네이버 (30일 누적, 상위 30개 글)")
def _():
    fs = sorted(glob.glob(P("naver-ctr/snapshots/*.json"))); d = J(fs[-1]); day = lambda f: dt.date.fromisoformat(os.path.basename(f)[:10])
    old = [f for f in fs if (day(fs[-1]) - day(f)).days >= 7]; o = J(old[-1]) if old else None
    s = f"클릭 {d['sum']['clicks']:,} · 노출 {d['sum']['impr']:,}"
    if o: s += f" ({day(old[-1])}: 클릭 {o['sum']['clicks']:,} · 노출 {o['sum']['impr']:,})"
    prev = {x["slug"] for x in o["docs"]} if o else set()
    new = [x["slug"] for x in d["docs"] if x["slug"] not in prev]
    return s + ". 상위: " + ", ".join(f"{x['slug']} {x['clicks']}" for x in d["docs"][:8]) + (". 새로 진입: " + ", ".join(new) if o and new else ""), day(fs[-1])

@row("0and1life 네이버 검색어")
def _():
    d = J(last("naver-ctr/snapshots/*.json")); return ", ".join(f"{k['kw']} {k['clicks']}/{k['impr']}" for k in d["keywords"][:12]) + " (클릭/노출)", d["date"]

@row("KoreaPlug 구글")
def _():
    g = J(P("koreaplug-revenue/state.json"))["gsc"]; k = sorted(x for x in g if "impr" in g[x] or "impressions" in g[x])[-1]; v = g[k]
    s = f"28일 클릭 {v['clicks']:,} · 노출 {v.get('impr', v.get('impressions')):,} ({v['range']})"
    if v.get("d7"): s += f". 최근 7일 클릭 {v['d7']['cur']['clicks']} (앞 7일 {v['d7']['prev']['clicks']})"
    return s + ". 상위: " + ", ".join(f"{a} {b}" for a, b in list(v.get("top", {}).items())[:8]), k

@row("KoreaPlug 방문 (GA4 7일)")
def _():
    g = J(P("koreaplug-revenue/state.json"))["ga4"]; k = sorted(g)[-1]; v = g[k]
    return f"구글 검색 {v['google_organic']} · 직접 {v['direct']}(대부분 봇) · 전체 {v['sessions']} ({v['range']})", k

@row("아마존")
def _():
    a = J(P("koreaplug-revenue/state.json"))["amazon"]; s = a.get("sales", {})
    return f"30일 클릭 {s.get('clicks_30d', s.get('clicks'))} · 주문 {s.get('ordered')} · 수익 {s.get('earnings')} · 상품 자리 {a.get('placed_live')}곳", s.get("checked", "-")

@row("인스타 릴스 (0and1life)")
def _():
    m = J(P("instagram/metrics.json")); r = sorted((v["posted"], k, max([x.get("reach") or 0 for x in v["daily"].values()] or [0])) for k, v in m.items() if isinstance(v, dict) and v.get("daily") and v.get("posted") and not k.startswith("_"))[-8:-1]
    b = max(r, key=lambda x: x[2]); return f"최근 7편 도달 중앙값 {st.median(x[2] for x in r):.0f}. 최고 {b[1]} {b[2]}", r[-1][0]

@row("루틴 실행 (어제)")
def _():
    y = (dt.datetime.now(dt.timezone(dt.timedelta(hours=9))) - dt.timedelta(days=1)); c = {}; bad = []
    for l in open(P("control_tower/runs", f"{y:%Y-%m}.jsonl"), encoding="utf-8"):
        try: r = json.loads(l)
        except ValueError: continue
        if r.get("date") == f"{y:%Y-%m-%d}":
            c[r["result"]] = c.get(r["result"], 0) + 1
            if r["result"] in ("실패", "부분"): bad.append(f"{r['routine']}: {r.get('summary', '')[:60]}")
    return " · ".join(f"{k} {n}" for k, n in c.items()) + (". " + " / ".join(bad) if bad else ""), f"{y:%Y-%m-%d}"

now = dt.datetime.now(dt.timezone(dt.timedelta(hours=9)))
print("| 항목 | 값 | 숫자 기준일 |\n| --- | --- | --- |")
print(f"| 이 표를 갱신한 때 | {now:%Y-%m-%d %H:%M} (14번 루틴) | - |")
for r in ROWS: print("| " + " | ".join(r) + " |")
