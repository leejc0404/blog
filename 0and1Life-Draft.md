# 📋 0and1Life Draft 지침 (Cowork 0and1life-wordpress-draft용)

## 이 문서의 용도

`0and1life-wordpress-draft` (Cowork 예정됨)이 **매 실행 STEP 0에서 1회 읽고**, SEO 점수 미달 시 보정 근거로 참조하는 지침입니다.

- **포함**: **Phase 5-0 지침서 무결성 검증·조항 자기보완**, Phase 5-1 저장 순서 규약, 5-2 재분석 트리거, 5-3 블록구조/820px 체크, 5-4 피드백, Phase 6 완료 처리, Phase 7 카테고리 배정, 오류표
- **제외**: Phase 1~4, 콘텐츠 작성 규칙 → ✏️ 0and1Life Writer 지침 참조
- **번호 안내**: 번호는 Writer 지침의 Phase 체계를 이어받은 것 — Phase 0~4는 Writer 담당이라 이 문서에 없음(의도된 결번, 오타 아님). ⚠️ Writer 지침의 'Phase 5-3(SEO 콘텐츠 품질 자가검수)'과 이 문서의 'Phase 5-3(블록 구조·820px 체크)'은 **서로 다른 문서의 별개 항목**임에 주의.

### 개정 이력
- **v2.3 (2026-12-31)** — 화자 프로필을 Notion 사실 목록으로 옮김. 변경 내역은 GitHub 커밋 기록.

---

## Phase 5-0. 지침서 무결성 검증 및 조항 자기보완 규약

> **"조항이 안 보인다"는 관측에는 서로 다른 두 원인**이 있다 — ⓐ 조회 경로가 캐시된 낡은 사본을 준 것, ⓑ 조항이 실제로 없는 것. 실행 절차는 루틴 `Schd_0and1Life-Draft.md` STEP 0([0-2]~[0-5])에 있다.

### 5-0-A. 조회 무결성 3단 검증 (루틴 STEP 0이 수행)

조항이 안 보이면 루틴 [0-3]의 3단 검증(새 `?cb=` 재조회 → Claude in Chrome 재조회 → 결번 확정)을 **다 밟기 전에는 "없다"고 판정하지 않는다.** 본문 자가검증([0-2])은 아래를 실제 문자열로 확인하고 결과를 로그에 남긴다.
   - `⛔ 발행 차단 관문` 존재 여부
   - `Phase 5-1. 저장 순서 규약` / `Phase 5-3-B` / `Phase 7. 카테고리 배정` 존재 여부
   - 문서 문자 수와 최신 개정 이력 줄(`**v1.x (`)

**어느 단계에서든 조항을 찾으면 그것이 진짜 지침서**다. 캐시본으로 판정을 시작했더라도 되돌려 다시 판정한다. 이 경우는 **상충이 아니므로 상충으로 보고하지 않는다** — 조회 캐시 사고로 기록한다.

### 5-0-B. 조항 자기보완 (Self-Authoring) — 3단 검증 후에도 없을 때만

5-0-A를 전부 통과했는데도 조항이 없으면, 루틴은 **멈추지 않고** 루틴 [0-4] 절차대로 그 조항을 직접 작성해 `{CR}\blog\0and1Life-Draft.md` 에 넣은 뒤(제목에 `(자동 신설 {YYYY-MM-DD}, 루틴 작성)` 표기) 그 회차 판정 기준으로 바로 적용해 draft를 계속 진행한다. 근거 순서 · 보고 방법도 [0-4]를 따른다.

### 5-0-C. 금지

- 3단 검증 없이 "조항 없음"으로 판정하는 것
- 근거 없이 조항 내용을 지어내는 것 (루틴 [0-4]의 ⓐⓑⓒ 밖의 창작)
- 기존 조항의 **삭제·번호 변경** — 자기보완은 **추가만** 허용한다
- 루틴이 git commit·push 를 수행하는 것
- 캐시 사고를 "지침서-루틴 상충"으로 보고하는 것

> ⚠️ **소급 적용 원칙과의 관계**: Phase 5-4의 소급 적용 원칙과 동일하게, 자동 신설된 조항도 **다음 회차부터 기존 글에 소급 점검**한다. 신설 사실만 로그에 남기고 방치하지 않는다.

---

## ⛔ Phase 5-1. 저장 순서 규약 (이 문서에서 가장 중요)

> REST로 본문을 올린 뒤 에디터 탭을 열어둔 채 두면, **draft는 Gutenberg 자동저장이 리비전이 아니라 원본 글에 직접 기록**된다. 그 결과 에디터 메모리에 남아 있던 구버전이 REST 결과를 되덮어쓴다(`<p>` 대량 소실). **탭 정리가 REST 복원보다 먼저**여야 한다.

### 5-1-A. 원칙

1. **에디터 탭이 열려 있는 동안에는 REST로 본문을 쓰지 않는다.**
2. `savePost()` 는 **마지막에 한 번만** 호출한다. 호출할 때마다 TinyMCE 직렬화로 `<p>`·`<br>`가 소실될 수 있다.
3. 본문 REST 수정이 필요하면 **탭 정리 → REST → 검증** 순서를 지킨다.

### 5-1-B. 표준 절차

```
① 에디터에서 GeneratePress 3필드 + Rank Math 설정을 모두 마친다
② savePost() 1회 (여기서 서버측 SEO 점수가 기록된다)
③ 본문 REST 수정이 필요하면:
   ③-1 열린 에디터 탭 전부에서 dirty를 해제한다
        - isEditedPostDirty() 가 true면 savePost() 1회로 해제
        - "Leave site?" 다이얼로그로 navigate가 막히면 억지로 뚫지 말고 이 방법을 쓴다
   ③-2 모든 에디터 탭을 post.php 밖으로 이동시킨다 (예: /wp-admin/upload.php)
   ③-3 그 다음에 REST POST 로 본문을 쓴다
   ③-4 8초 대기 후 GET context=edit 으로 재조회해 검증한다
④ 검증 항목: <p> 개수 · 본문 길이 · ld+json 존재 · evidence figure 존재 · freeform 마커 2개
```

