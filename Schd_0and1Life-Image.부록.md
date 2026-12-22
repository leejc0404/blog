# 0and1Life 이미지 루틴 — 부록 (참조 전용 · 본문이 가리키는 절만)

> 이 파일은 **실행 본문 `Schd_0and1Life-Image.md`(v8.0)가 가리킬 때만** 해당 절을 찾아 읽는다. 통째로 읽지 않는다.
> 본문과 이 부록이 다르면 **본문이 우선**이다. 본문이 가리키지 않는 절은 2026-12-23에 뺐다(원문은 GitHub 커밋 기록).

## 찾아보기 (본문 § → grep 패턴)

| 본문 표기 | grep 패턴 | 내용 |
|---|---|---|
| §실행 환경 공통 | `실행 환경 공통` | 브리지 모드(device_bash 없음) 수행법 |
| §STEP 1 | `^### STEP 1` | Notion 보조 확인, WP 세션 만료 |
| §3-1 | `^#### 3-1` | raw 오염 검진·리비전 복구 |
| §3-10 | `^#### 3-10` | 설명컷 SVG·HF 제작·검증·렌더·업로드(⑥~⑪) |
| §5-1 | `^#### 5-1` | Flow 설정 패널·모델 선택·x2 교정 |
| §5-5 | `^#### 5-5` | 교차 출처일 때 이미지 탭 캡처 경로, RGB 서명 |
| §7-2.6 / §7-2.6b | `2.6) 히어로\|2.6b)` | 헤더 B형 병합, C형 반응형 정규화 |

사용 예: `grep -n "^#### 3-10" Schd_0and1Life-Image.부록.md` → 다음 `^#### ` 줄 번호까지 `sed -n 'a,bp'`.

---

# 0and1Life 자동 이미지 삽입 태스크 (v7.5 — 네이버 모바일 포맷: 글당 이미지 총 3장(히어로 포함)·차트와 겹치는 설명컷 금지 · v7.4 — 설명컷 중 막대 비교·단계 흐름은 HyperFrames 템플릿 경로(3-10 ⑨-HF) 우선, 실패하면 그 슬롯만 기존 SVG→MP4 경로 · v7.3 — Claude 제작컷은 인라인 SVG 금지, MP4(모션)·WebP(정적)로 렌더해 업로드 · v7.2 — Flow 모델은 Nano Banana Pro 우선(0크레딧일 때만) · v7.1 설명은 Claude 제작컷(모션·정적 SVG) 우선 · 촬영컷은 밝은 일상 톤 · 비용 0원)

> 🖥️ **실행 환경 공통(2026-11-18 새 PC 이전)** — 이 블록이 문서 안의 옛 경로·셸 전제보다 우선한다.
> - **연결 폴더 루트 `CR`** = `get_device_info.connectedFolders` 첫 항목(현재 `C:\Users\USER\Documents\Claude`, 이전 PC는 `C:\Users\win\Documents\Claude`). 문서의 `{CR}`·`$HOME/mnt/Claude`·`~/mnt/Claude`는 모두 이 폴더를 가리킨다. 사용자 이름(`win`/`USER`)을 경로에 박아 쓰지 않는다.
> - **실행 모드**: 도구 목록에 `mcp__remote-devices__device_bash`가 있으면 **셸 모드**(문서의 bash 블록을 PC 셸에서 그대로). 없으면 **브리지 모드** — PC 미연결이 아니므로 종료하지 않고 아래로 바꿔 수행한다(새 PC 기본).
>   - 목록·존재 확인 = `device_list_dir` · 읽기 = `device_stage_files` → 클라우드 `/mnt/user-data/uploads/…`
>   - 쓰기·수정 = 클라우드에서 만들어 `/mnt/user-data/outputs/…`에 두고 `device_commit_files`(기존 파일은 스테이징 때 `mtimeMs`를 `expectedMtimeMs`로)
>   - 문서의 bash·python 블록 = 필요한 파일을 스테이징해 **클라우드 Bash**에서 `$HOME/mnt/Claude`를 스테이징 폴더(`/mnt/user-data/uploads/Claude`)로 바꿔 실행하고, 바뀐·새 파일만 커밋한다. 네트워크(WP REST·네이버 API 등)는 클라우드에서 된다. 자격증명은 스테이징한 `{CR}\pw.txt`에서 환경변수로만 읽고 값은 출력하지 않는다
>   - Windows에서만 되는 일(네이버 확장 큐·`py -3.12` 스크립트) = `{CR}\naver_blog\tasks\run\` · `tasks\pending\`에 JSON을 커밋하고 `device_list_dir`로 `run_done`·`done`을 기다린다(클라우드 `sleep 60`). 큐 서버가 60초 안에 ping에 답하지 않으면 그 부분만 건너뛰고 보고에 `⛔ 큐 서버 꺼짐`을 적는다
>   - 삭제는 어떤 모드에서도 문서가 허용한 것만, 브리지 모드에서는 할 수 없으므로 보고에 남긴다
>   - 마지막 '실행 기록 한 줄'은 `{CR}\control_tower\runs\YYYY-MM.jsonl`을 스테이징해 클라우드에서 한 줄 덧붙이고(코드의 `root`를 스테이징 폴더로) `expectedMtimeMs`와 함께 같은 경로로 커밋한다(없으면 새로 만든다)

> 📱 **v7.5 (2026-11-27) 네이버 모바일 포맷 상한 — 이 블록이 아래 문서의 장수·형식 규칙보다 우선한다.** 근거: 사용자 판정 "요즘 사람들이 들어와도 절대 안 읽을 길이·가독성"(#2846 — 결론을 첫 3문단·답 박스·요약표·애니메이션 인포그래픽으로 4번 반복, 공시표 캡처 2장 각 700px). Writer 지침 2-5: **본문 이미지는 히어로 외 2장까지(증빙 1 + 설명 1), 본문 영상은 0~1개, 표·차트와 같은 내용의 그림·영상은 넣지 않는다.**
> 1. **총량 상한 5 → 3장(히어로 포함), 데코 목표 3 → 2장(히어로 + 본문 1).** STEP 2 공식이 `genCount = deco >= 2 ? 0 : max(0, min(2 - deco, 3 - evidence - deco - stock))` 로 바뀌었다. 증빙이 없는 글도 본문 데코는 1장 — 그림이 많을수록 휴대폰 화면 수만 늘어난다.
> 2. **본문에 `div.o1-chart`(Writer가 HTML로 그린 막대 차트)나 숫자 `<table>`이 있으면, 그 숫자를 다시 그리는 설명컷(막대 비교·같은 수치의 표·계산 흐름)은 만들지 않는다.** 그 슬롯은 ① 차트에 없는 판단 기준(조건 분기 — 예: `48만원 미만 → 남음 / 48~81만원 → 다시 계산 / 81만원 초과 → 국내가 쌈`) ② 체크리스트 ③ 촬영컷 중 하나로 한다. 셋 다 맞지 않으면 비워 둔다.
> 3. **설명컷은 정적(WebP)이 기본**, 모션(MP4)은 글당 1개까지이고 움직임이 이해를 돕는 경우(시간에 따라 쌓이는 금액 등)에만. 모션이 같은 그림을 정적으로 한 번 더 넣는 구조(`ol-motion` 영상 + 같은 내용 이미지)는 금지.
> 4. **삽입 위치**: 📌 3줄 요약 박스(`.o1-summary`) 앞·안, `✅ 그래서 오늘 할 일` 박스(`.o1-todo`) 안, 진행 표시(`p.o1-step`)와 바로 다음 H2 사이, 목차 숏코드 `[ez-toc]`와 첫 진행 표시 사이에는 넣지 않는다. 섹션의 굵은 답 문단 뒤에 넣는다.
> 5. **캡션은 한국어 한 줄**(`그림: … 직접 계산` / `{기관} {자료명} · YYYY-MM-DD 확인`). 영어 `Captured`·`Source:` 금지. 같은 캡션을 figure 안팎에 두 번 쓰지 않는다(#2846 실측 — `그림: …재구성`이 2번).
> 6. 분류기(STEP 2)의 `Captured` 정규식은 **옛 글 판정용(레거시)** 으로 그대로 둔다 — 새 글은 `evidence-capture` 클래스·`evidence-` 파일명으로 잡힌다.

### STEP 1: 대상 글 찾기 (v5.1 — WP 우선, Notion은 보조)

> 🚀 **(v5.1) 탐색 순서를 뒤집는다.** 이 루틴이 실제로 필요한 건 **WP의 draft 글**이지 Notion 행이 아니다.
> 2026-08-18 실측: EFFICIENCY 페이지 `notion-fetch` 가 **98,515자로 토큰 한도를 초과** → 파일 저장 → `grep` 은 "Omitted long matching line" 으로 차단 → bash python 슬라이스로 우회. **대상 2건을 찾는 데만 호출 4회와 대용량 덤프**가 들었다.
> 아래 WP 질의 **1회**로 같은 결과가 나온다. Notion은 결과가 0건이거나 제목·서브카테고리 확인이 필요할 때만 연다.

**1-A. WP REST로 최근 2일 draft를 직접 조회한다 (1순위 · 호출 1회)**

`media-new.php` 에서 nonce를 확보한 뒤(STEP 2 상단 코드) 실행한다.

```javascript
window._targets = null;
const since = new Date(Date.now() - 2 * 864e5).toISOString().slice(0, 19);   // 어제~오늘
fetch('/wp-json/wp/v2/posts?status=draft,future&modified_after=' + since
      + '&per_page=20&context=edit&orderby=modified&order=asc'
      + '&_fields=id,title,status,content,date,modified,featured_media,slug',
      {headers: {'X-WP-Nonce': window._nonce}})
  .then(r => r.json()).then(d => { window._targets = d; });
'fired'
```

```javascript
(window._targets || []).map(p => p.id + ' | ' + p.status + ' | ' + p.modified.slice(0, 10)
  + ' | fm:' + p.featured_media + ' | ' + p.slug
  + ' | raw:' + (p.content && typeof p.content.raw === 'string' ? 'ok len' + p.content.raw.length : 'RAW-MISSING')).join('\n')
```

- 결과를 그대로 STEP 2 분류기(`window._postData`)에 넘긴다 — **검색·재조회 불필요**
- `orderby=modified&order=asc` 라서 **오래된 것부터** 처리되어 기존 규칙(오래된 날짜 우선)과 일치한다
- 0건이면 1-B로 넘어간다

**1-B. Notion 확인 (0건일 때 · 또는 제목·서브카테고리가 필요할 때만)**

**두 페이지 모두** `notion-fetch`로 확인한다.

- EFFICIENCY: `https://app.notion.com/p/37cbfe4a2ae1819f8664ff3d38fffe56`
- 나의이야기: `https://app.notion.com/p/37cbfe4a2ae181b9a9ced0b937edd344`

테이블 컬럼: `# | 제목 | 한줄 요약 | SEO | 서브카테고리 | 아웃→ | ←인 | 작성일 | Draft일`

⚠️ **WP 세션 만료 대응 (2026-08-03 신설)** — 이 루틴은 `wpApiSettings.nonce`(wp-admin 로그인 세션)에 전적으로 의존한다. `wp-admin/` 접근 시 `wp-login.php?...&reauth=1` 로 리다이렉트되면 세션이 만료된 것이다.
- ⛔ 루틴은 **로그인 폼을 대신 제출하지 않는다** (자격증명 입력·인증 폼 제출은 AI 금지 동작). 자동완성이 채워져 있어도 클릭 금지.
- 오류 로그에 "WP 세션 만료 — 사용자 직접 로그인 필요"를 기록하고 종료한다. 이미지 삽입은 수행하지 않으며, 대상 글의 상태는 건드리지 않는다.
- 사용자 조치 안내: "Chrome에서 https://0and1life.com/wp-admin 에 직접 로그인하고 '기억하기'를 체크해 주세요."
- 다음 실행이 (v3.1의 2일 소급 규정에 따라) 어제 글까지 다시 훑으므로, 세션만 복구되면 누락분은 자동으로 따라잡는다.

⚠️ **(v4.0 백포트) Notion 페이지가 커서 fetch 결과가 토큰 한도를 넘으면** 결과가 파일로 저장된다. 이때 전체를 다시 읽지 말고, 저장된 파일에 `grep`(최근 날짜 문자열) 또는 python 슬라이스로 **표 끝부분과 로그 tail만** 확인한다.

ℹ️ **(v4.0) `grep` 결과가 "Omitted long matching line"으로 막히면** 매치 창을 좁힌다. `.{0,300}날짜.{0,300}` 는 막히고 **`.{0,90}2026-08-18.{0,90}` 는 통과**한다 (2026-08-18 실측). 글 번호로 찾을 때는 `.{0,90}#7[0-5].{0,90}` 처럼 범위 패턴을 쓰면 최근 회차 로그가 한 번에 잡힌다.

