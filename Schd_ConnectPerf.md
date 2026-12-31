[루틴 : 14. 쇼핑 커넥트 실적 수집 — 9번 「먹어보고 따져본 리스트」(ironeye) · 12번 「어차피 사 줄 거면」(wishnote_) · 매일 01:47 · 브랜드 커넥트 '판매 실적' 화면의 전체 누적을 읽어 전날과의 차이로 일자별 클릭·판매를 쌓고, 네 블로그의 최신 숫자를 「수익 연구소」 문서에 넘긴다]

## 0. 하는 일과 하지 않는 일

- **하는 일**: 두 블로그의 판매 실적 화면을 하루 한 번 읽어 저장한다. 화면은 하루 한 번 전날까지 갱신되므로(`최근 업데이트`), 매일 읽어 앞 날과 비교하면 **어느 날 어떤 상품이 몇 개 팔렸고 클릭이 몇 번 늘었는지** 하루 단위로 남는다. 팔린 상품이 어느 글의 몇 위 상품인지도 붙인다. 01:47에는 네이버가 아직 전날을 반영하지 않아 보통 이틀 전까지가 읽힌다 — 정상이며, 다음 날 실행에서 판매일 그대로 남는다.
- **하지 않는 일**: 화면에서 '전체 누적'·'조회하기' 말고는 아무 버튼도 누르지 않는다(엑셀 다운로드·정산 신청 등 금지). 글·상품·링크를 바꾸지 않는다. git 커밋, 삭제, 자격증명 출력 금지.
- 결과를 쓰는 곳은 각 블로그의 `radar\` 와 「수익 연구소」 문서의 `자료 G` 표(STEP 2) 뿐이다. 9번·12번 루틴은 이 파일들을 **읽기만** 한다(9번 STEP 0 ⑥ · 12번 STEP 0 ⑪).

## 1. 경로

`CR` = 연결 폴더 루트(PC 셸에서 `$HOME/mnt/Claude`). `NB` = `{CR}\naver_blog`, `KB` = `{CR}\kids_blog`.

| 블로그 | 스크립트 | 확장(작업함) | 결과 |
|---|---|---|---|
| 9번 ironeye | `NB\scripts\perf_dashboard.py` (스페이스 1001760143114976) | aipick-extension · `NB\tasks\pending` · 큐 서버 8765 | `NB\radar\실적_{RUN}.json` · `실적_누적_{갱신일}.json` · `실적_log.jsonl` · **`실적_일별.jsonl`** |
| 12번 wishnote_ | `KB\scripts\perf_dashboard.py` (사본 · 스페이스 1019624415918464) | kidspick-extension · `KB\tasks\pending` · 큐 서버 8766 | `KB\radar\` 같은 이름 |

- `RUN` = 실행 날짜 KST `YYYYMMDD`.
- `실적_일별.jsonl` 한 줄 = `{date: 화면 갱신일, from: 앞 갱신일, days, clicks: 늘어난 클릭, orders: 늘어난 주문, sales: [{name, store, units, revenue, direct, post, rank}]}`. `days`가 2 이상이면 그 기간 합이다(하루 이상 못 읽은 경우).

## STEP 1. 블로그마다 읽기 (9번 → 12번 순서)

PC 셸(`mcp__remote-devices__device_bash`)에서 블로그 폴더(`NB` 또는 `KB`)로 가서:

1. **확장 확인**
   - 9번: `NB\upload_logs\{오늘}.log`에 10분 안의 기록이 있으면 연결된 것이다. **기록이 없거나 오래돼도 여기서 멈추지 않고 ②로 간다** — 확장은 작업을 처리하면서도 로그를 남기지 않을 때가 있으므로, 연결 여부는 ③(작업이 5분 안에 처리되는지)으로 최종 판정한다. 이 경우 경고로 적지 않는다. 9번 서버는 사용자가 켠다(이 루틴이 켜지 않는다).
   - 12번: `KB\upload_logs\heartbeat.txt` 시각이 3분 안이면 연결된 것이다. **3분이 넘었으면 서버가 꺼졌는지 따로 따지지 않고 둘 다 넣는다**: `NB\tasks\run\{RUN}_kids_server.json` ← `{"script":"kids_server_start.py"}`(켜져 있으면 그대로 둔다) · `KB\tasks\run\{RUN}_kick.json` ← `{"script":"open_write_tab.py","args":["Profile 1"]}`(wishnote_ 프로필 크롬을 깨운다). 그 뒤 heartbeat가 새로 찍힐 때까지 최대 2분 기다린다.
2. `PYTHONDONTWRITEBYTECODE=1 python3 scripts/perf_dashboard.py queue {RUN}` → `tasks\pending\cshop_{RUN}_perf{HHMM}.json`이 들어간다.
3. 10초 간격으로 그 파일이 `pending`에서 사라질 때까지 기다린다(최대 5분). 사라지면 연결 정상이다. 안 사라지면 그 블로그는 실패로 기록하고 다음 블로그로 간다 — 9번은 `⛔ 서버 꺼짐 또는 확장 응답 없음`(①의 로그도 조용했으면 그 사실을 함께 적는다), 12번은 `⛔ 확장 응답 없음`. 작업 파일은 남겨 둔다 — 켜지면 처리된다. 다음 날 다시 읽으면 2일 합으로 남는다.
4. `PYTHONDONTWRITEBYTECODE=1 python3 scripts/perf_dashboard.py parse {RUN}` → 출력의 `💰`·`📅` 줄을 적어 둔다.
   - `⛔ 판매 실적 화면 글자가 없음`이면 로그인이 풀렸거나 화면이 바뀐 것이다 → 리포트에 적는다.
   - `(화면이 아직 … 그대로)`면 네이버가 아직 갱신하지 않은 것이다 — 정상, 기록만 한다.

PC 셸이 없으면(브리지 모드) 같은 명령을 각 블로그의 큐 서버 `tasks\run\{RUN}_perf_queue.json` ← `{"script":"perf_dashboard.py","args":["queue","{RUN}"]}` · `…_perf_parse.json` ← `{"script":"perf_dashboard.py","args":["parse","{RUN}"]}`로 넣고(`parse`는 `pending`이 빈 것을 `device_list_dir`로 확인한 뒤), `tasks\run_done\` 결과(stdout_tail)를 읽는다.

## STEP 2. 「수익 연구소」 문서에 숫자 넘기기

매일 18:30 클라우드에서 도는 연구 작업은 PC 파일을 못 읽는다. 그래서 여기서 숫자를 문서로 옮긴다. **STEP 1이 실패한 날에도 한다**(있는 파일의 마지막 값과 기준일이 적힌다). 수동 재조회 때도 한다.

1. `{CR}` 에서 `PYTHONDONTWRITEBYTECODE=1 python3 blog/tools/revenue_digest.py` → 마크다운 표 하나가 나온다. 표의 글자와 숫자를 고치거나 더하지 않는다. `자료 없음` 줄도 그대로 둔다.
2. Claude Docs 도구(`read` · `update`, 안 보이면 ToolSearch)로 문서 `9f7ba18b-ffe2-4dd2-a40b-12ab31d55fdd`(본문 node `99749e01-f6dd`, engine `prose`)의 outline을 읽는다 → 제목 `자료 G. 매일 새벽 갱신되는 숫자` 바로 아래 **표의 id · h · rev** 를 얻는다.
3. `update` 한 번: `{"op":"replace","target":{"kind":"blocks","ids":["{표 id 전체}"]},"ifHash":"{h}","ifRev":{rev},"with":{"from":{"kind":"inline","content":"{1의 표}"},"as":"markdown"}}`. **표 말고 다른 곳은 고치지 않는다.** 제목이나 표가 없으면 새로 만들지 않고 `warnings` 에 적는다.
4. 거절되거나 도구가 없으면 한 번만 다시 하고, 그래도 안 되면 `warnings` 에 `수익 연구소 갱신 실패: {사유}` 를 적고 넘어간다. 이것 때문에 `result` 를 바꾸거나 알림을 보내지 않는다. 단, 실행 기록에서 3일 연속 실패면 STEP 3 알림에 한 줄 적는다.

## STEP 3. 알림

- **새 판매가 있어도 알림을 보내지 않는다.** 판매 내역은 `실적_일별.jsonl`과 STEP 4 실행 기록(`count`·`summary`)에만 남긴다.
- 둘 다 정상이면 알림을 보내지 않는다(조용히 기록만).
- **실패할 때만** 알림 1회: 둘 다 실패했거나, 같은 블로그 또는 STEP 2가 3일 연속 실패하면 `⛔ 14. 실적 {날짜} — {블로그} 실적 화면을 못 읽음: {사유}`(STEP 2 쪽이면 `수익 연구소 문서 갱신 3일 연속 실패: {사유}`).

## STEP 4. 실행 기록 한 줄

`{CR}\control_tower\runs\YYYY-MM.jsonl`에 9번 루틴과 같은 형식으로 한 줄을 덧붙인다: `{"routine":"14. 쇼핑 커넥트 실적 수집","file":"Schd_ConnectPerf.md","date":…,"start":…,"end":…,"result":"성공|부분|실패","count":{새 판매 건수},"summary":"9번 클릭 +n 판매 +n · 12번 클릭 +n 판매 +n · 연구소 표 갱신 {됨|실패}","warnings":[…]}`.

## STEP 5. 수동 재조회 (사용자가 "다시 읽어 봐"라고 할 때)

- 정기 실행과 똑같이 **STEP 1 ①(12번 깨우기 포함)부터 ④까지** 두 블로그 모두 한다. ①을 건너뛰지 않는다.
- `RUN`은 그 시점의 KST 날짜를 쓴다. 같은 날 두 번 읽으면 `실적_{RUN}.json`은 덮어쓰지만, `실적_누적_{갱신일}.json`과 `실적_일별.jsonl`은 화면 갱신일 기준이라 중복되지 않는다.
- STEP 3 알림은 보내지 않는다(결과는 대화로 답한다).
- STEP 4 실행 기록은 `"routine":"14. 쇼핑 커넥트 실적 수집 (수동)"`으로 한 줄 덧붙인다.
