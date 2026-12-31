# 0and1Life 이미지 루틴 — 부록 (참조 전용 · 본문이 가리키는 절만)

> 이 파일은 **실행 본문 `Schd_0and1Life-Image.md`가 가리킬 때만** 해당 절을 찾아 읽는다. 통째로 읽지 않는다.
> 본문과 이 부록이 다르면 **본문이 우선**이다.

## 찾아보기 (본문 § → grep 패턴)

| 본문 표기 | grep 패턴 | 내용 |
|---|---|---|
| §실행 환경 공통 | `실행 환경 공통` | 브리지 모드(device_bash 없음) 수행법 |
| §STEP 1 | `^### STEP 1` | Notion 보조 확인, WP 세션 만료 |
| §3-1 | `^#### 3-1` | raw 오염 글의 리비전 복구 |
| §3-10 | `^#### 3-10` | 설명컷 SVG·HF 제작·검증·렌더·업로드(⑥~⑪) |
| §5-1 | `^#### 5-1` | Flow 설정 패널·모델 선택·x2 교정 |
| §5-5 | `^#### 5-5` | 교차 출처일 때 이미지 탭 캡처 경로, RGB 서명 |
| §7-2.6 / §7-2.6b | `2.6) 히어로\|2.6b)` | 헤더 B형 병합, C형 반응형 정규화, 그 뒤 재검증(2.9) |

사용 예: `grep -n "^#### 3-10" Schd_0and1Life-Image.부록.md` → 다음 `^#### ` 줄 번호까지 `sed -n 'a,bp'`.

---

> 🖥️ **실행 환경 공통** — 이 블록이 문서 안의 옛 경로·셸 전제보다 우선한다.
> - **연결 폴더 루트 `CR`** = `get_device_info.connectedFolders` 첫 항목. 문서의 `{CR}`·`$HOME/mnt/Claude`·`~/mnt/Claude`는 모두 이 폴더를 가리킨다. 사용자 이름(`win`/`USER`)을 경로에 박아 쓰지 않는다.
> - **실행 모드**: 도구 목록에 `mcp__remote-devices__device_bash`가 있으면 **셸 모드**(문서의 bash 블록을 PC 셸에서 그대로). 없으면 **브리지 모드** — PC 미연결이 아니므로 종료하지 않고 아래로 바꿔 수행한다.
>   - 목록·존재 확인 = `device_list_dir` · 읽기 = `device_stage_files` → 클라우드 `/mnt/user-data/uploads/…`
>   - 쓰기·수정 = 클라우드에서 만들어 `/mnt/user-data/outputs/…`에 두고 `device_commit_files`(기존 파일은 스테이징 때 `mtimeMs`를 `expectedMtimeMs`로)
>   - 문서의 bash·python 블록 = 필요한 파일을 스테이징해 **클라우드 Bash**에서 `$HOME/mnt/Claude`를 스테이징 폴더(`/mnt/user-data/uploads/Claude`)로 바꿔 실행하고, 바뀐·새 파일만 커밋한다. 네트워크(WP REST·네이버 API 등)는 클라우드에서 된다. 자격증명은 스테이징한 `{CR}\pw.txt`에서 환경변수로만 읽고 값은 출력하지 않는다
>   - Windows에서만 되는 일(네이버 확장 큐·`py -3.12` 스크립트) = `{CR}\naver_blog\tasks\run\` · `tasks\pending\`에 JSON을 커밋하고 `device_list_dir`로 `run_done`·`done`을 기다린다(클라우드 `sleep 60`). 큐 서버가 60초 안에 ping에 답하지 않으면 그 부분만 건너뛰고 보고에 `⛔ 큐 서버 꺼짐`을 적는다
>   - 삭제는 어떤 모드에서도 문서가 허용한 것만, 브리지 모드에서는 할 수 없으므로 보고에 남긴다
>   - 마지막 '실행 기록 한 줄'은 `{CR}\control_tower\runs\YYYY-MM.jsonl`을 스테이징해 클라우드에서 한 줄 덧붙이고(코드의 `root`를 스테이징 폴더로) `expectedMtimeMs`와 함께 같은 경로로 커밋한다(없으면 새로 만든다)

### STEP 1: 대상 글 찾기 (WP 우선, Notion은 보조)

대상 조회는 본문 STEP 1의 WP REST 코드로 한다.

**1-B. Notion 확인 (본문 STEP 1에서 Notion 확인이 필요할 때만)**

**두 페이지 모두** `notion-fetch`로 확인한다.

- EFFICIENCY: `https://app.notion.com/p/37cbfe4a2ae1819f8664ff3d38fffe56`
- 나의이야기: `https://app.notion.com/p/37cbfe4a2ae181b9a9ced0b937edd344`