(v3.1) **오늘 또는 어제 날짜**(YYYY-MM-DD)와 일치하는 **"Draft일"** 행을 모두 찾는다. — 2일 소급 이유: 배포 루틴이 인증 문제 등으로 늦게 재실행되면 이 루틴이 도는 시점엔 글이 아직 WP에 없어 영영 누락된다 (2026-08-02 #122 실제 사례). 어제 글까지 봐야 다음 실행이 따라잡는다.
해당 행에서 **글 제목(한국어)**, **서브카테고리**, **한줄 요약**을 추출한다.
대상이 여러 건이면 **오래된 날짜부터** 각각 STEP 2 판정을 거쳐, genCount>0 이거나 스톡 교체가 필요한 글만 순서대로 처리한다 (이미 충족된 글은 skip — 중복 삽입 방지는 STEP 2 판정이 보장).

오늘·어제 모두 대상 글이 없으면 "최근 2일 draft 글 없음"을 출력하고 종료.

---

#### 3-1. 본문을 먼저 읽는다 (필수)

제목·한줄 요약만으로 프롬프트를 만들면 글과 어긋난 이미지가 나온다. **반드시 본문 raw content를 가져와 읽고** 프롬프트를 만든다 (이 fetch 결과는 STEP 4에서 재사용):

```javascript
window._rawContent = null;
fetch('/wp-json/wp/v2/posts/POST_ID?context=edit&_fields=content', {   // (v3.4) context=edit 필수
  headers: {'X-WP-Nonce': window._nonce}
}).then(r => r.json())
  .then(d => { window._rawContent = d.content.raw; });                  // (v3.4) rendered 폴백 금지
// 2~3초 대기 후 확인
```

```javascript
// (v3.4 백포트 · 필수) raw 건강 검진 — 블록 주석이 있고 ez-toc 렌더링 흔적이 없어야 정상 원본이다
// (2026-11-27) 목차 위치용 숏코드 `[ez-toc]` 는 정상 원본에 들어 있다 — 오염 판정은 렌더링 흔적(`ez-toc-` 접두 클래스·id)만 센다
const c = window._rawContent;
'len:' + (c ? c.length : 'NULL')
 + ' blocks:' + ((c || '').match(/<!-- wp:/g) || []).length
 + ' ezToc:'  + ((c || '').match(/ez-toc-/g) || []).length
 + ' pTags:'  + ((c || '').match(/<p>/g) || []).length
```

⛔ **`ezToc` 가 0이 아니거나 `blocks` 가 0이면 그 글의 `post_content` 는 이미 오염된 상태다.** v3.1 이하로 돌던 과거 실행이 rendered를 저장했다는 뜻이다. 이때는 삽입을 진행하지 말고, 먼저 **리비전에서 원본을 복구**한 뒤 진행한다:

```javascript
// 오염 복구 — 리비전 목록에서 blocks>0 · ezToc=0 인 가장 최근 리비전을 찾는다
window._revs = null;
fetch('/wp-json/wp/v2/posts/POST_ID/revisions?context=edit&per_page=20&_fields=id,modified,content', {
  headers: {'X-WP-Nonce': window._nonce}
}).then(r => r.json()).then(d => { window._revs = d; });
// 확인용 요약
// window._revs.map(x => { const c = x.content.raw || ''; return x.id + ' | ' + x.modified + ' | len' + c.length
//   + ' | wp:' + (c.match(/<!-- wp:/g)||[]).length + ' | ezToc' + (c.match(/ez-toc-/g)||[]).length; }).join('\n')
// → 조건을 만족하는 리비전의 content.raw 를 window._rawContent 로 삼아 STEP 4로 진행한다
```

> KoreaPlug 실측 복구 사례(2026-08-12, Post 3376): 오염본 raw 20,592자(blocks 0 / ez-toc 66) → 리비전 3377의 원본 raw 15,422자(blocks 2 / ez-toc 0)를 기준으로 이미지를 다시 삽입해 정상화했다.
> **0and1Life 선행 과제**: 이 루틴이 v3.1로 돌던 기간에 처리된 글들은 미점검 상태다. 다음 실행 때 최근 처리분부터 위 검진을 돌려보고, 오염 목록을 STEP 8 보고에 남긴 뒤 **사용자 확인 후** 복구한다.

본문에서 파악할 것:

- 🆕 **(v5.0) 훅 문장 3~4개 (최우선)**: 독자가 가장 놀랄 문장을 **원문 그대로** 뽑는다. 대개 숫자가 충돌하는 문장(“의원은 6,868원이고 응급실은 22만원입니다”), 통념이 깨지는 문장, 손해가 확정되는 문장이다. 이미지 1장당 훅 1개를 배정하며, 이것이 프롬프트의 출발점이다
- 🆕 **(v5.0) 충돌하는 수치 쌍**: A와 B의 배수·차액. 3-2 ③의 물리량 번역 재료가 된다
- **핵심 피사체**: 글이 실제로 다루는 도구·앱·기기·장면이 무엇인가 (제목의 추상 키워드가 아니라 본문이 묘사하는 구체적 실물). 예: 글이 ChatGPT 화면 활용법을 다루면 이미지도 노트북 위 대화형 AI 화면이어야지, 막연한 '미래적 AI 그래픽'이면 안 된다.
- 본문이 언급하는 **구체적 도구·화면·환경·상황** (앱 이름, 작업 환경, 시간대, 감정선) — 그대로 프롬프트 재료가 됨
- 헤딩(h2/h3) 텍스트 — 각 이미지가 들어갈 위치 주변 섹션의 주제

#### 3-10. Claude 제작컷 규격 — SVG로 설계 → MP4·WebP로 렌더해 업로드 (v7.0 신설 · v7.1 정적 추가 · v7.3 파일 렌더 전환)

> 🚨 **(v7.3) 인라인 SVG를 본문에 넣지 않는다.** 2026-10-04 Post 2049의 인라인 SVG 2장이 사용자 화면에서 보이지 않았다. 아래 ①~⑧은 **설계 원본(SVG)** 을 만드는 규격으로 그대로 쓰고, 완성된 SVG는 ⑨에서 **모션 → MP4 + 포스터 WebP, 정적 → WebP** 로 렌더해 ⑩에서 업로드하고 ⑪의 마크업으로 넣는다. KoreaPlug 3-6과 같은 구조다.

> 🆕 **(v7.1) 정적(still) 제작컷도 같은 규격을 따른다.** 차이는 `<style>` 안에 `@keyframes`·`animation` 을 넣지 않는 것뿐이다. 이때 `prefers-reduced-motion` 블록은 생략해도 된다(⑦ 검증기가 애니메이션이 없으면 그 항목을 통과시킨다). 분기도·체크리스트·요약 비교처럼 움직임이 이해를 돕지 않는 그림은 정적으로 만든다. 본문에서 이 문서의 '설명컷'은 모션·정적을 모두 가리킨다.

> 🆕 **(v7.4) 막대 비교·단계 흐름 두 형식은 HyperFrames 템플릿으로 먼저 만든다(⑨-HF).** 같은 숫자·같은 파일명·같은 업로드(⑩)·같은 삽입 마크업(⑪)이다. HF 경로가 실패하면 그 슬롯만 아래 ①~⑨ SVG 경로로 만든다. 분기도·타임라인·체크리스트는 지금처럼 SVG 경로다.

> 사진으로 찍을 수 없는 설명(수치·배수·흐름·분기·기한)은 생성 모델에 맡기지 않고 **Claude가 직접 그린다.**
> Flow가 필요 없고, 글자와 숫자가 **본문과 정확히 일치**한다. 비용 0원. 생성 이미지가 원리적으로 못 하는 일(정확한 숫자·한글)을 하는 것이 설명컷의 존재 이유다.

**① 형식 — 설계는 SVG + 내부 CSS 애니메이션, 게시는 파일 (v7.3)**

- 설계 원본은 `<figure class="motion-figure">` 로 감싼 SVG 문자열이다. 이 문자열은 ⑦·⑧ 검증과 ⑨ 렌더에만 쓰고 **본문에는 넣지 않는다**
- ⛔ (v7.3) 舊 근거(`unfiltered_html: true` 라 저장은 된다)는 유효하지만, **저장되는 것과 화면에 보이는 것은 다르다** — 2026-10-04 실측으로 인라인 게시를 폐지했다
- ⛔ `<script>`, `<foreignObject>`, `<image>`, 외부 URL(`href="http…"`, `@import`, `url(`), 웹폰트 로드 금지 — **자급자족 SVG만**
- 용량 상한 **12KB** (보통 2~6KB)
- (v7.3) 렌더한 파일은 일반 이미지와 같다 — 정적 WebP는 `srcset`·`wp-image` 클래스 규칙(STEP 7)을 그대로 적용한다. MP4는 `<video>` 라 해당하지 않는다

**② 무엇을 그리나 — 5가지 형식 중 하나**

| 본문 내용 | 형식 | 모션 |
|---|---|---|
| A vs B 수치·배수 (30배, +57만 vs −5만) | 가로 막대 비교 | 막대가 0에서 자라고 수치가 뒤따라 나타남 |
| 계산 과정 (총급여 → 비과세 → 과표 → 세금) | 단계 흐름 (박스+화살표) | 단계가 순서대로 켜짐 |
| 조건에 따라 결과가 갈림 (상여 연동 O/X) | 분기도 | 갈림길이 차례로 그려짐 |
| 날짜·기한·유예 (2023.1.1, 12/31, 7년) | 타임라인 | 점이 이동하며 기한에 멈춤 |
| 확인 순서·체크리스트 (4단계) | 체크리스트 | 항목이 하나씩 체크됨 |

- 숫자는 **본문 텍스트를 그대로** 쓴다. 본문에 없는 수치를 새로 계산·추정해 넣지 않는다 (막대 길이 비율만 계산한다)
- 막대 길이는 **실제 비율**로 그린다. 범위(−4만~6만원)는 중간값으로 길이를 정하고 라벨은 원문 그대로 쓴다. 음수는 빨강 + `−` 부호로 구분하고 막대는 크기(절댓값)로 그린다
- **한 그림에 메시지 하나.** 비교 항목 3개 이하, 텍스트 줄 6개 이하
- 설명컷 2장을 넣는 글은 형식을 서로 다르게 한다 (막대 + 타임라인 등)

**③ 디자인 규격 (2026-10-02 Playwright 1280px·375px 실측으로 확정한 값)**

- `viewBox="0 0 720 405"`(16:9), `width="100%"`, `style="display:block;height:auto;border-radius:8px;background:#f7f8f6"`
- **최소 글자 크기 22 (viewBox 단위)** — 375px 화면에서 약 11.5px가 된다. 권장: 제목·라벨 26, 보조 22, 강조 수치 38. ⛔ 20 이하는 모바일에서 읽히지 않는다 (실측: 15 → 7.8px)
- 줄 간격은 글자 크기의 1.4배 이상 (제목 26 아래 보조 22를 두면 y 간격 ≥ 36). 2026-10-02 시안에서 y 간격 28로 두 줄이 겹쳤다
- 색: 이득·정상 `#2e7d5b`, 손해·주의 `#c0392b`, 중립 `#555`, 글자 `#222`, 보조 `#666`. 강조색은 2개까지
- 폰트: `sans-serif` (테마 폰트 상속). 웹폰트 로드 금지
- 좌우 여백 40 이상, 텍스트 오른쪽 끝이 x=680을 넘지 않게 한다. 한글 26 크기는 1자 ≈ 26 단위이므로 **한 줄 최대 약 24자** — 넘으면 줄이지 말고 문장을 짧게 고친다

**④ 모션 규격**

- CSS `@keyframes` 만 쓴다. 주기 **6초 무한 반복**: 0~25% 등장 → 25~90% 정지(읽는 시간) → 90~100% 페이드 아웃
- ⚠️ `opacity` 를 애니메이션하면 **그 keyframes의 모든 프레임에 opacity를 명시**한다. 일부 프레임에만 쓰면 브라우저가 전 구간을 보간해 **정지 구간에서도 흐려진다** (2026-10-02 시안 실측 결함 — ⑦ 검증의 `kfOpacity` 가 잡는다)
- `animation-fill-mode: both`, 요소 간 지연 0.3~0.5초
- `@media (prefers-reduced-motion: reduce){ #ID *{animation:none!important} }` 필수. 이때 보이는 **기본 상태가 완성 상태**여야 한다 (막대는 다 자란 상태, 글자는 보이는 상태)
- **모든 CSS 선택자와 keyframes 이름은 그림마다 고유한 ID로 시작**한다: `mf-{slug 약칭}{슬롯 번호}` (예 `mf-mat2`). 같은 글의 다른 그림·테마 CSS와 충돌하지 않게 하기 위해서다

**⑤ 접근성·SEO**

- `role="img"` + `aria-labelledby="{ID}-t {ID}-d"`, `<title>`(핵심 메시지 한 줄, 60자 안팎) + `<desc>`(수치를 포함한 완결 문장)
- `<figcaption>` 은 **`그림: 본문 계산(기준 연도·조건) 재구성`** 형식으로 쓴다. 증빙과 혼동되지 않게 `Captured` 문구는 쓰지 않는다
- `data-mf="{slug}-{슬롯 번호}"` 속성을 figure에 넣는다 — 다음 회차 분류기와 사후 추적용

**⑥ 템플릿 (2026-10-02 렌더 검증 통과본 · Post 2007 본문2 슬롯 예시)**

```html
<figure class="motion-figure" data-mf="meal-allowance-tax-free-200k-2" style="margin:20px 0">
<svg viewBox="0 0 720 405" width="100%" role="img" aria-labelledby="mf-mat2-t mf-mat2-d" xmlns="http://www.w3.org/2000/svg" style="display:block;height:auto;border-radius:8px;background:#f7f8f6">
<title id="mf-mat2-t">식대 20만원 전환 효과: 상여 연동 여부에 따라 연 +57만원 또는 연 4만~6만원 손해</title>
<desc id="mf-mat2-d">월 급여 400만원 기준. 상여금이 기본급과 무관하면 연 57만원 이득, 상여금이 기본급 400% 연동이면 연 4만~6만원 손해.</desc>
<style>
#mf-mat2 .lbl{font:700 26px/1 sans-serif;fill:#222}
#mf-mat2 .sub{font:400 22px/1 sans-serif;fill:#666}
#mf-mat2 .num{font:800 38px/1 sans-serif}
#mf-mat2 .barA{fill:#2e7d5b;transform-origin:120px 0;animation:mf-mat2-grow 6s ease-out infinite both}
#mf-mat2 .barB{fill:#c0392b;transform-origin:120px 0;animation:mf-mat2-grow 6s ease-out .4s infinite both}
#mf-mat2 .fade{animation:mf-mat2-fade 6s ease-out .9s infinite both}
@keyframes mf-mat2-grow{0%{transform:scaleX(0);opacity:1}25%,90%{transform:scaleX(1);opacity:1}100%{transform:scaleX(1);opacity:0}}
@keyframes mf-mat2-fade{0%,20%{opacity:0}35%,90%{opacity:1}100%{opacity:0}}
@media (prefers-reduced-motion:reduce){#mf-mat2 *{animation:none!important}}
</style>
<g id="mf-mat2">
<text class="lbl" x="40" y="56">기본급 20만원을 식대로 돌리면 (연간)</text>
<text class="sub" x="40" y="96">월 급여 400만원 기준 · 총액은 동일</text>
<text class="lbl" x="40" y="160">상여 연동 없음</text>
<rect class="barA" x="120" y="180" width="430" height="48" rx="6"/>
<text class="num fade" x="566" y="218" fill="#2e7d5b">+57만원</text>
<text class="lbl" x="40" y="285">상여 400% 연동</text>
<rect class="barB" x="120" y="305" width="40" height="48" rx="6"/>
<text class="num fade" x="176" y="343" fill="#c0392b">−4만~6만원</text>
<line x1="120" y1="170" x2="120" y2="365" stroke="#999" stroke-width="2"/>
</g></svg>
<figcaption style="font-size:13px;color:#777;margin-top:6px">그림: 본문 계산표(2026년 요율) 기준 재구성</figcaption>
</figure>
```

- 이 템플릿을 복사해 ID(`mf-mat2` 전부)·텍스트·막대 너비·색만 바꾼다. 구조는 바꾸지 않는다
- 막대 최대 폭은 430 (x=120 → 550, 오른쪽에 수치 라벨 자리 확보)

**⑦ 정적 검증 (필수 · 설명컷마다 1회)**

WP admin 탭에서 아래 검증기를 한 번 정의하고, 만든 figure 문자열을 넣어 `PASS` 가 나와야 다음 단계로 간다.

```javascript
// (v7.0) 설명컷 정적 검증 — figure HTML 문자열 하나를 받아 결과 문자열을 돌려준다
window._mfCheck = (fig) => {
  const svg = (fig.match(/<svg[\s\S]*?<\/svg>/) || [''])[0];
  const css = (svg.match(/<style>([\s\S]*?)<\/style>/) || ['', ''])[1];
  const id  = (svg.match(/<g id="(mf-[a-z0-9-]+)"/) || [])[1] || '';
  const sizes = [...svg.matchAll(/font:\s*\d{3}\s+(\d+)px|font-size(?:="|:\s*)(\d+)/g)].map(m => +(m[1] || m[2]));
  const sels = [...css.replace(/@media[^{]*\{([\s\S]*?\})\s*\}/g, '$1').matchAll(/(?:^|\})\s*([^@{}][^{}]*)\{/g)]
    .map(m => m[1].trim()).filter(s => !/^@|^\d|^from|^to/.test(s));
  const kfNames = [...css.matchAll(/@keyframes\s+([\w-]+)/g)].map(m => m[1]);
  const kfOpacityBad = [...css.matchAll(/@keyframes\s+[\w-]+\{([\s\S]*?\})\}/g)].filter(m => {
    const frames = m[1].split('}').filter(Boolean);
    const withOp = frames.filter(f => /opacity/.test(f)).length;
    return withOp > 0 && withOp < frames.length;           // opacity를 일부 키프레임에만 쓴 경우
  }).length;
  const r = {
    bytes:     new Blob([fig]).size,                                        // ≤ 12288
    cls:       /class="motion-figure"/.test(fig),                           // true
    forbidden: /<script|<foreignObject|<image|href="http|@import|url\(/i.test(fig), // false
    viewBox:   /viewBox="0 0 720 405"/.test(svg),                           // true
    a11y:      /role="img"/.test(svg) && /<title id="/.test(svg) && /<desc id="/.test(svg), // true
    reduced:   !/@keyframes/.test(css) || /prefers-reduced-motion:\s*reduce/.test(css), // true — (v7.1) 정적 그림은 자동 통과
    scoped:    !!id && sels.every(s => s.split(',').every(x => x.trim().startsWith('#' + id))), // true
    kfScoped:  kfNames.every(k => k.startsWith(id)),                         // true
    kfOpacity: kfOpacityBad,                                                 // 0
    minFont:   sizes.length ? Math.min(...sizes) : 0,                        // ≥ 22
    caption:   /<figcaption[^>]*>그림:/.test(fig)                            // true
  };
  const ok = r.bytes <= 12288 && r.cls && !r.forbidden && r.viewBox && r.a11y && r.reduced
          && r.scoped && r.kfScoped && r.kfOpacity === 0 && r.minFont >= 22 && r.caption;
  return (ok ? 'PASS ' : 'FAIL ') + JSON.stringify(r);
};
// 사용: window._motionSvg = {'2': '<figure class="motion-figure" ...>...</figure>'};
//       Object.entries(window._motionSvg).map(([n, f]) => n + ' ' + window._mfCheck(f)).join('\n')
```

**⑧ 렌더 검증 (필수 · 저장 전에 클라우드 Bash에서)**

정적 검증만으로는 글자 겹침·잘림을 못 잡는다. 클라우드 작업 공간의 Playwright로 **1280px·375px 두 폭에서 완성 상태를 찍어 Read로 직접 본다.** Chromium이 미리 설치돼 있으므로 설치는 필요 없다.

```bash
# scratchpad에 figure를 mf.html로 저장한 뒤 실행 (Bash 도구 · cwd는 scratchpad)
cat > shot.js <<'JS'
const {chromium} = require('playwright');
(async () => {
  const b = await chromium.launch();
  for (const w of [1280, 375]) {
    const p = await b.newPage({viewport: {width: w, height: 900}});
    await p.setContent('<meta charset="utf-8"><body style="margin:0;background:#fff;font-family:sans-serif"><div style="max-width:728px;margin:20px auto">'
      + require('fs').readFileSync('mf.html', 'utf8') + '</div>');
    await p.waitForTimeout(2800);                       // 6초 주기 중 정지 구간(25~90%)
    await p.locator('figure').screenshot({path: 'mf_' + w + '.png'});
  }
  await b.close();
})();
JS
NODE_PATH=$(npm root -g) node shot.js && ls mf_*.png
```

- 두 장을 Read로 열어 ⓐ 글자끼리 겹치지 않는가 ⓑ 오른쪽이 잘리지 않는가 ⓒ 375px에서 가장 작은 글자를 읽을 수 있는가 ⓓ 막대 비율이 숫자와 맞는가 ⓔ 정지 구간에서 흐리지 않은가를 확인한다
- 하나라도 걸리면 고치고 다시 찍는다. 2회 수정 후에도 안 되면 그 슬롯은 촬영컷으로 돌리거나 비워 두고 STEP 8에 보고한다
- figure 문자열은 ⑦ 검증을 위해 `javascript_tool` 에 **문자열 리터럴로 직접** 넣는다 (`window._motionSvg['2'] = String.raw\`...\``). 백틱이 문자열 안에 없으므로 안전하다. 본문 삽입에는 쓰지 않는다 (v7.3)

**⑨-HF HyperFrames 템플릿 경로 (v7.4 · '가로 막대 비교'·'단계 흐름' 슬롯만 · 실패하면 그 슬롯은 ①~⑨ SVG 경로)**

②의 **가로 막대 비교**와 **단계 흐름** 슬롯은 SVG 를 설계하지 않고 HyperFrames 템플릿(`stat_bars`·`steps_flow`)에 값만 넣어 렌더한다. 막대가 실제 비율로 자라고, 강조 테두리·꼬리표가 붙고, 마지막 2초 정지 프레임이 포스터가 된다. 숫자·글자 규칙은 ②·③ 그대로다(본문 그대로 복사 · 비교 3개 이하 · 한 그림에 메시지 하나 · 한 줄 약 24자).

1. 값 파일 `hfN.json` (scratchpad · `N` = 슬롯 번호):
   - 막대 비교 → `stat_bars`: `{"theme":"ol","title":"…","subtitle":"기준 연도·조건","items":[{"label":"…","value":숫자,"text":"본문 표기 그대로","tone":"gain|loss|neutral"}],"highlight":번호,"badge":"…","source":"그림: 본문 …(기준) 재구성"}`
   - 단계 흐름 → `steps_flow`: `{"theme":"ol","title":"…","steps":[{"label":"…","sub":"…"}],"warn":번호,"warn_text":"…","source":"그림: 본문 …(기준) 재구성"}`
   - `value` 는 막대 길이만 정한다(범위는 중간값, 음수는 `tone:"loss"` + 크기). 화면 글자는 `text` 가 그대로 나온다. `ol` 테마는 숫자 올라가기 효과가 꺼져 있다 — 본문에 없는 중간 숫자를 보이지 않는다.
   - 색·글자 크기·여백은 템플릿이 ③ 규격(배경 `#f7f8f6`, 이득 `#2e7d5b`, 손해 `#c0392b`, 1280 폭 기준 최소 40px)으로 처리한다.
2. 렌더 (Flow 생성 대기 시간에 병행해도 된다 · Bash 도구 `timeout` 은 **600000ms** 로 지정 — 첫 실행은 npm 내려받기가 겹친다):
```bash
cd SCRATCHPAD && S=SLUG && N=2
(test -d hfkit || git clone -q --depth 1 https://github.com/leejc0404/blog hfkit) && K=hfkit/tools/hf
# 모션 슬롯 (막대 비교 예시 — 단계 흐름은 stat_bars 대신 steps_flow)
timeout 300 python3 $K/hf_render.py stat_bars hf$N.json 0and1life-motion-$S-$N.mp4 --poster 0and1life-motion-$S-$N-poster.webp; echo "exit=$?"
# 정적 슬롯 (마지막 프레임 1장)
# timeout 300 python3 $K/hf_render.py steps_flow hf$N.json 0and1life-motion-$S-$N.webp; echo "exit=$?"
```
   - 결과: 1280×720 · 24fps · 7.4초(등장 약 5.4초 + 완성 상태 2초 정지) — ⑨와 같은 규격·같은 파일명이라 ⑩ 업로드·⑪ 마크업·STEP 2 분류가 그대로 맞는다. 2026-10-08 클라우드 실측: MP4 230KB · 포스터 32KB · 렌더 14초(첫 실행은 npm 내려받기로 1~2분 더)
   - 용량이 600KB 를 넘으면 그 슬롯은 ⑨ SVG 경로로 만든다(HF 출력은 다시 압축하지 않는다)
3. ⛔ **업로드 전 `Read` 로 직접 본다** — 포스터(완성 상태) 1장, 3초 지점 프레임 1장(`ffmpeg -ss 3 -i …mp4 -frames:v 1 mid.png`), 포스터를 375px 로 줄인 1장(`ffmpeg -i …-poster.webp -vf scale=375:-1 m375.png`). ⓐ 글자 겹침·잘림 ⓑ 375px 에서 가장 작은 글자가 읽히는가 ⓒ 막대 비율·숫자가 본문과 맞는가 ⓓ 오타 — ⑧ 과 같은 기준이다. HF 경로 슬롯은 ⑥~⑧(SVG 템플릿·정적 검증·Playwright 두 폭 촬영)을 하지 않고 이 확인으로 갈음한다. alt 는 ⑤ `<desc>` 기준(수치를 포함한 완결 문장), figcaption 은 ⑤ 형식(`그림: … 재구성`) 그대로다. **통과한 뒤에만** ⑩ 업로드 폴더에 넣는다: `mkdir -p /mnt/user-data/outputs/ol_motion && cp 0and1life-motion-$S-$N* /mnt/user-data/outputs/ol_motion/`
4. **종료코드 2 · 시간 초과 · 3에서 걸림** → 그 슬롯만 ①~⑨ SVG 경로로 처음부터 만든다. 같은 슬롯에서 HF 를 다시 시도하지 않는다. STEP 8 에 사유 한 줄.

**⑨ 파일 렌더 — 클라우드 `Bash` (v7.3 · Flow 생성 대기 시간에 병행해도 된다)**

슬롯 번호 `N`, 설계 원본 `mfN.html`(⑧과 같은 figure 문자열)을 scratchpad에 두고 실행한다. 프레임 단위로 렌더하므로 **탭 가시성·실시간과 무관**하다.

```bash
cd SCRATCHPAD && S=SLUG && N=2 && rm -rf f && mkdir -p f
cat > rec.js <<'JS'
const {chromium} = require('playwright'); const fs = require('fs');
const [file, mode] = [process.argv[2], process.argv[3]];          // mode: motion | still
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({viewport: {width: 1280, height: 720}});
  const svg = fs.readFileSync(file, 'utf8').match(/<svg[\s\S]*?<\/svg>/)[0]
    .replace(/style="display:block;height:auto;border-radius:8px;background:#f7f8f6"/, 'style="display:block;width:1280px;height:720px;background:#f7f8f6"');
  await p.setContent('<meta charset="utf-8"><body style="margin:0;font-family:sans-serif">' + svg + '</body>');
  await p.waitForTimeout(300);
  if (mode === 'still') { await p.screenshot({path: 'still.png'}); await b.close(); return console.log('still'); }
  const FPS = 24; let i = 0;
  for (let t = 0; t <= 5.4; t += 1 / FPS) {                        // 6초 주기 중 90% 지점(완성 상태)까지
    await p.evaluate(ms => document.getAnimations().forEach(a => { a.pause(); a.currentTime = ms; }), t * 1000);
    await p.screenshot({path: 'f/' + String(i++).padStart(4, '0') + '.png'});
  }
  const last = 'f/' + String(i - 1).padStart(4, '0') + '.png';
  for (let k = 0; k < 48; k++) fs.copyFileSync(last, 'f/' + String(i++).padStart(4, '0') + '.png');   // 완성 상태 2초 정지
  await b.close(); console.log('frames', i);
})();
JS
# 모션 슬롯
NODE_PATH=$(npm root -g) node rec.js mf$N.html motion
LAST=$(ls f | tail -1)
ffmpeg -y -loglevel error -framerate 24 -i f/%04d.png -c:v libx264 -pix_fmt yuv420p -crf 26 -preset slow -movflags +faststart -an 0and1life-motion-$S-$N.mp4
ffmpeg -y -loglevel error -i f/$LAST -c:v libwebp -quality 85 0and1life-motion-$S-$N-poster.webp
# 정적 슬롯
# NODE_PATH=$(npm root -g) node rec.js mf$N.html still && ffmpeg -y -loglevel error -i still.png -c:v libwebp -quality 88 0and1life-motion-$S-$N.webp
mkdir -p /mnt/user-data/outputs/ol_motion && cp 0and1life-motion-$S-* /mnt/user-data/outputs/ol_motion/ && ls -la /mnt/user-data/outputs/ol_motion
```

- 결과는 1280×720 · 약 7.4초 루프(등장 5.4초 + 완성 상태 2초 정지). 2026-10-04 실측: MP4 59KB · 포스터 27KB · 정적 WebP 33KB
- ⛔ **업로드 전 `Read` 로 프레임 2장(중간·마지막)과 정적 PNG를 직접 본다.** 글자 겹침·잘림·막대 비율을 여기서 잡는다
- 용량 목표 600KB 이하. 넘으면 `-crf 30`
- 렌더 실패(Chromium·ffmpeg 오류)면 그 슬롯을 촬영컷으로 돌리거나 비워 두고 STEP 8에 보고한다. **인라인 SVG로 되돌리지 않는다**

**⑩ WP 업로드 — `file_upload` 전용 파일 입력 경로 (v7.3 · postMessage 불필요)**

1. WP media-new 탭에 전용 파일 입력을 만든다:
```javascript
const i = document.createElement('input'); i.type = 'file'; i.multiple = true;
i.setAttribute('aria-label', 'ol motion picker'); i.style.cssText = 'position:fixed;top:120px;left:20px;z-index:99999';
document.body.appendChild(i); 'added'
```
2. `find` 로 **`ol motion picker`** 를 정확히 지정해 ref를 얻는다. ⛔ WP 기본 `업로드` 버튼(plupload 입력)을 잡으면 즉시 자동 업로드된다 — 반환된 이름이 `ol motion picker` 인지 확인한다
3. `file_upload` 로 `/mnt/user-data/outputs/ol_motion/` 의 파일을 한 번에 넣는다 (MP4·포스터·정적 WebP)
4. 같은 탭에서 REST로 올린다:
```javascript
const i = document.querySelector('input[aria-label="ol motion picker"]'), out = [];
const ALT = {'2': 'ALT_2', '3': 'ALT_3'};                        // 슬롯 번호별 alt
window._mv = window._mv || {};
for (const f of i.files) {
  const fd = new FormData(); fd.append('file', f, f.name);
  const j = await fetch('/wp-json/wp/v2/media', {method: 'POST', headers: {'X-WP-Nonce': window._nonce}, body: fd}).then(r => r.json());
  if (!j.id) { out.push(f.name + ' FAIL ' + JSON.stringify(j).slice(0, 120)); continue; }
  const m = f.name.match(/-(\d)(-poster)?\.(mp4|webp)$/); const n = m[1];
  const key = m[2] ? 'poster' : (m[3] === 'mp4' ? 'mp4' : 'still');
  if (key !== 'poster') await fetch('/wp-json/wp/v2/media/' + j.id, {method: 'POST', headers: {'X-WP-Nonce': window._nonce, 'Content-Type': 'application/json'}, body: JSON.stringify({alt_text: ALT[n]})});
  (window._mv[n] = window._mv[n] || {alt: ALT[n]})[key] = {id: j.id, url: j.source_url};
  out.push(f.name.slice(-24) + ' -> ' + j.id + ' ' + j.mime_type);
}
i.remove(); out.join(' | ')
```
5. 슬롯별 figcaption을 `window._mvCap[n]` 에 넣는다 (예: `그림: 본문 증여세 계산표(2026년 세율, 신고 시) 기준 재구성`)

**⑪ 삽입 마크업 (v7.3) — STEP 7-2가 아래 형태를 만든다**

```html
<!-- 모션 -->
<figure class="ol-motion" style="margin:20px 0">
  <video src="MP4_URL" poster="POSTER_URL" width="1280" height="720" autoplay muted loop playsinline preload="metadata"
         aria-label="ALT" style="width:100%;height:auto;display:block;border-radius:8px;"></video>
  <figcaption style="font-size:13px;color:#777;margin-top:6px">그림: …</figcaption>
</figure>
<!-- 정적 -->
<figure style="margin:20px 0">
  <img class="wp-image-ID" loading="lazy" decoding="async" width="1280" height="720" style="width:100%;display:block;height:auto;border-radius:8px;" src="WEBP_URL" alt="ALT" />
  <figcaption style="font-size:13px;color:#777;margin-top:6px">그림: …</figcaption>
</figure>
```

- `muted` + `playsinline` 이 없으면 모바일에서 자동재생되지 않는다
- 같은 정보가 본문 텍스트·표에도 있어야 한다 (모션만으로 정보를 전달하지 않는다 — 접근성·검색)

---

#### 5-1. 생성 설정 확인 (v5.6 — 매 실행 필수. '최초 1회'로 끝내지 않는다)

⛔ **① 에이전트 토글 상태를 눈으로 확인한다. 이것이 가장 먼저다.**

입력창 좌하단 `에이전트` 칩이 **밝은 배경 = ON**, **어두운 배경 = OFF** 다. ON이면 클릭해 끈다. 확인은 **(v6.1) `zoom` 이 아니라 아래 JS 한 줄로 한다** (v5.9 zoom 금지와의 모순 해소). 설정 칩의 텍스트에 `crop_16_9` 와 `x2`, 그리고 ③에서 정한 모델명(`Nano Banana Pro` 또는 `Nano Banana 2`)이 함께 잡히면 ②의 4개 항목도 이 한 줄로 끝난다.

```javascript
// (v6.1) 에이전트 OFF · 설정 칩 확인 — 2026-09-04 실측 UI 기준
const bs = Array.from(document.querySelectorAll('button'));
const ag = bs.find(x => /에이전트/.test(x.textContent || ''));
const cfg = bs.find(x => /설정 트리거/.test(x.getAttribute('aria-label') || ''));
'agentPressed:' + (ag ? ag.getAttribute('aria-pressed') : 'na')          // false 여야 정상
 + ' cfg:' + (cfg ? (cfg.textContent || '').replace(/\s+/g, ' ').slice(0, 60) : 'na')   // "Nano Banana Pro crop_16_9 x2" (폴백 시 "Nano Banana 2 crop_16_9 x2") 여야 정상
```

- `agentPressed:true` 면 칩을 클릭해 끄고 다시 확인한다
- `cfg` 에 `crop_16_9`·`x2`·정한 모델명 중 하나라도 빠지면 ②의 설정 패널을 열어 고친다. `Lite` 가 섞여 있으면 모델이 잘못 잡힌 것이다

> 🚨 **2026-08-26 KoreaPlug 실측 (같은 Flow 프로젝트를 공유하므로 이 루틴도 동일 위험)**: 토글 ON 상태로 제출한 프롬프트가 별도 채팅 세션(`제목 없는 세션`)으로 넘어가 재해석됐고("I'm going to generate 2 images based on your detailed description…"), **2장 모두 `실패`** 로 끝났다. 세션 패널이 그리드를 덮어 **실패 사실을 즉시 알아채지도 못했다.** 舊 지침은 "에이전트를 쓰지 않는다"고만 적고 **상태 확인 절차가 없었다.**
> 복구: 세션 패널 우상단 `✕` 로 닫으면 그리드가 돌아온다. 실패분은 WP에 올라가지 않으므로 삭제 대기 항목이 아니다.

⛔ **② 설정 칩을 열어 4개를 모두 확인한다. 기본값이 실행마다 달라져 있다.**

- 모드: **이미지** (동영상 아님)
- 비율: **16:9**
- 장수: **x2** — 2026-08-25는 `x1`(동영상 모드), 2026-08-26은 `x1`(이미지 모드), **2026-09-08도 `x1`(이미지 모드)** 이었다. 칩이 `x1 x2 x3 x4` 로 붙어 있어 **x3를 잘못 누르기 쉬우니** 재확인
- 모델: **Nano Banana Pro (0크레딧일 때만) → 아니면 Nano Banana 2** — 2026-08-26 실측 기본값은 **`Nano Banana 2 Lite`** 였다. 드롭다운에 `Nano Banana Pro / Nano Banana 2 / Nano Banana 2 Lite` 셋이 뜬다. 고르는 절차는 아래 ③을 따른다

⛔ **③ (v7.2) 모델 선택 — Pro 우선, 단 0크레딧일 때만 (2026-10-03 사용자 지시)**

1. **생성 전 크레딧 잔액을 기록한다.** Flow 화면(우상단 프로필·크레딧 표시 또는 설정 패널)에 보이는 크레딧 숫자를 `window._creditBefore` 로 적어 둔다. 숫자를 찾을 수 없으면 `unknown` 으로 적는다
2. 설정 패널의 모델 드롭다운을 열고 **스크린샷 1장**으로 `Nano Banana Pro` 항목 옆의 표시를 확인한다
   - **크레딧 소모 표시가 없거나 0** → **`Nano Banana Pro` 를 고른다**
   - **크레딧 숫자(예: `10 크레딧`)·코인 아이콘·`유료`·`Ultra` 등 차감/플랜 표시가 있음** → **`Nano Banana 2`(가운데)를 고른다**
   - **표시가 애매해서 판단이 안 됨** → `Nano Banana 2` 를 고른다 (비용 0원 원칙이 우선)
3. Pro를 골랐다면 칩 텍스트에 `Nano Banana Pro` 가 잡히는지 확인한다 (`Pro` 와 `2` 가 함께 보이면 잘못 잡힌 것이 아니라 표기 차이일 수 있으니 스크린샷으로 확인)
4. **첫 1쌍 생성이 끝나면 크레딧 잔액을 다시 읽는다.** `_creditBefore` 보다 줄었으면 **Pro가 크레딧을 쓴 것**이므로, 남은 프롬프트는 즉시 `Nano Banana 2` 로 바꿔 생성하고 STEP 8에 🔴 「Pro 크레딧 차감 확인 — 다음 회차부터 Nano Banana 2」로 보고한다. 이미 만든 1쌍은 그대로 채택 후보로 쓴다
5. 선택한 모델명·선택 근거(표시 내용)·잔액 전→후를 `window._modelPick` 에 적어 STEP 8 보고에 넣는다

🆕 **(v6.2) `x2` 는 좌표 클릭 대신 아래 JS로 교정한다 — 호출 2회로 끝나고 x3 오클릭 위험이 없다.**

패널을 연 상태에서 실행한다. 버튼 텍스트가 정확히 `x2` 인 것만 고르므로 `x1 x2 x3 x4` 가 붙어 있어도 안전하다.

```javascript
// (v6.2) 설정 패널 열기 → x2 교정 → 결과 확인까지 한 호출
const bs = () => Array.from(document.querySelectorAll('button'));
const cfg = bs().find(x => /설정 트리거/.test(x.getAttribute('aria-label') || ''));
if (!/x2/.test(cfg.textContent || '')) {
  cfg.click();                                        // 패널 열기
  await new Promise(r => setTimeout(r, 1500));
  const x2 = bs().find(b => /^\s*x2\s*$/.test(b.textContent || ''));
  if (x2) { x2.click(); await new Promise(r => setTimeout(r, 1200)); }
  document.body.click();                              // 패널 닫기
  await new Promise(r => setTimeout(r, 800));
}
const now = bs().find(x => /설정 트리거/.test(x.getAttribute('aria-label') || ''));
'cfg:' + (now.textContent || '').replace(/\s+/g, ' ').slice(0, 60)
```

반환값에 ③에서 정한 모델명(`Nano Banana Pro` 또는 `Nano Banana 2`)·`crop_16_9`·`x2` 가 **모두** 있어야 통과다. `Lite` 가 섞였거나 `동영상` 이면 위 스크린샷 절차로 손수 고친다.

⛔ **(v6.2) `저장` 버튼을 찾지 않는다 — 현재 UI에는 없다.** 舊 지침의 "마지막에 저장 버튼을 누른다"는 **오류다**. 2026-09-08 실측: `x2` 클릭 즉시 칩이 `x2` 로 바뀌었고, 문서상의 `저장` 버튼은 DOM에 존재하지 않았다(`save:none`). 없는 버튼을 찾느라 시간을 쓰지 말고, **칩 텍스트로 반영을 확인**한다.

확인 후 입력바에 **`Nano Banana Pro ▭ x2`**(폴백 시 `Nano Banana 2 ▭ x2`)가 표시되면 정상이다. 이 표시가 5-2 투입 전 마지막 관문이다.

🆕 **(v5.5) 패널은 `동영상` 모드로 열려 있을 수 있다.** 2026-08-25 실측: 칩이 `동영상 · 720p · 4s · x1` 이었다. **`이미지` 를 먼저 누르면 패널의 두 번째 줄이 `프레임/애셋` 에서 `16:9 / 4:3 / 1:1 / 3:4 / 9:16` 으로 통째로 바뀐다** — 즉 `이미지` 클릭 전에 잡아 둔 비율 버튼 좌표는 무효다. 순서를 반드시 **① 이미지 → ② 16:9 → ③ 모델(Pro 크레딧 확인 후 선택) → ④ x2** 로 지키고, ①과 ② 사이에 스크린샷을 한 장 넣어 좌표를 다시 읽는다.

🆕 **(v5.5) 그리드 상단의 필터 칩을 먼저 확인한다.** `최신순` 옆에 `동영상 ✕` 같은 칩이 남아 있으면 **이미지가 하나도 안 보여** 그리드가 빈 것처럼 오인된다. 칩의 `✕` 를 눌러 해제한 뒤 진행한다.

#### 5-5. 캡처 — 이미지 탭에서 일괄 · 크롭 후 다운스케일 (v5.4 · v5.9 RGB 서명 · v6.1 교차 출처 경로)

Flow 워터마크(✦)는 이미지 **모서리가 아니라 안쪽**, 상대좌표 **(0.925W, 0.875H)** 에 고정돼 있다 (2026-08-18 실측: 1376×768 기준 중심 ≈ (1273, 672), 크기 ≈ 56×56). 따라서 **`cropRight = 150` 으로 우측만 잘라내면 세로 해상도 손실 없이 제거된다** → 1226×768.

🆕 **(v5.4) 크롭 뒤 목표 폭으로 다운스케일한다.** v4.0에서 Flow로 갈아타며 원본이 **984×469(46만px) → 1226×768(94만px)로 2.05배** 커졌는데, 다운스케일 단계가 없어 그대로 업로드됐다. **본문 표시 폭은 728px**이므로 1226px는 1.68배 과잉이다 (2026-08-19 실측: Post 1175 4장이 57~98KB, KoreaPlug 계열은 최대 154KB).

🌐 **(v6.1) 캡처는 그리드 탭이 아니라 '이미지 탭'에서 한다.** 그리드 이미지는 `flow-content.google` 에서 오고 페이지는 `flow.google.com` 이라 **그리드 탭의 canvas 는 taint 된다** (2026-09-04 실측: 4장 전부 `Tainted canvases may not be exported`, `fetch(cors)`·`crossOrigin='anonymous'` 도 차단). 대신 **이미지 URL 자체를 새 탭으로 열면 그 탭의 출처가 `flow-content.google` 이 되어 같은 호스트의 나머지 이미지도 same-origin 으로 그릴 수 있다.** 그리드 탭은 그대로 두므로 v5.1의 "그리드를 떠나지 않는다"도 지켜진다.

```javascript
// ⓐ Flow 그리드 탭에서 실행 — 채택본 URL을 모아 첫 URL을 새 탭으로 연다 (나머지는 fragment 로 실어 보낸다)
// PICK = 그리드에서 고른 채택본의 인덱스 배열 (좌상단 0부터, 최신이 앞) · 순서는 KEYS(hero, 1, 2, 3)와 맞춘다
const PICK = [8, 4, 3, 1];
const grid = Array.from(document.querySelectorAll('img')).filter(i => i.naturalWidth > 1000);
grid.forEach(i => { i.style.outline = 'none'; });   // (v5.5) 인덱스 대조용 테두리 제거
const urls = PICK.map(n => grid[n] ? grid[n].src : null);
window._imgUrls = urls;
window._imgWin = window.open(urls[0] + '#' + encodeURIComponent(JSON.stringify(urls)));   // ⛔ '_blank' 금지 (v3.3)
(window._imgWin ? 'opened' : 'blocked') + ' missing:' + urls.filter(u => !u).length
// 5초 대기 후 tabs_context_mcp 로 새 tabId 확인 — 제목이 "<uuid> (1376×768)" 로 뜬다
```

- URL에는 서명 쿼리(`Expires`·`Signature`)가 붙어 있다. **javascript_tool 반환값에 URL을 찍지 않는다** — `[BLOCKED: Cookie/query string data]` 로 출력 전체가 막힌다. `hasQuery`·`pathLen` 같은 요약만 찍는다
- fragment(`#…`)는 서버로 전송되지 않으므로 서명을 깨뜨리지 않는다. 2026-09-04 실측: hash 760자, 정상 로드, `document.contentType image/jpeg`, `document.images[0].naturalWidth 1376`
- 서명 URL은 **약 15~20분** 뒤 만료된다. 캡처는 채택 판정 직후에 바로 한다

```javascript
// ⓑ 이미지 탭(출처 flow-content.google)에서 실행 — 4장을 same-origin 으로 그려 크롭·다운스케일·WebP 변환
const urls = JSON.parse(decodeURIComponent(location.hash.slice(1)));
const KEYS = ['_imgHero', '_img1', '_img2', '_img3'];   // hasStockImg 가 아니면 '_imgHero' 를 빼고 PICK 도 3개로
const GRAIN = 0;                                        // (v7.1) 기본 0(끔) — 밝은 톤에서는 칙칙해진다. 플라스틱 질감이 심한 컷에만 2~3
const TARGET_W = 1100;                                  // (v5.4) 목표 폭 — 아래 '왜 1100인가' 참조
const out = [];
for (let k = 0; k < urls.length; k++) {
  if (!urls[k]) { out.push(KEYS[k] + ':MISSING'); continue; }
  try {
    const im = new Image();
    await new Promise((res, rej) => { im.onload = res; im.onerror = () => rej(new Error('load')); im.src = urls[k]; });
    const cw = im.naturalWidth - 150, ch = im.naturalHeight;   // 워터마크 우측 크롭
    const scale = Math.min(1, TARGET_W / cw);                  // (v5.4) 확대는 하지 않는다
    const c = document.createElement('canvas');
    c.width  = Math.round(cw * scale);
    c.height = Math.round(ch * scale);
    const ctx = c.getContext('2d');
    ctx.imageSmoothingEnabled = true; ctx.imageSmoothingQuality = 'high';   // (v5.4) 축소 화질 보존
    ctx.drawImage(im, 0, 0, cw, ch, 0, 0, c.width, c.height);   // 크롭 + 축소를 한 번에
    if (GRAIN > 0) {                                             // (v7.0) 단색 미세 노이즈 — 매끈한 AI 질감 완화 (캔버스가 0~255로 자동 클램프)
      const id = ctx.getImageData(0, 0, c.width, c.height), px = id.data;
      for (let p = 0; p < px.length; p += 4) { const n = (Math.random() + Math.random() - 1) * GRAIN; px[p] += n; px[p + 1] += n; px[p + 2] += n; }
      ctx.putImageData(id, 0, 0);
    }
    const blob = await new Promise(r => c.toBlob(r, 'image/webp', 0.85));
    window[KEYS[k]] = await new Promise(r => { const rd = new FileReader(); rd.onloadend = () => r(rd.result); rd.readAsDataURL(blob); });
    out.push(KEYS[k] + ':' + c.width + 'x' + c.height + ' ' + Math.round(blob.size / 1024) + 'KB');
  } catch (e) { out.push(KEYS[k] + ':ERR ' + e.message.slice(0, 60)); }
}
window._capDims = out.join(' | ');
window._capDims   // 전부 1100x689 이어야 정상 (2026-09-04 실측: 45/64/65/40KB · v7.1 그레인 기본 0)
```

- (v7.0) `PICK`·`KEYS`·STEP 6의 `SEND` 는 **촬영컷 슬롯만** 만든다. 설명컷 슬롯 번호는 비워 둔다 (예: 슬롯 1·3만 촬영컷이면 `['_imgHero', '_img1', '_img3']`)
- 이제 `window._img*` 는 **이미지 탭**에 있다. STEP 6의 `window.open(WP)` 과 postMessage 는 **이 탭에서** 실행한다 (Flow 그리드 탭이 아니다)
- 이미지 탭은 STEP 6-3 전송이 끝난 뒤 `tabs_close_mcp` 로 닫는다. 그리드 탭은 STEP 7.5 뒷정리 때 닫는다

**왜 1100인가 (900이 아니라)**: 리사이즈본은 WordPress가 자동 생성하는데, **원본이 1024px 미만이면 `large`(1024) 사이즈가 아예 만들어지지 않는다.** 900px로 줄이면 srcset 후보가 300/768/900만 남아 **2배 DPI 화면에서 눈에 띄게 뭉개진다.** 1100px는 ⓐ `large 1024` 생성을 보장하고 ⓑ 원본을 1226 대비 **약 25% 줄이며** ⓒ 아래 7-2의 srcset과 합쳐지면 1배속 독자에게는 768px본(약 35KB)만 전송된다 — 실전송량 기준 **60~80% 감소**다.
**용량을 더 줄여야 하면 `TARGET_W` 만 900으로 낮춘다.** 화질 손실을 감수하는 선택이므로 값을 바꿨다면 STEP 8에 명시한다.

⚠️ **인덱스 확인 필수.** 캡처 전에 아래로 그리드 순서를 한 번 찍어 **어느 인덱스가 어느 프롬프트의 산출인지** 대조한다 (새 이미지가 앞쪽에 쌓인다).

```javascript
Array.from(document.querySelectorAll('img')).filter(i => i.naturalWidth > 1000)
  .slice(0, 12).map((i, n) => n + ':' + i.naturalWidth + 'x' + i.naturalHeight).join(' ')
```

🚨 **(v5.5) 인덱스 대조에 `getBoundingClientRect()` 좌표를 쓰지 않는다 — 화면과 어긋난다.**
2026-08-25 실측: `innerWidth 1568 / dpr 1` 인데도 이미지 rect가 **`left:16` 과 `left:325` 단 두 값**(= 2열)으로 나왔다. 화면은 명백히 **4열**이었다. 좌표로 "몇 번째 칸인지"를 추론하면 **엉뚱한 이미지를 캡처한다.**

대신 **`outline` 마킹 1회**로 DOM 순서와 시각 순서가 일치하는지 눈으로 못 박는다. 호출 2개(마킹+스크린샷)면 끝나고, 이후 모든 인덱스를 신뢰할 수 있다.

```javascript
// (v5.5) 앞 4장에 색 테두리를 입힌다 — 0:빨강 1:연두 2:하늘 3:자홍
const all = Array.from(document.querySelectorAll('img')).filter(i => i.naturalWidth > 1000);
all.forEach((im, n) => {
  im.style.outline = '6px solid ' + (n===0?'red':n===1?'lime':n===2?'cyan':n===3?'magenta':'transparent');
  im.style.outlineOffset = '-6px';
});
'marked ' + all.length
```

- 이어서 스크린샷 1장을 찍어 **빨강이 좌상단 첫 칸인지** 확인한다. 일치하면 DOM 순서 = 시각 순서(좌→우, 위→아래)이므로 그대로 `PICK` 인덱스를 쓴다
- 캡처 코드(위 블록) 첫머리에서 `grid.forEach(i => { i.style.outline = 'none'; })` 로 테두리를 지운다. **테두리는 CSS이므로 `drawImage` 결과에는 들어가지 않지만**, 다음 스크린샷을 헷갈리지 않게 지우는 편이 낫다

🆕 **(v5.9) `outline` 마킹이 흔들리면 RGB 서명으로 쌍을 확정한다 (호출 1회 · 스크린샷 불필요).**
스크린샷 스케일이 뷰포트와 어긋나면 색 테두리조차 신뢰하기 어렵다. 이때는 **각 이미지를 8×5로 축소해 평균 RGB를 뽑는다.** 프롬프트가 다르면 색 온도가 확실히 갈리므로 **어느 인덱스가 어느 프롬프트의 산출인지 즉시 확정된다.**

```javascript
// (v5.9) 앞 8장의 평균 RGB 서명 — 프롬프트별 색 온도로 쌍을 가른다
const all = Array.from(document.querySelectorAll('img')).filter(i => i.naturalWidth > 1000);
const out = [];
for (let n = 0; n < 8; n++) {
  const im = all[n]; if (!im) { out.push(n + ':MISSING'); continue; }
  const c = document.createElement('canvas'); c.width = 8; c.height = 5;
  const x = c.getContext('2d'); x.drawImage(im, 0, 0, 8, 5);
  const d = x.getImageData(0, 0, 8, 5).data;
  let r = 0, g = 0, b = 0;
  for (let i = 0; i < d.length; i += 4) { r += d[i]; g += d[i + 1]; b += d[i + 2]; }
  const px = d.length / 4;
  out.push(n + ':rgb(' + Math.round(r / px) + ',' + Math.round(g / px) + ',' + Math.round(b / px) + ')');
}
out.join(' ')
```

- 2026-08-31 실측: 우편함 컷 `rgb(140,121,87)`·`rgb(114,93,68)`(따뜻한 갈색) vs 병원 창구 컷 `rgb(94,97,91)`·`rgb(106,108,104)`(중성 회색). **인접한 두 인덱스가 비슷한 값을 가지면 그 둘이 한 쌍**이다
- 이 값과 **투입 순서(최신이 인덱스 0, 마지막에 넣은 프롬프트가 앞)** 를 맞추면 좌표·레이아웃을 전혀 보지 않고 `PICK` 을 확정할 수 있다
- 쌍 안에서 어느 쪽을 채택할지는 **전체 스크린샷 1장**으로 판단한다 — RGB는 **쌍 식별용이지 품질 판정용이 아니다**
- 레이아웃 열 수는 창 크기에 따라 4열·5열로 바뀐다. `getBoundingClientRect()` 의 `top` 값이 같은 것끼리 한 행이므로, 행 구성이 궁금하면 rect를 **행 판정에만** 쓰고 **인덱스 확정에는 쓰지 않는다**

⛔ **(v6.1) v4.0의 "Flow는 동일 출처라 canvas taint가 없다"는 서술은 폐기한다.** 2026-09-04부터 페이지(`flow.google.com`)와 이미지(`flow-content.google`)의 출처가 다르다. 그리드 탭에서 `drawImage → toBlob` 을 시도하면 반드시 실패하므로 위 ⓐ→ⓑ 경로만 쓴다. RGB 서명(위)도 같은 이유로 **그리드 탭에서는 `getImageData` 가 taint 로 막힌다** — 서명이 필요하면 이미지 탭에서 URL 배열을 순회하며 같은 방식으로 뽑는다.

⛔ **(v5.1) 캡처가 끝날 때까지 그리드를 떠나지 않는다.** 주소창 navigate·새로고침은 `window._imgUrls`·`window._imgWin` 을 날린다. 에디터 진입은 SPA라 변수는 보존되지만 **복귀 시 그리드 재로딩 20여 초를 다시 내므로 금지**한다. (v6.1) 이미지 탭은 **별도 탭**이므로 이 규칙과 충돌하지 않는다.

---

### STEP 7: 글에 이미지 삽입·교체 및 저장

WP admin 탭에서 아래를 실행한다.

```javascript
// 1) 최신 content 가져오기 — (v3.4) context=edit 필수, rendered 폴백 금지
window._finalContent = null;
fetch('/wp-json/wp/v2/posts/POST_ID?context=edit&_fields=content,featured_media,status,date', {
  headers: {'X-WP-Nonce': window._nonce}
}).then(r => r.json())
  .then(d => {
    window._finalContent = d.content.raw;
    window._curFeatured  = d.featured_media;
    window._origStatus   = d.status;      // (v3.4) 저장 POST에 그대로 되돌려 넣는다
    window._origDate     = d.date;
  });
// 3~4초 대기 후 아래로 검증
```

```javascript
// 1.5) (v3.4 백포트 · 필수) raw 건강 검진 — 하나라도 어긋나면 저장하지 말고 STEP 3-1 복구 절차로
const c = window._finalContent;
'raw:' + (typeof c === 'string' ? 'ok len' + c.length : 'MISSING')
 + ' blocks:' + ((c||'').match(/<!-- wp:/g)||[]).length
 + ' ezToc:'  + ((c||'').match(/ez-toc-/g)||[]).length   // (2026-11-27) `[ez-toc]` 숏코드는 정상 — 렌더링 흔적만 센다
 + ' h2:'     + ((c||'').match(/<h2/g)||[]).length
 + ' status:' + window._origStatus + ' date:' + window._origDate + ' fm:' + window._curFeatured
```

⚠️ 삽입 위치(`window._insertPoints`)는 **이 시점의 `window._finalContent` 기준으로 다시 계산한다.** STEP 4에서 구한 인덱스는 그 사이 본문이 바뀌면 어긋난다.

🚨 **(v5.4) 삽입 `<img>` 에 `class="wp-image-{미디어ID}"` 와 `loading="lazy"` 를 반드시 넣는다. 이게 이 루틴 최대의 성능 결함이었다.**
WordPress의 `wp_filter_content_tags()` 는 **`wp-image-{ID}` 클래스가 붙은 img에만** `srcset`·`sizes` 를 자동 주입한다. 클래스가 없으면 WP가 만들어 둔 300/768/1024px 리사이즈본이 **하나도 쓰이지 않고 모든 독자가 원본을 통째로 내려받는다.**

> 2026-08-19 실측: 발행분 751·894·1095 전부 `srcset 0 / wp-image 클래스 0 / lazy 0`. Post 1175도 동일 — 표시 폭 728px 자리에 1226px 원본이 그대로 전송되고 있었다. **Flow 전환 이전부터 있던 결함**이며, v4.0의 해상도 증가가 이를 두 배로 키웠다.

```javascript
// 2) 역순으로 슬롯 삽입 (v7.3 — 촬영컷·정적은 <img>, 모션은 <video> figure · 뒤→앞 순서라 인덱스가 밀리지 않음)
// (v6.1) 촬영컷은 도착 순이 아니라 태그 순으로 — 6-3 하단 참조
window._byTag = {}; (window._uploadedIds || []).forEach(u => { const m = u.tag.match(/-(hero|\d)\.webp$/); window._byTag[m[1]] = u; });
// window._slotTypes = ['photo', 'motion', 'still']  (STEP 3-0 · v7.1)
// window._mv = {'2': {alt, mp4:{id,url}, poster:{id,url}}, '3': {alt, still:{id,url}}}  (STEP 3-10 ⑩, 키는 슬롯 번호)
// window._mvCap = {'2': '그림: …', '3': '그림: …'}
const pts = window._insertPoints;
const types = window._slotTypes || pts.map(() => 'photo');
let c = window._finalContent;
const skipped = [];
for (let i = pts.length - 1; i >= 0; i--) {
  const n = String(i + 1); let block = null;
  const cap = '\n  <figcaption style="font-size:13px;color:#777;margin-top:6px">' + ((window._mvCap || {})[n] || '') + '</figcaption>';
  const mv = (window._mv || {})[n];
  if (types[i] === 'motion') {                                    // (v7.3) MP4 + 포스터
    if (mv && mv.mp4 && mv.poster) block = '\n<figure class="ol-motion" style="margin:20px 0">\n  <video src="' + mv.mp4.url + '" poster="' + mv.poster.url + '" width="1280" height="720" autoplay muted loop playsinline preload="metadata" aria-label="' + mv.alt + '" style="width:100%;height:auto;display:block;border-radius:8px;"></video>' + cap + '\n</figure>\n';
  } else if (types[i] === 'still') {                              // (v7.3) 정적 WebP
    if (mv && mv.still) block = '\n<figure style="margin:20px 0">\n  <img class="wp-image-' + mv.still.id + '" loading="lazy" decoding="async" width="1280" height="720" style="width:100%;display:block;height:auto;border-radius:8px;" src="' + mv.still.url + '" alt="' + mv.alt + '" />' + cap + '\n</figure>\n';
  } else {
    const u = window._byTag[n];                              // (v5.4) id 필수 — srcset 주입의 열쇠
    if (u) block = '\n<figure style="margin:20px 0">\n  <img class="wp-image-' + u.id + '" loading="lazy" decoding="async" style="width:100%;display:block;height:auto;border-radius:8px;" src="' + u.url + '" alt="' + u.alt + '" />\n</figure>\n';
  }
  if (!block) { skipped.push(n + ':' + types[i]); continue; }
  c = c.slice(0, pts[i]) + block + c.slice(pts[i]);
}
window._newContent = c;
'inserted len:' + c.length + ' types:' + types.join(',') + ' skipped:' + (skipped.join(',') || 'none')
 + ' wpImgClass:' + ((c.match(/wp-image-\d+/g) || []).length)
 + ' olMotion:' + ((c.match(/class="ol-motion"/g) || []).length)
 + ' video:' + ((c.match(/<video[^>]*autoplay muted loop playsinline/g) || []).length)
```

ℹ️ **(v7.0) `skipped` 가 비어 있지 않으면** 그 슬롯은 비운 채 진행하고 STEP 8에 사유를 남긴다. 설명컷은 ⑦ `_mfCheck` PASS · ⑧ 렌더 확인 · ⑨ 프레임 육안 확인을 통과해 ⑩에서 업로드된 것만 삽입한다 (v7.3). (v7.4) ⑨-HF 슬롯은 ⑦·⑧·⑨ 대신 ⑨-HF 3 확인을 통과해 ⑩에서 업로드된 것을 삽입한다. 블록 에디터 글(`blocks` 가 2 이상)도 기존 촬영컷 figure와 같은 방식(블록 사이 raw HTML)으로 넣는다 — 블록 수는 변하지 않는다.

⚠️ **히어로(첫 화면 이미지)에는 `loading="lazy"` 를 붙이지 않는다.** LCP 요소를 지연 로딩하면 오히려 느려진다. 7-2.5의 스톡 교체 코드가 히어로를 다루므로 그쪽에서 `fetchpriority="high"` 를 넣는다.

```javascript
// 2.5) (v5.0) 기존 스톡 이미지 교체 — 첫 번째만 히어로, 나머지는 본문 이미지로 순차 교체
// ⛔ v4.0처럼 전부 히어로로 바꾸면 스톡이 2개인 글에서 같은 이미지가 본문에 두 번 박힌다
//    (2026-08-18 #88 Post 1160에서 실측 — [FEATURED_IMAGE_URL] 2곳)
// img 태그의 src와 alt만 바꾸고 나머지 마크업(제목 오버레이 등)은 유지한다
const hero = window._uploadedIds.find(u => u.tag && u.tag.includes('hero'));
const body = window._uploadedIds.filter(u => u.tag && !u.tag.includes('hero'));
if (hero) {
  let n = 0;
  window._newContent = window._newContent.replace(/<img[^>]*>/g, (tag) => {
    if (!/unsplash\.com|pexels\.com|pixabay\.com|FEATURED_IMAGE/.test(tag)) return tag;
    n++;
    const pick = (n === 1) ? hero : body[n - 2];   // 2번째부터는 본문 이미지를 순서대로 소비
    if (!pick) return tag;                          // 남는 이미지가 없으면 원본 유지 (플레이스홀더는 STEP 8에 보고)
    let t = tag.replace(/src="[^"]*"/, 'src="' + pick.url + '"');
    t = t.match(/alt="[^"]*"/) ? t.replace(/alt="[^"]*"/, 'alt="' + pick.alt + '"')
                               : t.replace('<img', '<img alt="' + pick.alt + '"');
    // (v5.4) wp-image 클래스 주입 — 기존 class 속성이 있으면 뒤에 덧붙인다
    t = t.match(/class="[^"]*"/) ? t.replace(/class="([^"]*)"/, 'class="$1 wp-image-' + pick.id + '"')
                                 : t.replace('<img', '<img class="wp-image-' + pick.id + '"');
    // (v5.4) 히어로는 LCP 요소다 — lazy 금지, 우선 로딩 지정
    if (n === 1) { if (!/fetchpriority=/.test(t)) t = t.replace('<img', '<img fetchpriority="high"'); }
    else if (!/loading=/.test(t)) { t = t.replace('<img', '<img loading="lazy" decoding="async"'); }
    return t;
  });
  window._stockReplaced = n;
  window._bodyUsedInReplace = Math.max(0, n - 1);  // STEP 4에서 삽입 대상에서 제외한 개수와 일치해야 한다
}
'stockReplaced:' + window._stockReplaced + ' (hero 1 + body ' + window._bodyUsedInReplace + ')'
 + ' newLen:' + window._newContent.length
 + ' leftover:' + (window._newContent.match(/FEATURED_IMAGE|unsplash\.com/g) || []).length
```

🆕 **(v5.5) 2.6) 히어로 헤더 오버레이 병합 — 제목이 '그냥 초록 박스'로 남지 않게 한다**

