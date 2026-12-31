#!/usr/bin/env python3
"""신청형 혜택 스캔 (가이드 0-16 ①). 공공 발표와 기업 공지에서 '신청·변경하지 않으면 잃는 것'을 추린다.
  python3 tools/benefit_scan.py            # 최근 3일
  python3 tools/benefit_scan.py --days 7   # 최근 7일
  python3 tools/benefit_scan.py --doc "보도자료 주소"   # 정책브리핑 첨부 전문을 읽고 붙임 그림을 /tmp/benefit_doc 에 저장
출력은 [공공] 점수순 후보 → [기업] 회사 공지 → [기업·기사 제목] 순이다. 고르는 판정(네 질문·수요·빈자리)은 가이드 0-16이 SSOT. 여기서 탈락시키지 않는다.
한 곳이 안 열리면 '실패'로 적고 다음으로 간다. 로그인·키가 필요 없다."""
import sys, re, io, os, html, time, zipfile, subprocess, datetime as dt, urllib.parse as up

KST = dt.timezone(dt.timedelta(hours=9))
APPLY = re.compile(r"신청|접수|모집|응모")
GIVE = re.compile(r"환급|지원금|지원비|감면|할인|수당|급여|바우처|무료|이용권|장려금|적립|혜택|연금|보상|생활비|주거비|돌려")
LOSE = re.compile(r"소급|선착순|예산 ?소진|소진 ?시|이내에? ?신청|기한 ?내|까지 ?(?:신청|접수)|사전 ?신청|마감|신청(?:한|일이 속한) ?(?:달|월)부터")
# 네 질문 ①(신청해야만 받나)이 글에 그대로 적힌 것 — 제목에 '신청'이 없어도 잡는다
SELF = re.compile(r"직접 ?신청|본인이? ?신청|신청해야|신청하지 ?않|신청(?:하면|해) .{0,20}(?:가입|받|지원|환급)|신청 ?기한|지난 ?기간")
WHO = re.compile(r"청년|신혼|부부|혼인|임산부|임신|출산|부모|육아|직장인|근로자|노동자|재직자|프리랜서|자영업|제대군인|세입자|임차|무주택|가구|시민|도민|전 국민|1인")
SOON = re.compile(r"(?:내년|새해|\d{1,2}월) ?\d{0,2}일?부터|\d{1,2}\. ?\d{1,2}\.? ?\([월화수목금토일]\)|\d{1,2}일부터")
OUT = re.compile(r"참여 ?기업|기업을? 모집|공모|위원 모집|업무협약|시상|유공|성과|간담회|토론회|설명회|포럼|개최|축산|농가|농업인|어업|수출|R&D|사후동정|상황보고|인사 단행")
# 기업 공지: 끊기거나 줄거나 돌려받는 일(CHANGE)이 돈·계정·이용(ASSET)에 닿는 제목만 남긴다
CHANGE = re.compile(r"종료|중단|변경|축소|만료|소멸|전환|폐지|해지|재발급|보상|환급|환불|무상")
ASSET = re.compile(r"자동이체|출금|포인트|마일리지|캐시백|적립|혜택|할인|쿠폰|잔액|충전|요금제|멤버십|구독|이용권|카드|계좌|회선|서비스|앱\b|리콜|수리|위약금|반품")
NOISE = re.compile(r"점검|일시 ?중단|약관|처리방침|위치기반|위치정보|개인정보|시스템|사칭|법인|채용|당첨|오픈 안내")
FIRMS = re.compile(r"토스|카카오|네이버|쿠팡|배민|배달의민족|요기요|SKT|SK텔레콤|KT|LG유플러스|U\+|알뜰폰|카드|은행|증권|페이|항공|멤버십|마일리지|구독|OTT|넷플릭스|티빙|웨이브|무신사|스타벅스|올리브영|컬리|11번가|G마켓|코웨이|렌탈|삼성전자|LG전자|현대차|기아|애플|구글")
KOREA_WORDS = ["신청", "접수", "환급", "감면", "소급", "선착순"]


