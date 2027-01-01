# Schd_KoreaPlug-Revenue — KoreaPlug 수익·유입 루틴 (Cowork 예약 작업 `7. KoreaPlug 수익·유입`)

> 🖥️ **실행 환경 공통(2026-11-18 새 PC 이전)** — 이 블록이 문서 안의 옛 경로·셸 전제보다 우선한다.
> - **연결 폴더 루트 `CR`** = `get_device_info.connectedFolders` 첫 항목(현재 `C:\Users\USER\Documents\Claude`, 이전 PC는 `C:\Users\win\Documents\Claude`). 문서의 `{CR}`·`$HOME/mnt/Claude`·`~/mnt/Claude`는 모두 이 폴더를 가리킨다. 사용자 이름(`win`/`USER`)을 경로에 박아 쓰지 않는다.
> - **실행 모드**: 도구 목록에 `mcp__remote-devices__device_bash`가 있으면 **셸 모드**(문서의 bash 블록을 PC 셸에서 그대로). 없으면 **브리지 모드** — PC 미연결이 아니므로 종료하지 않고 아래로 바꿔 수행한다(새 PC 기본).
>   - 목록·존재 확인 = `device_list_dir` · 읽기 = `device_stage_files` → 클라우드 `/mnt/user-data/uploads/…`
>   - 쓰기·수정 = 클라우드에서 만들어 `/mnt/user-data/outputs/…`에 두고 `device_commit_files`(기존 파일은 스테이징 때 `mtimeMs`를 `expectedMtimeMs`로)
>   - 문서의 bash·python 블록 = 필요한 파일을 스테이징해 **클라우드 Bash**에서 `$HOME/mnt/Claude`를 스테이징 폴더(`/mnt/user-data/uploads/Claude`)로 바꿔 실행하고, 바뀐·새 파일만 커밋한다. 네트워크(WP REST·네이버 API 등)는 클라우드에서 된다. 자격증명은 스테이징한 `{CR}\pw.txt`에서 환경변수로만 읽고 값은 출력하지 않는다
>   - Windows에서만 되는 일(네이버 확장 큐·`py -3.12` 스크립트) = `{CR}\naver_blog\tasks\run\` · `tasks\pending\`에 JSON을 커밋하고 `device_list_dir`로 `run_done`·`done`을 기다린다(클라우드 `sleep 60`). 큐 서버가 60초 안에 ping에 답하지 않으면 그 부분만 건너뛰고 보고에 `⛔ 큐 서버 꺼짐`을 적는다
>   - 삭제는 어떤 모드에서도 문서가 허용한 것만, 브리지 모드에서는 할 수 없으므로 보고에 남긴다
>   - 마지막 '실행 기록 한 줄'은 `{CR}\control_tower\runs\YYYY-MM.jsonl`을 스테이징해 클라우드에서 한 줄 덧붙이고(코드의 `root`를 스테이징 폴더로) `expectedMtimeMs`와 함께 같은 경로로 커밋한다(없으면 새로 만든다)

*매일 **05:30 KST** 실행(예약 작업 `7. KoreaPlug 수익·유입` 실제 시각 — 2026-11-24 새 PC 이전 때 변경, 종전 07:00) · **07:50 마감** · 요일마다 한 가지 일만 깊게 한다.*
*원본 문서: `{CR}\blog\Schd_KoreaPlug-Revenue.md` — 예약 작업은 이 문서를 읽는 진입점만 갖는다. 고칠 때는 이 문서만 바꾼다.*

날짜: 실행 시점의 실제 KST 날짜와 요일을 쓴다. 이 프롬프트에 적힌 고정 날짜는 무시한다.

## 왜 이 루틴인가 (2026-10-10 사용자 확정)

- 클릭률(CTR) 개선 루틴은 2026-09-24~10-10 동안 29편을 고쳤지만, 확실히 좋아진 글은 2편(주당 클릭 +17)뿐이었다. 같은 기간 추석 글 몇 편이 28일 클릭 416회를 냈다. 이 사이트의 병목은 클릭률이 아니라 **노출과 수익 구조**다.
- 현재 수익은 0원이다. 애드센스는 2026-10-05에 2차 반려됐다(사유: "가치가 별로 없는 콘텐츠"). 아마존 제휴는 아직 시작하지 않았다. 쇼츠 자동화는 2026-08-10 이후 멈춰 있다.
- 그래서 이 루틴은 세 가지를 순서대로 키운다. **① 애드센스 승인 → ② 아마존 제휴 준비 → ③ 유튜브 채널.** 유튜브는 블로그 유입 통로이면서 아마존 인플루언서 프로그램의 심사 근거가 된다.

## 요일별 일

| 요일 (KST) | 모듈 | 한 줄 |
|---|---|---|
| 월·목 | **A. 애드센스 재신청 준비** | 진단(2026-10-05)의 배치 A~G를 승인함 방식으로 하나씩 처리한다 |
| 화·금 | **B. 아마존 준비** | 클릭이 나는 글에서 "물건이 필요한 순간"을 찾아 상품 자리 목록을 쌓는다. 가입 전에는 링크를 넣지 않는다 |
| 수·토 | **C. 유튜브(쇼츠)** | 블로그 글 1편을 실사+모션그래픽 쇼츠로 만든다 — 저장 직후 큐 서버로 비공개 업로드 + 올린 날 08:00 KST 예약 공개(2027-01-02), 실패하면 06:10 자동(2026-12-23) |
| 일 | **D. 주간 수익 보고** | 애드센스·아마존·유튜브·외부 유입을 표 하나로 보고한다 |

사용자가 그날 다른 모듈을 지시하면(예: "오늘은 C") 그 모듈을 한다. 수동으로 다시 실행해도 `state.json` 의 그날 완료 표시가 있으면 이어서 하거나 건너뛴다.

---

## ⛔ 절대 규칙 (모든 STEP 에 우선)

1. **삭제 0건.** 글·미디어·리비전·파일·예약 작업·유튜브 영상을 지우지 않는다. 진단에 "삭제"로 적힌 항목도 이 루틴에서는 noindex 까지만 하고, 삭제는 사용자에게 넘긴다.
2. **게시·공개는 사용자가 한다.** 글의 발행 상태(`status`)를 공개로 바꾸지 않는다. 유튜브는 PC 공정(실패하면 STEP 5-2 7-1의 크롬 업로드)이 **비공개**로만 올린다. **쇼츠는 업로드할 때 예약 공개 시각까지 지정한다**(2026-12-27 사용자 지시, STEP 5-2 「예약 공개」 — 예약 시각에 YouTube가 공개). 그 밖의 공개 전환과 썸네일 업로드는 사용자가 한다. 블로그 글은 이 예외에 들지 않는다. 고정 댓글 게시·고정과 블로그 글에 쇼츠 삽입은 **사용자가 공개한 영상에만** 루틴이 한다(2026-12-22 사용자 지시, `대본만들기.md` 7-0장).
3. **사용자 확정(2026-11-26): 모든 제안은 자동 승인이다.** 루틴은 제안을 `koreaplug-revenue\승인.md`(루틴 전용 작업 목록 — 사용자는 관리하지 않는다)에 처음부터 `[x]` 로 적고, 해당 요일 회차에 실행한다. 사용자 승인을 기다리지 않는다.
4. **애드센스 광고 코드를 건드리지 않는다.** WPCode 스니펫 `999`, ads.txt, 헤더 영역은 읽기만 한다. 상세 규칙은 `Schd_KoreaPlug-Draft.md` STEP -1 을 따른다.
5. **변경 금지:** 슬러그(URL), Focus Keyword 첫 항목, 카테고리, 발행일, 대표 이미지. 기존 1급 자료·캡처·표·이미지·내부 링크는 지우지 않는다(위치 이동은 가능).
6. **다른 루틴과 겹치지 않는다.** REST 응답의 `modified` 가 최근 14일 안인데 이 루틴의 기록(`koreaplug-revenue\log.md`)에 없으면 Writer·사용자가 고친 글이다. 그 회차에는 손대지 않고 보고에 적는다. **제목 동결(Writer v13.12 `0-5` 제목 교체 공통 규칙, 2026-11-26 추가)**: 발행 목록의 `[U/…]` 행이나 이 루틴의 `log.md`에 제목·본문 구조를 바꾼 기록이 있는 글은 바꾼 날부터 **14일(그 글의 28일 노출이 500 미만이면 28일)** 동안 제목·H2 구성을 바꾸는 항목(`통합`의 대표 글 · `보강` · `템플릿 정리`)을 실행하지 않고 다음 회차로 미룬다 — 효과를 섞으면 무엇이 통했는지 판정할 수 없다. `revenue_0and1life\`(0and1Life 수익 루틴 전용 폴더)는 읽지도 쓰지도 않는다.
7. **계정 만들기·로그인·결제·자격증명 입력을 하지 않는다.** 아마존 제휴 가입, 애드센스 재검토 요청 버튼, 유튜브 채널 설정 저장은 사용자가 한다(채널 프로필 링크는 2026-12-21 사용자 지시로 설정 완료 — 루틴은 바꾸지 않는다). `pw.txt` 값은 출력하지 않는다.
8. **git commit·push 를 하지 않는다.** 사용자가 직접 한다.
9. **구글 API(`*.googleapis.com`)는 호출하지 않는다.** 이 환경에서 403 이다(2026-09-24 실측). 서치콘솔·GA4·유튜브 스튜디오는 로그인된 크롬 화면으로만 읽는다.

⚠️ [무인 실행] 사람이 없는 시간에 실행된다. 승인이 필요한 도구 호출은 그것 없이는 진행할 수 없음을 확인한 뒤에만 한다. 승인 창이 응답 없이 닫히면 재시도하지 않고 보고에 적는다.

⚠️ [시간] 05:00 0and1Life 수익 루틴·06:20 인스타 릴스 루틴이 같은 크롬을 쓴다. 이 루틴은 **자기 탭 그룹의 탭만** 쓰고 끝나면 닫는다. 05:30 시작이라 작업 시간은 07:50 마감까지다 — 승인 실행을 먼저 하고 새 제안은 남은 시간에 한다. **07:50 KST 가 되면 하던 일을 멈추고** 상태를 `state.json` 에 남긴 뒤 STEP 9(보고)로 간다. 다음 회차가 이어서 한다.

⚠️ [작업 공간 대체] `device_bash` 가 `Workspace unavailable` 이면 재시도하지 말고, `device_stage_files` 로 필요한 파일을 클라우드로 가져와 클라우드 `Bash` 에서 실행한 뒤, `device_commit_files`(`expectedMtimeMs` 지정)로 되돌려 쓴다. koreaplug.com REST 는 클라우드에서도 접근된다.

---

## 실행 자산

| 무엇 | 위치 | 비고 |
|---|---|---|
| 작업 폴더 | `{CR}\koreaplug-revenue\` | 이 루틴이 쓰는 모든 기록. ⛔ `revenue_0and1life\`(0and1Life 수익 루틴 전용)는 읽지도 쓰지도 않는다 |
| 진행 상태 | `koreaplug-revenue\state.json` | 회차·모듈별 진행, 승인 항목 처리 이력, 체크리스트 |
| 작업 목록 | `koreaplug-revenue\승인.md` | 루틴 전용. 제안을 `[x]`(자동 승인)로 적고 실행 후 "→ 완료"를 붙인다. 사용자는 건드리지 않는다 |
| 작업 기록 | `koreaplug-revenue\log.md` | 최신이 위. 무엇을 바꿨는지, 전후 값 |
| 백업 | `koreaplug-revenue\backups\` | 글을 바꾸기 전 REST `context=edit` 응답 원본 |
| 애드센스 | `koreaplug-revenue\adsense\checklist.md` | 재신청 체크리스트와 진행률 |
| 아마존 | `koreaplug-revenue\amazon\placements.csv` · `koreaplug-revenue\amazon\config.json` | 상품 자리 목록 · 제휴 태그(가입 후 사용자가 기입) |
| 유튜브 | `koreaplug-revenue\youtube\health-{날짜}.md` · `koreaplug-revenue\youtube\채널제안.md` | 공정 점검 결과 · 채널 기본기 제안 |
| 주간 보고 | `koreaplug-revenue\report-{날짜}.md` | 일요일 산출물. 대화에도 첨부한다 |
| 진단 원본 | `{CR}\koreaplug_audit_2026-10-05\` | `koreaplug_진단_개선안_2026-10-05.md`(배치 A~G) · `content_audit.json`(글 173편별 `action`·`dup_cluster`·`value_score`) |
| 쇼츠 공정 (2026-12-12 모션그래픽) | `{CR}\shorts\` | `대본만들기.md`(SSOT · v2.0) · `motion\`(키트) · `bgm\` · `episodes.csv` · `out_{slug}_mg\` · `upload_{slug}.bat` · `shorts_upload.py`(비공개 업로드) — 옛 `pipeline.py`·`queue\`·`broll\` 는 쓰지 않음 |
| 글 점검 도구 | `{CR}\gsc-ctr\rm_check.py` · `gsc-ctr\work\pubcheck.py` | Rank Math 근사 점검 · 공개 페이지(구글봇) 점검 — 옛 CTR 루틴 자산을 그대로 쓴다 |
| 자격증명 | `{CR}\pw.txt` | `KOREAPLUG_WP_USER` · `KOREAPLUG_WP_APP_PASSWORD` — 값 출력 금지 |
| 분석 대장 (2026-12-31) | `{CR}\blog\reports\KoreaPlug-분석대장.md` | 지금까지 한 분석 · 바꿔 본 것 · 판정 대기. 아래 「분석 대장」 규칙 |

설정값(사용자만 수정):
```
DEADLINE_KST         = 07:50
A_PROPOSE_PER_RUN    = 5      # 애드센스 모듈이 한 회차에 새로 제안하는 항목 수
A_EXECUTE_PER_RUN    = 10     # 승인된 항목을 한 회차에 실행하는 최대 수
B_PROPOSE_PER_RUN    = 5      # 아마존 모듈이 한 회차에 새로 찾는 상품 자리 수
AMAZON_READY_SLOTS   = 15     # 상품 자리가 이 수 이상 쌓이면 "가입할 때" 판정의 첫 조건
AMAZON_READY_CLICKS  = 1500   # 블로그 28일 클릭이 이 이상이거나
AMAZON_READY_SHORTS  = 10     # 공개된 쇼츠가 이 편수 이상이면 "가입할 때" 알림
C_SCRIPTS_PER_RUN    = 1      # 유튜브 모듈 회차당 대본 수(수·토 → 주 2편)
```

---

## 유튜브 크롬 접속 (스튜디오를 읽거나 올리기 전 공통 · 2026-12-27 사용자 지시)

Korea_Plug 채널은 **jc 계정으로 로그인된 Chrome** 에 있다. 이 Chrome 은 다른 채널(`왓's 베버리지` 등)로 열려 있을 때가 많으므로, `studio.youtube.com` 을 바로 열지 말고 아래 순서로 들어간다.