### 5-1-C. 검증 스크립트 (그대로 사용)

```bash
curl -s -u "$CRED" "https://0and1life.com/wp-json/wp/v2/posts/{ID}?context=edit" -o /tmp/p.json
python3 -c "
import json,re
d=json.load(open('/tmp/p.json')); c=d['content']['raw']
print('len',len(c),'| p',len(re.findall(r'<p[ >]',c)),'| ld','application/ld+json' in c,
      '| ev',c.count('evidence-capture'),'| freeform',c.count('wp:freeform'),'| status',d['status'])"
```

`p` 가 기대값보다 크게 작으면(예: 50대 → 한 자릿수) **자동저장에 덮인 것**이다. 5-1-B ③부터 다시 한다.

---

## Phase 5-2. TOC 인식 강제 및 재분석 트리거

### ⚠️ 재분석 트리거는 기본 동작이 아니다

> 클라이언트(JS) 분석은 `getEditedPostContent()` 를 쓰는데 이 값은 freeform 직렬화 과정에서 `<p>`가 소실된 상태라 서버(PHP) 분석보다 구조적으로 불리하다. 트리거를 돌리면 낮은 클라이언트 점수가 서버 점수를 덮어쓴다.

**규칙:**

- `hasTOCPlugin = true` 강제는 **Rank Math 설정 단계에서 미리** 넣는다(STEP 6d). 이것만으로 TOC 인식은 해결된다.
- **재분석 트리거는 기본적으로 실행하지 않는다.** 서버 점수를 그대로 기록한다. 예외: 5-3-B의 ✅ 기술 항목(메타 설명·내부 링크 등)을 REST로 고친 뒤 그 반영을 확인할 때만 1회 돌린다.
- 점수를 올리려고 돌리지 않는다.

### 트리거 스크립트 (조건 충족 시에만)

```javascript
const { dispatch, select } = wp.data;
if (window.rankMath && window.rankMath.assessor) window.rankMath.assessor.hasTOCPlugin = true;

const fb = select('core/editor').getBlocks().find(b => b.name === 'core/freeform');
if (fb) {
  const orig = fb.attributes.content;
  dispatch('core/editor').updateBlockAttributes(fb.clientId, { content: orig + ' ' });
  setTimeout(() => {
    dispatch('core/editor').updateBlockAttributes(fb.clientId, { content: orig });
  }, 800);
} else {
  console.error('❌ freeform 블록 없음');
}
```

⚠️ 舊 `wp.data.dispatch('rank-math').updateReduxState({hasTOCPlugin:true})` 는 존재하지 않는 함수(TypeError)이므로 사용 금지.
⚠️ 트리거 실행 후에는 에디터가 dirty 상태가 된다 → **반드시 Phase 5-1-B ③ 절차로 정리**한 뒤 세션을 끝낼 것.

---

## Phase 5-3. 블록 구조 / 820px 무결성 체크 (Cowork 보정용)

**🟢 추가 SEO (블록 구조)**

- [ ] `core/freeform` 블록 **단일**로 HTML 삽입 (`getBlocks()` 결과가 `['core/freeform']` 하나여야 함)
- [ ] `hasTOCPlugin = true` 강제 설정 완료 (STEP 6d에서 선반영)
- [ ] `[ez-toc]` 숏코드가 3줄 요약 바로 아래·첫 `p.o1-step` 위에 **한 번** 있다 (없으면 Easy TOC가 진행 표시와 첫 H2 사이에 목차를 끼운다). 옛 `<!-- TABLE OF CONTENTS -->` 마커는 Easy TOC가 읽지 않으므로 `[ez-toc]`로 바꾼다

**🟢 820px 컨테이너 무결성**

- [ ] 모든 콘텐츠가 `max-width:820px; padding:0 16px 40px; box-sizing:border-box;` 래퍼 안에 위치하는가?
- [ ] HTML 내 이미지가 plain `<figure>/<img>` 태그로 삽입, `<!-- wp:image -->` 마커 없는가?
- [ ] freeform 블록 외부에 별도 Gutenberg 이미지 블록(`alignwide`) 없는가?
- [ ] 래퍼 div의 horizontal padding이 `0 16px` 이상인가?

**🟢 키워드 입력 (누락 금지)**

- [ ] Rank Math 포커스 키워드 필드에 Notion 기본 정보 표의 **Focus Keyword(메인) + Sub Keywords(블루오션 → 레드오션) 전부**를 쉼표로 연결해 입력했는가? **총 4~5개, 메인이 첫 번째** (Writer 1-1)
- [ ] Sub Keywords를 나눌 때 **쉼표와 ` / ` 둘 다** 구분자로 본다 — 옛 초안은 ` / `로 적혀 있다.
- [ ] 저장 후 검증: `wp.data.select('rank-math').getKeywords()` 결과의 쉼표 항목이 **4개 이상**인가? 3개 이하면 Notion `Sub Keywords`가 모자란 것 — STEP 7에 `⚠️ 키워드 세트 {n}개 — Writer 1-1 미달` 한 줄 보고(루틴이 키워드를 지어내지 않는다).

**🟢 최종 확인**

- [ ] Rank Math 점수 — **70점 이상 권장**(루틴 [6j]). 실패 항목 중 5-3-B의 ✅ 항목만 조치하고, 그래도 70 미만이면 그 점수로 넘어가며 STEP 7에 경고 한 줄
- [ ] 임시저장(Draft) 상태 확인
- [ ] 본문 무결성 재검증 (Phase 5-1-C)