테이블 컬럼: `# | 제목 | 한줄 요약 | SEO | 서브카테고리 | 아웃→ | ←인 | 작성일 | Draft일`

⚠️ **WP 세션 만료 대응** — 처리는 본문 STEP 1대로 한다(로그인하지 않고 기록 후 종료). 로그인 폼에 자동완성이 채워져 있어도 클릭 금지. 사용자 조치 안내: "Chrome에서 https://0and1life.com/wp-admin 에 직접 로그인하고 '기억하기'를 체크해 주세요."

⚠️ **Notion 페이지가 커서 fetch 결과가 토큰 한도를 넘으면** 결과가 파일로 저장된다. 이때 전체를 다시 읽지 말고, 저장된 파일에 `grep`(최근 날짜 문자열) 또는 python 슬라이스로 **표 끝부분과 로그 tail만** 확인한다. `grep` 결과가 "Omitted long matching line"으로 막히면 매치 창을 `.{0,90}2026-08-18.{0,90}` 처럼 좁힌다(`.{0,300}` 은 막힌다).

**오늘 또는 어제 날짜**(YYYY-MM-DD)와 일치하는 **"Draft일"** 행을 모두 찾는다.
해당 행에서 **글 제목(한국어)**, **서브카테고리**, **한줄 요약**을 추출한다.
대상이 여러 건이면 **오래된 날짜부터** 각각 STEP 2 판정을 거쳐, genCount>0 이거나 스톡 교체가 필요한 글만 순서대로 처리한다 (이미 충족된 글은 skip — 중복 삽입 방지는 STEP 2 판정이 보장).

---

#### 3-1. 본문을 먼저 읽는다 (필수)

⛔ **`ezToc` 가 0이 아니거나 `blocks` 가 0이면 그 글의 `post_content` 는 이미 오염된 상태다**(rendered 가 저장된 것). 이때는 삽입을 진행하지 말고, 먼저 **리비전에서 원본을 복구**한 뒤 진행한다:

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

#### 3-10. Claude 제작컷 규격 — SVG로 설계 → MP4·WebP로 렌더해 업로드

> - **인라인 SVG를 본문에 넣지 않는다**(사용자 화면에서 보이지 않는다). 아래 ①~⑧은 **설계 원본(SVG)** 을 만드는 규격이고, 완성된 SVG는 ⑨에서 **모션 → MP4 + 포스터 WebP, 정적 → WebP** 로 렌더해 ⑩에서 업로드한다.
> - **정적(still) 제작컷도 같은 규격**이다. `<style>` 안에 `@keyframes`·`animation` 을 넣지 않는 것만 다르고, `prefers-reduced-motion` 블록은 생략해도 된다. 이 문서의 '설명컷'은 모션·정적을 모두 가리킨다.
> - **막대 비교·단계 흐름 두 형식은 HyperFrames 템플릿으로 먼저 만든다(⑨-HF).** 실패하면 그 슬롯만 ①~⑨ SVG 경로로 만든다. 분기도·타임라인·체크리스트는 SVG 경로다.
> - 모션 영상과 같은 내용의 정적 이미지를 한 글에 함께 넣지 않는다. 같은 캡션을 figure 안팎에 두 번 쓰지 않는다.