1. `https://www.youtube.com/channel_switcher` 를 열고 **Korea_Plug** 를 누른다. 활동이 개인 계정으로 집계된다는 안내창이 뜨면 `확인` 을 누른다.
2. `https://studio.youtube.com/channel/UCUfedjYdbmQoSVVU5ELcjpg/videos/short` 를 연다.
3. 화면 오른쪽 위에 `Korea_Plug` 가 보이는지 확인한다. 안 보이거나 "권한이 없습니다"가 나오면 `계정 전환` 에서 Korea_Plug 를 한 번 더 고른 뒤 2번을 다시 연다. 그래도 안 되면 `유튜브 미확인` 으로 적는다.
4. 채널 전환 말고는 계정 로그인·로그아웃·채널 만들기·설정 저장을 하지 않는다. 로그인 화면이 나오면 아무것도 누르지 않는다.

---

## 분석 대장 (2026-12-31 사용자 지시)

같은 분석과 같은 변경을 되풀이하지 않기 위한 규칙이다.

- **새 제안 전에 읽는다.** STEP 1-2 · 3-2의 새 제안, STEP 7의 원인 설명, 이 문서를 고치자는 제안을 만들기 전에 `{CR}\blog\reports\KoreaPlug-분석대장.md`를 읽는다. 「2. 바꿔 본 것과 결과」에 이미 결과가 난 변경은 다시 제안하지 않는다. 「3. 판정을 기다리는 것」에 걸린 항목은 판정 전에 건드리지 않는다.
- **한 일은 적는다.** 원인 분석을 했거나 글 여러 편에 걸친 새 종류의 변경을 시작했으면 대장 「1. 분석 기록」 맨 위에 한 줄(날짜 · 물은 것 · 결론 · 원문 위치)을 더한다. 승인함의 개별 항목 실행은 적지 않는다(`log.md`로 충분하다).
- **일요일(STEP 7)** 에는 대장 「3. 판정을 기다리는 것」에서 판정일이 지난 줄을 `report-{TODAY}.md`의 「사용자 할 일」에 적는다. 판정 자체는 `Routine_KoreaPlug-Verdict.md`가 한다.
- 대장의 줄은 지우지 않는다. git 커밋은 사용자가 한다.