def raw(u):
    return subprocess.run(["curl", "-sL", "--compressed", "--max-time", "20", "-A", "Mozilla/5.0", "-w", "\n%{http_code}", u],
                          capture_output=True).stdout


def get(u):
    r = raw(u)
    code, body = r[-3:].decode("ascii", "ignore"), r[:-4]
    for enc in ("utf-8", "cp949"):
        try:
            return code, body.decode(enc)
        except UnicodeDecodeError:
            pass
    return code, body.decode("utf-8", "ignore")


def text(h):
    h = re.sub(r"<(script|style)\b.*?</\1>|<!--.*?-->", " ", h, flags=re.S | re.I)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", h))).strip()


def hwpx(blob, save=None):
    """한글 문서(hwpx = zip)에서 글을 읽는다. save를 주면 붙임 그림도 저장한다."""
    z, out = zipfile.ZipFile(io.BytesIO(blob)), []
    for n in sorted(x for x in z.namelist() if re.search(r"Contents/section\d+\.xml$", x)):
        for para in re.split(r"</hp:p>", z.read(n).decode("utf-8", "ignore")):
            line = html.unescape(re.sub(r"<[^>]+>", "", "".join(re.findall(r"<hp:t\b[^>]*>(.*?)</hp:t>", para, re.S)))).strip()
            if line:
                out.append(line)
    pics = []
    if save:
        os.makedirs(save, exist_ok=True)
        for n in z.namelist():
            if re.search(r"BinData/.+\.(?:png|jpe?g|bmp|gif)$", n, re.I) and z.getinfo(n).file_size > 40000:
                pics.append(os.path.join(save, os.path.basename(n)))
                open(pics[-1], "wb").write(z.read(n))
    return "\n".join(out), pics


def attached(url, save=None):
    """정책브리핑 상세에는 본문이 없고 첨부만 있다. hwpx 첨부의 전문을 돌려준다. 못 읽으면 빈 글."""
    m = re.search(r'href="(/common/download\.do\?fileId=\d+[^"]*)"[^>]*>(?:(?!</a>).)*?\.hwpx', get(url)[1], re.S | re.I)
    try:
        return hwpx(raw(up.urljoin(url, html.unescape(m[1])))[:-4], save) if m else ("", [])
    except (zipfile.BadZipFile, KeyError):
        return "", []


def date_of(t):
    m = re.search(r"(20\d\d)[.\-/] ?(\d{1,2})[.\-/] ?(\d{1,2})", t)
    try:
        return dt.date(*map(int, m.groups())) if m else None
    except ValueError:
        return None


def links(page, pat, base):
    """pat에 맞는 링크마다 (주소, 제목, 그 링크부터 다음 링크 앞까지의 글)."""
    ms = list(re.finditer(r"<a\b[^>]*?href=[\"']([^\"']*?" + pat + r"[^\"']*)[\"'][^>]*>(.*?)</a>", page, re.S | re.I))
    for i, m in enumerate(ms):
        end = ms[i + 1].start() if i + 1 < len(ms) else m.end() + 1500
        strong = re.search(r"<strong[^>]*>(.*?)</strong>", m[2], re.S)
        yield up.urljoin(base, html.unescape(m[1])), text(strong[1] if strong else m[2]), text(page[m.start():end])


def add(rows, src, url, title, body, day):
    title = re.sub(r"\s*파일있음\s*$", "", title)
    if len(title) >= 8:
        rows.setdefault(re.sub(r"\W+", "", re.sub(r"^\([^)]*\)", "", title))[:40],
                        {"src": src, "url": url, "title": title, "body": body, "day": day})


