# KoreaPlug 이미지 루틴 — 참고본 (실행본이 가리키는 절만 · 나머지 원문은 GitHub 커밋 기록)

> 이 파일은 **매 실행마다 읽지 않는다.** 실행 절차는 `Schd_KoreaPlug-Image.md` 에 있다. 여기에는 실행본이 가리키는 보조 절차·코드·예시 프롬프트만 있다. 실행본이 `→ ref §…` 로 가리킬 때만 그 절을 grep 해서 읽는다.
> 예: `grep -n "#### 3-3" Schd_KoreaPlug-Image_ref.md` → 줄 번호로 `sed -n` 부분 읽기.

---

#### 3-1. 본문을 먼저 읽는다 (필수)

⛔ **`ezToc` 가 0이 아니면 그 글의 `post_content` 는 이미 오염된 상태다**(rendered가 저장된 것). `blocks 0` 은 정상이다(실행본 STEP 2). 삽입을 진행하지 말고, 먼저 **리비전에서 원본을 복구**한 뒤 진행한다:

```javascript
// 오염 복구 — 리비전 목록에서 ezToc=0 인 가장 최근 리비전을 찾는다
window._revs = null;
fetch('/wp-json/wp/v2/posts/POST_ID/revisions?context=edit&per_page=20&_fields=id,modified,content', {
  headers: {'X-WP-Nonce': window._nonce}
}).then(r => r.json()).then(d => { window._revs = d; });
// 확인용 요약
// window._revs.map(x => { const c = x.content.raw || ''; return x.id + ' | ' + x.modified + ' | len' + c.length
//   + ' | wp:' + (c.match(/<!-- wp:/g)||[]).length + ' | ezToc' + (c.match(/ez-toc/g)||[]).length; }).join('\n')
// → 조건을 만족하는 리비전의 content.raw 를 기준 본문(window._rawContent)으로 삼는다
```

#### 3-2B. 피사체 정확성 원칙 (2순위 — 사건이 있어야 그다음이다)

1. **한국 고유 형태를 가진 피사체는 실제 형태를 물리적으로 상세 묘사한다.** 한국의 가전·기기·시설·음식·소품은 서구식 일반형과 형태가 다른 경우가 많다. "Korean digital door lock"처럼 이름만 쓰면 생성 모델은 서구식 형태(둥근 도어노브 + 소형 사각 키패드)를 생성한다.
2. **형태를 정확히 모르면 웹 검색으로 실제 제품·장소 사진을 확인한 뒤** 프롬프트를 작성한다. 추측으로 쓰지 않는다.
3. **잘못 나오기 쉬운 형태를 명시적으로 배제한다.** 예: "absolutely no separate round doorknob", "no Western-style deadbolt".
4. **브랜드 스타일 참조는 허용, 로고는 배제.** 예: "(Gateman/Samsung SDS style)" + "no logos".
5. **실재하는 특정 장소·시설이 피사체면, 먼저 「무엇과 헷갈리는가」를 정하고 그것을 갈라내는 요소를 넣는다.** 아래 3단계를 순서대로 밟는다.

**장소 오인 배제 3단계 — 산·해안·사찰·성곽·전망대·역사 등 실재 장소가 나오는 모든 글에 적용한다**

**① 혼동 후보를 먼저 적는다.** 프롬프트를 쓰기 전에 "이 지형/시설을 대충 묘사하면 어디로 나올 것 같은가"를 한 줄 적는다. 한국의 화강암 산 → **황산·장가계**. 한국의 사찰 → **일본 절·중국 사원**. 한국의 시장 → **대만 야시장**. 한국의 어촌 → **일본 어항**. 이 한 줄이 없으면 다음 단계를 쓸 수 없다.

**② 「그곳에만 있는 것」을 최소 1개 프롬프트에 박는다.** 분위기 형용사가 아니라 **지리적 사실**이어야 한다. 가장 강력한 것은 대개 **원경에 무엇이 보이는가**다.