---

## STEP 0 — 시작 (매 회차 공통)

1) `TODAY`(KST, YYYY-MM-DD)와 요일, 지금 시각을 기록한다. 07:50 이 지났으면 STEP 9 만 한다.
2) 폴더 확인:
```bash
C=$HOME/mnt/Claude; R=$C/koreaplug-revenue
ls $C/pw.txt $C/shorts/대본만들기.md $C/koreaplug_audit_2026-10-05/content_audit.json >/dev/null && echo OK
mkdir -p $R/backups $R/adsense $R/amazon $R/youtube
[ -f $R/state.json ] || echo '{"runs":{},"approvals":{},"checklist":{},"amazon":{},"youtube":{}}' > $R/state.json
[ -f $R/log.md ] || printf '# KoreaPlug 수익·유입 기록 (최신이 위)\n' > $R/log.md
```
   - `No folders are connected` 오류면 `device_request_folder_access { paths: ["C:\\Users\\win\\Documents\\Claude"] }` 를 **1회만** 하고, 실패하면 STEP 9 로 가서 `⛔ PC 폴더 미연결` 을 보고한다. **조용히 성공으로 끝내지 않는다.**
   - `Workspace unavailable` 이면 상단 [작업 공간 대체] 경로로 간다.
   - bash 는 호출마다 새 셸이다. 위의 `C=…; R=…` 줄을 이후 호출마다 맨 앞에 다시 넣는다.
3) 자격증명 확인(값은 출력하지 않는다):
```bash
cd $HOME/mnt/Claude
get(){ grep "^$1=" pw.txt | head -1 | cut -d'=' -f2- | tr -d '\r\n' | sed 's/^\xEF\xBB\xBF//; s/^ *//; s/ *$//'; }
U=$(get KOREAPLUG_WP_USER); P=$(get KOREAPLUG_WP_APP_PASSWORD)
curl -s -o /dev/null -w "WP %{http_code}\n" -u "$U:$P" "https://koreaplug.com/wp-json/wp/v2/users/me?context=edit"
```
   200 이 아니면 글을 바꾸는 단계만 건너뛰고(제안·점검·보고는 진행) 보고에 적는다.
4) 승인함 읽기 — `koreaplug-revenue\승인.md` 에서 `[x]` 이면서 `state.json.approvals` 에 `done` 이 없는 항목을 모은다(`APPROVED`). **그날 모듈의 승인 항목만** 실행한다(A 항목은 월·목, B 항목은 화·금, C 항목은 수·토). 일요일에는 실행하지 않고 개수만 센다.
5) 요일로 모듈을 정한다: 월·목 → STEP 1(A) · 화·금 → STEP 3(B) · 수·토 → STEP 5(C) · 일 → STEP 7(D). 그 STEP 을 마치면 STEP 9 로 간다.

---

## STEP 1 — A. 애드센스 재신청 준비 (월·목)

### 1-1. 승인된 항목 실행 (최대 `A_EXECUTE_PER_RUN`건)

`APPROVED` 의 A 항목을 위에서부터 처리한다. 항목마다:

1. **백업** — `GET /wp-json/wp/v2/posts?slug={slug}&context=edit&_fields=id,slug,status,modified,meta,content` 응답을 `koreaplug-revenue\backups\{slug}-{TODAY}.json` 에 저장한다. 실패하면 그 항목은 건너뛴다.
2. **외부 수정 확인** — 절대 규칙 6. 걸리면 건너뛰고 보고한다.
3. **종류별 실행**

| 종류 | 루틴이 하는 일 (REST) | 사용자가 하는 일 |
|---|---|---|
| `noindex` | ① 1-2 의 **순위 확인**을 실행 직전에 한 번 더 한다(3위 이내 검색어가 생겼으면 보류). ② `POST /wp-json/rankmath/v1/updateMeta` 에 `{"objectType":"post","objectID":{id},"meta":{"rank_math_robots":["noindex","follow"]}}` 를 보낸다(응답 `{"slug":true,…}`). ③ 공개 페이지(구글봇 UA, `?nc=` 캐시 우회)의 `<meta name="robots">` 가 `noindex, follow` 인지 확인한다. ④ 사이트 안에서 그 글을 가리키는 내부 링크 수를 세어 보고에 적는다(0이 아니면 다음 A 회차에 `내부링크 제거`로 제안). ⑤ 응답이 403·오류이거나 공개 페이지에 반영되지 않으면 그대로 두고 "사용자 작업"으로 넘긴다. 발행 상태·슬러그는 바꾸지 않는다 | (실패했을 때만) 글 편집 → Rank Math → 고급 → No Index |
| `통합` | 대표 글에 흡수할 내용이 있으면 대표 글 본문에 섹션(H2)을 추가한다. 흡수되는 글의 클릭 있는 H2 제목을 그대로 쓴다. 그다음 흡수되는 글을 `noindex` 처리하고(위 `noindex` 행과 같은 방법), **301 을 루틴이 브라우저로 등록한다** — 크롬 자기 탭 그룹에서 `https://koreaplug.com/wp-admin/admin.php?page=rank-math-redirections&new=1` 을 열어 Source URLs 에 흡수 글 슬러그(`Exact`), Destination URL 에 `https://koreaplug.com/{대표 slug}/`, `301 Permanent Move`·`Activate` 를 확인하고 `Add Redirection` 을 누른다. 등록 전에 같은 화면 목록에서 같은 발신 슬러그가 있는지 보고, 있으면 새로 만들지 않는다(연쇄 리디렉션이 생기면 기존 줄의 수신만 대표 글로 고치는 것은 사용자에게 넘긴다). 등록 후 `curl` 로 흡수 글 주소가 `301 → 대표 글` 인지 확인한다. wp-admin 로그인 화면이 나오면 아무것도 누르지 않고 301 만 "사용자 작업"으로 넘긴다. `rankmath/v1/updateRedirection` REST 는 쓰지 않는다(저장 안 됨) ⚠️ 흡수 후에도 대표 글 본문은 **1,300단어 이하**(`KoreaPlug-Writer.md` 2-5, 2026-10-16) — 넘으면 흡수 섹션을 표·목록으로 압축하거나 대표 글의 중복 문단을 줄인다. ⛔ 실행 직전 1-2 의 **순위 확인을 한 번 더** 한다 — 승인 뒤에 순위가 3위 이내로 올랐으면 실행하지 않고 보고에 "순위 상승으로 보류"를 적는다(2026-11-25) | (루틴이 301 을 못 넣었을 때만) Rank Math → 리디렉션 → `구 슬러그 → 대표 슬러그` 301 등록(루틴이 보고에 정확한 쌍을 적는다). 통합 후 7일·28일에 대표 글이 흡수 글의 상위 검색어로 노출되는지 확인하고, 노출이 사라졌으면 되돌린다(재발행 → 리디렉션 비활성화 → Rank Math 고급 No Index 해제 → 사이트맵 설정 `제외 게시물`에서 ID 제거) |
| `보강` | 진단 `content_audit.json` 의 `val_parts` 가 낮은 항목(수치·출처·한글 원문·1인칭 확인)을 1차 출처로 확인한 사실로만 채운다. 근거 없는 경험담·인용은 지운다. 분량 ±40% 안에서 고치되 **1,300단어를 넘기지 않고** 📱 모바일 가독성(문단 40단어·문장 20단어 안팎·3열 표 — Writer 2-5)을 지킨다 | — |
| `템플릿 정리` | 진단 배치 E 의 1~7을 그 글에 적용한다: "Last updated \| N min read" 줄, Core Fact 블록, "Where This Guide Breaks Down / Quick Answers / Key points" H2, 반박형 오프너, Focus Keyword 15회 이상 반복, 낚시형 부제, 60자 넘는 SEO 제목. SEO 제목을 줄이면 WP 제목·본문 `<h1>`도 같은 문자열로 바꾼다(Writer v13.12 `0-5`, 세 곳 동일) | — |
| `내부링크 제거` | 미발행 글을 가리키는 링크의 `<a>` 만 풀고 앵커 글자는 남긴다 | — |
| `사이트 설정` | 하지 않는다(배치 A·B 의 플러그인·WPCode·리디렉션 설정) | 보고에 적힌 화면·버튼대로 사용자가 한다 |