**① 형식 — 설계는 SVG + 내부 CSS 애니메이션, 게시는 파일**

- 설계 원본은 `<figure class="motion-figure">` 로 감싼 SVG 문자열이다. 이 문자열은 ⑦·⑧ 검증과 ⑨ 렌더에만 쓰고 **본문에는 넣지 않는다**
- ⛔ `<script>`, `<foreignObject>`, `<image>`, 외부 URL(`href="http…"`, `@import`, `url(`), 웹폰트 로드 금지 — **자급자족 SVG만**
- 용량 상한 **12KB** (보통 2~6KB)
- 렌더한 파일은 일반 이미지와 같다 — 정적 WebP는 `srcset`·`wp-image` 클래스 규칙(STEP 7)을 그대로 적용한다. MP4는 `<video>` 라 해당하지 않는다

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

**③ 디자인 규격**

- `viewBox="0 0 720 405"`(16:9), `width="100%"`, `style="display:block;height:auto;border-radius:8px;background:#f7f8f6"`
- **최소 글자 크기 22 (viewBox 단위)** — 375px 화면에서 약 11.5px가 된다. 권장: 제목·라벨 26, 보조 22, 강조 수치 38. ⛔ 20 이하는 모바일에서 읽히지 않는다
- 줄 간격은 글자 크기의 1.4배 이상 (제목 26 아래 보조 22를 두면 y 간격 ≥ 36)
- 색: 이득·정상 `#2e7d5b`, 손해·주의 `#c0392b`, 중립 `#555`, 글자 `#222`, 보조 `#666`. 강조색은 2개까지
- 폰트: `sans-serif` (테마 폰트 상속). 웹폰트 로드 금지
- 좌우 여백 40 이상, 텍스트 오른쪽 끝이 x=680을 넘지 않게 한다. 한글 26 크기는 1자 ≈ 26 단위이므로 **한 줄 최대 약 24자** — 넘으면 줄이지 말고 문장을 짧게 고친다

**④ 모션 규격**

- CSS `@keyframes` 만 쓴다. 주기 **6초 무한 반복**: 0~25% 등장 → 25~90% 정지(읽는 시간) → 90~100% 페이드 아웃
- ⚠️ `opacity` 를 애니메이션하면 **그 keyframes의 모든 프레임에 opacity를 명시**한다. 일부 프레임에만 쓰면 브라우저가 전 구간을 보간해 **정지 구간에서도 흐려진다** (⑦ 검증의 `kfOpacity` 가 잡는다)
- `animation-fill-mode: both`, 요소 간 지연 0.3~0.5초
- `@media (prefers-reduced-motion: reduce){ #ID *{animation:none!important} }` 필수. 이때 보이는 **기본 상태가 완성 상태**여야 한다 (막대는 다 자란 상태, 글자는 보이는 상태)
- **모든 CSS 선택자와 keyframes 이름은 그림마다 고유한 ID로 시작**한다: `mf-{slug 약칭}{슬롯 번호}` (예 `mf-mat2`). 같은 글의 다른 그림·테마 CSS와 충돌하지 않게 하기 위해서다

**⑤ 접근성·SEO**

- `role="img"` + `aria-labelledby="{ID}-t {ID}-d"`, `<title>`(핵심 메시지 한 줄, 60자 안팎) + `<desc>`(수치를 포함한 완결 문장)
- `<figcaption>` 은 **`그림: 본문 계산(기준 연도·조건) 재구성`** 형식으로 쓴다. 증빙과 혼동되지 않게 `Captured` 문구는 쓰지 않는다
- `data-mf="{slug}-{슬롯 번호}"` 속성을 figure에 넣는다 — 다음 회차 분류기와 사후 추적용

