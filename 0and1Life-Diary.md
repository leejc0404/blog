# 0and1Life-Diary — 예비아빠 일기 지침 (일요일 · 2026-12-27 사용자 지시로 토요일에서 변경)

**일요일** 작성 루틴(Writer)이 이슈 글 대신 전날(토요일)에 끝난 주의 **예비아빠 일기**를 정리해 쓰고, 같은 날 뒤이어 도는 업로드 루틴(Draft)이 비공개로 올린 뒤 이미지 루틴(Image)이 삽화를 넣는다. 별도 루틴은 만들지 않는다. 화·금 질문은 사용자가 duet 에서 하며, 그 답은 아래 메모에 옮겨진 것만 쓴다. 일기에는 키워드 계기판·카테고리 균형·1급 자료 관문·화자 프로필(미혼·자녀 없음)·"육아 제외"·이슈 글 뼈대를 **적용하지 않는다**.

## 0. 공통
- 재료: Notion `예비아빠 일기 메모` https://app.notion.com/p/43fbfe4a2ae181f0b7b6e04875e55685 의 **전날(토요일)에 끝난 주** 항목(이 문서의 '이번 주' = 이 주. 일요일에 새로 시작한 주가 아니다). **메모에 없는 일·감정·대화·검진 결과를 지어내지 않는다.** `(비공개)`로 시작하는 줄은 글에 넣지 않는다.
- 주차: `N = 8 + floor((TODAY - 1일 - 2026-12-20) / 7일)` (일~토 · 예: 12-27(일) 작성 = 8주차). 메모에 검진으로 바뀐 주수가 있으면 메모를 따른다.
- 식별: slug `pregnancy-{N}-weeks-dad-diary` · 카테고리 32 · 현황표 `[1]` 나의이야기 · 서브카테고리 `👶 예비아빠 일기`.
- 공개 상태: **비공개(`private`)**. 공개 전환·삭제는 하지 않는다. 사는 구(區) 등 개인 정보는 넣지 않는다.

## 1. 작성 (Writer 루틴)
1. 메모에 이번 주 내용이 없으면(`(비공개)` 줄만 있어도 없는 것) 일기를 쓰지 않고, **같은 회차에서 평소대로 이슈 글을 쓴다**(`Routine_0and1Life-Writer.md` STEP 0-⓪~8 — 2026-12-27 사용자 지시). 끝나면 PushNotification 1회 `👶 일기 메모가 비어 있어 {N}주차 일기 대신 이슈 글 #{XX}를 썼어요.` 를 보낸다.
2. 제도·금액·기한은 공식 페이지에서 확인한 것만 넣는다. 확인 못 하면 뺀다.
3. 글 순서 (휴대폰 390px 기준):
   - 삽화 자리 `[FEATURED_IMAGE_URL]` 1개
   - 머릿말: 그 주의 느낌 한 줄(굵게) + 짧은 상황 2~3문장
   - `임신 {N}주 남편이 할 일`: 번호 카드 6개 이내 + 기한 배지
   - `남편 회사에서 챙길 수 있는 것`: 초록 상자
   - `필요할 때 펼쳐 보세요`: 긴 내용은 `<details><summary><h2>…</h2></summary>…</details>`
   - 지난주 글 링크 → 짧은 안내문("그림은 AI로 만든 삽화예요." 포함)
4. 형식: `wp:html` 블록 하나. 구조와 CSS는 글 3419(8주차)를 REST로 읽어 그대로 따른다. 목차(`#ez-toc-container`)는 숨기고 표는 휴대폰에서 세로로 쌓는다.
5. Notion: Life·My Story 방(`3a9bfe4a-2ae1-8139-9c8a-e16c92bc081e`)에 서브페이지를 만들고 현황표 `[1]`에 한 행을 더한다(`Draft일`은 빈 칸). Focus keyword `임신 {N}주,임신 {N}주 남편,예비아빠`, SEO 제목·메타 설명도 적는다.
6. **그 slug의 글이 이미 있으면**(8주차 = 3419) 새 글을 만들지 않는다. 메모 중 글에 없는 내용만 추가 조각(HTML)으로 만들고 기본 정보 표에 `WP Post ID: {id} · 보충`을 적는다. 추가할 것이 없으면 아무것도 만들지 않는다.

## 2. 업로드 (Draft 루틴 · 일요일)
- 현황표에서 `👶 예비아빠 일기` 행은 `status: "private"`, `categories: [32]`로 올린다. 그 HTML의 `wp:html` 블록을 그대로 쓴다(`wp:freeform`으로 감싸지 않는다).
- `WP Post ID: … · 보충` 행은 새 글을 만들지 않는다. 올리기 직전에 본문을 다시 읽고 안내문 바로 앞에 조각만 끼운다. 기존 문단은 고치지 않는다.
- FAQ 스키마·내부 링크 대기열(남의 글에 링크 넣기)은 하지 않는다. Rank Math 3필드는 채운다.

## 3. 이미지 (Image 루틴)
- 일기 글은 **삽화 1장만**(히어로, 본문 추가 이미지·증빙·영상 없음). 대표 이미지(featured_media)도 같은 파일. 1200×675 webp. 이미 삽화가 있으면 다시 만들지 않는다.
- Google Flow 무료 생성만 · 16:9 · 2장 중 택1 · 실사 금지:
```
Refined contemporary Korean picture-book illustration, hand-painted gouache with delicate ink linework on warm hanji mulberry paper, subtle paper fibers visible, inspired by traditional Korean minhwa folk painting, muted obangsaek palette of persimmon orange, celadon green, warm cream and soft indigo, generous calm negative space, elegant and sophisticated editorial quality. Recurring character: a Korean husband in his early thirties, neat short black hair, gentle round face, mustard-yellow knit sweater. Scene: {그 주의 장면}. Mood: {그 주의 느낌}. No text, no letters, no numbers, no logos, no watermark, not a photograph, no 3D render.
```
- 저장 후에도 글 상태는 `private` 그대로다. 390px에서 가로 넘침·이미지 중복이 없는지 확인한다.