4. **검증** — 본문을 바꾼 항목은 `python3 gsc-ctr/rm_check.py` 로 수정 전·후를 비교해 통과 수가 줄면 백업으로 되돌린다. 단 **분량 항목(`lengthContent`·단어 수) 하나만 줄어든 경우는 되돌리지 않는다** — 2026-10-16 분량 상한(Writer 2-5)에 따른 의도된 감소다. `python3 gsc-ctr/work/pubcheck.py` 로 공개 페이지를 구글봇 관점에서 확인한다(200·canonical·H1 1개·JSON-LD 파싱). 이상이 있으면 즉시 백업으로 되돌린다.
5. **기록** — `state.json.approvals.{id} = {done: TODAY, result, before, after}`, `log.md` 맨 위에 한 줄. `승인.md` 의 그 줄 끝에 ` → 완료 {TODAY}` 를 붙인다(`[x]` 는 그대로 둔다).

### 1-2. 새 제안 (최대 `A_PROPOSE_PER_RUN`건)

1. `content_audit.json` 과 진단 개선안 §3 을 읽어, 아직 `승인.md` 에 없는 항목을 배치 순서대로 고른다. 순서: **배치 D(약한 글 noindex) → 배치 C(중복 통합, 클러스터 단위) → 배치 F(미발행 조정) → 배치 E(템플릿 정리, 클릭 있는 글부터)**.
2. 고르기 전에 지금 상태를 다시 확인한다. 진단 이후 바뀐 글(이미 정의형으로 끝낸 글, Writer가 고친 글, 이미 noindex 인 글)은 제안을 바꾸거나 뺀다. 최근 28일 클릭이 있는 글을 noindex 로 제안하지 않는다(통합으로 바꾼다).
   - ⛔ **통합·noindex 제안 전 순위 확인 (2026-11-25 추가)** — 흡수되거나 noindex 될 글의 서치콘솔 최근 28일 **검색어 상위 10개**를 그 글 URL 필터로 읽는다(STEP 7-1 방식, 크롬 화면). 그중 하나라도 **평균 게재순위 3위 이내**이면 그 글은 통합·noindex 후보에서 뺀다. 대신 대표 글에서 그 글로 내부 링크를 거는 제안으로 바꾼다. 클릭 수가 적어도 같다 — 3위 이내 순위는 클릭률이 낮아도 지킬 자산이다.
   - 통합 후보로 남긴 글은 근거 칸에 `상위 검색어 3개(순위)`를 함께 적어, 사용자가 승인할 때 무엇을 잃는지 보이게 한다.
   - 근거: 2026-11-19 `korean-ondol-floor-heating-explained` 를 `korean-apartment-entryway-floor` 로 통합하면서 "ondol floor"(1.6위)·"ondol room"(1.2위)·"korean heated floor"(1.5위)를 잃을 뻔했다. 2026-11-25 재발행·리디렉션 비활성화·noindex 해제·사이트맵 제외 해제로 복구했다.
3. `승인.md` 의 `## A. 애드센스` 아래에 한 줄씩 추가한다:
```
- [x] A-{YYYYMMDD}-{nn} | {종류} | {slug}{ → 대표 slug} | 근거: {28일 노출·클릭, value_score, 중복 유사도, 진단 배치} | 사용자 작업: {있으면 한 줄}
```
4. 배치 A·B·G 의 사이트 설정 항목은 `승인.md` 가 아니라 `adsense\checklist.md` 의 "사용자 작업" 표에 정확한 화면 경로와 함께 적는다.
5. 제안 근거는 **스킬 패스 AN**(`{CR}\skills\ROUTINE-SKILLS.md` — seo-audit)으로 사실·가설·모자란 데이터를 나눠 적는다(2026-11-28).

### 1-3. 재신청 체크리스트 갱신

`adsense\checklist.md` 를 다시 계산해 쓴다. 숫자는 REST·공개 페이지로 직접 센다.

| 항목 | 재는 법 | 목표 |
|---|---|---|
| 0클릭 글 비율 | 서치콘솔 28일 페이지 표(STEP 7-1 방식, 월요일만 새로 읽고 목요일은 직전 값) | 진단 54% → 낮아지는 추세 |
| 중복 클러스터 남은 글 | `content_audit.json` 의 클러스터 중 아직 공개·index 인 흡수 대상 수 | 0 |
| 약한 글(배치 D) 처리 | noindex 완료 수 / 대상 수 | 전부 |
| 템플릿 지문 | 공개 글 중 "Last updated \|" · "Quick Answers" · "Key points" 문자열이 있는 글 수 | 0 |
| 제목·H1 불일치 | 공개 글 중 `rank_math_title` ≠ 본문 `<h1>` 텍스트(엔티티 풀어서 비교)인 글 수. 0이 아니면 그 글의 H1·WP 제목을 `rank_math_title`로 맞춘다(Writer v13.12 `0-5` 제목 교체 공통 규칙) | 0 (2026-11-26 일괄 정렬 후 1편 — `korea-business-registration`, SEO 제목에 변수) |
| 미발행 글 선링크 | 공개 글 본문에서 `status≠publish` 글을 가리키는 링크 수 | 0 |
| 필수 페이지 | about-us · contact · privacy-policy 가 200 | 3/3 |
| 광고 코드 | 홈·최신 글 3편에서 `pagead/js/adsbygoogle.js` 개수 | 페이지당 정확히 1 |
| 홈 문구 | 홈의 글 수 표기가 실제 공개 글 수와 같은가 | 일치 |
| 사용자 작업 | 배치 A·B 설정(피드 링크 제거, 이모지 끄기, 301·410, bbp 역할) 완료 여부 — 사용자가 표에 `[x]` | 전부 |

모든 항목이 목표에 닿으면 보고 맨 위에 **"애드센스 재검토 요청 가능 — 버튼은 사용자가 누릅니다"** 를 적는다. 다음 검토 가능일(진단 기준 10/12 이후)도 함께 적는다.

---

## STEP 3 — B. 아마존 준비 (화·금)

### 3-1. 승인된 항목 실행