**⑥ 템플릿 (본문2 슬롯 예시)**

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
- figure 문자열은 ⑦ 검증을 위해 `javascript_tool` 에 **문자열 리터럴로 직접** 넣는다 (`window._motionSvg['2'] = String.raw\`...\``). 백틱이 문자열 안에 없으므로 안전하다. 본문 삽입에는 쓰지 않는다

**⑨-HF HyperFrames 템플릿 경로 ('가로 막대 비교'·'단계 흐름' 슬롯만 · 실패하면 그 슬롯은 ①~⑨ SVG 경로)**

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
   - 결과: 1280×720 · 24fps · 7.4초(등장 약 5.4초 + 완성 상태 2초 정지) — ⑨와 같은 규격·같은 파일명이라 ⑩ 업로드·⑪ 마크업·STEP 2 분류가 그대로 맞는다. 렌더는 보통 14초 안팎이다(첫 실행은 npm 내려받기로 1~2분 더)
   - 용량이 600KB 를 넘으면 그 슬롯은 ⑨ SVG 경로로 만든다(HF 출력은 다시 압축하지 않는다)
3. ⛔ **업로드 전 `Read` 로 직접 본다** — 포스터(완성 상태) 1장, 3초 지점 프레임 1장(`ffmpeg -ss 3 -i …mp4 -frames:v 1 mid.png`), 포스터를 375px 로 줄인 1장(`ffmpeg -i …-poster.webp -vf scale=375:-1 m375.png`). ⓐ 글자 겹침·잘림 ⓑ 375px 에서 가장 작은 글자가 읽히는가 ⓒ 막대 비율·숫자가 본문과 맞는가 ⓓ 오타 — ⑧ 과 같은 기준이다. HF 경로 슬롯은 ⑥~⑧(SVG 템플릿·정적 검증·Playwright 두 폭 촬영)을 하지 않고 이 확인으로 갈음한다. alt 는 ⑤ `<desc>` 기준(수치를 포함한 완결 문장), figcaption 은 ⑤ 형식(`그림: … 재구성`) 그대로다. **통과한 뒤에만** ⑩ 업로드 폴더에 넣는다: `mkdir -p /mnt/user-data/outputs/ol_motion && cp 0and1life-motion-$S-$N* /mnt/user-data/outputs/ol_motion/`
4. **종료코드 2 · 시간 초과 · 3에서 걸림** → 그 슬롯만 ①~⑨ SVG 경로로 처음부터 만든다. 같은 슬롯에서 HF 를 다시 시도하지 않는다. STEP 8 에 사유 한 줄.

**⑨ 파일 렌더 — 클라우드 `Bash` (Flow 생성 대기 시간에 병행해도 된다)**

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

- 결과는 1280×720 · 약 7.4초 루프(등장 5.4초 + 완성 상태 2초 정지)
- ⛔ **업로드 전 `Read` 로 프레임 2장(중간·마지막)과 정적 PNG를 직접 본다.** 글자 겹침·잘림·막대 비율을 여기서 잡는다
- 용량 목표 600KB 이하. 넘으면 `-crf 30`
- 렌더 실패(Chromium·ffmpeg 오류)면 그 슬롯을 촬영컷으로 돌리거나 비워 두고 STEP 8에 보고한다. **인라인 SVG로 되돌리지 않는다**

**⑩ WP 업로드 — `file_upload` 전용 파일 입력 경로 (postMessage 불필요)**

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
5. 슬롯별 figcaption은 본문 STEP 7-1 `SLOTS` 의 `cap` 에 넣는다 (예: `그림: 본문 증여세 계산표(2026년 세율, 신고 시) 기준 재구성`)

**⑪ 삽입 마크업 — 본문 STEP 7-1이 `window._mv` 로 만든다(`type:'motion'`·`'still'`)**

