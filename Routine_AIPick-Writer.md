[루틴 : aipick-weekly — 네이버 블로그 ironeye 「먹어보고 따져본 리스트」 AI 리뷰분석 · **월·목 02:00** 실행 · 검색되는 질문·지금 뜨는 물건 고르기 → 답 근거 확인 → 제품·리뷰 수집 → 답글 N편(월 3 · 목 4 = 주 7편) → 임시저장 → 사용자가 하루 1편 발행]

v5.1 · 2026-12-29 · 잘 읽힌 글의 방식 되살리기: A 방법·비용 + B 제철 상황(사용자 지시 · 근거 `naver_blog\radar\20261229_상위글_지침대조.md`) · 작업 위치 `{CR}\naver_blog\` · v5.1 첫 적용 2026-12-31(목)

*월·목 02:00 트리거 1개(같은 프롬프트)가 STEP 0~9를 **한 세션에서 순서대로** 끝낸다. ⏰ **마감 06:50 KST**(사용자 PC가 08:00 전후 꺼진다) — 못 끝낸 STEP은 `run_state.json`에 남기고 STEP 8·9만 하고 끝낸다(다음 회차 STEP 0이 이어서 처리). 대기 루프마다 현재 시각을 확인한다. 중간에 끊기면 `run_state.json`을 보고 끊긴 STEP부터 잇는다.
날짜: 실행 시점의 실제 KST 날짜. `RUN = YYYYMMDD`.

🔢 **회차당 글 수 N = 월요일 3 · 목요일 4** (주 7편 = 매일 1편 발행분 · 2026-12-31 사용자 지시 · 수동 실행은 사용자가 말한 편수, 말이 없으면 3. 바꾸려면 이 줄만). A·B 배분은 가이드 0-1.
- **N편을 채우는 것이 이 루틴의 할 일이다.** 관문을 넘은 질문이 N개보다 적으면 관문을 낮추지 말고 **씨앗을 새로 뽑아 STEP 2를 다시 돈다**(추가 2번까지, 2-7). STEP 3~7에서 글이 빠지면 예비 질문으로 채운다.
- 그래도 모자라면 통과한 만큼 쓰고, 리포트 첫 줄과 알림 첫 문장에 `⚠️ {부족 n}편 부족 — {이유} · 비는 날 {MM/DD}`를 적는다. 실행 기록의 `result`는 `부분`이다(N편을 다 채워야 `성공`).

⚠️ **시험 중 — 규칙을 바꾸지 않는다**: v5.1은 가이드 6-0의 판정(v5.1 글 8편이 공개 후 5일을 채울 때)까지 그대로 돈다. 루틴은 판정표와 제안만 내고, 주제·글·편수 규칙을 스스로 바꾸거나 버린 방식(블루오션 관문 · 여/남 슬롯 · 짧은 글)을 섞지 않는다. 사용자가 지시하면 바꾼다.

⚠️ **역할 경계 — 이 루틴은 도구다.** 판정 기준·수치·품질 기준의 SSOT는 `naver_blog\AIPick-Writer.md`(이하 가이드)의 **본문(A ~ Phase 6)** 이다. **가이드 맨 뒤 '부록 K'는 12번·17번용이므로 읽지도 따르지도 않는다.** 이 루틴은 운영 절차와 실행 자산만 정의한다.
- ⛔ 가이드의 수치를 이 루틴에 복사하지 않는다. 조항 번호로만 참조한다.
- 상충이 발견되면 가이드를 따르고 STEP 9 리포트에 기록한다.

⚠️ **판단 원칙 — 모든 결정은 데이터로, 사실은 그대로**(2026-11-24 사용자 지시 · 가이드 A-3과 함께 이 루틴 전체에 적용)
- **결정마다 근거 데이터가 있어야 한다**: 질문 채택·탈락(STEP 2), 제품 선정·순서(STEP 3~5), 답의 숫자(STEP 4), 제목·태그(STEP 7) — 각각 어떤 파일·어떤 출처의 어떤 숫자로 정했는지 `radar\{RUN}.md` 또는 `meta.json`에 남기고 STEP 9 리포트에 적는다. 인상·짐작·"보통 그렇다"로 정하지 않는다.
- **데이터가 없으면 정하지 않는다**: 측정하지 못한 것은 `미관측`으로 적고, 추정으로 빈칸을 채우지 않는다. 근거가 약한 채로 진행했으면 리포트 ⚠️에 그대로 적는다.
- **사실 그대로 쓴다**: 숫자는 집계값 그대로(반올림 외 가공 금지). 리뷰가 갈렸으면 갈렸다고 쓴다(예: 정사이즈 95명·한 치수 크게 114명). 제품에 불리한 사실도 빼지 않는다. 글이 매끄러워지도록 결론을 한쪽으로 몰거나, 리뷰에 없는 이유를 지어 붙이지 않는다.
- **같은 것을 가리키는 숫자는 한 글 안에서 하나**: 같은 기준을 두 스크립트가 다르게 세었으면(예: `topic_counts.json`과 `tips.json`) 어느 쪽을 쓸지 정해 하나만 쓰고, 차이를 리포트에 적는다.
- **리포트도 사실 그대로**: 건너뛴 단계·실패·임시값·확인하지 못한 것은 숨기지 않고 적는다.

⚠️ **실행 환경**: Cowork 예약 작업 · **사용자 PC 필요**. 파이썬 `py -3.12`(Windows, 큐 서버가 실행).
- **연결 폴더 루트 `CR`** = `get_device_info.connectedFolders`의 첫 항목(2026-11-18 현재 새 PC `C:\Users\USER\Documents\Claude`, 이전 PC `C:\Users\win\Documents\Claude`). 이 문서의 모든 경로는 `CR` 기준이다. 사용자 이름(`win`/`USER`)을 경로에 박아 쓰지 않는다.
- 작업 폴더 `NB = {CR}\naver_blog`
- **실행 모드 판정(STEP 0 맨 앞)**: 도구 목록에 `mcp__remote-devices__device_bash`가 있으면 **셸 모드**(PC 셸 `$HOME/mnt/Claude/…`), 없으면 **브리지 모드**(아래 표). 어느 모드든 절차·판정·산출물은 같다.

| 할 일 | 셸 모드 | 브리지 모드(PC 셸 없음 — 새 PC 기본) |
|---|---|---|
| 파일 목록·존재·완료 확인 | `ls` | `device_list_dir` |
| 파일 읽기(JSON·md·로그) | `cat`·`sed` | `device_stage_files` → 클라우드 `/mnt/user-data/uploads/…`에서 Read/Bash (오래된 사본이면 다시 스테이징) |
| 파일 쓰기(작업 JSON·meta.json·labels·원고·run_state·현황표) | 셸에서 직접 | 클라우드 `/mnt/user-data/outputs/…`에 만들고 `device_commit_files`(stagedPath → `{CR}\…` 절대경로). 기존 파일 수정은 **스테이징 때의 `mtimeMs`를 `expectedMtimeMs`로** 넘긴다 |
| 대기(60초 간격) | `py -3.12 -c "import time; time.sleep(60)"` | 클라우드 Bash `sleep 60` → `device_list_dir`로 `run_done`·`tasks\done`·`result.json` 확인 |
| `scripts\*.py` 실행(분석·카드·점검·make_post 포함) | `python3 scripts\…` 직접 | **전부 큐 서버** `tasks\run\{RUN}_{이름}.json` ← `{"script":"analyze.py","args":["load","out\\{폴더}"],"timeout_sec":900}` → `tasks\run_done\` 확인(stdout_tail). 인자의 경로는 `NB` 기준 상대경로·백슬래시 |
| Claude가 직접 읽고 판단하는 단계(라벨링·제목·원고·카드 눈 확인) | 셸 | 필요한 파일만 스테이징해 클라우드에서 하고 결과 파일만 커밋 |
| 삭제 | 금지(문서 규칙) | 금지 — `device_commit_files`는 삭제를 못 한다. 큐 서버가 처리한 `tasks\run\*.json`은 서버가 지운다 |

- 브리지 모드에서 **큐 서버가 꺼져 있으면 아무 스크립트도 못 돌린다** → 아래 서버 확인 규칙대로 처리한다.
- 브리지 모드에서 스테이징은 한 번에 50개·파일당 400MB 이하. inbox 리뷰 원본(`naver_*.json`)은 Claude가 읽을 때만 스테이징하고, 집계는 스크립트(큐 서버)에 맡긴다.
  - `tasks\run\` — 루틴이 쓰는 **스크립트 실행 요청**(JSON `{"script":"naver_sr.py","args":["{RUN}"]}`). PC 셸(VM)은 외부망·localhost가 없고 브리지 모드에는 PC 셸 자체가 없으므로 **큐 서버(server.py)가 10초마다 읽어 Windows에서 `py -3.12 scripts\{script}`로 실행**하고 결과를 `tasks\run_done\{같은 이름}.json`(status·stdout_tail)에 쓴다. 허용 스크립트: `scripts\*.py` 전부(`_`로 시작하는 파일 제외 — 서버가 파일 존재로 동적 판정) + `ping` + `restart`(서버 자기 재시작, 코드 변경 반영)
  - `tasks\pending\` — 루틴이 쓰는 수집 작업(JSON). **업로더 확장이 1분마다** 읽어 커넥트·네이버 스토어·쿠팡 페이지에서 실행하고 결과를 `inbox\`에 넣은 뒤 `tasks\done\`로 옮긴다
  - `inbox\{RUN}_{n}_{제품군}\` — 수집 결과(`connect.json` · `naver_*.json` · `coupang_*.json` · `links.json`) + 사용자 수기 `links.txt`
  - `out\{RUN}_{n}_{제품군}\` — 원고 패키지 (`clip\`은 15번 루틴이 쓴다)
  - `upload_queue\{RUN}_{n}_{제품군}\` — 업로드 대기(확장이 이름순으로 5분 간격 **임시저장** — 발행은 사용자)
  - `radar\{RUN}.md` — 질문 관문표 · `run_state.json` — 이번 회차 진행 상태 · `현황표.md` — 글·실행 로그 · `scripts\` — 분석·카드 스크립트
- 확장·서버 상태 확인: 루틴은 localhost에 닿지 않으므로 **`upload_logs\{오늘}.log`의 최근 10분 내 기록**(서버 시작·/peek·/run 등)으로 살아 있는지 판단한다. 기록이 없으면 `tasks\run\{RUN}_ping.json`(`{"script":"ping"}`)을 써서 60초 안에 `run_done`이 생기는지로 확인. 서버가 꺼져 있으면 **STEP 2에서 멈추고** 리포트에 `⛔ 큐 서버 꺼짐 — 수집 대기`를 적고 종료한다. 다음 회차가 `tasks\done`을 보고 이어간다. **브리지 모드에서 서버가 꺼져 있으면** STEP 2 스크립트도 못 돌리므로 `run_state`만 그대로 두고 STEP 9 리포트 + PushNotification `⛔ 큐 서버 꺼짐 — {NB}\uploader\start_server.bat 실행·시작프로그램 등록 확인`을 보내고 끝낸다(ping 요청 파일은 남겨 둔다 — 서버가 켜지면 스스로 처리·삭제).
- PC 미연결(`get_device_info` 실패) → 아무것도 쓰지 않고 한 줄로 종료: `⏸️ PC 미연결 — 다음 실행에서 처리`. PC 셸만 없는 것은 미연결이 아니다 — 브리지 모드로 진행한다.

⚠️ **자격증명**: `{CR}\pw.txt`는 스크립트가 Windows에서 읽는다(루틴은 값을 보지 않는다). 값은 로그·리포트·파일에 출력 금지. SR: `NAVER_APIGW_KEY_ID/KEY`(API HUB) · 검색량: `NAVER_SA_CUSTOMER_ID/ACCESS_LICENSE/SECRET`(검색광고) · BT: 사이트 릴레이(`ONEANDZERO_WP_USER/APP_PASSWORD`, `X-O1-NKID/NKEY`). 없으면 해당 지표 `미관측`.

⛔ **금지**: 루틴이 직접 네이버·쿠팡에 접속하거나 글쓰기 화면을 조작하는 것(전부 확장이 한다). 기존 맛집 글·맛집 파이프라인 파일(`naver_blog\guides`, 맛집 `inbox`) 수정(가이드 A-5). inbox 원본 수정·삭제(복사본으로 작업). 사용자 폴더에 백업·이전 판 사본(`.bak`·`_backup` 등)을 만들지 않는다(2026-10-06 사용자 지시).

---

📅 **예약 설정**: aipick-weekly · 월·목 02:00(`CRON_TZ=Asia/Seoul 0 2 * * 1,4`) · 소요 2.5~4시간(3~4편) · 06:50 마감. 확장은 스케줄이 없고 1분마다 `tasks\pending`·`upload_queue`를 본다 — 그 시간에 **PC·크롬·큐 서버가 켜져 있어야** 한다. 끊긴 회차는 Cowork에서 **지금 실행**하면 이어진다.

---

STEP 0 — 준비 · 재개 판정 · 시험 성적

⓪ **실제 공개 글과 맞추기 (매 회차 가장 먼저)**: `python3 "$HOME/mnt/Claude/blog/tools/pub_plan.py" ironeye --new {N} --write`
   - 블로그 RSS로 공개된 글을 찾아 현황표의 `상태`(`공개(MM/DD)`)·`공개 예정일`(실제 공개일)·`공개 URL` 을 채우고, 남은 글의 예정일을 오늘 기준으로 다시 매긴다. 사용자는 **임시저장된 순서대로 하루 1편씩** 공개한다.
   - 이번 회차 새 글의 날짜는 출력의 `new_dates`·`new_mmdd` 만 쓴다. 현황표에 적힌 옛 예정일이나 요일표로 날짜를 계산하지 않는다. 글이 N편보다 적으면 앞에서부터 쓴다.
   - `stock` = 아직 공개 안 된 글(리포트에 편수와 마지막 날짜). `missed` 가 있으면 건너뛴 글로 보고 리포트 🙋 줄에 제목을 적는다.
   - 종료코드 3(RSS 못 읽음): 브리지 모드·네트워크 문제면 클라우드에서 `curl -s https://rss.blog.naver.com/ironeye.xml` 로 받아 PC에 두고 `--rss 파일` 로 한 번 더. 그래도 안 되면 큐 폴더 날짜 자리는 오늘 날짜로 넣고 `공개 예정일` 칸을 비운 뒤 리포트에 `⚠️ 공개일 미확인` 을 적는다. 추측한 날짜를 적지 않는다.