### 5-3-B. 점수 미달 시 — 조치 가능 여부 선판정

**70점 이상이 권장 목표다(루틴 [6j]). 실패 항목 중 아래 ✅ 항목만 조치하고, 나머지는 사양으로 기록한다.** 보정을 시작하기 전에 실패 항목이 조치 대상인지부터 가른다. 실패 항목은 루틴 [6j] 1)의 스크립트로 뽑는다.

| 실패 항목 | 판정 | 조치 |
|---|---|---|
| `keywordInPermalink` | ⛔ **구조적 — 조치 불가** | 슬러그 영문 정책. **변경 금지.** 로그에 '사양'으로 기록 |
| `hasContentAI` | ⛔ **PRO 전용 — 조치 불가** | 로그에만 기록 |
| `contentHasShortParagraphs` | ⛔ **구조적 — 조치 불가** | 아래 참조 |
| `keywordIn10Percent` | ✅ 조치 가능 | 공감 한마디(Writer 2-3 ②)에 Focus Keyword가 자연스럽게 1회 있는지 확인. 없을 때만 그 문장을 다듬는다(문장 앞에 키워드를 붙이지 않는다) |
| `keywordInSubheadings` | ✅ 조치 가능 | FAQ 소제목만 `💬 {메인 키워드} 자주 묻는 질문`으로 바꾼다. 본문 H2 문장은 바꾸지 않는다 |
| `keywordInImageAlt` | ✅ 조치 가능 | 대표 이미지 alt 앞에 메인 키워드를 자연스럽게 1회(예: `모두의 AI 챗GPT 비교에 쓰인 …`). 이 두 곳 밖의 키워드 삽입·반복은 금지 |
| `keywordInMetaDescription` | ✅ 조치 가능 | 메타 설명 150자 이내 + Focus Keyword |
| `linksHasInternal` | ✅ 조치 가능 | `/slug/` 상대경로 내부링크 1개 이상 |
| `contentHasAssets` | ✅ 조치 가능 | 이미지 1개 이상 |
| `lengthContent` | ⛔ **사양 — 조치 불가** | Writer 2-5가 분량을 **공백 제외 1,200~2,500자**로 정했다. 이 항목이 실패해도 **본문을 늘리지 않는다** — 로그에 '사양(분량 상한)'으로 기록 |
| `keywordDensity` | ⛔ **사양 — 조치 불가** | 5-3-C 참조 |

> ### ⛔ `contentHasShortParagraphs` — 문단을 쪼개도 해소되지 않는다
>
> Rank Math가 분석하는 대상은 저장본이 아니라 `getEditedPostContent()` 이고, 이 값은 freeform 블록 직렬화 과정에서 `<p>` 태그가 소실된 상태다. 본문 문단을 아무리 잘게 쪼개도 통과하지 않는다.
>
> **규칙**: 이 항목이 실패로 뜨면 **보정을 시도하지 말고** 로그에 "freeform 직렬화 구조적 한계 — 조치 불가"로 기록하고 넘어간다. 서버측 저장 점수에서는 이 항목이 통과하므로 **재분석 트리거를 돌리지 않는 것이 점수상 유리하다**(Phase 5-2 참조).

**조치 가능 항목이 하나도 없으면 보정을 생략하고 서버 점수를 그대로 기록한다.**

### 5-3-C. `keywordDensity` — 사양, 조치 안 함

Writer 2-5가 포커스 키워드를 **본문 2~4회, 밀도 목표 없음**으로 정했다(네이버는 과도한 키워드 반복을 어뷰징 신호로 본다). 그래서 Rank Math의 밀도 하한 실패는 **정상**이다.

| 실패 항목 | 판정 | 조치 |
|---|---|---|
| `keywordDensity` 하한 미달 | ⛔ 사양 | 기록만. 키워드를 더 넣지 않는다 |
| `keywordDensity` 상한 초과(2.5%↑) 또는 5-7 `kwCount` 5회↑ | 🟡 Writer 소관 | 보정하지 않고 STEP 7에 `⚠️ 키워드 과다 {n}회 — Writer 2-5` 한 줄 보고 |

---

## Phase 5-4. 피드백 체크리스트

- [ ] (공감 검증) 한국 직장인/부업러가 처음 3초에 "나 이거 해당되는데" 반응이 나오는가? → Yes여야 함.
- [ ] (지식 검증) 직접 써보거나 검증된 정보만 담겼는가? → Yes여야 함.
- [ ] (제목 검증) 제목만 보고 답이 금방 보이지 않고 "어떻게?", "진짜?" 궁금한가? → Yes여야 함.
- [ ] (슬러그 검증) 슬러그가 영어로만 작성되었는가? → Yes여야 함.
- [ ] (실용성) 바로 따라할 수 있는 구체적 팁이 3개 이상 있는가? → Yes여야 함.

### ⛔ 발행 차단 관문 (Draft 루틴 STEP [4f]이 이 항목으로 판정)

- [ ] **① 원본자료** — 1급 원본 자료(직접 조작한 화면 캡처·실측 수치) 최소 1개. 계산표·공식 수치 재정리만으로는 불통과

> ⛔ **본문 삽입 금지 자료 — SEO 리서치 산출물**
> **필자의 키워드 리서치 과정은 독자가 볼 이유가 없다.** 아래는 주제 선정·수요 검증에는 계속 쓰되, **완성 글 본문에는 표·캡처·문장 어떤 형태로도 넣지 않는다.**
> - 구글 **자동완성** 제안 목록·순위·개수 (캡처 및 실측표 모두)
> - SERP 순위, 경쟁글 개수, 검색량·난이도 지표
> - 키워드 툴 화면, Search Console·GA 화면
> - "구글에 무엇을 치는지" 를 소재로 삼은 섹션·H2 전반
>
> **판정 질문 한 줄: "독자가 이 캡처를 보고 행동을 바꾸는가?"** 아니오면 넣지 않는다. 잘 찍은 자동완성 캡처도 반려 대상이다.
> **대신 넣는 것**: 정부·공공기관 조회 결과, 요금·운영시간 안내, 공식 지원 목록, 법령 조문, 신청 서식·예약 화면.