def paged(rows, src, pages, pat, base, since):
    """목록을 앞에서부터 읽다가 기간을 벗어나거나 같은 쪽이 되풀이되면 멈춘다."""
    seen, codes, n = set(), [], 0
    for u in pages:
        code, page = get(u)
        codes.append(code)
        fresh, old = 0, 0
        for url, title, body in links(page, pat, base):
            if url in seen:
                continue
            seen.add(url)
            day = date_of(body)
            if day and day < since:
                old += 1
                continue
            if day:
                fresh += 1
                add(rows, src, url, title, body, day)
        n += fresh
        time.sleep(0.4)
        if not fresh:
            break
    return codes, n


def seoul(rows, since, last=8):
    """서울시 보도자료 — 목록에 상세 링크가 없을 수 있어 표의 행 단위로 읽는다."""
    codes, n = [], 0
    for p in range(1, last + 1):
        code, page = get(f"https://www.seoul.go.kr/news/news_report.do?curPage={p}&bbsNo=158")
        codes.append(code)
        fresh = 0
        for tr in re.findall(r"<tr\b.*?</tr>", page, re.S | re.I):
            day = date_of(text(tr))
            cells = [text(c) for c in re.findall(r"<td\b.*?</td>", tr, re.S | re.I)]
            if not day or day < since or not cells:
                continue
            fresh += 1
            m = re.search(r"nttNo\D{0,4}(\d{5,7})|\(\s*['\"]?(\d{6})['\"]?", tr)
            url = "https://www.seoul.go.kr/news/news_report.do" + (f"?nttNo={m[1] or m[2]}" if m else "")
            add(rows, "서울시", url, max(cells, key=len), "", day)
        n += fresh
        time.sleep(0.4)
        if not fresh:
            break
    return codes, n


def notices(rows, src, url, since, detail=None):
    """회사 공지 목록 첫 쪽 — 한 줄(tr·li)마다 날짜와 가장 긴 글을 읽고, 줄이 없으면 날짜 바로 앞 글을 제목으로 본다."""
    code, page = get(url)
    page = re.sub(r"<(script|style)\b.*?</\1>|<!--.*?-->", " ", page, flags=re.S | re.I)
    got = []
    for b in re.findall(r"<tr\b.*?</tr>|<li\b.*?</li>", page, re.S | re.I):
        parts = [x for x in (text(p) for p in re.split(r"<[^>]+>", b)) if x]
        day = next((d for d in map(date_of, parts) if d), None)
        parts = [x for x in parts if not date_of(x)]
        if day and parts:
            got.append((day, max(parts, key=len), b))
    if not got:
        buf = []
        for x in (text(p) for p in re.split(r"<[^>]+>", page)):
            d = date_of(x) if len(x) < 30 else None
            if d and buf:
                got.append((d, max(buf, key=len), "")); buf = []
            elif x:
                buf = (buf + [x])[-3:]
    n = 0
    for day, title, b in got:
        if day < since:
            continue
        n += 1
        m = re.search(detail[0], b) if detail else None
        if CHANGE.search(title) and ASSET.search(title) and not NOISE.search(title):
            u = detail[1] + m[1] if m else url
            rows.append({"src": src, "url": u, "title": title, "day": day, "body": text(get(u)[1])[:8000] if m else ""})
            time.sleep(0.4)
    return [code], len(got), n


def headlines():
    """공지 목록이 안 열리는 회사(카드사 등)는 네이버 뉴스 제목에서 잡는다. 제목은 단서일 뿐이고 원문은 회사 공지다."""
    out, codes = {}, []
    for s in ("breakingnews/section/101/259", "breakingnews/section/101/263", "breakingnews/section/105/226", "breakingnews/section/105/731", "section/101"):
        code, page = get("https://news.naver.com/" + s)
        codes.append(code)
        for t in map(text, re.findall(r'class="sa_text_strong">([^<]{8,120})<', page)):
            if FIRMS.search(t) and re.search(r"종료|중단|축소|소멸|폐지|환급|환불|보상|무상|막힌|사라진|못 ?[쓰받]|바뀐", t) and ASSET.search(t):
                out[t] = 1
        time.sleep(0.4)
    return codes, list(out)[:12]