2026-08-25 Post 1278 사용자 지적: **"제목쪽이 그냥 초록색으로 되어 있다."**
원인은 Writer가 만든 본문 구조였다. 원래 이 사이트의 표준 헤더는 **히어로 이미지 위에 제목을 얹는 오버레이형 `<figure>`** 인데(아래 A), 그날 본문은 **초록 헤더 박스 + 그 아래 독립 히어로 `<figure>`** 로 쪼개져 있었다(아래 B). 7-2.5는 `<img>` 의 `src`·`alt` 만 갈아끼우므로 **B는 B인 채로 남는다** — 히어로를 아무리 잘 만들어도 제목 자리는 여전히 단색이다.

```html
<!-- A. 표준(목표) — v6.0 반응형 그리드 스택. position:absolute 를 쓰지 않는다 -->
<figure style="display:grid; margin:0 0 28px; border-radius:16px; overflow:hidden; background:#111;">
  <img class="wp-image-{ID}" fetchpriority="high" style="grid-area:1/1; width:100%; display:block; height:auto; align-self:start;" src="{HERO_URL}" alt="{ALT}" />
  <div style="grid-area:1/1; background:linear-gradient(180deg, rgba(0,0,0,.15) 0%, rgba(0,0,0,.72) 100%);"></div>
  <figcaption style="grid-area:1/1; align-self:end; padding:clamp(14px,3.6vw,26px) clamp(14px,3.2vw,24px); color:#fff;">
    <h1 style="font-size:clamp(16px,4.4vw,26px); line-height:1.35; font-weight:800; margin:0 0 8px; color:#fff;">{제목}</h1>
    <p style="margin:0; font-size:clamp(11px,2.9vw,13px); opacity:.85;">{날짜}</p>
  </figcaption>
</figure>

<!-- B. 결함형 — 색 헤더 박스 + 아래에 히어로가 따로 (이 구조를 A로 병합한다) -->

<!-- C. 舊 결함형(v5.5~v5.9) — 구조는 A인데 캡션이 position:absolute + 고정 26px.
     모바일에서 캡션이 이미지보다 커져 윗부분이 잘린다. 발견 즉시 A로 정규화한다 -->
```

