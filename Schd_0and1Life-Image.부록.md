# 0and1Life 이미지 루틴 — 부록 (참조 전용 · v7.5 원문 보존)

> 이 파일은 **실행 본문 `Schd_0and1Life-Image.md`(v8.0)가 가리킬 때만** 해당 절을 찾아 읽는다. 통째로 읽지 않는다.
> 본문과 이 부록이 다르면 **본문이 우선**이다. 아래 원문은 v7.5 시점 그대로이며 실측 사례·옛 버전 이력을 담고 있다.

## 찾아보기 (본문 § → grep 패턴)

| 본문 표기 | grep 패턴 | 내용 |
|---|---|---|
| §실행 환경 공통 | `실행 환경 공통` | 브리지 모드(device_bash 없음) 수행법 |
| §STEP 1 | `^### STEP 1` | Notion 보조 확인, WP 세션 만료 |
| §3-1 | `^#### 3-1` | raw 오염 검진·리비전 복구 |
| §3-2 / §3-6 | `^#### 3-2\|^#### 3-6` | 장면 설계 원칙·나쁜 예/좋은 예 |
| §3-9 | `^#### 3-9` | 실물 이미지 원칙(v5.8) |
| §3-10 | `^#### 3-10` | 설명컷 SVG·HF 제작·검증·렌더·업로드(⑥~⑪) |
| §5-1 | `^#### 5-1` | Flow 설정 패널·모델 선택·x2 교정 |
| §5-2 / §5-3 | `^#### 5-2\|^#### 5-3` | 투입·폴링 장애 사례 |
| §5-5 | `^#### 5-5` | 교차 출처일 때 이미지 탭 캡처 경로, RGB 서명 |
| §7-2.6 / §7-2.6b | `2.6) 히어로\|2.6b)` | 헤더 B형 병합, C형 반응형 정규화 |
| §7.5 | `^### STEP 7.5` | 모션 206/ftyp 확인 등 상세 검증 |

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

### 목적

Notion 글 현황 테이블에서 오늘 날짜에 draft된 WordPress 글을 찾아, **데코 이미지(촬영컷+설명컷)가 2장 미만인 글**(v7.5 — 종전 3장)에 이미지를 채운다. 이미지는 두 종류다 (v7.0).

- **촬영컷(photo)**: 사람이 휴대폰으로 실제로 찍을 수 있는 장면. **Google Flow(Nano Banana Pro 우선 · 0크레딧일 때만, 아니면 Nano Banana 2)** 로 '실제로 찍은 사진'처럼 생성해 WebP로 업로드한다. 히어로는 항상 촬영컷이다.
- **설명컷(motion)**: 수치 비교·계산 흐름·조건 분기·타임라인·체크리스트처럼 사진으로 찍을 수 없는 내용. **Claude가 직접 그려**(SVG를 설계 원본으로 사용) **모션은 MP4 + 포스터 WebP, 정적은 WebP로 렌더해 WP 미디어에 업로드**한 뒤 본문에 넣는다 (v7.3 — 인라인 SVG는 본문에 넣지 않는다).

단, **증빙+데코+스톡 합계가 3장(히어로 포함)을 넘지 않는 범위**에서만 채운다 (v7.5 — 종전 5장. 생성 수를 2→1장으로 자동 감축). 기존에 무관한 스톡(Unsplash 등) 이미지가 들어가 있으면 함께 교체한다. **비용이 드는 도구(유료 모델·크레딧 차감 옵션·유료 생성 서비스)는 쓰지 않는다** (2026-10-02 사용자 지시).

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

### STEP 2: WordPress에서 해당 글 확인

Chrome MCP로 새 탭을 열고 `https://0and1life.com/wp-admin/media-new.php` 로 이동한다 (로그인 상태 필수).

⚠️ **(v3.4 백포트) `/wp-admin/` 대시보드는 간헐적으로 자체 리다이렉트를 일으켜 window 변수를 날린다** (2026-08-12 실측: `index.php` → `edit-comments.php`). 장시간 window 상태를 유지해야 하는 이 루틴은 **처음부터 `media-new.php` 에서 작업한다.**

⚠️ `media-new.php` 에는 `wpApiSettings` 가 정의되어 있지 않다. REST nonce를 먼저 확보해 `window._nonce` 에 담고, 이후 모든 fetch에서 이 값을 쓴다:

```javascript
const s = Array.from(document.querySelectorAll('script:not([src])')).map(x => x.textContent).join('\n');
const m = s.match(/apiFetch\.createNonceMiddleware\(\s*["']([a-f0-9]+)["']/);
window._nonce = m ? m[1] : (window.wpApiSettings ? wpApiSettings.nonce : null);
'url:' + location.pathname + ' nonce:' + (window._nonce ? 'ok' : 'MISSING')
```

⛔ **(v3.4 백포트) 본문을 읽는 모든 fetch에 `context=edit` 를 반드시 붙인다.** 붙이지 않으면 `content.raw` 가 응답에 없어 `|| content.rendered` 폴백이 발동하고, 이후 저장 단계에서 **렌더링된 HTML이 원본 본문을 덮어쓴다.**

`status=any` 와 `context=edit` 가 **둘 다** 필요하다.

```javascript
window._postData = null;
fetch('/wp-json/wp/v2/posts?search=TITLE_KEYWORD&per_page=5&status=any&context=edit&_fields=id,title,status,content,date,featured_media,slug', {
  headers: {'X-WP-Nonce': window._nonce}
}).then(r => r.json())
  .then(d => { window._postData = d; });
// 2~3초 대기 후 확인
```

ℹ️ Post ID를 이미 알고 있으면 `search=` 대신 `include[]=ID1&include[]=ID2` 로 여러 건을 한 번에 가져올 수 있다.

```javascript
// (v3.4 백포트 · 필수) raw 확보 검증 — raw가 없으면 여기서 중단한다
window._postData.map(p => p.id + ' | ' + p.status + ' | ' + p.date + ' | fm:' + p.featured_media + ' | ' + p.slug
  + ' | raw:' + (p.content && typeof p.content.raw === 'string' ? 'ok len' + p.content.raw.length : 'RAW-MISSING')).join('\n')
```

⛔ 하나라도 `RAW-MISSING` 이면 **더 진행하지 않는다.** nonce 권한 또는 `context=edit` 누락 문제이므로, 원인을 해결한 뒤 재실행한다. rendered 폴백으로 진행하는 것은 금지한다.

(v3.2 백포트) 분류는 정규식을 본문 전체에 훑는 방식이 아니라, **이미지 하나씩 DOM으로 열어 8단계 우선순위**로 판정한다. 판정 근거(`why`)를 이미지별로 남겨 오분류를 사후 추적할 수 있게 한다.

```javascript
window._cls = window._postData.map(p => {
  const html = p.content.raw;                 // (v3.4) rendered 폴백 제거 — raw만 사용
  const div = document.createElement('div'); div.innerHTML = html;

  const evClassRe = /evidence-capture/i;                                      // ① figure 클래스 (v1.28 표준)
  const evNameRe  = /^evidence-/i;                                            // ② 파일명 prefix (v1.28 표준)
  const stockRe   = /unsplash\.com|pexels\.com|pixabay\.com|FEATURED_IMAGE/i;  // ③ 스톡·플레이스홀더
  const genNameRe = /^(0and1life|koreaplug)-/i;                               // ④ 이 루틴이 만든 생성 이미지
  const evCapRe   = /Captured\s*\d{4}\s*[-.\/]\s*\d{1,2}\s*[-.\/]\s*\d{1,2}/i; // ⑤ figcaption 촬영일 (레거시)
  const evSrcRe   = /(go[-_.]kr|korea[-_.]kr|kosis|hometax|work24|price[-_.]go)/i; // ⑥ 공공 출처 도메인 흔적 (레거시)
  const evAltRe   = /(캡처|캡쳐|스크린샷|Captured|Screenshot|조회한|조회 결과|확인한|고지서|명세서|모의계산)/i; // ⑦ alt 단서 (레거시)
  const wpSizeRe  = /-\d{2,4}x\d{2,4}\.(jpe?g|png|webp|gif)$/i;               // ⑧ WP 리사이즈본 파일명 (v6.2)
  const photoRe   = /\.(jpe?g|png|gif)$/i;                                    // ⑧ 비-webp 일반 사진 (v6.2)

  let evidence = 0, stock = 0, deco = 0;
  const detail = [], unknown = [];
  // (v7.0) 설명컷 중 <img>가 아닌 것은 따로 센다 — 데코로 계산한다
  // (v7.3) MP4 모션 figure(ol-motion)를 센다. 舊 인라인 SVG(motion-figure)도 남아 있을 수 있어 함께 센다
  const motion = div.querySelectorAll('figure.ol-motion, figure.motion-figure').length;

  for (const img of Array.from(div.querySelectorAll('img'))) {
    const src  = img.getAttribute('src') || '';
    const base = (src.split('/').pop() || '').split('?')[0];
    const alt  = img.getAttribute('alt') || '';
    const fig  = img.closest('figure');
    const capEl = fig ? fig.querySelector('figcaption') : null;
    const cap  = capEl ? capEl.textContent : '';
    const cl   = fig ? (fig.getAttribute('class') || '') : '';

    let k, why;
    if      (evClassRe.test(cl))   { k = 'evidence'; why = 'figure.class'; }
    else if (evNameRe.test(base))  { k = 'evidence'; why = 'filename'; }
    else if (stockRe.test(src))    { k = 'stock';    why = 'stock'; }
    else if (genNameRe.test(base)) { k = 'deco';     why = 'gen-prefix'; }
    else if (evCapRe.test(cap))    { k = 'evidence'; why = 'figcaption'; }
    else if (evSrcRe.test(base))   { k = 'evidence'; why = 'public-src'; }
    else if (evAltRe.test(alt))    { k = 'evidence'; why = 'alt-cue'; }
    else if (wpSizeRe.test(base) || photoRe.test(base))
                                   { k = 'deco';     why = 'legacy-photo'; }   // ⑧ (v6.2) 마커 없는 옛 사진 = 데코 확정
    else                           { k = 'deco';     why = 'UNKNOWN'; unknown.push(base); }

    if (k === 'evidence') evidence++; else if (k === 'stock') stock++; else deco++;
    detail.push(base.slice(0, 44).replace(/[?&=]/g, '_') + ' => ' + k + ' [' + why + ']');
  }

  deco += motion;                             // (v7.0) 설명컷도 데코 — 재실행 시 중복 삽입을 막는다
  // (v6.2) 스톡을 총량에 포함한다 — 스톡은 히어로로 교체되면서 데코가 되므로 상한 계산에 반드시 들어가야 한다
  // (v7.5) 네이버 모바일 포맷 — 데코 목표 2(히어로+본문 1), 총량 3. 종전: deco >= 3 ? 0 : min(3 - deco, 5 - evidence - deco - stock)
  const genCount = deco >= 2 ? 0 : Math.max(0, Math.min(2 - deco, 3 - evidence - deco - stock));
  return {id: p.id, title: p.title.raw || p.title.rendered, status: p.status, date: p.date, fm: p.featured_media, slug: p.slug,
          evidence, stock, deco, motion, genCount, hasStockImg: stock > 0, unknown, detail};
});
window._cls.map(c => c.id + ' st:' + c.status + ' fm:' + c.fm + ' ev:' + c.evidence + ' stk:' + c.stock + ' deco:' + c.deco + '(mot' + c.motion + ')' + ' gen:' + c.genCount + ' unk:' + c.unknown.length).join('\n')
```

⚠️ (v3.3 백포트) `javascript_tool` 의 반환 문자열에 이미지 URL·쿼리스트링이 그대로 섞이면 **`[BLOCKED: Cookie/query string data]`** 로 출력 전체가 막힌다. 결과를 읽을 때는 한 번에 전부 찍지 말고 ⓐ 집계값만(`ev/st/deco/gen/unk`) 먼저, ⓑ `detail` 은 글 단위로 나눠서, ⓒ 파일명에서 `?&=` 를 치환하거나 공통 prefix를 축약해 출력한다. `.replace(/<img[^>]*>/g,'[IMG]')` 같은 치환도 **원본 문자열에 URL이 남아 있으면 소용없다** — 반드시 파일명만 잘라서 출력할 것.

ℹ️ **(v4.0) 본문 텍스트를 읽을 때도 같은 차단이 걸린다.** 본문에서 링크·이미지를 제거해도 `<a href>` 의 URL이 textContent에 남으면 막히므로, `https?:\/\/\S+` 를 공백으로 치환하고 `[?&=]` 를 제거한 뒤 출력한다.

우선순위를 이 순서로 고정한 이유: 표준 마커(①②)가 있으면 그것이 가장 확실한 근거이므로 먼저 본다. 스톡(③)은 호스트로 확정된다. 이 루틴이 직접 만든 이미지(④)는 파일명 prefix로 확실히 데코이므로, 레거시 추정 규칙(⑤⑥⑦)이 이를 잘못 증빙으로 끌고 가지 않도록 **레거시 규칙보다 먼저** 판정한다. ⑤⑥⑦은 마커가 없는 옛 글에만 적용되는 폴백이다.

🆕 **(v6.2) ⑧단계 신설 — 마커 없는 옛 사진을 데코로 확정해 `unknown`을 줄인다.**
증빙 캡처는 이 루틴과 Draft 루틴 모두 **`.webp`** 로만 만든다. 반대로 **`-225x300.jpg` 같은 WP 리사이즈본 파일명이나 `.jpg`/`.png`/`.gif` 원본은 사람이 올린 사진**이고, 증빙이라면 ①②⑤⑥⑦ 중 하나에는 반드시 걸린다. 그러므로 여기까지 내려온 비-webp 파일은 **데코로 확정**해도 안전하다.

> 2026-09-08 실측(Post 721 「챗GPT 다이어트 식단」): 음식 사진 5장(`chatgpt-diet-meal-prep.webp`, `fuites-225x300.jpg`, `fresh-carrot-225x300.jpg` 등)이 전부 `UNKNOWN`으로 떨어져 수동 확인을 유발했다. 확인 결과는 **5장 모두 데코**였다 — 즉 사람이 볼 필요가 없던 건이다. ⑧단계를 넣으면 `.jpg` 2장이 자동 확정되고, 남는 `.webp` 3장만 사람이 본다.

⚠️ **⑧단계는 `.webp` 를 건드리지 않는다.** webp는 증빙일 수도 생성물일 수도 있어 판단이 갈리므로, 여전히 `UNKNOWN`으로 남겨 사람이 본다. 자동 확정 범위를 여기서 더 넓히지 않는다.

⛔ **(v3.2 백포트) `unknown`이 비어 있지 않으면 genCount 값과 무관하게 즉시 skip하지 않는다.** `unknown`에 잡힌 이미지는 자동 판정이 실패한 것이다. 본문에서 해당 `<figure>`를 직접 열어 figcaption에 출처 기관·`Captured YYYY-MM-DD`가 있는지, 화면 캡처처럼 보이는지 눈으로 확인한 뒤 증빙/데코를 손으로 확정하고 **genCount를 다시 계산한 다음** 진행 여부를 정한다. 확인 결과는 STEP 8 보고에 이미지별로 남긴다.

> 이 가드가 필요한 이유 (2026-08-04 0and1Life 실측): #70(Post 894)은 증빙 2장이 데코로 오분류돼 genCount 0으로 계산됐고, 그 자리에서 종료되는 바람에 "애매하면 사람이 확인한다"는 아래 단계까지 **도달조차 하지 못했다.** 자동 분류가 틀렸다고 말할 기회 없이 skip된 것이 문제의 핵심이었다.

⛔ **(v3.4 백포트) Notion에 대상 행이 있는데 WP 검색 결과가 0건이면 '미배포'로 판정하고 즉시 종료한다.** 배포 루틴이 아직 글을 올리지 못한 상태이므로 이미지 생성·업로드를 일절 수행하지 않는다. 보고에 ① 미배포로 판정된 글 번호·제목·예상 slug ② WP 최신 수정 글의 날짜 ③ "배포 루틴 재실행 후 이 루틴을 다시 돌리면 자동으로 따라잡는다"는 안내를 남긴다.