def score(r):
    t = r["title"] + " " + r["body"]
    s = 2 * bool(APPLY.search(t)) + 2 * bool(GIVE.search(t)) + 2 * bool(LOSE.search(t)) + 3 * bool(SELF.search(t)) + bool(SOON.search(t)) + bool(WHO.search(t))
    return s + bool(GIVE.search(r["title"])) + bool(WHO.search(r["title"])) - 3 * bool(OUT.search(r["title"]))


def clue(body, cue=LOSE):
    """신청·기한이 든 문장 두 개까지."""
    out = [x.strip() for x in re.split(r"(?<=[다요음함됨])[.\s]|[□○▲※]", body)
           if (APPLY.search(x) or cue.search(x)) and re.search(r"\d", x)]
    return [x[:130] for x in sorted(out, key=lambda x: -len(cue.findall(x)) - 2 * bool(SELF.search(x)))[:2]]


def main():
    if "--doc" in sys.argv:
        body, pics = attached(sys.argv[sys.argv.index("--doc") + 1], "/tmp/benefit_doc")
        print(body or "첨부 전문을 못 읽음 — PDF를 직접 열거나 부처 누리집에서 같은 보도자료를 찾는다")
        print("\n### 붙임 그림 " + (" · ".join(pics) if pics else "없음") + (" (Read로 열어 본다 — 신청 기한이 그림에만 있을 때가 있다)" if pics else ""))
        return
    days = int(sys.argv[sys.argv.index("--days") + 1]) if "--days" in sys.argv else 3
    today = dt.datetime.now(KST).date()
    since = today - dt.timedelta(days=days)
    more = max(1, days // 3)          # 기간이 길면 그만큼 뒤쪽까지 읽는다(새 글이 없으면 스스로 멈춘다)
    rows, log = {}, []

    codes, n = [], 0
    for w in KOREA_WORDS:
        q = up.urlencode({"startDate": since, "endDate": today, "srchWord": w, "period": ""})
        base = "https://www.korea.kr/briefing/pressReleaseList.do"
        c, k = paged(rows, "정책브리핑", [f"{base}?pageIndex={p}&{q}" for p in range(1, 5 * more + 1)], r"pressReleaseView\.do\?newsId=\d+", base, since)
        codes += c; n += k
    # 목록에는 앞 190자만 있다. 신청·돈 이야기가 비친 것은 첨부 전문까지 읽어 다시 본다
    full = 0
    for r in sorted((r for r in rows.values() if not OUT.search(r["title"]) and (SELF.search(r["body"]) or score(r) >= 4)), key=lambda r: -score(r))[:20 * min(more, 3)]:
        body = attached(r["url"])[0]; time.sleep(0.4)
        if body:
            full += 1; r["body"] = body[:8000]
    log.append(("정책브리핑", codes, n))
    log.append(("서울시", *seoul(rows, since, 8 * more)))
    b = "https://gnews.gg.go.kr/briefing/brief_gongbo.do"
    log.append(("경기도", *paged(rows, "경기도", [b] + [f"{b}?page={p}" for p in range(2, 4 * more + 1)], r"brief_gongbo_view\.do\?[^\"']*number=\d+", b, since)))
    b = "https://www.incheon.go.kr/IC010205/list"
    log.append(("인천시", *paged(rows, "인천시", [f"{b}?curPage={p}" for p in range(1, 4 * more + 1)], r"IC010205/view\?repSeq=", b, since)))

    b = "https://www.fss.or.kr/fss/bbs/B0000188/list.do?menuNo=200218"
    log.append(("금융감독원", *paged(rows, "금융감독원", [f"{b}&pageIndex={p}" for p in range(1, 3 * more + 1)], r"view\.do\?nttId=\d+", b, since)))

    # 내 손안에 서울: 첫 화면 링크에는 날짜가 없어 제목으로 거른 뒤 본문에서 날짜를 읽는다
    code, page = get("https://mediahub.seoul.go.kr/")
    hits = {u: t for u, t, _ in links(page, r"/archives/\d+", "https://mediahub.seoul.go.kr/") if GIVE.search(t) or APPLY.search(t)}
    n = 0
    for u, t in list(hits.items())[:15]:
        body = text(get(u)[1]); day = date_of(body); time.sleep(0.4)
        if day and day >= since:
            n += 1; add(rows, "내손안에서울", u, t, body[:6000], day)
    log.append(("내손안에서울", [code], n))

    # 본문이 목록에 없는 곳은 제목이 걸린 것만 상세를 연다
    for r in [r for r in rows.values() if r["src"] in ("서울시", "경기도", "인천시", "금융감독원") and re.search(r"[?&](nttNo|number|repSeq|nttId)=", r["url"])
              and (GIVE.search(r["title"]) or APPLY.search(r["title"]) or WHO.search(r["title"])) and not OUT.search(r["title"])][:25 * min(more, 3)]:
        r["body"] = text(get(r["url"])[1])[:8000] or r["body"]; time.sleep(0.4)

    firm, flog = [], []
    for name, u, detail in (
            ("토스", "https://toss.im/notices", (r"/notices?/(\d{4,6})", "https://toss.im/notices/")),
            ("LG유플러스", "https://www.lguplus.com/support/service/notice", (r"\b(20000\d{5})\b", "https://www.lguplus.com/support/service/notice/")),
            ("SK텔레콤", "https://m.tworld.co.kr/customer/svc-info/notice", (r"(?i:ntc-?id)\D{0,4}(\d{4,6})", "https://m.tworld.co.kr/customer/svc-info/notice/view?ntcId="))):
        flog.append((name, *notices(firm, name, u, since, detail)))
    hcodes, heads = headlines()

    for name, codes, n in log:
        state = "정상" if n else ("새 글 0" if "200" in codes else "실패")
        print(f"### {name} {state} · HTTP {'/'.join(dict.fromkeys(codes))} · 기간 안 {n}건")
    print(f"### 정책브리핑 첨부 전문 {full}건 읽음")
    for name, codes, total, n in flog:
        state = "정상" if total else ("목록 못 읽음" if "200" in codes else "실패")
        print(f"### {name} 공지 {state} · HTTP {codes[0]} · 목록 {total}건 · 기간 안 {n}건")
    print(f"### 기사 제목 {'정상' if '200' in hcodes else '실패'} · HTTP {'/'.join(dict.fromkeys(hcodes))} · {len(heads)}건")
    print("\n[공공]")
    ranked = sorted(rows.values(), key=lambda r: (-score(r), -r["day"].toordinal()))
    ranked = [r for r in ranked if score(r) >= 5][:30]
    for i, r in enumerate(ranked, 1):
        print(f"{i}. [{score(r)}] {r['day']} {r['src']} | {r['title'][:90]}\n   {r['url']}")
        for c in clue(r["body"]):
            print("   · " + c)
    print("\n[기업] 그대로 두면 끊기거나 줄어드는 것 (가이드 0-16 ③)")
    for i, r in enumerate(sorted(firm, key=lambda r: -r["day"].toordinal()), 1):
        print(f"{i}. {r['day']} {r['src']} | {r['title'][:90]}\n   {r['url']}")
        for c in clue(r["body"], re.compile(r"까지|부터|이전")):
            print("   · " + c)
    print("\n[기업·기사 제목] 회사 공지 원문을 찾아 확인한 것만 쓴다")
    for t in heads:
        print("- " + t)
    print(f"\nTOTAL {len(rows)} · 공공 후보 {len(ranked)} · 기업 후보 {len(firm)} · 기간 {since}~{today}")


if __name__ == "__main__":
    main()