| 대상 | 혼동 후보 | 갈라내는 결정적 요소 (프롬프트에 넣을 것) |
|---|---|---|
| 설악산·동해안 산 | 황산·장가계 | **원경에 바다 수평선과 해안 도시**(속초). 내륙 명산에는 절대 없다 |
| 한국 사찰 | 일본·중국 사찰 | 단청(다색 서까래 채색), 완만한 기와 처마 곡선, 돌담 |
| 한국 어촌·항 | 일본 어항 | 파란 지붕 창고, 붉은·흰 등대, 스티로폼 부표 더미 |
| 한국 재래시장 | 대만·태국 야시장 | 빨간 고무 대야, 은색 스테인리스 조리대, 층층 간판 |
| 한국 고층 주거 | 홍콩·싱가포르 | 회색·베이지 아파트 **동 번호 대형 페인트 숫자**, 베란다 빨래건조대 |

**③ 혼동 후보를 부정문으로 배제한다.** 예: `no slender needle-shaped rock spires, no small round gondola pods`. 단, **국가·지명을 부정문에 쓰지 않는다**(`no Chinese Huangshan style` 형태는 생성이 통째로 실패한다 — 산출물 0장). **형태만 부정한다.**

**시설·탈것은 별도로 실물을 확인한다.** 케이블카·버스·기차·매표소처럼 **모양이 나라마다 다른 인공물**은 이름만 쓰면 서구·중국 일반형이 나온다. 운영사 공식 사이트를 열어 **차체 색·창문 형태·매달린 구조**를 눈으로 보고 쓴다.

**정확성 묘사 예시 (Korean digital door lock):**

```
an authentic modern Korean digital door lock (Gateman/Samsung SDS style) — a tall vertical
rectangular brushed-silver metal panel mounted flush on the door, a touch-sensitive numeric
keypad glowing faintly blue in the upper section, a slim horizontal push-down lever handle
integrated into the lower section of the same panel, absolutely no separate round doorknob
```

이 원칙은 도어락에 한정되지 않는다. 밥솥·정수기·무인 키오스크·찜질방 시설·지하철 좌석·분리수거장 등 **글의 핵심 피사체가 무엇이든 동일하게 적용**한다.

**화면·디스플레이가 피사체인 글**: 한국 방송의 가림 처리는 서구식 가우시안 블러가 아니라 **각진 픽셀 블록(모자이크)**이다. `soft grey pixelated mosaic patch`, `the individual mosaic squares clearly larger and coarser than the surrounding picture detail` 처럼 **블록 형태와 거칠기를 명시**해야 의도한 결과가 나온다. 화면 안 장면까지 지정할 때는 `no readable text` 를 반드시 붙인다.

**거리·상가가 피사체인 글**: 한국 상가 거리는 ⓐ **주름진 금속 셔터**, ⓑ 그 위 **층층이 쌓인 간판 패널**, ⓒ **파란색으로 칠해진 버스전용차선**, ⓓ 원경의 **고층 아파트 단지**, ⓔ 전선이 얽힌 **전봇대**가 특징이다. 간판 글자는 깨져 나오므로 `the stacked signboard panels above them reduced to plain flat coloured rectangles` 처럼 **글자 없는 색면으로 지정**한다.

**지하철 내부가 피사체인 글**: 서울 지하철 객실은 ⓐ **브러시드 스테인리스 롱벤치 좌석**과 좌석 사이 **얇은 세로 칸막이 바**, ⓑ **파란색 삼각 손잡이**가 줄지어 달린 스트랩, ⓒ 세로 스테인리스 봉, ⓓ **노약자석 노란 표시**, ⓔ 차가운 백색 LED 천장등, ⓕ 짙게 틴팅된 창이 특징이다. 이 6가지를 나열하면 실제와 거의 일치하는 결과가 나온다.

#### 3-3. 한국성(Korean-ness) 원칙 — v4.1 전면 개정 (3순위 · KoreaPlug 고유. 0and1Life에는 없는 절이다)

**① 원칙 0 — 'Nowhere 테스트' (모든 이미지에 필수 적용)**

프롬프트를 완성한 뒤 스스로 묻는다:

> **"이 장면에서 한국 고유 요소를 지우면, 다른 나라 사진이 되는가?"**
> 그렇다면 **실패다.** 프롬프트를 버리고 다시 쓴다.

**② 한국 지표(Korea Markers) — 이미지마다 최소 2개 이상 명시적으로 넣는다**