> ①의 세부 절차 — 앱전용 화면 판정(사유 코드 `1급-앱전용`) · 캡처 경로가 막혔을 때의 대체 경로 1~3 · 캡처 대상 선정 · 캡처 표준 우회로와 업로드 — 는 루틴 `Schd_0and1Life-Draft.md` [4f]에 있다. 여기에 옮겨 적지 않는다.
- [ ] **② 가짜경험** — 하지 않은 일의 1인칭 서술 0건. ⚠️ **도입 첫 문단을 특히 주의해 읽는다.** 주어가 생략된 완료형("~끊었습니다. ~요청했더니")은 필자의 실경험으로 읽힌다. Writer 메모에 "0건"이라 적혀 있어도 본문을 직접 읽고 판정한다
- [ ] **③ 이미지출처** — 모든 `<img>`가 자체 업로드(0and1life.com) 또는 images.unsplash.com 또는 `[FEATURED_IMAGE_URL]` 플레이스홀더. 타 사이트 핫링크(gstatic·pstatic 등) 0건

**화자 프로필 (② 판정 기준)** — 화자 사실의 원본(Notion `0and1Life 화자 사실 목록`)과 판정 방법은 루틴 [4f] ②에 있다.

**삽입 마크업 표준**
- 글당 **1장**. 결과·조문 영역 중 **판단에 필요한 줄만** 잘라 찍는다 — 390px 화면에서 표시 높이 약 380px(화면 절반) 이하. 공시표처럼 줄이 많은 화면은 해당 행 2~3줄만.
- figcaption은 **한국어 한 줄**: `{기관} {자료명} · {YYYY-MM-DD} 확인`. 영어 `Captured` 금지. 캡처의 핵심 숫자는 본문 문장에 글자로 한 번 있어야 한다.
- alt는 **캡처에 보이는 내용을 설명하는 문장**(키워드 강제 없음).
- 파일명 `evidence-{SLUG}-{n}` · `class="evidence-capture"` · `<img>`의 `class="wp-image-{MEDIA_ID}"`는 반드시 지킨다(루틴 [4f]).
```html
<figure class="evidence-capture" style="margin:22px 0; border:1px solid #e2e8f0; border-radius:12px; padding:8px; background:#fafafa;"><img class="wp-image-{MEDIA_ID}" loading="lazy" decoding="async" style="width:100%;display:block;height:auto;border-radius:8px;" src="{URL}" alt="{캡처 내용 설명}" /><figcaption style="font-size:13px; color:#64748b; margin-top:6px;">{기관} {자료명} · {YYYY-MM-DD} 확인</figcaption></figure>
```

> ⚠️ **소급 적용 원칙**: 새 관문을 만들면 **기존 글에도 반드시 소급 적용**한다(신규 글에만 걸면 기존 글이 방치된다).

---


## Phase 5-7. 📱 모바일 화면 점검

> 독자는 휴대폰으로 읽는다. Draft는 올린 글을 **휴대폰 화면(폭 390px)으로 띄워 처음부터 끝까지 직접 읽어 보고**, 가독성이 좋은지 느낀 뒤에만 Draft일을 기록한다. 데스크톱 화면이나 HTML 소스만 보고 통과시키지 않는다.
> 기준은 Writer 지침 2-3 뼈대와 2-5다(공백 제외 1,200~2,500자 · **9화면 이내** · 결론 한 번 · 키워드 2~4회 · 표 2개·이미지 2장 이하 · H2 4~5 · FAQ 3). 읽을 때 가장 먼저 보는 것은 **같은 말을 두 번 하는가**다.

> ⚠️ 사이트 CSS(WP **외모 > 사용자 정의하기 > 추가 CSS**)가 글의 `keep-all`을 덮어쓸 수 있다. 그래서 ②의 `keepAll`은 래퍼가 아니라 **본문 `<p>`·`<td>`·`<strong>` 실제 계산값**으로 잰다. 사이트 CSS를 다시 `break-all`로 되돌리지 않는다.

**방법 — 390px 프레임**. 이 환경에서는 `resize_window` 가 뷰포트에 반영되지 않는다(`outerWidth`/`outerHeight` = 0). 창 크기를 바꾸지 말고, 미리보기 탭 위에 **폭 390px iframe**(아이폰 12~15 크기)을 띄운다. 같은 도메인이라 iframe 안이 모바일 레이아웃(미디어쿼리 포함)으로 그려지고 JS 측정도 된다.