- `muted` + `playsinline` 이 없으면 모바일에서 자동재생되지 않는다
- 같은 정보가 본문 텍스트·표에도 있어야 한다 (모션만으로 정보를 전달하지 않는다 — 접근성·검색)

---

#### 5-1. 생성 설정 확인 (매 실행 필수)

**① 에이전트 끄기·설정 칩 확인은 본문 STEP 5-1 코드로 한다.** 에이전트 ON 상태로 제출하면 프롬프트가 별도 채팅 세션(`제목 없는 세션`)으로 넘어가 2장 모두 `실패` 하고, 세션 패널이 그리드를 덮는다. 세션 패널 우상단 `✕` 로 닫으면 그리드가 돌아온다. 실패분은 WP에 올라가지 않으므로 삭제 대기 항목이 아니다.

⛔ **② 설정 칩을 열어 4개를 모두 확인한다. 기본값이 실행마다 달라져 있다.**

- 모드: **이미지** (동영상 아님)
- 비율: **16:9**
- 장수: **x2** — 기본값이 `x1` 인 날이 많다. 칩이 `x1 x2 x3 x4` 로 붙어 있어 **x3를 잘못 누르기 쉬우니** 재확인
- 모델: 본문 STEP 5-1 우선순위의 0크레딧 모델. 기본값이 **`Lite`** 로 잡혀 있을 수 있다. 고르는 절차는 아래 ③을 따른다

⛔ **③ 모델 선택 — 0크레딧일 때만 상위 모델 (모델 이름은 본문 STEP 5-1 우선순위로 읽는다)**

1. **생성 전 크레딧 잔액을 기록한다.** Flow 화면(우상단 프로필·크레딧 표시 또는 설정 패널)에 보이는 크레딧 숫자를 `window._creditBefore` 로 적어 둔다. 숫자를 찾을 수 없으면 `unknown` 으로 적는다
2. 설정 패널의 모델 드롭다운을 열고 **스크린샷 1장**으로 `Nano Banana Pro` 항목 옆의 표시를 확인한다
   - **크레딧 소모 표시가 없거나 0** → **`Nano Banana Pro` 를 고른다**
   - **크레딧 숫자(예: `10 크레딧`)·코인 아이콘·`유료`·`Ultra` 등 차감/플랜 표시가 있음** → **`Nano Banana 2`(가운데)를 고른다**
   - **표시가 애매해서 판단이 안 됨** → `Nano Banana 2` 를 고른다 (비용 0원 원칙이 우선)
3. Pro를 골랐다면 칩 텍스트에 `Nano Banana Pro` 가 잡히는지 확인한다 (`Pro` 와 `2` 가 함께 보이면 잘못 잡힌 것이 아니라 표기 차이일 수 있으니 스크린샷으로 확인)
4. **첫 1쌍 생성이 끝나면 크레딧 잔액을 다시 읽는다.** `_creditBefore` 보다 줄었으면 **Pro가 크레딧을 쓴 것**이므로, 남은 프롬프트는 즉시 `Nano Banana 2` 로 바꿔 생성하고 STEP 8에 🔴 「Pro 크레딧 차감 확인 — 다음 회차부터 Nano Banana 2」로 보고한다. 이미 만든 1쌍은 그대로 채택 후보로 쓴다
5. 선택한 모델명·선택 근거(표시 내용)·잔액 전→후를 `window._modelPick` 에 적어 STEP 8 보고에 넣는다

**`x2` 는 좌표 클릭 대신 아래 JS로 교정한다.**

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

⛔ **`저장` 버튼을 찾지 않는다 — UI에 없다.** 클릭 즉시 반영되므로 **칩 텍스트로 반영을 확인**한다.

확인 후 입력바에 **`Nano Banana Pro ▭ x2`**(폴백 시 `Nano Banana 2 ▭ x2`)가 표시되면 정상이다. 이 표시가 5-2 투입 전 마지막 관문이다.