아래는 외국인이 한눈에 "한국"으로 인식하는 시각 요소다. 글의 주제와 상관있는 것을 골라 **프롬프트 문장에 물리적으로 묘사**한다. 단순히 "Korean"이라는 형용사를 붙이는 것으로는 절대 대체되지 않는다.

| 영역 | 지표 (프롬프트에 쓸 물리 묘사) |
|---|---|
| 간판·거리 | 한 건물 외벽을 층층이 덮은 **간판 패널 더미**, 붉은 네온 십자가, 얽힌 전봇대 전선, **파란색으로 칠해진 버스전용차선**, 주름진 금속 셔터, 노란 안전 볼라드 |
| 식탁 | **납작한 은색 스테인리스 젓가락과 긴 숟가락**, 뚜껑 덮인 **은색 스테인리스 밥공기**, 작은 접시에 담긴 **반찬 여러 종**, 초록 소주병과 작은 소주잔, 테이블 매립형 가스버너, 가위로 자르는 고기 |
| 편의점·가게 | 삼각김밥 매대, **온장고**, 즉석 라면 조리기, 가게 앞 **플라스틱 스툴과 접이식 테이블**, 파라솔 |
| 대중교통 | **분홍색 임산부 배려석**, 경로석 표시, 스크린도어, 벽면 노선도, 파란 삼각 손잡이, 은색 롱벤치 |
| 주거 | 회색·베이지 **고층 아파트 단지**와 동 번호, 현관 **디지털 도어락**, 베란다 빨래건조대, 보일러 온돌 바닥, 신발 벗는 현관 단차 |
| 계절·자연 | 벚꽃 터널, 은행나무 노란 낙엽, 단풍 든 산비탈, 장마철 젖은 아스팔트, 한강 둔치 돗자리 |
| 전통 | 기와 처마 곡선, 창호지 문살, 단청, 돌담길, 한복 저고리 옷고름 |

**③ 인물 정책**

- ✅ 인물은 **행위 중**이어야 한다 — 가위로 고기를 자르는 손, 개찰구를 통과하는 뒷모습, 젓가락으로 반찬을 집는 손
- ✅ **즐기는 사람을 보여준다.** 중간 거리의 **¾ 측면·옆모습 인물이 웃거나 대화하는 표정**을 허용한다 — `a young couple in three-quarter view laughs while …, relaxed natural expressions, not looking at the camera`. 뒷모습만 있는 컷은 쓸쓸하고 연출된 느낌을 준다. 정면 클로즈업·카메라 응시는 여전히 금지
- ⛔ **금지**: 카메라를 보고 웃는 정면 모델 컷, 스톡사진 느낌의 연출된 포즈, 알아볼 수 있는 특정 인물의 얼굴
- 3장 중 **최소 1장은 사람의 흔적(손·뒷모습·군중)이 들어가야 한다.** 4장 전부 무인 정물이면 실패다.

🚨 **`X only` 구문은 프레임 안에 그 부위밖에 없는 접사에서만 쓴다 (위반 시 신체 결손이 생긴다).**

`only` 는 생성 모델에게 "**열거된 것만 그리고 나머지는 지워라**"로 읽힌다. 손이 화면을 가득 채우는 매크로 컷에서는 의도대로 동작하지만, **몸통이 보이는 인물**에 붙이면 열거되지 않은 부위가 실제로 사라진다.

**프레임 안에 몸통이 보이는 인물에는 반드시 아래 형식을 쓴다:**

```
a complete and anatomically correct adult figure seen from behind, the whole back of their head and hair clearly visible above the collar, neck and shoulders fully intact and connected, face simply turned away from the camera so it cannot be seen
```

핵심은 **"얼굴을 지워라"가 아니라 "얼굴을 돌려라"** 로 지시하는 것이다. 부재(no face)가 아니라 방향(turned away)으로 표현해야 모델이 부위를 삭제하지 않는다.

- ✅ **접사 전용 (손·발만 프레임에 있을 때)**: `hands only, no faces visible`
- ✅ **몸통이 보이는 인물**: `seen from behind, the back of the head clearly visible, face turned away from the camera`
- ✅ **군중**: `all seen from behind or in profile, motion blurred, faces not recognisable` — `only` 를 쓰지 않는다
- ⛔ **금지**: `shoulders and one hand only` · `torso only` · `upper body only` 처럼 **몸의 일부를 `only` 로 한정하는 모든 표현**