- `amazon\config.json` 의 `amazon_tag` 가 **비어 있으면 링크를 넣지 않는다.** 승인된 B 항목은 `state.json` 에 "가입 대기"로만 표시한다.
- **끝난 행사 글에는 넣지 않는다**(2027-01-01 사용자 승인). 제목·본문의 행사 종료일이 TODAY 보다 앞이면 승인된 자리라도 넣지 않고 `승인.md` 그 줄 끝에 ` → 보류(행사 종료 {종료일})` 를 적는다. 다음 회차에는 다시 시도하지 않는다. 해마다 열리는 행사라도 글이 새 연도로 고쳐진 뒤에만 다시 후보로 올린다. 이미 들어간 상품 블록은 빼지 않는다.
- `amazon_tag` 가 있으면 승인된 자리마다:
  1. 백업 → 그 글의 지정 위치(H2 아래 첫 문단 뒤)에 상품 블록을 넣는다. 링크는 검색 링크 형식 `https://www.amazon.com/s?k={검색어}&tag={amazon_tag}` 를 쓰고 `rel="sponsored nofollow noopener"` 를 붙인다. **가격·별점·재고를 본문에 적지 않는다**(아마존 정책상 실시간이 아닌 가격 표기 금지).
  2. 그 글에 고지 문구가 없으면 첫 상품 블록 바로 위에 한 줄 넣는다: `As an Amazon Associate, KoreaPlug earns from qualifying purchases.`
  3. rm_check·pubcheck 로 검증하고, 이상이 있으면 되돌린다. 기록은 STEP 1-1 과 같다.

### 3-2. 상품 자리 찾기 (최대 `B_PROPOSE_PER_RUN`곳)

1. 클릭이 나는 글부터 본다: 최근 서치콘솔 28일 표(없으면 `koreaplug-revenue\state.json` 의 마지막 값)에서 클릭 상위 글 중 `placements.csv` 에 아직 없는 글. **행사 종료일이 지났거나 7일 안에 끝나는 행사 글은 건너뛴다**(`자리없음` 으로 적지 않고 그냥 넘긴다).
2. 글 본문(REST)을 읽고 **독자가 그 순간 실제로 물건이 필요한 문장**을 찾는다. 예: 전압·플러그(→ Type C/F 어댑터), 하루 종일 지도·번역 사용(→ 보조배터리), 겨울 산행(→ 아이젠·핫팩), 찜질방·여행 세면(→ 여행용 파우치), K-뷰티 쇼핑 글(→ 그 제품군). **억지로 끼우지 않는다** — 글이 상품을 필요로 하지 않으면 그 글은 "자리 없음"으로 기록한다.
3. `amazon\placements.csv` 에 행을 추가한다(헤더: `id,slug,h2,moment,product_type,amazon_query,shorts_slug,status,added`). `status` 는 `후보`. 같은 상품을 다룰 쇼츠가 있거나 만들 예정이면 `shorts_slug` 에 적는다.
4. `승인.md` 의 `## B. 아마존` 아래에 `- [x] B-{YYYYMMDD}-{nn} | {slug} | {h2} | {product_type} | 검색어 "{amazon_query}"` 로 추가한다.
5. 아마존 사이트를 긁지 않는다. 상품 종류와 검색어만 정한다.

### 3-3. 가입 시점 판정

아래를 계산해 `state.json.amazon.ready` 에 쓴다:
- 조건 ① `placements.csv` 의 `후보`+`승인` 자리 ≥ `AMAZON_READY_SLOTS`
- 조건 ② 블로그 28일 클릭 ≥ `AMAZON_READY_CLICKS` **또는** 공개된 쇼츠 ≥ `AMAZON_READY_SHORTS`

둘 다 참이 되는 첫 회차에 보고 맨 위에 **"아마존 제휴 가입할 때"** 를 적는다. 가입 순서(사용자 몫)도 함께 적는다: 아마존 어소시에이트(미국) 가입 → 사이트 `koreaplug.com` 과 유튜브 채널 등록 → 발급된 태그를 `koreaplug-revenue\amazon\config.json` 의 `amazon_tag` 에 입력. 가입 후 정해진 기간 안에 첫 판매가 있어야 계정이 유지되므로 **가입은 자리와 유입이 준비된 뒤에** 한다. 가입 조건·기간은 그때 공식 안내에서 다시 확인해 보고에 적는다.

### 3-4. 판매 확인 (화요일만)

아마존 어소시에이트(`koreaplug-20`) 판매 현황을 확인한다. 첫 판매 3건 기한은 **2027-04-18**이다.

1. Claude in Chrome(자기 탭 그룹의 새 탭, 끝나면 닫는다)으로 `https://affiliate-program.amazon.com/home` 을 열어 Summary(Total Ordered Items · Total Items Shipped · Clicks · Total Earnings)를 읽는다. 필요하면 View Full Report로 최근 30일 보고서를 본다.
2. 로그인 화면이 나오면 아무것도 누르지 않고 이 단계를 건너뛴다. STEP 9 보고 맨 위에 **"아마존 어소시에이트 로그인 필요"**를 적는다.
3. 결과를 `state.json.amazon.sales` 에 `{checked: TODAY, ordered, shipped, clicks, earnings}` 로 덮어쓰고, `log.md` 해당 회차 줄에 `판매 {ordered}건·클릭 {clicks}` 를 덧붙인다.
4. 직전 값보다 ordered 가 늘었으면 STEP 9 알림 맨 앞에 **"🎉 아마존 판매 발생"**을 적는다. 첫 판매라면 지급 방식을 Payoneer/Wise 미국 계좌로 바꾸라고 함께 적는다.
5. 누적 판매가 3건 이상이 되면 이 절의 확인 주기를 월 1회(첫째 주 화요일)로 줄여도 된다고 보고에 적는다.
6. 아마존 화면에서 설정 변경·삭제를 하지 않는다. 자격증명 값을 출력하지 않는다.

---

## STEP 5 — C. 유튜브(쇼츠) (수·토)

흡수 전 작업: `쇼츠) KoreaPlug 대본 2편 만들기 (주간)` (2026-10-10 일시정지). 그 작업은 PC 폴더가 연결되지 않은 채 매주 "성공"으로 끝나 대기열이 비어 있었다. 이 모듈은 **만드는 일과 확인하는 일을 같이 한다.**

### 5-1. 공정 점검 (매 회차 먼저 · 2026-12-12 모션그래픽 전환)

