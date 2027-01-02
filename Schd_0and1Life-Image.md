# 0and1Life 자동 이미지 삽입 태스크 (v8.9 — 실행 본문)

> 📔 **[예비아빠 일기]** 일기 글은 비공개(`private`)라 STEP 1의 draft·future 조회에 안 잡힌다. STEP 1 직후 `posts?status=private&categories=32&per_page=5&context=edit` 를 한 번 더 조회해 slug 가 `pregnancy-*-weeks-dad-diary` 이고 `[FEATURED_IMAGE_URL]` 이 남은 글을 대상에 넣는다. 이 글은 `blog\0and1Life-Diary.md` 3절(한국적 삽화 1장)을 §2·STEP 2 장수 규칙보다 우선해 적용하고 상태는 그대로 둔다. 대상이 일기뿐이어도 0건으로 끝내지 않는다.

> 📚 **이 파일은 매 실행마다 처음부터 끝까지 읽는 '실행 본문'이다.** 드물게 쓰는 절차(설명컷 SVG/HF 제작, 리비전 복구, 헤더 B형 병합, Flow UI 장애 대응)는 `Schd_0and1Life-Image.부록.md`에 있다.
> 부록은 **통째로 읽지 않는다.** 본문이 `→ 부록 §X`로 가리킬 때만 `grep -n "§X\|^#### X" 부록.md`로 줄 번호를 찾아 `sed -n 'a,bp'`로 그 절만 읽는다.
> 우선순위는 **본문 > 부록**이다. 부록의 舊 규칙이 본문과 다르면 본문을 따른다.

## 0. 실행 환경 · 공통 원칙

- **연결 폴더 루트 `CR`** = `get_device_info.connectedFolders` 첫 항목. `$HOME/mnt/Claude`와 같다. 사용자 이름(`win`/`USER`)을 경로에 박아 쓰지 않는다.
- **셸 모드**(`device_bash` 있음) / **브리지 모드**(없음): 브리지 모드면 `device_list_dir`·`device_stage_files`·`device_commit_files`로 바꿔 수행한다 → 부록 §실행 환경 공통.
- **브라우저**: Chrome(`mcp__claude-in-chrome__*`)을 쓴다. WP·Flow 로그인 세션이 Chrome에 있다. 탭은 새로 만들고, 끝나면 프리뷰 탭 1개만 남긴다.
- **비용 0원**: 유료 모델·크레딧 차감 옵션·유료 생성 서비스(Higgsfield 등)는 쓰지 않는다.
- **금지**: 발행·예약 전환, 제목 수정, 미디어·글 삭제(필요하면 보고만), 증빙 figure 수정, 자격증명 입력·로그인 폼 제출, Flow(이미지·동영상)로 실존 **캐릭터·굿즈**를 생성하는 것(§3-E). 브랜드 로고·앱 화면은 §3-F 절차(공식 로고를 참조로 넣은 Flow 촬영컷)로만 허용한다.
- **알림·보고는 한글**. 실행 시작 KST 시각(HH:MM)을 기억해 마지막 실행 기록에 쓴다.

### 0-1. 토큰 절약 규칙

1. **도구 호출 목표: 대상 1건 기준 40회 이하.** 넘으면 STEP 8에 사유를 적는다.
2. **JS는 한 호출에 '실행 + 검증 + 요약 반환'까지** 넣는다(최상위 `await` 지원). 읽기만 하는 추가 호출을 만들지 않는다.
3. **반환값은 숫자·짧은 이름만.** URL·쿼리스트링·본문 HTML을 반환하면 `[BLOCKED: Cookie/query string data]`로 막히거나 토큰을 낭비한다. 본문 확인은 `innerText`에서 URL을 지운 앞부분 2,000자 이내로 한다.
4. **상태 확인에 스크린샷을 쓰지 않는다.** 스크린샷은 ⓐ 후보 채택 판정 ⓑ 원본 확대 검수 ⓒ 최종 육안 확인에만 쓰고 `scale 0.4~0.6`으로 찍는다.
5. 클릭·입력·대기·확인은 `browser_batch`로 묶는다. 단, Flow에서 **'타이핑→클릭→다음 타이핑'은 한 배치에 넣지 않는다**(STEP 5).
6. 이미 충족된 글(넣을 장수 0, 스톡 없음)은 본문을 읽지 않고 건너뛴다.

## 1. 목적과 상한

최근 2일 안에 수정된 WP draft·future 글 가운데 **데코 이미지가 2장 미만인 글**에 이미지를 채운다.

- **총량 상한: 글당 이미지 3장(히어로 포함).** 보통 히어로 1 + Writer가 넣은 증빙 1 + 본문 1이다.
- **본문 영상은 0~1개**이고 이미지 장수와 따로 센다. 모션 MP4·공식 유튜브를 합쳐 1개까지다.
- 본문에 `div.o1-chart`나 숫자 `<table>`이 있으면 같은 숫자를 다시 그린 설명컷은 넣지 않는다.
- **넣지 않는 위치**: 📌 요약 박스(`.o1-summary`) 앞·안, `✅ 오늘 할 일`(`.o1-todo`) 안, `p.o1-step`과 다음 H2 사이, `[ez-toc]`와 첫 `p.o1-step` 사이. **섹션의 굵은 답 문단 바로 뒤**에 넣는다.
- **캡션은 한국어 한 줄**이다: `그림: … 직접 계산` / `{기관·브랜드} {자료명} · YYYY-MM-DD 확인` / `영상: {채널명} 공식 유튜브 · YYYY-MM-DD 확인`. 영어 `Captured`·`Source:`는 쓰지 않는다.

## 2. 이미지 종류와 판정 순서

> 독자가 사진을 '진짜'라고 느끼는 가장 확실한 방법은 **진짜를 쓰는 것**이다. AI 생성은 진짜를 구할 수 없을 때의 대체 수단이다.

본문 슬롯마다 **아래 순서로 위에서부터 처음 맞는 것**을 고른다. 히어로도 같은 순서지만 ③은 쓰지 않는다.

| 순서 | 종류 | 고르는 경우 | 절차 |
|---|---|---|---|
| ⓪ | **광고주 제공 소재** (`ad`) | 광고·협찬 글이고 `{CR}\blog\ad_assets\{slug}\` 폴더에 광고주가 준 이미지·영상이 있을 때 | STEP 3-E |
| ① | **공식 실물 이미지** (`official`) | 글이 특정 제품·앱·서비스·매장·시설·기관을 다루고, 그 **실제 모습**이 독자 판단에 도움이 될 때 | STEP 3-A |
| ② | **공식 유튜브 영상·공식 인스타그램 임베드** (`video`·`embed`) | 사용법·절차·현장처럼 **움직임이나 현장 실사로 봐야 이해되는** 내용이고, 공식 채널 게시물이 있을 때. 글당 1개, 이미지 장수와 별도 | STEP 3-B · 3-E |
| ③ | **Claude 설명컷** (`still`/`motion`) | 차트·표에 **없는** 판단 기준(조건 분기)이나 체크리스트일 때 | STEP 3-C |
| ④ | **Flow 촬영컷** (`photo`) | 위가 없거나 맞지 않을 때. 장소·상황·분위기를 보여주는 자리 | STEP 3-D · 5 |

- **캐릭터·브랜드 팝업 글**(제목·본문에 캐릭터명/브랜드명과 `팝업`·`팝업스토어`·`콜라보`·`굿즈`가 함께 나옴)은 **§3-E를 먼저 적용**한다. ③·④에서 캐릭터·로고·굿즈를 그리지 않는다.
- **히어로**: 제품·앱 글이면 공식 제품·앱 대표 이미지(①)를 쓰고, 팝업 글이면 §3-E 히어로 규칙을 따르고, 그 외 글은 Flow 촬영컷(④)을 쓴다. **UI 스크린샷과 글자가 많은 배너는 히어로로 쓰지 않는다**(제목 오버레이와 겹친다).
- 광고주 소재·공식 실물은 증빙(evidence)으로 분류되므로 넣으면 생성 장수가 자동으로 줄어든다. 총량 상한 3장은 그대로다.
- 판정 결과를 `window._slotTypes = ['official']`처럼 삽입 순서대로 적는다(히어로는 따로 `window._heroType = 'photo' | 'official' | 'ad'`).

### 2-1. 브랜드 글 공식 로고 필수

- **브랜드 글**: 제목·📌 요약·첫 H2에 회사·앱·서비스·제품·매장 이름이 주제로 나오는 글(예: `강남언니 개인정보 유출`, `페이코 유출 확인`, `아시아나 마일리지`). **사고·유출·소송·가격 인상처럼 부정적인 글도 브랜드 글이다.** "실물이 판단에 도움이 안 된다"는 이유로 ①을 건너뛰지 않는다.
- 브랜드 글은 **히어로 또는 본문 중 최소 1장에 그 브랜드의 공식 로고(또는 로고가 보이는 공식 대표 이미지)**가 들어가야 한다. 우선순위는 **히어로**다(§2 표의 "제품·앱 글 히어로 = ①" 규칙).
- 출처는 §3-A 표만 쓴다. 가장 빠른 길은 **공식 사이트 `og:image`** 와 공식 사이트 첫 화면의 브랜드 비주얼(로고 + 단색·그라데이션 배경)이다. 옛 도메인이 새 도메인으로 리다이렉트되면 새 도메인을 공식으로 본다(예: gangnamunni.com → unni.app).
- 로고 이미지는 글자가 적으므로 히어로로 쓸 수 있다. 크롭은 **로고가 세로 40% 지점**에 오게 잡아 제목 오버레이(하단)와 겹치지 않게 한다. 로고를 자르거나 색을 바꾸지 않는다.
- 파일명 `evidence-{slug}-hero.webp`(히어로) / `evidence-{slug}-{n}.webp`(본문), alt `{브랜드} 공식 로고 이미지`. 증빙으로 세므로 총량 3장 안에서 Flow 장수가 줄어든다.
- 기존 글에 로고가 없고 총량이 3장이면 **Flow 히어로를 공식 로고 이미지로 교체**한다(장수 그대로). 교체로 빠진 미디어는 삭제하지 않고 STEP 8 "삭제 대기"에 적는다.
- **본문 촬영컷도 브랜드와 직접 연결한다.** 브랜드 글의 본문 촬영컷은 "아무 휴대폰을 든 손"이 아니라 **그 앱·서비스 화면(로고)이 보이는 장면**으로 만든다 → §3-F.
- 끝내 못 구하면(공식 사이트 차단 등) STEP 8과 알림 첫 문장에 `🏷 {브랜드} 공식 로고 없음 — 사유`를 적는다.

### 2-2. 작품 글 공식 소재 필수

- **작품 글**: 제목·📌 요약·첫 H2에 영화·드라마·애니·게임·공연·전시·도서 등 특정 작품 이름이 주제로 나오는 글(예: `듄 파트3 아이맥스 가격`, `오징어게임 시즌3`). 가격·예매·관람 팁처럼 작품이 배경인 글도 작품 글이다.
- 작품 글은 **그 작품의 공식 소재가 최소 1개** 들어가야 한다. 독자가 "그 작품 글"이라고 바로 알아보게 하는 것이 목적이다. 일반 장면(영화관 로비·휴대폰을 든 사람)만으로는 충족되지 않는다.
- 출처 우선순위
  1. **공식 예고편 임베드**(§3-B): 배급사·제작사 공식 채널(예: Warner Bros. Korea, CJ ENM, 넷플릭스 코리아). 가장 최근 예고편(파이널 > 메인 > 티저)을 쓴다. 영상 슬롯 1개로 세며 이미지 장수와 별도다.
  2. **공식 키아트·타이틀 이미지**(§3-A): 배급사 보도자료·공식 사이트 og:image 중 **배우 얼굴이 식별되지 않는** 이미지(타이틀 로고, 풍경·실루엣 키아트). 히어로에 쓸 수 있다.
  3. 공식 인스타그램 게시물 임베드(§3-E ⓒ).
- **배우·실존 인물 얼굴이 나온 포스터·스틸은 내려받아 업로드하지 않는다.** 주인공 모습이 필요하면 1번(예고편 임베드)이나 3번(공식 계정 임베드)으로 보여 준다.
- Flow로 작품의 캐릭터·배우·로고·포스터를 그리지 않는다(§3-E와 같다). Flow 촬영컷은 극장·관람 상황 같은 일반 장면만 맡는다.
- 이 점검은 **이미지가 이미 충분한 글(genCount 0)에도 한다**(STEP 2). 공식 소재가 없으면 영상 슬롯(0이면)에 예고편을 추가하고, 총량 3장은 그대로 둔다.
- 캡션: `영상: {채널명} 공식 유튜브 · YYYY-MM-DD 확인` / `{배급사} 공식 이미지 · YYYY-MM-DD 확인`.
- 이미 **공개(publish) 상태인 글**은 수정하지 않는다. 보고와 알림에 `🎬 #{ID} 작품 공식 소재 없음 — 공개 글이라 수정 승인 필요`를 적는다.
- 끝내 못 구하면 STEP 8과 알림 첫 문장에 `🎬 {작품} 공식 소재 없음 — 사유`를 적는다.

