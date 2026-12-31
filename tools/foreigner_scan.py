#!/usr/bin/env python3
"""외국인 검색 스캔 (KoreaPlug 지침서 0-12). 실제 검색 데이터에서 '지금 새로 묻는 것'을 먼저 뽑고, 공식 공지에서 '지금 바뀐 것'을 붙인다.
  python3 tools/foreigner_scan.py                      # 전부 (검색 → 방문 → 감시 → 공지 → 급상승)
  python3 tools/foreigner_scan.py --only 검색 감시      # 일부만
  python3 tools/foreigner_scan.py --days 3             # 최근 며칠을 볼지 (기본 3)
  python3 tools/foreigner_scan.py --ask "gyeongbokgung palace" "korea arrival card"   # 영어 자동완성: 외국인이 그 이름 뒤에 치는 말
키: gsc_pull.py와 같은 GSC_SA_JSON 또는 GSC_SA_JSON_PATH. 키가 없으면 [검색]·[방문]만 건너뛴다.
gsc_pull.py는 확정 데이터(3일 전까지)의 28·90일 합계이고, 이 도구는 아직 확정되지 않은 최근 며칠까지 읽어 평소와 견준다.
한 곳이 안 열리면 '실패'로 적고 다음으로 간다. 여기서 탈락시키지 않는다. 고르는 판정은 지침서 0-12~0-14가 SSOT."""
import argparse, collections, datetime as dt, html, json, os, re, subprocess, sys, time, urllib.parse as up

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
KST = dt.timezone(dt.timedelta(hours=9))
SITE = "https://koreaplug.com/"
GA4 = "535142552"
PARTS = ["검색", "방문", "감시", "공지", "급상승"]

# 막혔다는 검색 — 가장 먼저 본다. 공식 서비스가 멈췄거나 규칙이 바뀐 날 여기부터 뜬다
STUCK = re.compile(r"not working|\bdown\b|maintenance|error|declined|rejected|refus|unavailable|can'?t |cannot|closed|cancel+ed|suspend|delay|strike|sold out|fail|wartung|funktioniert nicht|no funciona|ne marche pas", re.I)
ASK = re.compile(r"^(is|are|can|do|does|did|how|where|when|what time|which|who|why|should|will|need)\b|\?|\b(open|hours|time|tickets?|price|cost|reservation|booking|allowed|legal)\b", re.I)
DEFINE = re.compile(r"\b(meaning|means|definition|what is|what does|in korean)\b", re.I)

# 감시표 (지침서 0-12 ③) — 공식 화면과 그 사실에 기대는 우리 글. 글이 늘면 이 표에 줄을 더한다
WATCH = [
    ("전자입국신고서", "https://www.e-arrivalcard.go.kr/", ["korea-e-arrival-card-not-working", "korea-e-arrival-card-family", "korea-arrival-card-transit"]),
    ("K-ETA 면제", "https://www.mofa.go.kr/ca-en/brd/m_5231/view.do?seq=761822", ["korea-tourist-visa", "korea-e-arrival-card-not-working"]),
    ("Q-CODE 검역", "https://travelhealth.kdca.go.kr/travel/cd/qcoInfo.do", ["korea-q-code-countries"]),
    ("궁·왕릉 예매", "https://ticket.khs.go.kr/", ["chuseok-palace-hours", "gyeongbokgung-night-tour"]),
    ("코레일", "https://www.korail.com/", ["ktx-korea-booking-foreign-card", "korail-strike"]),
]
ALARM = re.compile(r"점검|중단|장애|변경|개편|종료|시행|임시|휴관|휴궁|maintenance|suspend|unavailable|outage|temporar|will be (?:closed|changed)|no longer|effective|extended|until", re.I)
# 공지 제목: 외국인이 닿는 곳(PLACE)에서 달라지는 일(MOVE)만 별표를 단다
PLACE = re.compile(r"외국인|관광|방한|입국|출국|비자|무비자|K-?ETA|전자여행허가|신고서|세관|면세|환급|공항|항공|철도|KTX|지하철|버스|택시|교통|결제|카드|궁|왕릉|박물관|미술관|한복|축제|숙박|호텔|시장|한강|공원|전자담배|담배|음주|약국|병원|지도", re.I)
MOVE = re.compile(r"부터|시행|변경|개편|도입|확대|연장|폐지|중단|재개|신설|인상|인하|무료|예약|예매|통제|휴관|휴궁|개방|개장|개통|허용|금지|의무|단속|첫|새해|내년|달라")
OUT = re.compile(r"업무협약|시상|유공|간담회|토론회|포럼|채용|입찰|위원|공모|수출|농가|축산|인사 ?발령|직원|상황보고")