- **(v7.0) `genCount` 는 촬영컷+설명컷을 합친 '본문 새 슬롯 수'다.** 어느 슬롯을 설명컷으로 할지는 STEP 3-0에서 정한다
- **genCount가 0이면 본문 삽입을 skip하고 종료** (단, `hasStockImg: true`면 스톡 이미지 교체만 수행 — 교체는 총량을 늘리지 않으므로 상한과 무관). `unknown`이 있으면 위 가드를 먼저 수행한 뒤 판단한다.
- genCount가 1~2장이면 그 수만큼만 생성·삽입한다. 우선순위: **이미지 1(도입 훅) → 이미지 3(결론 시각화) → 이미지 2(중반 클로즈업)** — 증빙 캡처가 이미 있는 글에서는 중반 클로즈업의 역할을 증빙이 대신한다.
- **증빙 캡처는 절대 건드리지 않는다**: 교체·이동·삭제 금지, 삽입 위치가 증빙 figure 내부에 떨어지면 직전 헤딩 바로 앞으로 옮긴다.
- `hasStockImg: true`면 **히어로 교체용 이미지 1장을 추가 생성**한다 (총 생성 = `genCount` + 1장). 이 히어로 이미지는 STEP 7-2.5에서 기존 스톡 이미지의 src/alt를 교체하는 데 사용하고, 대표이미지로도 설정한다.

🚨 **(v6.2) `genCount` 는 '본문에 새로 삽입할 장수'이고, 히어로는 그 바깥의 별도 1장이다.** 그래서 STEP 2의 공식이 **스톡을 총량에서 빼야** 최종 합계가 상한 5장에 맞는다. 舊 공식(`5 - evidence - deco`)은 스톡을 세지 않아 상한을 넘겼다.

> 2026-09-08 실측(Post 1626 「전세보증보험 집주인 거절」): `ev 2 / stk 1 / deco 0`.
> - 舊 공식 → `genCount 3` + 히어로 1 = 데코 4 + 증빙 2 = **총 6장 (상한 초과)**
> - 新 공식 → `genCount = min(3-0, 5-2-0-1) = 2` + 히어로 1 = 데코 3 + 증빙 2 = **총 5장 (정확)**
>
> 그날은 이 결함을 실행 중에 발견해 손으로 3→2로 줄여 회피했다. v6.2부터는 공식이 알아서 맞춘다.

⚠️ **자가 점검(생성 전 필수)**: `evidence + deco + stock + genCount + (hasStockImg ? 0 : 0)` 가 아니라, **최종 총량 = `evidence` + `deco` + `genCount` + `stock`** 로 센다 (스톡 자리는 히어로가 물려받으므로 개수가 유지된다). 이 값이 **3을 넘으면 생성에 들어가지 않는다(v7.5 — 종전 5)** — `genCount` 를 그만큼 줄이고 STEP 8에 감축 사유를 남긴다.
- **(v3.4 백포트) `status` 와 `date` 를 여기서 기록해 둔다.** STEP 7의 저장 POST에 원래 status를 동봉해야 상태 전환을 막을 수 있다.

```javascript
window._origStatus  = window._cls[0].status;   // 'draft' | 'future' | 'publish'
window._origDate    = window._cls[0].date;
window._curFeatured = window._cls[0].fm;
window._origStatus + ' / ' + window._origDate + ' / fm:' + window._curFeatured
```

---

### STEP 3: 글 본문 분석 및 이미지 프롬프트 생성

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

#### 3-0. 슬롯 유형 판정 — 촬영컷 vs Claude 제작컷 (v7.1 · 프롬프트를 쓰기 전에 먼저 한다)

본문 이미지 슬롯마다 질문 하나로 유형을 정한다: **"이 자리에서 독자에게 더 잘 설명하는 것은 사진인가, Claude가 직접 만든 그래픽인가?"** (v7.1 — 2026-10-02 사용자 지시: "설명에 Claude가 제작한 이미지·모션 이미지·애니메이션이 더 어울리면 Flow 말고 직접 제작해서 올린다")

| 유형 | 고르는 경우 | 예 | 제작 |
|---|---|---|---|
| **촬영컷 (photo)** | 장소·상황·분위기를 **눈으로 알아보게** 하는 것이 목적일 때 | 구내식당 단말기에 사원증을 대는 손, 창가 책상에서 계약서를 보는 장면, 병원 접수 창구 | Flow (STEP 5) |
| **Claude 제작컷 — 모션 (motion)** | 수치·변화·순서처럼 **움직임이 이해를 돕는** 설명 | 연 +57만원 vs 연 −4만~6만원 막대가 자라는 그림, 계산 단계가 차례로 켜지는 흐름도, 기한까지 점이 이동하는 타임라인 | Claude가 SVG로 설계 → **MP4 + 포스터 WebP**로 렌더해 업로드 (STEP 3-10) |
| **Claude 제작컷 — 정적 (still)** | 움직일 필요가 없는 구조·비교·요약 | 조건별 결과 분기도, 확인 순서 체크리스트, 한눈에 보는 비교표 그림 | Claude가 SVG로 설계 → **WebP**로 렌더해 업로드 (STEP 3-10) |

**판정 기준**

- **설명이 목적이면 Claude 제작컷이 우선이다.** 숫자·배수·계산·조건 분기·기한·순서·체크리스트는 사진으로 억지로 표현하지 않는다. 생성 이미지는 정확한 숫자와 한글을 그리지 못하지만, Claude 제작컷은 본문 숫자를 그대로 쓴다
- **분위기·실제 모습이 목적이면 촬영컷이다.** "이런 곳에서 이런 일이 일어난다"를 보여주는 자리
- 애매하면 Claude 제작컷을 고른다 — 비용 0, Flow 불필요, 실패 위험이 낮다

**배분 규칙**

- **히어로는 항상 촬영컷이다.** 대표이미지·검색 썸네일·OG 이미지는 래스터 파일이어야 한다
- 본문 슬롯은 **전부 Claude 제작컷이어도 된다.** (v7.0의 '본문 촬영컷 최소 1장' 규칙은 폐지)
- 다만 Claude 제작컷이 2장 이상이면 형식(막대·흐름·분기·타임라인·체크리스트)을 서로 다르게 하고, 모션과 정적을 섞는다 — 같은 모양의 그래프가 연달아 나오면 보고서처럼 보인다
- 3-2 ③의 '숫자를 사물의 물리량으로 번역'은 **이제 Claude 제작컷이 맡는다.** 촬영컷에서 숫자를 억지로 사물 배수로 표현하지 않는다
- 증빙 캡처 ±5%pt 구간에는 Claude 제작컷도 넣지 않는다 (STEP 4 배제 규칙 동일 적용)
- 판정 결과를 STEP 4 삽입 순서대로 기록한다: `window._slotTypes = ['photo', 'motion', 'still']` — 코드에서 `motion` 은 `<video>` figure, `still` 은 일반 `<img>` figure로 삽입된다 (v7.3)
- **Flow 생성 장수 = (hasStockImg ? 1 : 0) + photo 슬롯 수.** 이 값이 0이면 STEP 5·6을 건너뛰고 STEP 7로 간다
- Claude 제작컷도 데코로 계산한다 — 총량 상한 3장(`evidence + deco + stock + genCount ≤ 3`, v7.5)에 그대로 포함된다
- (v7.5) 본문에 `div.o1-chart` 나 숫자 표가 있으면 같은 숫자의 막대·표·계산 흐름 설명컷은 만들지 않는다 — 맨 위 v7.5 블록 2번

#### 3-2. 장면 설계 원칙 (v5.0 — 최우선. 정확성보다도 먼저 통과해야 한다)

> 이 루틴의 이미지는 '글을 설명하는 삽화'가 아니라 **'글을 계속 읽게 만드는 장치'**다.
> 정확하기만 한 이미지는 실패다. **정확하면서 사건이 있는** 이미지만 채택한다.

**① 한 문장 테스트 (필수 · 프롬프트 작성 직후 스스로 물어본다)**
"이 이미지를 처음 보는 사람이 **지금 무슨 일이 벌어지는지** 한 문장으로 말할 수 있는가?"
- ❌ "응급실 입구가 있다" · "책상에 서류가 놓여 있다" → **상태 서술 = 탈락**
- ✅ "영수증 한 장이 카운터에서 흘러내려 바닥까지 늘어져 있다" · "봉투 하나가 타서 재만 남았다" → **사건 서술 = 통과**
한 문장이 '있다/놓여 있다'로 끝나면 그 프롬프트는 버리고 다시 쓴다.

