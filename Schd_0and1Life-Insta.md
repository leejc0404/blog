# Schd_0and1Life-Insta — 블로그 글 → 인스타 릴스 제작·전달 루틴 (v5.2 · 2026-12-23)

내용 기준은 지침 `0and1Life-Insta.md`가 정하고, 이 문서는 순서와 명령만 정한다. 옛 판(v2~v4.9) 규칙은 쓰지 않는다.

**하는 일**: 블로그 글 1편에서 사람들이 궁금해할 것을 골라 20~30초 릴스로 풀어, 사용자가 바로 게시할 수 있게 전달한다. 목적은 블로그 유입이다.

**지키는 것**
- 사용자가 없는 시간에 돈다. 폴더 접근 요청을 하지 않는다. 모든 답변과 알림은 한글.
- 블로그 글은 읽기만 한다. 인스타 게시·게시물 삭제·영구 삭제·git 커밋을 하지 않는다.
- `pw.txt` 값은 출력하지 않는다(값에 공백과 BOM이 있으니 `source` 하지 않는다).
- 쓰는 곳: `instagram\` 폴더 · WP 미디어(영상·커버) · 전달 페이지 `reel-dl-latest` · 프로필 링크 페이지 `/ig/`의 카드 · 실행 기록.

## 경로

| 무엇 | 어디 |
|---|---|
| 연결 폴더 | PC 셸 `$HOME/mnt/Claude` (= `get_device_info.connectedFolders` 첫 항목) |
| 인스타 폴더 | `instagram\` — `ledger.json`(만든 기록) · `metrics.json`(성과) · `{날짜}\{slug}\`(회차) |
| 도구 | `instagram\relay\` — `ig.py` · `hub.py` · `make_dl_page.py` · `cleanup_reel_temp.py` |
| 제작 키트 | `instagram\relay\v5\` — `setup.sh` · `build.sh` · `tts.py` · `mix.py` · `om_render.py` · 검사 스크립트 · `measure.py` · 견본 `example_*`(듄 파트3 편) |
| 렌더 | 클라우드 `~/ig_work` — OpenMontage 커밋 `2e003e6` · HyperFrames `0.9.80` |

PC 셸(`device_bash`)이 없으면 `device_stage_files`로 받아 클라우드에서 처리하고 `device_commit_files`로 되돌려 놓는다.

## STEP 0. 준비

1. 지침은 PC 판 `blog\0and1Life-Insta.md`를 끝까지 읽는다. 먼저 PC 셸에서 GitHub 판과 비교한다: `cd "$HOME/mnt/Claude/blog" && curl -sf "https://raw.githubusercontent.com/leejc0404/blog/main/0and1Life-Insta.md?cb=$(date +%s)" -o "$HOME/guide_gh.md" && { diff -q --strip-trailing-cr "$HOME/guide_gh.md" 0and1Life-Insta.md >/dev/null && echo 같음 || echo 다름; } || echo "GitHub 못 읽음"`. `다름`이면 알림에 `📐 지침 커밋 필요`를 적는다. 어느 경우든 PC 판을 따른다.
2. 시작 시각(KST)을 기억한다. PC 셸에서:
```bash
cd "$HOME/mnt/Claude/instagram/relay" && python3 ig.py me && python3 v5/measure.py && python3 v5/series.py
```
- `username`이 `0and1life`가 아니면 전부 중단하고 알린다.
- `ledger.token_refreshed`가 30일보다 오래됐으면 `python3 ig.py refresh` → 새 토큰을 `pw.txt`에 교체 저장(출력 금지) → `me` 재확인 → 날짜 갱신.
- `series.py`는 게시된 캡션에서 센 시리즈별 다음 번호와, 가장 최근 편의 `다음 편` 예고를 보여 준다. 번호는 이 값만 쓴다.
- `measure.py`가 `게시 확인`을 찍은 편은 그 회차 `hub_card.json`의 `ig_url`을 채워 `python3 hub.py add`를 다시 한다.

## STEP 1. 글 고르기 (지침 2)

```bash
curl -s "https://0and1life.com/wp-json/wp/v2/posts?status=publish&per_page=20&orderby=date&order=desc&_fields=id,slug,date,title,categories,link"
```
- `ledger.reels`에 `retry` 글이 있으면 그 글을 먼저 끝낸다. 다음은 최근 편이 캡션에 예고한 글, 그다음 최신 글부터 지침 2의 순서로 1편. 예고한 글을 못 만들면 앞 편 캡션에 넣을 새 문구를 알림 `확인할 것`에 적는다.
- 고른 글의 본문을 `post_text.txt`(태그 제거)로 저장하고, 📌 3줄 요약 · `✅ 그래서 오늘 할 일` · 표와 차트 · 이미지 주소 · 출처를 뽑는다. **본문을 끝까지 읽는다.**
- `concepts.md` 맨 위에 "이 글을 찾는 사람이 이 영상에서 무엇을 알게 되나" 한 문장을 적는다.
- 궁금증 뽑기(지침 3-1): WebSearch로 주제어를 2~3번 찾아 사람들이 묻는 질문을 모으고, 질문 10개쯤 → 고른 2~4개와 본문에 있는 답을 `concepts.md`에 적는다.

## STEP 2. 주제 이미지 모으기 (지침 4)

1. 주제의 공식 로고·실물 이미지를 공식 사이트에서 받는다. 클라우드 `curl` → PC 셸 `curl` → 브라우저 순서.
2. 브라우저는 공식 사이트를 열어 **이미지 파일 주소로 이동한 뒤** `zoom`에 `save_to_disk: true`로 필요한 부분만 캡처한다(얼굴이 든 부분은 빼고). 로그인·구매·폼 제출은 하지 않는다. 쓴 탭은 닫는다.
3. 블로그 본문 이미지를 받고, 마지막 장면용으로 블로그 화면을 휴대폰 크기(Playwright `iPhone 13`)로 캡처한다. 마지막에 말할 내용이 있는 문단이 보이게 한다.
4. 받은 이미지를 `Read`로 직접 보고 고른다. 출처를 `images.json`에 적는다.

## STEP 3. 대본과 목소리 (지침 3)

클라우드 `~/ig_work/{slug}/`에 키트를 복사하고 `bash setup.sh`(백그라운드)를 먼저 돌린다.

1. 이야기 방식이 다른 대본 3개를 `concepts.md`에 쓰고 하나를 고른다(지침 3-2 · 3-3).
2. 고른 대본을 `script.json`에 옮긴다: `[{"key":"S1","lines":[{"text":"화면 자막","say":"읽는 말(숫자를 한글로 풀 때만)"}]}, …]`. 장면은 5~7개. 장면 수와 순서는 이야기에 맞춘다.
3. `python3 tts.py` → Edge 음성 `ko-KR-SunHiNeural` 문장별 음성, `tts/timing.json`, `tts/words.json`, 총 길이와 음절 수. 30초나 190음절을 넘으면 덜 궁금한 질문부터 뺀다.
4. **일레븐랩스**는 대본이 STEP 5 시험까지 통과한 뒤, 남은 크레딧이 넉넉할 때만 쓴다.
   - 조건: 남은 크레딧 − 글자 수 ≥ 300, 그리고 그 값을 다음 충전까지 남은 날로 나눠 하루 150 이상. 읽는 글이 175음절 이하일 것(넘으면 뒤로 갈수록 빨라진다). 하나라도 아니면 Edge 음성 그대로.
   - 설정(사용자 확정): `eleven_multilingual_v2` · Suzy `RiILOnUDO6p7SKXkjTWr` · speed 1.2 · 대본 전체 1회 · 결과 1개. 받은 음성은 볼륨 외에 가공하지 않고, 다시 생성하지 않는다. 조립은 `relay\el\`의 `tts_el_full.py` → `level_sentences.py` → `mix.py`.

## STEP 4. 화면과 렌더 (지침 4)

1. `example_build_hf_vars.py`와 `example_om_index.html`을 코드 구조(값 읽기, 등장·퇴장 함수, 자막)만 가져온다. 장면 구성과 그림은 이 글의 대본에 맞춰 새로 만든다. 지키는 것은 처음의 주제 이미지와 마지막의 블로그 화면뿐이다. 견본의 번호 카드 세 장을 그대로 다시 쓰지 않는다.
   - 사건 시각은 `ev`, 화면 글자는 `txt`, 이미지는 `photo`(키 이름은 `…Img`)에 두고 HTML은 그 값만 읽는다. 효과음 시각도 `ev`에서만 가져온다.
   - **움직임은 `blog\Motion-Guide.md`(PC)를 읽고 고른다** — 장면마다 `느끼게 할 것 → 움직임 → 정점 시각(그 낱말)`을 `concepts.md`에 한 줄씩 적고 짓는다. 코드는 그 문서 4장의 8번 표.
   - 움직임은 `tl.fromTo`·`tl.to`·`tl.set`만 쓴다. 난수·실시간 시계·콜백 금지. 글꼴은 Pretendard만.
2. `bash build.sh` → 검사, 렌더, 소리 합치기, 싱크 검사, `stills.jpg`, `blind/`, 커버까지 한 번에 나온다(Bash `timeout` 600000).
   - `errors`가 있으면 고친다. `static-cues`에 나온 시각은 소리만 나고 화면이 안 변한 곳이니 그 시각의 움직임을 키우거나 소리를 뺀다.
3. `caption.txt`를 쓴다(지침 5). 둘째 줄은 `{시리즈 이름} #{series.py가 준 번호}`.