## STEP 1. 대상 찾기 (WP REST 1회)

새 탭에서 `https://0and1life.com/wp-admin/media-new.php`로 가서 아래를 **한 호출**로 실행한다. `wp-login.php?…reauth=1`로 튕기면 세션이 만료된 것이다. 로그인하지 말고 STEP 8에 "WP 세션 만료 — 사용자 직접 로그인 필요"를 적은 뒤 종료한다.

```javascript
const s = Array.from(document.querySelectorAll('script:not([src])')).map(x => x.textContent).join('\n');
const m = s.match(/apiFetch\.createNonceMiddleware\(\s*["']([a-f0-9]+)["']/);
window._nonce = m ? m[1] : (window.wpApiSettings ? wpApiSettings.nonce : null);
let out = 'url:' + location.pathname + ' nonce:' + (window._nonce ? 'ok' : 'MISSING');
if (window._nonce) {
  const since = new Date(Date.now() - 2 * 864e5).toISOString().slice(0, 19);
  const d = await fetch('/wp-json/wp/v2/posts?status=draft,future&modified_after=' + since
    + '&per_page=20&context=edit&orderby=modified&order=asc&_fields=id,title,status,content,date,modified,featured_media,slug',
    {headers: {'X-WP-Nonce': window._nonce}}).then(r => r.json());
  window._targets = d;
  out += '\n' + d.map(p => p.id + ' | ' + p.status + ' | ' + p.modified.slice(0, 16) + ' | fm:' + p.featured_media + ' | ' + p.slug
    + ' | raw:' + (typeof p.content?.raw === 'string' ? 'ok' : 'RAW-MISSING')).join('\n');
}
out
```

- 0건이면 "최근 2일 draft 글 없음"으로 실행 기록만 남기고 끝낸다(알림 없음). Notion 확인이 필요하면 → 부록 §STEP 1.
- `RAW-MISSING`이 하나라도 있으면 진행하지 않는다. `context=edit`가 없거나 nonce 권한 문제다. `content.rendered`로 대신하는 것은 금지다(원본을 파괴한다).

## STEP 2. 분류 — 넣을 장수 계산

```javascript
window._cls = window._targets.map(p => {
  const html = p.content.raw, div = document.createElement('div'); div.innerHTML = html;
  const R = {evC: /evidence-capture/i, evN: /^evidence-/i, stock: /unsplash\.com|pexels\.com|pixabay\.com|FEATURED_IMAGE/i,
    gen: /^(0and1life|koreaplug)-/i, cap: /Captured\s*\d{4}\s*[-.\/]\s*\d{1,2}\s*[-.\/]\s*\d{1,2}/i,
    src: /(go[-_.]kr|korea[-_.]kr|kosis|hometax|work24|price[-_.]go)/i,
    alt: /(캡처|캡쳐|스크린샷|Captured|Screenshot|조회한|조회 결과|확인한|고지서|명세서|모의계산)/i,
    legacy: /-\d{2,4}x\d{2,4}\.(jpe?g|png|webp|gif)$|\.(jpe?g|png|gif)$/i};
  let evidence = 0, stock = 0, deco = 0; const unknown = [];
  for (const img of div.querySelectorAll('img')) {
    const src = img.getAttribute('src') || '', base = (src.split('/').pop() || '').split('?')[0];
    const fig = img.closest('figure'), cl = fig?.getAttribute('class') || '', cap = fig?.querySelector('figcaption')?.textContent || '';
    const alt = img.getAttribute('alt') || '';
    if (R.evC.test(cl) || R.evN.test(base)) evidence++;
    else if (R.stock.test(src)) stock++;
    else if (R.gen.test(base)) deco++;
    else if (R.cap.test(cap) || R.src.test(base) || R.alt.test(alt)) evidence++;
    else { deco++; if (!R.legacy.test(base)) unknown.push(base.slice(0, 40)); }
  }
  deco += div.querySelectorAll('figure.ol-motion, figure.motion-figure').length;
  const video = div.querySelectorAll('figure.ol-motion, figure.ol-video, iframe[src*="youtube"]').length;
  const genCount = deco >= 2 ? 0 : Math.max(0, Math.min(2 - deco, 3 - evidence - deco - stock));
  return {id: p.id, status: p.status, fm: p.featured_media, slug: p.slug, evidence, stock, deco, video, genCount,
    hasStockImg: stock > 0, unknown, chart: div.querySelectorAll('.o1-chart').length, table: div.querySelectorAll('table').length,
    blocks: (html.match(/<!-- wp:/g) || []).length, ezToc: (html.match(/ez-toc-/g) || []).length};
});
window._cls.map(c => c.id + ' ' + c.status + ' fm:' + c.fm + ' ev:' + c.evidence + ' stk:' + c.stock + ' deco:' + c.deco
  + ' vid:' + c.video + ' gen:' + c.genCount + ' unk:' + c.unknown.length + ' chart:' + c.chart + ' tbl:' + c.table
  + ' blocks:' + c.blocks + ' ezToc:' + c.ezToc).join('\n')
```

- **처리 대상** = `genCount > 0` 또는 `hasStockImg`인 글, 그리고 **§2-2 작품 글·§2-1 브랜드 글 중 공식 소재·공식 로고가 없는 글**(이미지가 충분해도 포함). 오래된 것부터 처리한다.
- `hasStockImg`면 히어로 1장을 별도로 만들어 스톡 자리를 바꾼다(총량 변화 없음).
- `unknown`이 있으면 바로 건너뛰지 않는다. 해당 figure의 캡션·모양을 보고 증빙인지 데코인지 손으로 정한 뒤 다시 계산한다(`.webp`만 해당).
- `ezToc > 0` 또는 `blocks = 0`이면 원본이 오염된 것이다. 삽입하지 말고 보고한다 → 부록 §3-1 리비전 복구.
- **최종 총량 `evidence + deco + stock + genCount ≤ 3`**을 생성 전에 한 번 더 센다.

## STEP 3. 본문 읽기 → 슬롯 결정

대상 글 본문을 **한 호출**로 읽는다. 텍스트 앞 2,000자와 구조 위치표만 반환한다.

```javascript
const p = window._targets.find(x => x.id === POST_ID); const c = p.content.raw, L = c.length;
window._rawContent = c;
const d = document.createElement('div'); d.innerHTML = c;
const txt = d.innerText.replace(/https?:\/\/\S+/g, ' ').replace(/[?&=]/g, '').replace(/\n\s*\n+/g, '\n');
const marks = [];
for (const [re, n] of [[/<h2[^>]*>([\s\S]*?)<\/h2>/g, 'H2'], [/<figure[^>]*>/g, 'FIG'], [/class="(o1-[a-z]+)/g, 'O1'], [/\[ez-toc\]/g, 'TOC']])
  for (const m of c.matchAll(re)) marks.push(Math.round(m.index / L * 100) + '% ' + n + ' ' + (m[1] || '').replace(/<[^>]*>/g, '').slice(0, 30));
txt.slice(0, 2000) + '\n=====\n' + marks.sort((a, b) => parseInt(a) - parseInt(b)).join('\n')
```

