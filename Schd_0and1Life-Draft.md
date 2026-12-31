# Schd_0and1Life-Draft — WordPress Draft 업로드 루틴 (Cowork 예약 작업용)

> 🖥️ **실행 환경 공통(2026-11-18 새 PC 이전)** — 이 블록이 문서 안의 옛 경로·셸 전제보다 우선한다.
> - **연결 폴더 루트 `CR`** = `get_device_info.connectedFolders` 첫 항목(현재 `C:\Users\USER\Documents\Claude`, 이전 PC는 `C:\Users\win\Documents\Claude`). 문서의 `{CR}`·`$HOME/mnt/Claude`·`~/mnt/Claude`는 모두 이 폴더를 가리킨다. 사용자 이름(`win`/`USER`)을 경로에 박아 쓰지 않는다.
> - **실행 모드**: 도구 목록에 `mcp__remote-devices__device_bash`가 있으면 **셸 모드**(문서의 bash 블록을 PC 셸에서 그대로). 없으면 **브리지 모드** — PC 미연결이 아니므로 종료하지 않고 아래로 바꿔 수행한다(새 PC 기본).
>   - 목록·존재 확인 = `device_list_dir` · 읽기 = `device_stage_files` → 클라우드 `/mnt/user-data/uploads/…`
>   - 쓰기·수정 = 클라우드에서 만들어 `/mnt/user-data/outputs/…`에 두고 `device_commit_files`(기존 파일은 스테이징 때 `mtimeMs`를 `expectedMtimeMs`로)
>   - 문서의 bash·python 블록 = 필요한 파일을 스테이징해 **클라우드 Bash**에서 `$HOME/mnt/Claude`를 스테이징 폴더(`/mnt/user-data/uploads/Claude`)로 바꿔 실행하고, 바뀐·새 파일만 커밋한다. 네트워크(WP REST·네이버 API 등)는 클라우드에서 된다. 자격증명은 스테이징한 `{CR}\pw.txt`에서 환경변수로만 읽고 값은 출력하지 않는다
>   - Windows에서만 되는 일(네이버 확장 큐·`py -3.12` 스크립트) = `{CR}\naver_blog\tasks\run\` · `tasks\pending\`에 JSON을 커밋하고 `device_list_dir`로 `run_done`·`done`을 기다린다(클라우드 `sleep 60`). 큐 서버가 60초 안에 ping에 답하지 않으면 그 부분만 건너뛰고 보고에 `⛔ 큐 서버 꺼짐`을 적는다
>   - 삭제는 어떤 모드에서도 문서가 허용한 것만, 브리지 모드에서는 할 수 없으므로 보고에 남긴다
>   - **임시 파일 자리와 정리 (2026-12-27 사용자 지시)**: 업로드용 증빙 캡처 · payload 같은 임시 파일은 `{CR}\control_tower\tmp\`에만 쓴다. `{CR}\blog\`(GitHub 저장소)에는 지침 파일 외에 아무것도 만들지 않는다 — `_draft_work` 같은 폴더를 새로 만들지 않는다(12-25 · 12-27 회차가 증빙 캡처를 `blog\_draft_work\`에 남겼다). WP 업로드가 확인된 뒤(미디어 ID 응답) **이번 회차에 자기가 만든 임시 파일만** PC 셸 `rm`으로 지운다 — 문서가 허용하는 삭제는 이것 하나다. `Operation not permitted`면 그대로 두고 실행 기록 `warnings`에 파일 이름을 적는다(삭제 권한 요청은 하지 않는다). 다른 회차 · 다른 루틴이 만든 파일은 지우지 않는다
>   - 마지막 '실행 기록 한 줄'은 `{CR}\control_tower\runs\YYYY-MM.jsonl`을 스테이징해 클라우드에서 한 줄 덧붙이고(코드의 `root`를 스테이징 폴더로) `expectedMtimeMs`와 함께 같은 경로로 커밋한다(없으면 새로 만든다)

*예약된 트리거 시간이 되면 해당 일자에 먼저 루틴이 실행되었더라도 무조건 다시 진행한다.

📔 **[예비아빠 일기: 일요일 정리 → 같은 날 업로드 — 2026-12-27 사용자 지시로 변경 · 아래 STEP보다 우선]**
- 먼저 `{CR}\blog\0and1Life-Diary.md` 를 끝까지 읽는다.
- 현황표의 `👶 예비아빠 일기` 행은 일요일 작성분을 **그날 회차에** 올린다(못 올렸으면 요일과 상관없이 다음 회차). 이슈 글 후보는 평소대로 처리한다.
- 일기 행은 Diary 0·2절이 STEP 4~6의 규칙([4f] 관문·화자 프로필·draft 상태 포함)보다 우선한다. **비공개(`private`)** 로 올린다.

날짜: 실행 시점의 실제 KST 날짜를 사용한다 (이 프롬프트에 적힌 고정 날짜가 있어도 무시한다).

콘텐츠 작성·키워드 리서치는 Claude Code에서 완료됨. 이 태스크는 업로드·SEO 설정·Notion `Draft일` 기록만 수행한다.

📝 [Notion 기록 최소화 — 2026-12-05 사용자 지시 · 이 문서 안에서 최우선]
이 루틴이 Notion에 **쓰는** 것은 아래 둘뿐이다. 둘 다 다른 루틴이 실제로 읽는다.
- 현황표 `Draft일` 셀 — 성공 시 TODAY([6l]·[4c]-4), 오래된 초안이면 `보류(오래된 초안 {작성일})`([2-old]). STEP 2가 이 칸으로 후보를 고른다
- 발행 반려 로그 행([4f]) — Writer가 최근 7일 행을 읽는다
그 밖의 기록은 Notion에 쓰지 않는다: 현황표 SEO 셀 · `아웃→`·`←인` 셀 · 서브페이지 `상태`·`WordPress Post ID`·`Draft 일자`·`📱 모바일 점검` 행 · 실행 로그(허브 페이지 본문) · 그 밖에 문서에 없는 새 행. 이 값들은 **STEP 7 알림과 마지막 STEP 실행 기록(jsonl)에만** 남긴다.
⚠️ 지침서 `0and1Life-Draft.md` 5-7의 'Notion 기본 정보 표 `📱 모바일 점검` 행' 기록 문구는 이 루틴에서는 적용하지 않는다(알림 한 줄로 대신). 이것을 '진짜 상충'으로 보고하지 않는다.
Notion은 읽기(STEP 2 현황표 · STEP 4 서브페이지)는 그대로 한다.

⚠️ [무인 실행 원칙 — 최우선]
이 루틴은 사람이 없는 새벽에 실행된다. **사용자 승인이 필요한 도구 호출을 불필요하게 하지 않는다.** 승인이 필요한 호출은 "그것 없이는 진행이 불가능함을 먼저 실측으로 확인한 뒤"에만 한다.

⚠️ [최우선 규약 — 저장 순서와 자동저장]
**에디터 탭이 열려 있는 동안에는 REST로 본문을 쓰지 않는다.**
draft는 Gutenberg 자동저장이 리비전이 아니라 **원본 글에 직접 기록**된다. 에디터 탭을 열어둔 채 REST로 본문을 덮어쓰면 에디터 메모리의 구버전이 REST 결과를 되덮어쓴다(`<p>` 대량 소실).
본문 REST 수정이 필요하면 반드시 **① 열린 에디터 탭의 dirty 해제 → ② 탭을 post.php 밖으로 이동 → ③ REST POST → ④ 8초 후 재조회 검증** 순서를 지킨다 ([6m-0] 참조).

⚠️ [SEO 보정 지침 출처] GitHub `leejc0404/blog` 저장소의 `0and1Life-Draft.md`
https://raw.githubusercontent.com/leejc0404/blog/main/0and1Life-Draft.md
STEP 0에서 매번 `web_fetch`로 실시간으로 불러와 세션 내 재사용한다. 캐시·고정하지 않는다.
⚠️ **조회 URL에는 반드시 `?cb={epoch_ms}` 를 붙인다.** 캐시된 구버전이 반환되면 실재하는 조항을 결번으로 오판한다.
fetch 실패면 이 프롬프트의 규칙만으로 진행하고 오류 로그에 "GitHub 지침 접근 실패 — 폴백 사용"이라고 기록한다.

⚠️ [조항 자기보완 규약 — 지침서 Phase 5-0]
조항이 안 보여도 **바로 "없다"고 판정하지 않는다.** ①새 `?cb=` 로 재조회 → ②Claude in Chrome 에서 `fetch(rawURL+'?cb='+Date.now())` → ③그래도 없으면 결번 확정. 어느 단계에서든 찾으면 그것이 진짜 지침서이고, 이 경우는 **상충이 아니라 캐시 사고**로 기록한다.
결번이 확정되면 **STOP하지 않고** 조항을 직접 작성해 `{CR}\blog\0and1Life-Draft.md` 에 써 넣고(제목에 `(자동 신설 {TODAY}, 루틴 작성)` 표기, **추가만**, 삭제·번호변경 금지) 그 회차 판정 기준으로 즉시 적용해 draft 를 계속한다. 근거는 ⓐ이 프롬프트의 인라인 폴백([4f]·[6j]) → ⓑ`KoreaPlug-Draft.md` 대응 조항 → ⓒ최근 7일 반려·실행 로그 실측 **순서로만** 삼는다. **git commit·push 는 하지 않는다 — 사용자가 직접 한다.** 신설 사실과 **전문**을 STEP 7 알림과 실행 기록(jsonl `warnings`)에 남긴다. Notion에는 쓰지 않는다.

⚠️ 이 프롬프트가 실행되는 유일한 원본이다. 다른 위치의 사본을 참조하지 않는다.

STEP 0 — 지침서 읽기 + 무결성 검증 (최우선, 세션당 1회)

[0-1] 조회 (캐시버스터 필수)
fetch → https://raw.githubusercontent.com/leejc0404/blog/main/0and1Life-Draft.md?cb={epoch_ms}
목적: ① Phase 5-1 저장 순서 규약 ② Phase 5-3-B 조치 가능 여부 판정표 ③ Phase 7 카테고리 배정 ④ Phase 5-4 ⛔ 발행 차단 관문 ⑤ Phase 5-0 무결성·자기보완 규약.
※ web_fetch 도구로 수행한다. bash curl 은 샌드박스 네트워크 제한으로 raw.githubusercontent.com 에 접근할 수 없다.
※ `?cb=` 를 빠뜨리지 않는다 — 캐시된 구버전이 반환되면 실재하는 조항을 결번으로 오판한다.

[0-2] 본문 자가검증 (지침서 5-0-A)
받은 문서에서 아래를 문자열로 확인하고 결과를 기록한다:
· `⛔ 발행 차단 관문` 포함 여부
· `Phase 5-1. 저장 순서 규약` / `Phase 5-3-B` / `Phase 7. 카테고리 배정` 포함 여부
· 문서 문자 수 / 최신 개정 이력 줄(`**v1.x (`)
다 정상이면 STEP 1로 진행.

[0-3] 조항이 안 보이면 — 3단 검증 (지침서 5-0-A)
1) 새 `?cb={epoch_ms}` 로 1회 재조회
2) Claude in Chrome 에서 `fetch(rawURL + '?cb=' + Date.now())` 로 재조회 (캐시 계층이 다르다)
3) 그래도 없으면 결번 확정
어느 단계에서든 찾으면 그것이 진짜 지침서다. 폴백으로 판정을 시작했더라도 되돌려 다시 판정한다.
⚠️ 이 경우는 상충이 아니다 — STEP 7에 "지침서 조회 캐시 사고 — {단계}에서 조항 확인"으로 기록한다.

[0-4] 결번 확정 시 — 조항 자기보완 후 계속 진행 (지침서 5-0-B)
STOP하지 않는다.
1) 조항 초안 작성. 근거는 ⓐ이 프롬프트 인라인 폴백([4f]·[6j]) → ⓑ`KoreaPlug-Draft.md` 대응 조항 → ⓒ최근 7일 반려·실행 로그 실측 순서로만. 근거 없는 창작 금지
2) `{CR}\blog\0and1Life-Draft.md` 에 직접 써 넣는다. 제목에 `(자동 신설 {TODAY}, 루틴 작성)` 표기. 추가만 — 삭제·번호변경 금지
   · 폴더 미연결이면 [3-0] 절차대로 먼저 연결한다 (무인 승인 창 주의 — bash 탐색 먼저)
3) git commit·push 는 하지 않는다 (사용자가 직접)
4) 신설 조항을 그 회차 판정 기준으로 즉시 적용
5) STEP 7 알림에 `조항 자동 신설 {조항번호}` + 신설 조항 전문 기록 (Notion에는 쓰지 않는다)

[0-5] 조회 자체가 실패할 때
저장소 루트 1회 → Chrome 1회 → 그래도 실패면 이 프롬프트 규칙만으로 진행 + "GitHub 지침 접근 실패 — 폴백 사용" 기록.
⚠️ 이 경우는 조항 자기보완을 하지 않는다 (문서를 못 읽은 것이지 결번이 아니다).

[0-6] Writer 지침 조회 — 카테고리 균형 규칙 SSOT (v2 신설 2026-09-07)
fetch → https://raw.githubusercontent.com/leejc0404/blog/main/0and1Life-Writer.md?cb={epoch_ms}
목적: **[6o] 균형 판정에 쓸 R1~R6 전문**. `**카테고리 균형 규칙 (R1~R6)**` 이후 코드블록을 통째로 읽어 세션 내 보관한다.
⛔ **이 프롬프트에는 한도 수치를 적어두지 않는다.** 사본은 Writer 개정을 따라오지 못해 오탐을 만든다 — 2026-09-07 회차에서 R1의 「시즌 글 제외」 예외가 빠진 사본으로 `📐 3건 초과`를 오보고한 사례가 근거다.
⚠️ **상한 숫자만 떼어 읽지 않는다.** R1에 딸린 예외(시즌 제외 · 하루 여러 편 배수 · R2-D)와 R2~R6, 그리고 '발행량 가드(F등급)' 문단까지 함께 읽는다.
조회 실패 시: 저장소 루트 1회 → Chrome 1회 재시도 → 그래도 실패면 **[6o] 판정을 생략**하고 STEP 7에 `⚠️ 카테고리 균형 판정 불가 — Writer 지침 접근 실패` 를 기재한다. 기억이나 다른 문서 사본으로 대신 판정하지 않는다.
※ [0-1] Draft 지침서 조회와 별개다. 둘 중 하나만 실패해도 나머지는 정상 진행한다.

STEP 1 — 날짜 확인 (KST). 오늘(TODAY), 어제(TODAY_MINUS_1)를 기록한다.

STEP 2 — Notion 후보 글 수집 → CANDIDATE_POSTS
두 페이지에서 "Draft일" 컬럼이 비어 있는(— 또는 빈 칸) 행 수집:
EFFICIENCY: notion-fetch → https://app.notion.com/p/37cbfe4a2ae1819f8664ff3d38fffe56
나의이야기: notion-fetch → https://app.notion.com/p/37cbfe4a2ae181b9a9ced0b937edd344
각 행에서: #번호, 제목, 서브카테고리, SOURCE_PAGE. 둘 다 비어 있으면 STEP 6-R(밀린 내부 링크)로 건너뜀.
[2-guard] (2026-12-13 추가) **최근 3일 안에 작성된 행은 Draft일이 채워져 있어도 WP 에 그 글 slug(서브페이지 섹션 1 `Slug`)가 있는지 `GET /wp-json/wp/v2/posts?slug={slug}&status=any` 로 확인한다.** 없으면 후보에 넣고 Draft일 칸은 성공 시 [6l]에서 다시 TODAY 로 고친다. 근거: 12/13 #185 행의 Draft일이 작성일로 미리 채워져(Writer STEP 7 은 공란이 규칙) 이 루틴이 '후보 0건'으로 건너뛰었고 WP 배포가 하루 밀렸다.
[2-old] 오래된 초안 거르기 (2026-10-19 추가 — 독자 신뢰·사실 최신성)
  근거: 10월 발행 글 상단에 "2026년 8월 24일 작성"(노트북 가격 인상, 10/19 발행)·"8월 26일"(이직 연봉, 10/16 발행)이 찍혔다 — 두 달 묵은 초안이 숫자 재확인 없이 그대로 올라왔다.
  - 현황표 작성일(또는 초안 HTML 상단 `[YYYY년 M월 D일] 작성`)이 오늘보다 **21일 넘게 앞서는** 행은 이번 회차 후보에서 뺀다. Notion "Draft일" 셀에 `보류(오래된 초안 {작성일})` 를 적어 다음 회차에 다시 올라오지 않게 하고, STEP 7 보고에 `⏸️ 오래된 초안 보류: #{번호} {제목} ({작성일})` 한 줄. 글·초안은 삭제하지 않는다.
  - 21일 이내라도 시즌·이슈 글이면서 본문의 마감·이벤트 날짜가 이미 지났으면 같은 처리.
  - 보류된 초안을 살리려면 writer가 숫자·날짜를 다시 확인해 새 작성일로 다시 쓴다(이 루틴은 본문을 고치지 않는다).

STEP 3 — WordPress 인증 및 카테고리 ID

[3-0] 폴더 접근 확인 (조건부)
⛔ `request_cowork_directory` 를 무조건 호출하지 않는다. 무인 시간대에 승인 창이 뜨면 세션이 정지한다.
1) 먼저 bash로 읽기를 시도한다: `ls /sessions/*/mnt/Claude/pw.txt 2>/dev/null`
   경로가 나오면 → [3-1]로 바로 진행, `request_cowork_directory` 호출 금지. 세션명은 실행마다 다르므로 와일드카드로 찾고 실제 경로를 이후 단계에서 쓴다.