① `TODAY_KST`·`RUN` 확정. `NB` 존재 확인(없으면 폴더 구조·`현황표.md` 생성).
② `run_state.json` 읽기: `{run, step, groups:[{n, name, inbox, status}], started_at}`. `run == RUN`이고 `step < 9`면 **재개** — 그 STEP부터. 아니면 새 회차로 `{run: RUN, step: 0}` 기록. (각 STEP 끝에 `step`을 갱신한다.)
③ **지난 회차 뒷정리**: `upload_queue\`에 결과 없는 폴더(지난주 미업로드)가 있으면 리포트에 적고 그대로 둔다(확장이 켜지면 올라간다). `upload_posted\*\result.json`·`upload_queue\*\result.json`을 읽어 현황표 상태를 갱신한다(steps에 `카테고리 확인: {A-5 카테고리}`가 없거나 `⚠️ 카테고리 미반영`이면 상태를 `임시저장 · 카테고리 확인 필요`로 적고 리포트에 제목을 남긴다): `drafted` → `임시저장됨`, `draft_unknown` → `임시저장 확인 필요`, `failed`는 사유 요약. (구 방식 `posted`는 `비공개 업로드됨`+URL) `{RUN}_{n}_` 형식이 아닌 큐·게시 폴더와 작업(맛집 `{RUN}_F{n}_…`, 0and1life 수익 `REV_…` 등)은 다른 루틴 소관이므로 ③·④ 집계·보고에서 뺀다.
④ `tasks\done\`에 지난 회차 실패 작업이 있으면 리포트에 적는다(같은 작업 자동 재투입 금지, 연속 2회 실패면 "스니펫 선택자 점검 필요").
⑤ **색인 점검**(가이드 5-3): 현황표에서 상태 `공개`이고 공개 후 3일 이상 지난 글의 **제목 전체**를 `tasks\run\{RUN}_idx.json` ← `{"script":"idx_check.py","args":["{RUN}","{제목1}","{제목2}",…]}`로 조회한다(결과 `radar\{RUN}_idx.json`, 상위 30위 안 ironeye 글 여부). 30위 밖이면 리포트에 `⚠️ 검색 누락 의심: {제목}`을 적는다. **누락이어도 재업로드·삭제는 하지 않는다**(가이드 3-7). 실패면 `색인 미관측`.
⑥ **실적 대조(v3.5 · 가이드 6-1 · 2026-11-28 자동 수집)**: 14번 루틴(매일)이 쌓는 `radar\실적_일별.jsonl` 중 `radar\실적_대조.md`에 아직 없는 줄을 읽는다(이 루틴은 실적 화면을 직접 열지 않는다 — 14번 몫). 직접 실적마다 `post`·`rank`와 판매일(`date`) − 공개일(현황표·RSS)을 구해 현황표 `구매`·`수수료` 칸에 누적하고 `radar\실적_대조.md`에 표를 덧붙인다. `radar\실적_*.xlsx`(사용자가 가끔 저장)가 있으면 주문 시각까지 맞춰 본다. 마지막 `실적_일별.jsonl` 줄이 3일 넘게 오래됐으면 리포트에 `⚠️ 14번 실적 수집 멈춤`을 적는다. 글마다 `검색 순위 → 조회 → 클릭 → 구매` 네 칸 중 **처음 끊긴 칸**을 한 줄로 적고, 판매가 난 글은 왜 눌렀는지 한 줄로 남긴다.
⑦ **순위 재점검(v3.5 · 가이드 6-5 · 2주마다)**: `radar\*_rank_recheck.md` 중 가장 최근 것이 14일 이상 지났으면 이번 회차에 한다. 현황표의 공개 글마다 `out\{폴더}\meta.json`의 `title_kw`(v5.0부터는 질문 문구 또는 제품 표기)와 업로드 태그를 모아(중복 제거) `tasks\run\{RUN}_rk{nn}.json` ← `{"script":"idx_check.py","args":["{RUN}rk{nn}","{키워드1}",…]}` — **인자는 키워드 19개까지**(큐 서버가 args를 20개로 자른다 — 2026-11-27 확인) — 와 같은 묶음으로 `naver_sa.py`(`{RUN}rs{nn}`)를 넣는다. 끝나면 키워드마다 문서 수(`total`)·월간 검색량·우리 순위·공개 후 일수를 모아 가이드 6-5 표(문서 수 구간별 30위 안 비율, 공개 7일 이상만 따로)를 `radar\{RUN}_rank_recheck.md`에 쓰고 리포트 `📈` 줄에 요약한다. 기준선: `radar\20261127diag_rows.json`(2026-11-27).
⑧ **시험 성적(v5.1 · 매 회차)**: `python3 scripts\perf_5d.py job {RUN}` → 확장이 통계를 읽으면(`tasks\done\{RUN}_stat5d.json`, 보통 1~2분) `python3 scripts\perf_5d.py report {RUN}` → `radar\{RUN}_perf5d.md`. v5.1 글(A·B 따로)과 이전 글의 5일·6~28일 조회를 가이드 6-0 기준과 견준다. v5.1 글이 4편·8편을 채운 회차에는 6-0의 중간 확인·판정을 리포트 맨 앞에 적는다. 실패하면 `5일 조회 미관측`. `report`는 가장 최근 `radar\*_rss.xml`을 쓰므로 먼저 `tasks\run\{RUN}_rss.json` ← `{"script":"rss_fetch.py","args":["{RUN}"]}`를 넣는다.
⑨ **블로그 통계(2주마다 · 읽기 전용 · 가이드 6-2)**: `radar\*_stat.md` 중 가장 최근 것이 14일 이상 지났거나 없으면 한다. `tasks\pending\{RUN}_stat.json` ← `{"type":"naver_exposure","url":"https://blog.stat.naver.com/blog/daily/cv?blogId=ironeye&isIE8=false","inbox":"{RUN}_stat","fetch_urls":[…]}` — 전부 `https://blog.stat.naver.com/api/blog/` 아래 GET, 40개 이하: 최근 4주 `user/referer/search`·`user/referer/total`·`rank/cvContentPc`(각각 `?timeDimension=WEEK&startDate={월요일}&exclude=`) · 지난달 `user/demoCv?timeDimension=MONTH&startDate={YYYY-MM-01}&exclude=`. **아직 끝나지 않은 주는 0으로 나온다** — 0을 실제 값으로 적지 않는다. 주별 조회·통합검색 유입·유입 검색어 상위 20·성별·연령을 `radar\{RUN}_stat.md`에 적는다. **유입 검색어 가운데 물음 문구와 브랜드·부품이 든 말은 STEP 2 씨앗에 넣는다**(가이드 0-2 ⓪).