def curl(u, timeout=20):
    r = subprocess.run(["curl", "-sL", "--compressed", "--max-time", str(timeout), "-A", "Mozilla/5.0",
                        "-w", "\n%{url_effective}\n%{http_code}", u], capture_output=True).stdout
    body, final, code = (r.rsplit(b"\n", 2) + [b"", b""])[:3]
    for enc in ("utf-8", "cp949"):
        try:
            return code.decode(), final.decode("utf-8", "ignore"), body.decode(enc)
        except UnicodeDecodeError:
            pass
    return code.decode(), final.decode("utf-8", "ignore"), body.decode("utf-8", "ignore")


def lines(h):
    """화면의 글을 문단 단위로. 태그 · 스크립트는 버린다."""
    h = re.sub(r"<(script|style|noscript)\b.*?</\1>|<!--.*?-->", " ", h, flags=re.S | re.I)
    h = re.sub(r"</?(?:p|div|li|tr|td|th|br|h\d|dt|dd|option|section|ul|table)\b[^>]*>", "\n", h, flags=re.I)
    out = (re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", x))).strip() for x in h.split("\n"))
    return list(dict.fromkeys(x for x in out if x))


def token(scope):
    import jwt, requests
    from gsc_pull import load_key
    key, now = load_key(), int(time.time())
    a = jwt.encode({"iss": key["client_email"], "scope": scope, "aud": key["token_uri"], "iat": now, "exp": now + 3600},
                   key["private_key"], algorithm="RS256")
    r = requests.post(key["token_uri"], data={"grant_type": "urn:ietf:params:oauth:grant-type:jwt-bearer", "assertion": a}, timeout=30)
    r.raise_for_status()
    return r.json()["access_token"]


def post(url, tok, body):
    import requests
    r = requests.post(url, headers={"Authorization": "Bearer " + tok}, json=body, timeout=60)
    if r.status_code != 200:
        raise RuntimeError(f"HTTP {r.status_code}: {r.text[:200]}")
    return r.json()


# ── [검색] 서치콘솔 ─────────────────────────────────────────────
def gsc(tok, start, end, dims, country=None):
    url = "https://www.googleapis.com/webmasters/v3/sites/" + up.quote(SITE, safe="") + "/searchAnalytics/query"
    rows, at = [], 0
    while True:
        body = {"startDate": str(start), "endDate": str(end), "dimensions": dims, "rowLimit": 25000, "startRow": at, "dataState": "all"}
        if country:
            body["dimensionFilterGroups"] = [{"filters": [{"dimension": "country", "operator": "equals", "expression": country}]}]
        got = post(url, tok, body).get("rows", [])
        rows += got
        if len(got) < 25000:
            return rows
        at += 25000


def table(rows):
    return {tuple(r["keys"]): (r["clicks"], r["impressions"], r["position"]) for r in rows}


def mark(q):
    return "🔴막힘" if STUCK.search(q) else "❓질문" if ASK.search(q) and not DEFINE.search(q) else "  "


def rising(now, base, days, base_days, min_click, min_imp, times=2.0):
    """평소(하루 평균 × 같은 일수)보다 times배 이상 는 것. (배수, 키, 지금 클릭, 평소 클릭, 지금 노출, 평소 노출)"""
    out = []
    for k, (c, i, _) in now.items():
        bc, bi, _ = base.get(k, (0, 0, 0))
        ec, ei = bc * days / base_days, bi * days / base_days
        up_c = c >= min_click and c >= times * max(ec, 0.5)
        up_i = i >= min_imp and i >= times * max(ei, 1)
        if up_c or up_i:
            out.append((max(c / max(ec, 0.5), i / max(ei, 1)), k, c, ec, i, ei))
    return sorted(out, key=lambda r: (-(r[2] - r[3]), -(r[4] - r[5])))


def search(days):
    tok = token("https://www.googleapis.com/auth/webmasters.readonly")
    today = dt.datetime.now(KST).date()
    daily = sorted((r["keys"][0], r["clicks"], r["impressions"]) for r in gsc(tok, today - dt.timedelta(days=12), today, ["date"]))
    if not daily:
        raise RuntimeError("최근 12일 데이터가 비어 있음")
    end = dt.date.fromisoformat(daily[-1][0])               # 구글이 가진 가장 최근 날(집계 중일 수 있다)
    start = end - dt.timedelta(days=days - 1)
    b_end = start - dt.timedelta(days=1)
    b28, b90 = b_end - dt.timedelta(days=27), b_end - dt.timedelta(days=89)
    print(f"기간: 최근 {start}~{end} (마지막 날은 집계 중일 수 있음) ↔ 평소 {b28}~{b_end} 하루 평균")
    print("날짜별 클릭/노출: " + " · ".join(f"{d[5:]} {c}/{i}" for d, c, i in daily[-7:]))

    for name, country in (("한국에서 검색", "kor"), ("전체 나라", None)):
        n_page = table(gsc(tok, start, end, ["page"], country))
        b_page = table(gsc(tok, b28, b_end, ["page"], country))
        n_qp = table(gsc(tok, start, end, ["query", "page"], country))
        b_q = table(gsc(tok, b28, b_end, ["query"], country))
        old_q = {k[0] for k in table(gsc(tok, b90, b_end, ["query"], country))}
        n_q, where = {}, {}
        for (q, p), (c, i, pos) in sorted(n_qp.items(), key=lambda x: -x[1][1]):
            pc, pi, pp = n_q.get((q,), (0, 0, pos))
            n_q[(q,)] = (pc + c, pi + i, min(pp, pos))
            where.setdefault(q, p)
        slug = lambda p: p.replace(SITE, "/")
        by_page = collections.defaultdict(list)
        for (q, p), (c, i, pos) in n_qp.items():
            by_page[p].append((c, i, q, pos))

        print(f"\n## [검색 · {name}] ① 갑자기 오른 우리 글 (평소의 2배 이상)")
        up_pages = rising(n_page, b_page, days, 28, 3, 60)[:12]
        for x, (p,), c, ec, i, ei in up_pages:
            print(f"- {slug(p)} 클릭 {c:.0f}(평소 {ec:.1f}) 노출 {i:.0f}(평소 {ei:.0f})")
            for qc, qi, q, pos in sorted(by_page[p], key=lambda r: (not STUCK.search(r[2]), -r[0], -r[1]))[:6]:
                print(f"    {mark(q)} {'🆕' if q not in old_q else '  '} {q} | 클릭 {qc:.0f} 노출 {qi:.0f} {pos:.0f}위")
        if not up_pages:
            print("- 없음")

        print(f"\n## [검색 · {name}] ② 막혔다는 검색 (한 번만 떠도 적는다)")
        stuck = [(c, i, q, pos) for (q,), (c, i, pos) in n_q.items() if STUCK.search(q)]
        for c, i, q, pos in sorted(stuck, reverse=True)[:20]:
            print(f"- {'🆕 ' if q not in old_q else ''}{q} | 클릭 {c:.0f} 노출 {i:.0f} {pos:.0f}위 → {slug(where[q])}")
        if not stuck:
            print("- 없음")

        print(f"\n## [검색 · {name}] ③ 90일 동안 없다가 처음 보인 검색")
        fresh = [(c, i, q, pos) for (q,), (c, i, pos) in n_q.items() if q not in old_q and not STUCK.search(q)]
        fresh.sort(key=lambda r: (not ASK.search(r[2]) or bool(DEFINE.search(r[2])), -r[0], -r[1]))
        for c, i, q, pos in fresh[:30]:
            print(f"- {mark(q)} {q} | 클릭 {c:.0f} 노출 {i:.0f} {pos:.0f}위 → {slug(where[q])}")
        print(f"  (처음 보인 검색 모두 {len(fresh)}개)")

        print(f"\n## [검색 · {name}] ④ 원래 있었는데 갑자기 는 검색 (평소의 3배 이상)")
        ups = [r for r in rising(n_q, b_q, days, 28, 2, 10, 3.0) if r[1][0] in old_q][:20]
        for x, (q,), c, ec, i, ei in ups:
            print(f"- {mark(q)} {q} | 클릭 {c:.0f}(평소 {ec:.1f}) 노출 {i:.0f}(평소 {ei:.0f}) → {slug(where[q])}")
        if not ups:
            print("- 없음")
    return f"{start}~{end}"


# ── [방문] GA4 — 검색으로 들어온 방문만(직접 방문은 봇이 섞인다. 지침서 0-9) ──────
def ga4(tok, start, end, dims, metrics, flt=None, limit=250):
    body = {"dateRanges": [{"startDate": str(start), "endDate": str(end)}], "dimensions": [{"name": d} for d in dims],
            "metrics": [{"name": m} for m in metrics], "limit": limit, "orderBys": [{"metric": {"metricName": metrics[0]}, "desc": True}]}
    if flt:
        exprs = [{"filter": {"fieldName": k, "stringFilter": {"value": v}}} for k, v in flt.items()]
        body["dimensionFilter"] = {"andGroup": {"expressions": exprs}}
    j = post(f"https://analyticsdata.googleapis.com/v1beta/properties/{GA4}:runReport", tok, body)
    return [([d["value"] for d in r["dimensionValues"]], [float(m["value"]) for m in r["metricValues"]]) for r in j.get("rows", [])]


def visits(days):
    tok = token("https://www.googleapis.com/auth/analytics.readonly")
    end = dt.datetime.now(KST).date() - dt.timedelta(days=1)
    start, b_end = end - dt.timedelta(days=days - 1), end - dt.timedelta(days=days)
    b_start = b_end - dt.timedelta(days=27)
    seo = {"sessionDefaultChannelGroup": "Organic Search"}
    met = ["sessions", "averageSessionDuration"]
    now = ga4(tok, start, end, ["landingPage"], met, seo)
    base = {k[0]: v for k, v in ga4(tok, b_start, b_end, ["landingPage"], met, seo, 1000)}
    print(f"기간: 최근 {start}~{end} ↔ 평소 {b_start}~{b_end} 하루 평균 · 구글 등 검색으로 들어온 방문만")
    print("## [방문] ① 검색으로 들어온 첫 화면")
    for (p,), (s, sec) in now[:15]:
        e = base.get(p, [0, 0])[0] * days / 28
        print(f"- {'▲ ' if s >= 3 and s >= 2 * max(e, 0.5) else ''}{p} 방문 {s:.0f}(평소 {e:.1f}) · 머문 시간 {sec:.0f}초{' · 답을 못 찾고 나갔을 수 있음' if s >= 5 and sec < 25 else ''}")
    print("## [방문] ② 나라별 첫 화면 (한국은 지금 여기 있는 사람, 다른 나라는 올 사람)")
    by = collections.defaultdict(list)
    for (co, p), (s, _) in ga4(tok, start, end, ["country", "landingPage"], met, seo, 500):
        by[co].append((s, p))
    for co, l in sorted(by.items(), key=lambda x: -sum(s for s, _ in x[1]))[:8]:
        print(f"- {co} {sum(s for s, _ in l):.0f}: " + " · ".join(f"{p}({s:.0f})" for s, p in l[:4]))
    print("## [방문] ③ 우리 사이트 안에서 검색한 말 (최근 28일)")
    inner = ga4(tok, end - dt.timedelta(days=27), end, ["searchTerm"], ["eventCount"], {"eventName": "view_search_results"}, 30)
    inner = [(k[0], v[0]) for k, v in inner if k[0] not in ("", "(not set)")]
    print("- " + (" · ".join(f"{k}({v:.0f})" for k, v in inner) if inner else "없음 (사이트 안 검색이 수집되지 않거나 0건)"))
    return f"{start}~{end}"


# ── [감시] 공식 화면 ↔ 우리 글 ────────────────────────────────────
def watch(_):
    fails = 0
    for name, url, slugs in WATCH:
        code, final, page = curl(url)
        txt, via = lines(page), ""
        if len(" ".join(txt)) < 300:                        # 화면이 스크립트로만 그려지는 곳은 리더로 한 번 더
            c2, _, p2 = curl("https://r.jina.ai/" + url, 40)
            if c2 == "200" and len(p2) > 300:
                txt, via = lines(p2), " · 리더로 읽음"
        hit = [x[:220] for x in txt if ALARM.search(x) and len(x) > 12][:6]
        read = len(" ".join(txt)) >= 300
        fails += not read
        moved = " · ⚠️ 주소가 옮겨짐 → " + final if up.urlparse(final).netloc not in ("", up.urlparse(url).netloc) else ""
        print(f"### {name} HTTP {code}{via}{moved}" + ("" if read else " · 글을 못 읽음: 직접 열어 확인"))
        for x in hit:
            print("  공식 | " + x)
        for s in slugs:
            c, _, b = curl(f"{SITE}wp-json/wp/v2/posts?slug={s}&_fields=slug,modified,content")
            try:
                d = json.loads(b)[0]
            except (ValueError, IndexError, KeyError, TypeError):
                print(f"  우리 글 | {s} 못 읽음(HTTP {c})")
                continue
            own = [x[:200] for x in lines(d["content"]["rendered"]) if re.search(r"20\d\d|maintenance|status page|until|through|paper|exempt|mandatory|expired|no longer", x, re.I) and len(x) > 25][:5]
            print(f"  우리 글 | {s} · 마지막 수정 {d['modified'][:10]}")
            for x in own:
                print("      · " + x)
        time.sleep(0.4)
    print("※ 공식 줄과 우리 글 줄이 서로 다르면 지침서 0-12 ③ 사실 교정. 같은 말이면 아무 일도 하지 않는다")
    if fails == len(WATCH):
        raise RuntimeError("공식 화면을 한 곳도 못 읽음")
    return f"{len(WATCH) - fails}/{len(WATCH)}곳 읽음"


# ── [공지] 공공 발표 · 장소 공지 ───────────────────────────────────
def date_of(t):
    m = re.search(r"(20\d\d)[.\-/] ?(\d{1,2})[.\-/] ?(\d{1,2})", t)
    try:
        return dt.date(*map(int, m.groups())) if m else None
    except ValueError:
        return None


def flat(h):
    return " ".join(lines(h))


def listing(page, base, pat=None):
    """목록 한 쪽을 (날짜, 제목, 주소)로. pat이 있으면 그 링크를, 없으면 tr·li 줄을 단위로 읽는다."""
    if pat:
        ms = list(re.finditer(r"<a\b[^>]*?href=[\"']([^\"']*?" + pat + r"[^\"']*)[\"'][^>]*>(.*?)</a>", page, re.S | re.I))
        for i, m in enumerate(ms):
            stop = ms[i + 1].start() if i + 1 < len(ms) else m.end() + 1500
            strong = re.search(r"<strong[^>]*>(.*?)</strong>", m[2], re.S)
            yield date_of(flat(page[m.start():stop])), flat(strong[1] if strong else m[2]), up.urljoin(base, html.unescape(m[1]))
        return
    for b in re.findall(r"<tr\b.*?</tr>|<li\b.*?</li>", page, re.S | re.I):
        cells = [x for x in lines(b) if x]
        day = next((d for d in map(date_of, cells) if d), None)
        cells = [x for x in cells if not date_of(x)]
        if day and cells:
            m = re.search(r"href=[\"']([^\"'#]+)[\"']", b)
            yield day, max(cells, key=len), up.urljoin(base, html.unescape(m[1])) if m and not m[1].startswith("javascript") else base


def notices(days):
    today = dt.datetime.now(KST).date()
    since = today - dt.timedelta(days=max(days, 3))
    k = "https://www.korea.kr/briefing/pressReleaseList.do"
    src = [("정책브리핑", f"{k}?pageIndex={p}&" + up.urlencode({"startDate": since, "endDate": today, "srchWord": w, "period": ""}), r"pressReleaseView\.do\?newsId=\d+")
           for w in ("외국인", "관광", "입국", "공항", "궁", "철도") for p in (1, 2)]
    src += [("궁능유적본부", "https://royal.khs.go.kr/ROYAL/contents/R403000000.do", None),
            ("인천공항", "https://www.airport.kr/co_ko/664/subview.do", None)]
    src += [("서울시", f"https://www.seoul.go.kr/news/news_report.do?curPage={p}&bbsNo=158", None) for p in (1, 2, 3, 4)]
    rows, log = {}, collections.defaultdict(lambda: [[], 0])
    for name, url, pat in src:
        code, _, page = curl(url)
        log[name][0].append(code)
        for day, title, link in listing(page, url, pat):
            title = re.sub(r"\s*(파일있음|새글)\s*$", "", title)
            if not day or len(title) < 8:
                continue
            log[name][1] += 1
            if day >= since and not OUT.search(title):
                rows.setdefault(re.sub(r"\W+", "", title)[:40], (bool(PLACE.search(title)) + bool(MOVE.search(title)), day, name, title, link))
        time.sleep(0.4)
    print(f"기간: {since}~{today} · ★ = 외국인이 닿는 곳에서 무언가 달라진다는 제목")
    for s, day, name, title, link in sorted(rows.values(), key=lambda r: (-r[0], -r[1].toordinal()))[:45]:
        if s:
            print(f"{'★' if s == 2 else ' '} {day} [{name}] {title[:110]} | {link}")
    for n, (codes, cnt) in log.items():
        print(f"  {n}: HTTP {'/'.join(dict.fromkeys(codes))} · 날짜 있는 줄 {cnt}" + ("" if cnt else " · 실패로 본다: 직접 열어 확인"))
    bad = [n for n, (_, cnt) in log.items() if not cnt]
    if len(bad) == len(log):
        raise RuntimeError("공지 목록을 한 곳도 못 읽음")
    return "못 읽은 곳 " + "·".join(bad) if bad else None


# ── [급상승] 구글 트렌드 (한국) ────────────────────────────────────
def trends(_):
    code, _, t = curl("https://trends.google.com/trending/rss?geo=KR")
    items = re.findall(r"<item>(.*?)</item>", t, re.S)
    if not items:
        raise RuntimeError("HTTP " + code + " · 항목 0")
    print("한국 안의 급상승 검색 (한국인 검색이 대부분이다. 외국인의 할 일로 바뀌는 것만 쓴다)")
    for it in items[:25]:
        g = lambda tag: [html.unescape(x) for x in re.findall(rf"<{tag}>(.*?)</{tag}>", it, re.S)]
        print(f"- {(g('title') or ['?'])[0]} | {(g('ht:approx_traffic') or [''])[0]} | {' / '.join(g('ht:news_item_title')[:2])[:160]}")


# ── --ask 영어 자동완성 ───────────────────────────────────────────
def ask(names):
    for n in names:
        seen = {}
        for q in (n, n + " ", "is " + n, "can you " + n, "how to " + n, n + " closed", n + " not working", n + " foreigner", n + " " + str(dt.date.today().year + (dt.date.today().month == 12))):
            code, _, b = curl("https://suggestqueries.google.com/complete/search?client=firefox&hl=en&q=" + up.quote(q), 15)
            try:
                for x in json.loads(b)[1]:
                    seen.setdefault(x, q)
            except (ValueError, IndexError):
                seen.setdefault(f"(조회 실패 HTTP {code}: {q})", q)
            time.sleep(0.3)
        real = [x for x in seen if not x.startswith("(조회")]
        print(f"\n### {n} → 실제로 치는 말 {len(real)}개" + ("" if len(real) == len(seen) else f" · 조회 실패 {len(seen) - len(real)}"))
        for x in sorted(real, key=lambda x: (not STUCK.search(x), not ASK.search(x), x)):
            print(f"  {mark(x)} {x}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", nargs="+", choices=PARTS, default=PARTS)
    ap.add_argument("--days", type=int, default=3)
    ap.add_argument("--ask", nargs="+")
    a = ap.parse_args()
    if a.ask:
        return ask(a.ask)
    state = []
    for name, fn in zip(PARTS, (search, visits, watch, notices, trends)):
        if name not in a.only:
            continue
        print(f"\n# [{name}]")
        try:
            note = fn(a.days)
            state.append(f"{name} 정상" + (f"({note})" if note else ""))
        except SystemExit as e:                               # load_key가 키 없음을 이렇게 알린다
            state.append(f"{name} 실패({e})")
        except Exception as e:
            state.append(f"{name} 실패({type(e).__name__}: {str(e)[:140]})")
        print("→ " + state[-1])
    print("\n# 요약\n" + "\n".join("- " + s for s in state))


if __name__ == "__main__":
    main()