```js
// ① 390px 프레임 띄우기 — 미리보기(/?p={WP_POST_ID}&preview=true) 탭에서 실행
const u = location.href.split('#')[0] + (location.search ? '&' : '?') + 'mf=' + Date.now();
document.body.insertAdjacentHTML('beforeend', `<div id="mf-wrap" style="position:fixed;inset:0;z-index:2147483647;background:#e5e7eb;display:flex;justify-content:center;align-items:flex-start;padding-top:8px"><iframe id="mf" src="${u}" style="width:390px;height:844px;border:0;background:#fff;box-shadow:0 0 0 8px #111;border-radius:24px"></iframe></div>`);
```
```js
// ② 로드 후 측정 (같은 도메인이라 contentDocument 접근 가능) — keepAll은 래퍼가 아니라 본문 요소의 실제 계산값
const d = document.getElementById('mf').contentDocument, w = d.defaultView;
const R = d.querySelector('[id$="-report"]'), P0 = R.querySelector(':scope > p:not(.o1-sc-note)');
const wb = s => { const e = R.querySelector(s); return e ? w.getComputedStyle(e).wordBreak : 'none'; };
const ps = [...R.querySelectorAll('p')].filter(p => !p.closest('figure,.trust-note,.o1-sc-box,.ai-knowledge-snippet') && !/^Q\./.test(p.innerText.trim()) && parseFloat(getComputedStyle(p).fontSize) >= 15);
const lines = p => Math.round(p.getBoundingClientRect().height / (parseFloat(getComputedStyle(p).lineHeight) || 30));
JSON.stringify({
  vw: w.innerWidth,
  screens: Math.ceil(d.documentElement.scrollHeight / 760),
  overflowX: d.documentElement.scrollWidth > w.innerWidth,
  keepAll: { p: wb('p'), h1: wb('h1'), h2: wb('h2'), td: wb('td'), strong: wb('strong') },
  longParas: ps.filter(p => lines(p) > 6).map(p => ({lines: lines(p), head: p.innerText.slice(0, 25)})),
  oneLiners: ps.filter(p => lines(p) <= 1).length, pCount: ps.length,
  strongCount: R.querySelectorAll('p > strong, li > strong, td > strong').length,
  colorCount: [...R.querySelectorAll('p strong')].filter(e => e.style.color).length,
  tables: [...R.querySelectorAll('table')].map((t, i) => ({i, cols: t.rows[0]?.cells.length, hidden: t.scrollWidth > t.parentElement.clientWidth + 2})),
  h2Count: R.querySelectorAll('h2').length,
  faqCount: [...R.querySelectorAll('p > strong')].filter(s => /^Q\./.test(s.innerText)).length,
  heroCut: (() => { const f = R.querySelector('figure'); return !!f && f.querySelector('figcaption')?.getBoundingClientRect().height > f.getBoundingClientRect().height; })(),
  firstAnswerTop: P0 ? Math.round(P0.getBoundingClientRect().top) : -1,
  firstStrong: !!R.querySelector(':scope > p strong'),
  pFont: P0 ? getComputedStyle(P0).fontSize : null,
  evidence: [...R.querySelectorAll('figure.evidence-capture img')].map(i => ({shown: Math.round(i.getBoundingClientRect().width), natural: i.naturalWidth, shrink: +(i.naturalWidth / i.getBoundingClientRect().width).toFixed(1)}))
});
```
```js
// ②-b 네이버 모바일 포맷 측정 — ②와 같은 프레임에서. KW = Notion 기본 정보 표의 Focus Keyword
const KW = '{FOCUS_KEYWORD}';
const body = [...R.querySelectorAll(':scope > *')].filter(e => !e.matches('figure:first-of-type, .trust-note, script')).map(e => e.innerText).join('\n');
const caps = [...R.querySelectorAll('figcaption')].map(c => c.innerText.trim()).filter(Boolean);
const ps2 = [...R.querySelectorAll(':scope > p')].filter(p => !/^Q\./.test(p.innerText.trim()));
let run = 0, maxRun = 0; ps2.forEach(p => { const one = (p.innerText.match(/[.?!요죠다]\s/g) || []).length <= 1 && p.innerText.length < 60; run = one ? run + 1 : 0; maxRun = Math.max(maxRun, run); });
JSON.stringify({
  chars: body.replace(/\s/g, '').length,
  hasSummary: !!R.querySelector('.o1-summary li, .ai-knowledge-snippet li'),
  hasTodo: R.querySelectorAll('.o1-todo li').length,
  kwCount: (body.match(new RegExp(KW.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'), 'g')) || []).length,
  numCount: (body.match(/\d[\d,.]*\s?(만원|억원|원|%p|%|개월|주|일|개|펜|병|mg)/g) || []).length,
  tables: R.querySelectorAll('table').length,
  bodyImgs: R.querySelectorAll('figure img').length - 1,
  videos: R.querySelectorAll('video').length,
  evidence: R.querySelectorAll('figure.evidence-capture').length,
  captured: (R.innerText.match(/Captured/gi) || []).length,
  dupCaptions: caps.length - new Set(caps).size,
  oneLinerRun: maxRun,
  pFont2: (() => { const c = w.getComputedStyle(R.querySelector(':scope > p')); return c.fontSize + '/' + c.color; })(),
  tocPos: (() => { const t = R.querySelector('#ez-toc-container'); return !t ? 'none' : (t.previousElementSibling?.classList.contains('o1-summary') && t.nextElementSibling?.classList.contains('o1-step')) ? 'ok' : 'wrong'; })(),
  steps: R.querySelectorAll('.o1-step').length, nexts: R.querySelectorAll('.o1-next').length, charts: R.querySelectorAll('.o1-chart').length, h2Color: w.getComputedStyle(R.querySelector('h2')).color,
  marks: [...R.querySelectorAll('strong')].filter(e => /gradient/.test(e.getAttribute('style') || '')).length,
  h2TwoLine: [...R.querySelectorAll('h2')].filter(h => h.getBoundingClientRect().height > 40).length,
  h2Border: w.getComputedStyle(R.querySelector('h2')).borderLeftColor,
  h2: [...R.querySelectorAll('h2')].map(h => h.innerText.trim())
});
```
```js
// ③ 한 화면씩 내리며 스크린샷 → 직접 읽기 (k = 0, 1, 2 … 끝까지). 스크린샷은 프레임 영역만 zoom 으로 찍는다
document.getElementById('mf').contentWindow.scrollTo(0, k * 760);
// ④ 끝나면 프레임 제거
document.getElementById('mf-wrap').remove();
```