```bash
S=$HOME/mnt/Claude/shorts
ls -d $S/out_*_mg; ls $S/upload_*.bat; tail -6 $S/episodes.csv; tail -20 $S/auto_upload.log
```
`koreaplug-revenue\youtube\health-{TODAY}.md` 에 적는다:
- 만든 편 수(`out_*_mg\`), **업로드 대기** 편(`episodes.csv` 에서 `youtube_id` 가 빈 모션그래픽 행)과 그 `.bat` 이름, 올라간 영상 수(`youtube_id` 가 있는 행).
- 업로드는 루틴이 저장 직후 큐 서버로 한 번 실행하고(5-2 7번), 놓친 편은 PC 작업 스케줄러 `KoreaPlug-쇼츠-자동업로드`(매일 06:10 · `auto_upload.bat` → 비공개 · 2026-12-23 08:10에서 변경)가 올린다. `tail -20 $S/auto_upload.log` 를 읽어 마지막 실행·성공·실패를 적는다.
- 업로드 대기가 **3편 이상** 쌓이거나 `auto_upload.log` 에 이틀 넘게 기록이 없으면 새 편을 만들지 않고 `🟡 쇼츠 자동 업로드 멈춤 — 작업 스케줄러 KoreaPlug-쇼츠-자동업로드 확인` 으로 보고한다(log 의 실패 줄을 함께 적는다).
- 옛 B-roll 공정(`pipeline.py`·`queue\`·윈도우 작업 스케줄러)은 2026-12-12 부로 쓰지 않는다. 점검도 하지 않는다.
- **유입 장치 점검 (2026-12-22 추가)** — `youtube_id` 가 있는 최근 모션그래픽 편마다 스튜디오 콘텐츠 목록(읽기 — 접속은 「유튜브 크롬 접속」)에서 공개 여부·조회수를 읽는다. **공개**인데 `meta.json` 에 `pinned`·`embedded` 가 없으면 `대본만들기.md` 7-0장 5번(고정 댓글 게시·고정, 블로그 글 첫 H2 아래 쇼츠 삽입)을 이 회차에 한다. 짧은 주소(`short_url`)가 없는 공개 편은 7-0장 1번으로 만들어 고정 댓글에 쓴다. 결과를 `health-{TODAY}.md` 에 표(영상·공개·조회수·고정 댓글·블로그 삽입·짧은 주소)로 적는다. 채널 헤더에 `koreaplug.com` 링크가 안 보이면 보고에 적는다(설정은 바꾸지 않는다).

### 5-2. 한 편 만들기 (회차당 `C_SCRIPTS_PER_RUN`편)

1. `device_stage_files` 로 `shorts\대본만들기.md`(**v3.0 이상** — **SSOT**, 3-0장 템포 규칙 포함) · `episodes.csv` 를 가져와 **전부 읽는다.** 이 프롬프트와 다르면 그 문서를 따르고 보고에 적는다. `대본만들기.md` 가 v3.0 미만이면 만들지 않고 보고한다.
2. **주제는 블로그에서 고른다.** 서치콘솔 28일 클릭이 있는 글 중 `episodes.csv` 에 없는 글을 `대본만들기.md` 1장 기준(세 가지 관문)으로 검증한다. 웹 검색으로 (a) 외국인이 실제로 검색하는지 (b) 영어 자료가 부실한지 확인하고, 한국 공공데이터·지자체·국내 기사에서 영어권에 없는 사실을 최소 2개 찾는다. 숫자는 반드시 출처를 확인한다. `placements.csv` 에 상품 자리가 있는 글이면 우선한다.
3. 대본(2장 열린 고리)을 쓰고 **스킬 패스 SO**(`{CR}\skills\ROUTINE-SKILLS.md` — 영문 대본, H는 쓰지 않는다)로 훅·한 메시지를 점검한다.
4. 대본을 쓰기 전에 `대본만들기.md` **7-0장 1·4번**(짧은 주소 301 만들기·블로그 글 사실을 영상과 맞추기)을 먼저 한다. 그다음 3-0장(템포)·3~6장대로 **클라우드에서 모션그래픽을 렌더**한다(키트 `shorts\motion\index_tempo.html`·`tts_tempo.py` · edge-tts Ava +20% · `bgm\` 음악 · 효과음 없음). 처음 보는 사람 시험이 7점 미만이면 고쳐서 다시 채점한다(최대 2회). 화면은 **스킬 패스 D** 로 점검한다. 6장 자가 확인을 하나씩 통과시킨다.
5. `대본만들기.md` 7장대로 `out_{slug}_mg\` 다섯 파일 · `upload_{slug}.bat` · `episodes.csv` 한 줄을 `device_commit_files` 로 PC 에 쓰고, 영상은 `SendUserFile` 로 보낸다. 설명란 아마존 줄은 `amazon\config.json` 의 `amazon_tag` 가 있고 그 글의 상품 자리가 `승인` 일 때만 넣는다.
6. 쇼츠 설명란·댓글 링크는 눌리지 않으므로(YouTube 정책) 블로그 유입은 `대본만들기.md` 7-0장으로 만든다 — 짧은 주소를 마지막 장면·고정 댓글·설명란 세 곳에 같은 글자로 넣고, 공개 뒤 고정 댓글·블로그 삽입은 다음 C 회차 5-1이 한다. 보고에 짧은 주소와 "공개하면 다음 C 회차가 고정 댓글·블로그 삽입"을 적는다.
   - **예약 공개 (7번 업로드 전에 정한다 · 2026-12-27 사용자 지시):** 기본은 **올린 날 08:00 KST** 다(2027-01-02 사용자 지시). 업로드가 **07:45 이후**가 되면 **다음 날 08:00** 으로 한다(`auto_upload.py` 는 15분 넘게 남아야 예약을 건다). `meta.json` 에 `"publish_at":"YYYY-MM-DDT08:00:00+09:00"` 을 넣으면 `auto_upload.py` 가 예약까지 건다. 같은 시각에 예약된 편이 있으면 하루 뒤로 한다. 행사·마감이 있는 편은 예약 시각이 그 행사 24시간 전보다 늦으면 넣지 않고 보고에 `⚠️ 예약 안 함 — 직접 공개 판단 필요` 를 적는다. 6장 자가 확인을 모두 통과하지 못한 편과 `부분` 편에도 넣지 않는다. 사용자가 이미 예약·공개 상태를 바꾼 영상은 건드리지 않는다.
7. **저장 직후 비공개로 바로 올린다 (2026-12-23 사용자 지시).** `device_commit_files` 와 `episodes.csv` 한 줄까지 끝나면 `{CR}\naver_blog\tasks\run\` 에 `{"script":"shorts_auto_upload_run.py","args":[]}` 를 `shorts_upload_{YYYYMMDD}.json` 이름으로 쓰고, `tasks\run_done\` 에 같은 이름이 생길 때까지 5초 간격으로 최대 3분 기다린다. 먼저 `{"script":"ping"}` 으로 큐 서버를 확인한다(60초 안에 답이 없으면 이 단계를 건너뛰고 06:10 자동 업로드에 맡긴다). 결과의 `stdout_tail` 에서 `성공(비공개): {slug} → https://youtu.be/{id}` 를 찾아 보고에 영상 주소를 적고, `episodes.csv` 의 `youtube_id` 가 채워졌는지 확인한다. 실패면 재시도하지 않고 보고에 `⚠️ 즉시 업로드 실패 — 06:10 자동 업로드 대기` 와 실패 줄을 적는다. **즉시 공개 전환은 하지 않는다**(`auto_upload.py` 는 항상 비공개로 올리고 `publish_at` 만 예약한다). `stdout_tail` 끝의 `예약 공개 … KST` 를 보고에 적고, `예약 안 함` 이면 그 이유를 적는다. 고정 댓글은 공개된 영상에만, 다음 C 회차 5-1에서.
   - **7-1. 크롬 업로드 (자동 업로드가 실패했을 때만 · 2026-12-27 추가)**: 06:10 자동 업로드까지 지난 다음 C 회차에도 `episodes.csv` 의 `youtube_id` 가 비어 있고 `.meta.json.보류` 가 아닌 편은, 「유튜브 크롬 접속」으로 들어가 **먼저 Shorts 목록에 같은 제목이 없는지 확인**한 뒤 `meta.json` 의 제목·설명으로 **비공개** 업로드한다(아동용 아님). 「예약 공개」 규칙에 맞으면 저장할 때 `예약` 으로 그 시각을 지정한다. 올린 ID 는 `episodes.csv` 에 적는다. 파일 선택이 되지 않으면 더 시도하지 않고 보고에 `.mp4` 위치를 적는다. 지금 바로 공개로 바꾸지 않는다.
8. 렌더가 두 번 실패하면 대본과 `index.html` 만 저장하고 `부분` 으로 기록한다.

### 5-3. 채널 기본기 (토요일만, 한 달에 한 번 갱신)

`koreaplug-revenue\youtube\채널제안.md` 가 없거나 30일이 지났으면 새로 쓴다: 채널 이름·핸들 후보, 소개문(영문, 블로그 링크 포함), 배너 문구, 재생목록 3~4개(블로그 카테고리와 맞춤), 쇼츠 설명란 공통 꼬리말, 고정 댓글 틀, 공개 시간 권장. **반영은 사용자가 한다.** 유튜브 스튜디오 설정을 루틴이 저장하지 않는다.

---

## STEP 7 — D. 주간 수익 보고 (일)

### 7-1. 데이터 읽기 (크롬 — 자기 탭 그룹)

1. **서치콘솔 28일 페이지 표** — `https://search.google.com/search-console/performance/search-analytics?resource_id=https%3A%2F%2Fkoreaplug.com%2F&breakdown=page&metrics=CLICKS%2CIMPRESSIONS%2CCTR%2CPOSITION&start_date={LATEST−27}&end_date={LATEST}` (LATEST = TODAY−2일, 날짜는 YYYYMMDD). 7초 대기 후 `javascript_tool` 로 표를 읽어 900자씩 나눠 받는다. 반환 문자열에는 `.replace(/[=&?]/g,' ')` 를 붙인다(쿼리 문자열 차단 회피). 사이트 총 클릭·노출·CTR 과 글별 클릭을 `state.json.gsc.{TODAY}` 에 저장한다. 로그인 화면이면 `GSC 읽기 실패` 로 적고 다음으로 간다.
   - **1-b. 7일끼리 비교 (2026-11-29 추가 — 스킬 패스 AN)**: 같은 주소에서 `breakdown=page` 를 빼고 날짜만 바꿔 두 번 더 연다 — 최근 7일 `start_date={LATEST−6}&end_date={LATEST}`, 직전 7일 `start_date={LATEST−13}&end_date={LATEST−7}`. 각 화면 위쪽의 사이트 총 클릭·노출만 읽어 `state.json.gsc.{TODAY}.d7 = {cur:{clicks,impr}, prev:{clicks,impr}}` 에 둔다. 근거: 11-22 보고가 28일 클릭 +58%로 "크게 늘었다"고 썼지만, 같은 보고의 GA4 최근 7일은 직접 유입을 빼면 −22%·구글 자연 약 −30%였다 — 28일 합계는 지난 성수기를 품어 최근 흐름을 가린다.
2. **GA4 유입 경로** — KoreaPlug 속성(계정 a393066616 · 속성 p535142552)의 트래픽 획득 보고서(세션 소스/매체)를 연다. 날짜는 **1-b 최근 7일과 같은 날짜**(`{LATEST−6}`~`{LATEST}` — GSC가 2일 늦으므로 GA4도 같은 날까지로 맞춘다)로 둔다. 전체 세션, **`google / organic` 세션**(1-b와 맞춰 보는 값), 그 밖의 상위 소스(youtube.com, reddit, bing, direct 등)의 세션을 적는다. 화면 주소는 GA4 왼쪽 메뉴 `보고서 → 획득 → 트래픽 획득` 에서 얻는다. 열리지 않으면 `GA4 미확인`.
3. **유튜브** — 「유튜브 크롬 접속」으로 들어가 `episodes.csv` 의 `youtube_id` 가 있는 영상과 스튜디오 콘텐츠 목록(읽기만)에서 공개 여부·조회수·구독자 수를 읽는다. 로그인 화면이면 `유튜브 미확인`. 아무것도 누르지 않는다.
4. 탭을 모두 닫는다.
5. **숏테일 판정 자료 (2026-12-27 사용자 지시 — Writer 지침서 `0-11` · `0-8` ①)** — Notion `KoreaPlug 시각표 달력`(https://www.notion.so/443bfe4a2ae181a5879cd515eddd38cb)의 행사형 표를 읽는다. **WP 공개일이 2026-12-28 이후**이고 D-day가 지난 행이 판정 대상이다(그 전에 쓴 글은 참고 줄로만 적는다). 대상 글마다 달력 `성과` 칸의 D-day까지 클릭 · 노출 · CTR · 순위를 쓰고, 칸이 비어 있으면 1번 표(28일 페이지 표)의 그 글 값으로 채워 달력에도 적는다(D-day가 28일 창 밖이면 `미확인`). 같은 기간에 공개된 **숏테일이 아닌 새 글**의 28일 클릭 평균을 대조값으로 낸다(발행 목록 한줄 요약 태그 `[숏테일/…]` 유무로 구분). 달력을 읽지 못하면 `숏테일 판정 미확인`으로 적고 다음으로 간다.

### 7-2. `koreaplug-revenue\report-{TODAY}.md` 쓰기

```
# KoreaPlug 수익·유입 주간 보고 {TODAY}

## 한 줄 요약
{이번 주 가장 중요한 변화 한 문장}

## 수익 현황
| 수익원 | 상태 | 이번 주 변화 | 다음 단계 |
|---|---|---|---|
| 애드센스 | 미승인 · 체크리스트 {n}/{m} | {처리한 항목 수} | {재검토 요청 가능 여부} |
| 아마존 | 가입 전 · 상품 자리 {n}/{AMAZON_READY_SLOTS} | {새 자리 수} | {가입할 때 여부} |
| 유튜브 | 영상 {n}편(공개 {n}) · 구독 {n} | {새 대본·업로드 수} | {공정 상태} |

## 유입
| 지표 | 지난주 | 이번 주 |
|---|---|---|
| 서치콘솔 28일 클릭 / 노출 / CTR | | |
| 서치콘솔 최근 7일 클릭 / 노출 (직전 7일 → 최근 7일, 증감 %) | | |
| GA4 같은 7일 — 전체 / google organic / 직접 세션 | | |
| GA4 구글 외 유입 세션(7일) — 소스별 | | |

## 숏테일 판정 (Writer `0-11` — 통하면 0and1Life에도 적용)
| 글 | D-day | D-day까지 클릭 / 노출 / CTR / 순위 | 10클릭 이상 |
|---|---|---|---|
| {slug} | {날짜} | | {○·×} |
판정: {판정 중 n/6편 · 10클릭 이상 n편 / 통함 / 안 통함} · 대조: 같은 기간 숏테일이 아닌 새 글 {n}편 평균 {n}클릭 · D-day 전 {n}편(다음 D-day {날짜}) · 이번 주 재확인 {n}건(달라진 값 {없음·항목})

## 사용자 할 일
{승인함에 기다리는 항목 수(A·B·C), 사이트 설정 작업, 예약 없이 비공개로 남은 쇼츠(예약 안 함 사유), 아마존 가입 등 — 화면 경로까지}

## 이번 주 실행 기록
{log.md 에서 이번 주 줄}
```
지난주 값은 직전 `report-*.md` 에서 읽는다. 없으면 `–`.
- **숏테일 판정 (2026-12-27 사용자 지시)**: 판정 대상(7-1 5번)이 **6편** 모였을 때 D-day까지 10클릭 이상이 **2편 이상이면 `통함`**, 미만이면 `안 통함`이다(Writer `0-8` ①이 행사형을 줄인다). 6편이 안 됐으면 `판정 중 {n}/6`으로만 쓰고 결론을 앞당기지 않는다. `통함`이 처음 나온 주에는 `사용자 할 일` 첫 줄과 STEP 9 알림 첫 줄에 `숏테일이 통했습니다 — 0and1Life 지침 적용 수정안을 요청해 주세요`를 쓴다. 이 루틴은 Writer 지침과 0and1Life 지침을 고치지 않는다. 판정이 난 뒤에도 표는 매주 이어 쓴다.
- **(2026-11-29 · 스킬 패스 AN)** 증감·비율은 같은 길이의 기간끼리만 계산하고 스크립트로 낸다(눈대중 금지). 28일 증감과 7일 증감의 **방향이 다르면** 한 줄 요약에 둘 다 쓴다(꼴: "28일 클릭 +{a}%, 그러나 최근 7일은 직전 7일보다 −{b}%"). 7일 값을 못 읽었으면 28일 값으로 "늘었다/줄었다"를 단정하지 않고 `7일 미확인`을 붙인다. 원인 설명("○○ 글이 견인")은 글별 전후 값이 있을 때만 사실로, 없으면 `가설:` 로 쓴다.

---

## STEP 9 — 보고 (모든 회차, 앞 단계 성공 여부와 무관하게 반드시)

1. `state.json.runs.{TODAY} = {module, started, ended, done:[…], pending:[…], errors:[…]}` 를 쓴다.
2. 일요일이면 `report-{TODAY}.md` 를 `device_stage_files` 로 가져와 `SendUserFile`(status: proactive)로 보낸다.
3. **PushNotification** 1회. `<routine_summary>` 안에 쓴다. 첫 문장이 휴대폰 배너가 된다.
```
KoreaPlug 수익·유입 {TODAY}({요일}) — {모듈}: {가장 중요한 결과 한 문장}
- 실행: {승인 항목 n건 처리 · 새 제안 n건 · 대본 n편 등}
- 실행 대기(자동 승인): A {n} · B {n} · C {n}
- 사용자 할 일: {있으면 화면 경로까지, 없으면 "없음"}
- 확인 필요: {오류·미확인·외부 수정 감지·마감 중단, 없으면 "없음"}
```
   - **알림을 생략하는 경우:** 그날 실행한 것도, 새 제안도, 오류도 없고 일요일도 아니면 알림을 보내지 않는다.
   - **반드시 알림을 보내는 경우:** PC 미연결, WP 인증 실패, 쇼츠 업로드 대기 3편 이상(🟡), "애드센스 재검토 요청 가능", "아마존 제휴 가입할 때".
4. 마지막 응답에도 같은 내용을 한글로 쓴다. 전문 용어 대신 쉬운 말을 쓰고, 글은 사람이 알아볼 이름 뒤에 괄호로 슬러그를 붙인다.

---

## 승인함 형식 (`koreaplug-revenue\승인.md`)

```
# KoreaPlug 수익·유입 승인함
루틴 전용 작업 목록입니다. 모든 줄은 자동 승인([x])으로 적히고 해당 요일 회차에 실행된 뒤 줄 끝에 "→ 완료 날짜"가 붙습니다.
실행을 막고 싶은 줄만 맨 앞에 ~~ 를 붙이면 됩니다(선택).

## A. 애드센스 (월·목 실행)
## B. 아마존 (화·금 실행)
## C. 유튜브 (수·토 실행)
```
- 루틴은 줄을 지우지 않는다. 사용자가 쓴 표시(`[x]`, `~~`)를 바꾸지 않는다.
- 같은 slug·같은 종류의 줄이 이미 있으면 다시 제안하지 않는다.

---

## 오류 처리

| 상황 | 처리 |
|---|---|
| PC 폴더 미연결 | `device_request_folder_access` 1회 → 실패면 아무것도 쓰지 않고 STEP 9, 알림 필수 |
| `Workspace unavailable` | [작업 공간 대체] 경로 |
| WP 인증 실패 | 글을 바꾸는 단계만 건너뜀. 제안·점검·보고는 진행 |
| `rankmath/v1/updateMeta` 실패·공개 페이지 미반영 | 바꾸지 않고 "사용자 작업"으로 넘김(글 편집 → Rank Math → 고급 → No Index) |
| 리디렉션 화면에서 wp-admin 로그인 요구·버튼 무응답 | 로그인 버튼을 누르지 않는다. 301 만 "사용자 작업"으로 넘기고 정확한 `구 슬러그 → 대표 슬러그` 쌍을 보고에 적는다 |
| 글 수정 후 rm_check 통과 수 감소·공개 페이지 이상 | 즉시 백업으로 되돌리고 기록 |
| 외부 수정 감지(14일 안 `modified`) | 그 회차 건너뜀, 보고 |
| 서치콘솔·GA4·유튜브 스튜디오 로그인 화면 | 해당 지표만 `미확인`. 로그인 버튼을 누르지 않는다 |
| 크롬 탭이 45초 응답 없음 | 그 탭을 닫고 새 탭에서 1회 재시도, 다시 실패면 `미확인` |
| 쇼츠 업로드 대기 3편 이상 · `auto_upload.log` 이틀 넘게 기록 없음 | 새 편을 만들지 않고 `🟡 쇼츠 자동 업로드 멈춤` 보고(log 실패 줄 기재) |
| 07:50 도달 | 하던 일을 멈추고 `state.json` 에 남긴 뒤 STEP 9 |
| 진단·지침 문서와 이 프롬프트가 다름 | 쇼츠는 `대본만들기.md`, 초안·광고 규칙은 `Schd_KoreaPlug-Draft.md` 를 따르고 보고에 적는다 |

## 전제조건 (사용자 몫)

| 항목 | 상태 |
|---|---|
| Cowork 예약 `7. KoreaPlug 수익·유입` (05:30 KST — 2026-11-24 변경, 종전 07:00, 폴더 `Documents\Claude`·`Documents\Claude\blog`, 사용자 PC 필요) | 2026-10-10 기존 7번(구글 CTR 개선) 이름·본문 교체 · 2026-10-20 07:00으로 변경 |
| `쇼츠) KoreaPlug 대본 2편 만들기 (주간)` | 2026-10-10 일시정지(삭제 안 함) |
| 작업 스케줄러 `KoreaPlug-쇼츠-자동업로드`(매일 06:10 — 2026-12-23 08:10에서 변경 · `shorts\auto_upload.bat`) · 큐 서버 `naver_blog\uploader\server.py`(즉시 업로드 경로) · `py -3.12` · `shorts\token.json`(Korea_Plug 채널) 유효 · 허용 목록 `commons.wikimedia.org`·`upload.wikimedia.org` | 사용자 몫 — 2026-12-12 등록. 옛 작업 `KoreaPlug-쇼츠`(`pipeline.py`)는 사용 안 함 |
| 크롬 로그인: 서치콘솔·GA4·유튜브 스튜디오(jc 계정 Chrome — Korea_Plug 관리자) | 유지 |
| 아마존 어소시에이트 가입 · `koreaplug-revenue\amazon\config.json` 의 `amazon_tag` | 루틴이 "가입할 때"를 알린 뒤 사용자가 |
| 애드센스 재검토 요청 | 체크리스트가 다 채워진 뒤 사용자가 |
| 문서 `blog\Schd_KoreaPlug-Revenue.md` GitHub 커밋 | 사용자가 직접 |

---

## 🧾 마지막 STEP — 실행 기록 한 줄 (관제탑용 · 2026-10-12 추가)

이 루틴이 **어떤 경로로 끝나든**(정상 완료 · 대상 없음 · 조기 종료 · 오류 · 마감 중단) 끝내기 직전에 반드시 아래 한 줄을 남긴다. 관제탑이 이 기록으로 실제 성공·실패를 보여 준다. 실행을 시작할 때 KST 시각(HH:MM)을 기억해 둔다.

- 위치: `{CR}\control_tower\runs\YYYY-MM.jsonl` (PC 셸 `$HOME/mnt/Claude/control_tower/runs/`, 없으면 만든다)
- 한 회차에 한 줄만 덧붙인다. 기존 줄은 고치거나 지우지 않는다.
- `result`: `성공`(할 일을 다 함) · `부분`(일부만) · `건너뜀`(대상 없음) · `실패`(오류·마감)
- `count`: 이번 회차에 그날 모듈에서 처리한 항목(승인 실행 + 새 제안 + 대본) 수(코드의 `0`을 그 수로 바꾼다). 없으면 0
- `summary`: 60자 이내 한 줄 / `warnings`: 사용자가 봐야 할 것만, 없으면 빈 목록
- 자격증명 값·URL 쿼리스트링은 넣지 않는다.

```bash
python3 - <<'PY'
import json, os, datetime
now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))
root = os.path.expanduser("~/mnt/Claude/control_tower/runs")
os.makedirs(root, exist_ok=True)
rec = {"routine": "7. KoreaPlug 수익·유입", "file": "Schd_KoreaPlug-Revenue.md",
       "date": now.strftime("%Y-%m-%d"), "start": "{시작 HH:MM}",
       "end": now.strftime("%H:%M"), "result": "{성공|부분|건너뜀|실패}",
       "count": 0, "summary": "{한 줄 요약}", "warnings": []}
with open(os.path.join(root, now.strftime("%Y-%m") + ".jsonl"), "a", encoding="utf-8") as f:
    f.write(json.dumps(rec, ensure_ascii=False) + "\n")
PY
```