2) 1)이 실패했을 때만 `mcp__cowork__request_cowork_directory { path: "{CR}" }` 1회. 승인 창이 응답 없이 닫히면(AbortError) 재시도하지 말고 [3-2]로 즉시 이동.
3) 이 단계에서는 승인이 필요한 호출을 다른 도구 호출과 같은 블록에 묶지 않는다.

[3-1] Basic Auth (우선 경로)
  cd {[3-0]에서 확인한 실제 경로}
  U=$(grep '^ONEANDZERO_WP_USER' pw.txt | cut -d'=' -f2- | tr -d ' \r\n')
  P=$(grep '^ONEANDZERO_WP_APP_PASSWORD' pw.txt | cut -d'=' -f2- | tr -d '\r\n' | sed 's/^ *//')
  curl -s -u "$U:$P" "https://0and1life.com/wp-json/wp/v2/users/me?context=edit"
200이고 응답이 JSON이면 이후 모든 REST 호출을 이 방식으로 수행한다.
🔁 **사이트 보안 확인 화면 대응**: 이 사이트는 가끔 `One moment, please...` HTML을 **HTTP 200으로** 돌려준다. 상태 코드로 성공을 판정하지 않는다. 읽기·쓰기 모두 아래 도구로 보낸다. JSON이 올 때까지 최대 5회 다시 보내고, 끝내 안 되면 종료코드 3을 준다.
  `W="python3 $HOME/mnt/Claude/blog/tools/wp_send.py"` (셸 호출마다 다시 정의한다)
  읽기: `$W send 0and1life GET "posts/{id}?context=edit" --out p.json` · 쓰기: `$W send 0and1life POST posts/{id} --json payload.json`(새 글은 `posts`) · 이미지: `$W media 0and1life {파일} --name {영문이름} --alt "{alt}"`
  종료코드 2 = WP가 거절(내용 확인) · 3 = 보안 화면·연결 실패 → [3-2] 브라우저 경로로 1회 · 4 = 시간 초과라 처리 여부를 모름 → **다시 보내기 전에** slug·본문을 조회해 확인한다(중복 글 방지).
  PC 셸을 우선한다. 클라우드에서 보내면 이 화면이 더 잘 뜬다. 브리지 모드면 `{CR}\blog\tools\wp_send.py` 와 `pw.txt` 를 스테이징해 같은 명령을 쓴다.