⛔ **(2026-11-26) 메타 줄에는 날짜만 쓴다 — "읽는 시간 N분"을 넣지 않는다.** 글을 고치면 분량 표시가 실제와 어긋나고, 같은 모양의 줄이 모든 글에 반복되면 템플릿 흔적이 된다(자매 블로그 KoreaPlug는 애드센스 진단에서 같은 줄이 지적돼 금지 중). 날짜는 YMYL 글의 신뢰 신호이므로 유지하되, **실제로 내용을 고친 경우에만** 바꾼다. 기존 글은 일부러 찾아 고치지 않고, 아래 병합 절차로 그 글의 헤더를 A로 정규화할 때만 "· 읽는 시간 N분"을 함께 뺀다.

⛔ **(v6.0) `position:absolute` 캡션은 금지한다.** 절대 위치 캡션은 **자기 높이가 figure 높이에 반영되지 않으므로**, 좁은 화면에서 반드시 넘친다. 위 A의 그리드 스택은 행 높이가 `max(이미지, 캡션)` 이라 **figure가 캡션을 따라 커지고 넘침이 구조적으로 불가능**하다. 넘쳐서 생긴 여백은 그라디언트 `<div>`(기본 `stretch`)와 `figure{background:#111}` 이 덮으므로 흰 글자가 그대로 읽힌다.

