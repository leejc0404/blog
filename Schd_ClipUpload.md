# Schd_ClipUpload — (18번) 15번·16번 클립 → 네이버 클립 예약 업로드 루틴 (Cowork 예약 작업용, v0.1 2026-12-27 · 준비 중)

> ⛔ **아직 가동하지 않는다.** 확장에 클립 업로드 기능(`clip.js`)이 없다. 아래 '가동 전 할 일'이 모두 ✅ 가 되면 이 줄을 지우고 예약 작업을 등록한다.

> 🖥️ **실행 환경** — `CR` = `get_device_info.connectedFolders` 첫 항목(PC 셸에서는 `$HOME/mnt/Claude`). 파일 읽기·쓰기는 PC 셸(`mcp__remote-devices__device_bash`)로 한다. 폴더 접근 요청은 하지 않는다. 사람이 없는 시간에 실행된다.

**이 루틴이 하는 일**: 15번(aipick)·16번(kids)이 끝난 것을 확인하고, 그날 만든 클립을 각 네이버 계정의 클립 크리에이터에 올려 **08:00 공개로 예약**한다. 캡션·쇼핑 커넥트 상품·블로그 글 연결까지 붙인다.

**역할 나누기**: Claude 는 파일을 확인하고 작업을 넣고 결과를 읽는다. 네이버 화면 조작은 **사용자 크롬의 기존 확장**이 한다. Claude 의 브라우저 도구로는 네이버 클립이 열리지 않으므로 열어 보려고 하지 않는다.

| | 15번 | 16번 |
|---|---|---|
| 네이버 계정 | `ironeye` | `wishnote_` |
| 확장 · 서버 | `aipick-extension` · 8765 | `kidspick-extension` · 8766 |
| 작업함 `{TASKS}` | `{CR}\naver_blog\tasks` | `{CR}\kids_blog\tasks` |
| 결과함 | `{CR}\naver_blog\inbox\clip_{날짜}` | `{CR}\kids_blog\inbox\clip_{날짜}` |

설정값: `시작 = 매일 06:10` · `기다리는 한도 = 07:00` · `등록 마감 = 07:40` · `공개 예약 = 당일 08:00(15·16번 같음)`

## 절대 지키는 것
- 자동 공개는 **15번·16번 클립에만** 허용된다(2026-12-27 사용자 승인). 다른 영상·글에는 쓰지 않는다.
- **광고·협찬 표시와 AI 활용 표시가 켜진 것을 확인하지 못하면 등록하지 않는다.** 캡션 마지막 줄의 광고·수수료 고지도 확인한다.
- **즉시 공개는 하지 않는다.** 예약 시각이 `당일 08:00` 으로 표시된 것을 확인한 뒤에만 등록한다.
- 쇼핑 커넥트 상품이 맞는지 확인하지 못하면 등록하지 않는다.
- 네이버 로그인·비밀번호 입력, 보안 확인(자동 입력 방지) 풀기, 클립 삭제, git 커밋을 하지 않는다.
- 15번·16번의 영상·캡션은 고치지 않는다.

## STEP 1. 15번·16번이 끝났는지 확인
1. `{CR}\control_tower\runs\{YYYY-MM}.jsonl` 에서 오늘(KST) 날짜의 `15. 네이버 클립`·`16. 네이버 클립` 줄을 찾는다.
2. 번호마다 따로 판단한다.
   - `성공`·`부분` → STEP 2
   - `건너뜀` → 오늘 올릴 것이 없다(정상)
   - `실패` → 올리지 않고 알림에 적는다
   - 줄이 없음 → 5분 간격으로 07:00 까지 다시 본다. 그래도 없으면 올리지 않고 알림에 적는다
3. 한쪽이 늦어도 끝난 쪽부터 올린다.

## STEP 2. 올릴 파일 고르기
1. 작업 폴더 = `{CR}\naver_clip\{오늘}_{aipick|kids}_*`.
2. 폴더 맨 위에서 **이름이 같은 mp4 + txt 한 쌍**을 찾는다. 여러 쌍이면 `_v` 숫자가 가장 큰 것(없으면 숫자 없는 것)을 쓴다. 드라이브 업로드가 늦거나 실패해도 PC 파일로 올린다.
3. 확인: mp4 크기가 0 보다 크다 · txt 가 `제목 → 빈 줄 → 설명` 순서이고 마지막 줄이 광고·수수료 고지다 · `upload.json.product` 의 `short`·`connect_pid`·`connect_link` 가 있다. 하나라도 틀리면 올리지 않고 알림.
4. `upload.json.blog_url` 이 없으면 그 계정의 블로그 RSS 에서 소재 글 제목으로 찾는다. 못 찾으면 블로그 연결 없이 올리고 알림에 적는다.
5. **중복 막기**: `{CR}\naver_clip\ledger.json` 의 그 클립에 `clip_upload` 가 이미 있으면 올리지 않는다.