⚠️ 비밀번호 값을 응답·로그·Notion에 절대 출력하지 않는다. bash 변수로만 다룬다.
※ 샌드박스 네트워크는 0and1life.com 만 열려 있다. unsplash·pexels·github raw는 curl 불가 — 브라우저 또는 web_fetch 경로를 쓴다.
⚠️ 파일 생성 후 곧바로 curl 업로드할 때는 `[ -f "$f" ] || continue` 로 존재를 확인한다 (빈 페이로드 덮어쓰기 방지).

[3-2] 브라우저 nonce 폴백 (Basic Auth 실패 시)
1) Chrome으로 https://0and1life.com/wp-admin/index.php → `document.body.classList.contains('wp-admin')` 로 로그인 확인
2) `const nonce = (await fetch('/wp-admin/admin-ajax.php?action=rest-nonce', {credentials:'same-origin'}).then(r=>r.text())).trim();`
3) 이후 REST 호출을 wp-admin 탭의 javascript_tool 에서 `credentials:'same-origin'` + `'X-WP-Nonce': nonce` 로 수행.

[3-3] 둘 다 실패 시
⛔ AI는 wp-login.php 로그인 폼을 대신 제출하지 않는다. 오류 로그에 사유와 사용자 조치 안내를 남기고 STEP 7로 건너뛴다. Draft일은 공란 유지.

[3-4] 서브카테고리 → WP Category ID
💰 직장인 재테크 / 재태크 → 23 (office-worker-finance)
💼 대기업 직장인 생활 → 29 (corporate-worker-life)
📐 생활 규정·계약 계산 → 30 (time-money-saving)
💍 Wedding → 27 (wedding)
🏠 Life · My Story / [1] 나의이야기 → 25 (daily-life)
🤖 AI 정보 (업무 AI · 실생활 AI · AI 트렌드) → 26 (ai-guide)
0. 테크와 효율 → 18 (레거시, 신규 배정 금지)

카테고리 판정이 애매하면 **더 좁은 쪽**으로 보낸다. 예: '웨딩홀 계약금 환불'은 웨딩(27)이 아니라 규정·계약 계산(30).
- 매핑 없는 서브카테고리는 생성 전에 `GET /wp-json/wp/v2/categories?search={이름}` 으로 유사 카테고리 존재를 먼저 확인한다 (신규 생성은 최후 수단).
- Notion 서브페이지 "Category" 행에 "(WP 29)" 처럼 ID가 명시돼 있으면 그 값을 그대로 사용한다.

STEP 4 — Notion 서브페이지 읽기 → 필드 추출

[4a] 서브페이지 URL 확인
① notion-search로 `Blog #{번호}` 또는 제목 앞부분 검색 → page_id 확인
② 실패 시에만 SOURCE_PAGE 현황표를 fetch해 자식 페이지 목록에서 찾는다
③ 둘 다 실패 → "서브페이지 없음 #{번호}" 기록 후 다음 포스트. Draft일 공란 유지.

[4b] 필드 추출 — "기본 정보" 표에서:
SLUG / SEO_TITLE / META_DESCRIPTION / FOCUS_KEYWORD / SUB_KEYWORDS / HTML_CONTENT / WP_CAT_ID
⚠️ FOCUS_KEYWORD는 Notion 값 그대로 (AI 재생성·수정 금지)
⚠️ SUB_KEYWORDS도 그대로 복사 → " / " 를 ", " 로 변환

[4c] 슬러그 중복 확인
GET /wp-json/wp/v2/posts?slug={SLUG}&status=any&_fields=id,slug
비어있으면 업로드 진행. 데이터가 있으면 "건너뜀"이 아니라 상태를 점검한다:
  1) GET /wp-json/wp/v2/posts/{id}?context=edit
  2) Chrome으로 에디터를 열어 GP 3필드와 Rank Math 값이 비어있는지 확인
  3) 비어있으면 WP_POST_ID = {id} 로 두고 STEP 6부터 진행 (STEP 5 건너뜀)
  4) 채워져 있으면 Notion Draft일만 TODAY로 갱신하고 다음 후보로

[4d] 히어로 이미지
첫 <img> 의 src가 `[FEATURED_IMAGE_URL]` 등 플레이스홀더면 그대로 두고 STEP 7에 "히어로 플레이스홀더 — 이미지 루틴 대기" 기재 (매일 06:51 `0and1life-auto-image-insert` 가 처리).
타 사이트 핫링크(gstatic·pstatic 등)면 [4f] 관문 ③ 위반이므로 반려. images.unsplash.com은 통과.