⛔ **(v6.0) 히어로 제목·메타의 `font-size` 와 `padding` 은 반드시 `clamp()` 로 쓴다.** 고정 26px은 320px 화면에서 제목 65자를 **6줄**로 밀어내 캡션을 304px까지 키운다 (이미지는 180px). `clamp(16px,4.4vw,26px)` 이면 같은 제목이 **4줄·145px** 로 줄어 이미지 안에 들어간다. 데스크톱에서는 상한 26px에 걸려 **종전과 픽셀 단위로 동일**하다.

**판정과 병합 절차 (저장 전, 7-2.5 직후에 수행):**

```javascript
// (v5.5) 헤더 박스 + 독립 히어로 → 오버레이형 figure 하나로 병합
const hero2 = window._byTag ? window._byTag['hero'] : window._uploadedIds.find(u => /hero/.test(u.tag));
const d = document.createElement('div'); d.innerHTML = window._newContent;

// ① 제목·날짜를 담은 헤더 블록 찾기 — h1을 품고 있고 배경색이 지정된 첫 요소
const h1 = d.querySelector('h1');
const headerBox = h1 ? h1.closest('[style*="background"]') : null;
// ② 히어로 figure 찾기 — 방금 교체한 hero URL을 가진 img의 figure
const heroImg = hero2 ? d.querySelector('img[src="' + hero2.url + '"]') : null;
const heroFig = heroImg ? heroImg.closest('figure') : null;

window._headerMerge = {
  h1: !!h1, headerBox: !!headerBox, heroFig: !!heroFig,
  alreadyOverlay: !!(heroFig && heroFig.querySelector('h1'))     // 이미 A형이면 손대지 않는다
};
JSON.stringify(window._headerMerge)
```

