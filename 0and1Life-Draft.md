# 📋 0and1Life Draft 지침 (Cowork 0and1life-wordpress-draft용)

## 이 문서의 용도

`0and1life-wordpress-draft` (Cowork 예정됨)이 **매 실행 STEP 0에서 1회 읽고**, SEO 점수 미달 시 보정 근거로 참조하는 지침입니다.

- **포함**: **Phase 5-0 지침서 무결성 검증·조항 자기보완**, Phase 5-1 저장 순서 규약, 5-2 재분석 트리거, 5-3 블록구조/820px 체크, 5-4 피드백, Phase 6 완료 처리, Phase 7 카테고리 배정, 오류표
- **제외**: Phase 1~4, 콘텐츠 작성 규칙 → ✏️ 0and1Life Writer 지침 참조
- **번호 안내**: 번호는 Writer 지침의 Phase 체계를 이어받은 것 — Phase 0~4는 Writer 담당이라 이 문서에 없음(의도된 결번, 오타 아님). ⚠️ Writer 지침의 'Phase 5-3(SEO 콘텐츠 품질 자가검수)'과 이 문서의 'Phase 5-3(블록 구조·820px 체크)'은 **서로 다른 문서의 별개 항목**임에 주의.

### 개정 이력
- **v2.2 (2026-12-02)** — Phase 5-4 관문 ①에 **캡처 경로 차단 시 대체 경로 3단계** 조항 신설(사용자 지시). 반려는 3단계 모두 실패했을 때만. 근거 #174 네이버 멤버십(약관 페이지 차단 → 보도자료 캡처로 대체).
- **v2.1 (2026-11-27)** — **네이버 모바일 포맷 전환 (Writer 2026-11-27 전면 개정과 짝).** 사용자 판정: #2846 기준금리 글이 "요즘 사람들이 들어와도 절대 안 읽을 길이·가독성". ① **Rank Math 점수 목표(81점) 폐지** — 점수는 기록만, 실패 항목은 기술 SEO만 조치(5-2·5-3·5-3-B·5-3-C·원라이너) ② `keywordDensity`·`keywordInSubheadings`·`keywordInImageAlt`·`lengthContent` 를 '사양 — 조치 안 함'으로 ③ 증빙 캡처 1장·필요한 줄만·한국어 캡션(`Captured` 금지)(5-4) ④ 5-7 모바일 측정에 반복·키워드·숫자·이미지 수·3줄 요약·오늘 할 일 측정 추가, 화면 상한 14→9 ⑤ 5-7-B 소급 보정 기준을 새 뼈대로 ⑥ 같은 날 추가 — 글자 규칙(Writer 2-4b: 17px·#333d4b·형광펜 2곳)과 궁금증 장치(진행 표시) · 예고 질문 줄 0개 · 막대 차트 · 소제목 테마색 측정 ⑦ 같은 날 추가 — 목차 위치 `tocPos` 측정·보정(5-3 체크리스트 `[ez-toc]`, 5-7 ②-b).
- **v2.0 (2026-10-20)** — **Phase 5-7 개정 + 5-7-B 기존 글 소급 보정 신설.** 글 #1268·#148 휴대폰 실측 결과 ① 사이트 추가 CSS의 `word-break:break-all !important`가 글의 `keep-all`을 덮어쓰고 있어 전 글이 단어 중간에서 끊기고 있었다(사용자 승인으로 CSS 교체) ② 5-7 ② 측정이 래퍼만 보고 있어 2개월간 놓쳤다 → 본문 요소 실제값 측정으로 교체 ③ 한 문장 문단·굵은 글씨 0개·라벨 구조가 가독성을 떨어뜨려 측정 항목(oneLiners·strongCount·colorCount·screens) 추가 ④ Draft가 이미지 루틴의 삽입물을 덮어쓴 사고(#148) 기록. 상세는 Writer 2-5 📱 참조.
- **v1.9 (2026-09-07)** — **균형 규칙 사본 폐지.** 7-1 표의 `주간 한도` 열과 7-3의 R1~R6 사본을 **삭제하고 `0and1Life-Writer.md` 1-3 R1~R6 직접 조회로 전환**했다. 근거: 2026-09-07 Draft 회차가 `📐 규정계산 3건 — 한도 2 초과`를 보고했는데, 사본에 Writer 1-3 R1의 **「Head Type=시즌 글은 R1 카운트에서 제외」 예외가 누락**돼 있어 오탐 가능성이 확인됐다(사본 생성 이후 Writer에 추가된 조항이 따라오지 않음). 같은 이유로 사본에 없던 **R4·R5·7-4 F등급 가드**도 스케줄 프롬프트 폴백에서 소실되고 있었다. **WP ID·slug 매핑은 이 문서의 고유 자산이므로 그대로 유지**한다. 조항 번호(7-1·7-3·7-4)는 보존했다.
- **v1.8 (2026-08-22)** — **Phase 7 카테고리 한도 재조정 + SSOT 명시.** 2026-08-22 네이버 서치어드바이저 실측(클릭 8회 -91.6% · 노출 5.6천 -73.7% · 노출 상위 5문서 중 4개가 6/20~7/4 작성분)에 근거해 📐 규정·계산 3→2, 💍 웨딩 1→2, 🤖 AI **0(동결)→1(조건부 해제)** 로 조정. 7-1 한도 열이 **Writer 지침 1-3 R1의 사본**임을 명시하고 상충 시 Writer가 이긴다는 우선순위를 못 박았다(7-1 표와 7-3 R1이 규정계산 2 vs 3으로 서로 어긋나 있던 내부 모순도 함께 해소). 7-3에 **R6 네이버 수요 하한** 보고 항목 신설.
- **v1.7 (2026-08-17)** — Phase 5-4 관문 ①에 **「⛔ 본문 삽입 금지 자료」(SEO 리서치 산출물)** 조항 신설. KoreaPlug-Draft v10.5와 동일 기준.
- **v1.6 (2026-08-16)** — **Phase 5-0 지침서 무결성 검증 및 조항 자기보완 규약 신설.** 같은 날 KoreaPlug 루틴이 지침서를 조회했을 때 **캐시된 구버전**이 반환돼, 실재하는 관문 조항을 "없다"고 오판하고 허위 상충을 보고한 사고가 근거다. 조항이 안 보이면 ①캐시버스터 재조회 ②브라우저 2차 확인 ③본문 자가검증을 거친 뒤에만 결번으로 확정하고, 결번이 확정되면 **루틴이 조항을 직접 작성해 이 문서에 써 넣고 배포를 계속 진행**한다. (KoreaPlug-Draft v10.4의 5-0과 동일 규약)
- **v1.5 (2026-08-09)** — Phase 5-4 관문 ①에 **앱전용 화면 판정** 조항 추가(사유 코드 `1급-앱전용`, 반려 전 웹 버전 대체 1회 확인)
- **v1.4 (2026-08-08)** — ⭐ 대폭 개정. ① **Phase 5-1 저장 순서 규약 신설**(자동저장 본문 훼손 사고 규명) ② Phase 5-2 재분석 트리거를 **조건부**로 강등(점수 하향 덮어쓰기 실측) ③ `contentHasShortParagraphs` 구조적 원인 규명 및 **무의미한 문단 쪼개기 금지** ④ **Phase 7 카테고리 배정 규칙 신설**(WP 매핑 실측 정정 + 균형 규칙) ⑤ 오류표 4행 추가
- v1.3 — 舊 Phase 4(배포 JS) 삭제에 따른 잔존 참조 수정. Track 행(S/L)은 Draft 루틴이 무시.