[4e] FAQ 스키마 추출
"자주 묻는 질문" 섹션에서 정규식 `<p><strong>Q\.\s*(.+?)<\/strong><br>(.+?)<\/p>` (dotall)로 Q/A 추출.
2쌍 이상이면 FAQPage 스키마 JSON 생성:
{ "@context":"https://schema.org", "@type":"FAQPage", "mainEntity":[ {"@type":"Question","name":"{질문}","acceptedAnswer":{"@type":"Answer","text":"{답변}"}} ] }
⚠️ **(2026-11-27 개정) 답변 텍스트는 전문을 넣는다**(태그만 제거). 종전 "첫 문장만"은 Rank Math 점수용이었는데 점수 목표가 폐지됐고(Writer 5-1), 그 결과 스키마 답이 `네, 같아요.`처럼 잘려 검색 결과에 뜻 없는 답이 노출됐다(#2713 실측). Writer 2-5가 FAQ 답을 1~2문장으로 묶으므로 길어지지 않는다.
Q/A가 1쌍 이하면 null.
생성한 FAQPage JSON은 **스킬 패스 SEO**(`{CR}\skills\ROUTINE-SKILLS.md`)의 스키마 확인만 한다 — 본문 FAQ와 질문·답 일치, 다른 스키마 추가 없음. 본문은 고치지 않는다.

[4f] 발행 차단 관문 (⛔ 업로드 전 필수)

① 원본자료 — 1급 원본 자료(직접 조작한 화면 캡처·실측 수치) 최소 1개. 계산표·공식 수치 재정리만이면 불통과. 기본 정보 표에 "1급 자료 조달 계획: 루틴가능 {화면·경로}"가 있으면 **로그인 없이 접근 가능한 공개 페이지에 한해** Chrome으로 직접 조작·캡처 → WP 미디어 업로드 → 본문에 삽입해 스스로 충족시킨다.

⛔ **앱전용 화면 판정**: 이 루틴은 **브라우저만 조작**한다. 모바일 앱 안에서만 보이는 화면은 로그인 여부와 무관하게 캡처 불가다.
· **판정 질문: "이 자료가 웹 브라우저에서 보이는가?"** 아니오면 [4g]를 시도하지 말고 즉시 반려한다.
· **반려 전 1회 확인**: 같은 서비스의 **웹 버전·공식 페이지**가 있으면 그 화면으로 대체 가능한지 본다. 대체되면 `루틴가능`으로 전환해 [4g] 진행
· 반려 시 사유 코드 `1급-앱전용`, 조달 주체 `사용자`로 기록

캡처 대상 선정:
- ✅ 법령(法令) 조문은 캡처 가능 — `https://www.law.go.kr/법령/{법률명}/제{n}조` 는 `lawService` iframe에 HTML 인라인 렌더링된다. **1순위 경로.**
- ⛔ 행정규칙 별표는 캡처 불가 (HWP 첨부로만 제공). 조달 계획에 지정하지 않는다.
- ⛔ kca.go.kr·consumer.go.kr 기준 조문 페이지는 없거나 목록 리다이렉트. 대체 경로로 적지 않는다.

캡처 품질·마크업:
- 전체 화면·전체 페이지 캡처 금지. 결과·조문 영역만 잘라 찍는다.
- 📱 **폰 판독 규격 (2026-10-18 신설)**: 독자 4명 중 3명이 390px 화면에서 본다. 오버레이 안쪽 래퍼 폭을 **780px로 고정**(`width:780px;margin:0 auto`)하고 결과 숫자 블록만 담은 뒤, `computer` 의 `zoom` 액션 `region`으로 **그 래퍼 영역만** 캡처한다. 전체 뷰포트(1568px) 캡처 ⛔ — 360px로 줄면 글자가 8px이 된다. 핵심 숫자는 래퍼 안에서 24px 이상이 되게 zoom을 올린다. figcaption에는 핵심 숫자를 글자로 반복한다("350kWh → 70,640원"). 기준: 업로드 후 `naturalWidth ÷ 폰 표시폭 ≤ 2.5`.
- 스크롤바·커서·드래그 핸들·쿠키 배너·팝업 잔재·깨진 아이콘이 보이면 재캡처. 오버레이 구성 시 `ul, img, a.lsLink, button` 노드를 먼저 제거.
- ⚠️ 표준 우회로: 대상 블록을 복제해 `position:fixed;inset:0;background:#fff` 오버레이로 뷰포트를 채운 뒤 전체 스크린샷.
  · law.go.kr처럼 iframe 안에 내용이 있으면 **iframe 자체를 `position:fixed;inset:0;width:100vw;height:100vh`로 만들고 오버레이는 iframe 문서 안에 삽입**한다 (사이트 CSS를 살리기 위함).
  · 콘텐츠가 뷰포트보다 짧아 여백이 크면 래퍼에 `zoom` 을 걸고 폭을 `(뷰포트폭-패딩)/zoom` 으로 맞춘다. zoom은 1.4부터 0.05씩 올리며 높이가 목표를 넘지 않는 최대값을 고른다.
  · ⚠️ `resize_window` 는 이 환경에서 뷰포트에 반영되지 않는다(outerWidth/Height=0). 창 크기로 프레임을 맞추려 하지 말 것.
- 업로드 경로: 샌드박스에 스크린샷 파일이 없으므로 `mcp__claude-in-chrome__upload_image` 로 `/wp-admin/media-new.php?browser-uploader=1` 의 `#async-upload` 에 넣고 **'업로드' submit 버튼을 좌표 클릭**한다 (ref 클릭만으로는 전송되지 않는 사례 확인). 이후 `GET /wp-json/wp/v2/media?per_page=2` 로 id·source_url 확인.
- 파일명: `evidence-{SLUG}-{n}` — Image 루틴이 증빙과 생성 이미지를 구분하는 근거. webp 변환 불가 경로에서는 .jpg 허용하되 로그에 남긴다.
- 삽입 마크업:
  `<figure class="evidence-capture" style="margin:26px 0; border:1px solid #e2e8f0; border-radius:12px; padding:10px; background:#fafafa;"><img class="wp-image-{MEDIA_ID}" loading="lazy" decoding="async" style="width:100%;display:block;height:auto;border-radius:8px;" src="{URL}" alt="{캡처에 보이는 내용을 설명하는 문장}" /><figcaption style="font-size:13px; line-height:1.6; color:#6b7684; margin-top:6px;">{기관} {자료명} · {YYYY-MM-DD} 확인</figcaption></figure>`
- (2026-11-27) **글당 1장 · 판단에 필요한 줄만 잘라서(390px 표시 높이 약 380px 이하) · 캡션은 한국어 — 영어 `Captured` 금지.** 기준은 지침서 `0and1Life-Draft.md` 5-4 삽입 마크업 표준.

🚨 **(2026-09-08 신설) `class="wp-image-{MEDIA_ID}"` 를 반드시 넣는다. 이게 빠지면 증빙 캡처가 원본 그대로 전송된다.**
WordPress의 `wp_filter_content_tags()` 는 **`wp-image-{ID}` 클래스가 붙은 `<img>` 에만** `srcset`·`sizes` 를 자동 주입한다. 클래스가 없으면 WP가 만들어 둔 300/768/1024px 리사이즈본이 **하나도 쓰이지 않고**, 본문 표시폭 728px 자리에 1568px 원본이 통째로 내려간다.

> 2026-09-08 실측(Post 1626): 생성 이미지 3장은 `srcset:YES(4)` 인데 **증빙 캡처 2장만 `srcset:NO` · `cls:NO`** 였다. Image 루틴은 v5.4에서 이미 고쳤는데 이 루틴이 만드는 증빙만 뒤처져 있었다. 같은 페이지 안에서 증빙만 원본이 전송되고 있었던 것이다.

`{MEDIA_ID}` 는 172번 항목의 업로드 확인(`GET /wp-json/wp/v2/media?per_page=2`)에서 받은 `id` 를 그대로 쓴다. **id를 확인하지 못했으면 삽입하지 않는다** — 클래스 없이 넣는 것보다 다음 실행으로 미루는 편이 낫다.

⚠️ **히어로(첫 화면 이미지)에는 `loading="lazy"` 를 붙이지 않는다.** LCP 요소를 지연 로딩하면 오히려 느려진다. 증빙은 본문 중간에 들어가므로 `lazy` 가 맞다.

✅ **업로드 직후 검증(1줄)** — 프리뷰에서 확인하고, `NO` 가 있으면 그 자리에서 고친다.

```javascript
Array.from(document.querySelectorAll('figure.evidence-capture img'))
  .map((i, n) => n + ' cls:' + (/wp-image-\d+/.test(i.className) ? 'YES' : 'NO')
    + ' srcset:' + (i.getAttribute('srcset') ? 'YES' : 'NO')
    + ' loading:' + (i.getAttribute('loading') || 'none')).join('\n')
```

② 가짜경험 — 하지 않은 일의 1인칭 서술·가공된 신상 0건.
⚠️ **도입 첫 문단을 특히 주의해 읽는다.** 주어가 생략된 완료형("PT 20회를 100만원에 끊었습니다. 5회 받고 환불을 요청했더니…")은 필자의 실경험으로 읽힌다. Writer가 "가짜경험 0건"이라 적어두었어도 본문을 직접 읽고 판정한다. 적발 시 반려하지 말고 "~라고 해보죠"·"~인 경우를 가정하면"으로 **최소 수정 후 통과**시키고 로그에 남긴다.
화자 프로필(2026-12-31 사용자 확정): **화자 사실의 원본은 Notion `0and1Life 화자 사실 목록` https://app.notion.com/p/447bfe4a2ae1814da1dccdfb7c6b9dad 이다.** 판정할 때 이 페이지를 읽는다. 목록에 있는 조건(직장·거주·결혼 등)을 말하는 1인칭은 통과, 목록에 없는 신상이나 하지 않은 체험의 1인칭은 가짜경험이다. 페이지를 못 읽으면 신상 1인칭을 "~라면" 조건문으로 최소 수정한다. 이 글을 쓰며 실제로 한 계산·조회·비교의 1인칭은 그대로 둔다.

③ 이미지출처 — 모든 <img>가 자체 업로드(0and1life.com) 또는 images.unsplash.com 또는 [4d] 플레이스홀더. 타 사이트 핫링크 0건.

> 🔁 **(2026-12-02 신설, 사용자 지시) 캡처 경로가 막히면 반려하지 말고 대체 경로부터 찾는다.**
> 계획한 1급 자료 화면이 브라우저에서 열리지 않거나(안전 제한·차단·렌더러 정지·로그인 요구) 캡처가 불가능하면, **반려하기 전에 아래 순서로 대체 캡처를 시도한다.** 글을 쓰지 않고 멈추는 것이 가장 나쁜 결과다.
> 1. **같은 주장, 다른 공식 페이지** — 같은 사실을 담은 열리는 공식 페이지(해당 기업·기관 보도자료·공지, 공공기관, 법령정보센터)
> 2. **글의 다른 핵심 주장** — 제목·3줄 요약에 나오는 다른 사실(가격·날짜·대상 조건)의 공식 페이지
> 3. **직접 실측** — 로그인 없는 공식 계산기·조회 화면에 값을 넣어 나온 결과 화면
> - 각 단계는 1회씩만 시도한다. 하나라도 성공하면 관문 ① 통과로 보고 STEP 5~6을 계속한다. 원래 계획한 화면이 빠졌다는 사실은 STEP 7과 반려 로그(상태 `해결(대체 경로)`)에 남긴다
> - 1~3이 모두 실패했을 때만 반려한다. 반려 로그 '어떻게' 칸에 시도한 대체 경로 3개와 각각 실패한 이유를 적는다
> - 실측: #174 네이버 멤버십(2026-12-02) — 약관 페이지(nid.naver.com)가 브라우저 안전 제한으로 막혔지만, 같은 회사 보도자료(navercorp.com)의 '구독료 동일' 문장 캡처(WP 미디어 2966)로 대체해 draft 2963 업로드

④ 요금 표기 (2026-12-19 신설, 사용자 지시) — 금액은 **공식 홈페이지에 표시된 원화 가격**이 기준이다.
· 증빙 캡처(또는 공식 요금 페이지)에 원화 가격이 보이는데 본문 금액이 달러×환율 계산값이면, 본문·차트·각주·3줄 요약·제목·H1·SEO 제목·메타 설명의 금액을 **홈페이지 원화 기준**으로 고치고 환율 계산값은 괄호에 적는다. 형식: `34만8천원(환율 기준 약 322,320원)` · 월 단가는 `월 20달러(약 26,860원)`
· 연간·절약액은 원화 가격 × 개월 수로 다시 계산한다. 차트 막대 폭은 최대값 대비 비율로 맞춘다. 슬러그는 바꾸지 않는다
· 홈페이지에 원화 표시가 없으면(달러만) 달러 금액을 쓰고 원화 환산은 괄호에 `(약 00,000원, {M.D} 환율 {n}원)`
· 이것은 [4f]② 가짜경험처럼 **최소 수정 후 통과** 항목이다. 반려하지 않는다. 고친 숫자 전·후를 STEP 7 알림에 한 줄로 남긴다
· 근거: 2026-12-19 #191 — 본문 연 32.2만원(달러×환율, 세금 별도) vs 요금 페이지 Plus 월 29,000원(연 34만8천원). 사용자가 홈페이지 기준 + 괄호 환율로 정정 지시

①~③ 중 하나라도 자체 해소 불가면 (위 🔁 대체 경로 1~3까지 실패한 경우만) STEP 5~6을 건너뛴다 (Draft일 공란 유지). 그리고 발행 반려 로그에 행 추가:
https://www.notion.so/3adbfe4a2ae1817994f0f901de5c8dec
형식: | {TODAY} | {SLUG} | {사유 코드} | {무엇을} | {어디에} | {왜} | {어떻게} | {루틴 또는 사용자} | 대기 |
⚠️ "1급 자료 없음"만 적는 보고는 무효 — 4항목을 반드시 채운다. 같은 슬러그의 '대기' 행이 이미 있으면 중복 추가하지 않는다.

STEP 5 — WordPress Draft 업로드

[4c]에서 "비어있음(재개 필요)"이면 이 STEP을 건너뛰고 STEP 6으로 간다.

날짜 치환: HTML_CONTENT 상단 메타 라인의 `\d{4}년 \d{1,2}월 \d{1,2}일` **첫 번째 매치 1개만** TODAY로 치환한다. 본문 속 다른 날짜(제도 시행일 등)는 건드리지 않는다.

HTML_BODY 조립: FAQ_SCHEMA_JSON이 null이 아니면 HTML_CONTENT의 마지막 `</div>` 바로 뒤에 삽입:
  \n<script type="application/ld+json">{FAQ_SCHEMA_JSON}</script>\n
원본 구조·스타일은 절대 변경하지 않는다 (예외: [4f]② 가짜경험 최소 수정, [4f]① evidence figure 삽입).

POST /wp-json/wp/v2/posts
{ "title":"{SEO_TITLE}", "content":"<!-- wp:freeform -->\n{HTML_BODY}\n<!-- /wp:freeform -->", "status":"draft", "slug":"{SLUG}", "categories":[{WP_CAT_ID}] }
응답에서 WP_POST_ID 기록.

[5a] (2026-12-05 폐지) Notion 서브페이지에 상태·Post ID를 쓰지 않는다 — 읽는 루틴이 없다. WP_POST_ID는 STEP 7 알림과 실행 기록에만 남긴다.
⚠️ Draft일은 STEP 6 전 과정 성공 시 [6l]에서만 기록한다.

[5b] 슬러그 충돌: 실제 slug ≠ 요청 SLUG → 오류 로그 후 건너뜀.

STEP 6 — 에디터에서 Rank Math + GeneratePress 설정 (Claude in Chrome)
🎨 테마: GeneratePress (Astra 설정 절대 사용 금지)

[6a] list_connected_browsers → select_browser
[6b] navigate → https://0and1life.com/wp-admin/post.php?post={WP_POST_ID}&action=edit
⚠️ navigate 직후 get_page_text 금지. wait 3초 후 javascript_tool로만 확인:
`document.body?.classList.contains('wp-admin') ? 'logged-in' : 'not-logged-in'`
'not-logged-in'이면 [3-3]대로 오류 로그 후 건너뜀 (Draft일 공란 유지).

[6c] GeneratePress 레이아웃 (JavaScript)
const nativeSelectSetter = Object.getOwnPropertyDescriptor(window.HTMLSelectElement.prototype, 'value').set;
const nativeCheckSetter = Object.getOwnPropertyDescriptor(window.HTMLInputElement.prototype, 'checked').set;
const sidebarSel = document.getElementById('generate-sidebar-layout');
if (sidebarSel) { nativeSelectSetter.call(sidebarSel, 'no-sidebar'); sidebarSel.dispatchEvent(new Event('change', {bubbles: true})); }
const contentSel = document.getElementById('_generate-full-width-content');
if (contentSel) { nativeSelectSetter.call(contentSel, 'true'); contentSel.dispatchEvent(new Event('change', {bubbles: true})); }
const titleCb = document.getElementById('meta-generate-disable-headline');
if (titleCb && !titleCb.checked) { nativeCheckSetter.call(titleCb, true); titleCb.dispatchEvent(new Event('click', {bubbles: true})); }

⚠️ **이 단계에서 저장하지 않는다.** [6d]까지 마친 뒤 [6h]에서 한 번만 저장한다 (저장 횟수를 줄여야 `<p>` 소실 위험이 준다).

[6d] Rank Math SEO 설정 (JavaScript)
⚠️ FOCUS_KEYWORD·SUB_KEYWORDS는 Notion 값 그대로 (재검색·수정 금지). 저장 후 `getKeywords()`가 **4개 미만**이면 STEP 7에 `⚠️ 키워드 세트 {n}개 — Writer 1-1 미달` 보고
⚠️ TOC 강제 인식을 **이 단계에서 미리** 넣는다. 이것만으로 TOC 항목은 통과한다.

if (!wp.data.select('rank-math')) { await new Promise(r => setTimeout(r, 3000)); }
if (!wp.data.select('rank-math')) { throw new Error('rank-math store not available'); }
const rm = wp.data.dispatch('rank-math');
// (2026-11-27) 키워드 세트 4~5개 — 메인 → 블루오션 → 레드오션 (Writer 1-1). 옛 초안의 ' / ' 구분도 함께 나눈다
const allKeywords = ['FOCUS_KEYWORD', ...'SUB_KEYWORDS_CSV'.split(/\s*[,\/]\s*/).map(k => k.trim()).filter(Boolean)].filter((k, i, a) => a.indexOf(k) === i).slice(0, 5).join(', ');
rm.updateKeywords(allKeywords);
rm.updateTitle('SEO_TITLE'); rm.updateSerpTitle('SEO_TITLE');
rm.updateDescription('META_DESCRIPTION'); rm.updateSerpDescription('META_DESCRIPTION');
rm.updateSerpSlug('SLUG');
if (window.rankMath && window.rankMath.assessor) { window.rankMath.assessor.hasTOCPlugin = true; }
await new Promise(r => setTimeout(r, 1500));

throw 발생 시 → [6e]~[6g] 클릭 폴백.
[6e] 상단 우측 점수 배지 클릭으로 패널 열기
[6f] 포커스 키워드 + Additional Keywords 각 항목 입력 후 Enter
[6g] 스니펫 편집 → SEO_TITLE, META_DESCRIPTION 입력 후 닫기

[6h] 저장 (⭐ 이 STEP의 핵심)
`await wp.data.dispatch('core/editor').savePost()` 를 **한 번만** 호출 → 3초 대기.
⚠️ 이 저장 시점에 **서버(PHP)가 계산한 SEO 점수**가 메타에 기록된다. 서버 분석은 저장본(`<p>` 보존)을 보므로 클라이언트 분석보다 유리하다.

저장 후 에디터를 새로고침하고 검증한다:
- GP 3필드: `generate-sidebar-layout === 'no-sidebar'` · `_generate-full-width-content === 'true'` · `meta-generate-disable-headline === true`
- Rank Math: `getKeywords()` 에 쉼표 항목 2개 이상 · `getSerpDescription()` 길이 > 0
- 본문 무결성(REST): `<p>` 개수 · ld+json · evidence figure · `wp:freeform` 마커 2개
하나라도 false → [6c]/[6d] 재시도 1회. 그래도 false → 오류 로그에 명시 기록 ("GP 레이아웃 미반영" 등, "완료"로 보고 금지).

[6i] 콘텐츠 재업로드 폴백 (에디터 본문이 비어있을 때만)
POST /wp-json/wp/v2/posts/{WP_POST_ID} · {"content": "<!-- wp:freeform -->\n{HTML_BODY}\n<!-- /wp:freeform -->"}
⚠️ 실행 전 반드시 [6m-0] 탭 정리 절차를 먼저 거친다.

[6j] SEO 점수 보정 (2026-12-19 개정, 사용자 지시 — 70점 이상 권장)

에디터 새로고침 → wait 3초 → `wp.data.select('rank-math').getAnalysisScore()` 값을 기록하고 **70점 이상을 권장 목표**로 아래 ✅ 항목을 최대한 보정한다. 보정 후에도 70점이 안 되면 그 점수를 '가능한 점수'로 보고 넘어가되 STEP 7에 `⚠️ SEO {n}점 — 70 미만, 남은 실패 {항목}`을 적는다(Draft일 기록은 막지 않는다). 70점 이상이면 남은 ⛔ 항목은 그대로 둔다. (2026-11-27 경위: 0and1life 유입의 99%는 네이버이고, Rank Math의 길이·키워드 밀도·소제목 키워드 점수를 맞추려다 #2846처럼 결론 4번 반복·키워드 7회 글이 나왔다 — 그래서 분량 추가·키워드 반복은 계속 금지한다.)

⛔ **재분석 트리거를 돌리지 말 것.** 클라이언트 분석은 `getEditedPostContent()` 를 쓰는데 이 값은 freeform 직렬화에서 `<p>`가 소실된 상태라 구조적으로 불리하다 — 트리거를 돌리면 낮은 클라이언트 점수가 서버 점수를 덮어쓴다.

1) 패널을 열고 실패 항목을 뽑는다 (그룹이 접혀 있으면 6개만 렌더링된다 — 전부 펼친 뒤 읽을 것):
const p = document.querySelector('.rank-math-sidebar-panel, .interface-complementary-area');
p.querySelectorAll('.rank-math-collapsible-title, .components-button[aria-expanded="false"]').forEach(b=>{try{b.click()}catch(e){}});
await new Promise(r=>setTimeout(r,1500));
JSON.stringify([...p.querySelectorAll('[class*="seo-check-"]')].filter(n=>/test-fail/.test(n.className)).map(n=>(n.className.match(/seo-check-([A-Za-z]+)/)||[])[1]));

2) 판정표 (지침서 `0and1Life-Draft.md` 5-3-B가 SSOT)
⛔ 사양 — 손대지 않고 기록만: `keywordInPermalink`(공개·예약 글 주소는 바꾸지 않는다) · `hasContentAI` · `contentHasShortParagraphs` · `lengthContent`(분량은 Writer 2-5 공백 제외 1,200~2,500자) · `keywordDensity`
✅ 조치 — 기술 항목만: `keywordIn10Percent`(공감 한마디에 키워드가 자연스럽게 1회 — 문장 앞에 붙이지 않는다) · `keywordInMetaDescription`(메타 150자 이내 + 키워드로 시작) · `linksHasInternal`(공개 글 `/slug/` 1개 이상) · `contentHasAssets`(이미지 1개 이상) · **(2026-12-19 추가)** `keywordInImageAlt`(대표 이미지 alt 앞에 메인 키워드를 자연스럽게 1회 — 예: `모두의 AI 챗GPT 비교에 쓰인 …`) · `keywordInSubheadings`(FAQ 소제목을 `💬 {메인 키워드} 자주 묻는 질문`으로 — 본문 H2 문장은 바꾸지 않는다)