- `alreadyOverlay: true` → **이미 표준 A형이다. 아무것도 하지 않는다.**
- `headerBox: true && heroFig: true && alreadyOverlay: false` → **B형이다. 아래로 병합한다.**
- `headerBox: false` → 테마가 제목을 출력하는 구조다. **병합하지 않고** STEP 8에 "헤더 박스 없음 — 병합 대상 아님"으로 남긴다

```javascript
// 병합 실행 — 헤더 박스의 제목·날짜를 히어로 figure 안으로 옮기고 헤더 박스는 제거한다
if (window._headerMerge.headerBox && window._headerMerge.heroFig && !window._headerMerge.alreadyOverlay) {
  const titleHtml = h1.outerHTML.replace(/<h1([^>]*)>/, '<h1 style="font-size:clamp(16px,4.4vw,26px); line-height:1.35; font-weight:800; margin:0 0 8px; color:#fff;">');
  const metaEl = headerBox.querySelector('p');
  const metaHtml = metaEl ? metaEl.outerHTML.replace(/<p([^>]*)>/, '<p style="margin:0; font-size:clamp(11px,2.9vw,13px); opacity:.85;">') : '';

  // (v6.0) 그리드 스택 — 세 자식을 같은 칸에 겹치고, 행 높이는 max(이미지, 캡션)이 된다
  heroFig.setAttribute('style', 'display:grid; margin:0 0 28px; border-radius:16px; overflow:hidden; background:#111;');
  heroImg.setAttribute('style', 'grid-area:1/1; width:100%; display:block; height:auto; align-self:start;');
  if (!/fetchpriority=/.test(heroImg.outerHTML)) heroImg.setAttribute('fetchpriority', 'high');
  heroImg.removeAttribute('loading');                       // 히어로는 LCP — lazy 금지

  // 기존 figcaption(회색 캡션)은 오버레이 캡션으로 대체한다
  const oldCap = heroFig.querySelector('figcaption');
  if (oldCap) oldCap.remove();

  const shade = document.createElement('div');
  shade.setAttribute('style', 'grid-area:1/1; background:linear-gradient(180deg, rgba(0,0,0,.15) 0%, rgba(0,0,0,.72) 100%);');
  heroFig.appendChild(shade);

  const cap = document.createElement('figcaption');
  cap.setAttribute('style', 'grid-area:1/1; align-self:end; padding:clamp(14px,3.6vw,26px) clamp(14px,3.2vw,24px); color:#fff;');
  cap.innerHTML = titleHtml + metaHtml;
  heroFig.appendChild(cap);

  // 히어로 figure를 헤더 박스 자리로 올리고, 헤더 박스를 제거한다
  headerBox.parentNode.insertBefore(heroFig, headerBox);
  headerBox.remove();

  window._newContent = d.innerHTML;
  window._headerMerged = true;
}
'merged:' + !!window._headerMerged
 + ' h1InFigure:' + ((window._newContent.match(/<figure[^>]*>[\s\S]*?<h1/g) || []).length)
 + ' newLen:' + window._newContent.length
```