STEP 1 — 가이드 읽기

- `NB\AIPick-Writer.md`의 **처음부터 '부록 K' 바로 앞까지** 전부(`grep -n "^# 부록 K"`로 끝 줄을 찾는다) · `{CR}\blog\0and1Life-Writer.md`의 **5-6 문체**(가이드 3-5) · `현황표.md`(최근 8주 질문, 4주 제품군, 직전 10개 제목, 공개 글 목록). 가이드를 못 읽으면 아무것도 쓰지 않고 종료.

STEP 2 — 주제 고르기: A 방법·비용 / B 제철 상황 (가이드 Phase 0 · 가장 중요한 단계)

2-1. **씨앗 재료**
```
tasks\run\{RUN}_rank_f.json  ←  {"script":"naver_rank.py","args":["{RUN}","100","40","f","_f40"]}
tasks\run\{RUN}_rank_m.json  ←  {"script":"naver_rank.py","args":["{RUN}","100","40","m","_m40"]}
→ radar\{RUN}_rank_f40.json · radar\{RUN}_rank_m40.json (categories.{분야}.rows[]: keyword·rank_now·status)
```
- 신규·상승·30위 이내에서 제품군 낱말을 뽑고(브랜드는 제품군으로), WebSearch 1~2회로 앞으로 14일의 날씨·절기·행사를 확인해(출처 1개) 관련 낱말을 더한다. 가이드 0-4 달력과 ⑨의 유입 검색어도 본다. **씨앗 24~32개를 두 묶음으로**(큐 서버가 인자를 20개에서 자르므로 `{RUN}`·`{RUN}b`로 나눠 넣는다), 그중 설치·교체 씨앗(A)은 가이드 0-2 ①-1, 제철 씨앗(B)은 ①-2의 개수 이상. 가이드 0-6 제외.
- 인기검색어 실패면 `⚠️ 인기검색어 미관측`을 적고 나머지 재료로 채운다.