3) ✅ 항목이 없으면 보정 없이 점수를 그대로 기록하고 [6k]로.

4) ✅ 항목이 있을 때만: [6m-0] 탭 정리 → REST로 해당 부분만 수정 → 8초 후 검증. **재시도 1회.**

⛔ 절대 금지: core/heading 블록 추가 / 슬러그 한글화 / **위 ✅ 2곳(대표 이미지 alt·FAQ 소제목) 밖의 키워드 삽입·반복** / **점수를 위한 본문 분량 추가**(문단·FAQ·설명 문장 덧붙이기)

[6k] (2026-12-05 폐지) 현황표 SEO 셀은 갱신하지 않는다 — 점수 목표 폐지(11-27) 뒤 읽는 루틴이 없다. 점수는 STEP 7 알림과 실행 기록에만 남긴다.

[6k-M] 📱 모바일 화면 점검·보정 (2026-10-16 신설 · 2026-10-18 개정 · 2026-11-27 네이버 모바일 포맷 — [6l] 전 필수)
근거: 네이버 서치어드바이저 최근 7일(10-11~17) 모바일 노출 1.3만·클릭 190 vs PC 노출 4.4천·클릭 78. 독자 4명 중 3명이 휴대폰이다.
이 단계는 '기록'이 아니라 **'보정'**이다. 390px에서 읽기 불편한 **구조**는 Draft가 고치고 나서 [6l]로 간다. 문장·숫자·표 내용은 Writer 소관이라 기록만 한다.
기준은 지침서 `0and1Life-Draft.md` Phase 5-7. `resize_window` 는 뷰포트에 반영되지 않으므로 미리보기(`/?p={WP_POST_ID}&preview=true`) 탭 위에 **390px iframe 프레임**을 띄워 측정·스크린샷한다.