뒷부분이 필요하면 `txt.indexOf('섹션 제목')`부터 1,500자씩 더 읽는다. 전체를 반복해서 읽지 않는다.

본문에서 아래 다섯 가지를 적는다(STEP 8에 그대로 쓴다).

1. **실물 대상**: 글에 나오는 제품·앱·서비스·회사·장소·기관의 정확한 이름(예: `G마켓 꼭 멤버십 라이프+`, `디즈니+`)
2. **훅 문장 2개**: 독자가 가장 놀랄 문장을 원문 그대로 적는다. 숫자가 충돌하거나 손해가 확정되는 문장이다.
3. **계절·시간·장소**: 글 날짜의 계절(11~2월은 겨울 옷차림·난방), 등장 장소(거실·편의점·은행 창구·병원 접수대 등)
4. **삽입 후보 위치**: 슬롯 1 = 훅 문장이 있는 섹션의 굵은 답 문단 뒤. 증빙 figure ±5%pt 안은 피한다.
5. **핵심 독자**: 이 글을 검색해 읽을 당사자 한 사람(나이대·성별·처한 상황·글의 분위기) → §3-D ⓪

그다음 §2 표 순서대로 슬롯 종류를 정한다.

### 3-A. 공식 실물 이미지 (`official`)

**쓸 수 있는 출처 (이것만 쓴다)**

| 출처 | 찾는 법 | 비고 |
|---|---|---|
| 기업·기관 **공식 뉴스룸·보도자료 첨부 이미지** | `WebSearch "{대상} 보도자료 이미지"` → 공식 도메인 결과만 | 가장 안전하다. 제품 단독컷 우선 |
| 공식 사이트 **대표 이미지(og:image)** | 공식 페이지를 탭으로 열고 `document.querySelector('meta[property="og:image"]')?.content` | 글자가 많은 배너면 쓰지 않는다 |
| **앱스토어·플레이스토어 개발사 스크린샷** | 공식 앱 페이지 | 앱 화면 설명용. 히어로 금지 |
| 공식 SNS·유튜브 썸네일 | 공식 계정(인증 배지 또는 공식 사이트에서 링크됨) | 썸네일은 `maxresdefault.jpg` |
| 아마존 제품 이미지 | 제휴 링크용 | **다운로드·업로드 금지, 핫링크만**, srcset 없음 |

**쓰지 않는다**: 출처를 모르는 이미지, 타인 블로그·카페·언론사 기자가 찍은 사진, 워터마크 스톡, 광고 모델 얼굴이 크게 나온 컷, 이름·전화번호·계정 ID·차량번호가 보이는 화면, 가격이 적힌 옛 프로모션 배너(본문 가격과 어긋나면 신뢰가 깨진다).

**품질 기준**: 원본 폭 1,000px 이상 권장, 600px 미만이면 쓰지 않는다(확대 금지). 설명에 필요한 영역만 크롭한다. 로고 원본은 폭 600px 이상이면 쓴다. 다른 출처(CDN)라 캔버스가 막히면 `img.crossOrigin='anonymous'`로 한 번 다시 불러 본다.

**호출 예산**: 대상 1개당 찾기 3회(검색 1 + 페이지 확인 2)까지다. 못 찾으면 다음 순서(②~④)로 넘어가고 STEP 8에 "공식 실물 없음"을 남긴다.

**캡처·업로드 (같은 출처 탭 경로)**: WP media-new 탭(STEP 6-1 리스너가 있는 탭)에서 `window.open(이미지URL)`로 연다. `'_blank'`는 넘기지 않는다. 열린 탭에서 아래를 실행하면 그 탭이 이미지 자신의 출처라 캔버스가 막히지 않는다.

```javascript
// 이미지 탭에서 실행 — CROP: [x, y, w, h] 비율(전체면 [0,0,1,1]) · N: 슬롯 번호(히어로면 'hero')
const CROP = [0, 0, 1, 1], N = '1', SLUG = 'SLUG', ALT = 'ALT 한국어 60자 안팎';
const im = document.images[0], W = im.naturalWidth, H = im.naturalHeight;
const sx = W * CROP[0], sy = H * CROP[1], sw = W * CROP[2], sh = H * CROP[3], k = Math.min(1, 1100 / sw);
const c = document.createElement('canvas'); c.width = Math.round(sw * k); c.height = Math.round(sh * k);
const x = c.getContext('2d'); x.imageSmoothingQuality = 'high'; x.drawImage(im, sx, sy, sw, sh, 0, 0, c.width, c.height);
let url, q; for (q of [0.85, 0.8, 0.75, 0.7, 0.65, 0.6, 0.55, 0.5]) { url = c.toDataURL('image/webp', q); if (url.length * 0.75 / 1024 <= 70) break; }   // (v8.3) 70KB 상한 · ⛔ toBlob 금지 — toDataURL만 쓴다
window.opener.postMessage({dataUrl: url, filename: 'evidence-' + SLUG + '-' + N + '.webp', altText: ALT}, 'https://0and1life.com');
'src ' + W + 'x' + H + ' -> ' + c.width + 'x' + c.height + ' q' + q + ' ' + Math.round(url.length * 0.75 / 1024) + 'KB sent'
```

- 캔버스 오류(`Tainted`)가 나면 그 이미지는 다른 출처에서 리다이렉트된 것이다. 같은 이미지의 원본 URL로 한 번만 다시 열고, 그래도 안 되면 포기한다.
- 파일명이 `evidence-`로 시작해야 다음 회차 분류기가 증빙으로 센다.
- 캡션 예: `G마켓 꼭 멤버십 안내 이미지 · 2026-11-28 확인`. STEP 7-1 `SLOTS`의 `cap`에 넣는다.
- 아마존은 업로드하지 않고 STEP 7에서 `<img src="아마존 URL" loading="lazy">`로 직접 넣는다.

### 3-B. 공식 유튜브 영상 (`video`)

**넣는 조건 (모두 만족)**

- 본문에 영상(모션 MP4·유튜브)이 아직 없다(`video == 0`).
- 사용법·가입·해지 절차, 매장·시설 현장, 기관의 제도 안내처럼 **글을 읽고 바로 따라 할 장면**이 영상에 있다.
- **공식 채널**이다: 인증 배지가 있거나, 공식 사이트·공식 SNS에서 그 채널로 링크된다. 언론사 뉴스 클립·개인 리뷰어는 쓰지 않는다.
- 업로드 2년 이내, 한국어(자막 포함), 가능하면 3분 이하. 영상 속 가격·조건이 본문과 다르면 쓰지 않는다.

**찾는 법 (호출 3회까지)**: `WebSearch "{대상} 공식 유튜브 {핵심 동작}"`(standard) 1회 → 후보 영상 페이지를 열어 채널명·업로드일·길이를 확인한다. **임베드 허용 확인**: `https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v=ID&format=json`을 탭에서 열어 JSON이 나오면 허용된 것이다(401·404면 쓰지 않는다).

**마크업** (STEP 7-1의 `ytH()`가 만든다 · 손으로 쓰지 않는다)

```html
<figure class="ol-video" style="margin:20px 0">
  <div style="position:relative;aspect-ratio:16/9;border-radius:8px;overflow:hidden;background:#000">
    <!-- ytH(VIDEO_ID, 영상 제목 한국어) 결과: <iframe srcdoc="…" referrerpolicy="strict-origin-when-cross-origin" loading="lazy" …></iframe> -->
  </div>
  <figcaption style="font-size:13px;color:#777;margin-top:6px">영상: {채널명} 공식 유튜브 · YYYY-MM-DD 확인</figcaption>
</figure>
```

- **`<iframe src="…/embed/ID">`를 본문에 직접 넣지 않는다.** 워드프레스 편집 화면은 `blob:` 주소로 떠서 유튜브에 사이트 주소(리퍼러)가 전달되지 않고 오류 153이 난다. `referrerpolicy`·`origin`·`widget_referrer`를 붙여도 해결되지 않는다.
- `ytH()`는 공개 페이지에서는 유튜브 플레이어를 바로 띄우고(한 번 클릭으로 재생), 편집 화면에서는 썸네일만 보여 준다. 편집 화면에서 썸네일을 누르면 재생되지 않는 것은 정상이다.

- 영상은 이미지 장수에 넣지 않는다. 다만 **같은 내용의 사진·설명컷과 연달아 두지 않는다**(인접 이미지와 5%pt 이상 떨어뜨린다).
- 영상만으로 정보를 전하지 않는다. 핵심 내용은 본문 텍스트에 이미 있어야 한다.

### 3-C. Claude 설명컷 (`still`/`motion`)

- 차트·표가 이미 있는 글에서는 **그 숫자를 다시 그리지 않는다.** 차트에 없는 조건 분기(예: `48만원 미만 → 남음 / 48~81만원 → 다시 계산 / 81만원 초과 → 국내가 쌈`)나 체크리스트만 만든다.
- 정적 WebP가 기본이다. 모션 MP4는 글당 1개, 움직임이 이해를 도울 때만 쓴다. 인라인 SVG는 본문에 넣지 않는다.
- 숫자·글자는 본문 그대로 쓰고, 최소 글자 크기와 줄당 약 24자를 지킨다. 업로드 전에 렌더 결과를 Read로 직접 본다.
- 제작 절차(HF 템플릿 · SVG 규격 · 검증기 · 렌더 · 업로드) → 부록 §3-10.
- 구도·대비·글자 계층은 **스킬 패스 D**(`{CR}\skills\ROUTINE-SKILLS.md`)로 점검한다 — 색·크기·글자 수는 위 규격과 테마가 우선.

### 3-D. Flow 촬영컷 (`photo`) — 글 표현형 프롬프트