2-2. **질문 문구 + 검색량**
```
tasks\run\{RUN}_qpool.json  ←  {"script":"question_pool.py","args":["{RUN}","{씨앗1}","{씨앗2}",…],"timeout_sec":900}
→ radar\{RUN}_q.json · radar\{RUN}_q.md   (낱말 12개에 약 2분)
```
- **B 후보 검색량**: 제철 씨앗과 브랜드가 붙은 표기를 `tasks\run\{RUN}_sa.json` ← `{"script":"naver_sa.py","args":["{RUN}","{표기1}",…]}`로 잰다(인자 20개까지). 지난 `radar\*_sa.json`에 같은 낱말이 있으면 몇 배가 됐는지 적는다. 상황 낱말 후보 2~3개는 `_q.md`의 자동완성 문구에서 고른다(가이드 0-2 ④).
- A는 `_q.md`에서 가이드 0-2 ③에 맞는 물음만 남긴다. 씨앗과 상관없는 문구(예: 온풍기 → 환풍기)는 그 제품군으로 옮겨 읽는다. 가이드 0-5의 검색량·겹침 조건으로 거른 뒤 **후보 14~20개(A·B를 나눠)**를 `radar\{RUN}.md`에 적는다.

2-3. **독자·추세 확인**(가이드 0-3): 후보의 제품군을 `radar\{RUN}_sr_cands.json`에 `[["온풍기","디지털/가전"],…]`로 쓰고 `{"script":"naver_sr.py","args":["{RUN}"]}` → `radar\{RUN}_sr.json`. `trend` 글자가 아니라 **`TR40` 숫자**를 가이드 0-3(A)·0-5 B(B)의 하한과 견줘 걸린 후보는 뺀다. 미관측도 뺀다.

2-4. **답 빈틈**(가이드 0-5 A-3 · B는 빠진 정보를 찾는 용도로만)
```
tasks\run\{RUN}_serp.json  ←  {"script":"serp_top.py","args":["{RUN}","{질문1}","{질문2}",…]}
→ radar\{RUN}_serp.json (질문별 상위 15개의 제목·요약·날짜, 문서 수)
```
- 질문마다 상위 10개를 한 줄씩 판정해(`1위 답 있음: 월 3만 원 / 2위 답 없음: 제품 소개`) `radar\{RUN}.md`에 남기고 `answered_top10`을 센다. 상위 글에 **빠져 있는 정보**가 무엇인지도 적는다 — 그것이 이번 글의 새 정보(`meta.new_info`)다.