**패널은 `동영상` 모드로 열려 있을 수 있다**(칩이 `동영상 · 720p · 4s · x1`). **`이미지` 를 먼저 누르면 패널의 두 번째 줄이 `프레임/애셋` 에서 `16:9 / 4:3 / 1:1 / 3:4 / 9:16` 으로 통째로 바뀐다** — 즉 `이미지` 클릭 전에 잡아 둔 비율 버튼 좌표는 무효다. 순서를 반드시 **① 이미지 → ② 16:9 → ③ 모델(Pro 크레딧 확인 후 선택) → ④ x2** 로 지키고, ①과 ② 사이에 스크린샷을 한 장 넣어 좌표를 다시 읽는다.

**그리드 상단의 필터 칩을 먼저 확인한다.** `최신순` 옆에 `동영상 ✕` 같은 칩이 남아 있으면 **이미지가 하나도 안 보여** 그리드가 빈 것처럼 오인된다. 칩의 `✕` 를 눌러 해제한 뒤 진행한다.

#### 5-5. 캡처 — 이미지 탭에서 일괄 · 크롭 후 다운스케일

Flow 워터마크(✦)는 이미지 **모서리가 아니라 안쪽**, 상대좌표 **(0.925W, 0.875H)** 에 고정돼 있다. **우측 150px만 잘라내면** 세로 해상도 손실 없이 제거된다.

🌐 **그리드 이미지 출처가 `flow-content.google`(페이지 `flow.google.com` 과 다른 출처)일 때만 이 '이미지 탭' 경로를 쓴다**(본문 STEP 5-5). 이때 그리드 탭의 canvas 는 taint 되고(`Tainted canvases may not be exported`) `fetch(cors)`·`crossOrigin='anonymous'` 도 막힌다. 대신 **이미지 URL 자체를 새 탭으로 열면 그 탭의 출처가 `flow-content.google` 이 되어 같은 호스트의 나머지 이미지도 same-origin 으로 그릴 수 있다.**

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
- fragment(`#…`)는 서버로 전송되지 않으므로 서명을 깨뜨리지 않는다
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

- `PICK`·`KEYS` 는 **촬영컷 슬롯만** 만든다. 설명컷 슬롯 번호는 비워 둔다 (예: 슬롯 1·3만 촬영컷이면 `['_imgHero', '_img1', '_img3']`)
- 이제 `window._img*` 는 **이미지 탭**에 있다. STEP 6의 `window.open(WP)` 과 postMessage 는 **이 탭에서** 실행한다 (Flow 그리드 탭이 아니다)
- 이미지 탭은 STEP 6-3 전송이 끝난 뒤 `tabs_close_mcp` 로 닫는다. 그리드 탭은 STEP 7.5 뒷정리 때 닫는다

**왜 1100인가**: 원본이 1024px 미만이면 WordPress가 `large`(1024) 리사이즈본을 만들지 않아 2배 DPI 화면에서 뭉개진다.
**용량을 더 줄여야 하면 `TARGET_W` 만 900으로 낮춘다.** 화질 손실을 감수하는 선택이므로 값을 바꿨다면 STEP 8에 명시한다.

⚠️ **인덱스 확인 필수.** 캡처 전에 아래로 그리드 순서를 한 번 찍어 **어느 인덱스가 어느 프롬프트의 산출인지** 대조한다 (새 이미지가 앞쪽에 쌓인다).

```javascript
Array.from(document.querySelectorAll('img')).filter(i => i.naturalWidth > 1000)
  .slice(0, 12).map((i, n) => n + ':' + i.naturalWidth + 'x' + i.naturalHeight).join(' ')
```

🚨 **인덱스 대조에 `getBoundingClientRect()` 좌표를 쓰지 않는다 — 화면과 어긋나 엉뚱한 이미지를 캡처한다.** 대신 **`outline` 마킹 1회**(마킹 + 스크린샷)로 DOM 순서와 시각 순서가 일치하는지 확인한다.