## STEP 3. 작업 넣기
1. 확장이 살아 있는지 `upload_logs` 의 오늘 기록으로 본다(16번은 `heartbeat.txt` 가 5분 안). 꺼져 있으면 알림.
2. ledger 의 그 클립에 `clip_upload = {status: "requested", at}` 를 적은 뒤, `{TASKS}\pending\clip_{YYYYMMDD}_{15|16}.json` 을 쓴다.
```json
{"type": "clip_upload", "inbox": "clip_{YYYY-MM-DD}", "out": "clip_{15|16}.json",
 "folder": "{작업 폴더 이름}", "video": "{이름}.mp4",
 "title": "{txt 첫 줄}", "description": "{txt 셋째 줄부터 끝까지}",
 "product": {"short": "", "connect_pid": "", "connect_link": ""},
 "blog_url": "", "publish_at": "{YYYY-MM-DD}T08:00:00+09:00",
 "ad_label": true, "ai_label": true, "dry_run": false}
```
3. 07:40 이 지났으면 작업을 넣지 않는다.

## STEP 4. 확장이 하는 순서 (`clip.js` 규격)
업로드 화면 열기 → 계정 확인 → 영상 첨부·처리 완료 대기 → 제목·설명 → 쇼핑 커넥트 상품 → 블로그 글 연결 → 광고·협찬 켜기 → AI 활용 켜기 → 08:00 예약 → **화면에서 값을 다시 읽어 대조** → 등록 → 결과 저장.
- 단계마다 필요한 칸이 보이지 않으면 그 자리에서 멈추고, 등록하지 않은 채 `failed` 와 멈춘 단계 이름을 돌려준다.
- 등록 직전에 07:55 가 지났으면 등록하지 않는다.
- `dry_run: true` 면 대조까지만 하고 등록을 누르지 않는다.
- 결과: `{status, step, scheduled_at, clip_url, checked: {account, title, product, blog, ad, ai, time}, note}`

## STEP 5. 결과 확인
1. `{TASKS}\done\` 과 결과함을 1분 간격으로 07:55 까지 본다.
2. 성공은 `checked` 가 모두 참이고 `scheduled_at` 이 당일 08:00 일 때만이다(블로그 주소가 없던 편은 `blog` 제외). ledger `clip_upload = {status: "scheduled", scheduled_at, clip_url}`.
3. 실패는 **등록을 누르기 전에 멈춘 것이 확실할 때만** 1회 다시 넣는다. 등록 여부를 모르면 다시 올리지 않고 `status: "unknown"` 으로 적어 알림을 보낸다(두 번 올라가는 것 방지).

## STEP 6. 알림 (PushNotification · 한글)
- 정상 완료·쉼: 보내지 않는다.
- 실패·확인 필요: `⏸️ 18. 클립 업로드 {날짜} {15|16}번 — {단계}에서 멈춤: {사유 한 줄} · 파일 naver_clip\{작업 폴더}\{이름}.mp4`

## 가동 전 할 일
| 항목 | 상태 |
|---|---|
| 클립 크리에이터 화면 캡처(업로드 · 제목·설명 · 상품 · 블로그 연결 · 예약 · 광고·AI 표시) | ⬜ 사용자 |
| 두 확장에 `clip.js`·`clip_upload` 작업·네이버 클립 주소 권한 추가 | ⬜ 캡처 뒤 |
| `dry_run` 1편씩 확인(두 계정) | ⬜ |
| 비공개로 실제 1편 확인 | ⬜ |
| 예약 작업 `18. 네이버 클립 업로드`(매일 06:10 · 이 컴퓨터 필요) 등록 | ⬜ |
| `Schd_NaverClip.md` 의 '사용자가 폰에서' 안내를 18번으로 바꾸기 | ⬜ 가동하는 날 |

## 🧾 마지막 STEP — 실행 기록 한 줄 (관제탑용)
어떤 경로로 끝나든 `{CR}\control_tower\runs\YYYY-MM.jsonl` 에 한 줄을 더한다(기존 줄은 고치지 않는다).
```bash
python3 - <<'PY'
import json, os, datetime
now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))
root = os.path.expanduser("~/mnt/Claude/control_tower/runs"); os.makedirs(root, exist_ok=True)
rec = {"routine": "18. 네이버 클립 업로드", "file": "Schd_ClipUpload.md", "date": now.strftime("%Y-%m-%d"),
       "start": "{시작 HH:MM}", "end": now.strftime("%H:%M"), "result": "{성공|부분|건너뜀|실패}",
       "count": 0, "summary": "{한 줄 요약}", "warnings": []}
with open(os.path.join(root, now.strftime("%Y-%m") + ".jsonl"), "a", encoding="utf-8") as f:
    f.write(json.dumps(rec, ensure_ascii=False) + "\n")
PY
```