⚠️ **병합 후 반드시 확인할 것**
- `h1InFigure` 가 **1** 이어야 한다. 0이면 제목이 figure 밖에 남은 것이고, 2 이상이면 h1이 중복 생성된 것이다
- `<h1>` 개수는 **병합 전후가 같아야 한다** (아래 2.9의 `h1Cnt` 항목)
- 히어로 `<img>` 에 `loading="lazy"` 가 남아 있으면 안 된다 (LCP 저하)
- 이 병합은 **총 이미지 수를 바꾸지 않는다** — 히어로를 옮겨 붙일 뿐이므로 상한 5장 계산과 무관하다

ℹ️ **근본 원인은 Writer 루틴의 헤더 템플릿이다.** 이 조항은 사후 교정이므로, B형이 **2회 이상 연속으로 감지되면** STEP 8에 "Writer 헤더 템플릿 점검 필요"를 🔴로 올린다.

🆕 **2.6b) (v6.0) 반응형 정규화 — 병합 여부와 무관하게 매번 수행한다**

`alreadyOverlay: true` 로 병합을 건너뛴 글에도 **舊 절대위치 캡션(C형)이 그대로 남아 있을 수 있다.** 그래서 반응형 스타일 적용은 병합의 일부가 아니라 **독립된 정규화 단계**로 항상 돌린다.

```javascript
// (v6.0) 히어로 figure를 반응형 그리드 스택으로 정규화한다 — A형·B형 병합분·C형 모두에 적용
const d2 = document.createElement('div'); d2.innerHTML = window._newContent;
const hf = Array.from(d2.querySelectorAll('figure')).find(f => f.querySelector('figcaption h1'));
window._norm = 'no-hero';
if (hf) {
  const im = hf.querySelector('img');
  const cp = hf.querySelector('figcaption');
  const t1 = cp.querySelector('h1');
  const mp = cp.querySelector('p');
  let sh = Array.from(hf.children).find(x => x.tagName === 'DIV');
  if (!sh) { sh = document.createElement('div'); hf.insertBefore(sh, cp); }   // 그라디언트가 없던 글 보강
  hf.setAttribute('style', 'display:grid; margin:0 0 28px; border-radius:16px; overflow:hidden; background:#111;');
  im.setAttribute('style', 'grid-area:1/1; width:100%; display:block; height:auto; align-self:start;');
  im.removeAttribute('loading');
  if (!/fetchpriority=/.test(im.outerHTML)) im.setAttribute('fetchpriority', 'high');
  sh.setAttribute('style', 'grid-area:1/1; background:linear-gradient(180deg, rgba(0,0,0,.15) 0%, rgba(0,0,0,.72) 100%);');
  cp.setAttribute('style', 'grid-area:1/1; align-self:end; padding:clamp(14px,3.6vw,26px) clamp(14px,3.2vw,24px); color:#fff;');
  t1.setAttribute('style', 'font-size:clamp(16px,4.4vw,26px); line-height:1.35; font-weight:800; margin:0 0 8px; color:#fff;');
  if (mp) mp.setAttribute('style', 'margin:0; font-size:clamp(11px,2.9vw,13px); opacity:.85;');
  window._newContent = d2.innerHTML;
  window._norm = 'ok';
}
window._norm
 + ' gridArea:' + ((window._newContent.match(/grid-area:1\/1/g) || []).length)      // 히어로 있으면 3
 + ' clamp:' + ((window._newContent.match(/clamp\(/g) || []).length)                // 히어로 있으면 4
 + ' absCap:' + ((window._newContent.match(/<figcaption[^>]*position\s*:\s*absolute/g) || []).length)  // 0이어야 함
```