① 390px 프레임 띄우기 — 미리보기 탭에서 실행
```js
const u = location.href.split('#')[0] + (location.search ? '&' : '?') + 'mf=' + Date.now();
document.body.insertAdjacentHTML('beforeend', `<div id="mf-wrap" style="position:fixed;inset:0;z-index:2147483647;background:#e5e7eb;display:flex;justify-content:center;align-items:flex-start;padding-top:8px"><iframe id="mf" src="${u}" style="width:390px;height:844px;border:0;background:#fff;box-shadow:0 0 0 8px #111;border-radius:24px"></iframe></div>`);
```
② 로드 후 측정 (같은 도메인이라 contentDocument 접근 가능) — 🟡 항목은 **위치까지** 뽑는다. **이어서 지침서 `0and1Life-Draft.md` 5-7 ②-b 스크립트(네이버 모바일 포맷 측정 — 글자 수·키워드·숫자·3줄 요약·오늘 할 일·진행 표시·`o1-next`·차트·형광펜·소제목 색)를 같은 프레임에서 그대로 실행한다.** `{FOCUS_KEYWORD}`는 Notion 기본 정보 표 값.
```js
const d = document.getElementById('mf').contentDocument, w = d.defaultView;
const R = d.querySelector('[id$="-report"]'), P0 = R.querySelector(':scope > p');
const ps = [...R.querySelectorAll('p')].filter(p => !p.closest('figure,.trust-note') && !/^Q\./.test(p.innerText.trim()) && parseFloat(getComputedStyle(p).fontSize) >= 15);
const lines = p => Math.round(p.getBoundingClientRect().height / (parseFloat(getComputedStyle(p).lineHeight) || 30));
JSON.stringify({
  vw: w.innerWidth,
  overflowX: d.documentElement.scrollWidth > w.innerWidth,
  keepAll: ['p','h1','h2','td','strong'].map(s => { const e = R.querySelector(s); return s + ':' + (e ? w.getComputedStyle(e).wordBreak : 'none'); }).join(' '),
  screens: Math.ceil(d.documentElement.scrollHeight / 760),
  oneLiners: ps.filter(p => lines(p) <= 1).length, pCount: ps.length,
  strongCount: R.querySelectorAll('p > strong, li > strong, td > strong').length,
  longParas: ps.filter(p => lines(p) > 6).map(p => ({lines: lines(p), head: p.innerText.slice(0, 30)})),
  hiddenTables: [...R.querySelectorAll('table')].map((t, i) => ({i, cols: t.rows[0]?.cells.length, hidden: t.scrollWidth > t.parentElement.clientWidth + 2})).filter(x => x.hidden),
  heroCut: (() => { const f = R.querySelector('figure'); return !!f && f.querySelector('figcaption')?.getBoundingClientRect().height > f.getBoundingClientRect().height; })(),
  firstAnswerTop: P0 ? Math.round(P0.getBoundingClientRect().top) : -1,
  pFont: P0 ? getComputedStyle(P0).fontSize : null,
  evidence: [...R.querySelectorAll('figure.evidence-capture img')].map(i => ({shown: Math.round(i.getBoundingClientRect().width), natural: i.naturalWidth, shrink: +(i.naturalWidth / i.getBoundingClientRect().width).toFixed(1)}))
});
```
③ 한 화면씩 내리며 스크린샷 → **직접 읽는다** (k = 0, 1, 2 … 끝까지). 각 화면에서 "엄지로 넘기며 읽는 독자"가 걸리는 곳을 적는다.
```js
document.getElementById('mf').contentWindow.scrollTo(0, k * 760);
```
④ 판정
- 🔴 `overflowX` · `heroCut` → 구조 수정 후 재측정. 남으면 [6l] 금지.
- 🔴 `keepAll`에 `break-all`이 하나라도 있는데 래퍼 style은 정상 → **사이트 CSS 사고**(2026-10-20 실측). 글을 고치지 말고 STEP 7에 `🚨 사이트 CSS break-all 재발` 기재, Draft일 기록 보류.
- 🔴 (2026-11-27) `screens > 12` · `chars > 3000` · 3줄 요약(`hasSummary`) 없음 · 오늘 할 일(`hasTodo`) 없음 → Draft일 기록 보류, `Writer 소관 — 네이버 모바일 포맷 미준수`로 반려 로그.
- 🟡 **Draft가 고친다** (⑤): 래퍼에 `keep-all` 없음 · `longParas`(6줄 초과) 1건 이상 · 한 문장 문단 3개 이상 연속(`oneLinerRun ≥ 3`)이면 2~3개씩 합침(문장 불변) · `hiddenTables` 1건 이상 · `evidence.shrink > 2.5` · **(2026-11-27)** `o1-next`(섹션 끝 예고 질문 줄) 있으면 삭제 · 목차 위치 `tocPos`가 `ok`가 아니면 raw의 `[ez-toc]`를 지우고 첫 `<p class="o1-step"` 바로 앞에 `[ez-toc]` 한 줄을 넣는다(Easy TOC는 숏코드가 없으면 진행 표시와 첫 H2 사이에 목차를 끼운다) · H2 글자색이 테마색이 아니면 style `color`를 테마색으로 · H2에 `border-left` 없으면 추가 · 증빙 캡션의 `Captured` → `확인` 한국어 · 중복 캡션 하나 삭제 · **차트·표와 같은 수치를 다시 보여 주는 영상·그림**(`figure.ol-motion` 등)은 본문에서 뺀다(미디어 라이브러리는 그대로)
- 📝 기록만 (내용 소관 → Writer): `screens` 10~12 · `chars` 2,500 초과 · `kwCount ≥ 5` · `numCount > 30` · 형광펜 2곳 아님 · 진행 표시 수 ≠ 본문 H2 수 · H2 두 줄 · H2 5개 이상(FAQ 포함 6개 이상) · FAQ 3개 아님 · 3열 숫자 비교표(막대 차트 대상) · 4열 이상 표
⑤ 보정 — **구조만**. 내용 추가 금지 · 문장 수정 금지 · FAQ `<p>` 분할 금지(스키마)
- `longParas`: 해당 `<p>`를 문장 경계(`.` `?` `!` 뒤 공백)에서 2~3줄 단위로 나눈다. 나눌 경계가 없으면 기록만.
- `keepAll`: 래퍼 `<div id="…-report">` style에 `word-break:keep-all; overflow-wrap:break-word;` 추가.
- `hiddenTables`: 해당 `<table>`을 `<div style="overflow-x:auto;-webkit-overflow-scrolling:touch;margin:18px 0;">…</div>`로 감싼다(table의 margin은 0). 열은 지우지 않는다.
- `evidence.shrink > 2.5`: [4f] 📱 규격(780px 프레임·`zoom` 영역 캡처)으로 **재캡처 → 재업로드 → figure의 src·`wp-image-{ID}` 교체**. 재캡처가 불가하면 figcaption에 핵심 숫자를 글자로 덧붙인다("350kWh → 70,640원").
- 순서: [6m-0] 탭 정리 → REST POST → **8초 대기** → `<p>` 수·ld+json·evidence·freeform 마커 검증 → ①부터 재측정. **최대 2회.** 2회 후 남는 🟡는 기록하고 넘어간다.
⑥ 끝나면 프레임 제거
```js
document.getElementById('mf-wrap').remove();
```
- STEP 7 알림에 한 줄: `📱 390px: 화면 n · 글자 n · 키워드 n · 숫자 n · 3줄요약 Y/N · 할일 n · 진행표시 n/H2 n · 목차 ok/wrong · 차트/표/이미지 n/n/n · 가로넘침 0 · keepAll OK/NG · 보정 k건 · 소감 한 줄`