> 사람·얼굴·화면·로고 참조를 그려도 된다(손만 나오는 컷·화면을 가린 컷으로 고정하지 않는다). 프롬프트는 **군더더기 없이**, 무엇보다 **그 글의 핵심 장면을 직접 보여 주게** 쓴다.
>
> 판정 질문 세 개: **"이 사진만 보고 이 글의 그 상황·그 대상이라고 바로 알겠는가?"**, **"이 글의 독자가 자기 이야기라고 느끼겠는가?"**, **"실제로 찍은 사진처럼 보이는가?"**

**⓪ 핵심 독자 정하기 (장면보다 먼저)**

글을 읽을 **당사자 한 사람**을 정하고, 사진 속 인물은 그 사람으로 그린다.

| 항목 | 정하는 법 |
|---|---|
| 나이대 | 글이 적은 대상 → 없으면 그 상황을 가장 흔히 겪는 연령. 예: 알바 두 곳 = 20대 중반, 육아휴직 = 30대, 퇴직·연금 = 50~60대 |
| 성별 | 글이 정해 주면 따른다. 아니면 글 ID가 홀수면 여성, 짝수면 남성 |
| 상황 | 지금 어디서 무엇을 하다가 이 글을 찾았는가. 예: 두 번째 알바 가기 전 휴식 |
| 분위기 | 이득·경고·정보 중 하나 → 표정을 맞춘다(빛과 색은 밝게). 신청하면 되는 길이 있는 글은 이득으로 본다 |

- 대학생·직업 같은 신분은 글에 없으면 강조하지 않는다(과 점퍼·교재·학교 표시 금지). 나이대가 느껴지는 옷차림과 소품으로만 보여 준다.
- **핵심 조건 단서 1개**: 글의 상황을 설명 없이 알게 하는 눈에 보이는 단서를 정한다. 예: 투잡 = 입고 있는 매장 조끼 + 가방에 든 다른 색 앞치마. 책상·서류·계산기만으로는 단서가 아니다. 히어로는 아래쪽을 제목이 덮으므로 단서를 **화면 위쪽~가운데**에 둔다.

**① 글 → 장면 설계 (프롬프트를 쓰기 전에 한국어로 먼저 정한다)**

STEP 3에서 적은 실물 대상·훅 문장·계절·장소로 슬롯마다 아래 6칸을 채운다. 한 칸이라도 비면 그 장면은 글과 따로 논다.

| 칸 | 정하는 것 | 예: #3185 강남언니 유출 글 |
|---|---|---|
| 누가 | ⓪에서 정한 핵심 독자. 나이대·성별·옷차림·표정. **얼굴 허용** | 30대 초반 한국 여성, 회색 니트, 걱정스러운 표정 |
| 무엇을 | 글이 말하는 **바로 그 행동·순간** | 유출 안내를 보고 앱에서 내 정보 조회 결과를 확인 |
| 어디서 | 글의 장소 + ③ 한국 실물 디테일 2~3개 | 겨울 오후 아파트 식탁, 전기밥솥·멀티탭 |
| 대상 | 글의 브랜드·제품·서류·기관. 브랜드면 §3-F 공식 로고 참조 | 강남언니 앱 첫 화면(로고 참조) |
| 분위기 | 글 톤(이득·경고·정보)에 맞는 표정, 빛·색은 밝게 | 밝은 낮의 빛, 차분히 확인하는 표정 |
| 구도 | 히어로 = 상황 전체(중경·사람+공간), 본문 = 섹션 핵심(근접·대상 또는 표정) | 본문: 어깨 너머로 폰 화면과 손 |

- 사람 수·구도·카메라 거리·각도는 장면에 맞게 자유롭게 고른다. 손만 나오는 컷으로 고정하지 않는다.
- 두 장(히어로·본문)은 **⓪의 같은 핵심 독자(나이대·성별)**로 그리되 **장소·구도·거리가 겹치지 않게** 한다.

**② 프롬프트 작성 규칙 (영문 · 간결한 서술문)**

- **길이는 정하지 않는다.** ① 6칸의 내용과 ④의 필요한 해법이 빠짐없이 들어가면 끝낸다. 분량을 채우려는 미사여구·소품·동작은 넣지 않는다.
- 항목 이름표(`[Shot]` 등) 없이 **이어지는 영어 문장**으로 쓴다. 입력할 때는 **줄바꿈 없이 한 문단**으로 넣는다(Flow 입력창에서 Enter가 전송으로 처리될 수 있다).
- 쓰는 순서: 촬영 방식 → 장소·시간 → 인물·행동 → 대상 → 상황 → 빛 → 글자 배제 1문장.

```
Photorealistic documentary-style photo, [shot size], [camera height & angle], [natural 35mm or 50mm look], [depth of field]. In a real Korean [place] on a [season] [time of day], with [1-2 Korea-specific details] and [1-2 lived-in details], [an ordinary Korean person: age, gender, season-appropriate clothing, expression] is [the exact action], [the article's object or document, exactly what is visible], because [what is happening and why it matters]. [light source and quality], true-to-life colors. Plain unbranded surfaces with no extra text or logos.
```

- **제외어는 마지막 한 문장만** 쓴다: `Plain unbranded surfaces with no extra text or logos.` 참조 이미지가 있으면 `No extra text or logos other than those in the reference image.`로 바꾼다. 워터마크·3D 렌더 느낌·과한 색보정·실존 인물 닮음 등은 프롬프트에 적지 않고 ⑤에서 검수한다. (예외: §3-E의 캐릭터·로고·굿즈 배제 문구는 반드시 넣는다.)
- 글자가 화면·종이에 보여야 하면 **참조 이미지가 있을 때만** "legible"을 쓴다. 참조가 없으면 글자 면이 보이지 않게 구도를 잡는다(뒤집어 둔 종이·멀리 둔 서류·프레임 밖). "흐리게"라는 말만으로는 글자 모양이 남을 수 있다.
- 피부: 중경은 `natural skin texture, ordinary candid face`까지만 쓴다. `visible pores`는 얼굴·손이 크게 잡히는 근접 컷에서만 쓴다.
- **톤은 기본이 밝음이다:** `warm bright daylight, light airy colors`. 표정은 글의 결말에 맞춘다. 길·혜택·방법을 알려 주는 글은 `relieved, happy smile`, 절차 안내 글은 `light satisfied smile`, 손해·경고 글만 `attentive, slightly concerned`로 하되 빛과 색은 밝게 둔다. 어두운 방·흐린 색감·처진 자세로 우울하게 만들지 않는다.
- **시간·조명:** 기본은 낮의 자연광·밝은 실내광이다. 글의 핵심 맥락이 **퇴근 후·야간**(야간 전기요금, 저녁 TV·가전, 야근, 편의점 야간 이용 등)일 때만 거실등·스탠드·형광등 같은 현실적인 실내등 장면을 쓴다. 이때도 얼굴과 대상은 밝게 보이게 하고, 극적인 어둠·네온·역광 연출은 쓰지 않는다.
- 실존 인물(연예인·정치인·광고 모델)을 닮게 하거나 이름을 넣지 않는다. 아동은 글이 아동을 다룰 때만 넣는다.
- ⛔ 장면으로 설계하지 않는다: 공중에 뜬 물체, 초현실 은유, 범용 은유(모래시계·저울·전구·돼지저금통·악수).
- alt는 한국어 60자 안팎으로 **장면을 사실대로** 쓴다(예: "식탁에서 강남언니 앱 첫 화면을 확인하는 여성").

**③ 한국 실물 디테일 사전 (한국 특유 1~2개 + 생활 흔적 1~2개만 고른다)**

| 장소 | 한국 특유 디테일 (오인 방지) | 생활 흔적 |
|---|---|---|
| 아파트 거실 | 강마루·장판 바닥, 흰 몰딩과 벽지, 베란다 이중창 새시, 벽걸이 TV와 셋톱박스 | 니트 담요, 충전 케이블, 리모컨 |
| 주방·식탁 | 전기밥솥, 김치냉장고, 인덕션, 2구 접지 콘센트 | 반찬통, 멀티탭, 무지 장바구니 |
| 편의점 | 컵라면 온수기 옆 창가 취식대, 핫바 온장고, 카드 단말기 | 무지 비닐봉투, 구겨진 영수증 |
| 은행·관공서 창구 | 번호표 발권기, 투명 아크릴 칸막이, 줄지은 대기 의자 | 서류 받침대, 비치 볼펜 |
| 병원 접수 | 접수 창구 유리, 대기 번호 화면(흐리게) | 소독제 펌프, 벗어 든 겉옷 |
| 사무실 | 파티션 책상, 사원증 목걸이 | 텀블러, 포스트잇, 손목 받침 |
| 카페·스터디카페 | 1인 칸막이 좌석, 좌석마다 2구 콘센트 | 일회용 컵, 의자에 걸친 패딩 |
| 대중교통 | 지하철 스크린도어, 버스 하차벨, 교통카드 단말기 | 에코백, 이어폰 |
| 아파트 현관·복도 | 엘리베이터 옆 층별 안내판(글자는 흐리게), 디지털 도어록 | 택배 상자(무지), 장바구니 |

- 상표가 보이는 물건은 이름을 적지 않고 `plain unbranded`로 쓴다.
- 표에서 골라 넣되 장면에 필요 없는 소품은 빼서 화면을 비워 둔다.

**④ AI 티 점검표 (프롬프트를 다 쓴 뒤 한 번 대조한다)**

| AI 티 | 해법 |
|---|---|
| 화면·종이·간판의 의미 없는 글자 | 참조 이미지로 정확히 그리거나, 글자 면을 뒤집거나 멀리·프레임 밖으로 뺀다 |
| 너무 정돈된 공간 | 생활 흔적 1~2개를 명시(충전 케이블·영수증·텀블러·의자에 건 겉옷) |
| 계절·시간이 글과 다름 | 글 날짜의 계절 옷차림·소품(11~2월 니트·패딩·가습기·귤 / 6~8월 반팔·선풍기) |
| 모델 같은 얼굴·포즈 | `ordinary person, candid moment, not looking at the camera`, 표정을 글 상황에 맞게 구체적으로 |
| 플라스틱 피부·완벽한 손 | 공통 `natural skin texture, realistic hands` · 근접 컷만 `visible pores, short unpolished nails` 추가 |