**읽기 — 화면마다 스스로 묻는다** (스크린샷을 한 장씩 보며 끝까지)
- 첫 화면에 검색어의 답(숫자·날짜)이 보이는가? 핵심 숫자 하나가 굵게 보이는가?
- 글자 벽이 있는가 — 한 문단이 4줄을 넘는가?
- 숫자·단어가 줄바꿈으로 쪼개지는가? (`79만 9,0/00원` 같은 것이 한 군데라도 있으면 keepAll 측정값부터 다시 본다)
- 표의 열이 잘려 옆으로 밀어야 보이는가? 특히 핵심 값 열이 숨는가?
- 목차가 한 화면을 다 먹는가? **같은 말을 두 번 하는가?**(3줄 요약의 숫자가 본문·그림·FAQ에서 다시 나오는가) 다음 화면으로 넘기고 싶은가, 지루한가?

**판정**

| 항목 | 기준 | 실패 시 |
|---|---|---|
| 가로 넘침 `overflowX` | false | 🔴 원인 요소 수정(래퍼 padding · 고정폭 요소 · 긴 URL) |
| 히어로 제목 잘림 `heroCut` | false | 🔴 히어로 규칙(그리드 스택·clamp)대로 수정 |
| 한글 줄바꿈 `keepAll.*` | **p·h1·h2·td·strong 전부 `keep-all`** | 🔴 래퍼 style 확인. 래퍼가 정상인데 자식이 `break-all`이면 **사이트 CSS 사고**다 — 글을 고치지 말고 STEP 7에 `🚨 사이트 CSS break-all 재발` 로 알리고 Draft일 기록 보류 |
| 숨은 표 `tables[].hidden` | 0 | 🟡 숫자 셀 `white-space:nowrap`·래퍼 확인. 4열 이상이면 `Writer 소관 — 2~3열 재구성 필요` 기록 |
| 긴 문단 `longParas` (6줄 초과) | 0 | 🟡 문장 경계에서 `<p>` 를 둘로 나눈다(문장은 바꾸지 않는다). ⛔ FAQ 문단은 나누지 않는다 — FAQPage 스키마 정규식이 깨진다 |
| 한 문장 문단 연속 `oneLinerRun` | 2 이하 | 🟡 3개 이상 이어지면 2~3개씩 `<p>` 하나로 합친다(문장은 바꾸지 않는다) |
| 굵은 글씨 `strongCount` | 4~10 | 🟡 기록(`Writer 소관`) — 0개면 핵심이 안 보이고, 10개를 넘으면 전부 같은 무게다 |
| 색 강조 `colorCount` | 판정하지 않는다 — 강조 글자에 진한 색(#191f28)이 기본으로 들어가 이 값은 의미가 없다. 형광펜 `marks`로 본다 | — |
| 화면 수 `screens` | **9 이하** | 🟡 10~12 기록(`Writer 소관 — 분량`) · **12 초과면 🔴 Draft일 기록 보류** |
| 본문 글자 `chars` | 1,200~2,500 | 🟡 기록(`Writer 소관`) · 3,000 초과면 🔴 |
| 3줄 요약 `hasSummary` · 오늘 할 일 `hasTodo` | true · 3 | 🔴 없으면 `Writer 소관 — 뼈대(2-3) 누락`으로 보류 |
| 글자 `pFont2` | `17px` · `rgb(51, 61, 75)` | 🟡 래퍼 style이 Writer 2-3 템플릿과 같은지 확인해 맞춘다(구조 보정). 테마 CSS가 덮으면 `🚨 사이트 CSS` 로 알린다 |
| 목차 위치 `tocPos` | `ok` (3줄 요약 바로 아래 · 첫 진행 표시 위) | 🟡 `wrong`·`none`이면 raw에서 `[ez-toc]`를 지우고 첫 `<p class="o1-step"` 바로 앞에 `[ez-toc]` 한 줄을 넣는다(구조 보정 — 진행 표시와 H2 사이에 목차가 끼면 '궁금증 1 / 3'이 목차 제목처럼 보인다) |
| 진행 표시 `steps` · 예고 질문 줄 `nexts` | 본문 H2 수(보통 3) · **0** | 🟡 `nexts`가 있으면 그 `<p class="o1-next">`를 뺀다(구조 보정 — 소제목과 같은 말). `steps` 불일치는 기록 |
| 차트 `charts` · 표 `tables` | 수치 비교 글이면 차트 1 · 표는 0~1 | 🟡 3열 숫자 비교표가 있으면 기록(`Writer 소관 — 막대 차트로`) |
| 소제목 색 `h2Color` | 테마색(검정 아님) | 🟡 H2 style의 `color`를 테마색으로 맞춘다(구조 보정) |
| 형광펜 `marks` | 2 | 🟡 기록(`Writer 소관`) |
| H2 두 줄 `h2TwoLine` · 세로줄 색 `h2Border` | 0 · 테마색 | 🟡 두 줄이면 기록(`Writer 소관 — 제목 줄이기`). 세로줄이 빨강(테마 기본)이면 H2 style에 `border-left`를 넣는다(구조 보정) |
| 키워드 `kwCount` | 2~4 | 🟡 5회 이상이면 `Writer 소관 — 키워드 과다` 기록(5-3-C) |
| 숫자 표현 `numCount` | 30 이하 | 🟡 기록(`Writer 소관 — 숫자 과다`) |
| 표 `tables` · 본문 이미지 `bodyImgs` · 영상 `videos` | ≤2 · ≤2 · ≤1 | 🟡 초과분 중 **표와 같은 내용을 그린 그림·영상**은 Draft가 본문에서 뺀다(미디어 라이브러리는 그대로). 그 외는 기록 |
| 증빙 `evidence` · `captured` · `dupCaptions` | ≤1 · 0 · 0 | 🟡 `Captured` → `확인` 한국어 캡션으로, 중복 캡션은 하나 삭제(구조 보정) |
| H2 수 `h2Count` / FAQ 수 `faqCount` | 4~5 / 3 | 🟡 기록(`Writer 소관`) |
| 첫 화면 답 `firstAnswerTop` · `firstStrong` | 844 미만 · true | 🟡 기록(`Writer 소관`) |
| 증빙 판독 `evidence.shrink` | 2.5 이하 | 🟡 [4f] 📱 규격으로 재캡처, 불가하면 figcaption에 핵심 숫자 글자로 |
| 본문 글자 `pFont` | 17px | 🟡 위 `pFont2` 행과 같이 처리 |
| 읽기 소감 | 막힘 없이 끝까지 읽힘 | 걸린 곳을 화면 번호와 함께 기록 |

- Draft가 고치는 것은 **구조뿐**이다 — 문단 나누기·합치기(문장 불변) · 래퍼 style · 표 래퍼·nowrap · figcaption 숫자. 문장·숫자·표 구성·분량은 Writer 소관이라 기록만 한다. **내용을 덧붙이지 않는다.**
- 🔴 가 남으면 Draft일을 기록하지 않는다. 🟡 는 고치거나 기록하고 진행한다. 구조를 고쳤으면 ②를 다시 돌려 확인한다.
- 기록: STEP 7 완료 알림 한 줄. 형식은 루틴 [6k-M]을 따른다(Notion에는 쓰지 않는다).

### 5-7-B. 기존 발행 글 소급 보정 (5-4 소급 적용 원칙)

모바일 규칙은 2026-10-16 이후 글에만 적용돼 왔다. Draft 루틴은 **매 회차 신규 draft를 끝낸 뒤 발행 글 1편**을 골라 아래를 한다(신규가 없는 날도 한다).

1. 대상: `GET /wp-json/wp/v2/posts?status=publish&before=2026-10-16T00:00:00&orderby=date&order=desc&per_page=20` 에서 아직 `📱 소급 점검` 기록이 없는 글 중 **최근 발행순** 1편.
2. 5-7 ①~④를 그대로 돌리고 읽는다.
3. **구조 보정은 Draft가 바로 한다**(5-1 저장 순서 준수): 래퍼 `keep-all` 추가 · 히어로를 2-3b 그리드로 교체(기존 히어로 이미지 그대로) · 4줄 넘는 문단 분할 · 숫자 셀 nowrap · 스니펫 라벨 한국어화(`Core Fact→한 줄 답`, `Primary Insight→왜`, `Actionable Tip→오늘 할 일`) · 증빙 figcaption 숫자 · `wp-image-{ID}` 누락 보완.
4. **내용 축약(분량·H2·FAQ 수·표 재구성·새 뼈대로 다시 쓰기)은 하지 않는다** (새 포맷으로의 재작성도 Writer 소관이다) — `Writer 소관` 으로 STEP 7과 Notion 반려/백로그에 `📱 소급: #{번호} {슬러그} — 화면 n · H2 n · 표 열 n · 요청: 축약` 한 줄을 남긴다. 사용자가 "다시 써"라고 지시한 글만 Writer가 재작성한다.
5. 보정 후 Rank Math 점수를 재확인해 **떨어지면 되돌린다**(5-3-B). 슬러그·제목·메타·내부 링크·제휴 박스는 건드리지 않는다.
6. STEP 7 알림에 `📱 소급 보정: #{번호} {슬러그} 화면 a→b · 보정 k건 · SEO x→y` 한 줄.

---

## Phase 6. 완료 후 처리

**6-1. Notion 업데이트**

- [0] 또는 [1] 블로그 글 현황표 Draft일 기입 — 완료 처리로 Notion에 쓰는 것은 이 한 칸뿐이다(반려 로그 행은 루틴 [4f], 오래된 초안 보류 표기는 루틴 [2-old]). 상태 · WordPress Post ID · Rank Math 점수는 STEP 7 알림과 실행 기록에만 남긴다(루틴 'Notion 기록 최소화')
- ⚠️ Draft일은 **STEP 6 전 과정이 성공했을 때만** 기록한다. GP 미반영·Rank Math 실패·Chrome 로그인 실패 시 공란 유지(다음 실행에서 재시도)

**6-2. 공개 전환**

> ⚠️ 이 루틴은 공개(Publish)·예약발행(future)을 직접 실행하지 않는다. 예약은 대표 이미지가 들어간 뒤 5번 루틴(`GSC-Daily-Report-Routine.md` 0-B행)이 한다(루틴 [6n]).

---

## Phase 7. 카테고리 배정

### 7-1. WP 카테고리 매핑

> ⭐ **이 표에는 주간 한도를 두지 않는다.** 한도·균형 판정은 7-3의 지시대로 Writer 1-3 R1~R6을 직접 조회해서 한다. 이 문서가 소유하는 것은 `Notion 서브카테고리 → WP ID → slug` 매핑뿐이다.

| Notion 서브카테고리 | WP ID | slug |
|---|---|---|
| 💰 직장인 재테크 | **23** | office-worker-finance |
| 💼 대기업 직장인 생활 | **29** | corporate-worker-life |
| 📐 생활 규정·계약 계산 | **30** | time-money-saving *(slug 유지 — 이름과 불일치하지만 변경 금지)* |
| 💍 Wedding | **27** | wedding |
| 🏠 Life · My Story | **25** | daily-life |
| 🤖 AI 정보 | **26** | ai-guide *(허용 각도·재동결 게이트는 Writer 1-3)* |
| 0. 테크와 효율 | 18 | tech-efficiency *(사용 중단 — 레거시, 신규 배정 금지)* |

- 매핑 없는 서브카테고리는 **생성 전에** `GET /wp-json/wp/v2/categories?search={이름}` 으로 동일·유사 카테고리 존재 여부를 먼저 확인한다. 신규 생성은 최후 수단.
- Notion 서브페이지 "Category" 행에 `(WP 29)` 처럼 ID가 명시돼 있으면 **그 값을 그대로 사용**한다.

### 7-2. 카테고리 경계 판정 (한 문장 테스트)

겹치면 **더 좁은 쪽**으로 보낸다.

| 카테고리 | 판정 질문 | 예시 |
|---|---|---|
| 📐 생활 규정·계약 계산 | "생활에서 나가는 돈을 조문·약관·요금표로 판정하거나 계산하는가?" | PT 환불, 월세 원상복구, 주차 과태료, 택배 파손, 항공 지연 보상, 제습기 전기세, 정수기 렌탈 vs 구매, 인터넷 재약정, 구독 정리 |
| 💰 직장인 재테크 | "국가·금융기관에 내거나 받는 돈인가?" | 세금, 4대보험, 연금, 청약, 지원금 |
| 💼 대기업 직장인 생활 | "고용관계에서 발생하는가?" | 통상임금, 연차, 성과급, 퇴사, 이직 |
| 💍 Wedding | 결혼 준비 전 과정 | 스드메, 보증인원, 축의금 |

⚠️ '웨딩홀 계약금 환불'처럼 겹치는 것은 **웨딩이 아니라 📐 규정·계약 계산**으로 보낸다.

### 7-3. 편중 방지 규칙 — Writer 직접 조회

⛔ **여기에 R1~R6을 옮겨 적지 않는다.** 판정은 루틴 [0-6](Writer 1-3 `**카테고리 균형 규칙 (R1~R6)**` 전문 조회 · 조회 실패 시 판정 생략)과 [6o](적용 · STEP 7 보고) 절차대로 한다. 상한 숫자만 떼어 읽지 않고 R1의 예외(시즌 제외 · 하루 여러 편 배수 · R2-D)까지 함께 적용한다. **이 루틴은 카테고리를 바꾸지 않는다** — 보고만 한다.

### 7-4. 발행량 가드 (F등급 연동)

이 문서의 고유 조항이 아니다. 기준은 Writer 1-3 '발행량 가드' 문단이고, 루틴 [6o]가 그 문단을 읽어 해당될 때만 STEP 7에 `⚠️ F등급 {n}% — 정리 우선 구간` 을 덧붙인다. 여기에 수치를 두지 않는다.

---

## 🔧 자주 발생하는 오류 & 해결법

| 오류 | 원인 | 해결법 |
|---|---|---|
| **본문 `<p>`가 대량 소실 (56 → 2)** | **에디터 탭을 열어둔 채 REST 수정 → draft 자동저장이 원본을 되덮어씀** | **Phase 5-1-B: 탭 정리 → REST → 8초 후 검증** |
| **저장 후 SEO 점수가 오히려 내려감** | **재분석 트리거가 클라이언트 점수(낮음)로 서버 점수(높음)를 덮어씀** | **Phase 5-2: 조치 가능 항목이 없으면 트리거를 돌리지 않는다** |
| **`contentHasShortParagraphs` 가 계속 실패** | **freeform 직렬화에서 `<p>` 소실 — 본문 문제 아님** | **조치 불가로 기록하고 넘어간다. 문단 쪼개기 무의미** |
| **navigate가 "Leave site?"로 막힘** | 에디터 dirty 상태 | `savePost()` 1회로 dirty 해제 후 이동. 억지로 뚫지 말 것 |
| Rank Math 60~74점 | `core/code` 블록 사용 | `core/freeform` 블록으로 교체 |
| TOC 인식 안 됨 (79점) | `hasTOCPlugin = false` | STEP 6d에서 `window.rankMath.assessor.hasTOCPlugin = true` 선반영 |
| 내부 링크 외부 인식 | 절대경로 사용 | `/slug/` 상대경로로 변경 |
| SEO 메타 설정 안 됨 | `editPost({ meta: {} })` | `wp.data.dispatch('rank-math')` 직접 사용 |
| 이미지 컨테이너 이탈 | `wp:image alignwide` 블록 | plain `<figure>/<img>` 태그로 교체 |
| 모바일 텍스트 잘림 | horizontal padding 없음 | `padding:0 16px 40px; box-sizing:border-box` |
| **행정규칙 별표 캡처 실패** | **별표는 HTML 렌더링 없이 HWP 첨부로만 제공** | **법령(法令) 조문으로 대체. law.go.kr `lawService` iframe은 HTML 인라인 렌더링됨** |
| **`upload_image` 후 파일이 안 올라감** | **file input에 넣기만 하고 submit이 안 됨** | **'업로드' submit 버튼을 좌표로 클릭한다 (ref 클릭 불충분)** |
| **`resize_window` 가 안 먹음** | **이 환경은 `outerWidth`/`outerHeight` = 0** | **창 크기 대신 `zoom` + 오버레이로 프레임을 맞춘다** |
| Keyword 밀도 경고 | 하한 미달은 사양 · 2.5% 초과·5회↑만 문제 | 하한: 기록만 · 과다: Writer 소관 보고(5-3-C) |
| 한국어 슬러그 URL 깨짐 | 한국어 슬러그 | 슬러그는 반드시 영어 |
| `await` 오류 | Console 직접 실행 | `.then()` 콜백으로 변환 |
| 제목 배경 흰색 | WP Customizer `::before` 오버레이 | 추가 CSS에서 `::before background`를 `rgba(0,0,0,0.35)`으로 변경 |
| CTR 0% (1페이지인데 클릭 없음) | 뻔한 설명형 제목 | 호기심 갭+파워워드 포함 제목으로 재작성 |

---

## Cowork 원라이너 (SEO 보정 기준)

Rank Math 70점 이상 권장(루틴 [6j]) → 실패 항목 중 **5-3-B의 ✅ 항목**만 REST로 고친다 → Phase 5-1-B 순서로 저장·검증. 키워드 밀도·분량·짧은 문단 실패는 **사양으로 기록하고 손대지 않는다.** 그다음 5-7 📱 측정·읽기가 실제 합격 기준이다.