```javascript
// 앞 4장에 색 테두리를 입힌다 — 0:빨강 1:연두 2:하늘 3:자홍
const all = Array.from(document.querySelectorAll('img')).filter(i => i.naturalWidth > 1000);
all.forEach((im, n) => {
  im.style.outline = '6px solid ' + (n===0?'red':n===1?'lime':n===2?'cyan':n===3?'magenta':'transparent');
  im.style.outlineOffset = '-6px';
});
'marked ' + all.length
```

- 이어서 스크린샷 1장을 찍어 **빨강이 좌상단 첫 칸인지** 확인한다. 일치하면 DOM 순서 = 시각 순서(좌→우, 위→아래)이므로 그대로 `PICK` 인덱스를 쓴다
- 캡처 코드(위 블록) 첫머리에서 `grid.forEach(i => { i.style.outline = 'none'; })` 로 테두리를 지운다. **테두리는 CSS이므로 `drawImage` 결과에는 들어가지 않지만**, 다음 스크린샷을 헷갈리지 않게 지우는 편이 낫다

**`outline` 마킹이 흔들리면 RGB 서명으로 쌍을 확정한다 (호출 1회 · 스크린샷 불필요).** 각 이미지를 8×5로 축소해 평균 RGB를 뽑는다. 프롬프트가 다르면 색 온도가 갈린다.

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

- **인접한 두 인덱스가 비슷한 값을 가지면 그 둘이 한 쌍**이다(예: 따뜻한 갈색 `rgb(140,121,87)`·`rgb(114,93,68)` vs 중성 회색 `rgb(94,97,91)`·`rgb(106,108,104)`)
- 이 값과 **투입 순서(최신이 인덱스 0, 마지막에 넣은 프롬프트가 앞)** 를 맞추면 좌표·레이아웃을 전혀 보지 않고 `PICK` 을 확정할 수 있다
- 쌍 안에서 어느 쪽을 채택할지는 **전체 스크린샷 1장**으로 판단한다 — RGB는 **쌍 식별용이지 품질 판정용이 아니다**
- 레이아웃 열 수는 창 크기에 따라 4열·5열로 바뀐다. `getBoundingClientRect()` 의 `top` 값이 같은 것끼리 한 행이므로, 행 구성이 궁금하면 rect를 **행 판정에만** 쓰고 **인덱스 확정에는 쓰지 않는다**

⛔ 교차 출처일 때는 RGB 서명도 **그리드 탭에서는 `getImageData` 가 taint 로 막힌다** — 서명이 필요하면 이미지 탭에서 URL 배열을 순회하며 같은 방식으로 뽑는다.

⛔ **캡처가 끝날 때까지 그리드를 떠나지 않는다.** 주소창 navigate·새로고침은 `window._imgUrls`·`window._imgWin` 을 날린다. 에디터 진입도 복귀 시 그리드 재로딩 20여 초가 들므로 금지한다.

---

### STEP 7: 글에 이미지 삽입·교체 및 저장

조립·저장은 본문 STEP 7-1·7-2 코드로 한다. 여기에는 본문 7-1이 가리키는 헤더 병합(2.6)·정규화(2.6b)와 그 뒤 재검증(2.9)만 둔다. 아래 코드는 본문 7-1이 만든 `window._finalContent`·`window._newContent`·`window._byTag` 를 그대로 쓴다.

- `skipped` 가 비어 있지 않으면 그 슬롯은 비운 채 진행하고 STEP 8에 사유를 남긴다. 설명컷은 ⑦ `_mfCheck` PASS · ⑧ 렌더 확인 · ⑨ 프레임 육안 확인을 통과해 ⑩에서 업로드된 것만 삽입한다. ⑨-HF 슬롯은 ⑦·⑧·⑨ 대신 ⑨-HF 3 확인을 통과해 ⑩에서 업로드된 것을 삽입한다.
- 🚨 글의 `post_date` 가 미래이면, `content` 만 POST해도 WP가 `draft` → **`future`(예약발행)** 로 스스로 승격시킨다. 그래서 **모든 저장 POST의 body에 `status: window._origStatus` 를 반드시 포함**한다.