**프롬프트 예시 (v7.1)** — 장면·사건·인물 묘사만 참고한다. 글자 처리와 마지막 촬영·제외 문장은 실행본 §3-3의 6·7을 쓴다.

```
A festival registration tent on the lawn of a Han River park in Seoul on a bright sunny autumn afternoon. Under the white tent, a smiling young staff member in a festival vest hands a coral paper wristband across a folding table to a foreign visitor, both seen in three-quarter view at medium distance, relaxed natural expressions, not looking at the camera. On the table: a clipboard sign-up sheet, a small cash tray, a stack of printed schedules. Behind them, a short cheerful queue of friends chatting, a few holding takeaway coffees. In the background, the sunlit river, a long concrete bridge, grey apartment towers with large painted building numbers and bright yellow ginkgo trees. Bright, airy and inviting mood, clear blue sky, gentle natural daylight, fresh true-to-life colours, cheerful weekend atmosphere. Casual snapshot taken by a visitor on a recent smartphone, eye-level handheld framing, most of the scene in focus, a cooler box partly cut off at the edge of the frame, complete natural human anatomy, no readable paragraphs, no UI text, no logos, no watermark, no 3d render, no illustration, no cinematic colour grading, no HDR look, no moody dark tones, no posed model looking at camera
```

```
Banpo Hangang Park riverside in Seoul on a clear sunny autumn afternoon. On the wide Han River, three small round donut-shaped boats with striped parasols carry groups of friends drifting near the colourful Sebitseom floating islands, a white yacht motoring past. On the riverside lawn in the foreground, people sit on picnic mats; a young couple in three-quarter view laughs while unpacking convenience-store snacks and a cup of instant ramen, not looking at the camera. Across the river, grey and beige Korean apartment towers with large painted building numbers and the long low Banpo Bridge. Bright, airy and inviting mood, soft blue sky, gentle natural daylight, fresh true-to-life colours, cheerful weekend atmosphere. Casual snapshot taken by a visitor on a recent smartphone, eye-level handheld framing, most of the scene in focus, a bike rack partly cut off at the edge of the frame, complete natural human anatomy, no readable paragraphs, no UI text, no logos, no watermark, no 3d render, no illustration, no cinematic colour grading, no HDR look, no moody dark tones, no posed model looking at camera
```

⚠️ **히어로와 본문 이미지의 소재가 겹치지 않게 배분한다.** 히어로가 이미 A를 다뤘다면 본문 3장은 B·C·D를 맡는다. 같은 피사체가 두 번 나오면 글이 단조로워진다.

⚠️ **4장의 '한국 지표'가 서로 달라야 한다.** 4장 모두 지하철 실내이거나 4장 모두 음식 접사면, 각각은 한국적이어도 글 전체는 단조롭다. 거리·실내·접사·계절 중 최소 3개 영역을 섞는다.

⚠️ 빈 무대·빈 거리·빈 객실 같은 **'부재'의 장면은 금지**한다 — 무겁고 쓸쓸해 보인다.

#### 3-4. 실물 이미지 사용 원칙 (v5.8 — 2026-08-28 전면 개정)

**① 규칙은 세 줄이다**

1. **공식 출처에서 직접 가져온 이미지는 그냥 쓴다** — 제조사 프레스킷·미디어킷, 공식 사이트·공식 앱 화면 캡처, 공식 SNS·유튜브 채널 이미지, 맥락 안에 들어간 로고.
2. **아마존 제품 이미지는 핫링크만 쓴다.** 다운로드해 WP 미디어에 올리지 않는다 (제휴 약관 위반 → 계정 정지 리스크). `srcset` 도 붙이지 않는다.
3. **출처를 모르는 이미지는 쓰지 않는다.** 구글 이미지 검색 결과, 타인 블로그·유튜버가 찍은 사진, 워터마크 스톡. **이것이 유일한 실질 위험선이다** (Getty·AFP 계열의 자동 탐지 청구).

**② 최소 실무 조건 2개**