**⑤ 원본 확대 검수 (채택 전 필수)** — 그리드 썸네일만 보면 손가락·화면 글자 이상을 놓친다. `zoom` 도구는 Flow 탭을 망가뜨리므로 쓰지 않는다. 대신 원본 픽셀을 캔버스로 확대해 덮어 보고 스크린샷 1장을 찍는다.

```javascript
// 그리드 탭에서 실행 — IDX: 후보 인덱스 2개, BOX: 확인할 영역 비율 [x, y, w, h] (손·화면 부분)
const IDX = [0, 1], BOX = [0.35, 0.25, 0.45, 0.6];   // (v8.3) 얼굴·손·화면 등 확인할 부분에 맞춰 BOX를 바꾼다
const g = Array.from(document.querySelectorAll('img')).filter(i => i.naturalWidth > 1000);
const ov = document.createElement('div'); ov.id = 'ol-inspect';
ov.style.cssText = 'position:fixed;inset:0;z-index:999999;background:#000;display:flex;gap:8px;padding:8px';
for (const n of IDX) {
  const im = g[n], W = im.naturalWidth, H = im.naturalHeight, c = document.createElement('canvas');
  c.width = W * BOX[2]; c.height = H * BOX[3];
  c.getContext('2d').drawImage(im, W * BOX[0], H * BOX[1], c.width, c.height, 0, 0, c.width, c.height);
  c.style.cssText = 'flex:1;min-width:0;object-fit:contain;width:50%;height:auto;align-self:center';
  ov.appendChild(c);
}
document.body.appendChild(ov); 'overlay on'
// 스크린샷 1장으로 판정한 뒤: document.getElementById('ol-inspect').remove()
```

검수 항목: 손가락 개수·관절, 얼굴·눈·치아·귀의 왜곡과 실존 인물 닮음, 화면·간판의 가짜 글자(참조 글자는 철자 일치), 참조 외 로고·상표, 워터마크, 3D 렌더 느낌, 과한 영화식 색보정, 뜬 물체, 어둡게 뭉개진 얼굴·대상, 물건 모양 왜곡, 한국 기물인지 여부, **글의 그 장면으로 읽히는지**, ⓪의 나이대·상황으로 보이고 핵심 조건 단서가 보이는지. 둘 다 탈락이면 **'더 극적으로'가 아니라 '더 구체적으로(누가·무엇을·대상)'** 고쳐 1회만 다시 만든다. 그래도 안 되면 그 슬롯은 비운다.

### 3-E. 캐릭터·브랜드 팝업 글 (`ad`·`official`·`embed`)

> 치이카와 같은 캐릭터 IP·브랜드 팝업스토어 글은 독자가 **"진짜 그 캐릭터, 그 현장"**을 보러 온다. 이 글들은 **실사(실제 현장·실제 굿즈 사진·공식 영상)**만 쓰고, AI로 캐릭터·로고를 다시 그리지 않는다.

**출처 순서 (위에서부터 처음 있는 것)**

| 순서 | 출처 | 절차 · 캡션 |
|---|---|---|
| ⓐ | **광고주 제공 소재** — `{CR}\blog\ad_assets\{slug}\` | 셸로 목록 확인 → 폭 1,000px 이상만 골라 webp(폭 1,100px)로 변환 → `evidence-{slug}-{n}.webp`로 업로드(6-1 리스너). 캡션 `{광고주} 제공 이미지` |
| ⓑ | **공식 보도자료·공식 사이트 이미지** — IP 국내 라이선스사, 팝업 주최처(백화점·쇼핑몰 공식 뉴스룸·이벤트 페이지) | 3-A 절차 그대로. 캡션 `{주최처} 공식 안내 이미지 · YYYY-MM-DD 확인` |
| ⓒ | **공식 인스타그램 게시물 임베드** — IP·주최처의 공식(인증 배지 또는 공식 사이트에서 링크된) 계정의 현장 사진·릴스 | 파일을 내려받지 않고 아래 임베드 마크업으로 넣는다. 글당 1개, 영상 슬롯으로 센다(유튜브와 합쳐 1개) |
| ⓓ | **공식 유튜브 영상** | 3-B 그대로 |

**지키는 것**
- Flow(이미지·동영상)로 캐릭터·로고·굿즈를 **생성하지 않는다.** 공식 이미지를 Flow 참조로 올려 캐릭터·로고를 다시 만드는 것도 하지 않는다. 캐릭터·로고가 필요한 자리는 ⓐ~ⓓ 공식 실사를 출처와 함께 그대로 쓴다.
- Flow 참조 이미지는 **공간·조명·색감·현장 분위기용으로만** 쓴다. 공식 현장 사진을 참조로 올릴 수 있지만, 프롬프트에 `no characters, no mascots, no logos, no branded merchandise`를 넣는다. 결과물에 캐릭터·로고·굿즈 형태가 보이면 채택하지 않는다(3-D ⑤ 원본 확대 검수에서 확인).
- 개인 블로그·카페·개인 SNS 사진은 쓰지 않는다(작성자 허락 없음). 현장 실사가 필요하면 ⓒ 공식 계정 임베드를 쓴다.
- 공식 이미지 안의 로고·캐릭터는 그대로 둔다. 크롭으로 자르거나 지우거나 고치지 않는다.
- 캡션에 출처를 반드시 적는다.
- 광고·협찬 글이면 본문 맨 위(요약 박스 앞)에 광고 표기가 있는지 확인한다. 없으면 STEP 8 "확인 필요"에 적는다. 이 루틴은 표기 문구를 직접 쓰지 않는다.
- **히어로**: ⓐ·ⓑ 가운데 글자가 적은 현장·굿즈 사진을 쓴다(제목 오버레이와 겹치지 않게). 없으면 Flow 일반 장면을 쓴다.

**인스타그램 임베드 마크업** (STEP 7-1 `type:'embed'`, `ig:'게시물 코드'`, `cap` — 7-1 조립 코드에 반영되어 있음)

```html
<figure class="ol-video" style="margin:20px 0">
  <blockquote class="instagram-media" data-instgrm-permalink="https://www.instagram.com/p/POST_CODE/" data-instgrm-version="14" style="max-width:540px;width:100%;margin:0 auto"></blockquote>
  <script async src="https://www.instagram.com/embed.js"></script>
  <figcaption style="font-size:13px;color:#777;margin-top:6px">사진·영상: {계정명} 공식 인스타그램 · YYYY-MM-DD 확인</figcaption>
</figure>
```

### 3-F. 브랜드 화면 촬영컷 — 공식 로고 참조 Flow

> Nano Banana 3는 참조 이미지를 주면 로고 모양과 한글 워드마크(예: `강남언니`)를 정확히 옮긴다. 이 절차로 "그 앱을 실제로 켠 휴대폰" 장면을 만든다.

1. **참조 이미지 확보**: §3-A로 올린 공식 로고 이미지(`evidence-{slug}-hero.webp` 등)를 쓴다. Flow 탭에서 `window.open(WP media-new)` → 그 탭에서 미디어 `source_url`을 같은 출처로 그려 `window.opener.postMessage({refLogo: dataURL(png)}, 'https://flow.google.com')`.
2. **Flow 업로드**: `프롬프트 상자에 소재 추가` → 팝업의 `미디어 업로드` 버튼을 누르기 직전에 `HTMLInputElement.prototype.click`을 가로채 `DataTransfer`로 파일을 넣는다(OS 파일 창이 뜨지 않는다). 업로드 후 팝업 목록에서 그 항목을 **클릭하면 바로 프롬프트에 붙는다**(입력바 안 1100x696 썸네일로 확인).
3. **프롬프트**(§3-D ② 순서대로 쓰고 대상을 쓰는 자리에 아래 화면 문장을 넣는다):
   `The phone screen clearly shows the app launch screen from the reference image: [배경색] background with the exact logo mark and the Korean wordmark [브랜드명] centered, copied exactly from the reference, sharp and legible, with a thin status bar on top.` 마지막 배제 문장은 `No other text, extra logos or fake user interface elements.`로 바꾼다.
4. **검수**: 3-D ⑤ 원본 확대로 **로고 모양·워드마크 철자**를 본다. 한 글자라도 틀리면 채택하지 않는다(1회 재생성, 그래도 틀리면 §3-D 일반 촬영컷).
5. 앱 첫 화면(스플래시)·로고까지만 그린다. 가짜 앱 내부 화면(목록·버튼·개인정보)은 만들지 않는다.
6. 파일명은 **삭제한 미디어와 같은 이름을 다시 쓰지 않는다** — 같은 URL이면 브라우저·CDN 캐시에 옛 사진이 남는다. 교체 업로드는 `-{MMDD}` 꼬리를 붙인다(예: `0and1life-{slug}-1-1213.webp`).

## STEP 4. 삽입 위치 확정

- 위치는 **h2 개수가 아니라 문자 위치**로 정한다. 슬롯마다 "섹션 h2 → 그 뒤 첫 굵은 답 문단의 `</p>` 끝"을 삽입점으로 삼는다.
- 증빙 figure ±5%pt 안, §1의 금지 위치에는 넣지 않는다. 비율보다 **섹션 주제와 이미지 내용이 맞는 것**을 우선한다.
- 스톡 플레이스홀더가 N개면 첫째는 히어로가, 나머지 (N−1)개는 본문 이미지가 교체로 채운다. 그만큼 새 삽입 수를 줄인다.
- 삽입점은 STEP 7에서 **최신 raw 기준으로 다시 계산**한다.

## STEP 5. Flow 생성 (촬영컷이 0장이면 건너뛴다)

프로젝트: `https://labs.google/fx/ko/tools/flow/project/6a6af995-4d64-4bbb-8e97-4be7aa267e6d` (`flow.google.com`으로 리다이렉트된다).

- 계정 선택 화면이면 `leejc0404@gmail.com`만 클릭한다. 비밀번호 화면이 나오거나 계정이 없으면 멈추고 "Flow 세션 만료"로 보고한다. 이때 STEP 3까지 만든 프롬프트 전문을 보고에 남긴다.