**2.6) 히어로 헤더 오버레이 병합 — 제목이 단색 박스로 남지 않게 한다**

이 사이트의 표준 헤더는 **히어로 이미지 위에 제목을 얹는 오버레이형 `<figure>`**(아래 A)다. Writer 본문이 **색 헤더 박스 + 그 아래 독립 히어로 `<figure>`**(아래 B)로 쪼개져 있으면, 스톡 교체는 `<img>` 의 `src`·`alt` 만 바꾸므로 **B는 B인 채로 남는다.** 이때 A로 병합한다.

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

⛔ **메타 줄에는 날짜만 쓴다 — "읽는 시간 N분"을 넣지 않는다.** 날짜는 **실제로 내용을 고친 경우에만** 바꾼다. 기존 글은 일부러 찾아 고치지 않고, 아래 절차로 그 글의 헤더를 A로 정규화할 때만 "· 읽는 시간 N분"을 함께 뺀다.

⛔ **`position:absolute` 캡션은 금지한다**(캡션 높이가 figure 높이에 반영되지 않아 좁은 화면에서 넘친다). A의 그리드 스택만 쓴다.

⛔ **히어로 제목·메타의 `font-size` 와 `padding` 은 반드시 `clamp()` 로 쓴다**(고정 26px은 320px 화면에서 캡션이 이미지보다 커진다).

**판정과 병합 절차 (저장 전, 본문 STEP 7-1 조립 직후에 수행):**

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
- 이 병합은 **총 이미지 수를 바꾸지 않는다**

ℹ️ B형이 **2회 이상 연속으로 감지되면** STEP 8에 "Writer 헤더 템플릿 점검 필요"를 🔴로 올린다.

**2.6b) 반응형 정규화 — C형(절대위치 캡션)이 남은 글에 수행한다**

`alreadyOverlay: true` 로 병합을 건너뛴 글에도 **절대위치 캡션(C형)이 그대로 남아 있을 수 있다.** 표준 A형 글은 본문대로 그대로 둔다.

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
  evClass: cnt(before, /evidence-capture/g) + '->' + cnt(after, /evidence-capture/g),  // 이번에 넣은 official 수(window._off)만큼만 늘어야 함
  evName:  cnt(before, /\/evidence-/g)      + '->' + cnt(after, /\/evidence-/g),       // 이번에 넣은 evidence- 파일 수만큼만 늘어야 함
  pubSrc:  cnt(before, /go[-_.]kr/g)        + '->' + cnt(after, /go[-_.]kr/g),         // 줄면 안 됨(이번에 넣은 공식 이미지 파일명·주소만큼은 늘 수 있다)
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
window._guard() + '\n' + Object.entries(window._evGuard).map(([k, v]) => k + ': ' + v).join('\n')   // 첫 줄이 GUARD PASS 여야 7-2 저장이 풀린다
```

⛔ 위 검증(2.6·2.6b를 수행한 뒤의 재검증)에서 코드 주석의 기대값과 하나라도 어긋나면 **저장하지 않는다.** 원인을 해결한 뒤 다시 만든다.
- `wpImgCls` 증가분은 이번에 넣은 이미지 수와 같아야 한다. `stock` 이 →0이 아니면 교체되지 않은 플레이스홀더가 남은 것이다.
- 히어로가 있는 글이면 `gridArea` 는 **3**, `clampCnt` 는 **4** 여야 한다(히어로가 없는 글은 둘 다 0).
- `h1InFig` 는 병합을 수행했으면 **1**, `alreadyOverlay`/`headerBox 없음` 으로 건너뛰었으면 **0 또는 1** 이면 정상이다.

---