- figcaption 출처 표기는 실행본 §3-7 ⑤(`Image:`) 형식을 쓴다. **한국어 화면이면 figcaption에 영문 한 줄 요약도 함께 적는다** (KoreaPlug 독자는 한글을 읽지 못한다).
- **개인정보가 보이는 화면은 제외한다** — 이름·전화번호·주소·계정 ID·얼굴·차량번호. 피할 수 없으면 그 이미지는 포기한다.

---

#### 3-5. 무료 실사진 조달 — A 슬롯 (v7.0 신설)

**③ 가공·업로드**

- **CORS 미허용 호스트(공공누리 사이트 등)**: 그 이미지의 **직접 URL을 새 탭으로 열면** 페이지와 이미지가 동일 출처가 되어 canvas taint가 없다. 그 탭에서 같은 크롭을 하고, `window.open('https://koreaplug.com/wp-admin/media-new.php')` → STEP 6의 postMessage 리스너 경로로 올린다 (Flow와 같은 방식)

**④ 출처 표기 — 라이선스 의무다**

figcaption을 `Photo:` 로 시작하는 아래 형식으로 **반드시** 넣는다. 빠지면 저장 금지(실행본 §7-1 가드 `photoCap`).

```
Photo: {저작자} / {출처}, {라이선스}
```

- 공공누리: `Photo: Korea Tourism Organization, KOGL Type 1`
- Draft 루틴의 증빙 캡처가 이미 같은 장소를 보여줬다면 A 슬롯은 다른 지점·각도로 바꾼다

---

#### 3-6. Claude 모션 그래픽 — C 슬롯 (v7.0 신설)

**① 무엇을 그리나** — 본문의 **표·수치·일정·절차가 말하는 결론 하나**를 움직임으로 보여준다. 표를 통째로 옮기지 않는다.

| 본문 | 모션 |
|---|---|
| 날짜별 프로그램 표 | 9일 달력이 하루씩 채워지고, 마지막에 '월~목은 배만' 구간이 강조된다 |
| 요금 비교 | 막대가 자라고, 가장 싼 선택지에 표시가 붙는다 |
| 이동 동선 | 노선 위 점이 역에서 공원까지 이동하며 소요 시간이 쌓인다 |
| 절차(예약 → 현장 접수) | 단계 카드가 순서대로 넘어가고, 외국인이 막히는 단계에 경고 표시가 뜬다 |

**② 디자인 규칙**

- **1226×768**(사진과 같은 비율), **5~8초 루프**, 24fps. **마지막 2초는 완성 상태로 정지** — 이 프레임이 포스터가 된다
- 글자는 **영어**(독자가 외국인). 한국 고유명사는 로마자 표기, 필요하면 한글 병기(`Noto Sans CJK`)
- 숫자·날짜·요금은 **본문 raw에서 그대로 복사**한다. 새 숫자를 만들지 않는다. 하단에 `Source: …, checked YYYY-MM-DD` 한 줄
- 배경 오프화이트 `#f6f4ef`, 글자 `#1d232b`, 보조 글자 `#6b7280`, 강조색 1개(`#c2410c`), 범주색 최대 2개(`#2f7d5b`·`#2b6cb0`). 그림자·그라데이션·3D 금지
- 움직임은 **나타나기·채워지기·강조 테두리**만. 회전·튕김·깜빡임 금지 (광고처럼 보이고 눈이 피로하다)
- 최소 글자 크기 **18px** (본문 표시폭 788px로 줄어도 읽혀야 한다). 라벨과 도형 사이 여백 **12px 이상**

**③-HF HyperFrames 템플릿 경로 (① 표의 '요금 비교'·'절차' 슬롯만 · 실패하면 그 슬롯은 ③ canvas 경로)**

렌더 명령·글자 길이 한도·검수는 실행본 §3-6에 있다. 여기에는 값 파일 형식만 둔다.

1. 값 파일 `hfN.json`:
   - 요금 비교 → `stat_bars`: 실행본 §3-6의 예시 형식
   - 절차 → `steps_flow`: `{"theme":"kp","title":"…","steps":[{"label":"…","sub":"…"}],"warn":번호,"warn_text":"Foreigners get stuck here","source":"Source: …, checked YYYY-MM-DD"}`
   - 글자는 영어, 한국 고유명사는 로마자(필요하면 한글 병기 — Pretendard 로 렌더). 숫자·날짜·요금은 본문 raw 에서 그대로 복사한다. `value` 는 막대 길이만 정한다.