---

## Phase 5-0. 지침서 무결성 검증 및 조항 자기보완 규약 (v1.6 신설)

> **배경 (2026-08-16 실측, KoreaPlug 계열에서 발생)**: Draft 루틴이 STEP 0에서 GitHub 지침서를 조회했는데 **개정 이전 시점의 캐시된 구버전**이 반환됐다. 실제 `main` 에는 관문 조항이 들어 있었는데도 루틴은 "조항이 없다"고 판정해 인라인 폴백으로 관문을 판정하고 지침서-루틴 상충을 보고했다. 같은 URL에 캐시버스터를 붙여 브라우저에서 재조회하니 조항이 정상 존재했다.
> 즉 **"조항이 안 보인다"는 관측에는 서로 다른 두 원인**이 있다 — ⓐ 조회 경로가 낡은 사본을 준 것, ⓑ 조항이 실제로 없는 것. 두 지침서(0and1Life·KoreaPlug)가 같은 조회 방식을 쓰므로 이 규약을 양쪽에 동일하게 둔다.

### 5-0-A. 조회 무결성 3단 검증 (루틴 STEP 0이 수행)

조항이 안 보이면 **아래를 다 밟기 전에는 "없다"고 판정하지 않는다.**

1. **캐시버스터 재조회** — 같은 raw URL 뒤에 `?cb={epoch_ms}` 를 붙여 1회 더 받는다.
2. **브라우저 2차 확인** — 그래도 안 보이면 Claude in Chrome 에서 `fetch(rawURL + '?cb=' + Date.now())` 로 받는다. 샌드박스 fetch 도구와 브라우저는 캐시 계층이 다르다.
3. **본문 자가검증** — 아래를 실제 문자열로 확인하고 결과를 로그에 남긴다.
   - `⛔ 발행 차단 관문` 존재 여부
   - `Phase 5-1. 저장 순서 규약` / `Phase 5-3-B` / `Phase 7. 카테고리 배정` 존재 여부
   - 문서 문자 수와 최신 개정 이력 줄(`**v1.x (`)

세 단계 중 **어느 하나라도 조항을 찾으면 그것이 진짜 지침서**다. 캐시본으로 판정을 시작했더라도 되돌려 다시 판정한다. 이 경우는 **상충이 아니므로 상충으로 보고하지 않는다** — 조회 캐시 사고로 기록한다.

### 5-0-B. 조항 자기보완 (Self-Authoring) — 3단 검증 후에도 없을 때만

5-0-A를 전부 통과했는데도 조항이 없으면, 루틴은 **멈추지 않고 그 조항을 직접 작성해 넣은 뒤 draft를 계속 진행한다.**

1. **작성** — 근거는 이 순서로만 삼는다: ⓐ 루틴 프롬프트에 인라인으로 남아 있는 폴백 기준([4f]·[6j] 등) → ⓑ 같은 계열 지침서의 대응 조항(`KoreaPlug-Draft.md`) → ⓒ 최근 7일 반려 로그·실행 로그의 실측 사실. **셋 중 아무 근거도 없는 내용은 쓰지 않는다.**
2. **반영 위치** — `C:\Users\win\Documents\Claude\blog\0and1Life-Draft.md` 에 **직접 써 넣는다.** 조항 제목에 `(자동 신설 {YYYY-MM-DD}, 루틴 작성)` 을 반드시 표기한다.
3. **추가만 허용** — 기존 조항을 삭제하거나 번호를 바꾸지 않는다.
4. **커밋·푸시 금지** — git commit·push 는 사용자가 직접 한다.
5. **즉시 적용** — 신설 조항을 그 회차 판정 기준으로 바로 적용해 draft 를 계속한다. 조항이 없다는 이유로 배포를 중단하지 않는다.
6. **보고** — STEP 7 알림과 Notion 실행 로그에 `조항 자동 신설 {조항번호}` 표기 + **신설 조항 전문**을 남긴다.

### 5-0-C. 금지

- 3단 검증 없이 "조항 없음"으로 판정하는 것
- 근거 없이 조항 내용을 지어내는 것 (5-0-B 1의 ⓐⓑⓒ 밖의 창작)
- 기존 조항의 **삭제·번호 변경** — 자기보완은 **추가만** 허용한다
- 루틴이 git commit·push 를 수행하는 것
- 캐시 사고를 "지침서-루틴 상충"으로 보고하는 것

> ⚠️ **소급 적용 원칙과의 관계**: Phase 5-4의 소급 적용 원칙과 동일하게, 자동 신설된 조항도 **다음 회차부터 기존 글에 소급 점검**한다. 신설 사실만 로그에 남기고 방치하지 않는다.

---

## ⛔ Phase 5-1. 저장 순서 규약 (v1.4 신설 — 이 문서에서 가장 중요)

> **배경 (2026-08-08 실측)**: REST로 본문을 올린 뒤 에디터 탭을 열어둔 채 두면, **draft는 Gutenberg 자동저장이 리비전이 아니라 원본 글에 직접 기록**된다. 그 결과 에디터 메모리에 남아 있던 구버전이 REST 결과를 되덮어쓴다. 실측 피해: `<p>` 56개 → 2개, 18,353자 → 17,984자. 2026-08-07 리포트가 "savePost 직후 REST 덮어쓰기"로 진단했던 것의 진짜 원인이며, **탭 정리가 REST 복원보다 먼저**여야 한다.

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

## Phase 5-2. TOC 인식 강제 및 재분석 트리거 (v1.4 — 조건부로 강등)

### ⚠️ v1.4 변경: 재분석 트리거를 기본 동작에서 제외한다