[6l] Draft일 기록 (STEP 6 전 과정 성공 시에만) · **[6k-M] 📱 모바일 점검 🔴 0건일 때만**
⚠️ 아래 중 하나라도 있었으면 공란으로 남긴다: Chrome 로그인 실패 / GP 레이아웃 미반영(재시도 후에도) / Rank Math 설정 throw 후 클릭 폴백까지 실패.
성공 시: 메인 테이블(현황표) "Draft일" 셀 → TODAY **한 칸만** 고친다 (실행 전 현재 셀 원문을 재확인해 old_str 구성 — "—"가 아니라 빈 칸일 수 있다). 같은 행의 다른 셀과 서브페이지는 건드리지 않는다.

[6m-0-S] 🚨 상태 확인 (2026-12-19 신설 — REST 본문 수정 전 필수)
REST로 본문을 쓰기 전에 `GET /wp-json/wp/v2/posts/{id}?context=edit&_fields=status,content` 로 **현재 상태와 현재 본문**을 다시 읽는다.
· `publish`·`future` 이거나, 내가 올린 뒤 다른 루틴(이미지 루틴 등)이 본문을 바꿨으면 **반드시 방금 읽은 현재 본문(content.raw)에 수정만 덧씌운다.** Notion 원본이나 세션 초반의 사본으로 본문을 통째로 덮어쓰지 않는다.
· 근거: 2026-12-19 #191 — 06:00 예약 발행된 글을 업로드 당시 사본으로 덮어써 대표 이미지가 1~2분간 플레이스홀더로 노출됐다. 리비전 중 author 0 이 남긴 정리본(grid-area·ld+json 빠짐)은 복원 기준으로 쓰지 않는다.

[6m-0] ⭐ 탭 정리 절차 (REST 본문 수정 전 필수)
1) 열려 있는 모든 post.php 탭에서 `wp.data.select('core/editor').isEditedPostDirty()` 확인
2) true면 `await wp.data.dispatch('core/editor').savePost()` 로 dirty 해제 (⚠️ navigate가 "Leave site?"로 막히면 억지로 뚫지 말고 이 방법을 쓴다)
3) 모든 에디터 탭을 `https://0and1life.com/wp-admin/upload.php` 로 이동
4) 그 다음에 REST POST 실행
5) **8초 대기 후** GET context=edit 으로 `<p>` 개수·길이·ld+json·evidence·freeform 마커를 검증
6) `<p>` 가 기대값보다 크게 작으면 자동저장에 덮인 것이다 → 1)부터 다시 한다

[6m] 들어오는 내부 링크 (STEP 6 성공 시 필수)
⛔ **신규 글이 공개(`publish`)되기 전에는 기존 글에 링크를 넣지 않는다.** 예약·초안 글 주소는 독자가 누르면 열리지 않는다. 이 단계에서는 대상 글 2개를 골라 대기열에만 올리고, 실제 삽입은 공개된 뒤 STEP 6-R이 한다.
  `$W queue add 2 inbound {대상 글 ID} --note "/{신규슬러그}/ | {신규 제목}"` (대상마다 한 번씩)
  신규 글이 이미 `publish` 면 대기열에 올린 뒤 같은 회차의 STEP 6-R에서 바로 들어간다.
아래 1)은 지금, 2)~4)는 STEP 6-R에서 수행한다.
현황표에서 주제가 인접한 기존 발행 글 2개를 고른다 (내부 링크를 이미 받고 있는 글 우선). 이번 글이 아웃바운드로 거는 두 글을 그대로 쓰면 상호 링크가 성립해 가장 안전하다.
1) GET /wp-json/wp/v2/posts?slug={기존슬러그}&_fields=id
2) GET /wp-json/wp/v2/posts/{id}?context=edit → content.raw
3) "함께 읽으면 좋은 글" <ul>에 `<li><a href="/{신규슬러그}/">{신규 제목}</a></li>` 추가 (섹션이 없으면 `<p><strong>함께 읽으면 좋은 글</strong></p>\n<ul>...</ul>` 신설). **(2026-11-27) 위치는 `✅ 그래서 오늘 할 일` 박스 뒤 · FAQ 앞, 항목 3개까지.** 3줄 요약·본문 섹션 사이·마무리 박스(`trust-note`) 안에는 넣지 않는다 — 결론과 궁금증 흐름을 끊는다.
4) 저장 전 여닫이 짝 검증 → [3-1] 도구로 POST → 다시 읽어 링크가 들어갔는지 확인. 종료코드 3이면 [3-2] 브라우저 경로로 1회.
   그래도 안 되면 대기열에 남겨 다음 회차에 다시 한다(STEP 6-R 5). 신규 글 업로드 결과는 그대로 둔다.
   ⚠️ 짝 검증은 정규식 `<ul[\s>]` 로 센다 (`<ul style="...">` 때문에 단순 문자열 비교는 오탐)
   ⚠️ 전송 직전 `[ -f "$f" ]` 로 페이로드 파일 존재 확인
   ⚠️ 대상 글의 에디터 탭이 열려 있으면 [6m-0]을 먼저 거친다

[6n] 트랙 S 빠른 발행 알림
⛔ **이 루틴의 권한은 draft 작성·수정까지다. 발행(publish)·예약발행(future) 상태 변경은 어떤 경우에도 하지 않는다.**
Track 행이 "S"로 시작하는 글은 정보만 정리해 알린다:
1) GET /wp-json/wp/v2/posts?status=future&per_page=20&_fields=id,date (읽기 전용)
2) 내일부터 하루씩 06:00 KST 슬롯을 훑어 비어 있는 첫 날짜를 찾는다
3) STEP 7에 기재: "⚡ 트랙 S 글 — 시의성 소재({헤드 요약}). 빠른 발행 권장, 현재 빈 슬롯: {날짜} 06:00 (이미지 삽입 후 04:40 5번 루틴이 자동 예약)"
   ⚠️ 이 빈 슬롯은 `warnings` 에 "예약은 사용자"로 적지 않는다(2026-12-23 개정). 04:20 이미지 루틴이 대표 이미지를 넣으면 04:40 `GSC-Daily-Report-Routine.md` 0-B행이 빈 날부터 채운다. 사용자가 할 일이 아니다.
트랙 L 글은 이 알림을 쓰지 않는다. 예약은 트랙 S와 똑같이 5번 루틴의 0-B행이 자동으로 한다.

[6o] 카테고리 균형 점검 (보고 전용 — v2 개정 2026-09-07)
판정 기준은 **[0-6]에서 읽어둔 Writer 1-3 R1~R6 전문**이다. 이 프롬프트에는 수치를 두지 않는다.

1) 현황표에서 최근 7일(오늘 포함) 글의 **카테고리 · Head Type · 네이버 검증 등급(N-통과/N-구글전용) · 형식**을 뽑는다.
   ⚠️ Head Type을 같이 뽑아야 한다 — R1의 시즌 예외를 적용하려면 필요하다. 현황표에 없으면 서브페이지 기본 정보 표에서 읽는다.