## STEP 5. 확인 (지침 6)

1. `python3 check_text.py` — 숫자, 캡션 길이, 시리즈 줄, 권유 하나, 첫 줄 %·배수. 이어서 숫자끼리 더하고 뺀 값이 맞는지 직접 본다.
2. `stills.jpg`를 `Read`로 보고 겹침·잘림·빈 카드·주제가 보이는지 확인한다. 움직임은 `Motion-Guide.md` 5장대로 본다.
3. 처음 보는 사람 시험(지침 6-7): 서브에이전트에게 `blind/` 폴더만 보게 한다.
4. 고칠 것이 있으면 STEP 3이나 4로 돌아간다. 통과한 판만 전달한다. 실행이 끊기면 파일을 PC에 저장하고 `ledger.reels.{slug}.status = "retry"`와 마지막 지적을 남긴다.

## STEP 6. 저장·업로드·전달

1. 회차 폴더 `instagram\{날짜}\{slug}\`에 저장: `reel-final.mp4` · `reel-final_cover.jpg` · `caption.txt` · `script.json` · `build_hf_vars.py` · `om_index.html` · `hf_vars.json` · `reel-final_timeline.json` · `stills.jpg` · `concepts.md` · `images.json` · `post_text.txt` · `img\` · `tts\timing.json`.
2. WP 미디어 업로드(PC 셸). 파일 이름은 `reel-{slug}-final.mp4` · `reel-{slug}-cover.jpg`. 올린 뒤 주소가 200인지 본다.
```bash
B="$HOME/mnt/Claude"; cred(){ sed 's/^\xEF\xBB\xBF//' "$B/pw.txt" | grep -a "^$1=" | head -1 | cut -d= -f2- | tr -d '\r' | sed 's/^ *//;s/ *$//'; }
U=$(cred ONEANDZERO_WP_USER); P=$(cred ONEANDZERO_WP_APP_PASSWORD)
curl -s -u "$U:$P" -H "Content-Disposition: attachment; filename=reel-{slug}-final.mp4" -H "Content-Type: video/mp4" --data-binary @reel-final.mp4 https://0and1life.com/wp-json/wp/v2/media
curl -s -u "$U:$P" -H "Content-Disposition: attachment; filename=reel-{slug}-cover.jpg" -H "Content-Type: image/jpeg" --data-binary @reel-final_cover.jpg https://0and1life.com/wp-json/wp/v2/media
```
3. 전달 페이지: `handoff.json`을 만들고 `python3 make_dl_page.py {회차 폴더}/handoff.json`. 주소는 항상 `reel-dl-latest`, `caption_file`은 절대 경로. 페이지에 캡션 첫 줄이 있는지 확인한다.
```json
{"slug":"reel-dl-latest","title":"0and1life 릴스 저장 (최신)","items":[{"label":"{글 제목}","note":"{길이}초","video_url":"{영상 주소}","filename":"0and1life-reel-{slug}.mp4","caption_file":"{절대 경로}/caption.txt"}]}
```
4. 프로필 링크 페이지 카드: `hub_card.json`(`slug, title, date, category, thumb`=커버 주소, `ig_url`="", `points`=영상에서 답한 것을 짧게) → `python3 hub.py add {회차 폴더}/hub_card.json` → 8초 뒤 `/ig/`에 `o1-ig-card:{slug}`가 있는지 확인.
5. `ledger.reels.{slug} = {date, status:"handoff", caption1:"{캡션 첫 줄}", video_media_id, cover_media_id, dur, voice, blind:{점수}, series:"{이름 #번호}", next:"{예고한 글 slug 또는 빈 값}"}`. `caption1`이 있어야 다음 실행이 게시를 알아본다.
6. 정리: `python3 cleanup_reel_temp.py --days 3`. 휴지통을 지원하지 않아 보류된 파일은 지우지 않고 건수만 알린다.

## STEP 7. 알림과 실행 기록 (어떤 경로로 끝나도 한다)

PushNotification 1회. 아래 줄만 쓴다.
```
📱 인스타 릴스 {날짜} — {글 제목} 준비 완료 · {길이}초
답한 궁금증: {고른 질문 2~4개를 짧게}
캡션: {시리즈 이름 #번호} · {저장|공유|팔로우}
저장: https://0and1life.com/reel-dl-latest/
지난 편: {slug} 조회 {n} · 스킵 {n}% · 평균 {n}초
📝 글에 더하면 좋을 내용: {많이 묻는데 본문에 없는 질문 — 있을 때만}
확인할 것: {사용자가 정하거나 알아야 할 것이 있을 때만}
```
- 만들지 못했으면 첫 줄을 `⏸️ 인스타 릴스 {날짜} — {사유}`로 쓴다.

실행 기록 한 줄(`result`: 성공 · 부분 · 건너뜀 · 실패):
```bash
python3 - <<'PY'
import json, os, datetime
now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))
root = os.path.expanduser("~/mnt/Claude/control_tower/runs"); os.makedirs(root, exist_ok=True)
rec = {"routine": "8. 0and1life 인스타 릴스", "file": "Schd_0and1Life-Insta.md", "date": now.strftime("%Y-%m-%d"), "start": "{시작 HH:MM}",
       "end": now.strftime("%H:%M"), "result": "{결과}", "count": 0, "summary": "{60자 이내}", "warnings": []}
with open(os.path.join(root, now.strftime("%Y-%m") + ".jsonl"), "a", encoding="utf-8") as f: f.write(json.dumps(rec, ensure_ascii=False) + "\n")
PY
```

## 막혔을 때

| 상황 | 조치 |
|---|---|
| PC 연결 안 됨 · `pw.txt` 없음 | 중단하고 알림 |
| 인스타 연결(`ig.py`) 401·404 | 측정만 건너뛰고 영상 제작은 계속, 알림에 적기 |
| 렌더 도구 준비·렌더 실패 | 1회 다시 시도, 안 되면 `retry`로 남기고 알림 |
| Edge 음성 실패 | 1회 다시 시도, 안 되면 `retry`. 목소리 없는 영상은 전달하지 않음 |
| 주제 공식 이미지를 못 구함 | 블로그 이미지로 만들고 알림에 적기 |
| 전달 페이지 실패 | 알림에 영상 주소를 직접 적기 |
| PC 연결이 중간에 끊김 | 30초 뒤 1회 재시도, 안 되면 알림에 적기 |