> **배경 (2026-08-08 실측)**: 최초 `savePost()` 시 **서버(PHP)가 계산한 점수는 79점**이었는데, 이후 에디터에서 재분석 트리거를 돌리자 **클라이언트(JS) 점수 76점이 메타를 덮어썼다.** 클라이언트 분석은 `getEditedPostContent()` 를 쓰는데 이 값은 freeform 직렬화 과정에서 `<p>`가 소실된 상태라(59개 → 2개), 서버 분석보다 구조적으로 불리하다.

**규칙:**

- `hasTOCPlugin = true` 강제는 **Rank Math 설정 단계에서 미리** 넣는다(STEP 6d). 이것만으로 TOC 인식은 해결된다 — 2026-08-06·08-08 연속 확인.
- **(v2.1 — 2026-11-27) 재분석 트리거는 기본적으로 실행하지 않는다.** 점수 목표가 없어졌으므로(Writer 5-1) 서버 점수를 그대로 기록한다. 예외: 5-3-B의 ✅ 기술 항목(메타 설명·내부 링크 등)을 REST로 고친 뒤 그 반영을 확인할 때만 1회 돌린다.
- 트리거를 돌려도 점수만 내려가는 경우가 많다(아래 배경). 점수를 올리려고 돌리지 않는다.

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
- [ ] `[ez-toc]` 숏코드가 3줄 요약 바로 아래·첫 `p.o1-step` 위에 **한 번** 있다 (없으면 Easy TOC가 진행 표시와 첫 H2 사이에 목차를 끼운다 — 2026-11-27). 옛 `<!-- TABLE OF CONTENTS -->` 마커는 Easy TOC가 읽지 않으므로 `[ez-toc]`로 바꾼다

**🟢 820px 컨테이너 무결성**

- [ ] 모든 콘텐츠가 `max-width:820px; padding:0 16px 40px; box-sizing:border-box;` 래퍼 안에 위치하는가?
- [ ] HTML 내 이미지가 plain `<figure>/<img>` 태그로 삽입, `<!-- wp:image -->` 마커 없는가?
- [ ] freeform 블록 외부에 별도 Gutenberg 이미지 블록(`alignwide`) 없는가?
- [ ] 래퍼 div의 horizontal padding이 `0 16px` 이상인가?

**🟢 키워드 입력 (누락 금지)**

- [ ] Rank Math 포커스 키워드 필드에 Notion 기본 정보 표의 **Focus Keyword(메인) + Sub Keywords(블루오션 → 레드오션) 전부**를 쉼표로 연결해 입력했는가? **총 4~5개, 메인이 첫 번째** (Writer 1-1 — 2026-11-27 개정)
- [ ] Sub Keywords를 나눌 때 **쉼표와 ` / ` 둘 다** 구분자로 본다 — 2026-11-27 이전 초안은 ` / `로 적혀 있어 쉼표로만 나누면 한 덩어리로 들어갔다.
- [ ] 저장 후 검증: `wp.data.select('rank-math').getKeywords()` 결과의 쉼표 항목이 **4개 이상**인가? 3개 이하면 Notion `Sub Keywords`가 모자란 것 — STEP 7에 `⚠️ 키워드 세트 {n}개 — Writer 1-1 미달` 한 줄 보고(루틴이 키워드를 지어내지 않는다).

