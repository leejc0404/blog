#!/usr/bin/env python3
"""WordPress REST 전송 도구 (2·3번 루틴 공용).

사이트 보안 확인 화면은 HTTP 200 + HTML 로 온다. 상태 코드가 아니라 "JSON 인가"로 성공을 판정하고 다시 보낸다.

  wp_send.py send SITE GET|POST PATH [--json 파일] [--out 파일]
  wp_send.py media SITE 파일 --name 올릴이름 [--alt 글]      같은 이름이 이미 있으면 다시 올리지 않는다
  wp_send.py queue add ROUTINE KIND POST_ID [--note 글]      못 끝낸 일을 다음 회차로 넘긴다
  wp_send.py queue list ROUTINE | queue done ID | queue try ID
SITE: 0and1life | koreaplug
종료코드: 0 성공 / 2 WP가 거절(JSON 오류) / 3 보안 화면·연결 실패로 끝내 못 보냄 / 4 시간 초과라 처리 여부 모름(먼저 조회)
자격증명 값은 출력하지 않는다.
"""
import argparse, base64, datetime, json, mimetypes, os, sys, time, urllib.error, urllib.parse, urllib.request

SITES = {"0and1life": ("https://0and1life.com", "ONEANDZERO"), "koreaplug": ("https://koreaplug.com", "KOREAPLUG")}
WAITS = [int(x) for x in os.environ.get("WP_WAITS", "4,8,15,25").split(",")]
ROOTS = [os.path.expanduser("~/mnt/Claude"), "/mnt/user-data/uploads/Claude"]
KST = datetime.timezone(datetime.timedelta(hours=9))


def root():
    return os.environ.get("WP_ROOT") or next((r for r in ROOTS if os.path.exists(r + "/pw.txt")), ROOTS[0])


def auth(prefix):
    env = {}
    with open(root() + "/pw.txt", encoding="utf-8-sig") as f:
        for line in f:
            k, sep, v = line.strip().partition("=")
            if sep and not k.startswith("#"):
                env.setdefault(k.strip(), v.strip())
    pair = env[prefix + "_WP_USER"] + ":" + env[prefix + "_WP_APP_PASSWORD"]
    return "Basic " + base64.b64encode(pair.encode()).decode()


def call(site, method, path, body=None, headers=None):
    """(종료코드, 응답 JSON). 보안 화면은 WP에 닿기 전에 막힌 것이라 다시 보내도 중복이 생기지 않는다."""
    base, prefix = SITES[site]
    url = os.environ.get("WP_BASE", base) + "/wp-json/wp/v2/" + path.lstrip("/")
    h = {"Authorization": auth(prefix), **(headers or {})}
    for i in range(len(WAITS) + 1):
        if i:
            time.sleep(WAITS[i - 1])
        try:
            with urllib.request.urlopen(urllib.request.Request(url, data=body, headers=h, method=method), timeout=25) as r:
                code, raw = r.status, r.read()
        except urllib.error.HTTPError as e:
            code, raw = e.code, e.read()
        except (TimeoutError, OSError) as e:
            reason = getattr(e, "reason", e)
            refused = isinstance(reason, ConnectionRefusedError) or "resolution" in str(reason) or "not known" in str(reason)
            print(f"[{i + 1}회] 연결 문제: {type(reason).__name__}", file=sys.stderr)
            if method != "GET" and not refused:
                return 4, None
            continue
        try:
            data = json.loads(raw)
        except ValueError:
            print(f"[{i + 1}회] JSON 아님(HTTP {code}) - 보안 화면으로 보고 다시 보냄", file=sys.stderr)
            continue
        return (0 if code < 400 else 2), data
    return 3, None


def find_media(site, name):
    stem = os.path.splitext(name)[0]
    rc, items = call(site, "GET", "media?context=edit&per_page=20&_fields=id,source_url&search=" + urllib.parse.quote(stem))
    if rc:
        return rc, None
    return 0, next((m for m in items if m["source_url"].rsplit("/", 1)[-1] == name), None)