2-4b. **옛 글과 겹치는지 점검한다**(가이드 0-1 A-5 · 2026-12-31 사용자 지시 · 건너뛰지 않는다): 남은 후보를 모두 넣어 돌린다.
```bash
python3 scripts/dup_check.py {RUN} "{질문}={핵심 낱말},{다른 이름}" …      # 예: "스키장갑=장갑,글러브" "문손잡이 교체=손잡이,문고리"
```
- 먼저 `{"script":"rss_fetch.py","args":["{RUN}"]}` 결과(`radar\{RUN}_rss.xml`)가 있는지 본다. 9번·12번의 현황표, RSS 기록, `out\` 상품을 한 번에 읽어 `radar\글_장부.json`에 쌓고 대조하므로, 로컬에서 지운 글도 잡힌다(브리지 모드는 큐 서버로 실행).
- `[탈락]` 후보는 뺀다. `[확인]`은 옛 글과 묻는 것·답이 다를 때만 남기고 이유를 적는다. 판정은 관문표에 `중복` 칸으로 남긴다.

2-5. **답을 확인할 수 있는지 먼저 본다**(가이드 0-5 · 2-8): 남은 후보마다 WebSearch·WebFetch로 1차 출처를 찾아 가이드가 정한 수만큼 사실을 읽는다(회차 전체 웹 호출 100회 이내). 못 찾으면 탈락. 찾은 것은 바로 `radar\{RUN}.md`에 주장·URL·확인일로 적는다.

2-6. **커넥트 확인**(가이드 0-5 A-4 · B-5): 남은 상위 N+2개 질문의 제품군으로 `tasks\pending\{RUN}_{n}_connect.json` ← `{"type":"connect_search","keyword":"{제품군}","inbox":"{RUN}_{n}_{제품군}"}`. 60초 간격 최대 20분. 리뷰 300개 이상 상품이 가이드의 개수보다 적으면 탈락(최종 확인은 위생 처리 뒤).

2-7. 가이드 0-5의 **순서**대로 가이드 0-1의 배분에 맞춰 N개를 확정한다. **모자라면 쓰지 않은 분야·낱말로 씨앗을 새로 뽑아 2-1~2-6을 다시 한다(추가 2번까지, `{RUN}c`·`{RUN}d`).** B는 상황 후보를 함께 적어 두고 STEP 5에서 리뷰로 확정한다. 관문표(종류 · 질문 · 검색량 · TR40 · 답 있는 글 수 · 출처 · 제품 수 · 예상 수수료 · 통과/탈락 이유)를 `radar\{RUN}.md`에 남기고, 예비 2~3개는 `run_state.reserve`에 적는다. 확정이 0개면 STEP 8·9로 간다. `run_state.step = 2`, `groups[] = {n, name(제품군), post_type, question, volume, inbox, status}`.

STEP 3 — 제품·리뷰 수집

- 가이드 2-6으로 제품 3~5개를 고른다(예비 포함 · 고른 이유를 `radar\{RUN}_models_plan.json`에).
  ```json
  {"type":"connect_links","models":["{모델명}…"],"inbox":"{같은 폴더}"}
  {"type":"naver_collect","products":[{"name":"{커넥트 모델명}","url":"{product_url}"}],"inbox":"{RUN}_{n}_{제품군}","max_products":5,"max_pages":40}
  ```
  파일명 `tasks\pending\{RUN}_{n}_{links|naver}.json`. 쿠팡 수집은 하지 않는다(가이드 1-2).
- `naver_collect`는 상품 JSON API(originProductNo 기반)로 모델당 최대 1,800개를 받는다. `connect_links`는 커넥트 상품 검색 → 카드의 '링크 복사' → 클립보드 훅으로 전용 URL을 잡는다(15/15 성공 실적).
- **리뷰 API 419 대응(v3.9 · 2026-12-08 사용자 지시 · 12번과 같은 규칙)**: 네이버가 리뷰 목록 요청(`/n|i/v1/contents/reviews/query-pages`)에 새 헤더(`x-client-version`·`x-client-rtk`·`x-client-rts`·`x-client-lct`·`x-service-type`)를 요구하면서, 확장이 그 헤더 없이 직접 부르면 `419`로 거절된다(2026-12-08 12번에서 실측). 확장(`naver_blog\uploader\aipick-extension\``collect.js` → `background.js`의 `aipick-main-reviews`)은 직접 호출이 실패하면 상품 페이지에서 리뷰 탭 → **'리뷰 전체보기' 팝업** → '최신순'을 눌러 **페이지가 보내는 요청(주소·헤더·본문)을 잡아 같은 방식으로** 페이지를 넘겨 받는다(요청 간격 0.9~1.6초 — 빠르게 넘기지 않는다). 판정: 로그에 `리뷰 API 419`가 찍혀도 같은 상품의 `페이지 경유 리뷰: {"ok":true,…}` 줄이 있으면 정상이다(결과 파일 `via: "page"`). 둘 다 실패(`"ok":false`)면 같은 작업을 다시 넣지 않고, 그 줄의 `why`·`area`·`seen`을 리포트 ⚠️에 적고 PushNotification으로 알린다 — 네이버 화면 구조가 또 바뀐 것이므로 확장 선택자 점검이 필요하다.
- `max_pages 40` = 모델당 리뷰 최대 약 1,200개(v4.0 — 페이지 경유 수집은 상품당 약 2분, 60페이지는 3분 · 24개월 위생 뒤 하한 300을 넘기에 충분). 상품에서 10분 넘게 다음 로그가 없으면 멈춘 것이다 — `uploader\aipick-extension\background.js`의 수정 시각을 바꿔(`touch`) 확장을 리로드하면 다음 상품으로 넘어간다. 더 필요하면 이 숫자만 바꾼다(수집 시간이 비례해 늘어난다).
- **대기**: 60초 간격, 최대 100분(06:50 마감이 먼저면 그때 중단). 상품당 약 2분. 기다리는 동안 STEP 4를 한다. **수집이 모두 끝나기 전에는 업로드 큐에 넣지 않는다**(수집과 겹치면 제목 입력이 실패한다 — 2026-12-14).
- 위생 처리(가이드 2-1) 뒤 300개 이상인 제품이 모자라면(A 2개 · B 3개) 다음 상품을 추가 투입한다(최대 2회). **추가 `connect_links`는 `links.json`을 새로 쓰므로** 이미 받은 모델명도 함께 넣는다. 그래도 모자라면 예비 질문으로 바꾸거나 그 글을 뺀다.
- 큐 서버 스크립트는 `tasks\run`의 파일을 **이름순으로 한 묶음씩** 처리한다. 급한 작업은 긴 작업(순위 재점검 등)보다 먼저 넣는다.
- `run_state.step = 3`.

STEP 4 — 답 만들기 (가이드 2-8 · 3-2e ①~③)

- 글마다 ① 답 한 문장 ② 그 답의 근거·계산 ③ 상황이 달라지면 답이 어떻게 바뀌는지를 먼저 쓴다. **A는 제품과 리뷰를 보기 전에** 이 부분만으로 질문이 풀려야 한다. **B는** STEP 5의 상황 집계가 끝난 뒤 공식 자료와 합쳐 답을 쓴다.
- 계산은 셸에서 코드로 하고 식을 남긴다. 쓴 숫자와 출처를 `out\{폴더}\facts_allow.json`(가이드 2-8 ② 형식)에 적는다. 출처 페이지를 다시 열어 숫자를 한 번 더 대조한다.
- `meta.json`: `"layout":"v5.1"` · `"post_type":"A"|"B"` · `"question":{"phrase":"{질문 문구 | B는 제품 표기}","volume":n,"answered_top10":n,"tr40":n}` · B는 `"situation":{"text":"{상황}","n":n,"share":n(%),"products":n}` 추가 · `"title_kw":"{phrase와 같은 값}"` · `"new_info":"…"`. 측정값은 `radar` 파일의 값 그대로 적는다.

STEP 5 — 리뷰 분석 (답을 뒷받침할 만큼만)

- `out\{RUN}_{n}_{제품군}\`에 `data\`(원본 복사) · `models.json`(key·name·short·connect_pid·price_won·commission_pct·link·connect_reviews — key 순서 = 글 안 순서) · `meta.json`을 만든다. 쓰지 않는 예비 리뷰 파일은 `_excluded\`로 옮긴다. 옛 회차의 `scripts\_setup_out_1224.py`·`_pipe1224.py`·`_hyg1224.py`·`_g1224*.py`를 날짜만 바꿔 본보기로 쓴다.
- **상품 겹침 점검**(가이드 0-1 A-5): `python3 scripts/dup_check.py {RUN} --models out/{폴더}` → `바꾼다`가 나온 상품은 다른 상품으로 바꾸고, 바꿀 것이 없으면 예비 질문으로 넘어간다.
- `analyze.py {폴더} sample` → `autolabel.py` → `analyze.py {폴더} final` → `topic_counts.py {폴더} topic`. `meta.topics`의 정규식은 **질문에 바로 이어지는 것**(예: 전기세 · 요금 · 소비전력 · 온도)을 먼저 넣고, 부정 표현("안 무겁다")이 반대로 세지지 않는지 표본 10개를 읽어 확인한다.
- **B의 상황 확정**(가이드 0-5 B-3): 후보 상황마다 실을 제품의 리뷰 수·비율·제품 수를 `topic_counts.json`에서 읽어 하한을 넘은 것 가운데 가장 많은 것으로 정하고 `meta.situation`에 적는다. 모두 못 넘으면 예비 주제로 바꾸거나 그 글을 뺀다. 하한을 낮추지 않는다.
- 제품별 이유는 **세 제품을 같은 정규식으로 센 표**에서 그 제품에만 많은 것을 고른다(가이드 2-6).
- `tips.py`(scan → count)·`findings.py`는 돌린다(15번 클립이 읽는다). 글에는 질문과 이어지는 것만 골라 꿀팁 블록(가이드 3-2e ⑤)에 쓴다.
- 제품 순서를 정하고 `meta.pick_order`·`meta.pick_basis`를 적는다(가이드 2-6).

STEP 6 — 이미지 (가이드 Phase 4)

- `tasks\run\{RUN}_img{n}.json` ← `{"script":"fetch_images.py","args":["out\\{폴더}"]}` → 끝나면 `{"script":"fetch_gallery.py","args":["out\\{폴더}","inbox\\{inbox}"]}`. 두 작업을 동시에 넣지 않는다.
- `scripts\_contact.py out\{폴더}`로 모아 보고 컷을 고른다. **링크한 제품이 맞는지** 대표 이미지와 견준다.
- `meta`에 `thumb_q`(질문 두 줄, `|`로 나눔) · `thumb_sub` · `charts`(답을 보여 주는 막대) · `others`(2·3번째 제품 — 선택, 없으면 그 카드만 만들지 않는다) → `cards_info.py out\{폴더}`. 본문에는 `info0_thumb.png`만 쓴다.
- **정보 그림 1~2장**(가이드 Phase 4): `meta.figs`(형식은 `info_fig.py` 머리말)를 쓰고 `python3 scripts\info_fig.py out\{폴더}`. 치수 표시도처럼 모양이 필요하면 클라우드에서 SVG로 그려 `device_commit_files`로 `cards\`에 넣는다. `captions.json`에 `label`을 적고, 스펙에서는 첫 답 아래 `"img"`, 소제목 아래 `sections[].img`로 넣는다. 제품 뒤로 보낼 설명은 `"after"`. 본보기: `scratch_1229\spec51_1b.json`.
- `captions.json`: 썸네일 `{"label":"","alt":"","mark_delete":true}` · 제품 사진 `label` = `<pn>제품명</pn>` 또는 `① 이유 · <pn>제품명</pn>`, `alt`는 비움. 썸네일과 사진을 전부 열어 확인한다.

STEP 7 — 원고 · 점검 · 업로드

7-A. **원고**: `scratch_{MMDD}\spec50_{n}.json`(형식은 `_gen_post_v50.py` 머리말) → `python3 scripts\_gen_post_v50.py out\{폴더} scratch_{MMDD}\spec50_{n}.json`. 가이드 3-1·3-2e·3-5·3-6. 초안 뒤 `{CR}\skills\ROUTINE-SKILLS.md`의 스킬 패스 H를 거친다(줄바꿈·인용·숫자는 보존). `제목.txt` · `태그.txt` · `태그_주제.txt` · `카테고리.txt` · `주제.txt`를 쓴다.
7-S. **글 끝 컬렉션 블록**(가이드 3-4b): `python3 scripts\shop_block.py out\{폴더}`. 원고를 다시 만들면 다시 돌린다. `처음 보는 제품군`으로 멈추면 `shop_block.py list`로 기준을 보고 `--no {번호}`(맞는 것이 없으면 `--no 0`). 블록 글자를 손으로 고치지 않는다. 고른 번호는 11번이 이어받는다.
7-B. **점검**: `python3 scripts\check_v50.py out\{폴더}` + 가이드 Phase 5의 사람 눈 확인 목록 전부. `check.py`는 옛 형식용이므로 쓰지 않는다. 통과 전에는 큐에 넣지 않는다.

7-B2. **휴대폰 화면 확인**(가이드 Phase 5): `python3 scripts\make_post.py out\{폴더} scratch_{MMDD}\m{n}` → `python3 scripts\mobile_preview.py html scratch_{MMDD}\m{n} scratch_{MMDD}\m{n}.html` → 그 html과 `scripts\mobile_preview.py`를 `device_stage_files`로 클라우드에 올려 `python3 mobile_preview.py shot {html} /tmp/s` → 출력(넘침·꺾인 줄)과 캡처 `m0.png`부터 끝까지 Read로 본다. 걸리면 고치고 7-B부터 다시. 캡처를 못 했으면 리포트에 `⚠️ 휴대폰 화면 미확인`을 적는다.

7-C. **업로드 큐 넣기** — 7-B·7-B2를 통과했을 때만.
- 대상: `upload_queue\{RUN}_{n}_{제품군}_{공개예정일MMDD}\` (확장이 **이름순**으로 5분 간격 **임시저장** — 발행은 사용자가 예정일 아침에 임시저장함에서 수기로)
- `python3 scripts\make_post.py out\{폴더} upload_queue\{RUN}_{n}_{제품군}_{공개예정일MMDD}` — `post.json`: `title`·`category`(A-5 표기, 업로더가 기호 차이 무시·반영 검증)·`tags`·`visibility: draft`(기본값)·`blocks`(`html`(style_html.py로 가독성 스타일 적용 + `<table>`→세로 비교 목록 변환, 가이드 3-2) / `image`{file, alt, label} / `link`{url}). 본문에 쓰인 이미지를 같은 폴더로 복사하고, `발행정보.txt`(제목·카테고리·태그 한 줄씩 — 확인·예비용)를 같은 폴더와 `out\{폴더}\`에 쓴다. `--private`(비공개 발행)는 쓰지 않는다.
- **임시저장 때 카테고리 선택 필수(2026-10-15 사용자 지시, 가이드 3-7)**: 확장은 저장 전에 발행 레이어를 열어 `post.json`의 `category`(A-5 하위 카테고리)를 고르고 태그 5개를 넣은 뒤, **카테고리 버튼에 그 이름이 보이는지 확인**하고 '발행'은 누르지 않고 레이어를 닫은 다음 '저장'을 누른다. 확인이 안 되면 `result.json` steps에 `⚠️ 카테고리 미반영`을 남긴다. 기본 카테고리(식당 등 맛집 하위)로 저장된 AI 리뷰분석 글은 실패로 본다.
- 큐 폴더명은 **항상 새 이름**(확장이 처리한 폴더명을 기억한다). 재시도(`_v2` 접미사)는 **임시저장이 실패(`failed`)했을 때만**. 이미 발행된 글은 어떤 이유로도 다시 큐에 넣지 않는다(재업로드·삭제 금지 — 고칠 점은 리포트에 적고 사용자가 편집기에서 수정, 가이드 3-7). 잠가 둘 폴더는 `_`로 시작.
- 전용 링크는 `links.json`(확장 결과) → `links.txt`(사용자 수기) 순으로 치환. 자리표시(`[커넥트 링크:`)가 남은 원고는 큐에 넣지 않고 `out\`에만 둔다(다음 회차 STEP 0에서 `links.txt`가 생겼으면 치환 후 큐에 넣는다).
- 넣은 뒤 `post.json` 재검증: ① JSON 파싱 ② 이미지 전부 존재 ③ 제목·카테고리·태그 비어 있지 않음 ④ 자리표시 없음. 실패하면 `upload_queue\_hold\…`로 옮기고 사유 기록.

7-D. **업로드 결과 자동 재확인**(가이드 3-7 v3.0 — 사용자에게 넘기는 일은 삭제·발행뿐)
- 큐에 넣은 뒤 `upload_queue\{폴더}\result.json`이 생길 때까지 60초 간격 최대 12분 기다린다(확장은 5분 간격, 다음 글 작업과 병행해도 된다 — 단 마감 06:50 전).
- `status: drafted`이고 steps에 `링크 카드 {n}/{n} OK`(n = 제품 수 + 크리에이터샵 1) **그리고** `카테고리 확인:`이 있어야 성공. `편집기 본문 앞부분`이 `제목 / 사진 설명을 입력하세요. / ❝ …` 순이어야 한다(그 사이에 `▽`·`▼`·`한눈에` 줄이 있으면 썸네일 표식이 남은 것 — 리포트에 적고 사용자가 편집기에서 그 줄을 지운다, 재큐 사유 아님). `주제 확인:`도 있어야 하며 없으면 `⚠️ 주제 미반영`을 리포트에 적는다(가이드 A-5 주제). 아니면 ① 원인을 본다(앵커 문단 없음 → 원고의 가격 줄 확인, 카테고리 미반영 → `카테고리.txt` 표기) ② 고친 뒤 **새 큐 이름**(`_v2`, `_v3`…)으로 다시 넣고 다시 기다린다(최대 2회) ③ 이전 임시저장분은 리포트 "🗑 삭제 필요" 줄에 제목을 적는다(삭제는 사용자).
- 태그가 `화면 0개`면 리포트에 `⚠️ 태그 미확인(업로더 점검 필요)`을 적는다(재큐 사유는 아님).
- `status: failed`면 가이드 3-7 재시도 규칙대로 `_v2`.

- **샵 카드만 실패한 경우**: 크리에이터샵 카드 1개만 빠졌고 오류에 적힌 줄이 `크리에이터샵에서` 하나뿐이면 성공으로 보고 **다시 저장하지 않는다**(임시저장이 겹쳐 쌓이는 것을 막는다). 리포트 ⚠️에 `샵 링크 카드 실패: {제목} — 글 끝에 샵 주소를 직접 넣어 주세요`를 적는다. 상품 카드가 하나라도 빠졌으면 위 재시도 규칙대로 한다.

글마다 STEP 4~7을 돌리고, 끝날 때마다 `run_state.groups[n].status = queued|hold|skipped`로 갱신한다.

STEP 8 — 현황표 갱신

- 편당 1행을 `## 글 목록` 표 끝에 더한다(열 구성은 그대로). `채점` 칸에는 `v5.1-{A|B} · {문구} 월 {n} · TR40 {n} · 답 있는 글 {n}/10 · {B: 상황 {낱말} {n}명} · 출처 {이름들} · 새 정보 {한 줄}`, `형식` 칸에는 `답글`. 상태는 `임시저장됨`(7-D 확인 뒤) 또는 `큐 대기`.
- 공개 상태·공개일·URL은 STEP 0 ⓪의 `pub_plan.py`가 채운다. **글이 모두 임시저장된 뒤 리포트 직전에 같은 명령을 `--new 0 --write`로 한 번 더 돌려** 예정일을 확정하고, 리포트의 날짜는 이 출력을 쓴다.
- `## 실행 로그`에 한 줄. `run_state.step = 8`(11번 루틴이 이 값을 보고 시작한다).

STEP 9 — 리포트 (SendUserMessage로 전송 + PushNotification 1회) — 사실 그대로, 건너뛴 것·실패·미관측을 숨기지 않는다

```
📝 AIPick — {TODAY_KST} ({월|목}) · {n}편 / 목표 {N}편 · 소요 {n}분 {· 모자라면 ⚠️ {부족 n}편 부족 — 이유 · 비는 날}
📏 시험 성적(가이드 6-0): v5.1 A {n}편·B {n}편 5일 조회 평균 {n}·중앙 {n}·7회↑ {n}편 · 6~28일 10회↑ {제목/없음} {· 4편 중간 확인 / 8편 판정: 성공·절반·실패와 제안}
❓ 채택: ① [{A|B}] {질문} 월 {n}회 · TR40 {n} · 답 있는 글 {n}/10 · {B: 상황 리뷰 {n}명} · 우리가 새로 넣은 정보 {한 줄} → {공개 예정일} · ② …
🚫 탈락: {질문 — 이유(검색량/추세/답 확인 불가/빈틈 없음/상황 리뷰 부족/제품 없음/겹침)} …  (후보 {n}개 중)
🔗 답의 출처: {글마다 출처 이름과 URL}
🛒 제품: {글마다 순서와 고른 기준 · 예상 수수료}
✅ 점검: {편별 통과/불통과} · 본문 {n}자 · 첫 제품까지 {n}줄 · 휴대폰 화면 {확인/미확인}
📤 업로드: {편별 링크 카드 n/n · 카테고리 · 태그} · 재큐 {n}회 · 보류 {이유}
💰 실적: 클릭 +{n} · 직접 판매 {n}건 · 예상 수익 +{n}원 · 처음 끊긴 칸 {…}
🔍 색인 {30위 안 n/n} · 📈 순위 재점검(한 회차만) · 👥 통계(한 회차만)
📦 재고: 아직 공개 안 된 글 {n}편(마지막 {날짜})
🗑 삭제 필요(사용자): {없음 / 제목}
🙋 하실 일: 예정일 아침 1편씩 발행(태그·주제 확인) {+ 그 밖}
⚠️ 특이사항: {없음 / 내용}
```

---

⚠️ 전제조건

| 항목 | 조건 |
|---|---|
| 실행 위치 | 사용자 PC(`{CR}`) 연결(셸 또는 브리지 모드). 월·목 02:00~06:50에 PC·크롬·큐 서버가 켜져 있어야 한다 |
| 스크립트 | `question_pool.py`(질문 후보) · `serp_top.py`(답 빈틈) · `_gen_post_v50.py`(원고) · `check_v50.py`(점검) · `perf_5d.py`(5일 조회) · 나머지는 기존 것 |
| 네이버 API | 검색광고(`NAVER_SA_*`) · API HUB(`NAVER_APIGW_*`) · 사이트 릴레이. 없으면 그 지표는 `미관측`. **검색량이 미관측이면 그 질문은 채택하지 않는다** |
| 서버 실행기 | `server.py`가 `tasks\run\`을 읽어 Windows에서 실행. 새 PC는 Python 3.12·의존 패키지·`start_server.bat` 시작프로그램·확장 로드·네이버 로그인이 필요하다. 서버 코드 변경은 `{"script":"restart"}` |
| 발행 | 임시저장까지만. 발행은 사용자. 발행된 글의 재업로드·삭제 금지 |

클립 영상은 15번 루틴(`Schd_NaverClip.md`)이 만든다. 이 루틴은 만들지 않는다.

---

## 🧾 마지막 STEP — 실행 기록 한 줄 (관제탑용 · 2026-10-12 추가)

이 루틴이 **어떤 경로로 끝나든**(정상 완료 · 대상 없음 · 조기 종료 · 오류 · 마감 중단) 끝내기 직전에 반드시 아래 한 줄을 남긴다. 관제탑이 이 기록으로 실제 성공·실패를 보여 준다. 실행을 시작할 때 KST 시각(HH:MM)을 기억해 둔다. 이 루틴은 **STEP 9 리포트를 보낸 직후** 남긴다.

- 위치: `{CR}\control_tower\runs\YYYY-MM.jsonl` (셸 모드: PC 셸 `$HOME/mnt/Claude/control_tower/runs/`, 없으면 만든다 / **브리지 모드**: 그 파일을 `device_stage_files`로 가져와 클라우드에서 아래 코드의 `root`를 스테이징 폴더로 바꿔 한 줄 덧붙이고, `device_commit_files`에 스테이징 때 `mtimeMs`를 `expectedMtimeMs`로 넘겨 같은 경로에 쓴다(파일이 없으면 새로 만든다). 같은 날 같은 결과 줄이 이미 있으면 덧붙이지 않는다)
- 한 회차에 한 줄만 덧붙인다. 기존 줄은 고치거나 지우지 않는다.
- `result`: `성공`(할 일을 다 함) · `부분`(일부만) · `건너뜀`(대상 없음) · `실패`(오류·마감)
- `count`: 이번 회차에 업로드 큐에 넣은 글 수(코드의 `0`을 그 수로 바꾼다). 없으면 0
- `summary`: 60자 이내 한 줄 / `warnings`: 사용자가 봐야 할 것만, 없으면 빈 목록
- 자격증명 값·URL 쿼리스트링은 넣지 않는다.

```bash
python3 - <<'PY'
import json, os, datetime
now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))
root = os.path.expanduser("~/mnt/Claude/control_tower/runs")
os.makedirs(root, exist_ok=True)
rec = {"routine": "9. aipick-weekly", "file": "Routine_AIPick-Writer.md",
       "date": now.strftime("%Y-%m-%d"), "start": "{시작 HH:MM}",
       "end": now.strftime("%H:%M"), "result": "{성공|부분|건너뜀|실패}",
       "count": 0, "summary": "{한 줄 요약}", "warnings": []}
with open(os.path.join(root, now.strftime("%Y-%m") + ".jsonl"), "a", encoding="utf-8") as f:
    f.write(json.dumps(rec, ensure_ascii=False) + "\n")
PY
```