**5-1. 설정 확인 (한 호출)** — 설정 칩을 열어 모델 목록 아래 `생성 시 0 크레딧` 표시를 확인한다.

```javascript
const bs = () => Array.from(document.querySelectorAll('button'));
const cfg = bs().find(x => /설정 트리거/.test(x.getAttribute('aria-label') || ''));
cfg.click(); await new Promise(r => setTimeout(r, 1500));
const txt = t => (t.textContent || '').replace(/\s+/g, ' ').trim();
const st = bs().filter(b => /^(image이미지|videocam동영상|crop_16_916:9|x[1-4])$/.test(txt(b))).map(b => txt(b) + ':' + (b.getAttribute('aria-pressed') || b.getAttribute('aria-selected') || b.getAttribute('aria-checked')));
const credit = (document.body.innerText.match(/생성 시[^\n]{0,20}크레딧[^\n]{0,10}/) || ['credit:?'])[0];
const agent = bs().find(b => /spark/.test(txt(b)));
document.body.dispatchEvent(new KeyboardEvent('keydown', {key: 'Escape', bubbles: true}));
'cfg:' + txt(cfg) + ' | ' + st.join(' ') + ' | ' + credit + ' | agent:' + (agent ? txt(agent) + ':' + agent.getAttribute('aria-pressed') : 'na')
```

- 통과 조건: `이미지:true`, `16:9:true`, `x2:true`, 모델이 아래 우선순위의 `0 크레딧` 모델, 에이전트(spark) `false`.
- **Flow 에이전트(spark)가 기본 ON 이다.** ON 이면 입력창 안내문이 「목표 설명」이고 설정 칩이 빈 글자로 보인다. 칩이 없다고 판단해 Flow 를 건너뛰지 말고 ① spark 버튼(`aria-label="Flow 에이전트"`)을 눌러 끈다 ② 1.5초 뒤 위 JS 를 다시 실행 ③ 칩에 `🍌 Nano Banana 3 crop_9_16 x2` 처럼 모델 이름이 보이면 정상 ④ 기본 비율이 9:16 이므로 16:9 로 바꾼다. 끈 뒤에도 칩이 빈 글자일 때만 원본 스크린샷 1장으로 확인하고 보고한다. 프로젝트를 열 때마다 다시 켜져 있을 수 있다.
- **모델 우선순위** — 0크레딧인 것 중 위에서부터 고른다.
  1. `Nano Banana Pro` — 목록에 있고 0크레딧일 때만. 지금은 목록에 없다. 다시 나타나면 이것을 쓴다.
  2. `Nano Banana 3` — 출력 1344×756. **현재 기본 선택.**
  3. `Nano Banana 2.1` → `Nano Banana 2` — 위 둘이 없거나 크레딧이 들 때.
  - `Lite` 는 쓰지 않는다. 크레딧 표시가 애매하면 한 단계 아래로 내린다. 보고에는 사용한 모델을 매번 적는다.
- 틀린 항목은 패널에서 바로잡는다 → 부록 §5-1. 부록의 `Nano Banana Pro` / `Nano Banana 2` 표기는 위 우선순위로 읽는다.

**5-2. 투입 (건별 · 동시 2건까지)**

1. `.ProseMirror`에 focus를 준다 → `pm:true` 확인 → `computer:type`으로 프롬프트 입력
2. 전송 버튼이 풀릴 때까지 폴링하고 좌표를 읽는다(아래 코드)
3. 좌표를 클릭하고 3초 뒤 `boxLen < 20`이면 전송 성공이다. 20 이상이면 다음 프롬프트를 치지 않고 2로 돌아간다

```javascript
window._findSend = () => { const pm = document.querySelector('.ProseMirror'); let b = pm;
  for (let i = 0; i < 6; i++) { b = b.parentElement; if (b.querySelectorAll('button').length >= 3) break; }
  const a = Array.from(b.querySelectorAll('button')); return a[a.length - 1]; };
let res = 'wait'; for (let t = 0; t < 6; t++) { if (!window._findSend().disabled) { res = 'enabled'; break; } await new Promise(r => setTimeout(r, 5000)); }
const r = window._findSend().getBoundingClientRect(), sc = SHOT_W / innerWidth;   // SHOT_W = 스크린샷 좌표계 폭(결과에 표시됨, 예 1120)
res + ' len:' + document.querySelector('.ProseMirror').textContent.trim().length + ' xy:' + Math.round((r.left + r.width / 2) * sc) + ',' + Math.round((r.top + r.height / 2) * sc)
```

**5-3. 완료 대기**: 30초 폴링(6×5초)을 쓴다. CDP 상한이 45초라 그 이상 기다리지 않는다. 미완료면 같은 호출을 반복한다. 두 번 연속 값이 같거나 타임아웃이 나면 스크린샷 1장으로 확인한다.

**5-4. 채택**: ⓐ `outline` 마킹(0 빨강·1 연두·2 하늘·3 자홍)과 그리드 스크린샷 1장으로 인덱스를 확인한다. 최신 결과가 인덱스 0이다. ⓑ 후보 쌍마다 3-D ⑤ 원본 확대 검수를 한다. ⓒ 채택한다. ⛔ `computer:zoom` 금지.

**5-5. 캡처 — 그리드 탭에서 바로**

그리드 이미지 출처를 먼저 본다. `flow.google.com`(페이지와 같은 출처)이면 그리드 탭에서 바로 캡처한다. `flow-content.google`(다른 출처)일 때만 옛 '이미지 탭' 경로를 쓴다 → 부록 §5-5.

```javascript
// 그리드 탭 · PICK: 채택 인덱스, KEYS: 슬롯 이름(같은 순서)
const PICK = [2, 1], KEYS = ['_imgHero', '_img1'];
const g = Array.from(document.querySelectorAll('img')).filter(i => i.naturalWidth > 1000);
g.forEach(i => { i.style.outline = 'none'; });
const host = new URL(g[0].src).host, out = [];
PICK.forEach((n, k) => {
  const im = g[n], cw = im.naturalWidth - 150, ch = im.naturalHeight, s = Math.min(1, 1100 / cw);   // 우측 150px = 워터마크 제거
  const c = document.createElement('canvas'); c.width = Math.round(cw * s); c.height = Math.round(ch * s);
  const x = c.getContext('2d'); x.imageSmoothingQuality = 'high'; x.drawImage(im, 0, 0, cw, ch, 0, 0, c.width, c.height);
  // (v8.3) 70KB 상한 — 히어로는 0.6부터, 본문은 0.75부터 0.05씩 낮춘다(최저 0.5). 니트·잎 같은 고질감 사진은 0.55 안팎에서 맞는다(2026-12-13 실측 155→73KB, 육안 차이 없음)
  let q = KEYS[k] === '_imgHero' ? 0.6 : 0.75, u = c.toDataURL('image/webp', q);
  while (u.length * 0.75 / 1024 > 70 && q > 0.5) { q = Math.round((q - 0.05) * 100) / 100; u = c.toDataURL('image/webp', q); }
  window[KEYS[k]] = u;   // ⛔ toBlob·new Image() 로드는 멈춘다(2026-11-28) — 쓰지 않는다
  out.push(KEYS[k] + ' ' + c.width + 'x' + c.height + ' q' + q + ' ' + Math.round(u.length * 0.75 / 1024) + 'KB');
});
window._wpWin = window.open('https://0and1life.com/wp-admin/media-new.php');   // ⛔ '_blank' 금지
'host:' + host + ' | ' + out.join(' | ') + ' | wp:' + !!window._wpWin
```

- 정상값은 `1100x696`(Nano Banana 3, 원본 1344×756) 또는 `1100x689`(Pro, 원본 1376×768), 장당 30~70KB다. q 0.5에서도 70KB를 넘으면 그대로 쓰고 STEP 8에 `용량 {n}KB`를 적는다. `Tainted`가 나면 출처가 바뀐 것이다 → 부록 §5-5.

## STEP 6. 업로드 (postMessage)

**6-1.** 새로 열린 WP 탭을 `tabs_context_mcp`로 확인한다. 같은 배치에서 탭을 닫은 직후 다른 탭을 쓰면 그룹 오류가 나므로, 닫은 뒤에는 다시 조회한다. 그다음 리스너를 붙인다.

```javascript
const s = Array.from(document.querySelectorAll('script:not([src])')).map(x => x.textContent).join('\n');
window._nonce = (s.match(/apiFetch\.createNonceMiddleware\(\s*["']([a-f0-9]+)["']/) || [])[1] || window.wpApiSettings?.nonce;
window._uploadedIds = []; window._upErrors = [];
window.addEventListener('message', async e => {
  if (!e.data?.dataUrl) return; const {dataUrl, filename, altText} = e.data;
  try {
    const [h, b64] = dataUrl.split(','), mime = h.match(/:(.*?);/)[1], bin = atob(b64), u8 = new Uint8Array(bin.length);
    for (let i = 0; i < bin.length; i++) u8[i] = bin.charCodeAt(i);
    const fd = new FormData(); fd.append('file', new Blob([u8], {type: mime}), filename);
    const j = await fetch('/wp-json/wp/v2/media', {method: 'POST', headers: {'X-WP-Nonce': window._nonce}, body: fd}).then(r => r.json());
    if (!j.id) return window._upErrors.push(filename + ' ' + JSON.stringify(j).slice(0, 120));
    await fetch('/wp-json/wp/v2/media/' + j.id, {method: 'POST', headers: {'X-WP-Nonce': window._nonce, 'Content-Type': 'application/json'}, body: JSON.stringify({alt_text: altText})});
    window._uploadedIds.push({id: j.id, url: j.source_url, alt: altText, tag: filename});
  } catch (err) { window._upErrors.push(filename + ' ' + err.message); }
});
'nonce:' + (window._nonce ? 'ok' : 'MISSING') + ' listener ready'
```