> 배경: 2026-07-09 점검에서 Draft 루틴이 Focus만 입력하고 Writer가 기록한 Sub Keywords를 버리는 문제 확인(Blog #52).

**🟢 최종 확인**

- [ ] Rank Math 점수 **기록만** — 목표 점수 없음(Writer 5-1, v2.1). 실패 항목 중 5-3-B의 ✅ 기술 항목만 조치
- [ ] 임시저장(Draft) 상태 확인
- [ ] 본문 무결성 재검증 (Phase 5-1-C)
- [ ] Notion 페이지 점수 업데이트

### 5-3-B. 점수 미달 시 — 조치 가능 여부 선판정 (v1.4 신설)

**(v2.1) 점수 미달이라는 개념은 없어졌다. 실패 항목 중 아래 ✅ 기술 항목만 조치하고, 나머지는 사양으로 기록한다.** 보정을 시작하기 전에 실패 항목이 조치 대상인지부터 가른다.

실패 항목은 에디터 콘솔에서 이렇게 뽑는다 (Rank Math 패널을 연 뒤 실행):

```javascript
const p = document.querySelector('.rank-math-sidebar-panel, .interface-complementary-area');
p.querySelectorAll('.rank-math-collapsible-title, .components-button[aria-expanded="false"]')
 .forEach(b => { try { b.click() } catch(e) {} });
await new Promise(r => setTimeout(r, 1500));
JSON.stringify([...p.querySelectorAll('[class*="seo-check-"]')]
  .filter(n => /test-fail/.test(n.className))
  .map(n => (n.className.match(/seo-check-([A-Za-z]+)/) || [])[1]));
```

| 실패 항목 | 판정 | 조치 |
|---|---|---|
| `keywordInPermalink` | ⛔ **구조적 — 조치 불가** | 슬러그 영문 정책. **변경 금지.** 로그에 '사양'으로 기록 |
| `hasContentAI` | ⛔ **PRO 전용 — 조치 불가** | 로그에만 기록 |
| `contentHasShortParagraphs` | ⛔ **구조적 — 조치 불가 (v1.4 규명)** | 아래 참조 |
| `keywordIn10Percent` | ✅ 조치 가능 | 공감 한마디(Writer 2-3 ②)에 Focus Keyword가 자연스럽게 1회 있는지 확인. 없을 때만 그 문장을 다듬는다(문장 앞에 키워드를 붙이지 않는다) |
| `keywordInSubheadings` | ⛔ **사양 — 조치 안 함 (v2.1)** | Writer 2-5: 키워드는 H2 중 많아야 1곳. H2에 키워드를 끼워 넣지 않는다 |
| `keywordInImageAlt` | ⛔ **사양 — 조치 안 함 (v2.1)** | alt는 장면 설명(Writer 2-5). 키워드를 위해 alt를 고치지 않는다 |
| `keywordInMetaDescription` | ✅ 조치 가능 | 메타 설명 150자 이내 + Focus Keyword |
| `linksHasInternal` | ✅ 조치 가능 | `/slug/` 상대경로 내부링크 1개 이상 |
| `lengthContent` | ⛔ **사양 — 조치 불가 (2026-10-16 · v2.1 재확인)** | Writer 2-5가 분량을 **공백 제외 1,200~2,500자**로 정했다(사용자 판정 2026-11-27: "요즘 사람들은 절대 안 읽을 길이"). 이 항목이 실패해도 **본문을 늘리지 않는다** — 로그에 '사양(분량 상한)'으로 기록 |
| `keywordDensity` | ⛔ **사양 — 조치 불가 (v2.1)** | 5-3-C 참조 |

> ### ⛔ `contentHasShortParagraphs` — 문단을 쪼개도 해소되지 않는다 (2026-08-08 규명)
>
> **실측**: 저장본 raw는 `<p>` 56개·최장 문단 **40어절**로 완전히 정상인데도 이 항목이 실패한다. 원인을 추적하니, Rank Math가 분석하는 대상은 저장본이 아니라 `wp.data.select('core/editor').getEditedPostContent()` 이고, **이 값은 freeform 블록 직렬화 과정에서 `<p>` 태그가 59개 → 2개로 소실된 상태**였다. 즉 Rank Math는 본문 전체를 몇 개의 통짜 덩어리로 보고 있다.
>
> **따라서 본문 문단을 아무리 잘게 쪼개도 이 항목은 통과하지 않는다.** 2026-08-07에 시도한 `<p>` 태그 복원, 2026-08-08에 시도한 FAQ `ld+json` 축약(223어절 → 47어절) 모두 이 항목을 해소하지 못했다.
>
> **규칙**: 이 항목이 실패로 뜨면 **보정을 시도하지 말고** 로그에 "freeform 직렬화 구조적 한계 — 조치 불가"로 기록하고 넘어간다. 서버측 저장 점수에서는 이 항목이 통과하므로(저장본에 `<p>` 56개가 있으므로), **재분석 트리거를 돌리지 않는 것이 점수상 유리하다**(Phase 5-2 참조).

**조치 가능 항목이 하나도 없으면 보정을 생략하고 서버 점수를 그대로 기록한다.**

### 5-3-C. `keywordDensity` — 사양, 조치 안 함 (v2.1 개정 2026-11-27 · 최초 자동 신설 2026-09-08)

Writer 2-5가 포커스 키워드를 **본문 2~4회, 밀도 목표 없음**으로 정했다(네이버는 과도한 키워드 반복을 어뷰징 신호로 본다). 그래서 Rank Math의 밀도 하한 실패는 **정상**이다.

| 실패 항목 | 판정 | 조치 |
|---|---|---|
| `keywordDensity` 하한 미달 | ⛔ 사양 | 기록만. 키워드를 더 넣지 않는다 |
| `keywordDensity` 상한 초과(2.5%↑) 또는 5-7 `kwCount` 5회↑ | 🟡 Writer 소관 | 보정하지 않고 STEP 7에 `⚠️ 키워드 과다 {n}회 — Writer 2-5` 한 줄 보고 |

> 舊 판정(2026-09-08, #104 밀도 0.37%를 'Writer 하한 1.0% 미달'로 보고)은 폐지됐다 — 그 하한이 #2846의 키워드 7회 반복을 만든 원인 중 하나였다.

---

## Phase 5-4. 피드백 체크리스트

- [ ] (공감 검증) 한국 직장인/부업러가 처음 3초에 "나 이거 해당되는데" 반응이 나오는가? → Yes여야 함.
- [ ] (지식 검증) 직접 써보거나 검증된 정보만 담겼는가? → Yes여야 함.
- [ ] (제목 검증) 제목만 보고 답이 금방 보이지 않고 "어떻게?", "진짜?" 궁금한가? → Yes여야 함.
- [ ] (슬러그 검증) 슬러그가 영어로만 작성되었는가? → Yes여야 함.
- [ ] (실용성) 바로 따라할 수 있는 구체적 팁이 3개 이상 있는가? → Yes여야 함.

### ⛔ 발행 차단 관문 (Draft 루틴 STEP [4f]이 이 항목으로 판정)

- [ ] **① 원본자료** — 1급 원본 자료(직접 조작한 화면 캡처·실측 수치) 최소 1개. 계산표·공식 수치 재정리만으로는 불통과

> ⛔ **(v1.7 신설 2026-08-17) 본문 삽입 금지 자료 — SEO 리서치 산출물**
> **필자의 키워드 리서치 과정은 독자가 볼 이유가 없다.** 아래는 주제 선정·수요 검증에는 계속 쓰되, **완성 글 본문에는 표·캡처·문장 어떤 형태로도 넣지 않는다.**
> - 구글 **자동완성** 제안 목록·순위·개수 (캡처 및 실측표 모두)
> - SERP 순위, 경쟁글 개수, 검색량·난이도 지표
> - 키워드 툴 화면, Search Console·GA 화면
> - "구글에 무엇을 치는지" 를 소재로 삼은 섹션·H2 전반
>
> **판정 질문 한 줄: "독자가 이 캡처를 보고 행동을 바꾸는가?"** 아니오면 넣지 않는다. 잘 찍은 자동완성 캡처도 반려 대상이다.
> **대신 넣는 것**: 정부·공공기관 조회 결과, 요금·운영시간 안내, 공식 지원 목록, 법령 조문, 신청 서식·예약 화면.
> 배경: 자매 블로그 KoreaPlug 2026-08-16 회차에서 자동완성 캡처를 관문 ① 근거로 두 글에 넣었다가 사용자 검토에서 반려됐다(KoreaPlug-Draft v10.5와 동일 조항). 이 블로그 지침에는 해당 인정 문구가 원래 없었으나, 같은 실수를 막기 위해 금지를 명시한다.

> ⛔ **(v1.5 신설 2026-08-09) 앱전용 화면은 이 루틴의 범위 밖이다.**
> 이 루틴은 **브라우저만 조작**한다. 모바일 앱 안에서만 보이는 화면은 로그인 여부와 무관하게 캡처할 수 없다.
> **판정 질문 한 줄: "이 자료가 웹 브라우저에서 보이는가?"** 아니오면 자체 조달을 시도하지 말고 즉시 반려 처리한다.
> - 실측: **#80 그늘로 앱**(2026-08-09) — 조달 계획이 앱 내부 화면 캡처라 자체 해소 불가로 반려. 시도 자체가 낭비였다
> - **다만 반려 전에 반드시 1회 확인할 것**: 같은 서비스의 **웹 버전·공식 소개 페이지**가 있으면 그쪽 화면으로 대체 가능한지 본다. 대체되면 `루틴가능`으로 전환해 [4g]로 진행한다 (Writer 가이드 1-3 '대안 경로' 조항)
> - 반려 시 사유 코드는 `1급-앱전용`으로 적어 사용자 조달 대기임을 명확히 한다

> 🔁 **(2026-12-02 신설, 사용자 지시) 캡처 경로가 막히면 반려하지 말고 대체 경로부터 찾는다.**
> 계획한 1급 자료 화면이 브라우저에서 열리지 않거나(안전 제한·차단·렌더러 정지·로그인 요구) 캡처가 불가능하면, **반려하기 전에 아래 순서로 대체 캡처를 시도한다.** 글을 쓰지 않고 멈추는 것이 가장 나쁜 결과다.
> 1. **같은 주장, 다른 공식 페이지** — 같은 사실을 담은 열리는 공식 페이지(해당 기업·기관 보도자료·공지, 공공기관, 법령정보센터)
> 2. **글의 다른 핵심 주장** — 제목·3줄 요약에 나오는 다른 사실(가격·날짜·대상 조건)의 공식 페이지
> 3. **직접 실측** — 로그인 없는 공식 계산기·조회 화면에 값을 넣어 나온 결과 화면
> - 각 단계는 1회씩만 시도한다. 하나라도 성공하면 관문 ① 통과로 보고 STEP 5~6을 계속한다. 원래 계획한 화면이 빠졌다는 사실은 STEP 7과 반려 로그(상태 `해결(대체 경로)`)에 남긴다
> - 1~3이 모두 실패했을 때만 반려한다. 반려 로그 '어떻게' 칸에 시도한 대체 경로 3개와 각각 실패한 이유를 적는다
> - 실측: #174 네이버 멤버십(2026-12-02) — 약관 페이지(nid.naver.com)가 브라우저 안전 제한으로 막혔지만, 같은 회사 보도자료(navercorp.com)의 '구독료 동일' 문장 캡처(WP 미디어 2966)로 대체해 draft 2963 업로드
- [ ] **② 가짜경험** — 하지 않은 일의 1인칭 서술 0건. ⚠️ **도입 첫 문단을 특히 주의해 읽는다.** 주어가 생략된 완료형("~끊었습니다. ~요청했더니")은 필자의 실경험으로 읽힌다. Writer 메모에 "0건"이라 적혀 있어도 본문을 직접 읽고 판정한다
- [ ] **③ 이미지출처** — 모든 `<img>`가 자체 업로드(0and1life.com) 또는 images.unsplash.com 또는 `[FEATURED_IMAGE_URL]` 플레이스홀더. 타 사이트 핫링크(gstatic·pstatic 등) 0건

**화자 프로필 (2026-08-05 사용자 확정 — ② 판정 기준)**
미혼 · 2026-11-01 결혼 예정 · 예식장 계약 완료 · 스드메 상담 3곳 · **상견례 미완료** · **신혼집 입주 전** · **자녀 없음(육아휴직 경험 없음)** · 직장 10년차 이상 · AI는 Claude(Max 구독)·Gemini(Pro 구독)·ChatGPT·퍼플렉시티 실사용, 그 외는 짧은 테스트 수준.

**1급 자료 캡처 대상 선정 (3회 검증 완료)**
- ✅ **법령(法令) 조문은 캡처 가능** — `https://www.law.go.kr/법령/{법률명}/제{n}조` 는 `lawService` iframe 안에 HTML로 인라인 렌더링된다. 8/4 근로기준법 시행령 제6조 · 8/6 방문판매법 제32조 · 8/8 민법 제623조 **3회 검증**. **1순위 경로.**
- ⛔ **행정규칙의 별표는 캡처 불가** — HTML 렌더링 없이 첨부파일(HWP)로만 제공된다. 조달 계획에 지정하지 않는다.
- ⛔ kca.go.kr·consumer.go.kr 의 기준 조문 페이지는 존재하지 않거나 목록으로 리다이렉트된다.

**캡처 표준 우회로 (8/4·8/5·8/6·8/8 4회 검증)**
대상 블록을 복제해 `position:fixed;inset:0;background:#fff` 오버레이로 뷰포트를 채운 뒤 전체 스크린샷.
- law.go.kr처럼 **iframe 안에 내용이 있으면 iframe 자체를 `position:fixed;inset:0;width:100vw;height:100vh`로 만들고 오버레이는 iframe 문서 안에 삽입**한다 (사이트 CSS를 그대로 살리기 위함).
- 콘텐츠가 뷰포트보다 짧아 여백이 크면 래퍼에 `zoom` 을 걸고 폭을 `(뷰포트폭 - 패딩)/zoom` 으로 맞춘다. zoom 값은 1.4부터 0.05씩 올리며 높이가 목표를 넘지 않는 최대값을 고른다.
- ⚠️ `resize_window` 는 이 환경에서 뷰포트에 반영되지 않는다(`outerWidth`/`outerHeight` = 0). 창 크기로 프레임을 맞추려 하지 말 것.
- 전체 화면·전체 페이지 캡처 금지. 결과·조문 영역만 잘라 찍는다. 스크롤바·커서·드래그 핸들·쿠키 배너·팝업 잔재·깨진 아이콘이 보이면 재캡처하고, 오버레이 구성 시 `ul, img, a.lsLink, button` 노드를 먼저 제거한다.
- **업로드**: 샌드박스에 스크린샷 파일이 없으므로 `upload_image` 로 `/wp-admin/media-new.php?browser-uploader=1` 의 `#async-upload` 에 넣고 **'업로드' submit 버튼을 좌표로 클릭**한다(ref 클릭만으로는 전송되지 않는 사례 확인). 이후 `GET /wp-json/wp/v2/media?per_page=2` 로 id·source_url 확인.
- 파일명 `evidence-{SLUG}-{n}` 과 `class="evidence-capture"` 를 반드시 지킨다 — Image 루틴이 증빙과 생성 이미지를 구분하는 근거다. webp 변환이 불가능한 경로에서는 .jpg 도 허용하되 그 사실을 로그에 남긴다.

**삽입 마크업 표준 (v2.1 — 2026-11-27)**
- 글당 **1장**. 결과·조문 영역 중 **판단에 필요한 줄만** 잘라 찍는다 — 390px 화면에서 표시 높이 약 380px(화면 절반) 이하. 공시표처럼 줄이 많은 화면은 해당 행 2~3줄만.
- figcaption은 **한국어 한 줄**: `{기관} {자료명} · {YYYY-MM-DD} 확인`. 영어 `Captured` 금지(#2846 사용자 지적 — 2곳). 캡처의 핵심 숫자는 본문 문장에 글자로 한 번 있어야 한다.
- alt는 **캡처에 보이는 내용을 설명하는 문장**(키워드 강제 없음).
```html
<figure class="evidence-capture" style="margin:22px 0; border:1px solid #e2e8f0; border-radius:12px; padding:8px; background:#fafafa;"><img style="width:100%;display:block;height:auto;border-radius:8px;" src="{URL}" alt="{캡처 내용 설명}" /><figcaption style="font-size:13px; color:#64748b; margin-top:6px;">{기관} {자료명} · {YYYY-MM-DD} 확인</figcaption></figure>
```

> ⚠️ **소급 적용 원칙 (2026-08-05 사건의 교훈)**: 새 관문을 만들면 **기존 글에도 반드시 소급 적용**한다. `Fabricated Experience Gate`를 신규 글에만 걸어둔 탓에 기존 58편이 방치됐고, 이것이 구글 색인 거부 13편의 유력한 원인으로 지목됐다.

---


## Phase 5-7. 📱 모바일 화면 점검 (2026-10-16 신설 — 사용자 지시 · 2026-10-20 개정 · v2.1 2026-11-27 네이버 모바일 포맷)

> 독자는 휴대폰으로 읽는다. Draft는 올린 글을 **휴대폰 화면(폭 390px)으로 띄워 처음부터 끝까지 직접 읽어 보고**, 가독성이 좋은지 느낀 뒤에만 Draft일을 기록한다. 데스크톱 화면이나 HTML 소스만 보고 통과시키지 않는다.
> 기준은 Writer 지침 2-3 뼈대와 2-5다(공백 제외 1,200~2,500자 · **9화면 이내** · 결론 한 번 · 키워드 2~4회 · 표 2개·이미지 2장 이하 · H2 4~5 · FAQ 3). 읽을 때 가장 먼저 보는 것은 **같은 말을 두 번 하는가**다.

> ⚠️ **2026-10-20 사고 기록 — 사이트 CSS가 글의 `keep-all`을 덮어쓰고 있었다.** 글 #1268 실측에서, 래퍼의 `word-break:keep-all`은 정상인데 그 안의 `<p>`·`<h1>`·`<td>`·`<strong>`은 전부 `break-all`로 계산됐다. 원인은 WP **외모 > 사용자 정의하기 > 추가 CSS**의 `@media (max-width:768px) .entry-content p, li, h1, h2, span, a, strong { word-break: break-all !important }` 와 `.entry-content table td, th { word-break: break-all }`. 이 두 규칙을 사용자 승인으로 `word-break: keep-all` + `overflow-wrap: anywhere`로 교체해 발행했다(2026-10-20, 전 글 즉시 적용). **종전 ② 측정은 래퍼만 보고 있어서 이 사고를 2개월간 놓쳤다** — 그래서 ②의 `keepAll` 측정 대상을 아래처럼 **본문 `<p>`·`<td>`·`<strong>` 실제 계산값**으로 바꿨다. 사이트 CSS를 다시 `break-all`로 되돌리지 않는다.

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
// ②-b (v2.1) 네이버 모바일 포맷 측정 — ②와 같은 프레임에서. KW = Notion 기본 정보 표의 Focus Keyword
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
| 한 문장 문단 연속 `oneLinerRun` (v2.1) | 2 이하 | 🟡 3개 이상 이어지면 2~3개씩 `<p>` 하나로 합친다(문장은 바꾸지 않는다) |
| 굵은 글씨 `strongCount` | 4~10 | 🟡 기록(`Writer 소관`) — 0개면 핵심이 안 보이고, 10개를 넘으면 전부 같은 무게다 |
| 색 강조 `colorCount` | (v2.1) 판정하지 않는다 — 강조 글자에 진한 색(#191f28)이 기본으로 들어가 이 값은 의미가 없다. 형광펜 `marks`로 본다 | — |
| 화면 수 `screens` (v2.1) | **9 이하** | 🟡 10~12 기록(`Writer 소관 — 분량`) · **12 초과면 🔴 Draft일 기록 보류** |
| 본문 글자 `chars` (v2.1) | 1,200~2,500 | 🟡 기록(`Writer 소관`) · 3,000 초과면 🔴 |
| 3줄 요약 `hasSummary` · 오늘 할 일 `hasTodo` (v2.1) | true · 3 | 🔴 없으면 `Writer 소관 — 뼈대(2-3) 누락`으로 보류 |
| 글자 `pFont2` (v2.1) | `17px` · `rgb(51, 61, 75)` | 🟡 래퍼 style이 Writer 2-3 템플릿과 같은지 확인해 맞춘다(구조 보정). 테마 CSS가 덮으면 `🚨 사이트 CSS` 로 알린다 |
| 목차 위치 `tocPos` (2026-11-27) | `ok` (3줄 요약 바로 아래 · 첫 진행 표시 위) | 🟡 `wrong`·`none`이면 raw에서 `[ez-toc]`를 지우고 첫 `<p class="o1-step"` 바로 앞에 `[ez-toc]` 한 줄을 넣는다(구조 보정 — 진행 표시와 H2 사이에 목차가 끼면 '궁금증 1 / 3'이 목차 제목처럼 보인다, 사용자 지적) |
| 진행 표시 `steps` · 예고 질문 줄 `nexts` (v2.1) | 본문 H2 수(보통 3) · **0** | 🟡 `nexts`가 있으면 그 `<p class="o1-next">`를 뺀다(구조 보정 — 소제목과 같은 말, 2026-11-27 사용자 반려). `steps` 불일치는 기록 |
| 차트 `charts` · 표 `tables` (v2.1) | 수치 비교 글이면 차트 1 · 표는 0~1 | 🟡 3열 숫자 비교표가 있으면 기록(`Writer 소관 — 막대 차트로`) |
| 소제목 색 `h2Color` (v2.1) | 테마색(검정 아님) | 🟡 H2 style의 `color`를 테마색으로 맞춘다(구조 보정) |
| 형광펜 `marks` (v2.1) | 2 | 🟡 기록(`Writer 소관`) |
| H2 두 줄 `h2TwoLine` · 세로줄 색 `h2Border` (v2.1) | 0 · 테마색 | 🟡 두 줄이면 기록(`Writer 소관 — 제목 줄이기`). 세로줄이 빨강(테마 기본)이면 H2 style에 `border-left`를 넣는다(구조 보정) |
| 키워드 `kwCount` (v2.1) | 2~4 | 🟡 5회 이상이면 `Writer 소관 — 키워드 과다` 기록(5-3-C) |
| 숫자 표현 `numCount` (v2.1) | 30 이하 | 🟡 기록(`Writer 소관 — 숫자 과다`) |
| 표 `tables` · 본문 이미지 `bodyImgs` · 영상 `videos` (v2.1) | ≤2 · ≤2 · ≤1 | 🟡 초과분 중 **표와 같은 내용을 그린 그림·영상**은 Draft가 본문에서 뺀다(미디어 라이브러리는 그대로). 그 외는 기록 |
| 증빙 `evidence` · `captured` · `dupCaptions` (v2.1) | ≤1 · 0 · 0 | 🟡 `Captured` → `확인` 한국어 캡션으로, 중복 캡션은 하나 삭제(구조 보정) |
| H2 수 `h2Count` / FAQ 수 `faqCount` | 4~5 / 3 | 🟡 기록(`Writer 소관`) |
| 첫 화면 답 `firstAnswerTop` · `firstStrong` | 844 미만 · true | 🟡 기록(`Writer 소관`) |
| 증빙 판독 `evidence.shrink` | 2.5 이하 | 🟡 [4f] 📱 규격으로 재캡처, 불가하면 figcaption에 핵심 숫자 글자로 |
| 본문 글자 `pFont` | 17px (v2.1 — 종전 15px 이상) | 🟡 위 `pFont2` 행과 같이 처리 |
| 읽기 소감 | 막힘 없이 끝까지 읽힘 | 걸린 곳을 화면 번호와 함께 기록 |

- Draft가 고치는 것은 **구조뿐**이다 — 문단 나누기·합치기(문장 불변) · 래퍼 style · 표 래퍼·nowrap · figcaption 숫자. 문장·숫자·표 구성·분량은 Writer 소관이라 기록만 한다. **내용을 덧붙이지 않는다.**
- 🔴 가 남으면 Draft일을 기록하지 않는다. 🟡 는 고치거나 기록하고 진행한다. 구조를 고쳤으면 ②를 다시 돌려 확인한다.
- 기록(완료 알림 + Notion 기본 정보 표 `📱 모바일 점검` 행): `📱 390px: 화면 n · 글자 n · 키워드 n · 숫자 n · 표/이미지 n/n · 가로넘침 0 · keepAll OK/NG · 3줄요약 Y/N · 할일 n · 소감 한 줄`

### 5-7-B. 기존 발행 글 소급 보정 (2026-10-20 신설 — 5-4 소급 적용 원칙)

모바일 규칙은 2026-10-16 이후 글에만 적용돼 왔다. 그 전 글 100여 편은 #1268처럼 21화면·9 H2·3열 표 상태다. Draft 루틴은 **매 회차 신규 draft를 끝낸 뒤 발행 글 1편**을 골라 아래를 한다(신규가 없는 날도 한다).

1. 대상: `GET /wp-json/wp/v2/posts?status=publish&before=2026-10-16T00:00:00&orderby=date&order=desc&per_page=20` 에서 아직 `📱 소급 점검` 기록이 없는 글 중 **최근 발행순** 1편.
2. 5-7 ①~④를 그대로 돌리고 읽는다.
3. **구조 보정은 Draft가 바로 한다**(5-1 저장 순서 준수): 래퍼 `keep-all` 추가 · 히어로를 2-3b 그리드로 교체(기존 히어로 이미지 그대로) · 4줄 넘는 문단 분할 · 숫자 셀 nowrap · 스니펫 라벨 한국어화(`Core Fact→한 줄 답`, `Primary Insight→왜`, `Actionable Tip→오늘 할 일`) · 증빙 figcaption 숫자 · `wp-image-{ID}` 누락 보완.
4. **내용 축약(분량·H2·FAQ 수·표 재구성·새 뼈대로 다시 쓰기)은 하지 않는다** (v2.1: 새 포맷으로의 재작성도 Writer 소관이다) — `Writer 소관` 으로 STEP 7과 Notion 반려/백로그에 `📱 소급: #{번호} {슬러그} — 화면 n · H2 n · 표 열 n · 요청: 축약` 한 줄을 남긴다. 사용자가 "다시 써"라고 지시한 글만 Writer가 재작성한다.
5. 보정 후 Rank Math 점수를 재확인해 **떨어지면 되돌린다**(5-3-B). 슬러그·제목·메타·내부 링크·제휴 박스는 건드리지 않는다.
6. STEP 7 알림에 `📱 소급 보정: #{번호} {슬러그} 화면 a→b · 보정 k건 · SEO x→y` 한 줄.

---

## Phase 6. 완료 후 처리

**6-1. Notion 업데이트**

- 상태: `배포완료 (Draft)`
- WordPress Post ID, Rank Math 점수 기록
- [0] 또는 [1] 블로그 글 현황표 Draft일 기입
- ⚠️ Draft일은 **STEP 6 전 과정이 성공했을 때만** 기록한다. GP 미반영·Rank Math 실패·Chrome 로그인 실패 시 공란 유지(다음 실행에서 재시도)

**6-2. 공개 전환 조건 (사용자 직접 확인 후 실행)**

- [ ] 내용 검토 완료
- [ ] 대표 이미지(Featured Image) 설정
- [ ] 카테고리/태그 확인
- [ ] WordPress "발행(Publish)" 클릭

> ⚠️ AI는 절대로 공개(Publish)·예약발행(future)을 직접 실행하지 않는다.

---

## Phase 7. 카테고리 배정 (v1.4 신설)

### 7-1. WP 카테고리 매핑 (2026-08-08 REST 실측 정정)

> ⚠️ **v1.3까지의 매핑표는 실제와 어긋나 있었다.** AI 계열을 18번으로 배정하도록 돼 있었으나, 실제 AI 글 15건은 전부 **26번**에 있고 18번에는 4건뿐이다.

> ⭐ **(v1.9 개정 2026-09-07) 이 표에는 주간 한도를 두지 않는다.** v1.8까지 있던 `주간 한도` 열은 `0and1Life-Writer.md` 1-3 R1의 사본이었는데, Writer에 뒤늦게 추가된 예외 조항(시즌 제외 등)이 따라오지 않아 오탐을 만들었다. **한도·균형 판정은 7-3의 지시대로 Writer 1-3 R1~R6을 직접 조회해서 한다.**
> **이 표의 고유 자산은 `Notion 서브카테고리 → WP ID → slug` 매핑뿐이다.** 이것만 이 문서가 소유한다.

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

### 7-3. 편중 방지 규칙 — Writer 직접 조회 (v1.9 전환)

⛔ **여기에 R1~R6을 옮겨 적지 않는다.** v1.8까지 두었던 사본은 삭제했다.

**판정 절차 (Draft 루틴 [6o]가 수행)**

1. `https://raw.githubusercontent.com/leejc0404/blog/main/0and1Life-Writer.md?cb={epoch_ms}` 를 조회한다. (`?cb=` 필수 — 5-0-A와 같은 캐시 사고를 막는다)
2. `**카테고리 균형 규칙 (R1~R6)**` 이후 코드블록 **전문**을 읽는다.
3. **상한 숫자만 떼어 읽지 않는다.** R1에 딸린 예외 조항을 반드시 함께 적용한다:
   - `Head Type=시즌` 글은 R1 카운트에서 **제외**한다 (이슈·제도는 제외 대상 아님)
   - 하루 여러 편이면 상한 배수 조항(R1 하위 항목)을 함께 읽는다 (AI는 배수 제외)
   - R2-D: 같은 날 쓴 글끼리는 카테고리·클러스터가 달라야 한다
   > 이 세 줄은 **판정 항목이 아니라 "무엇을 놓치기 쉬운지"에 대한 안내**다. 실제 값과 조항 전문은 항상 Writer에서 읽는다.
4. 판정 결과를 STEP 7에 **보고만** 한다. **이 루틴은 카테고리를 바꾸지 않는다** — 배정은 Writer 루틴의 책임이다. 조용히 넘어가지 말 것.

**조회 실패 시 (폴백)**

- 저장소 루트 1회 → Claude in Chrome 1회 재시도
- 그래도 실패하면 **낡은 사본으로 판정하지 말고 판정을 생략**하고, STEP 7에 `⚠️ 카테고리 균형 판정 불가 — Writer 지침 접근 실패` 를 명시한다.
- ⛔ 기억에 남은 수치나 다른 문서의 사본으로 대신 판정하지 않는다. **불완전한 판정이 판정 없음보다 나쁘다** — 2026-09-07 오탐이 그 사례다.

> ⚠️ **7-4 발행량 가드(F등급)는 이 문서의 고유 조항이 아니다.** Writer 1-3 '발행량 가드'와 같은 기준이며, 수치가 어긋나면 Writer가 이긴다.

> 📌 **아래 두 문단은 규칙이 아니라 2026-08-08 시점의 기록이다.** 안에 적힌 한도 수치(예: '한도 3')는 이후 v1.8에서 바뀌었으므로 **판정에 쓰지 않는다.** 현재 값은 항상 Writer 1-3 R1에서 읽는다.

> **배경 (2026-08-08 분석)**: 2026-08-03~08 사이 절약 카테고리가 5건 연속 발행됐다. 원인은 절약 선호가 아니라 **다른 카테고리가 동시에 닫혀 있었기 때문**이다 — 대기업은 '직장 종속성 주 1건' 한도로 4회 연속 제외, 웨딩은 색인 거부에 따른 회피 기조로 6회 연속 제외, AI는 영구 동결, 재테크는 시즌·한도. 한 카테고리에 상한만 추가하면 루틴이 정지하므로, **공급원을 먼저 열고(생활 규정·계약 계산 한도 3, 웨딩 회피 해제) 상대 규칙으로 균형**을 잡는다.
> ⚠️ **(2026-08-08 재개정)** 초안에서는 30번을 '판정형'과 '비교형' 둘로 쪼개 `🔍 생활 비용 비교`(WP 31)를 신설했으나 **철회했다.** 카테고리는 넓은 숏테일 버킷이어야 하는데 글 소재 수준으로 좁게 잘랐다는 사용자 지적이 맞다. 비용 비교 소재는 **30번 하나로 흡수**하고 주간 한도를 3으로 올렸다. WP 31 카테고리와 메뉴 항목은 삭제했다.

### 7-4. 발행량 가드 (F등급 연동)

주간 GSC 리포트의 **F등급 실제 글 비율**(색인 거부된 본문 글 ÷ 색인된 페이지)이 30%를 넘는 구간에서는 신규 발행보다 기존 글 정리가 우선이다.

- 30% 초과 **2주 연속** → Draft 루틴 STEP 7 완료 알림에 `⚠️ F등급 {n}% — 정리 우선 구간` 을 명시한다
- 30% 초과 **3주 연속** → 일일 1편 발행을 **주 3편으로 축소**하는 안을 사용자에게 제시한다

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
| **행정규칙 별표 캡처 실패** | **별표는 HTML 렌더링 없이 HWP 첨부로만 제공** | **법령 조문으로 대체. law.go.kr `lawService` iframe은 HTML 인라인 렌더링됨 (3회 검증)** |
| **`upload_image` 후 파일이 안 올라감** | **file input에 넣기만 하고 submit이 안 됨** | **'업로드' submit 버튼을 좌표로 클릭한다 (ref 클릭 불충분)** |
| **`resize_window` 가 안 먹음** | **이 환경은 `outerWidth`/`outerHeight` = 0** | **창 크기 대신 `zoom` + 오버레이로 프레임을 맞춘다** |
| Keyword 밀도 경고 | (v2.1) 하한 미달은 사양 · 2.5% 초과·5회↑만 문제 | 하한: 기록만 · 과다: Writer 소관 보고(5-3-C) |
| 한국어 슬러그 URL 깨짐 | 한국어 슬러그 | 슬러그는 반드시 영어 |
| `await` 오류 | Console 직접 실행 | `.then()` 콜백으로 변환 |
| 제목 배경 흰색 | WP Customizer `::before` 오버레이 | 추가 CSS에서 `::before background`를 `rgba(0,0,0,0.35)`으로 변경 |
| CTR 0% (1페이지인데 클릭 없음) | 뻔한 설명형 제목 | 호기심 갭+파워워드 포함 제목으로 재작성 |
| TOC 프론트엔드 미표시 | rank-math/toc-block 렌더링 실패 | `core/html` 블록으로 수동 목차 삽입 |
| **행정규칙 별표 캡처 실패** | **별표는 HTML 렌더링 없이 HWP 첨부로만 제공** | **법령(法令) 조문으로 대체. law.go.kr `lawService` iframe은 HTML 인라인 렌더링됨 (8/4·8/6·8/8 3회 검증)** |

---

## Cowork 원라이너 (SEO 보정 기준 — v2.1)

점수 목표 없음(Writer 5-1). Rank Math 점수는 기록만 한다 → 실패 항목 중 **5-3-B의 ✅ 기술 항목**(메타 설명·내부 링크·공감 한마디의 키워드)만 REST로 고친다 → Phase 5-1-B 순서로 저장·검증. 키워드·분량·짧은 문단·H2/alt 키워드 실패는 **사양으로 기록하고 손대지 않는다.** 그다음 5-7 📱 측정·읽기가 실제 합격 기준이다.