2) [0-6]의 R1~R6을 **예외 조항까지 포함해** 그대로 적용해 위반 항목을 가린다.
3) 위반이 있으면 STEP 7에 `⚠️ 카테고리 균형 — {규칙번호}: {내용}` 형식으로 명시한다. 어떤 규칙(R1~R6) 위반인지 번호를 반드시 적는다.
4) R1 초과를 보고할 때는 **시즌 예외를 적용한 뒤의 카운트인지 함께 밝힌다.** 예: `R1: 📐 3건(시즌 제외 후 3건) — 한도 2 초과`

⚠️ 이 루틴은 카테고리를 바꾸지 않는다 — **위반 사실을 보고만 한다.** 배정은 Writer 루틴의 책임이다. 조용히 넘어가지 말 것.
⚠️ [0-6] 조회에 실패했으면 판정을 생략하고 `⚠️ 카테고리 균형 판정 불가 — Writer 지침 접근 실패` 만 기재한다. **낡은 사본·기억으로 대신 판정하지 않는다.**
⚠️ 발행량 가드(F등급)도 Writer 소관이다. [0-6]에서 읽은 '발행량 가드' 문단 기준으로 해당되면 STEP 7에 `⚠️ F등급 {n}% — 정리 우선 구간` 을 덧붙인다.

STEP 6-R — 공개된 글의 내부 링크 넣기 (신규 글이 없어도 매번)
1) `$W queue list 2` — 비어 있으면 STEP 7로.
2) 항목마다 `note` 의 신규 글 상태를 먼저 본다: `$W send 0and1life GET "posts?slug={신규슬러그}&status=any&context=edit&_fields=id,status"`
   · `publish` → 3)으로 · `future`·`draft`·`pending` → **그대로 둔다**(`queue try` 도 하지 않는다. 다음 회차에 다시 본다) · 결과가 없으면 `queue done {id}` 로 닫는다.
3) 대상 글(`post_id`)의 **현재 본문**을 다시 읽는다. 그 슬러그 링크가 이미 있거나 "함께 읽으면 좋은 글"이 이미 3개면 `queue done {id}` 로 닫는다.
4) [6m] 3)~4)의 위치·개수·짝 검증 규칙대로 넣고, 다시 읽어 확인되면 `queue done {id}`.
5) 전송이 막혀 못 넣었을 때만 `queue try {id}`(3회째에 자동으로 멈춘다). 결과는 STEP 7에 `🔁 내부 링크 넣음 {n} · 공개 대기 {m} · 실패 {k}` 한 줄.

STEP 7 — 완료 알림 (이전 단계의 성공 여부와 무관하게 반드시 실행)

신규 있음: "0and1Life 발행완료 ✅ draft {N}개 | 관문반려 {R}건 | 인바운드링크 {이번에 넣은 수}건 | SEO {점수}점 | FAQ스키마 {F}건 | 오류 {E}개 ({TODAY_KST})"
⚠️ STEP 0 결과를 한 줄로 함께 기록한다 — 조회 실패([0-5]) / 캐시 사고([0-3]) / 조항 자동 신설([0-4], 조항번호 + 전문) / Writer 조회 실패([0-6]) / 진짜 상충. 캐시 사고를 상충으로 쓰지 않는다.
신규 없음: "0and1Life 자동 체크 완료 — 신규 글 없음 ({TODAY_KST})"

아래 해당 시 각각 한 줄 덧붙인다:
- [6o] 균형 위반 → "⚠️ 카테고리 균형 — {규칙번호}: {내용}" (R1 초과는 시즌 예외 적용 여부 병기)
- [6o] 판정 불가 → "⚠️ 카테고리 균형 판정 불가 — Writer 지침 접근 실패"
- [6o] F등급 가드 해당 → "⚠️ F등급 {n}% — 정리 우선 구간"
- 히어로 플레이스홀더 → "히어로 플레이스홀더 — 이미지 루틴 대기"
- 조치 불가 항목만 남아 보정을 생략 → "SEO {n}점 — 실패 {항목들} 전부 조치 불가(구조적/PRO), 보정 생략"

🚨 오류 처리
WordPress API 실패 | [3-1] 도구의 종료코드대로 처리(3 → [3-2] 1회, 4 → 조회 후 판단) → 그래도 실패면 로그 기록 후 다음 포스트 진행
Notion 페이지 없음 | 로그 기록 후 다음 포스트 진행
pw.txt 접근 실패 | [3-0] 1) bash 탐색부터 재확인 → 실패 시에만 request_cowork_directory 1회 → 그래도 실패면 [3-2] nonce 폴백. 셋 다 불가하면 [3-3]대로 로그 후 STEP 7
승인 창 무응답(AbortError) | 같은 호출을 반복하지 않는다. 즉시 다음 폴백으로 이동하고 "무인 시간대 승인 대기 실패"로 기록
Chrome 로그인 실패 | GP/Rank Math 미설정 로그, 업로드는 유지, Draft일 공란 유지. 로그인 폼 대신 제출 금지
본문 `<p>` 대량 소실 발견 | 에디터 자동저장에 덮인 것 — [6m-0]으로 탭 정리 후 REST 재복원, 8초 후 재검증
navigate가 "Leave site?"로 막힘 | savePost() 1회로 dirty 해제 후 이동. 억지로 뚫지 말 것
GitHub 지침 fetch 실패 | [0-5] 저장소 루트 1회 → Chrome 1회 → 실패 시 이 프롬프트의 [4f]·[6j] 규칙만으로 진행 + 오류 로그 기록 (조항 자기보완 금지)
Writer 지침([0-6]) fetch 실패 | 저장소 루트 1회 → Chrome 1회 → 실패 시 **[6o] 판정만 생략**하고 draft 작업은 정상 진행. STEP 7에 "카테고리 균형 판정 불가" 기재. 사본·기억으로 대신 판정 금지
균형 규칙 수치가 필요한데 Writer를 못 읽음 | 판정하지 않는다. 불완전한 판정이 판정 없음보다 나쁘다 (2026-09-07 시즌 예외 누락 오탐 사례)
조항이 지침서에 안 보임 | [0-3] 3단 검증(캐시버스터 → Chrome → 확정). 찾으면 그 기준 사용하고 캐시 사고로 기록(상충 아님)
3단 검증 후에도 조항 결번 | [0-4] 조항을 직접 작성해 로컬 0and1Life-Draft.md 에 추가 → 즉시 적용해 배포 계속 → STEP 7 알림에 전문 기록(Notion에는 쓰지 않는다). 커밋·푸시는 사용자
지침서 개정 이력이 루틴이 아는 버전보다 낮음 | 캐시 사본 의심 — 새 ?cb= 로 재조회 + Chrome 재확인. 캐시로 확인되면 상충 보고 금지
Rank Math store 미등록 | 3초 대기 재시도 → 실패 시 클릭 폴백
Rank Math 점수가 낮음 | (2026-12-19) 70점 이상 권장 — [6j] ✅ 항목을 보정, 그래도 70 미만이면 그 점수로 넘어가고 STEP 7에 경고 한 줄. 분량·키워드 반복은 늘리지 않는다
캡처 대상이 행정규칙 별표 | HTML 렌더링 불가 — 법령 조문으로 대체하고 경로 변경 사실 기록
슬러그 중복이지만 GP/RankMath 미설정 | STEP 6부터 재개 ([4c] 참고)
관문 반려 ([4f] 불통과) | 반려 로그 행 추가 + Draft일 공란 유지 + 다음 포스트 진행

---

## 🧾 마지막 STEP — 실행 기록 한 줄 (관제탑용 · 2026-10-12 추가)

이 루틴이 **어떤 경로로 끝나든**(정상 완료 · 대상 없음 · 조기 종료 · 오류 · 마감 중단) 끝내기 직전에 반드시 아래 한 줄을 남긴다. 관제탑이 이 기록으로 실제 성공·실패를 보여 준다. 실행을 시작할 때 KST 시각(HH:MM)을 기억해 둔다.

- 위치: `{CR}\control_tower\runs\YYYY-MM.jsonl` (PC 셸 `$HOME/mnt/Claude/control_tower/runs/`, 없으면 만든다)
- 한 회차에 한 줄만 덧붙인다. 기존 줄은 고치거나 지우지 않는다.
- `result`: `성공`(할 일을 다 함) · `부분`(일부만) · `건너뜀`(대상 없음) · `실패`(오류·마감)
- `count`: 이번 회차에 WP에 초안으로 올린 글 수(코드의 `0`을 그 수로 바꾼다). 없으면 0
- `summary`: 60자 이내 한 줄 / `warnings`: 사용자가 봐야 할 것만, 없으면 빈 목록
- 자격증명 값·URL 쿼리스트링은 넣지 않는다.

```bash
python3 - <<'PY'
import json, os, datetime
now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))
root = os.path.expanduser("~/mnt/Claude/control_tower/runs")
os.makedirs(root, exist_ok=True)
rec = {"routine": "2. 0and1life wordpress draft", "file": "Schd_0and1Life-Draft.md",
       "date": now.strftime("%Y-%m-%d"), "start": "{시작 HH:MM}",
       "end": now.strftime("%H:%M"), "result": "{성공|부분|건너뜀|실패}",
       "count": 0, "summary": "{한 줄 요약}", "warnings": []}
with open(os.path.join(root, now.strftime("%Y-%m") + ".jsonl"), "a", encoding="utf-8") as f:
    f.write(json.dumps(rec, ensure_ascii=False) + "\n")
PY
```