- **`gridArea` 3 · `clamp` 4 · `absCap` 0** 이 정상값이다. 하나라도 어긋나면 저장하지 않는다
- 이 단계는 **이미지 개수·본문 텍스트·h1 개수를 바꾸지 않는다** — 스타일 속성만 덮어쓴다
- 그라디언트 `<div>` 가 없던 옛 글에는 **한 개 삽입**되므로 `<div>` 카운트만 +1 될 수 있다. `_evGuard` 의 `imgTags`·`h1Cnt`·`figPair` 는 그대로여야 한다

```javascript
// 2.9) 저장 전 불가침 검증 (v3.4 백포트 — 필수)
const before = window._finalContent, after = window._newContent;
const cnt = (s, re) => (s.match(re) || []).length;
window._evGuard = {
  evClass: cnt(before, /evidence-capture/g) + '->' + cnt(after, /evidence-capture/g),  // 좌우 같아야 함
  evName:  cnt(before, /\/evidence-/g)      + '->' + cnt(after, /\/evidence-/g),       // 좌우 같아야 함
  pubSrc:  cnt(before, /go[-_.]kr/g)        + '->' + cnt(after, /go[-_.]kr/g),         // 좌우 같아야 함
  blocks:  cnt(before, /<!-- wp:/g)         + '->' + cnt(after, /<!-- wp:/g),          // 좌우 같아야 함
  ezToc:   cnt(before, /ez-toc-/g)          + '->' + cnt(after, /ez-toc-/g),           // 양쪽 다 0이어야 함 (렌더링 흔적)
  tocSc:   cnt(before, /\[ez-toc\]/g)      + '->' + cnt(after, /\[ez-toc\]/g),       // (2026-11-27) 목차 숏코드 — 좌우 같아야 함(보통 1->1)
  h2:      cnt(before, /<h2/g)              + '->' + cnt(after, /<h2/g),               // 좌우 같아야 함
  h3:      cnt(before, /<h3/g)              + '->' + cnt(after, /<h3/g),               // 좌우 같아야 함
  table:   cnt(before, /<table/g)           + '->' + cnt(after, /<table/g),            // 좌우 같아야 함
  figPair: cnt(after, /<figure/g)           + '/'  + cnt(after, /<\/figure>/g),        // 짝이 맞아야 함
  imgTags: cnt(before, /<img/g)             + '->' + cnt(after, /<img/g),
  stock:   cnt(before, /unsplash\.com|FEATURED_IMAGE/g) + '->' + cnt(after, /unsplash\.com|FEATURED_IMAGE/g), // (v5.0) 교체 시 →0
  dupImg:  (() => { const s = (after.match(/src="[^"]*"/g) || []); return s.length - new Set(s).size; })(),   // (v5.0) 0이어야 함
  noAlt:   cnt(after, /<img(?![^>]*alt=)/g),                                           // 0이어야 함
  wpImgCls:cnt(before, /wp-image-\d+/g) + '->' + cnt(after, /wp-image-\d+/g),          // (v5.4) 이번에 넣은 이미지 수만큼 늘어야 함
  noWpCls: (() => { const t = after.match(/<img[^>]*>/g) || [];                        // (v5.4) 0이어야 함
             return t.filter(x => /0and1life-/.test(x) && !/wp-image-\d+/.test(x)).length; })(),
  lazyCnt: cnt(after, /loading="lazy"/g),                                              // (v5.4) 히어로 제외 본문 이미지 수와 같아야 함
  h1Cnt:   cnt(before, /<h1/g) + '->' + cnt(after, /<h1/g),                            // (v5.5) 좌우 같아야 함 (헤더 병합해도 h1은 1개)
  h1InFig: (after.match(/<figure[^>]*>[\s\S]*?<h1/g) || []).length,                    // (v5.5) 병합했으면 1, 안 했으면 0
  heroLazy:(() => { const t = after.match(/<img[^>]*>/g) || [];                        // (v5.5) 0이어야 함 — 히어로에 lazy 금지
             return t.filter(x => /fetchpriority="high"/.test(x) && /loading="lazy"/.test(x)).length; })(),
  absCap:  cnt(after, /<figcaption[^>]*position\s*:\s*absolute/g),                   // (v6.0) 0이어야 함
  gridArea:cnt(after, /grid-area:1\/1/g),                                            // (v6.0) 히어로 있으면 3
  clampCnt:cnt(after, /clamp\(/g),                                                   // (v6.0) 히어로 있으면 4
  fixed26: cnt(after, /font-size:26px/g),                                            // (v6.0) 0이어야 함 — 고정 26px 잔존
  olMotion: cnt(before, /class="ol-motion"/g) + '->' + cnt(after, /class="ol-motion"/g),   // (v7.3) 이번 모션 슬롯 수만큼 늘어야 함
  videoOk: (after.match(/<video[^>]*>/g) || []).filter(x => !/autoplay/.test(x) || !/muted/.test(x) || !/playsinline/.test(x) || !/poster="/.test(x)).length, // (v7.3) 0이어야 함
  svgAdded: cnt(after, /<svg/g) - cnt(before, /<svg/g)          // (v7.3) 0이어야 함 — 인라인 SVG를 새로 넣지 않는다
};
Object.entries(window._evGuard).map(([k, v]) => k + ': ' + v).join('\n')
```

⛔ 위 검증에서 하나라도 어긋나면 **저장하지 않는다.** 원인을 해결한 뒤 다시 만든다.
🆕 **(v7.3) `svgAdded` · `videoOk` 가 0이 아니거나 `olMotion` 증가분이 이번 모션 슬롯 수와 다르면 저장 금지.** 정적 제작컷은 일반 이미지라 `wpImgCls`·`noWpCls` 규칙을 그대로 따른다.
🆕 **(v5.4) `noWpCls` 가 0이 아니면 그 이미지는 srcset을 못 받는다** — 클래스 주입이 빠진 것이므로 저장 금지. `wpImgCls` 증가분이 이번에 넣은 이미지 수와 다른 경우도 마찬가지다.
🆕 **(v5.0) `dupImg` 가 0이 아니면 같은 이미지가 본문에 두 번 들어간 것이다** — STEP 7-2.5의 순차 교체가 제대로 돌지 않았다는 뜻이므로 저장 금지. `stock` 이 →0이 아니면 교체되지 않은 플레이스홀더가 남은 것이다.
🚨 **(v6.0) `absCap` 또는 `fixed26` 이 0이 아니면 저장 금지.** 전자는 절대위치 캡션이, 후자는 고정 26px 폰트가 남아 있다는 뜻이고 **둘 다 모바일에서 제목이 잘리는 원인**이다. 히어로가 있는 글이라면 `gridArea` 는 **3**, `clampCnt` 는 **4** 여야 한다 (히어로가 없는 글은 둘 다 0).

🆕 **(v5.5) `h1Cnt` 좌우가 다르거나 `heroLazy` 가 0이 아니면 저장 금지.** 전자는 헤더 병합이 제목을 잃거나 복제한 것이고, 후자는 LCP 요소에 지연 로딩이 붙은 것이다. `h1InFig` 는 병합을 수행했으면 **1**, `alreadyOverlay`/`headerBox 없음` 으로 건너뛰었으면 **0 또는 1** 이면 정상이다.

```javascript
// 3) content 저장 — (v3.4) status를 명시 동봉해 상태 전환을 막는다
window._saveResult = null;
fetch('/wp-json/wp/v2/posts/POST_ID', {
  method: 'POST',
  headers: {'X-WP-Nonce': window._nonce, 'Content-Type': 'application/json'},
  body: JSON.stringify({content: window._newContent, status: window._origStatus})
}).then(r => r.json())
  .then(d => { window._saveResult = {id: d.id, status: d.status, fm: d.featured_media}; });
// 6초 대기 후 확인 — status가 window._origStatus와 같아야 한다
```

🚨 **(v3.4 백포트) 상태 전환 방지 — 이 조항을 어기면 사용자 지시 위반이다.**
글의 `post_date` 가 미래이면, `content` 만 POST해도 WP가 `draft` → **`future`(예약발행)** 로 스스로 승격시킨다. 그래서 **모든 저장 POST의 body에 `status: window._origStatus` 를 반드시 포함**한다. 그럼에도 응답 `status` 가 원래 값과 다르면 **즉시 되돌린다**:

```javascript
// 상태가 바뀌었을 때만 실행 — 원래 상태로 복구
fetch('/wp-json/wp/v2/posts/POST_ID', {
  method: 'POST',
  headers: {'X-WP-Nonce': window._nonce, 'Content-Type': 'application/json'},
  body: JSON.stringify({status: window._origStatus})
}).then(r => r.json()).then(d => { window._restore = 'status:' + d.status; });
```

복구 사실은 STEP 8 보고에 **반드시 명시**한다.

```javascript
// 3.5) (v7.3) 저장 후 모션 생존 확인 — 모션을 넣은 회차에는 필수. WP가 <video> 속성을 걸러내지 않았는지 raw를 다시 읽어 본다
const saved = await fetch('/wp-json/wp/v2/posts/POST_ID?context=edit&_fields=content,status', {headers: {'X-WP-Nonce': window._nonce}}).then(r => r.json());
const cnt2 = (s, re) => (s.match(re) || []).length;
const A = window._newContent, B = saved.content.raw;
'video:' + cnt2(A, /<video[^>]*autoplay muted loop playsinline/g) + '->' + cnt2(B, /<video[^>]*autoplay muted loop playsinline/g)
 + ' olMotion:' + cnt2(A, /class="ol-motion"/g) + '->' + cnt2(B, /class="ol-motion"/g)
 + ' poster:' + cnt2(A, /poster="/g) + '->' + cnt2(B, /poster="/g)
 + ' same:' + (A === B) + ' status:' + saved.status
```

- 세 항목 모두 좌우가 같아야 한다. `same:false` 여도 개수가 같으면 WP의 공백 정규화일 뿐이므로 정상이다
- **줄어들었다면 WP가 `<video>` 속성을 걸러낸 것이다.** 즉시 모션 figure 자리를 포스터 WebP `<img>` figure로 바꿔 `status: window._origStatus` 와 함께 다시 저장하고, STEP 8에 🔴 「모션 저장 실패 — video 필터링」으로 보고한다

```javascript
// 4) 대표이미지(featured image) 설정 — (v3.4) status 동봉. 실패해도 전체 태스크는 중단하지 않음
window._featuredResult = 'pending';
const heroUp = window._uploadedIds.find(u => u.tag && u.tag.includes('hero'));
const featuredId = heroUp ? heroUp.id : window._uploadedIds[window._featuredImgIndex ?? 0]?.id;
if (featuredId && window._curFeatured === 0) {          // 이미 지정돼 있으면 덮어쓰지 않는다
  fetch('/wp-json/wp/v2/posts/POST_ID', {
    method: 'POST',
    headers: {'X-WP-Nonce': window._nonce, 'Content-Type': 'application/json'},
    body: JSON.stringify({featured_media: featuredId, status: window._origStatus})
  }).then(r => r.json())
    .then(d => { window._featuredResult = (d.featured_media === featuredId)
      ? 'ok: mediaId=' + featuredId + ' status=' + d.status
      : 'failed: ' + JSON.stringify(d).substring(0, 100); })
    .catch(err => { window._featuredResult = 'error: ' + err.message; });
} else if (window._curFeatured !== 0) {
  window._featuredResult = 'skipped: already set (' + window._curFeatured + ')';
} else {
  window._featuredResult = 'skipped: uploadedIds not ready';
}
// 4초 대기 후 window._featuredResult 확인
```

⚠️ 이미 대표이미지가 지정된 글(`featured_media !== 0`)에 본문 이미지만 보충하는 경우에는 **대표이미지를 덮어쓰지 않는다.**

---