**③ 제작 파이프라인 — 클라우드 `Bash` (Flow 생성 대기 시간에 병행한다)**

```bash
D=/tmp/kp_motion_SLUG && mkdir -p $D/f && cd $D
# scene.html : <canvas id="c" width="1226" height="768"> + window.render(t) (t = 초). 시간에만 의존하는 순수 함수로 짠다
cat > rec.py <<'EOF'
import asyncio, os
from playwright.async_api import async_playwright
FPS, DUR = 24, 7.0
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1226, 'height': 768})
        await pg.goto('file://' + os.path.abspath('scene.html'))
        for i in range(int(FPS * DUR)):
            await pg.evaluate(f'render({i / FPS})'); await pg.screenshot(path=f'f/{i:04d}.png')
        await b.close()
asyncio.run(main())
EOF
python3 rec.py
N=$(ls f | wc -l); LAST=$(printf 'f/%04d.png' $((N-1)))
ffmpeg -y -loglevel error -framerate 24 -i f/%04d.png -c:v libx264 -pix_fmt yuv420p -crf 26 -preset slow -movflags +faststart -an koreaplug-motion-SLUG-N.mp4
ffmpeg -y -loglevel error -i $LAST -c:v libwebp -quality 85 koreaplug-motion-SLUG-N-poster.webp
mkdir -p /mnt/user-data/outputs/kp_motion && cp koreaplug-motion-SLUG-N* /mnt/user-data/outputs/kp_motion/ && ls -la /mnt/user-data/outputs/kp_motion
```

- 프레임 단위로 렌더하므로 **실시간·탭 가시성과 무관**하다. 브라우저 `MediaRecorder` 방식은 백그라운드 탭에서 프레임이 멈출 수 있어 쓰지 않는다
- 용량 목표 **600KB 이하**. 넘으면 `-crf 30`
- ⛔ **업로드 전 `Read` 로 프레임 3장(시작·중간·마지막)을 직접 본다.** 글자 겹침·잘림·오타·숫자 대조를 여기서 잡는다
- 렌더 실패(Chromium·ffmpeg 오류)면 그 슬롯은 생략한다(실행본 §3-6). 유료 대안으로 우회하지 않는다

---

#### 5-1. 생성 설정 확인 (v5.6 / v6.0 — 매 실행 필수. '최초 1회'로 끝내지 않는다)

설정 확인 절차와 모델 우선순위는 실행본 §5-1에 있다. 여기에는 에이전트가 켜진 채 제출했을 때의 증상과 복구만 둔다.

- 증상: 에이전트 ON 상태로 제출하면 프롬프트가 별도 채팅 세션(`제목 없는 세션`)으로 넘어가 재해석되고("I'm going to generate 2 images based on your detailed description…") 2장 모두 `실패` 로 끝난다. 세션 패널이 그리드를 덮어 실패가 바로 보이지 않는다.
- 복구: 세션 패널 우상단 `✕` 로 닫으면 그리드가 돌아온다. 실패분은 WP에 올라가지 않으므로 삭제 대기 항목이 아니다.
- 장수 칩은 `x1 x2 x3 x4` 로 붙어 있어 x3를 잘못 누르기 쉽다 — 고른 뒤 칩 글자를 다시 읽는다.

#### 5-3. 채택본 선택 (v4.2 — 그리드 스크린샷 1장으로 판정)

⛔ **에디터 뷰에 들어가지 않는다.**

- 🚨 **썸네일 테스트**: 이미지를 손톱만 하게 줄여도 "한국"이 읽히는가? 지표가 원경에만 흐릿하게 있으면 썸네일에서 사라진다.

🖥️ **뷰포트가 좁아 그리드가 2열이면 — 행 단위로 스크롤해 찍는다.** 2열이면 스크린샷 1장에 **프롬프트 1개분(2장)** 만 들어온다(예: 941×450, 카드 폭 439px). 이때는 스크롤을 좌표로 하지 말고 DOM으로 행 첫 카드를 맨 위에 붙인 뒤 찍는다. 행 순서는 **최신 제출 → 오래된 제출**이므로 `0·1` 은 마지막에 보낸 프롬프트다.

