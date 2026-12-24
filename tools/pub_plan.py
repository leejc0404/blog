#!/usr/bin/env python3
"""실제 블로그 공개 글(RSS)로 현황표를 맞추고 다음 공개일을 계산한다 (9번 ironeye · 12번 wishnote_ 공용).

  pub_plan.py ironeye|wishnote_ [--new N] [--write] [--rss 파일]
사용자는 임시저장된 순서대로 하루 1편씩 공개한다. 그래서
  · 공개 여부·공개일 = RSS (마트 전단 글은 하루 1편 계산에서 뺀다)
  · 남은 글의 순서 = 임시저장된 시각(upload_logs 의 drafted) · 남은 글은 오늘(오늘 이미 공개했으면 내일)부터 하루 1편
  · 새 글 N편의 날짜 = 남은 글 바로 다음 날부터
--write 는 현황표의 상태·공개 예정일·공개 URL 칸만 고친다. RSS를 못 읽으면 아무것도 바꾸지 않고 종료코드 3.
"""
import argparse, datetime as dt, difflib, glob, html, json, os, re, sys, urllib.request

KST = dt.timezone(dt.timedelta(hours=9))
DIRS = {"ironeye": "naver_blog", "wishnote_": "kids_blog"}
WD = "월화수목금토일"


def norm(t):
    return re.sub(r"[\s,.!?·'\"]+", "", html.unescape(re.split(r"\(네이버", t)[0]))


def md(d):
    return f"{d:%m/%d} {WD[d.weekday()]}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("blog", choices=DIRS); ap.add_argument("--new", type=int, default=0)
    ap.add_argument("--write", action="store_true"); ap.add_argument("--rss"); ap.add_argument("--root")
    a = ap.parse_args()
    base = os.path.join(a.root or os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), DIRS[a.blog])
    try:
        if a.rss:
            xml = open(a.rss, encoding="utf-8").read()
        else:
            req = urllib.request.Request(f"https://rss.blog.naver.com/{a.blog}.xml", headers={"User-Agent": "Mozilla/5.0"})
            xml = urllib.request.urlopen(req, timeout=25).read().decode("utf-8")
    except Exception as e:
        print(json.dumps({"error": f"RSS 읽기 실패: {type(e).__name__}"}, ensure_ascii=False)); return 3
    posts = []
    for it in re.findall(r"<item>(.*?)</item>", xml, re.S):
        g = lambda t: re.search(f"<{t}>(.*?)</{t}>", it, re.S)[1].replace("<![CDATA[", "").replace("]]>", "").strip()
        posts.append({"t": g("title"), "n": norm(g("title")), "url": g("link").split("?")[0],
                      "at": dt.datetime.strptime(g("pubDate"), "%a, %d %b %Y %H:%M:%S %z").astimezone(KST)})
    if not posts:
        print(json.dumps({"error": "RSS에 글이 없음"}, ensure_ascii=False)); return 3
    posts.sort(key=lambda p: p["at"])
    review = [p for p in posts if "전단" not in p["t"]]
    today = dt.datetime.now(KST).date()

    path = os.path.join(base, "현황표.md")
    with open(path, encoding="utf-8", newline="") as f:
        lines = f.read().split("\n")
    head = next(i for i, l in enumerate(lines) if l.startswith("| #") and "공개 예정일" in l)
    cols = [c.strip() for c in lines[head].strip().strip("|").split("|")]
    I = {k: cols.index(k) for k in ("분석일", "제목", "상태", "공개 예정일", "공개 URL")}
    rows = []
    for i in range(head + 2, len(lines)):
        if not lines[i].startswith("|"):
            break
        c = [x.strip() for x in lines[i].strip().strip("|").split("|")]
        if len(c) == len(cols) and c[0].isdigit():
            rows.append({"i": i, "c": c, "n": norm(c[I["제목"]]), "day": c[I["분석일"]], "post": None})

    by = {p["n"]: p for p in review}
    for r in rows:
        r["post"] = by.pop(r["n"], None)
    renamed = []   # 공개할 때 제목을 다듬은 글: 최근 글끼리 비슷한 제목으로 맞춘다
    for p in list(by.values()):
        cand = [(difflib.SequenceMatcher(None, p["n"], r["n"]).ratio(), r["i"], r) for r in rows if not r["post"]
                and "임시저장" in r["c"][I["상태"]] and 0 <= (p["at"].date() - dt.date.fromisoformat(r["day"])).days <= 21]
        if cand and max(cand)[0] >= 0.55:
            r = max(cand)[2]; r["post"] = p; renamed.append([r["c"][I["제목"]][:30], p["t"][:30], p["at"].date().isoformat()]); by.pop(p["n"])

    drafted, folder = {}, {}
    for lg in sorted(glob.glob(os.path.join(base, "upload_logs", "20*.log"))):
        for l in open(lg, encoding="utf-8", errors="replace"):
            m = re.match(r"\[(.*?)\] /result (\S+): drafted", l)
            if m:
                drafted[re.sub(r"_\d{4}(_[A-Za-z0-9]+)*$", "", m[2])] = m[1]
    for p in glob.glob(os.path.join(base, "out", "*", "제목.txt")):
        t = open(p, encoding="utf-8-sig").read().strip().split("\n")[0]
        folder[norm(t)] = os.path.basename(os.path.dirname(p))
    last = max((r for r in rows if r["post"]), key=lambda r: r["post"]["at"], default=None)
    left = [r for r in rows if not r["post"] and re.match(r"임시저장|큐 대기", r["c"][I["상태"]])]
    stock = [r for r in left if not last or r["day"] >= last["day"]]
    recent = (today - dt.timedelta(days=21)).isoformat()
    missed = [r["c"][I["제목"]] for r in left if r not in stock and r["day"] >= recent]
    stock.sort(key=lambda r: (r["day"], drafted.get(folder.get(r["n"], ""), "9"), r["i"]))
    d = today + dt.timedelta(days=1 if any(p["at"].date() == today for p in review) else 0)
    first = d
    plan = []
    for r in stock:
        plan.append((r, d)); d += dt.timedelta(days=1)

    changed = 0
    def put(r, vals):
        nonlocal changed
        c = list(r["c"])
        for k, v in vals.items():
            c[I[k]] = v
        if c != r["c"]:
            changed += 1
            cr = "\r" if lines[r["i"]].endswith("\r") else ""
            lines[r["i"]] = "| " + " | ".join(c) + " |" + cr
    for r in rows:
        if r["post"]:
            st, at = r["c"][I["상태"]], r["post"]["at"]
            v = {"공개 예정일": md(at.date())}
            if not st.startswith("공개"):
                v["상태"] = f"공개({at:%m/%d}) · {st}"
            if not r["c"][I["공개 URL"]]:
                v["공개 URL"] = r["post"]["url"]
            put(r, v)
    for r, day in plan:
        put(r, {"공개 예정일": md(day)})
    if a.write and changed:
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write("\n".join(lines))
    new = [d + dt.timedelta(days=k) for k in range(a.new)]
    print(json.dumps({
        "blog": a.blog, "today": md(today), "today_published": first > today,
        "last_published": [md(review[-1]["at"].date()), review[-1]["t"]] if review else None,
        "stock": [{"title": r["c"][I["제목"]], "folder": folder.get(r["n"]), "publish": md(x)} for r, x in plan],
        "next_free": md(d), "new_dates": [md(x) for x in new], "new_mmdd": [f"{x:%m%d}" for x in new],
        "missed": missed, "renamed": [x[:2] for x in renamed if x[2] >= recent], "rows_changed": changed, "written": bool(a.write and changed)}, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
