#!/usr/bin/env python3
"""자동완성 조회 (가이드 1-T 존재·각도 관문).
  python3 tools/ac.py g "헤드" ...   # 구글 (EUC-KR 응답 디코드)
  python3 tools/ac.py n "헤드" ...   # 네이버 (ac.search.naver.com)
  python3 tools/ac.py k "헤드" ...   # 킥 찾기 — 네이버 자동완성을 넓게 모은다 (가이드 0-17)
"""
import sys, json, subprocess, time, urllib.parse

TAILS = ["", " 안", " 안되는", " 못받", " 언제까지", " 기한", " 소급", " 중복", " 대상", " 조건", " 나이", " 퇴사", " 배우자", " 부모", " 프리랜서",
         " 신청", " 취소", " 환불", " 얼마", " 차이", " 후기"] + [" " + c for c in "ㄱㄴㄷㄹㅁㅂㅅㅇㅈㅊㅋㅌㅍㅎ"]

def google(q):
    b = subprocess.run(["curl", "-s", "--max-time", "15",
        "https://suggestqueries.google.com/complete/search?client=firefox&hl=ko&q=" + urllib.parse.quote(q)],
        capture_output=True).stdout
    for enc in ("euc-kr", "cp949", "utf-8"):
        try:
            return json.loads(b.decode(enc))[1]
        except Exception:
            pass
    return None

def naver(q):
    b = subprocess.run(["curl", "-s", "--max-time", "12", "-G", "https://ac.search.naver.com/nx/ac",
        "--data-urlencode", "q=" + q, "-d", "st=100", "-d", "frm=nv", "-d", "r_format=json"],
        capture_output=True).stdout
    try:
        return [x[0] for x in json.loads(b)["items"][0]]
    except Exception:
        return None

def kick(q):
    """헤드 뒤에 상황 말과 초성을 붙여 나온 문구를 겹치지 않게 모은다. 한 번도 응답이 없으면 None."""
    seen, ok = {}, False
    for t in TAILS:
        r = naver(q + t)
        ok = ok or r is not None
        for x in r or []:
            if x != q:
                seen[x] = seen.get(x, 0) + 1
        time.sleep(0.2)
    return sorted(seen, key=lambda x: -seen[x]) if ok else None

if __name__ == "__main__":
    if sys.argv[1] == "k":
        for q in sys.argv[2:]:
            r = kick(q)
            print(f"[킥] {q} → " + ("조회 실패" if r is None else f"{len(r)}개\n  " + "\n  ".join(r)))
        sys.exit()
    fn = google if sys.argv[1] == "g" else naver
    for q in sys.argv[2:]:
        r = fn(q)
        print(f"[{sys.argv[1]}] {q} → " + ("조회 실패" if r is None else (" · ".join(r) or "(없음)")))