**② 본문에서 '훅 문장' 1개를 먼저 뽑는다 (필수 · 기록 대상)**
프롬프트를 쓰기 전에, 본문에서 독자가 가장 놀랄 문장 한 줄을 그대로 인용해 적어둔다. 그 문장 **한 줄만**을 그림으로 옮긴다. 이미지마다 훅 문장이 다르면 3장이 자동으로 달라진다.
> 예(#87): "의원은 6,868원이고 응급실은 22만원입니다. 서른 배가 넘어요."
> 예(#88): "외벌이 부부의 결혼세액공제는 100만원이 아니라 50만원입니다."
훅 문장은 STEP 8 보고에 이미지별로 **반드시 남긴다.**

**③ 숫자를 사물의 물리량으로 번역한다 (문자로 쓰지 않는다)** — (v7.0) 이 원칙은 이제 **Claude 제작컷(3-10)** 이 맡는다. 촬영컷에서는 숫자를 사물 배수로 억지 표현하지 않는다 (3-0)
글의 핵심 수치는 화면에서 **눈으로 세지거나 비교되는 형태**여야 한다. 글자는 어차피 깨지므로 절대 쓰지 않는다.
| 본문 수치 | 번역 |
|---|---|
| 30배 차이 | 영수증 **길이** (손바닥 한 장 vs 바닥까지 늘어진 한 장) |
| 100만 ↔ 50만 | 지폐 다발 **두께** / 동전 더미 **높이** 정확히 2배 |
| 4일 중 1일만 다름 | 같은 물건 4개 중 **하나만 색·방향이 다름** |
| 7년 유예 | 같은 물건이 **한참 뒤로 밀려 원근상 작게** |
| 90% 본인부담 | 10등분된 것 중 **9조각이 한쪽으로** |

**④ 긴장 요소를 최소 1개 넣는다 (정적 배치 금지)** — (v7.0) 단 **'떨어지는 중'은 손에서 막 미끄러지는 정도까지만** 허용한다. 공중에 멈춘 물체는 3-2-R ③에 따라 금지
다음 중 하나 이상이 프롬프트에 명시돼야 한다 — 기울어짐 / 떨어지는 중 / 반쯤 열림·찢김 / 한쪽만 켜짐 / 넘치기 직전 / 손이 막 놓거나 집는 순간 / 그림자가 물체보다 큼 / 한 개만 줄에서 이탈.

**⑤ 시선 유도점은 1개만 둔다**
화면에서 가장 밝은 곳(또는 가장 채도가 높은 곳)이 **훅 문장의 주어와 일치**해야 한다. 밝은 곳이 두 군데면 주제가 흐려진다. ⛔ (v7.0) `the only bright accent` 문구는 쓰지 않는다 — 연출 조명이 AI 티의 원인이었다. 대신 `X is near the center of the frame and in sharp focus` 처럼 **구도와 초점**으로 못 박는다 (3-2-R ⑤).

**⑥ 범용 은유 금지 목록 (글이 그 물건 자체를 다루지 않는 한 사용 금지)**
⛔ 모래시계 · 저울 · 전구 · 퍼즐 조각 · 체스말 · 화살표 그래픽 · 돼지저금통 · 악수 · 계산기와 안경 플랫레이 · 창밖 도시야경 단독 컷 · 텅 빈 사무실/로비 · 정렬된 문구류 톱뷰.
이 목록은 **어느 글에 붙여도 말이 되기 때문에** 금지한다. 어느 글에나 어울린다는 건 이 글의 이미지가 아니라는 뜻이다.

**⑦ 썸네일 3초 테스트**
완성된 이미지를 폭 320px로 줄였다고 상상한다. 그 크기에서 주제가 안 읽히면 피사체가 너무 작거나 배경이 복잡한 것이다 — 피사체를 화면의 **1/3 이상** 차지하게 다시 잡는다.

#### 3-2-R. 촬영컷 톤·사실감 원칙 (v7.1 — 촬영컷 전용 · 3-2와 충돌하면 이쪽이 우선)

> 목표는 **'보고 싶은 사진'** — 지인이 인스타그램에 올린 밝은 일상 사진처럼 **자연스럽고 기분 좋은** 사진이다.
> 2026-10-02 비교 시험(같은 Flow·같은 장면·무료): 어제 지침(연출 조명·풀프레임 렌즈·공중 부양)은 **어둡고 무겁고 현실감이 떨어졌고**, 프롬프트 톤만 '밝은 일상'으로 바꾸자 같은 모델에서 **밝고 현실적인 사진**이 나왔다. 사용자 판정: "분위기가 무겁고 현실감이 떨어지고 보고 싶은 이미지가 아니다" → 밝은 일상 톤을 기본값으로 채택.

1. **기본 톤은 '밝은 일상'이다.** 낮의 자연광, 창가, 밝은 실내(화이트·우드·식물), 따뜻한 화이트, 부드러운 그림자, 상쾌하고 편안한 분위기, 밝은 노출(high-key)
2. **글 성격에 따라 톤을 조절한다 (혼합 규칙).**

   | 글 성격 | 톤 | 예 |
   |---|---|---|
   | 기본 — 정보·절약·제도 안내·생활 팁 | **밝은 일상** | 연말정산, 식대 비과세, 지원금 신청 |
   | 손해·경고·사고·분쟁·질병 | **차분한 톤** — 흐린 날 자연광, 조용한 실내, 중간 노출. **어둡거나 영화 같은 조명은 여전히 금지** | 전세사기, 보험 거절, 응급실 비용 |

   차분한 톤도 '현실의 흐린 날'이지 '연출된 어둠'이 아니다. 밤 장면·단일 조명·강한 그림자·붉은 조명은 어떤 글에서도 쓰지 않는다
3. **찍힐 수 있는 순간만.** 3-2 ①④의 사건은 사람이 그 자리에서 셔터를 누를 수 있는 순간이어야 한다.
   - ✅ 카드 단말기에 사원증을 대는 손, 휴대폰 알림을 내려다보는 손, 계약서에 형광펜을 긋는 손
   - ⛔ 공중에 멈춘 지폐·서류, 잘린 단면, 불타는 봉투, 쏟아지는 돈다발 같은 **물리 연출·초현실 은유** — 이런 생각이 들면 그 슬롯은 Claude 제작컷(3-10)으로 보낸다
4. **카메라는 휴대폰이다.** `taken on an iPhone 15 Pro main camera`. 장면 대부분이 선명. ⛔ 풀프레임 바디·대구경 렌즈(`Sony A7R V`, `f/1.2` 등), 강한 보케 명시 금지
5. **시선 유도는 조명이 아니라 구도로.** ⛔ `the only bright accent` 문구 금지. 주인공 사물을 프레임 가운데 근처에 두고 초점을 맞춘다
6. **사람은 손·팔·뒷모습·흐릿한 배경 인물까지** (3-4 유지). 손은 일상 동작(집기·넘기기·찍기·내밀기), 포즈 금지. 배경 인물은 얼굴이 알아보이지 않게
7. **한국 실물 디테일을 구체적으로** (3-3 유지) — 사원증 목걸이, 스테인리스 식판, 반찬 그릇, 아파트 창밖 풍경 등. 실제 사진처럼 보이게 하는 가장 강한 단서다
8. ⛔ **(v7.1) v7.0의 '센서 노이즈·JPEG 압축·손때·긁힘·구겨진 영수증' 강조는 폐지한다.** 칙칙하고 지저분한 인상을 만들었다. 생활감은 커피잔·화분·노트북 정도로 충분하다

**v7.1 촬영컷 프롬프트 골격** (2026-10-02 시험 통과본 기준 · 영문 그대로 쓰고 [ ]만 채운다)

```
Bright, airy lifestyle photo taken on an iPhone 15 Pro main camera, like a photo a friend posted on Instagram.
[시간대] at a clean, sunny [한국의 실제 장소]: [실물 디테일 2~3개].
[손이 무엇을 막 하는 순간 — 일상 동작]. [배경 인물이 있으면: softly out of focus, faces not visible].
Soft natural daylight, clean warm whites, gentle soft shadows, fresh and pleasant everyday mood, high-key exposure, true-to-life colors. Most of the scene in focus.
[제외 조건 세트 v7.1 — 3-5 말미 문장 그대로]
```

차분한 톤(2번 표)일 때는 첫 줄과 넷째 줄을 아래로 바꾼다:

```
Calm, natural lifestyle photo taken on an iPhone 15 Pro main camera on an overcast day.
Soft diffused daylight from a window, neutral whites, quiet and calm mood, normal exposure, true-to-life colors. Most of the scene in focus.
```

#### 3-3. 피사체 정확성 원칙 (2순위 — 사건이 있어야 그다음이다)

> 사건 설계를 통과했더라도 피사체가 글과 다르면 그 이미지는 실패다. 둘 다 만족해야 채택한다.

1. **한국의 실제 환경·사물을 물리적으로 상세 묘사한다.** "Korean office"라고만 쓰면 생성 모델은 서구식 사무실을 만들기 쉽다. 한국 직장·주거·병원·관공서의 실제 디테일(파티션 책상, 스터디카페 좌석, 아파트 거실, 구청 민원실 번호표기, 종합병원 접수 창구 등)을 명시한다.
2. **기기·도구·서류는 실물 형태로 묘사한다.** 갤럭시/아이폰, 맥북/그램, 듀얼 모니터, A4 고지서, 감열지 영수증 등 본문이 언급한 실물을 그대로 쓴다. AI 관련 글이라도 홀로그램·로봇이 아니라 **실제 화면·실제 작업 장면**으로 표현한다.
3. **형태를 정확히 모르면 웹 검색으로 실제 사진을 확인한 뒤** 프롬프트를 작성한다. 추측으로 쓰지 않는다.
4. **잘못 나오기 쉬운 형태를 명시적으로 배제한다.** 예: "no futuristic hologram, no robot, no sci-fi interface", "no Western-style cubicle office".
5. **글자는 배제한다.** UI·자막·문서 텍스트는 깨진 글자로 생성되므로 `no readable text`, `the form is blank with printed rule lines only`, `interface reduced to plain blocks and lines` 처럼 **글자 없는 형태로 지정**한다. 단 ③의 물리량 번역은 글자가 아니므로 제한 없이 쓴다.

#### 3-4. 인물 사용 규칙 (v5.0 완화 — 사람 흔적은 오히려 권장)

v4.0의 "인물 최대 1장" 규칙이 실무에서 "항상 0명"으로 굳어져 장면이 차가워졌다. **개입의 흔적이 있으면 사건이 생긴다.**

- ✅ **권장**: 손·팔뚝·어깨 일부, 뒷모습, 실루엣, 화면 밖으로 나가는 신체 일부. "막 놓는 손", "집으려는 손", "카운터 너머로 내미는 손"
- ✅ 3장 중 **1~2장까지** 신체 부분 컷 허용 (기존 '최대 1장' 폐지)
- ⛔ **금지**: 카메라를 보고 웃는 정면 모델, 전신이 또렷한 연출 인물, 스톡 사진식 팀 회의 장면
- ⛔ 얼굴이 프레임에 들어와야 한다면 초점을 빼거나 프레임 밖으로 잘라낸다

#### 3-5. 조명·카메라·기법

- **시간·빛 (v7.1)**: 기본은 낮의 자연광 — "soft natural daylight from a big window", "bright sunny noon", "Saturday morning daylight". 손해·경고성 글만 "soft diffused daylight on an overcast day". ⛔ 밤 장면, 단일 조명(데스크 램프 하나), 강한 측광, 붉은·푸른 색조명
- **카메라 (v7.1)**: `taken on an iPhone 15 Pro main camera`, `most of the scene in focus`. ⛔ 풀프레임 바디·대구경 렌즈(`Sony A7R V`, `f/1.2`, `85mm` 등) 명시 금지 — 스톡 사진 질감의 주원인이다
- **구도 (v7.1)**: 눈높이 또는 살짝 위에서 내려다보는 휴대폰 높이. ⛔ `shallow depth of field`, `worm's eye view`, 극단적 매크로 같은 연출 구도는 쓰지 않는다
- **제외 조건 세트 (v7.1 · 항상 말미에 부착)**: `no readable text, no logos, no watermark, no dark or moody lighting, no night scene, no harsh shadows, no cinematic color grading, no heavy bokeh, no floating objects, no surreal elements, no visible face, no posed model, no 3D render look, photorealistic`
- ⛔ **(v7.0) 舊 '창의적 실사 기법'(틸트시프트·극단적 매크로·장노출 빛궤적·강한 색 대비 조명·전경 가림)은 촬영컷에서 폐지한다.** 모두 '찍은 사진'이 아니라 '연출된 사진'이라는 신호다

**두 상태 비교형**: (v7.1) 원칙적으로 **Claude 제작컷(3-10 막대 비교)으로 보낸다.** 촬영컷으로 할 때만 아래를 따른다 — 글의 핵심이 'A일 때와 B일 때가 다르다'면 **같은 평면 위 두 개의 사물**로 놓는다. 조명·프레이밍 동일 지정이 핵심이다 (`Identical lighting and identical framing on both items so the contrast is obvious at a glance`). 다만 v5.0에서는 여기에 **③ 물리량 번역**과 **④ 긴장 요소**를 반드시 얹는다 — 두 물건을 그냥 나란히 놓기만 하면 그게 바로 '무난함'이다.

#### 3-6. 나쁜 예 → 좋은 예 (2026-08-18 실전 자기비판)

| 글 | v4.0 산출 (통과했지만 무난) | v5.0 재설계 |
|---|---|---|
| #87 의원 6,868원 vs 응급실 22만원 | 야간 응급실 입구, 사람 없음, 붉은 조명 — **상태 서술** | 응급실 접수 창구 위 감열지 영수증 한 장이 카운터 끝으로 흘러내려 **바닥까지 길게 늘어져 있고**, 그 옆에 손바닥만 한 의원 영수증. 붉은 응급 사인이 긴 쪽만 비춘다 → 30배를 **길이**로 |
| #88 결혼세액공제 100만 vs 50만 | 동전 두 더미 (높이는 2배지만 **아무 일도 안 일어남**) | 봉투에서 지폐 다발이 반쯤 빠져나오다 멈췄고, 옆 봉투는 **정확히 절반 두께에서 잘린 단면**을 보인다. 잘린 절반이 책상 밖으로 떨어지는 중 |
| #88 소멸형 vs 지연형 | 봉투 두 개 (재 + 달력 뒤) — **v5.0 기준으로도 통과**. 타버린 재와 밀려난 위치라는 사건이 있음 | 유지. 이 컷이 v5.0이 원하는 수준의 하한선이다 |
| #88 12월 31일 기한 | 창가 모래시계 — **⑥ 범용 은유 위반** | 12월 마지막 주 달력장이 **한 장 뜯겨 나가 공중에 떠 있고**, 그 아래 접수 도장이 찍히다 만 서류. 또는 구청 창구 셔터가 **반쯤 내려온 틈**으로 서류를 밀어 넣는 손 |

**(v7.0) 2026-10-01 Post 2007 재설계 예시 — 같은 글을 v7.0 기준으로 다시 짜면**

| 슬롯 | v6.2 산출 (AI 티) | v7.0 재설계 |
|---|---|---|
| 히어로 | 식당 테이블에서 급여봉투 밖으로 지폐가 쏟아짐 — 연출 | **촬영컷**: 점심시간 밝은 창가 원목 테이블, 김치찌개·반찬 위로 휴대폰 급여 알림을 내려다보는 손 (화면은 흐린 블록) — 2026-10-02 v7.1 시험에서 실제로 이 구도가 나왔다 |
| 본문1 식권카드 | 카드 단말기 + 현금을 빼가는 두 번째 손 — 은유 | **촬영컷**: 구내식당 입구 단말기에 사원증 카드를 대는 손, 뒤로 식판 들고 선 줄 |
| 본문2 상여 400% | 지폐 4다발이 잘려 공중 낙하 — 촬영 불가 | **Claude 제작컷(모션)**: 연 +57만원 vs 연 −4만~6만원 막대가 자라는 애니메이션 (3-10 ⑥ 템플릿) |
| 본문3 취업규칙 | 형광펜 매크로(100mm) — 통과했지만 연출 질감 | **촬영컷 유지**, 매크로 대신 밝은 창가 책상(아이스 라테·화분·노트북)에서 형광펜을 긋는 손 — v7.1 시험 통과. 또는 Claude 제작컷(정적 체크리스트)으로 대체 가능 |

#### 3-7. 이미지 역할 분담과 다양성

- **이미지 1 (도입부)**: 훅 문장 중 가장 충격적인 것 1개를 그대로 시각화. 썸네일에서 "뭐지?" 가 나와야 한다
- **이미지 2 (중반)**: 판단이 갈리는 지점의 클로즈업. 두 상태 비교형이 잘 맞는 자리
- **이미지 3 (후반)**: 결론·행동을 사물로. '만족한 사람' 공식 금지, **결과물·변화·잔여물**로 표현
- **(hasStockImg) 히어로**: 제목 한 줄을 그대로 그림으로. 대표이미지로도 쓰이므로 ⑦ 3초 테스트를 가장 엄격히 적용

**다양성 규칙(필수)**: ⓐ 3장의 카메라 거리(원경/중경/접사)를 서로 다르게 ⓑ 최소 1장은 인물 흔적 없는 정물 ⓒ 최소 1장은 신체 부분 컷 ⓓ 같은 소재(달력·영수증·동전 등)를 두 장에서 주인공으로 쓰지 않는다.

(v7.0) 다양성 규칙 ⓐ~ⓓ는 **촬영컷끼리만** 적용한다. 설명컷 2장은 형식(막대·흐름·분기·타임라인·체크리스트)을 서로 다르게 한다. 역할 분담에서 '이미지 2(판단이 갈리는 지점·두 상태 비교)'는 설명컷이 가장 잘 맞는 자리다.

⚠️ **히어로와 본문 이미지의 소재가 겹치지 않게 배분한다.** 히어로가 A를 다뤘다면 본문은 B·C·D를 맡는다.

#### 3-8. 프롬프트 조립 체크리스트 (전송 전 7항목 자가 점검)

전송 직전 아래 7개가 프롬프트 문장 안에 실제로 들어 있는지 센다. **하나라도 비면 전송하지 않는다.**

1. 훅 문장(한국어 주석으로 상단에 기록)
2. 사건 동사 — 흘러내리는 / 떨어지는 / 잘린 / 타버린 / 밀어 넣는
3. (v7.0) 물리량 번역 — 현실에서 실제로 그렇게 놓일 수 있는 배수만. 아니면 그 수치는 설명컷으로 보낸다
4. 한국 실물 디테일 — 장소·기물의 실제 형태
5. (v7.1) 톤 — 기본 밝은 일상, 손해·경고성 글만 차분한 톤 (3-2-R ①②). 찍힐 수 있는 순간인가 (③). 시선은 구도·초점으로 (⑤)
6. (v7.1) 휴대폰 카메라 · 자연광 · 장면 대부분 선명 · 밝은 실내 디테일 (3-2-R ④⑦, 3-5)
7. 제외 조건 세트 (v7.1판 — 3-5 문장 그대로)

(v7.0) 이 체크리스트는 **촬영컷 전용**이다. Claude 제작컷은 3-10의 ⑦ 정적 검증과 ⑧ 렌더 검증을 쓴다.

각 이미지에 대한 **한국어·영문 alt text** (60자 내외)도 미리 작성해 둔다.

**대표이미지(Featured Image) 선정:**

생성 이미지 중 아래 기준으로 1장을 지정한다 (hasStockImg로 히어로를 생성했다면 일반적으로 히어로가 대표이미지).

- 검색 결과 썸네일로 봤을 때 글 내용을 가장 직관적으로 전달하는 이미지
- 선명한 피사체 + 글의 핵심 키워드를 시각화한 장면 우선
- 판단 근거를 한 줄로 메모해 둔다

```javascript
window._featuredImgIndex = 0; // 0=이미지1, 1=이미지2, 2=이미지3 (히어로 생성 시 히어로 우선)
window._featuredReason = "이유";
```

---

#### 3-9. 실물 이미지 사용 원칙 (v5.8 — 2026-08-28 전면 개정)

> 🚨 **개정 사유 (2026-08-28 사용자 지시)**: v5.7은 "글의 핵심이 화면 자체일 때만" 캡처를 허용해, **실물이 있는 글에 실물 이미지를 넣는 것 자체를 막아버렸다.** 방향이 반대였다. 이 루틴은 **Flow 생성 이미지만 써야 하는 루틴이 아니다.** 글에 실제로 존재하는 물건·서비스·회사·장소가 나오고 그 실물 이미지가 필요하다고 판단되면 **넣는다.** 생성은 기본값일 뿐 의무가 아니다.
>
> "웹 이미지를 쓰면 구글이 노출을 안 시켜준다"는 우려는 **사실이 아니다.** 구글에 중복·스톡 이미지에 대한 랭킹 페널티는 없다. 중복본이 **구글 이미지 검색에서 대표 1개만 노출**될 뿐, 웹 검색 순위와는 무관하다.

**① 규칙은 세 줄이다**

1. **공식 출처에서 직접 가져온 이미지는 그냥 쓴다** — 제조사 프레스킷·미디어킷, 공식 사이트·공식 앱 화면 캡처, 공식 SNS·유튜브 채널 이미지, 맥락 안에 들어간 로고.
2. **아마존 제품 이미지는 핫링크만 쓴다.** 다운로드해 WP 미디어에 올리지 않는다 (제휴 약관 위반 → 계정 정지 리스크). `srcset` 도 붙이지 않는다.
3. **출처를 모르는 이미지는 쓰지 않는다.** 구글 이미지 검색 결과, 타인 블로그·유튜버가 찍은 사진, 워터마크 스톡. **이것이 유일한 실질 위험선이다** (Getty·AFP 계열의 자동 탐지 청구).

**② 최소 실무 조건 2개**

- figcaption에 **출처 + 확인일을 한국어로** 병기한다 — `{출처} · YYYY-MM-DD 확인` 또는 `{브랜드} 보도자료 이미지 · YYYY-MM-DD` (v7.5 — 영어 `Captured`·`Source:` 금지).
- **개인정보가 보이는 화면은 제외한다** — 이름·전화번호·주소·계정 ID·얼굴·차량번호. 피할 수 없으면 그 이미지는 포기한다.

**③ 언제 넣는가 — 판단은 단순하다**

글에 **실제로 존재하는 대상**(제품, 앱, 서비스, 회사, 시설, 공공 조회 화면)이 나오고 그 **실제 모습이 독자에게 필요하다고 느껴지면 넣는다.** 특히 아래는 생성 이미지가 **원리적으로 실패**하므로 실물을 쓴다.

- **특정 제품의 형태** — Flow는 그 제품을 본 적이 없으므로 반드시 그럴듯한 가짜를 만든다. 그 제품을 아는 독자에게는 즉시 들킨다
- 앱·웹 UI, 지도, 대시보드, 공문서 양식, 표지판 문구
- 수치·조문·요금표처럼 독자가 출처를 눈으로 봐야 믿는 것

반대로 **분위기·맥락·감성 컷은 계속 생성 이미지가 맡는다.** 제품 글에서도 제품을 클로즈업하지 않는 **사용 맥락 컷**은 생성이 더 낫다 (제품이 프레임에서 작고 초점 밖이면 형태 오류가 드러나지 않는다).

**④ 파이프라인**

| 조달 경로 | 처리 |
|---|---|
| 프레스킷 · 공식 사이트 캡처 · 공식 채널 이미지 | WebP 변환 → WP 미디어 업로드 → STEP 7의 `srcset`·`sizes`·`width/height`·`loading` 동일 적용 |
| **아마존 제휴 이미지** | **업로드 금지.** `<img src="아마존 URL">` 핫링크로 별도 삽입, `srcset` 없음 |

- 파일명·마크업은 증빙 규격을 따른다 — `evidence-*`, `<figure class="evidence-capture">`. STEP 2 분류기 ①②단계에 걸려 **증빙(evidence)으로 계산**된다.
- 따라서 `genCount = min(3 - deco, 5 - evidence - deco - stock)` 가 자동 적용된다 **(v6.2: `- stock` 추가)**. **실물 1장을 넣으면 생성이 1장 줄어든다.** 총량 상한 5장은 그대로 유지한다.
- 아마존 핫링크는 WP 미디어가 아니라 분류기에 안 잡힌다. 총량 감각에는 포함해 관리한다.
- **캡처는 전체 페이지 통짜로 넣지 않는다.** 설명에 필요한 영역만 크롭하고, 크롭 후 폭이 **600px 미만이면 쓰지 않는다**(본문 표시폭에서 뭉개진다). 확대 보간 금지.
- 히어로(대표이미지)는 **제품 글이면 제품 공식 이미지**, 그 외에는 생성 이미지를 쓴다. **UI 스크린샷은 히어로로 쓰지 않는다** — 제목 오버레이와 겹쳐 읽히지 않고 썸네일 클릭률이 낮다.

**⑤ 보고**

STEP 8 보고에 실물 이미지별로 ⓐ 조달 경로(프레스킷 / 공식 캡처 / 공식 채널 / 아마존) ⓑ 출처 도메인 ⓒ 확인일 ⓓ **개인정보 노출 없음 확인** 을 남긴다. 판단이 애매하면 넣지 말고 보고에만 적어 사용자 판단을 받는다.

---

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

### STEP 4: 글 구조 분석 → 이미지 삽입 위치 3곳 결정

STEP 3-1에서 확보한 `window._rawContent`(반드시 raw)를 사용한다.

⛔ **(v3.4 백포트) 헤딩 '개수' 분위(1/4·2/4·3/4)를 쓰지 않는다.** 헤딩이 문서 후반에 몰려 있으면 이미지가 전부 뒤쪽으로 쏠린다 (2026-08-12 실측: h2 8개의 개수 분위가 문서의 59%·74%·87% 지점에 해당 — 앞 절반이 통째로 빔). 대신 **h2의 문자 위치를 뽑아, 목표 비율에 가장 가까운 h2를 고른다.**

🆕 **(v5.3) 증빙 캡처 인접 구간은 삽입 후보에서 자동 배제한다.** 증빙은 이미 그 섹션의 시각 자료 역할을 하고 있으므로, 그 옆에 생성 이미지를 또 넣으면 두 장이 붙어 버리고 나머지 구간이 비게 된다. **증빙 figure의 문자 위치 ±5%pt 안에 있는 h2는 후보에서 뺀다.**

> 2026-08-19 실측(Post 1175): 자동 계산이 고른 27% 지점이 증빙(29%)과 **305자 거리**였다. 그 h2 바로 뒤에 두 문단, 그다음이 증빙이라 사실상 연속 배치였다. 손으로 43/57/70%로 옮겨 회피했고, v5.3에서 아래 코드로 자동화한다.

```javascript
const c = window._rawContent;
const h2 = []; const re = /<h2[^>]*>([\s\S]*?)<\/h2>/g; let m;
while ((m = re.exec(c)) !== null) h2.push({i: m.index, t: m[1].replace(/<[^>]*>/g, '').replace(/[?&=]/g, ' ').slice(0, 45)});
window._h2 = h2;
const L = c.length;

// (v5.3) 증빙·기존 이미지의 문자 위치를 모두 모아 배제 구간을 만든다
const occupied = [];
const figRe = /<figure[^>]*>[\s\S]*?<\/figure>/g; let f;
while ((f = figRe.exec(c)) !== null) {
  if (/evidence-capture|\/evidence-/i.test(f[0])) occupied.push(f.index);   // 증빙
}
const banned = (pos) => occupied.some(o => Math.abs(o - pos) < L * 0.05);   // ±5%pt
window._occupied = occupied.map(o => Math.round(o / L * 100) + '%');

// 목표 비율(문자 기준) — 도입 / 중반 / 후반
const targets = [0.10, 0.45, 0.72];
const pool = h2.filter(x => !banned(x.i));                                  // 배제 후 후보
const picked = [];
window._insertPoints = targets.map(t => {
  const want = L * t;
  const cand = pool.filter(x => !picked.includes(x.i));
  const best = cand.reduce((a, b) => Math.abs(b.i - want) < Math.abs(a.i - want) ? b : a);
  picked.push(best.i);
  return best.i;
});
// 눈으로 확인: 어떤 섹션 앞에 들어가는지 제목까지 본다
h2.map((x, n) => n + ' ' + Math.round(x.i / L * 100) + '% @' + x.i + (banned(x.i) ? ' [BANNED]' : '') + ' :: ' + x.t).join('\n')
 + '\n--> evidence at ' + window._occupied.join(',')
 + '\n--> picked: ' + window._insertPoints.map(p => Math.round(p / L * 100) + '%@' + p).join(', ')
```

⚠️ **선택된 h2의 제목을 반드시 눈으로 확인하고, 그 섹션 주제와 맞는 이미지를 배정한다.** 비율이 맞아도 FAQ·결론 섹션 앞이면 한 칸 당긴다. 같은 위치가 중복 선택되면 인접 h2로 분산한다. 자동 계산이 어색하면 `window._insertPoints = [h2[a].i, h2[b].i, h2[c].i]` 로 **인덱스를 손으로 지정**한다.

🆕 **(v5.3) 배제 규칙을 적용해도 섹션 주제가 안 맞으면 주제를 우선한다.** 비율은 균등 분포를 위한 수단이지 목적이 아니다. 2026-08-19 회차는 배제 후 후보 중에서도 ⓐ 차액을 다루는 「우리 경우는 얼마나 차이 나나요」에 영수증 길이 이미지 ⓑ 재발권·취소 손실을 다루는 「이미 산 항공권은 어떻게 되나요」에 지폐 낙하 이미지 ⓒ 체크리스트 「8월이 가기 전에 확인할 4가지」에 여권 4권 이미지를 배정해, 43/57/70%로 **비율과 주제가 동시에 맞는 조합**을 찾았다.

ℹ️ **(v4.0) `hasStockImg`로 히어로를 만드는 글은 글 맨 위(0%)가 히어로로 이미 채워진다.** 이때 본문 3장의 목표 비율은 `[0.10, 0.45, 0.72]` 대신 **`[0.30, 0.55, 0.72]`** 로 뒤로 밀어 잡는 편이 분포가 고르다 (2026-08-18 실측: 히어로 2% + 본문 29%/47%/60%로 균등 배치 성공).

(v7.0) `window._insertPoints` 의 각 위치에는 STEP 3-0의 `window._slotTypes` 가 같은 순서로 대응한다. **슬롯 유형은 위치를 정한 뒤 섹션 주제를 보고 확정한다** — 수치·계산을 다루는 섹션 앞이면 설명컷, 장소·행동을 다루는 섹션 앞이면 촬영컷.

(v3) `genCount`가 3 미만이면 `window._insertPoints`에서 앞의 genCount개 위치만 사용한다 — 우선순위는 STEP 2의 이미지 1→3→2 순서를 따른다.

🆕 **(v5.0) 스톡 플레이스홀더가 2개 이상이면 삽입 개수를 그만큼 줄인다.**
`[FEATURED_IMAGE_URL]`·Unsplash 태그가 본문에 **N개** 있으면, 첫 번째는 히어로가 가져가고 **나머지 (N−1)개 자리는 본문 이미지가 교체로 소비**한다 (STEP 7-2.5). 따라서 실제로 **새로 삽입할 위치는 `genCount − (N−1)` 개**다. 이 값을 무시하고 genCount개를 그대로 삽입하면 총량 상한 5장을 넘긴다.

```javascript
// 삽입 위치 개수 확정 — STEP 2의 stock 수(window._cls[i].stock)를 그대로 쓴다
const stockN = window._cls[0].stock;                       // 예: 2
window._replaceSlots = Math.max(0, stockN - 1);            // 본문 이미지가 교체로 소비할 개수 (예: 1)
window._insertN = Math.max(0, window._insertPoints.length - window._replaceSlots);
window._insertPoints = window._insertPoints.slice(0, window._insertN);
'stock:' + stockN + ' replaceSlots:' + window._replaceSlots + ' insertN:' + window._insertN
```

> 2026-08-18 #88 실측: stock 2 · genCount 3 → 교체 소비 1장(45% 자리) + 신규 삽입 2장(20%·71%) + 히어로 1 + 증빙 1 = **정확히 5장**. 교체 자리는 이미 본문 흐름에 맞게 배치돼 있으므로 **삽입 목표 비율 계산에서 그 구간은 빼고 잡는다.**

(v3.2 백포트) 다만 **이미 이미지가 있는 글에 1~2장을 보충하는 경우**에는 기계적으로 도입부를 쓰지 말고, 기존 이미지들의 본문 내 위치(index)를 먼저 구해 **이미지가 가장 오래 비어 있는 구간**의 헤딩을 고른다. 보충의 목적은 개수 채우기가 아니라 공백 메우기다.

ℹ️ **(v3.4 백포트) raw 위치와 렌더 후 화면 위치는 다르다.** ez-toc 목차는 렌더 시점에 첫 h2 앞으로 삽입되므로, raw에서 첫 h2 바로 앞에 넣은 이미지는 화면에서 **본문 도입 → 이미지 → 목차** 순으로 보인다. 이 배치는 정상이며 문제가 아니다. **(2026-11-27) 네이버 모바일 포맷 글은 raw에 `[ez-toc]` 숏코드가 있어 목차가 그 자리(3줄 요약 바로 아래)에 고정된다 — 이미지를 `[ez-toc]`와 첫 `p.o1-step` 사이에 넣지 않는다.** 최종 위치는 STEP 7.5에서 렌더 기준으로 실측한다.

---

### STEP 5: Google Flow에서 이미지 생성 및 캡처 (v5.1 — 그리드 상주 · 일괄 처리)

> 🆕 **(v7.0) 이 단계는 촬영컷(히어로 포함)만 만든다.** 촬영컷이 0장이면 STEP 5·6을 건너뛰고 STEP 7로 간다. 설명컷은 STEP 3-10에서 이미 완성돼 있어야 한다.
> 🆕 **(v8.2 · 2026-12-12) Nano Banana Pro가 Flow 목록에서 사라졌다.** 모델 선택은 본문 STEP 5-1의 우선순위(Pro → Nano Banana 3 → 2.1/2)를 따른다. 아래의 Pro/2 표기는 그 순서로 읽고, 캡처 정상값은 `1100x696`(Nano Banana 3)도 포함한다.
> ⛔ **(v7.2) 모델 규칙** — Flow는 **Nano Banana Pro · x2** 를 우선 쓴다. **단, Pro가 0크레딧일 때만이다** (2026-10-03 사용자 지시). Pro에 크레딧 차감이 표시되거나 확인이 안 되면 **Nano Banana 2 · x2(0크레딧)** 로 폴백한다. 비용 0원 원칙은 유지 — 크레딧이 차감되는 옵션, Higgsfield 같은 외부 유료 생성 서비스는 쓰지 않는다 (2026-10-02 사용자 지시). 프롬프트는 3-2-R 골격과 3-5 v7.0 제외 조건 세트로 쓴다.

Chrome MCP로 새 탭을 열고 사용자의 Flow 프로젝트로 이동한다:

`https://labs.google/fx/ko/tools/flow/project/6a6af995-4d64-4bbb-8e97-4be7aa267e6d`

🌐 **(v6.1) 이 URL은 `https://flow.google.com/project/6a6af995-4d64-4bbb-8e97-4be7aa267e6d` 로 리다이렉트된다** (2026-09-04 실측). 탭 목록에 `flow.google.com` 이 보이면 정상이다. 그리드 이미지는 **`flow-content.google`** 에서 서빙되므로 **페이지와 이미지의 출처가 다르다** — 5-5의 교차 출처 캡처 경로가 필요한 이유다.

ℹ️ KoreaPlug와 동일한 프로젝트를 공용으로 쓴다. 사이트별로 프로젝트를 분리하고 싶으면 이 URL만 교체하면 되며, 나머지 절차는 동일하다.

⚠️ **Flow 세션 만료 대응 (2026-08-26 신설)** — 프로젝트 URL 접속 시 `accounts.google.com/.../accountchooser` 또는 `/signin/oauth/v3/consent` 로 리다이렉트되면 labs.google 세션이 만료된 것이다. 2026-08-26 실측: `/tools/flow` 로 다시 들어가도 동일하게 튕기므로 **자동 복구되지 않는다.**

- ✅ **계정 선택 화면(accountchooser)에서 `leejc0404@gmail.com` 을 클릭하는 것은 허용된다** (2026-08-26 사용자 지시). 이어지는 OAuth 동의 화면의 `계속`·`허용` 도 같은 지시에 포함된다.
- ⛔ **다만 비밀번호 입력 화면이 나오면 즉시 중단한다.** 자격증명 입력은 어떤 경우에도 루틴이 대신하지 않는다. 이때는 아래 보고 절차를 따른다.
- ⛔ 계정 목록에 `leejc0404@gmail.com` 이 없으면(= 브라우저 프로필에서 로그아웃됨) 임의로 다른 계정을 고르지 않는다. 중단하고 보고한다.
- 중단 시 보고에 "Flow 세션 만료 — 사용자 직접 로그인 필요"를 기록하고, **STEP 3까지의 산출물(대상 글·분류표·삽입 위치·프롬프트 전문)을 함께 남긴 뒤** 종료한다. 글 본문·상태는 건드리지 않는다.
- 사용자 조치 안내: "Chrome에서 https://labs.google/fx/ko/tools/flow 에 직접 로그인해 주세요."
- 다음 실행이 STEP 1의 2일 소급 규정으로 따라잡으므로 누락은 발생하지 않는다.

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

#### 5-2. 프롬프트 투입 — 건별 검증 · 동시 2건 상한 (v6.1)

> 🚀 **v5.1 핵심은 유지한다: 그리드를 떠나지 않는다.** 다만 v5.2가 "확정 동작"으로 못 박은 **무제한 연속 투입은 현재 Flow에서 성립하지 않는다.**
> 2026-09-04 실측: 2쌍(4장)이 진행 중일 때 전송 버튼이 **`disabled`** 로 바뀌어 3번째 클릭이 무시됐고, 프롬프트는 입력창에 남았다. 그 상태에서 `browser_batch` 안의 다음 `type` 이 이어져 **프롬프트 2+3이 한 문장으로 섞여 전송**됐다 — 폐기물 2장, 재투입 2건. 동시 진행은 **2건까지**다.

**투입 절차 (이미지 N장 = N회 반복 · 한 건이 끝나야 다음 건을 타이핑한다):**

1. 입력창 클릭 → **포커스 검증(아래)** → 프롬프트 타이핑
2. **전송 버튼 `disabled` 해제를 폴링**한다 (아래 ②). 동시 2건이 진행 중이면 한 쌍이 끝날 때까지(약 20~55초) 버튼이 잠겨 있다
3. 버튼이 풀리면 **좌표를 JS로 읽어** 클릭 → **`boxLen` 검증**(아래 ③) → 통과해야 다음 건으로
4. ⛔ **한 `browser_batch` 에 "타이핑 → 클릭 → 다음 타이핑" 을 넣지 않는다.** 배치는 검증 결과를 보고 멈추지 못한다. 허용되는 묶음은 **`타이핑 → disabled 폴링`** 과 **`클릭 → 대기 → boxLen`** 두 종류뿐이며, 그 사이에는 반드시 반환값을 읽는다

🚨 **(v5.5) 첫 프롬프트는 반드시 포커스를 검증하고 넣는다.** 2026-08-25 실측: 하단 입력창을 노렸다고 생각한 클릭이 **상단 검색창에 들어가** 1,000자짜리 프롬프트가 통째로 유실됐고, 그 부작용으로 `동영상` 필터까지 걸렸다.

```javascript
// ① 입력 직전 — 포커스가 하단 프롬프트 입력창(.ProseMirror)에 있는지 확인하고, 전송 버튼 탐색기를 고정한다
window._findSend = () => {
  const pm = document.querySelector('.ProseMirror'); let box = pm;
  for (let i = 0; i < 6; i++) { box = box.parentElement; if (box.querySelectorAll('button').length >= 3) break; }
  const bs = Array.from(box.querySelectorAll('button')); return bs[bs.length - 1];   // 마지막 버튼 = 생성 시작(→)
};
const a = document.activeElement; const sc = 1568 / innerWidth; const b = window._findSend(); const r = b.getBoundingClientRect();
'active:' + a.tagName + ' pm:' + a.classList.contains('ProseMirror') + ' top:' + Math.round(a.getBoundingClientRect().top)
 + ' innerH:' + innerHeight
 + ' send:' + Math.round((r.left + r.width / 2) * sc) + ',' + Math.round((r.top + r.height / 2) * sc)
 + ' sendLabel:' + (b.getAttribute('aria-label') || '-') + ' dis:' + b.disabled
```

- `pm:true` 이고 `top` 이 `innerH` 의 80% 이상이면 정상이다 (2026-09-04 실측: `top 750 / innerH 863`, `sendLabel:생성 시작`, 좌표 `1009,658`)
- 상단 검색창(`top` 이 100 미만)이 잡혔다면 **타이핑하지 말고** ⓐ 검색창 `✕` 로 닫고 ⓑ 필터 칩을 해제한 뒤 ⓒ 다시 하단 입력창을 클릭한다
- ⛔ **(v6.1) 舊 `aria-label` 에 `arrow_forward` 를 찾는 셀렉터는 잡히지 않는다.** 현재 UI는 `aria-label="생성 시작"` 이고 `arrow_forward` 는 아이콘 텍스트다. `[role="textbox"]` 도 없다 — 입력창은 `.ProseMirror` 다
- 2번째 프롬프트부터는 전송 직후 포커스가 입력창에 유지되므로 포커스 검증은 생략해도 된다. **좌표는 매번 다시 읽는다** (입력창이 위로 자라도 버튼 y는 대개 유지되지만 가정하지 않는다)

```javascript
// ② 타이핑 직후 — 전송 버튼이 풀릴 때까지 최대 30초 폴링 (CDP 45초 상한 안쪽). 'wait' 면 같은 호출 반복
let res = 'wait';
for (let t = 0; t < 6; t++) { if (!window._findSend().disabled) { res = 'enabled'; break; } await new Promise(r => setTimeout(r, 5000)); }
res + ' len:' + document.querySelector('.ProseMirror').textContent.trim().length
```

- **빈 입력창에서도 버튼은 `disabled`** 다. 그러므로 이 폴링은 반드시 **타이핑 뒤에** 돌린다
- `enabled` 가 나오기 전에는 클릭하지 않는다. 클릭이 씹혀도 텍스트는 남아 있으므로 재타이핑은 불필요하다

```javascript
// ③ 클릭 직후(2~3초 대기 후) — 입력창이 비었는지로 전송 성공을 판정한다
'boxLen:' + document.querySelector('.ProseMirror').textContent.trim().length   // 20 미만이면 전송 성공 (placeholder 14자)
```

- `boxLen` 이 20 이상이면 **전송이 안 된 것이다.** 다음 프롬프트를 타이핑하지 말고 ②로 돌아가 버튼이 풀리길 기다렸다가 다시 클릭한다. **이 확인을 건너뛰면 두 프롬프트가 한 문장으로 섞여 둘 다 버려야 한다** (2026-08-31·2026-09-04 두 번 실측)
- `sc` 환산이 필요한 이유: **스크린샷 폭(1568)과 뷰포트 폭(`innerWidth`)이 다를 수 있다.** 2026-09-04 실측 `innerWidth 1920 → sc 0.817`

**(v5.0) 전송 전에 STEP 3-8의 7항목 체크리스트를 반드시 센다.** 하나라도 비면 전송하지 않고 프롬프트를 고친다.

⛔ **(v6.1) v5.2의 "남은 프롬프트를 전부 연속 투입" 조항은 폐기한다.** 2026-08-18의 "1차 74% 진행 중 2차 투입 → 병렬 시작" 실측은 여전히 맞다 — 다만 그것이 **2건 상한 안**의 이야기였을 뿐이다. 3건째부터는 버튼이 잠긴다. 4장 기준 실제 흐름은 `1·2 투입(병렬) → 1쌍 완료 대기 → 3 투입 → 1쌍 완료 대기 → 4 투입` 이고, 총 소요는 약 3~4분이다.

⏱ 한 쌍당 **약 20~55초**(2026-08-18 실측 50~56초), 2쌍 병렬 시 **약 60초**. **한 쌍이 90초를 넘기면 그 건만 재전송**한다 (나머지는 그대로 둔다).

#### 5-3. 완료 대기 — 30초 분할 폴링 (v5.3 · CDP 45초 상한 대응)

⛔ **진행 상태 확인에 스크린샷을 먼저 쓰지 않는다.** 2026-08-18 회차는 진행률 확인용 스크린샷만 12장을 찍었고 그중 절반이 "아직 99%"였다. 스크린샷은 호출·토큰 모두 비싸다. 아래 **문자열 반환 폴링**을 1순위로 쓴다.

🚨 **(v5.3 최중요 정정) `javascript_tool` 안의 대기에는 상한이 없다는 v5.1·v5.2의 서술은 틀렸다.**
Chrome MCP는 이 도구를 CDP `Runtime.evaluate` 로 실행하며 **45초 하드 타임아웃**이 걸려 있다. 2026-08-19 실측:

| 시도 | 루프 | 결과 |
|---|---|---|
| 1회차 | `t < 24` (최대 120초) | ❌ `CDP Runtime.evaluate timed out after 45000ms` |
| 2회차 | `t < 7` (최대 35초) | ❌ 동일 — 렌더 부하 중이면 35초도 넘긴다 |
| 폴백 | `computer:wait` + 스크린샷 | ✅ 정상 |

→ **폴링 1회의 상한을 30초(6×5초)로 고정하고, 미완료면 같은 호출을 다시 던진다.** 한 호출에 전부 담으려 하지 않는다.

🚨 **(v5.5) `prog()` 셀렉터를 그리드 하위로 한정하고, 정체(stall) 판정을 함께 쓴다.**
2026-08-25 실측: 8장이 **전부 완성된 뒤에도** `prog:4 big:18` 이 3회 연속(약 90초) 그대로 반환됐다. `div,span,p` 전체를 훑는 舊 셀렉터가 **진행률 카드가 아닌 `%` 텍스트**(설정 패널 잔상 등)를 계속 잡은 것이다. 결국 스크린샷을 찍고서야 완료를 알았다 — 폴링이 오히려 시간을 잡아먹었다.

```javascript
// (v5.5) 완료 판정 — ⓐ 그리드 하위로 한정한 진행률 카드 ⓑ 이전 호출 대비 정체 여부
// 기대치 = 투입한 프롬프트 수 × 2 (그리드 기존분은 지연 로딩으로 개수가 흔들리므로 절대값 비교를 피한다)
const gridRoot = document.querySelector('main') || document.body;
const prog = () => Array.from(gridRoot.querySelectorAll('div,span,p'))
  .filter(e => e.children.length === 0
            && /^\d{1,3}%$/.test((e.textContent || '').trim())
            && e.closest('img,video,[class*=card],[class*=grid],[class*=tile]') !== null   // 카드 안에 있는 것만
            && e.getBoundingClientRect().width > 0).length;                                 // 화면에 보이는 것만
const big = () => Array.from(document.querySelectorAll('img')).filter(i => i.naturalWidth > 1000).length;

const prev = window._pollPrev || {p: -1, b: -1, same: 0};
let res = 'wait';
for (let t = 0; t < 6; t++) {                        // ⛔ 30초 — CDP 45초 상한 안쪽으로 고정
  if (prog() === 0) { res = 'done big' + big(); break; }
  await new Promise(r => setTimeout(r, 5000));
}
// 정체 판정: 직전 호출과 prog·big 이 모두 같으면 진행이 멈춘 것 → 스크린샷 1장으로 눈으로 확인한다
const now = {p: prog(), b: big()};
now.same = (now.p === prev.p && now.b === prev.b) ? prev.same + 1 : 0;
window._pollPrev = now;
'prog:' + now.p + ' big:' + now.b + ' same:' + now.same + ' ' + res
```

- 반환값이 `wait` 면 **같은 코드를 그대로 다시 호출**한다. 4쌍 기준 보통 2~3회면 끝난다
- 🆕 **`same` 이 2 이상이면 폴링을 신뢰하지 않는다.** 값이 두 번 연속 안 움직였다는 뜻이므로 **스크린샷 1장을 찍어 눈으로 완료를 확인**하고, 완료면 그대로 5-4로 넘어간다. `prog` 이 0이 아니어도 화면에 진행률 카드가 없으면 **완료다**
- **2회 연속 CDP 타임아웃이 나면 폴링을 포기하고** `browser_batch` 의 `computer:wait 8초 → screenshot` 으로 전환한다. 진행률 카드가 전부 사라졌으면 완료다
- 진행률 카드가 사라진 직후에도 썸네일은 **블러 플레이스홀더로 잠깐 남는다.** 이때 캡처하면 흐린 이미지가 저장되므로, `big()` 이 목표치를 채운 뒤 **8초를 더 준다**

ℹ️ **(v5.1 실측) 그리드 이미지는 지연 로딩된다.** 2026-08-18 콜드 로드 측정: 6초·14초 시점 `img 0개`, **26초에 18개**. 그래서 ⓐ 완료 판정을 **절대 개수가 아니라 `prog()===0`** 로 잡고 ⓑ **그리드를 떠났다가 돌아오는 동작 자체를 피한다**(돌아오면 이 20여 초를 다시 낸다).

⚠️ **(v5.3) 스크린샷 호출도 30초 CDP 상한에 걸린다.** 2026-08-19에 `Page.captureScreenshot timed out after 30000ms` 가 4회 발생했다. 전부 **직후 단독 재호출로 성공**했으므로, 배치 안에서 스크린샷이 실패하면 실패로 처리하지 말고 **스크린샷만 따로 한 번 더 부른다.**

🆕 **(v6.2) 다만 '설정·상태 확인'이 목적이면 재촬영하지 말고 JS로 갈아탄다.** 스크린샷 타임아웃의 상당수는 **그림이 꼭 필요하지 않은 자리**에서 난다. 아래 기준으로 판단한다.

| 스크린샷의 목적 | 타임아웃 시 대응 |
|---|---|
| 설정 칩·버튼 상태·진행률 확인 | ⛔ 재촬영 금지 → **JS 반환 문자열로 대체** (5-1의 `cfg:` 확인, 5-3의 폴링) |
| 이미지 채택 판정·최종 육안 검증 | ✅ **스크린샷만 단독 재호출** (그림이 목적이므로 대체 불가) |

> 2026-09-08 실측: `x2` 클릭 직후 확인용 스크린샷이 30초 타임아웃 → 재촬영 대신 `cfg` 텍스트를 읽는 JS 한 줄로 `x2` 반영을 확인하고 **그대로 진행**했다. 회차 전체에서 스크린샷은 채택 판정 1장 + 최종 검증 1장, 총 2장만 썼다.

⛔ **재촬영은 2회까지다.** 같은 자리에서 3회 연속 타임아웃이면 렌더러가 실제로 멈춘 것이므로, Flow 탭이면 **탭을 닫고 다시 연다**(5-4의 뷰포트 고착 복구와 동일). 프리뷰 탭이면 새로고침 후 8초 대기하고 한 번만 더 시도한다.

#### 5-4. 채택 판정 — 그리드에서 끝낸다 (v5.1 에디터 진입 폐지 · v5.9 `zoom` 금지)

> 🚀 **(v5.1 실측) Flow 그리드 썸네일은 원본 해상도다.** 2026-08-18 확인: `naturalWidth 1376×768`, 화면 표시 폭만 318px. **캡처도 판정도 그리드에서 전부 가능하므로 에디터 뷰에 들어갈 이유가 없다.**
> 舊 절차(썸네일 클릭 → 로딩 → 스크린샷 → ← 클릭 → 그리드 재로딩 → 재클릭 → 스크린샷)는 이미지당 6~7회 호출이었고, 5장이면 30회를 넘겼다. **전부 삭제한다.**

판정 절차:

1. **그리드 전체 스크린샷 1장**을 찍는다 (전 이미지 후보가 한 화면에 들어온다)
2. 각 쌍에서 아래 기준으로 채택본을 고른다
3. 손 왜곡·글자 잔존처럼 세밀한 확인이 필요하면 **전체 스크린샷을 한 장 더 찍는다.** ⛔ **(v5.9) `computer:zoom` 은 쓰지 않는다** — 아래 경고 참조

⛔ **(v5.9) Flow 탭에서 `computer:zoom` 을 호출하지 않는다. 탭이 복구 불가능하게 망가진다.**
2026-08-31 실측: zoom 호출이 `Page.captureScreenshot` 타임아웃과 함께 탭에 **뷰포트 에뮬레이션을 고착**시켰다 — `outerWidth 1920×1040` 인데 `innerWidth/innerHeight` 가 **981×184** 로 굳었고, `resize_window` 를 두 번 불러도 돌아오지 않았다. 그 상태에서 고정 좌표 클릭이 전부 빗나가 프롬프트가 유실되고 검색창·필터가 오염됐다.

- 세밀 확인이 필요하면 **전체 스크린샷을 다시 찍는다.** 4열 기준 카드 폭이 313px라 손·글자 이상은 대개 이 크기에서도 보인다
- 그래도 판별이 안 되면 **5-5의 RGB 서명**으로 쌍을 먼저 확정한 뒤, 애매한 카드 1장만 **canvas로 뽑아 dataURL로 확인**한다 (캔버스 경로는 뷰포트와 무관하다)
- **이미 고착됐다면 유일한 복구는 탭 폐기·재생성이다** — `tabs_close_mcp` 로 닫고 새 탭에서 프로젝트 URL을 다시 연다. `window._img*` 는 사라지지만 **그리드의 생성물은 그대로 남아 있으므로 재생성은 불필요**하고, 캡처만 다시 하면 된다 (그리드 재로딩 약 20초)

- 🆕 **(v7.0) AI 티 판정 — 밋밋함보다 먼저 본다.** 하나라도 보이면 탈락: **어둡고 무거운 분위기(v7.1)** · 공중에 뜬 물체 · 매끈한 플라스틱 질감의 피부·표면 · 배경이 통째로 뭉개진 보케 · 테두리 역광(rim light) · 손가락 개수·관절 이상 · 영화 같은 색보정(틸·오렌지) · 서구식 기물. 판정 질문: **"지인이 단톡방에 올린 사진이라고 하면 믿겠는가?"** 두 장 모두 탈락이면 수정 프롬프트는 '더 극적으로'가 아니라 **'더 밝고 자연스럽게'**(창가 자연광·밝은 실내·초점 깊게) 고친다. (v7.1) 판정 질문에 하나 더: **"블로그 독자가 이 사진을 보고 싶어 하겠는가?"**
- 🆕 **(v5.0) 밋밋함 판정 — 이 항목을 가장 먼저 본다.** (v7.0: AI 티 판정 다음으로 본다) 이미지를 보고 **"지금 무슨 일이 벌어지는가"를 한 문장으로 말할 수 있는가**(3-2 ①). 말할 수 없거나 문장이 '있다/놓여 있다'로 끝나면 **정확해도 탈락**이다
- 🆕 **(v5.0) 훅 문장이 화면에 실제로 구현됐는가** — ③ 물리량(길이·높이·두께 배수)이 눈으로 비교되는가. 배수가 애매하면 탈락
- 핵심 피사체가 **글 내용·실제 한국 환경**과 일치하는가 (STEP 3-3 기준)
- 글 제목을 아는 독자가 봤을 때 "글 내용과 맞는 이미지"라고 느낄 것인가
- 왜곡된 손·어색한 텍스트·SF풍 그래픽·서구식 환경 등 이상 요소가 없는가
- 다양성 규칙(3-7)을 해치지 않는가 — 앞서 채택한 이미지와 카메라 거리·피사체 유형·주인공 소재가 겹치면 다른 쪽을 고른다
- 🆕 **(v5.0) 썸네일 3초 테스트** — 그리드 썸네일 크기(318px)에서 주제가 읽히는가. 안 읽히면 피사체를 더 크게 잡아 재생성. **그리드 판정은 이 테스트를 자동으로 수행하는 셈**이라 v5.1에서 오히려 정확해졌다
- **둘 다 부적합할 때만** 재생성한다. 이때 **밋밋함이 사유면 '더 정확하게'가 아니라 '사건을 추가'하는 방향으로** 고친다 — 동사(흘러내리는·잘린·떨어지는)와 배수를 문장에 넣는다. 동일 프롬프트 재전송 금지. 수정 1회 후에도 어긋나면 해당 이미지 건너뜀.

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

### STEP 6: 이미지 탭에서 WP admin 새 창 열기 → postMessage로 이미지 업로드 (v6.1 — 실행 탭이 바뀌었다)

**핵심:** `window._img*` 를 가진 탭에서 WP REST API를 직접 fetch하면 CORS로 차단된다. 기존 WP admin 탭에 대한 window 참조도 얻을 수 없다. 유일하게 작동하는 방법은 그 탭에서 `window.open()`으로 새 WP admin 창을 열고 그 참조에 postMessage를 보내는 것이다.

🌐 **(v6.1) `window._img*` 는 이제 Flow 그리드 탭이 아니라 5-5의 이미지 탭(`flow-content.google`)에 있다.** 그러므로 6-1·6-3은 **이미지 탭에서** 실행한다. Flow 그리드 탭에서 실행하면 `window[key]` 가 전부 undefined 라 `sent:0` 이 된다.

**6-1. 이미지 탭에서 새 WP admin 창 열기:**

⛔ **(v3.3 백포트) 두 번째 인자 `'_blank'` 를 넘기지 않는다.** `'_blank'` 로 열린 탭은 Chrome MCP 탭 그룹 **밖에** 생성되어 `tabs_context_mcp` 목록에 나타나지 않고, 그 결과 6-2의 리스너 주입이 불가능해져 업로드 경로 전체가 막힌다.

```javascript
// 이미지 탭(flow-content.google)에서 실행 — 새 tabId가 생성됨
window._wpWin = window.open('https://0and1life.com/wp-admin/media-new.php');
window._wpWin ? 'window opened' : 'blocked'
// 6~8초 대기 후 tabs_context_mcp로 새 tabId 확인
```

**복구 절차** — 이미 `'_blank'` 로 열어 탭이 목록에 없다면, 이미지 탭에서 아래를 실행해 닫고 위 코드로 다시 연다. `window._img*` 는 이미지 탭 heap에 그대로 남아 있으므로 **이미지 재생성은 필요 없다.**

```javascript
window._wpWin.close();
window._wpWin = window.open('https://0and1life.com/wp-admin/media-new.php');
'reopened:' + !!window._wpWin
```

**6-2. 새 WP admin 탭에 postMessage 리스너 주입:**

⚠️ `media-new.php` 에는 **`wpApiSettings` 가 정의되어 있지 않다.** 리스너를 붙이기 전에 REST nonce를 먼저 확보해 `window._nonce` 에 담고, 리스너 안에서는 `wpApiSettings.nonce` 대신 `window._nonce` 를 쓴다:

```javascript
const s = Array.from(document.querySelectorAll('script:not([src])')).map(x => x.textContent).join('\n');
const m = s.match(/apiFetch\.createNonceMiddleware\(\s*["']([a-f0-9]+)["']/);
window._nonce = m ? m[1] : (window.wpApiSettings ? wpApiSettings.nonce : null);
'nonce: ' + (window._nonce ? 'ok' : 'MISSING')
```

새로 열린 WP admin 탭에서 실행:

```javascript
window._uploadedIds = [];
window._upErrors = [];
window.addEventListener('message', async (e) => {
  if (!e.data || !e.data.dataUrl) return;
  const {dataUrl, filename, altText} = e.data;
  try {
    const arr = dataUrl.split(','), mime = arr[0].match(/:(.*?);/)[1];
    const bstr = atob(arr[1]);
    const u8 = new Uint8Array(bstr.length);
    for (let i = 0; i < bstr.length; i++) u8[i] = bstr.charCodeAt(i);
    const fd = new FormData();
    fd.append('file', new Blob([u8], {type: mime}), filename);
    const res = await fetch('/wp-json/wp/v2/media', {
      method: 'POST',
      headers: {'X-WP-Nonce': window._nonce},
      body: fd
    });
    const json = await res.json();
    if (json.id) {
      await fetch('/wp-json/wp/v2/media/' + json.id, {
        method: 'POST',
        headers: {'X-WP-Nonce': window._nonce, 'Content-Type': 'application/json'},
        body: JSON.stringify({alt_text: altText})
      });
      window._uploadedIds.push({id: json.id, url: json.source_url, alt: altText, tag: filename});
    } else {
      window._upErrors.push(filename + ' >> ' + JSON.stringify(json).slice(0, 150));
    }
  } catch (err) { window._upErrors.push(filename + ' >> ' + err.message); }
});
'listener ready'
```

**6-3. 이미지 탭에서 전 이미지를 한 번에 전송 (v5.1 — 건별 대기 폐지 · v6.1 실행 탭 변경):**

⛔ **(v5.1) 전송 사이에 6~8초씩 기다리지 않는다.** 업로드는 서로 독립적이고 리스너가 비동기라 **연속 전송해도 안전**하다. v4.0 방식(건별 8초 대기 + 건별 확인)은 5장 기준 약 40초와 호출 8회를 그냥 버렸다.

```javascript
// 이미지 탭에서 1회 실행 — 전 이미지를 연속 전송
const SLUG = 'SLUG';
const SEND = [
  ['_imgHero', 'hero', 'ALT_HERO'],   // hasStockImg인 경우만
  ['_img1',    '1',    'ALT_1'],
  ['_img2',    '2',    'ALT_2'],
  ['_img3',    '3',    'ALT_3']
];
let sent = 0;
for (const [key, n, alt] of SEND) {
  if (!window[key]) continue;
  window._wpWin.postMessage({
    dataUrl: window[key],
    filename: '0and1life-' + SLUG + '-' + n + '.webp',
    altText: alt
  }, 'https://0and1life.com');
  sent++;
}
'sent:' + sent
```

전송 후 WP admin 탭에서 **1회만 폴링**한다 (건별 확인 폐지):

```javascript
// 목표 개수에 도달할 때까지 최대 40초 폴링 — 호출 1회로 끝난다
window._upPoll = null;
(async () => {
  for (let t = 0; t < 20; t++) {
    if (window._uploadedIds.length + window._upErrors.length >= N_SENT) break;
    await new Promise(r => setTimeout(r, 2000));
  }
  window._upPoll = 'up:' + window._uploadedIds.length + ' err:' + window._upErrors.length
    + ' ids:' + window._uploadedIds.map(u => u.id).join(',')
    + ' tags:' + window._uploadedIds.map(u => u.tag.replace('0and1life-' + 'SLUG', '')).join(',');
})();
'polling'
```

```javascript
window._upPoll + (window._upErrors.length ? '\nERR: ' + window._upErrors.join(' | ') : '')
```

ℹ️ **(v6.1) `window._uploadedIds` 는 업로드 '도착 순'이라 hero·1·2·3 순서가 보장되지 않는다** (2026-09-04 실측: `hero,3,1,2`). STEP 7에서는 배열 인덱스가 아니라 **파일명 태그로 매핑**한다 — `window._byTag = {}; window._uploadedIds.forEach(u => { const m = u.tag.match(/-(hero|\d)\.webp$/); window._byTag[m[1]] = u; });` 후 `[_byTag['1'], _byTag['2'], _byTag['3']]` 를 본문 순서로 쓴다.

⚠️ 생성 이미지 파일명은 반드시 `0and1life-` prefix를 유지한다 — STEP 2 분류기 ④단계가 이 prefix로 데코를 확정하므로, 규칙을 어기면 다음 실행에서 그 이미지가 미분류(unknown)로 떨어진다.

ℹ️ **(v3.4 백포트) 업로드 결과를 여러 탭에 나눠 받았다면**, `window._uploadedIds` 를 합치는 대신 WP admin 탭에서 미디어를 slug로 재조회해 한곳에 모은다:

```javascript
window._media = null;
fetch('/wp-json/wp/v2/media?search=0and1life-SLUG&per_page=20&_fields=id,slug,source_url,alt_text', {
  headers: {'X-WP-Nonce': window._nonce}
}).then(r => r.json()).then(d => { window._media = {}; d.forEach(x => window._media[x.slug] = {id: x.id, url: x.source_url, alt: x.alt_text}); });
```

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

### STEP 7.5: 최종 육안 검증 (필수)

저장 후 **프론트엔드 프리뷰**(`https://0and1life.com/?p=POST_ID&preview=true`)를 열고 **스크롤하며 삽입된 이미지 전부를 스크린샷으로 확인**한다.

**(v3.4 백포트) 먼저 기계 검증을 돌려 수치를 확보한다:**

```javascript
const H = document.documentElement.scrollHeight;
const imgs = Array.from(document.querySelectorAll('article img, .entry-content img')).filter(i => i.naturalWidth > 300);
imgs.map(i => i.src.split('/').pop().split('?')[0].replace('0and1life-SLUG', 'OL').slice(0, 30)
  + ' nw' + i.naturalWidth + ' @' + Math.round((i.getBoundingClientRect().top + window.scrollY) / H * 100) + '%').join('\n')
 + '\n--- TOC:' + document.querySelectorAll('#ez-toc-container, .ez-toc-container').length
 + ' h2:' + document.querySelectorAll('article h2').length
 + ' tables:' + document.querySelectorAll('article table').length
 + ' broken:' + Array.from(document.querySelectorAll('article img')).filter(i => i.complete && i.naturalWidth === 0).length
```

- **TOC 컨테이너가 정확히 1개**인가? (2개면 본문에 목차가 박제된 것 — STEP 3-1 복구 절차 필요)
- 이미지가 **본문 전체에 고르게 퍼져 있는가?** 히어로 없는 글은 대략 10~15% / 45% / 70%, 히어로 있는 글은 0% / 30% / 50% / 65% 부근
- `broken` 이 0인가? 모든 `nw`(naturalWidth)가 정상인가? (**v5.4 산출물은 `nw 1100`**, v4.0~v5.3 산출물은 1226)
- h2·표 개수가 삽입 전과 같은가?

🆕 **(v5.4) srcset 주입 여부를 렌더 기준으로 확인한다 — 이 검사가 통과해야 다운스케일 효과가 실제로 난다:**

```javascript
Array.from(document.querySelectorAll('.entry-content img')).filter(i => i.naturalWidth > 300)
  .map((i, n) => n + ' disp:' + Math.round(i.getBoundingClientRect().width) + 'px'
    + ' nw:' + i.naturalWidth
    + ' srcset:' + (i.getAttribute('srcset') ? 'YES(' + (i.getAttribute('srcset').split(',').length) + ')' : 'NO')
    + ' sizes:' + (i.getAttribute('sizes') ? 'YES' : 'NO')
    + ' cls:' + (/wp-image-\d+/.test(i.className) ? 'YES' : 'NO')
    + ' loading:' + (i.getAttribute('loading') || 'none')).join('\n')
```

  - 생성 이미지는 전부 `srcset:YES` · `cls:YES` 여야 한다. **하나라도 `NO` 면 그 이미지는 원본이 통째로 전송되고 있다**
  - 히어로는 `loading:none`(또는 `eager`), 본문 이미지는 `loading:lazy` 여야 한다
  - 증빙 캡처는 Draft 루틴 소관이라 `NO` 가 나올 수 있다 — 이 루틴에서 고치지 말고 **STEP 8에 별도 항목으로 보고**한다

**이어서 육안으로 확인한다:**

- 🆕 **(v5.0) 이미지마다 "무슨 일이 벌어지는가"를 한 문장으로 말할 수 있는가?** 전부 '있다/놓여 있다'로 끝나면 그 회차는 프롬프트 설계가 실패한 것이다 — 보고에 명시하고 다음 회차 개선안을 남긴다
- 🆕 **(v5.0) 같은 이미지가 두 번 나오지 않는가?** (스톡 2개 교체 시 특히 확인 — `dupImg` 와 육안 둘 다)
- 🆕 **(v5.3) 같은 src가 2회 잡혔다고 곧바로 중복으로 보고하지 않는다 — 가시성을 먼저 확인한다.** GeneratePress 계열 테마는 대표이미지를 `.featured-image.page-header-image-single` 로 한 번 더 출력하는데, 이 사이트는 **CSS로 `display:none` 처리**돼 있어 화면에는 히어로가 1장만 보인다. 아래로 판정한다:

```javascript
const f = document.querySelector('.featured-image.page-header-image-single');
f ? (() => { const cs = getComputedStyle(f);
  return 'display:' + cs.display + ' vis:' + cs.visibility
   + ' h:' + Math.round(f.getBoundingClientRect().height)
   + ' offsetParent:' + (f.offsetParent ? 'yes' : 'no'); })()
  : 'no theme featured-image block'
```

  `display:none` · `h:0` · `offsetParent:no` 이면 **정상이며 결함이 아니다.** 2026-08-19 Post 1175에서 기계 검증이 히어로를 `0%`·`2%` 두 번 잡았으나 실제 화면은 1장이었고, Post 1160도 동일 구조였다. 이 확인 없이 "중복"으로 보고하면 멀쩡한 배치를 뜯게 된다.
- 각 이미지의 피사체가 글 내용·주변 섹션과 맞는가?
- 🆕 **(v5.3) 생성 이미지와 증빙 캡처가 붙어 있지 않은가?** 렌더 기준으로 **두 이미지 사이 간격이 5%pt 미만**이면 STEP 4의 배제 규칙이 제대로 안 돈 것이다. 2026-08-19 정상 사례: 히어로 2% → 증빙 29% → 38% → 53% → 70%
- 다양성 규칙(3-7)이 지켜졌는가 — 같은 구도·같은 피사체 유형·같은 주인공 소재가 반복되지 않는가?
- 히어로/대표이미지가 정상 반영됐는가?
- 🆕 **(v5.5) 제목이 히어로 이미지 위에 얹혀 있는가?** 글 맨 위를 스크린샷으로 보고, **제목 자리가 단색 박스(초록 등)로 남아 있으면 실패**다 — 7-2.6 병합이 안 돌았거나 조건 판정이 어긋난 것이다. 아래로 렌더 기준 확인:

```javascript
const fig = document.querySelector('.entry-content figure h1, article figure h1');
const box = document.querySelector('.entry-content h1, article h1');
'h1InFigure:' + (fig ? 'YES' : 'NO')
 + ' | h1Bg:' + (box && box.parentElement ? getComputedStyle(box.parentElement).backgroundColor : '-')
 + ' | heroTop:' + (() => { const i = document.querySelector('.entry-content img'); return i ? Math.round(i.getBoundingClientRect().top + window.scrollY) : '-'; })()
```

  `h1InFigure:YES` 면 정상이다. `NO` 이고 `h1Bg` 가 투명이 아닌 색이면 **초록 박스가 그대로 남은 상태**이므로 7-2.6을 다시 돌린다
- 🆕 **(v6.0) 모바일 375px에서 제목이 이미지 안에 온전히 들어가는가?** 데스크톱만 보면 절대 발견되지 않는 결함이다 (2026-08-31에 13건이 이 방식으로 누락돼 있었다). **`resize_window` 는 이 사이트에서 뷰포트를 바꾸지 못하므로**(`innerWidth` 가 그대로다) **같은 원점 아이프레임으로 실측**한다:

```javascript
// (v6.0) 375px 아이프레임 실측 — 프리뷰/발행 페이지에서 실행
const f = document.createElement('iframe');
f.style.cssText = 'position:fixed;left:-4000px;top:0;width:375px;height:1000px;border:0';
f.src = location.pathname + '?nc=' + Date.now();
document.body.appendChild(f);
await new Promise(r => { f.onload = r; setTimeout(r, 15000); });
await new Promise(r => setTimeout(r, 2000));
const d = f.contentDocument;
const fig = d.querySelector('.entry-content figure');
const cap = fig && fig.querySelector('figcaption');
const h1 = cap && cap.querySelector('h1');
const out = !fig ? 'NO-HERO' : (() => {
  const fb = fig.getBoundingClientRect(), cb = cap.getBoundingClientRect();
  const over = -Math.round(cb.top - fb.top);
  return 'vw' + f.contentWindow.innerWidth + ' figH' + Math.round(fb.height)
    + ' capH' + Math.round(cb.height) + ' 여유' + (-over) + 'px'
    + ' fs' + f.contentWindow.getComputedStyle(h1).fontSize + (over > 0 ? '  ❌넘침' : '  ✅');
})();
f.remove(); out
```

  - **여유가 0 이상이면 통과.** 음수면 제목 윗줄이 잘린 것이므로 7-2.6b를 다시 돌린다
  - 여유가 **10px 미만이면 320px(구형 아이폰 SE)에서 위험**하므로 `f.style.width` 를 `320px` 로 바꿔 한 번 더 본다
  - 2026-08-31 기준 정상 예시: 375px에서 `figH204 capH145 여유60px fs16.5px ✅`, 320px에서 여유 6px
- 🆕 **(v7.3) 설명컷(모션 MP4·정적 WebP)이 실제로 보이는가?** 프리뷰에서 실행:

```javascript
const H = document.documentElement.scrollHeight, out = [];
for (const v of document.querySelectorAll('.entry-content figure.ol-motion video')) {
  v.scrollIntoView({block: 'center'}); await new Promise(r => setTimeout(r, 2500));
  const r = await fetch(v.currentSrc || v.src, {headers: {Range: 'bytes=0-63'}});
  const s = String.fromCharCode(...new Uint8Array(await r.arrayBuffer()));
  out.push('video ' + r.status + ' ' + r.headers.get('content-type') + ' ftyp:' + s.includes('ftyp') + ' moovEarly:' + s.includes('moov')
    + ' rs' + v.readyState + ' paused:' + v.paused + ' w' + Math.round(v.getBoundingClientRect().width)
    + ' @' + Math.round((v.getBoundingClientRect().top + scrollY) / H * 100) + '%');
}
for (const im of Array.from(document.querySelectorAll('.entry-content img')).filter(i => /0and1life-motion-/.test(i.src) && !/poster/.test(i.src)))
  out.push('still srcset:' + (im.getAttribute('srcset') ? 'Y' : 'N') + ' @' + Math.round((im.getBoundingClientRect().top + scrollY) / H * 100) + '%');
out.join('\n') + '\nsvgInBody:' + document.querySelectorAll('.entry-content svg').length + ' vis:' + document.visibilityState
```

  - `206 · video/mp4 · ftyp:true · moovEarly:true` 면 통과다. MCP 탭이 백그라운드(`vis:hidden`)이면 Chrome이 미디어 로딩을 미뤄 `rs0 · paused:true` 가 나온다 — **고장이 아니다** (2026-10-04 실측, KoreaPlug 10-02 동일)
  - 스크린샷 1장으로 모션 자리에 **포스터(완성 상태)** 가, 정적 자리에 그림이 보이는지 눈으로 확인한다
  - `svgInBody` 가 이번 회차에 늘었다면 인라인 SVG가 잘못 들어간 것이다 — 🔴 보고
  - 설명컷 위치도 STEP 4의 증빙 ±5%pt 규칙과 인접 이미지 간격 5%pt 이상 규칙을 똑같이 따른다
- 증빙 캡처가 원래 자리에 그대로 있는가? (`window._evGuard` 확인)
- **워터마크 흔적(✦)이 남아 있지 않은가?** — 남아 있으면 STEP 5-4의 `cropRight` 값을 늘려 재캡처하거나, 이미 업로드된 파일을 0and1life.com **동일 출처**에서 canvas로 다시 읽어 재크롭·재업로드한다.
- 표·TOC·내부링크 등 기존 요소가 삽입으로 깨지지 않았는가?
- **글 상태가 원래대로인가?** (`draft` 는 `draft` 그대로여야 한다)

**뒷정리:** 검증이 끝나면 이 루틴이 만든 탭(Flow 그리드 탭, 이미지 탭, media-new 탭)을 `tabs_close_mcp` 로 모두 닫는다. ⚠️ **(v6.1) 탭을 닫은 직후 같은 `browser_batch` 안에서 다른 탭에 navigate 하면 "not in the same group" 오류가 난다** (2026-09-04 실측). 닫기는 배치 마지막에 두거나, 닫은 뒤 `tabs_context_mcp` 를 한 번 다시 부른다. 사용자가 결과를 바로 볼 수 있도록 **프리뷰 탭 1개만 남긴다.**

---

### STEP 8: 완료 보고

완료 후 아래 내용을 출력:

- 처리한 글 제목 및 Post ID
- **STEP 2 분류 결과 표**: 이미지별 `파일명 => 증빙/스톡/데코 [판정근거]`, 그리고 evidence/stock/deco/genCount
- `unknown`이 있었다면 수동 확인 결과와 재계산된 genCount
- 삽입·교체된 이미지 (media ID + 렌더 기준 위치 %)
- 최종 imgCount, 불가침 검증(`window._evGuard`) 결과 — **blocks·ezToc·h2·table 항목 포함**
- **(v3.4) 글 상태**: 시작 시 status → 종료 시 status. 전환이 발생했다면 복구 여부까지 명시
- **(v4.0) raw 오염 점검 결과**: v3.1 이하로 처리된 글에서 `ezToc>0` 또는 `blocks=0` 이 발견되면 해당 Post ID를 모두 나열하고 **사용자 확인 후 복구**를 제안한다
- 대표이미지: 선정된 이미지, 선정 이유, 설정 결과 (`window._featuredResult`)
- 🆕 **(v5.0) 이미지별 훅 문장**: 본문에서 뽑은 인용 한 줄과, 그것을 어떤 물리량(길이·높이·두께 배수)으로 번역했는지
- 🆕 **(v5.0) 장면 설계 검증**: 이미지별 "무슨 일이 벌어지는가" 한 문장. 상태 서술이면 그 이유와 재생성 여부
- 🆕 **(v5.0) 스톡 교체 내역**: 스톡 N개 중 히어로 1 + 본문 (N−1), `dupImg` 값, 남은 플레이스홀더 수
- 피사체 정확성 검증: 각 이미지별 통과/재시도/건너뜀 여부, **2장 중 어느 쪽을 채택했는지**
- Skip된 경우 그 이유
- **(v4.0) 생성 소요시간**: 이미지별 생성 대기 시간을 기록한다. 한 쌍이 90초를 넘긴 건이 있으면 Flow 지연으로 보고한다
- 🆕 **(v5.1) 실행 효율**: 총 도구 호출 수와 Flow 구간 소요시간. 그리드 이탈 횟수(**0이어야 정상**), 대상 탐색 경로(WP 1회 / Notion 폴백)
- 🆕 **(v5.3) 삽입 위치 대 증빙 간격**: 렌더 기준 이미지 위치를 나열하고, 인접 두 장의 최소 간격이 **5%pt 이상**인지 명시한다. 자동 배제 규칙이 후보를 몇 개 잘라냈는지도 함께 적는다
- 🆕 **(v5.4) 이미지 전송 최적화 결과**: 캡처 해상도(`TARGET_W` 값 포함)와 장당 KB, 렌더 기준 `srcset:YES/NO` · `cls:YES/NO` · `loading` 값. 생성 이미지 중 하나라도 `NO` 면 실패로 보고한다. 증빙 캡처가 `NO` 인 것은 Draft 루틴 소관이므로 별도 항목으로 분리해 적는다
- 🆕 **(v5.3) CDP 타임아웃 발생 횟수**: `Runtime.evaluate`(45초)·`Page.captureScreenshot`(30초) 각각 몇 회였고 어떻게 복구했는지. 폴링 폴백이 발동했다면 그 사실을 남긴다 — 이 수치가 다음 회차의 루프 상한을 조정하는 근거가 된다
- 🆕 **(v6.1) 투입 대기 기록**: 전송 버튼 `disabled` 로 대기한 건수와 대기 시간, `boxLen` 실패로 재클릭한 건수, 프롬프트 병합 사고 여부(**0이어야 정상**). 병합이 났다면 Flow 그리드에 남은 폐기물 인덱스를 적는다 (WP 미업로드라 삭제 대기 항목은 아니다)
- 🆕 **(v6.1) 캡처 경로**: 이미지 탭 출처(`flow-content.google`)·해시 길이·`_capDims`. 그리드 탭에서 taint 오류가 났다면 그 사실을 남긴다
- 🆕 **(v5.5) 헤더 병합 결과**: `window._headerMerge` 판정값(`headerBox`/`heroFig`/`alreadyOverlay`)과 `merged` 여부, 렌더 기준 `h1InFigure:YES/NO`. **B형(초록 박스+독립 히어로)이 감지됐다면 그 사실을 반드시 남기고, 2회 연속이면 🔴 「Writer 헤더 템플릿 점검 필요」로 올린다**
- 🆕 **(v5.5) UI 오탐 발생 여부**: ⓐ 5-3 폴링의 `same` 이 2 이상으로 올라가 스크린샷 폴백을 썼는지 ⓑ 5-2 포커스 검증에서 상단 검색창이 잡혀 재클릭했는지 ⓒ 필터 칩 해제가 필요했는지. **세 항목 모두 "없음"이면 한 줄로 "UI 오탐 없음"만 적는다**
- 🆕 **(v5.9) 뷰포트·전송 사고 기록**: ⓐ `zoom` 호출 횟수(**0이어야 정상**) ⓑ 뷰포트 고착이 발생했다면 그 시점과 탭 재생성 여부 ⓒ 전송 검증(`boxLen`)에서 실패로 잡혀 재클릭한 건수 ⓓ 인덱스 확정에 쓴 방법(`outline` 마킹 / RGB 서명). **모두 정상이면 한 줄로 "뷰포트·전송 사고 없음"만 적는다**
- 🆕 **(v6.0) 모바일 히어로 검증 결과**: 375px 아이프레임 실측의 `figH`/`capH`/`여유`/`fs` 를 그대로 적고, 여유가 10px 미만이면 320px 재측정 값도 함께 남긴다. `_evGuard` 의 `absCap`·`fixed26`(둘 다 0) · `gridArea`(3) · `clampCnt`(4)도 명시한다
- 🆕 **(v7.0) 슬롯 유형표**: 슬롯별 `photo/motion`, 판정 이유 한 줄("찍을 수 있는 장면인가"), 설명컷은 형식(막대·흐름·분기·타임라인·체크리스트)과 `_mfCheck` 결과·렌더 검증(1280/375) 결과·(v7.3) 업로드 미디어 ID(MP4·포스터·정적)·용량·프리뷰 `206/ftyp` 결과
- 🆕 **(v7.0) 촬영컷 사실감 판정**: 이미지별 AI 티 판정 통과 여부와 탈락 사유, 채택한 쪽. 그레인 강도(`GRAIN`)와 장당 KB
- 🆕 **(v7.0) 비용**: 사용한 도구와 크레딧 차감 여부 — **0이어야 정상**
- 🆕 **(v7.2) Flow 모델**: 사용한 모델(`Nano Banana Pro` / `Nano Banana 2`), 선택 근거(드롭다운의 Pro 크레딧 표시 내용), 크레딧 잔액 생성 전→후. 폴백했다면 그 사유
- 🆕 **(v7.4) HF 설명컷**: 슬롯별 경로(`HF stat_bars` / `HF steps_flow` / `SVG`) · HF 렌더 시간·용량 · HF 가 실패해 SVG 로 돌린 슬롯은 `stage·reason` 한 줄
- **삭제 대기 미디어**: 재크롭 등으로 남은 원본 미디어 ID를 나열하고 **사용자 확인을 요청**한다 (임의 삭제 금지)
- 루틴 자체의 오류·개선점이 발견됐다면 **수정할 조항 번호와 교체용 전문(前文)**을 함께 제시한다 — 사용자가 붙여넣기만 하면 되도록

---

### 중요 주의사항

- 🎞 **(v7.1) 이미지는 촬영컷과 Claude 제작컷(모션·정적) 두 종류다** (STEP 3-0). 판정 질문은 하나 — **"이 자리에서 독자에게 더 잘 설명하는 것은 사진인가, Claude 그래픽인가?"** 설명(수치·계산·분기·기한·순서)이면 Claude 제작컷, 분위기·실제 모습이면 Flow 촬영컷, 애매하면 Claude 제작컷. 히어로만 촬영컷 고정, 본문은 전부 Claude 제작컷이어도 된다
- 💸 **(v7.0) 비용 0원.** 크레딧이 드는 도구(Higgsfield 등 유료 생성 서비스, 크레딧 차감 옵션)는 쓰지 않는다 (2026-10-02 사용자 지시)
- 🍌 **(v7.2) Flow 모델은 `Nano Banana Pro` 우선 — 단 0크레딧일 때만** (2026-10-03 사용자 지시). 드롭다운에서 Pro의 크레딧 표시를 확인하고, 차감 표시가 있거나 애매하면 `Nano Banana 2` 로 폴백한다. 첫 쌍 생성 뒤 잔액이 줄었으면 즉시 Nano Banana 2로 전환하고 보고한다 (STEP 5-1 ③)
- 📷 **(v7.1) 촬영컷은 '밝은 일상 사진'이다** (STEP 3-2-R). 지인이 인스타에 올린 듯한 자연광·밝은 실내·high-key·장면 대부분 선명. 손해·경고성 글만 흐린 날 자연광의 차분한 톤. ⛔ 어둡고 무거운 분위기, 밤·단일 조명·강한 그림자, 공중에 뜬 물체, `the only bright accent`, 강한 보케, 풀프레임·대구경 렌즈 명시, 노이즈·JPEG·사용감 강조
- 🧩 **(v7.0) 설명컷은 3-10 규격을 그대로 따른다** — `viewBox 0 0 720 405`, 최소 글자 22, 모든 선택자·keyframes를 고유 ID로 시작, opacity는 모든 프레임에 명시, `prefers-reduced-motion` 필수, `<script>`·외부 URL 금지, 12KB 이하. **`_mfCheck` PASS + Playwright 1280/375 렌더 확인 + 저장 후 생존 확인** 세 관문을 모두 통과해야 한다. (v7.4) ⑨-HF 슬롯은 앞의 두 관문 대신 ⑨-HF 3 확인, 저장 후 생존 확인은 같다.
- 🎬 **(v7.3) 인라인 SVG를 본문에 넣지 않는다.** SVG는 설계 원본일 뿐이고, 모션은 **MP4 + 포스터 WebP**(`<figure class="ol-motion"><video autoplay muted loop playsinline poster>`), 정적은 **WebP `<img>`** 로 렌더·업로드해 넣는다 (3-10 ⑨⑩⑪). 2026-10-04 Post 2049에서 인라인 SVG가 사용자 화면에 보이지 않아 폐지했다 숫자는 본문 그대로 쓰고 새로 계산하지 않는다
- 📸 **(v5.8) 이 루틴은 Flow 생성 이미지만 쓰는 루틴이 아니다** (STEP 3-9). 글에 실제로 존재하는 제품·앱·서비스·기관이 나오고 실물 이미지가 필요하면 **넣는다.** 규칙은 셋 — ① **공식 출처**(프레스킷·공식 사이트 캡처·공식 채널)는 그냥 쓴다 ② **아마존 이미지는 핫링크만**, 자체 업로드 금지 ③ **출처 불명 이미지는 쓰지 않는다**(유일한 금지선). figcaption에 출처+확인일 병기, 개인정보 화면 제외. 실물 1장은 증빙으로 계산돼 생성이 1장 줄어든다
- Chrome이 열려 있고, 0and1life.com WP admin에 로그인되어 있어야 함
- **(v4.0 · v6.1) Google Flow(`flow.google.com`, 舊 labs.google)에 로그인되어 있어야 함** — Flow 프로젝트 URL은 STEP 5 상단 참조. `labs.google` URL은 `flow.google.com` 으로 리다이렉트된다
- 🌐 **(v6.1) 그리드 탭에서 canvas 캡처를 하지 않는다.** 이미지가 `flow-content.google` 교차 출처라 반드시 taint 된다. 5-5의 ⓐ(그리드 탭에서 `window.open(URL#URL들)`) → ⓑ(이미지 탭에서 `new Image()` 캡처) 경로만 쓰고, STEP 6은 **이미지 탭에서** 실행한다
- ⛔ **(v6.1) Flow 동시 생성은 2건까지다.** 3번째부터 전송 버튼이 `disabled` 로 잠긴다. 타이핑 → `disabled` 해제 폴링 → 클릭 → `boxLen` 검증을 **건별로** 돌리고, **한 배치에 두 번의 타이핑을 넣지 않는다** (2026-09-04: 프롬프트 2+3 병합 전송 실측)
- 🆕 **(2026-08-26) Flow가 계정 선택 화면으로 튕기면 `leejc0404@gmail.com` 을 클릭해 진행한다** (사용자 사전 승인). **비밀번호 입력 화면이 나오면 즉시 중단**하고 STEP 5 상단의 세션 만료 대응 절차를 따른다
- 🎛 **(v5.6) Flow 설정 `에이전트 OFF / 이미지 / 16:9 / Nano Banana Pro(0크레딧일 때만, 아니면 Nano Banana 2) / x2` 를 매 실행 눈으로 확인한다 (STEP 5-1).** '최초 1회'가 아니다 — 기본값이 실행마다 `x1`·`Nano Banana 2 Lite`·`동영상` 으로 돌아가 있었다. **에이전트 ON이면 프롬프트가 별도 채팅 세션으로 넘어가 재해석되고 생성이 전량 실패한다** (2026-08-26 KoreaPlug 실측: 2장 모두 `실패`, 세션 패널이 그리드를 덮어 인지도 늦었다 — 같은 Flow 프로젝트를 공유하므로 이 루틴도 동일 위험). 설정 변경은 칩 텍스트로 반영을 확인한다 (v6.2: 저장 버튼 없음)
- **(v4.0) 워터마크는 `cropRight = 150` 으로 잘라낸다** (Flow 워터마크는 상대좌표 0.925W·0.875H의 이미지 안쪽에 있음). 덮기(fillRect) 방식은 배경에 디테일이 있으면 사각형이 눈에 띄므로 금지
- 🆕 **(v5.4) 크롭 뒤 `TARGET_W = 1100` 으로 다운스케일한다.** 1024 미만으로 줄이면 WP가 `large` 사이즈를 만들지 않아 2배 DPI 화면이 뭉개진다 — 900 이하로 낮췄다면 STEP 8에 명시
- 🚨 **(v5.4) 삽입하는 모든 `<img>` 에 `class="wp-image-{미디어ID}"` 를 넣는다.** 이 클래스가 없으면 WordPress가 `srcset`·`sizes` 를 주입하지 않아 **리사이즈본이 전혀 쓰이지 않는다.** 저장 전 `_evGuard.noWpCls === 0` 을 반드시 확인
- 🆕 **(v5.4) 본문 이미지는 `loading="lazy" decoding="async"`, 히어로는 `fetchpriority="high"`.** 히어로는 LCP 요소이므로 lazy를 붙이면 오히려 느려진다
- **(v4.0 · v6.1) 캡처 대상은 `naturalWidth > 1000` 인 그리드 img 의 `src` URL** — 그리드에서 고른 인덱스의 URL을 이미지 탭으로 넘겨 그린다. 렌더 폭은 판정에 쓰지 않는다
- **(v3.4) 본문을 읽는 모든 REST 요청에 `context=edit` 필수. `content.raw` 가 없으면 중단한다 — `|| content.rendered` 폴백은 원본을 파괴한다**
- **(v3.4) 모든 저장 POST에 `status: window._origStatus` 를 동봉한다. 저장 후 status가 바뀌었으면 즉시 되돌리고 보고한다**
- REST API 검색 시 `status=any` 파라미터 필수 (없으면 draft 글이 검색되지 않음)
- ⚡ **(v5.2) `fire-and-read` 2회 호출 패턴 폐기** — `javascript_tool` 은 최상위 `await` 를 지원하고 마지막 표현식 값을 그대로 반환한다 (2026-08-18 실측: `await new Promise(...)` 가 2.2초 뒤 값 반환). `const d = await fetch(...).then(r=>r.json()); window._x = d; '요약'` 처럼 **fetch·폴링·캡처와 그 검증을 한 호출에 합친다.** window 변수 저장은 계속 하되, '읽기 위한 추가 호출'만 없앤다. STEP 2·3·5·7에서 호출이 절반으로 준다
- 🚨 **(v5.3) Chrome MCP의 실제 상한은 세 개다. 전부 지킨다**
  - `computer:wait` — **1회 10초**
  - `javascript_tool` (CDP `Runtime.evaluate`) — **45초**. 그러므로 JS 내부 `setTimeout` 루프는 **최대 30초(6×5초)** 로 잡고, 미완료면 같은 호출을 반복한다 (STEP 5-3)
  - `computer:screenshot` (CDP `Page.captureScreenshot`) — **30초**. 배치 안에서 실패하면 **스크린샷만 단독으로 한 번 더** 부른다 (2026-08-19 실측 4회 전부 재호출로 성공). **(v6.2) 단, 설정·상태 확인이 목적이면 재촬영하지 말고 JS 반환값으로 대체하고, 같은 자리에서 3회 연속 실패하면 탭을 다시 연다**
- 🚨 **(v6.2) 총량 상한 5장 계산에 `stock` 을 반드시 포함한다.** `genCount = min(3 - deco, 5 - evidence - deco - stock)`. 스톡은 히어로로 교체되면서 데코가 되므로 총량에 남는다. 舊 공식은 이를 빠뜨려 2026-09-08 Post 1626에서 **총 6장**을 만들 뻔했다. 생성 전 **`evidence + deco + stock + genCount ≤ 5`** 를 손으로 한 번 더 센다
- 🆕 **(v6.2) 분류기 ⑧단계 — WP 리사이즈본(`-225x300.jpg`)과 비-webp 사진(`.jpg`/`.png`/`.gif`)은 데코로 확정한다.** 증빙은 두 루틴 모두 `.webp` 로만 만들므로 안전하다. `.webp` 는 여전히 `UNKNOWN` 으로 남겨 사람이 본다
- 🆕 **(v6.2) Flow 설정에 `저장` 버튼은 없다.** 舊 지침의 "저장 버튼을 누른다"는 오류다. `x2` 는 5-1의 교정 JS로 클릭하고, **칩 텍스트(`Nano Banana Pro crop_16_9 x2`, 폴백 시 `Nano Banana 2 crop_16_9 x2`)로 반영을 확인**한다
- ⛔ **(v5.3) "JS 안에서는 시간 제한이 없다"는 v5.1·v5.2의 서술은 폐기한다.** 이 오해 때문에 2026-08-19 회차가 120초·35초 루프로 **2회 연속 타임아웃**을 냈다
- Chrome MCP의 scroll_amount는 최대 10 — 그리드 내 스크롤은 페이지 이동이 아니므로 캡처 전에 써도 무방하다 (하위 행의 후보를 볼 때 필요)
- 🆕 **(v5.1) 캡처 완료 전까지 Flow 그리드를 떠나지 않는다** — 에디터 진입·새로고침·주소창 이동 모두 금지. 복귀 시 그리드 재로딩에 20여 초가 든다 (실측 6s·14s 0개 → 26s 18개)
- 🆕 **(v5.1) 에디터 뷰는 쓰지 않는다.** 그리드 썸네일이 원본 해상도(1376×768)이므로 판정·캡처 모두 그리드에서 끝낸다. 세밀 확인은 **전체 스크린샷 재촬영**으로 한다 — **(v5.9) `zoom` 금지**
- 🆕 **(v5.1) 진행 상태 확인에 스크린샷을 먼저 쓰지 않는다.** JS 폴링이 반환하는 짧은 문자열로 판단한다. 스크린샷은 ⓐ 그리드 채택 판정 1장 ⓑ 최종 육안 검증 ⓒ **(v5.3) 폴링이 2회 연속 CDP 타임아웃일 때의 폴백**에만 쓴다
- 🆕 **(v5.3) 삽입 위치는 증빙 캡처의 ±5%pt 구간을 피한다** (STEP 4). 비율이 맞아도 증빙 옆이면 다른 h2를 고르고, 배제 후에도 섹션 주제가 안 맞으면 **주제를 비율보다 우선**한다
- 🆕 **(v5.3) 테마의 대표이미지 헤더(`.featured-image.page-header-image-single`)는 `display:none` 이다.** 기계 검증에서 히어로가 두 번 잡히는 것은 **정상**이며, `getComputedStyle` 확인 없이 중복으로 보고하지 않는다 (STEP 7.5)
- 🆕 **(v5.1) 클릭·입력·전송·대기는 `browser_batch` 로 묶어 1회 호출로 처리한다**
- 🆕 **(v5.1) 업로드 postMessage는 연속 전송 후 1회만 폴링**한다. 건별 대기 금지
- 🆕 **(v5.1) 대상 탐색은 WP REST(`status=draft,future&modified_after=`)가 1순위**, Notion은 0건이거나 제목·서브카테고리가 필요할 때만
- **이미지 생성 실패·부정확 시 재시도는 반드시 '수정된 프롬프트'로** (동일 프롬프트 재시도 금지). Flow는 1회에 2장을 주므로 먼저 **2장 중 채택**을 시도하고, 둘 다 부적합할 때만 수정 재시도한다. 수정 1회 후에도 부정확하면 해당 이미지 건너뜀
- **프롬프트 작성 전 본문을 반드시 읽고, 피사체 형태가 불확실하면 웹 검색으로 확인**
- 🆕 **(v5.0) 프롬프트는 '정확한 묘사'가 아니라 '사건 묘사'다.** 한 문장 테스트(3-2 ①)를 통과하지 못한 프롬프트는 전송하지 않는다. 전송 전 3-8의 7항목을 센다
- 🆕 **(v5.0) 본문 훅 문장 1개를 인용해 적고 그 한 줄만 그린다.** 훅 문장 없이 제목만 보고 만든 프롬프트는 무효
- 🆕 **(v5.0) 범용 은유 금지**(모래시계·저울·전구·퍼즐·돼지저금통·악수·빈 사무실·창밖 야경 단독 등) — 어느 글에나 어울리는 이미지는 이 글의 이미지가 아니다
- 🆕 **(v5.0) 손·팔 등 신체 부분 컷은 권장**(3장 중 1~2장). 금지 대상은 카메라 보고 웃는 정면 모델뿐
- 🆕 **(v5.0) 스톡 플레이스홀더가 2개 이상이면 첫 번째만 히어로, 나머지는 본문 이미지로 교체**하고 그만큼 삽입 개수를 줄인다 (STEP 4 · 7-2.5). 저장 전 `dupImg` 0 확인 필수
- 🚨 **(v5.5) 히어로 교체로 끝내지 말고 헤더 구조까지 본다** — 제목이 단색 박스에 남아 있으면 히어로가 아무리 좋아도 실패다. 7-2.6의 병합 판정을 매 회차 수행하고, `h1InFigure` 를 렌더 기준으로 확인한다
- 🆕 **(v5.5) 진행률 폴링을 맹신하지 않는다.** `prog()` 는 그리드 하위·가시 요소로 한정하고, 값이 **두 번 연속 안 움직이면(`same >= 2`) 스크린샷으로 판정**한다 (2026-08-25: 완료 후에도 `prog:4` 가 90초간 유지됨)
- 🆕 **(v5.5) 캡처 인덱스는 좌표가 아니라 `outline` 마킹으로 확인한다.** `getBoundingClientRect()` 가 4열 화면을 2열로 보고한 실측이 있다 (2026-08-25)
- 🆕 **(v5.5) Flow 첫 입력은 `document.activeElement` 로 포커스를 검증한 뒤 타이핑한다.** 상단 검색창에 들어가면 프롬프트가 유실되고 필터 칩까지 걸린다
- 🆕 **(v5.5) Flow 설정 패널은 `동영상` 으로 열려 있을 수 있고, `이미지` 를 누르면 비율 버튼 줄이 통째로 바뀐다.** ① 이미지 → ② 16:9 → ③ 모델 → ④ x2 순서를 지키고 ①과 ② 사이에 스크린샷으로 좌표를 다시 읽는다
- 🧨 **(v5.9) Flow 탭에서 `computer:zoom` 을 사용하지 않는다.** 2026-08-31 실측: zoom 호출이 `Page.captureScreenshot` 타임아웃과 함께 탭에 **뷰포트 에뮬레이션(981×184)을 고착**시켰고 `resize_window` 로 복구되지 않았다. 그 상태에서 프롬프트 1건이 전송되지 못하고 입력창에 잔류했으며, 상단 검색창 오염과 `동영상` 필터 칩이 동시에 걸렸다. 세밀 확인은 **전체 스크린샷 재촬영** 또는 **5-5의 RGB 서명**으로 대체한다. **이미 고착됐다면 유일한 복구는 탭을 닫고 새 탭에서 프로젝트를 다시 여는 것이다**
- 🆕 **(v5.9 · v6.1) 전송 버튼 좌표는 매번 JS로 확인하고, 전송 성공을 문자열로 검증한다.** `.ProseMirror` 입력창의 컨테이너에서 **마지막 버튼**(`aria-label="생성 시작"`, `window._findSend()`)의 rect를 스크린샷 좌표계로 환산해 클릭하고, 직후 `.ProseMirror` 의 `textContent.trim().length` 가 **20 미만**인지 확인한다. 舊 `arrow_forward` aria-label·`[role="textbox"]` 셀렉터는 현재 UI에 없다. 20 이상이면 전송 실패이므로 **다음 프롬프트를 타이핑하지 않는다** — 이어붙으면 두 프롬프트가 한 문장으로 섞여 둘 다 버려야 한다
- 🆕 **(v5.9) 스크린샷 좌표계와 뷰포트가 다를 수 있다.** 클릭 전에 `innerWidth` 를 읽어 `sc = 1568 / innerWidth` 로 환산한다. 그리드 열 수(4열/5열)도 창 크기에 따라 바뀌므로 **캡처 인덱스는 DOM 순서 + RGB 서명으로만 확정**하고 좌표로 추론하지 않는다
- 📱 **(v6.0) 히어로 제목 오버레이에 `position:absolute` 를 쓰지 않는다.** 절대위치 캡션은 자기 높이가 figure에 반영되지 않아 **좁은 화면에서 반드시 넘치고 `overflow:hidden` 에 잘린다.** `figure{display:grid}` + 세 자식 `grid-area:1/1` + `img{align-self:start}` / `figcaption{align-self:end}` 로 쓴다 (STEP 7-2.6 템플릿 A)
- 📱 **(v6.0) 히어로 제목·메타의 `font-size`·`padding` 은 `clamp()` 로만 쓴다.** 제목 `clamp(16px,4.4vw,26px)`, 메타 `clamp(11px,2.9vw,13px)`, 패딩 `clamp(14px,3.6vw,26px) clamp(14px,3.2vw,24px)`. 고정 26px은 375px 화면에서 캡션을 304px까지 키운다(이미지는 180px) — **제목 앞 2~3줄이 사라진다**
- 📱 **(v6.0) 저장 전 `_evGuard.absCap === 0` 과 `_evGuard.fixed26 === 0` 을 반드시 확인한다.** 히어로가 있는 글이면 `gridArea` 3 · `clampCnt` 4
- 📱 **(v6.0) 검증은 데스크톱만 보지 않는다.** `resize_window` 는 이 사이트에서 `innerWidth` 를 바꾸지 못하므로, **같은 원점 375px 아이프레임**으로 실측한다 (STEP 7.5). 2026-08-31에 오버레이 글 13건 전부가 데스크톱 검증만 통과한 채 모바일에서 잘려 있었다
- 🆕 **(v6.0) 히어로가 이미 오버레이형이어도 스타일 정규화는 매번 돌린다** (7-2.6b). `alreadyOverlay: true` 로 병합을 건너뛴 글에 舊 절대위치 캡션이 그대로 남아 있는 경우가 실제로 다수였다
- 글 제목(title)은 수정하지 않음
- 이미지 삽입 후 글 상태(publish/draft/future)는 변경하지 않음 — **발행·예약발행 전환은 어떤 경우에도 금지 (발행 결정은 항상 사용자 몫, 2026-08-01 사용자 지시)**
- **미디어 삭제는 어떤 경우에도 사용자 확인 후에만 수행한다** (2026-08-01 사용자 지시)
- (v3) **증빙 캡처 불가침**: 삽입·스톡 교체 어느 단계에서도 증빙 figure의 마크업·src·alt·figcaption을 수정하지 않는다. 저장 전 STEP 7-2.9로 확인한다
- (v3.2) **증빙 판정은 `evidence-capture` 클래스·`evidence-` 파일명만으로 하지 않는다.** v1.28(2026-08-02) 이전 글에는 이 마커가 없다. figcaption의 `Captured YYYY-MM-DD`, 공공 출처 도메인 파일명(`*-go-kr`, `korea-kr`, `kosis`, `hometax`, `work24`, `price-go`), alt의 조회·확인·캡처 단서까지 폴백으로 본다
- (v3.3) **`window.open` 에 `'_blank'` 금지** — 탭이 Chrome MCP 그룹 밖에 열려 리스너 주입이 불가능해진다 (STEP 6-1)
- (v3.3) **javascript_tool 반환값에 이미지 URL·쿼리스트링을 그대로 담지 않는다** — `[BLOCKED: Cookie/query string data]` 로 출력 전체가 막힌다. 집계값 먼저, 파일명은 축약·치환해서 출력
- **(v3.4) 삽입 위치는 h2의 '문자 위치' 기준으로 계산** — 헤딩 개수 분위는 이미지를 글 뒤쪽에 몰아넣는다 (STEP 4)
- **(v3.4) 장시간 window 상태가 필요한 작업은 `/wp-admin/` 대시보드가 아니라 `media-new.php` 에서 수행** — 대시보드는 간헐적으로 자체 리다이렉트를 일으킨다

---

## 🧾 마지막 STEP — 실행 기록 한 줄 (관제탑용 · 2026-10-12 추가)

이 루틴이 **어떤 경로로 끝나든**(정상 완료 · 대상 없음 · 조기 종료 · 오류 · 마감 중단) 끝내기 직전에 반드시 아래 한 줄을 남긴다. 관제탑이 이 기록으로 실제 성공·실패를 보여 준다. 실행을 시작할 때 KST 시각(HH:MM)을 기억해 둔다.

- 위치: `{CR}\control_tower\runs\YYYY-MM.jsonl` (PC 셸 `$HOME/mnt/Claude/control_tower/runs/`, 없으면 만든다)
- 한 회차에 한 줄만 덧붙인다. 기존 줄은 고치거나 지우지 않는다.
- `result`: `성공`(할 일을 다 함) · `부분`(일부만) · `건너뜀`(대상 없음) · `실패`(오류·마감)
- `count`: 이번 회차에 이미지를 채운 글 수(코드의 `0`을 그 수로 바꾼다). 없으면 0
- `summary`: 60자 이내 한 줄 / `warnings`: 사용자가 봐야 할 것만, 없으면 빈 목록
- 자격증명 값·URL 쿼리스트링은 넣지 않는다.

```bash
python3 - <<'PY'
import json, os, datetime
now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))
root = os.path.expanduser("~/mnt/Claude/control_tower/runs")
os.makedirs(root, exist_ok=True)
rec = {"routine": "4. 0and1life auto image insert", "file": "Schd_0and1Life-Image.md",
       "date": now.strftime("%Y-%m-%d"), "start": "{시작 HH:MM}",
       "end": now.strftime("%H:%M"), "result": "{성공|부분|건너뜀|실패}",
       "count": 0, "summary": "{한 줄 요약}", "warnings": []}
with open(os.path.join(root, now.strftime("%Y-%m") + ".jsonl"), "a", encoding="utf-8") as f:
    f.write(json.dumps(rec, ensure_ascii=False) + "\n")
PY
```