**6-2.** 그리드 탭에서 `window._wpWin.postMessage({dataUrl, filename: '0and1life-' + SLUG + '-' + n + '.webp', altText}, 'https://0and1life.com')`를 슬롯마다 연속 전송한다(n = `hero`·`1`·`2`). 공식 실물은 3-A 코드가 같은 리스너로 보낸다.

**6-3.** WP 탭에서 한 번만 폴링한다(최대 20초). `up:N err:0`과 `id+태그`만 반환한다. 도착 순서는 섞이므로 STEP 7에서 **파일명 태그로 매핑**한다.

## STEP 7. 삽입 · 교체 · 저장 (WP 탭 · 두 호출)

**7-1. 조립 + 검증 (한 호출)** — `POST_ID`, `SLOTS`만 채운다. `SLOTS`는 삽입할 본문 슬롯 목록이다: `{n:'1', type:'photo'|'official'|'still'|'motion'|'video'|'embed', h2:'섹션 제목 일부', cap:'캡션(사진은 빈 문자열)', vid:'유튜브 ID', vtitle:'영상 제목', ig:'인스타그램 게시물 코드'}`.

```javascript
const POST_ID = 0, SLOTS = [{n: '1', type: 'photo', h2: '섹션 제목 일부', cap: ''}];
const d = await fetch('/wp-json/wp/v2/posts/' + POST_ID + '?context=edit&_fields=content,featured_media,status,date', {headers: {'X-WP-Nonce': window._nonce}}).then(r => r.json());
const before = d.content.raw; window._finalContent = before; window._postId = POST_ID; window._origStatus = d.status; window._curFeatured = d.featured_media;
window._byTag = {}; window._uploadedIds.forEach(u => { const m = u.tag.match(/-(hero|\d)(?:-\d{4})?\.webp$/); if (m) window._byTag[m[1]] = u; });
const capH = t => t ? '\n    <figcaption style="font-size:13px;color:#777;margin-top:6px">' + t + '</figcaption>' : '';
const imgH = (u, lazy) => '<img class="wp-image-' + u.id + '"' + (lazy ? ' loading="lazy" decoding="async"' : '') + ' style="width:100%;display:block;height:auto;border-radius:8px;" src="' + u.url + '" alt="' + u.alt + '" />';
// (v8.6) 유튜브 — 공개 페이지는 플레이어, 편집 화면(blob:)은 썸네일. 오류 153 방지
const ytH = (id, t) => { const e = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  const doc = "<style>*{margin:0;padding:0}html,body{height:100%;background:#000;overflow:hidden}a{position:absolute;inset:0;display:block}img{width:100%;height:100%;object-fit:cover;display:block}span{position:absolute;left:50%;top:50%;width:68px;height:48px;margin:-24px 0 0 -34px;background:#f00;border-radius:12px}i{position:absolute;left:27px;top:14px;border-style:solid;border-width:10px 0 10px 17px;border-color:transparent transparent transparent #fff}</style>"
    + "<a href='https://www.youtube.com/watch?v=" + id + "' target='_blank' rel='noopener' aria-label='유튜브에서 보기'><img src='https://i.ytimg.com/vi/" + id + "/hqdefault.jpg' alt=''><span><i></i></span></a>"
    + "<script>try{if(/^http/.test(parent.location.protocol))location.replace('https://www.youtube-nocookie.com/embed/" + id + "?rel=0')}catch(e){}</scr" + "ipt>";
  return '<iframe srcdoc="' + e(doc) + '" title="' + e(t) + '" loading="lazy" referrerpolicy="strict-origin-when-cross-origin" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen style="position:absolute;inset:0;width:100%;height:100%;border:0"></iframe>'; };
const mv = window._mv || {}; let c = before, off = 0; const skipped = [];
// 뒤 슬롯부터 넣어야 앞 인덱스가 밀리지 않는다
const pts = SLOTS.map(s => { const h = [...c.matchAll(/<h2[^>]*>([\s\S]*?)<\/h2>/g)].find(m => m[1].includes(s.h2)); return h ? c.indexOf('</p>', h.index) + 4 : -1; });
SLOTS.map((s, i) => [s, pts[i]]).sort((a, b) => b[1] - a[1]).forEach(([s, at]) => {
  let blk = null; const u = window._byTag[s.n];
  if (at < 4) return skipped.push(s.n + ':h2');
  if (s.type === 'photo' && u) blk = '<figure style="margin:20px 0">\n    ' + imgH(u, true) + '\n  </figure>';
  if (s.type === 'official' && u) blk = '<figure class="evidence-capture" style="margin:20px 0">\n    ' + imgH(u, true) + capH(s.cap) + '\n  </figure>';
  if (s.type === 'still' && mv[s.n]?.still) blk = '<figure style="margin:20px 0">\n    ' + imgH({...mv[s.n].still, alt: mv[s.n].alt}, true).replace('<img ', '<img width="1280" height="720" ') + capH(s.cap) + '\n  </figure>';
  if (s.type === 'motion' && mv[s.n]?.mp4) blk = '<figure class="ol-motion" style="margin:20px 0">\n    <video src="' + mv[s.n].mp4.url + '" poster="' + mv[s.n].poster.url + '" width="1280" height="720" autoplay muted loop playsinline preload="metadata" aria-label="' + mv[s.n].alt + '" style="width:100%;height:auto;display:block;border-radius:8px;"></video>' + capH(s.cap) + '\n  </figure>';
  if (s.type === 'video' && s.vid) blk = '<figure class="ol-video" style="margin:20px 0">\n    <div style="position:relative;aspect-ratio:16/9;border-radius:8px;overflow:hidden;background:#000">' + ytH(s.vid, s.vtitle) + '</div>' + capH(s.cap) + '\n  </figure>';
  if (s.type === 'embed' && s.ig) blk = '<figure class="ol-video" style="margin:20px 0">\n    <blockquote class="instagram-media" data-instgrm-permalink="https://www.instagram.com/p/' + s.ig + '/" data-instgrm-version="14" style="max-width:540px;width:100%;margin:0 auto"></blockquote>\n    <script async src="https://www.instagram.com/embed.js"></script>' + capH(s.cap) + '\n  </figure>';
  if (!blk) return skipped.push(s.n + ':' + s.type);
  if (s.type === 'official') off++;
  c = c.slice(0, at) + '\n  ' + blk + c.slice(at);
});
// 스톡 교체 — 첫째는 히어로(fetchpriority, lazy 금지), 둘째부터는 올렸지만 SLOTS에 넣지 않은 본문 이미지
const hero = window._byTag['hero'], rest = Object.keys(window._byTag).filter(t => t !== 'hero' && !SLOTS.some(s => s.n === t)).sort().map(t => window._byTag[t]); let k = 0;
if (hero) c = c.replace(/<img[^>]*>/g, t => {
  if (!/unsplash\.com|pexels\.com|pixabay\.com|FEATURED_IMAGE/.test(t)) return t;
  const first = ++k === 1, u = first ? hero : rest.shift(); if (!u) return t;
  t = t.replace(/src="[^"]*"/, 'src="' + u.url + '"').replace(/alt="[^"]*"/, 'alt="' + u.alt + '"');
  t = /class="/.test(t) ? t.replace(/class="([^"]*)"/, 'class="$1 wp-image-' + u.id + '"') : t.replace('<img', '<img class="wp-image-' + u.id + '"');
  if (!first) return /loading=/.test(t) ? t : t.replace('<img', '<img loading="lazy" decoding="async"');
  return /fetchpriority=/.test(t) ? t.replace(/\sloading="lazy"/, '') : t.replace('<img', '<img fetchpriority="high"');
});
window._newContent = c; window._off = off; window._skipped = skipped;
// 검증 — 헤더를 병합·정규화한 뒤에도 window._guard() 를 다시 불러 저장 허가(_saveOk)를 새로 받는다
window._guard = () => {
const n = (s, re) => (s.match(re) || []).length, A = window._finalContent, B = window._newContent;
const G = {evC: [n(A, /evidence-capture/g), n(B, /evidence-capture/g)], blocks: [n(A, /<!-- wp:/g), n(B, /<!-- wp:/g)],
  ezToc: [n(A, /ez-toc-/g), n(B, /ez-toc-/g)], toc: [n(A, /\[ez-toc\]/g), n(B, /\[ez-toc\]/g)], h1: [n(A, /<h1/g), n(B, /<h1/g)],
  h2: [n(A, /<h2/g), n(B, /<h2/g)], table: [n(A, /<table/g), n(B, /<table/g)], img: [n(A, /<img/g), n(B, /<img/g)],
  stock: [n(A, /unsplash\.com|pexels\.com|pixabay\.com|FEATURED_IMAGE/g), n(B, /unsplash\.com|pexels\.com|pixabay\.com|FEATURED_IMAGE/g)]};
const flags = {figPair: n(B, /<figure/g) === n(B, /<\/figure>/g), dupImg: (B.match(/src="[^"]*"/g) || []).length - new Set(B.match(/src="[^"]*"/g)).size,
  noAlt: n(B, /<img(?![^>]*alt=)/g), noWpCls: (B.match(/<img[^>]*>/g) || []).filter(x => /(0and1life|evidence)-/.test(x) && !/wp-image-\d+/.test(x)).length,
  heroLazy: (B.match(/<img[^>]*>/g) || []).filter(x => /fetchpriority="high"/.test(x) && /loading="lazy"/.test(x)).length,
  absCap: n(B, /<figcaption[^>]*position\s*:\s*absolute/g), fixed26: n(B, /font-size:26px/g), svgAdded: n(B, /<svg/g) - n(A, /<svg/g),
  video: n(B, /class="ol-(motion|video)"/g)};
const same = ['blocks', 'toc', 'h1', 'h2', 'table'].every(x => G[x][0] === G[x][1]) && G.evC[1] === G.evC[0] + window._off;   // 이번에 넣은 공식 이미지 수만큼만 는다
const ok = same && G.ezToc[1] === 0 && flags.figPair && !flags.dupImg && !flags.noAlt && !flags.noWpCls && !flags.heroLazy
  && !flags.absCap && !flags.fixed26 && flags.svgAdded === 0 && flags.video <= 1;
window._saveOk = ok;
return (ok ? 'GUARD PASS' : 'GUARD FAIL') + ' skipped:' + (window._skipped.join(',') || 'none') + ' | '
  + Object.entries(G).map(([a, v]) => a + ' ' + v[0] + ' to ' + v[1]).join(' ; ') + ' | ' + Object.entries(flags).map(([a, v]) => a + ' ' + v).join(' ; ');
};
window._guard()
```