def media(site, file, name, alt):
    if not name.isascii():
        sys.exit("파일 이름은 영문·숫자만 쓴다")
    rc, m = find_media(site, name)
    if rc:
        return rc, None
    if not m:
        with open(file, "rb") as f:
            blob = f.read()
        mime = "image/webp" if name.endswith(".webp") else mimetypes.guess_type(name)[0] or "application/octet-stream"
        rc, m = call(site, "POST", "media", blob, {"Content-Type": mime, "Content-Disposition": f"attachment; filename={name}"})
        if rc == 4:
            time.sleep(WAITS[0])
            rc2, m = find_media(site, name)
            rc = 0 if not rc2 and m else 4
        if rc:
            return rc, m
    if alt:
        rc, r = call(site, "POST", f"media/{m['id']}", json.dumps({"alt_text": alt}).encode(), {"Content-Type": "application/json"})
        if rc:
            print("올리기는 됐고 alt 저장만 실패", file=sys.stderr)
    return 0, {"id": m["id"], "source_url": m["source_url"]}


def queue(a):
    p = root() + "/control_tower/wp_retry_queue.json"
    q = json.load(open(p, encoding="utf-8")) if os.path.exists(p) else []
    today = datetime.datetime.now(KST).strftime("%Y-%m-%d")
    if a.act == "list":
        print(json.dumps([x for x in q if x["routine"] == a.args[0] and x["status"] == "pending"], ensure_ascii=False, indent=1))
        return 0
    if a.act == "add":
        r, kind, pid = a.args
        x = next((x for x in q if (x["routine"], x["kind"], x["post_id"], x["note"]) == (r, kind, int(pid), a.note) and x["status"] == "pending"), None)
        if not x:
            x = {"id": max([y["id"] for y in q], default=0) + 1, "routine": r, "kind": kind, "post_id": int(pid), "note": a.note, "since": today, "tries": 0, "status": "pending"}
            q.append(x)
    else:
        x = next(x for x in q if x["id"] == int(a.args[0]))
        if a.act == "done":
            x.update(status="done", closed=today)
        else:
            x["tries"] += 1
            if x["tries"] >= 3:
                x.update(status="gave_up", closed=today)
    with open(p, "w", encoding="utf-8") as f:
        json.dump(q, f, ensure_ascii=False, indent=1)
    print(json.dumps(x, ensure_ascii=False))
    return 0


def main():
    ap = argparse.ArgumentParser()
    s = ap.add_subparsers(dest="cmd", required=True)
    c = s.add_parser("send"); c.add_argument("site", choices=SITES); c.add_argument("method", choices=["GET", "POST"]); c.add_argument("path"); c.add_argument("--json"); c.add_argument("--out")
    c = s.add_parser("media"); c.add_argument("site", choices=SITES); c.add_argument("file"); c.add_argument("--name", required=True); c.add_argument("--alt", default="")
    c = s.add_parser("queue"); c.add_argument("act", choices=["add", "list", "done", "try"]); c.add_argument("args", nargs="+"); c.add_argument("--note", default="")
    a = ap.parse_args()
    if a.cmd == "queue":
        return queue(a)
    if a.cmd == "media":
        rc, d = media(a.site, a.file, a.name, a.alt)
    else:
        body = None
        if a.json:
            with open(a.json, "rb") as f:
                body = f.read()
            json.loads(body)
        if a.method == "POST" and not body:
            sys.exit("POST에는 --json 파일이 필요하다")
        rc, d = call(a.site, a.method, a.path, body, {"Content-Type": "application/json"} if body else None)
        if a.out and rc == 0:
            with open(a.out, "w", encoding="utf-8") as f:
                json.dump(d, f, ensure_ascii=False)
            d = {k: d[k] for k in ("id", "status", "link", "modified") if k in d} if isinstance(d, dict) else {"count": len(d)}
    print(json.dumps(d, ensure_ascii=False)[:3000] if d is not None else "")
    return rc


if __name__ == "__main__":
    sys.exit(main())