```
browser_batch([
  {javascript_tool: "const a=Array.from(document.querySelectorAll('img')).filter(i=>i.naturalWidth>400); a[0].scrollIntoView({block:'start'}); await new Promise(r=>setTimeout(r,800)); 'row0'"},
  {computer: screenshot},                   ← scale 없이
  {javascript_tool: "…a[2].scrollIntoView… 'row1'"},
  {computer: screenshot},
  {javascript_tool: "…a[4].scrollIntoView… 'row2'"},
  {computer: screenshot},
  {javascript_tool: "…a[6].scrollIntoView… 'row3'"},
  {computer: screenshot}
])
```

스크린샷이 `Page.captureScreenshot timed out` 으로 끊기면 **같은 스크린샷을 단독으로 1회 재호출**한다. 배치가 중간에 멈추면 남은 행부터 새 배치로 이어 간다.

🚨 **Flow 탭에서는 `computer: zoom` 과 스크린샷 `scale` 옵션을 쓰지 않는다(실행본 §0).** 한 번만 써도 뷰포트가 고착된다(예: 1920×919 → 807×227, `outerWidth` 는 그대로이고 `innerWidth` 만 줄어든다). 고착되면 그리드 lazy load가 6장에서 멈추고, `resize_window`·`scrollIntoView`·`scrollTop`·`computer: scroll` 어느 것으로도 풀리지 않으며, 이후 zoom·스크린샷이 `Region exceeds viewport boundaries`·`Page.captureScreenshot timed out` 으로 연쇄 실패한다.

**뷰포트 고착 감지·복구 (`vp` 가 갑자기 줄었거나 위 오류가 나면 확인한다)**

```javascript
'vp:' + innerWidth + 'x' + innerHeight + ' out:' + outerWidth + 'x' + outerHeight
```

- `vp` 와 `out` 의 폭 차이가 크면(예: `vp:807` / `out:1920`) **고착 상태다.**
- ⛔ **캡처(5-4) 전이라면**: 프로젝트 URL로 **재이동**한다. 이것이 유일하게 확인된 복구 방법이다. 이 시점엔 `window._img*` 가 아직 없으므로 재이동해도 잃을 것이 없다.
- ⛔ **캡처 후라면**: **재이동 금지.** `window._img*` 가 전부 날아간다. 고착된 채로 STEP 6 업로드까지 마치고, 다음 라운드 시작 시 재이동으로 복구한다.
- 고착 상태에서 그리드가 6장만 로드된 경우, 그 6장 안에 채택본이 다 들어 있으면 그대로 진행해도 된다. **부족하면 재이동 후 5-2 결과물을 다시 확인한다** (생성물은 서버에 남아 있으므로 재생성은 필요 없다).

### STEP 7.5: 최종 육안 검증 (필수)

- **워터마크 흔적(✦)이 남아 있지 않은가?** — 남아 있으면 STEP 5-4의 우측 크롭 폭(150px)을 늘려 재캡처하거나, 이미 업로드된 파일을 koreaplug.com **동일 출처**에서 canvas로 다시 읽어 재크롭·재업로드한다.
- ℹ️ **MCP 탭이 백그라운드(`document.visibilityState === 'hidden'`)이면 Chrome이 미디어 로딩을 미뤄 `rs0 · 0x0` 이 나온다 — 고장이 아니다.** 이때는 아래로 **서버 응답을 대신 검증**하고, 포스터가 화면에 보이는지만 스크린샷으로 확인한다. `206 · video/mp4 · ftyp · moovEarly:true` 면 통과다
```javascript
const u = document.querySelector('article video, .entry-content video').getAttribute('src');
const r = await fetch(u, {headers: {Range: 'bytes=0-1023'}}); const b = new Uint8Array(await r.arrayBuffer());
'status:' + r.status + ' type:' + r.headers.get('content-type') + ' ftyp:' + String.fromCharCode(...b.slice(4, 8)) + ' moovEarly:' + (String.fromCharCode(...b).indexOf('moov') >= 0)
```

---