- `GUARD FAIL`이면 저장하지 않는다. 원인을 고쳐 다시 조립한다.
- 히어로 figure가 **제목 오버레이형(A형 · `figure > figcaption > h1`)**이면 그대로 둔다. 제목이 단색 박스에 따로 있는 B형이거나 `position:absolute` 캡션(C형)이면 → 부록 §7-2.6·§7-2.6b로 병합·정규화한 뒤 부록 2.9와 `window._guard()`로 다시 검증한다. `GUARD PASS`가 나와야 7-2로 저장할 수 있다.
- 출력의 `stock` 뒤쪽 숫자가 0이 아니면 바꿀 본문 이미지가 모자라 스톡이 남은 것이다. 저장은 하되 STEP 8에 `스톡 {n}장 남음`을 🔴로 적는다. 스톡 자리에 쓸 본문 이미지는 `SLOTS`에 넣지 않는다.
- 헤더 메타 줄의 "읽는 데 약 N분"은 B·C형을 정규화할 때만 뺀다. A형 글에서는 보고만 한다.

**7-2. 저장 + 상태 보존 + 대표이미지 + 재확인 (한 호출)**

```javascript
if (!window._saveOk) throw new Error('guard fail');
const H = {'X-WP-Nonce': window._nonce, 'Content-Type': 'application/json'}, P = '/wp-json/wp/v2/posts/' + window._postId;   // 7-1에서 저장한 ID
const s = await fetch(P, {method: 'POST', headers: H, body: JSON.stringify({content: window._newContent, status: window._origStatus})}).then(r => r.json());
let out = 'save ' + s.status;
if (s.status !== window._origStatus) out += ' RESTORED ' + (await fetch(P, {method: 'POST', headers: H, body: JSON.stringify({status: window._origStatus})}).then(r => r.json())).status;
const fid = window._byTag['hero']?.id;
if (fid && window._curFeatured === 0) out += ' fm ' + (await fetch(P, {method: 'POST', headers: H, body: JSON.stringify({featured_media: fid, status: window._origStatus})}).then(r => r.json())).featured_media;
const chk = await fetch(P + '?context=edit&_fields=content,status,featured_media', {headers: {'X-WP-Nonce': window._nonce}}).then(r => r.json());
out + ' | recheck ' + chk.status + ' fm ' + chk.featured_media + ' sameLen ' + (chk.content.raw.length === window._newContent.length)
  + ' video ' + (chk.content.raw.match(/class="ol-(motion|video)"/g) || []).length + ' iframe ' + (chk.content.raw.match(/<iframe/g) || []).length
```

- 상태가 원래와 다르면 즉시 되돌리고(코드가 자동으로 함) 보고한다.
- 저장 뒤 `video`나 `iframe` 개수가 줄었으면 WP가 걸러낸 것이다. 모션이면 포스터 `<img>`로 바꾸고, 유튜브면 그 figure를 빼고 다시 저장한다. 그리고 🔴로 보고한다.
- 대표이미지가 이미 지정된 글은 덮어쓰지 않는다.

## STEP 7.5. 프리뷰 검증 (호출 3회 이내 · 영상이 있으면 4회)

`https://0and1life.com/?p=POST_ID&preview=true`를 연다.

**① 기계 검증 + 모바일 실측 (한 호출)**

```javascript
const H = document.documentElement.scrollHeight, out = [];
for (const im of document.querySelectorAll('.entry-content img')) {
  if (im.loading === 'lazy') { im.scrollIntoView({block: 'center'}); await new Promise(r => setTimeout(r, 700)); }
  out.push(im.src.split('/').pop().split('?')[0].replace(/^(0and1life|evidence)-.*?-(hero|\d)/, '$1-$2').slice(0, 26) + ' nw' + im.naturalWidth
    + ' @' + Math.round((im.getBoundingClientRect().top + scrollY) / H * 100) + '% srcset ' + (im.srcset ? 'Y' : 'N') + ' cls ' + (/wp-image-\d+/.test(im.className) ? 'Y' : 'N') + ' ' + (im.getAttribute('loading') || 'eager'));
}
for (const f of document.querySelectorAll('.entry-content figure.ol-video iframe, .entry-content figure.ol-motion video'))
  out.push(f.tagName + ' @' + Math.round((f.getBoundingClientRect().top + scrollY) / H * 100) + '% w' + Math.round(f.getBoundingClientRect().width));
const fr = document.createElement('iframe'); fr.style.cssText = 'position:fixed;left:-4000px;top:0;width:375px;height:1000px;border:0';
fr.src = location.pathname + location.search + '&nc=' + Date.now(); document.body.appendChild(fr);
await new Promise(r => { fr.onload = r; setTimeout(r, 15000); }); await new Promise(r => setTimeout(r, 1500));
const fg = fr.contentDocument.querySelector('.entry-content figure'), cp = fg?.querySelector('figcaption');
const m375 = cp ? Math.round(cp.getBoundingClientRect().top - fg.getBoundingClientRect().top) : 'NO-HERO'; fr.remove();
scrollTo(0, 0);
out.join(' ; ') + ' || TOC ' + document.querySelectorAll('#ez-toc-container, .ez-toc-container').length + ' broken '
  + [...document.querySelectorAll('.entry-content img')].filter(i => i.complete && !i.naturalWidth).length
  + ' h1InFig ' + (document.querySelector('.entry-content figure h1') ? 'Y' : 'N') + ' mobileMargin ' + m375 + 'px'
  + ' svg ' + document.querySelectorAll('.entry-content svg').length
```

- 통과 조건: 생성·공식 이미지가 모두 `srcset Y · cls Y`, 히어로는 `eager`, 본문은 `lazy`, `TOC 1`, `broken 0`, `h1InFig Y`, `mobileMargin ≥ 0`(10 미만이면 320px로 한 번 더 잰다), 인접 이미지·영상 간격 5%pt 이상.
- 대표이미지 테마 블록(`.featured-image.page-header-image-single`)은 `display:none`이다. 히어로가 두 번 잡혀도 결함이 아니다.

**② 육안 확인 (스크린샷 2장, `scale 0.6`)**: 맨 위(히어로 + 제목)와 새 본문 이미지 위치. 워터마크 흔적·글과 맞지 않는 장면·가짜 화면 글자를 본다. **유튜브는 썸네일이 보이는 것만으로 통과시키지 않는다.** 영상을 화면 가운데로 스크롤하고 재생 버튼을 눌러 5초 뒤 스크린샷 1장을 더 찍어, 장면이 바뀌면 통과다. "동영상 플레이어 구성 오류"·"재생할 수 없음"이 보이면 그 figure를 빼고 다시 저장한 뒤 🔴로 보고한다. 재생을 확인하지 않았으면 보고에 '통과'라고 쓰지 않는다.

**③ 뒷정리**: 이 루틴이 연 탭(Flow 그리드·이미지·WP)을 닫고 프리뷰 탭 1개만 남긴다.

## STEP 8. 보고 · 알림

**보고는 아래 형식으로 25줄 안에 쓴다.** 해당 없는 줄은 뺀다.

```
대상: #ID 제목 (status 전→후) · 판정 ev/stk/deco/gen
건너뜀: #ID(사유) …
슬롯: hero=photo|official · 1=photo|official|still|motion|video …
  - 슬롯별 한 줄: 종류 · 미디어ID · 위치% · 근거 훅 문장 · (공식이면 출처 도메인·확인일·개인정보 없음 / 영상이면 채널·길이·업로드일 / 사진이면 "무슨 일이 벌어지는가" 한 문장)
공식 실물·영상: 찾음/없음 + 검색 호출 수 · 브랜드 글이면 공식 로고 위치(hero/본문 n) 또는 🏷 없음 사유
Flow: 모델 · 0크레딧 확인 · 채택 인덱스 · 원본 확대 검수 결과 · 재생성 여부
검증: GUARD PASS · srcset/cls · mobileMargin · broken 0
효율: 도구 호출 수 · CDP 타임아웃 수 · zoom 0
확인 필요: 삭제 대기 미디어 / Writer 쪽 문제 / 지침 개선안(조항 번호 + 붙여넣을 전문)
```

**알림(PushNotification)**: 이미지를 넣었거나, 사용자가 해야 할 일(세션 만료·저장 실패·삭제 확인·지침 개선)이 있을 때만 1회 보낸다. 대상 없음·전부 건너뜀이면 보내지 않는다. 첫 문장은 결과 한 줄로 쓴다.

## 마지막 STEP. 실행 기록 한 줄 (모든 경로에서 필수)

`{CR}\control_tower\runs\YYYY-MM.jsonl`에 한 줄 덧붙인다. 기존 줄은 고치지 않는다. 자격증명·URL 쿼리스트링은 넣지 않는다. `result`는 `성공`·`부분`·`건너뜀`·`실패` 중 하나다.

```bash
python3 - <<'PY'
import json, os, datetime
now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))
root = os.path.expanduser("~/mnt/Claude/control_tower/runs"); os.makedirs(root, exist_ok=True)
rec = {"routine": "4. 0and1life auto image insert", "file": "Schd_0and1Life-Image.md",
       "date": now.strftime("%Y-%m-%d"), "start": "{시작 HH:MM}", "end": now.strftime("%H:%M"),
       "result": "{성공|부분|건너뜀|실패}", "count": 0, "summary": "{60자 이내 한 줄}", "warnings": []}
with open(os.path.join(root, now.strftime("%Y-%m") + ".jsonl"), "a", encoding="utf-8") as f:
    f.write(json.dumps(rec, ensure_ascii=False) + "\n")
PY
```
