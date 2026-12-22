# KoreaPlug 이미지 루틴 — 참고본 (실행본이 가리키는 절만 · 나머지 원문은 GitHub 커밋 기록)

> 이 파일은 **매 실행마다 읽지 않는다.** 실행 절차는 `Schd_KoreaPlug-Image.md`(v8.0~)에 있다. 여기에는 v7.3까지의 사고 기록·실측 근거·예시 프롬프트·舊 방식이 원문 그대로 남아 있다. 실행본이 `→ 참고본 §…` 로 가리킬 때만 그 절을 grep 해서 읽는다.
> 예: `grep -n "#### 3-3" Schd_KoreaPlug-Image_ref.md` → 줄 번호로 `sed -n` 부분 읽기.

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
// (v3.4 필수) raw 건강 검진 — 블록 주석이 있고 ez-toc 흔적이 없어야 정상 원본이다
const c = window._rawContent;
'len:' + (c ? c.length : 'NULL')
 + ' blocks:' + ((c || '').match(/<!-- wp:/g) || []).length
 + ' ezToc:'  + ((c || '').match(/ez-toc/g) || []).length
 + ' pTags:'  + ((c || '').match(/<p>/g) || []).length
```

⛔ **`ezToc` 가 0이 아니거나 `blocks` 가 0이면 그 글의 `post_content` 는 이미 오염된 상태다.** 과거 실행이 rendered를 저장했다는 뜻이다. 이때는 삽입을 진행하지 말고, 먼저 **리비전에서 원본을 복구**한 뒤 진행한다:

```javascript
// 오염 복구 — 리비전 목록에서 blocks>0 · ezToc=0 인 가장 최근 리비전을 찾는다
window._revs = null;
fetch('/wp-json/wp/v2/posts/POST_ID/revisions?context=edit&per_page=20&_fields=id,modified,content', {
  headers: {'X-WP-Nonce': window._nonce}
}).then(r => r.json()).then(d => { window._revs = d; });
// 확인용 요약
// window._revs.map(x => { const c = x.content.raw || ''; return x.id + ' | ' + x.modified + ' | len' + c.length
//   + ' | wp:' + (c.match(/<!-- wp:/g)||[]).length + ' | ezToc' + (c.match(/ez-toc/g)||[]).length; }).join('\n')
// → 조건을 만족하는 리비전의 content.raw 를 window._rawContent 로 삼아 STEP 4로 진행한다
```

> 2026-08-12 #132(3376) 실측 복구 사례: 오염본 raw 20,592자(blocks 0 / ez-toc 66) → 리비전 3377의 원본 raw 15,422자(blocks 2 / ez-toc 0)를 기준으로 이미지를 다시 삽입해 16,278자(blocks 2 / ez-toc 0)로 정상화했다.
> **알려진 이월 과제**: #128(3301)·#129(3341)·#130(3352)·#131(3363)은 이미 오염된 채 발행·예약된 상태다. 이 루틴이 그 글을 다시 만질 일이 생기면 위 복구 절차를 먼저 적용하고, 그렇지 않다면 사용자 확인 후 별도로 정리한다.

본문에서 파악할 것:

- **핵심 피사체**: 글이 실제로 다루는 사물·기기·장소·음식이 무엇인가 (제목의 추상 키워드가 아니라 본문이 묘사하는 구체적 실물)
- 본문이 언급하는 **브랜드·형태·색·재질·사용 장면** (예: "black or silver rectangle with a numeric keypad", "Gateman, Samsung SDS" 같은 서술은 그대로 프롬프트 재료가 됨)
- 헤딩(h2/h3) 텍스트 — 각 이미지가 들어갈 위치 주변 섹션의 주제

#### 3-2B. 피사체 정확성 원칙 (2순위 — 사건이 있어야 그다음이다)

> 사건 설계를 통과했더라도 핵심 피사체가 실물과 다르면 그 이미지는 실패다. 셋(사건·정확성·한국성)을 모두 만족해야 채택한다.

1. **한국 고유 형태를 가진 피사체는 실제 형태를 물리적으로 상세 묘사한다.** 한국의 가전·기기·시설·음식·소품은 서구식 일반형과 형태가 다른 경우가 많다. "Korean digital door lock"처럼 이름만 쓰면 생성 모델은 서구식 형태(둥근 도어노브 + 소형 사각 키패드)를 생성한다.
2. **형태를 정확히 모르면 웹 검색으로 실제 제품·장소 사진을 확인한 뒤** 프롬프트를 작성한다. 추측으로 쓰지 않는다.
3. **잘못 나오기 쉬운 형태를 명시적으로 배제한다.** 예: "absolutely no separate round doorknob", "no Western-style deadbolt".
4. **브랜드 스타일 참조는 허용, 로고는 배제.** 예: "(Gateman/Samsung SDS style)" + "no logos".
5. **(v6.1 신설) 실재하는 특정 장소·시설이 피사체면, 먼저 「무엇과 헷갈리는가」를 정하고 그것을 갈라내는 요소를 넣는다.** 아래 3단계를 순서대로 밟는다.

**(v6.1) 장소 오인 배제 3단계 — 산·해안·사찰·성곽·전망대·역사 등 실재 장소가 나오는 모든 글에 적용한다**

> 🚨 **신설 사유 (2026-09-08 #154 실측)**: 설악산 케이블카 히어로가 **중국 황산(黃山)** 으로 생성됐다. 프롬프트에 `granite spires`(화강암 침봉)·`mist`·`pine`만 적었는데, 이 세 단어의 교집합은 설악이 아니라 황산이다. 결과물은 사실적이고 아름다웠지만 **글의 장소가 아니었고**, 사용자가 발행 전 발견해 재작업했다. 3-3의 Nowhere 테스트는 "어느 나라도 아닌 곳"만 걸러낸다 — **"다른 나라의 유명한 곳으로 보이는 것"은 통과시킨다.** 그 구멍을 이 조항이 막는다.

**① 혼동 후보를 먼저 적는다.** 프롬프트를 쓰기 전에 "이 지형/시설을 대충 묘사하면 어디로 나올 것 같은가"를 한 줄 적는다. 한국의 화강암 산 → **황산·장가계**. 한국의 사찰 → **일본 절·중국 사원**. 한국의 시장 → **대만 야시장**. 한국의 어촌 → **일본 어항**. 이 한 줄이 없으면 다음 단계를 쓸 수 없다.

**② 「그곳에만 있는 것」을 최소 1개 프롬프트에 박는다.** 분위기 형용사가 아니라 **지리적 사실**이어야 한다. 가장 강력한 것은 대개 **원경에 무엇이 보이는가**다.

| 대상 | 혼동 후보 | 갈라내는 결정적 요소 (프롬프트에 넣을 것) |
|---|---|---|
| 설악산·동해안 산 | 황산·장가계 | **원경에 바다 수평선과 해안 도시**(속초). 내륙 명산에는 절대 없다 |
| 한국 사찰 | 일본·중국 사찰 | 단청(다색 서까래 채색), 완만한 기와 처마 곡선, 돌담 |
| 한국 어촌·항 | 일본 어항 | 파란 지붕 창고, 붉은·흰 등대, 스티로폼 부표 더미 |
| 한국 재래시장 | 대만·태국 야시장 | 빨간 고무 대야, 은색 스테인리스 조리대, 층층 간판 |
| 한국 고층 주거 | 홍콩·싱가포르 | 회색·베이지 아파트 **동 번호 대형 페인트 숫자**, 베란다 빨래건조대 |

**③ 혼동 후보를 부정문으로 배제한다.** 예: `no slender needle-shaped rock spires, no small round gondola pods`. 단, **국가·지명을 부정문에 쓰지 않는다**(`no Chinese Huangshan style` 형태는 2026-09-08 실측에서 생성이 통째로 실패했다 — 전송은 됐으나 산출물 0장). **형태만 부정한다.**

**시설·탈것은 별도로 실물을 확인한다.** 케이블카·버스·기차·매표소처럼 **모양이 나라마다 다른 인공물**은 이름만 쓰면 서구·중국 일반형이 나온다. 운영사 공식 사이트를 열어 **차체 색·창문 형태·매달린 구조**를 눈으로 보고 쓴다.

> 2026-09-08 실측 대조 — 설악 케이블카
>
> | 항목 | 실제 (운영사 공식 사이트) | 舊 프롬프트 산출 |
> |---|---|---|
> | 캐빈 | **흰색·연회색 대형 트램웨이 車**, 창문이 띠처럼 두름, 회색 곡선 행어암 | 빨간 소형 곤돌라 포드 |
> | 지형 | 짙은 소나무 숲 + 회색 화강암 절벽·**둥근 암괴** | 창백한 바늘 침봉 |
> | 원경 | **동해 수평선 + 속초 시내** | 없음 (내륙) |
>
> 수정 프롬프트에 넣은 문장: `two large boxy aerial tramway cars ... a plain white and pale grey box with a continuous horizontal band of windows wrapped around it` + `far beyond the ridges the pale blue sea horizon and the low grey blocks of a Korean coastal city are visible through haze, so the mountain clearly stands close to the sea` → **2장 모두 채택 가능** 수준으로 나왔다.

**④ 채택 판정(5-3)에 「장소 오인 테스트」를 더한다.** 아래를 자문한다.

> **"이 사진을 다른 나라 여행 기사에 넣어도 아무도 이상하게 여기지 않는가?"**
> 그렇다면 **탈락**이다. 예뻐도 채택하지 않는다.

**정확성 묘사 예시 (Korean digital door lock):**

```
an authentic modern Korean digital door lock (Gateman/Samsung SDS style) — a tall vertical
rectangular brushed-silver metal panel mounted flush on the door, a touch-sensitive numeric
keypad glowing faintly blue in the upper section, a slim horizontal push-down lever handle
integrated into the lower section of the same panel, absolutely no separate round doorknob
```

이 원칙은 도어락에 한정되지 않는다. 밥솥·정수기·무인 키오스크·찜질방 시설·지하철 좌석·분리수거장 등 **글의 핵심 피사체가 무엇이든 동일하게 적용**한다.

**(v3.3 보강) 화면·디스플레이가 피사체인 글**: 한국 방송의 가림 처리는 서구식 가우시안 블러가 아니라 **각진 픽셀 블록(모자이크)**이다. `soft grey pixelated mosaic patch`, `the individual mosaic squares clearly larger and coarser than the surrounding picture detail` 처럼 **블록 형태와 거칠기를 명시**해야 의도한 결과가 나온다. 화면 안 장면까지 지정할 때는 `no readable text` 를 반드시 붙인다.

**(v3.4 보강) 거리·상가가 피사체인 글**: 한국 상가 거리는 ⓐ **주름진 금속 셔터**, ⓑ 그 위 **층층이 쌓인 간판 패널**, ⓒ **파란색으로 칠해진 버스전용차선**, ⓓ 원경의 **고층 아파트 단지**, ⓔ 전선이 얽힌 **전봇대**가 특징이다. 간판 글자는 깨져 나오므로 `the stacked signboard panels above them reduced to plain flat coloured rectangles` 처럼 **글자 없는 색면으로 지정**한다.

**(v4.0 보강) 지하철 내부가 피사체인 글**: 서울 지하철 객실은 ⓐ **브러시드 스테인리스 롱벤치 좌석**과 좌석 사이 **얇은 세로 칸막이 바**, ⓑ **파란색 삼각 손잡이**가 줄지어 달린 스트랩, ⓒ 세로 스테인리스 봉, ⓓ **노약자석 노란 표시**, ⓔ 차가운 백색 LED 천장등, ⓕ 짙게 틴팅된 창이 특징이다. 이 6가지를 나열하면 실제와 거의 일치하는 결과가 나온다 (2026-08-18 #137 실측, 2장 모두 통과).

#### 3-3. 한국성(Korean-ness) 원칙 — v4.1 전면 개정 (3순위 · KoreaPlug 고유. 0and1Life에는 없는 절이다)

> **적용 순서**: 3-2 사건 설계(무슨 일이 벌어지는가) → 3-2B 피사체 정확성(실물이 맞는가) → **3-3 한국성(한국임이 읽히는가)**. 앞 두 개를 통과해도 이 절에서 떨어지면 채택하지 않는다. KoreaPlug 독자는 "한국이 궁금한 외국인"이므로 이 절이 사이트의 정체성이다.

> 🚨 **v4.1 개정 사유 (2026-08-18)**: 舊 3-3은 "분위기·라이팅 원칙"이었고, `no people, no text` 를 기본 제외 조건으로 못 박고 있었다. 그 결과 **깨끗하고 텅 빈, 어디에나 있을 법한 이미지**가 양산됐다. 2026-08-18 #137 실측: 생성한 4장 중 **3장(빈 지하철 통로, 스테인리스 좌석 위 정물, KTX 트레이)은 한국 요소를 지우면 도쿄·타이베이·뉴욕 사진과 구분되지 않았다.** 사실적이지만 **아무 데도 아닌 곳(nowhere)** 의 사진이었다.
> KoreaPlug의 독자는 "한국이 궁금한 외국인"이다. 이들에게 필요한 건 **깔끔한 제품 사진이 아니라 "저기 가 보고 싶다"는 충동**이다. 따라서 v4.1은 제외 조건 두 개를 뒤집는다.

**① 원칙 0 — 'Nowhere 테스트' (모든 이미지에 필수 적용)**

프롬프트를 완성한 뒤 스스로 묻는다:

> **"이 장면에서 한국 고유 요소를 지우면, 다른 나라 사진이 되는가?"**
> 그렇다면 **실패다.** 프롬프트를 버리고 다시 쓴다.

빈 지하철 객실, 깨끗한 책상 위 노트북, 창밖 풍경이 흐른 기차 좌석, 흰 배경 위 음식 — 이런 구도는 이 테스트를 통과하지 못한다.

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

**③ 인물 정책 — `no people` 기본값을 폐기한다 (v5.3 개정)**

사람이 없으면 스케일·생활감·이야기가 사라진다. 이제 기본값은 **"부분 인물 허용"** 이다.

- ✅ **적극 허용**: 손·팔·뒷모습·실루엣·군중의 흐름·움직임 블러로 흐른 행인, 우산 쓴 사람들의 무리
- ✅ 인물은 **행위 중**이어야 한다 — 가위로 고기를 자르는 손, 개찰구를 통과하는 뒷모습, 젓가락으로 반찬을 집는 손
- ✅ **(v7.1) 즐기는 사람을 보여준다.** 중간 거리의 **¾ 측면·옆모습 인물이 웃거나 대화하는 표정**을 허용한다 — `a young couple in three-quarter view laughs while …, relaxed natural expressions, not looking at the camera`. 뒷모습만 있는 컷은 쓸쓸하고 연출된 느낌을 준다 (2026-10-02 사용자 평가). 정면 클로즈업·카메라 응시는 여전히 금지
- ✅ **(v7.1) 외국인 방문객을 한 명 넣으면** KoreaPlug 독자가 자신을 대입한다 — `a foreign visitor` (국적·인종 묘사는 하지 않는다)
- ⛔ **금지**: 카메라를 보고 웃는 정면 모델 컷, 스톡사진 느낌의 연출된 포즈, 알아볼 수 있는 특정 인물의 얼굴
- 3장 중 **최소 1장은 사람의 흔적(손·뒷모습·군중)이 들어가야 한다.** 4장 전부 무인 정물이면 실패다.

🚨 **`X only` 구문은 프레임 안에 그 부위밖에 없는 접사에서만 쓴다 (v5.3 신설 — 위반 시 신체 결손이 생긴다).**

`only` 는 생성 모델에게 "**열거된 것만 그리고 나머지는 지워라**"로 읽힌다. 손이 화면을 가득 채우는 매크로 컷에서는 의도대로 동작하지만, **몸통이 보이는 인물**에 붙이면 열거되지 않은 부위가 실제로 사라진다.

> 2026-08-19 #139 실측: `The person is seen from behind, shoulders and one hand only, no face visible` → **머리와 목이 통째로 없는 인물**이 생성돼 발행 전 사용자가 발견(Post 3461, media 3478 → 3486으로 교체). 같은 프롬프트의 나머지 1장은 정상이었고, `seen from behind` 만 쓴 #138 골목·#140 부산역 이미지도 전부 정상이었다. **문구가 유일한 변수였다.** 이 표현은 舊 384행이 권장 표현으로 명시하고 있었으므로, 원인은 지침서 자체였다.

**프레임 안에 몸통이 보이는 인물에는 반드시 아래 형식을 쓴다:**

```
a complete and anatomically correct adult figure seen from behind, the whole back of their head and hair clearly visible above the collar, neck and shoulders fully intact and connected, face simply turned away from the camera so it cannot be seen
```

핵심은 **"얼굴을 지워라"가 아니라 "얼굴을 돌려라"** 로 지시하는 것이다. 부재(no face)가 아니라 방향(turned away)으로 표현해야 모델이 부위를 삭제하지 않는다.

- ✅ **접사 전용 (손·발만 프레임에 있을 때)**: `hands only, no faces visible`
- ✅ **몸통이 보이는 인물**: `seen from behind, the back of the head clearly visible, face turned away from the camera`
- ✅ **군중**: `all seen from behind or in profile, motion blurred, faces not recognisable` — `only` 를 쓰지 않는다
- ⛔ **금지**: `shoulders and one hand only` · `torso only` · `upper body only` 처럼 **몸의 일부를 `only` 로 한정하는 모든 표현**

**④ 텍스트 정책 — `no text` 전면 금지를 해제한다**

**한글 간판은 외국인에게 가장 강력한 '한국' 신호**인데, 舊 규칙은 이것을 통째로 금지했다. 이제 구분해서 지정한다.

- ✅ **허용**: 원경·중경의 **간판 덩어리**, 초점 밖으로 흐려진 한글 네온, 형태로만 읽히는 글자 — `blurred Hangul neon signage in the background`, `stacked Korean signboards rendered as soft out-of-focus colour and letterform shapes`
- ⛔ **금지**: 화면 안 UI 텍스트, 문서·자막·안내문의 **읽히는 문단**, 브랜드 로고 — `no readable paragraphs, no UI text, no logos`
- 핵심 피사체 위에 **초점 맞은 글자를 올리지 않는다** (깨진 글자로 생성됨). 글자는 **배경·주변부·아웃포커스**에만 둔다.

**⑤ 촬영 문법 — 기록 사진 (v7.0 전면 교체)**

> 🚨 **교체 사유 (2026-10-01 #180 실측)**: 舊 ⑤는 「시간·빛 + 카메라·렌즈 + 얕은 심도 + 텍스처」를 요구했고, 그 결과 4장 모두 **잘 찍힌 광고 화보**로 나왔다. 독자가 '실제로 누가 가서 찍은 사진'으로 믿으려면 사진이 완벽하지 않아야 한다.

**표준 촬영 문장 — B 슬롯과 A 대체 프롬프트의 끝에 그대로 붙인다:**

```
bright, airy and inviting mood, clear blue sky with a few light clouds, gentle natural daylight, fresh true-to-life colours, cheerful everyday atmosphere, casual snapshot taken by a visitor on a recent smartphone, eye-level handheld framing with a very slightly tilted horizon, most of the scene in focus, everyday clutter such as a bin, a bike rack or a cooler box partly cut off at the edges of the frame
```

ℹ️ **(v7.1)** 앞 두 마디(`bright, airy and inviting mood …` ~ `cheerful everyday atmosphere`)가 무드 문장이다. v7.0의 `faint sensor noise` 는 뺐다 — 화면을 탁하게 만들고, 질감은 5-4 그레인이 맡는다.

- **(v7.1) 빛의 기본값은 맑은 낮이다.** 실내 장면은 `bright daylight through large windows`. **야간·해질녘·흐린 날은 글의 주제가 그 시간대일 때만**(야시장, 야경 크루즈 등) 쓰고, 그때도 **4장 중 최대 1장**, 불 켜진 가게·사람으로 화면을 밝게 채운다. 빈 무대·빈 거리·빈 객실 같은 **'부재'의 장면은 금지**한다 — 무겁고 쓸쓸해 보인다 (2026-10-02 사용자 평가).
- **금지어**: `cinematic` · `hyperrealistic` · `ultra realistic` · `8k` · `masterpiece` · `award-winning` · `dramatic lighting` · `studio lighting` · 카메라·렌즈 브랜드명(`Leica`, `Sony A7R V`, `85mm f/1.2` 등) · `the only bright accent`. 얕은 심도(`shallow depth of field`, `bokeh`)는 **음식·손 접사에서만** 허용한다.
- **구도**: 피사체를 정중앙에 두지 않는다. 프레임 가장자리에 사물(가로등, 쓰레기통, 가방, 다른 테이블)이 **잘려 들어오게** 둔다. 완벽한 대칭 금지. 사람은 잘리게 두지 않는다(아래 해부 조건과 충돌).
- **제외 조건 (v7.0 표준 세트)**: `no readable paragraphs, no UI text, no logos, no watermark, no 3d render, no illustration, no cinematic colour grading, no HDR look, no studio lighting, no moody dark tones, no posed model looking at camera, no stock photo look`
  **인물이 들어가는 컷에는 아래를 반드시 덧붙인다** — `complete natural human anatomy with no missing or cropped body parts, no headless figures, no floating clothing`
  ⚠️ 이 세트에 **`no people` 과 `no text` 는 들어 있지 않다.** 무인·무텍스트가 정말 필요한 정물 컷에서만 개별적으로 추가한다.
- **후처리**: 캡처 단계(5-4)에서 **약한 휘도 그레인(±5)** 을 입힌다. AI 특유의 매끈한 질감을 줄이는 마지막 단계다.

> 아래 예시는 모두 **한국 지표 2개 이상 + 사람의 흔적 또는 아웃포커스 한글**을 포함하도록 v4.1에서 다시 쓴 것이다. 舊 예시(무인·무텍스트 정물)는 Nowhere 테스트를 통과하지 못해 폐기했다.

> ⚠️ **(v7.0) 아래 예시들의 마지막 촬영 문장**(`Shot on …`, `cinematic`, `hyperrealistic`, `ultra realistic documentary …`, `the only bright accent …`, `shallow depth of field` 등)**은 舊 문법이다.** 장면·사건·한국 지표 묘사만 참고하고, 마지막 촬영 문장과 제외 조건은 ⑤의 v7.0 세트로 **바꿔 쓴다.**

**프롬프트 예시 (v7.1 — 밝은 무드 + 폰 스냅, 2026-10-02 실측 채택 수준):**

```
A festival registration tent on the lawn of a Han River park in Seoul on a bright sunny autumn afternoon. Under the white tent, a smiling young staff member in a festival vest hands a coral paper wristband across a folding table to a foreign visitor, both seen in three-quarter view at medium distance, relaxed natural expressions, not looking at the camera. On the table: a clipboard sign-up sheet, a small cash tray, a stack of printed schedules. Behind them, a short cheerful queue of friends chatting, a few holding takeaway coffees. A tall festival banner with Hangul lettering on the tent pole. In the background, the sunlit river, a long concrete bridge, grey apartment towers with large painted building numbers and bright yellow ginkgo trees. Bright, airy and inviting mood, clear blue sky, gentle natural daylight, fresh true-to-life colours, cheerful weekend atmosphere. Casual snapshot taken by a visitor on a recent smartphone, eye-level handheld framing, most of the scene in focus, a cooler box partly cut off at the edge of the frame, complete natural human anatomy, no readable paragraphs, no UI text, no logos, no watermark, no 3d render, no illustration, no cinematic colour grading, no HDR look, no moody dark tones, no posed model looking at camera
```

```
Banpo Hangang Park riverside in Seoul on a clear sunny autumn afternoon. On the wide Han River, three small round donut-shaped boats with striped parasols carry groups of friends drifting near the colourful Sebitseom floating islands, a white yacht motoring past. On the riverside lawn in the foreground, people sit on picnic mats; a young couple in three-quarter view laughs while unpacking convenience-store snacks and a cup of instant ramen, not looking at the camera. Across the river, grey and beige Korean apartment towers with large painted building numbers and the long low Banpo Bridge. Bright, airy and inviting mood, soft blue sky, gentle natural daylight, fresh true-to-life colours, cheerful weekend atmosphere. Casual snapshot taken by a visitor on a recent smartphone, eye-level handheld framing, most of the scene in focus, a bike rack partly cut off at the edge of the frame, complete natural human anatomy, no readable paragraphs, no UI text, no logos, no watermark, no 3d render, no illustration, no cinematic colour grading, no HDR look, no moody dark tones, no posed model looking at camera
```

> 같은 장면의 v6.1 산출(해질녘 빈 무대 + 뒷모습 2명)과 비교하면, 무드 문장과 ¾ 측면의 즐기는 사람 두 가지만으로 인상이 완전히 달라진다 (2026-10-02).

**프롬프트 예시 (Food 카테고리) — 지표: 스테인리스 반상기 + 반찬 + 소주병 + 자르는 손**

```
A boiling stone pot of kimchi-jjigae still bubbling hard, set on a scratched stainless steel table inside a cramped Korean tavern. Around it, six small side dishes in shallow white saucers, a lidded silver stainless rice bowl, and flat silver metal chopsticks resting on a paper napkin. A cold green soju bottle sweating with condensation and two small shot glasses beside it. A pair of hands enters the frame from the right holding kitchen scissors, cutting a strip of pork belly directly in the pot, hands only, no faces visible. Warm late afternoon window light rakes across the broth surface, blurred Hangul signage glowing faintly through the window behind. Shot on Sony A7R V with 90mm macro lens, eye-level close-up, cinematic shallow depth of field, hyperrealistic food photography capturing rising steam and the fine texture of red chili oil, no readable paragraphs, no UI text, no logos, no watermark, no 3d render, no anime style, no posed model looking at camera
```

**프롬프트 예시 (Travel 카테고리) — 지표: 간판 더미 + 플라스틱 스툴 + 전선 + 행인 실루엣**

```
A narrow alleyway in Euljiro, Seoul at blue hour, both walls stacked from ground to roofline with dense layered Korean signboard panels glowing in red, yellow and green neon, the lettering soft and out of focus so it reads as colour and letterform shapes rather than words. Tangled overhead power lines cross the strip of sky. Blue and orange plastic stools and a folding table sit outside a tiny restaurant, a corrugated metal shutter half rolled down next door. Two silhouetted figures walk away from the camera deeper into the alley, seen from behind, slightly motion blurred. The ground is wet and mirrors the neon. Dramatic blue hour lighting with warm gold neon highlights, shot on Leica M11 with 35mm f/1.4 lens, low-angle perspective showing strong leading lines into the alley, crisp metallic and concrete textures, ultra realistic documentary street photography, no readable paragraphs, no UI text, no logos, no watermark, no 3d render, no anime style
```

**프롬프트 예시 (Culture 카테고리) — 지표: 창호지 문살 + 기와 처마 + 작업하는 손**

```
An extreme close-up of two hands folding a colourful silk Bojagi wrapping cloth on the polished dark wood floor of a quiet hanok room, hands only, no faces visible, fingers pressing a sharp crease into the fabric. Detailed silk texture with subtle satin sheen and traditional patchwork seams. Behind them, a sliding paper screen door with a fine wooden lattice grid filters warm morning sunlight into soft geometric patches across the floor, and through the open doorway the upward curve of a tiled roof eave is visible against a pale sky. Shot on Fujifilm X-T5 with 35mm lens, shallow depth of field focused on the fingertips and the knot, warm and quiet mood, no readable paragraphs, no UI text, no logos, no watermark, no 3d render, no anime style
```

**프롬프트 예시 (Lifecycle 카테고리) — 지표: 돌상 오브젝트 + 한복 옷고름 + 아이 손**

```
A low three-quarter view across an elaborate Korean doljanchi first-birthday table, foreground filled with neat towers of pastel rainbow rice cakes on brass plates, a wooden thread spool, a calligraphy brush and a brass bowl arranged in a row on a richly embroidered silk cloth. At the edge of the frame a small child's hand in a bright hanbok sleeve with a long silk ribbon tie reaches toward the brush, hand only, no face visible, slight motion blur on the reaching arm. Soft diffused daylight from a large window rakes across the silk texture. Shot on Canon EOS R5 with 50mm f/1.2 lens, crisp focus on the symbolic objects with soft bokeh behind, cheerful vibrant mood, no readable paragraphs, no UI text, no logos, no watermark, no 3d render, no anime style
```

**프롬프트 예시 (v4.1 신설 — 대중교통·생활 장면, #137류 주제의 올바른 처리)**

舊 #137은 "텅 빈 지하철 객실"을 그려 Nowhere 테스트에 걸렸다. 같은 주제를 이렇게 쓴다.

```
Interior of a crowded Seoul metro car in the evening, shot down the length of the aisle. Rows of silver stainless bench seats on both sides, a block of bright pink priority seats clearly visible on the left with a printed pregnant-woman pictogram above them, blue triangular hanging strap handles swaying in rows, a wall-mounted route map panel and a small advertising screen glowing above the door. Standing passengers fill the middle of the car, all seen from behind or in profile, several of them motion blurred, faces not visible. One seated passenger's hands hold a sealed convenience-store rice triangle in its plastic film. Cool white LED ceiling light mixed with the warm glow of the ad screen, dark tunnel rushing past the tinted windows. Shot on Sony A7R V with 35mm lens, eye-level documentary perspective, crisp metal and fabric textures, ultra realistic street photography, no readable paragraphs, no UI text, no logos, no watermark, no 3d render, no anime style, no posed model looking at camera
```

**프롬프트 예시 (기기·시설 피사체 — 피사체 정확성 + v4.1 한국성 보강):**

기기 접사는 Nowhere 테스트에 걸리기 가장 쉬운 유형이다. **주변부에 한국 주거 지표(복도 창밖 아파트 동, 현관 단차, 벗어 둔 신발)와 조작하는 손을 반드시 함께 넣는다.**

```
A close-to-medium shot of a beige steel apartment entrance door in a Seoul apartment corridor, fitted with an authentic modern Korean digital door lock (Gateman/Samsung SDS style) — a tall vertical rectangular brushed-silver metal panel mounted flush on the door, a touch-sensitive numeric keypad glowing faintly blue in the upper section, a slim horizontal push-down lever handle integrated into the lower section of the same panel, absolutely no separate round doorknob. A hand enters from the right and presses the keypad, hand only, no face visible. Through the corridor window behind, out-of-focus grey concrete apartment towers with painted building numbers rise against a hazy sky. A pair of shoes sits on the raised threshold at the base of the door. Soft afternoon light casting gentle shadows across the door, shot on Sony A7R V with 50mm f/1.8 lens, eye-level composition centered on the lock panel, crisp brushed metal and matte painted steel texture, no readable paragraphs, no UI text, no logos, no watermark, no 3d render, no anime style
```

**프롬프트 예시 (v3.3 — 두 상태 비교형 히어로):**

글의 핵심이 'A일 때와 B일 때가 다르다'인 경우, 히어로는 **두 상태를 한 프레임에 나란히** 넣으면 썸네일만으로 주제가 읽힌다.

```
A clean straight-on wide photograph of two screens side by side on a low table in a Korean apartment living room, the floor a warm honey-toned ondol laminate with a floor cushion beside the table. On the left, a flat-screen television shows a scene in which one object is covered by a coarse grey pixelated mosaic patch, the individual mosaic squares clearly larger than the surrounding picture detail. On the right, a tablet propped on a stand shows the exact same scene completely sharp with no mosaic at all. Identical framing and identical colours on both screens so the single difference is obvious at a glance. Through the sliding balcony door behind, out-of-focus grey apartment towers and a laundry drying rack are visible. Soft diffused daylight, shot on Canon EOS R5 with 50mm f/1.2 lens, symmetrical eye-level composition, crisp screen glass and matte surface textures, no readable paragraphs, no UI text, no logos, no watermark, no 3d render, no anime style
```

ℹ️ **(v4.1)** 舊 버전은 "bright modern living room"이라 어느 나라 거실인지 알 수 없었다. **온돌 바닥재·좌식 쿠션·베란다 빨래건조대·아파트 동** 네 가지를 넣어 장소를 못 박았다.

**프롬프트 예시 (v3.4 — 두 상태 비교형 히어로, 실사 풍경형):**

화면·소품이 아니라 **풍경 자체가 두 상태**인 글에서는, 하나의 실제 장면 안에 두 상태가 공존하는 구도를 찾으면 합성 느낌 없이 대비가 만들어진다.

```
A high aerial drone photograph of a wide Korean expressway just outside Seoul on a public holiday morning, showing two opposite traffic states in one single frame. The outbound carriageway on the right side is completely jammed bumper to bumper with hundreds of cars crawling in every lane, stretching unbroken all the way to the horizon. The inbound carriageway on the left side of the same central barrier is almost totally empty, with only two or three lone cars on wide open asphalt. Identical road width and identical lighting on both sides so the contrast is obvious at a glance, a low concrete median barrier and green roadside trees separating them, clusters of tall grey Korean apartment towers and forested hills in the hazy background, blue-painted bus-only lane markings running along the inside edge of the jammed carriageway, soft early-autumn morning light, shot on Sony A7R V with 70mm lens, high three-quarter aerial perspective looking down the length of the road, crisp asphalt and car roof textures, ultra realistic documentary aerial photography, no readable paragraphs, no UI text, no logos, no watermark, no 3d render, no anime style
```

ℹ️ **(v4.1)** 이 구도는 **아파트 단지 + 파란 버스전용차선**이라는 지표가 이미 들어 있어 Nowhere 테스트를 통과한다. 원경 항공 컷은 지표를 크게 잡아야 썸네일에서 살아남는다.

**프롬프트 예시 (v4.1 — 두 상태 비교형 히어로, 정물 대비형 / #137 개선판):**

두 상태를 **같은 평면 위 두 개의 사물**로 놓으면 썸네일에서 가장 잘 읽힌다. 다만 정물 대비형은 배경이 비어 Nowhere가 되기 쉬우므로, **배경에 한국 지표와 사람의 흔적을 반드시 깔아 준다.**

```
A straight-on wide photograph of the interior of a Seoul metro train car, centered on a silver stainless steel bench seat with slim vertical dividers, and exactly two items placed side by side on that seat. On the left, a tall sealed transparent plastic cup of iced coffee with a domed lid and heavy condensation running down the cup. On the right, an open brown paper takeout bag with hot fried chicken spilling out of the top and faint steam rising from it. Identical lighting and identical framing on both items so the contrast between sealed-and-cold and open-and-hot is obvious at a glance. Behind the seat, a block of bright pink priority seats with a printed pictogram above them, a wall-mounted route map panel, vertical stainless grab poles and a row of blue triangular hanging strap handles. Further down the car, two standing passengers seen from behind, slightly motion blurred, faces not visible. Cool white LED ceiling lighting, dark tunnel rushing past the tinted windows. Shot on Sony A7R V with 35mm lens, eye-level symmetrical composition, crisp metal, plastic and paper textures, ultra realistic documentary photography, no readable paragraphs, no UI text, no logos, no watermark, no 3d render, no anime style, no posed model looking at camera
```

ℹ️ **(v4.1)** 2026-08-18 채택본은 이 프롬프트의 舊 버전(`No people at all` + 텅 빈 객실)으로 만들어졌고, 결과물은 도쿄·타이베이 지하철과 구분되지 않았다. **분홍 임산부 배려석·노선도 패널·뒷모습 승객** 세 가지를 추가한 것이 이 개정판의 핵심이다.

**이미지 3장의 역할 분담 (v4.1 개정):**

> (v7.0) 아래는 「무엇을 보여줄지」의 기준이다. **어떤 경로로 만들지는 3-0 슬롯 판정을 따른다** — 예: 이미지 1(실제 한국 공간)이 A 슬롯이면 무료 실사진으로 채운다.

- **이미지 1 (글 도입부)**: 글의 무대가 되는 **실제 한국 공간의 생활 장면** — 사람·간판·거리가 살아 있는 와이드 컷. 텅 빈 공간이 아니라 **쓰이고 있는 공간**을 그린다. 핵심 피사체는 이 안에도 정확한 형태로 들어가야 한다.
- **이미지 2 (글 중반)**: 핵심 소재의 클로즈업 — 음식 디테일, 문화 오브젝트, **행위 중인 손**. 한국 지표(스테인리스 식기·반찬·한복 소매 등)를 프레임 안에 반드시 포함한다.
- **이미지 3 (글 후반)**: 감성적 마무리 — 저녁빛, 계절감, 여운. **계절 지표(벚꽃·은행잎·단풍·장마)나 한강·아파트 스카이라인** 중 하나를 넣어 장소를 못 박는다.
- **(hasStockImg인 경우) 히어로 이미지**: 제목을 가장 직관적으로 시각화한 컷 — 썸네일에서 주제가 한눈에 읽히되, **한국 지표가 최소 2개 보여야 한다.** 썸네일 크기로 줄였을 때 "한국"이 안 읽히면 다시 만든다.

⚠️ **(v3.4) 히어로와 본문 이미지의 소재가 겹치지 않게 배분한다.** 히어로가 이미 A를 다뤘다면 본문 3장은 B·C·D를 맡는다. 같은 피사체가 두 번 나오면 글이 단조로워진다.

⚠️ **(v4.1) 4장의 '한국 지표'가 서로 달라야 한다.** 4장 모두 지하철 실내이거나 4장 모두 음식 접사면, 각각은 한국적이어도 글 전체는 단조롭다. 거리·실내·접사·계절 중 최소 3개 영역을 섞는다.

⚠️ **(v4.1) 3장 중 최소 1장에는 사람의 흔적(손·뒷모습·군중)이 들어가야 한다.** 전부 무인 정물이면 글이 박물관 도록처럼 보인다.

#### 3-4. 실물 이미지 사용 원칙 (v5.8 — 2026-08-28 전면 개정)

> 🚨 **개정 사유 (2026-08-28 사용자 지시)**: v5.7은 "글의 핵심이 화면 자체일 때만" 캡처를 허용해, **실물이 있는 글에 실물 이미지를 넣는 것 자체를 막아버렸다.** 방향이 반대였다. 이 루틴은 **Flow 생성 이미지만 써야 하는 루틴이 아니다.** 글에 실제로 존재하는 물건·서비스·회사·장소가 나오고 그 실물 이미지가 필요하다고 판단되면 **넣는다.** 생성은 기본값일 뿐 의무가 아니다.
>
> "웹 이미지를 쓰면 구글이 노출을 안 시켜준다"는 우려는 **사실이 아니다.** 구글에 중복·스톡 이미지에 대한 랭킹 페널티는 없다. 중복본이 **구글 이미지 검색에서 대표 1개만 노출**될 뿐, 웹 검색 순위와는 무관하다.

**① 규칙은 세 줄이다**

1. **공식 출처에서 직접 가져온 이미지는 그냥 쓴다** — 제조사 프레스킷·미디어킷, 공식 사이트·공식 앱 화면 캡처, 공식 SNS·유튜브 채널 이미지, 맥락 안에 들어간 로고.
2. **아마존 제품 이미지는 핫링크만 쓴다.** 다운로드해 WP 미디어에 올리지 않는다 (제휴 약관 위반 → 계정 정지 리스크). `srcset` 도 붙이지 않는다.
3. **출처를 모르는 이미지는 쓰지 않는다.** 구글 이미지 검색 결과, 타인 블로그·유튜버가 찍은 사진, 워터마크 스톡. **이것이 유일한 실질 위험선이다** (Getty·AFP 계열의 자동 탐지 청구).

**② 최소 실무 조건 2개**

- figcaption에 **출처 + 확인일(`Captured YYYY-MM-DD` 또는 `Source: 브랜드 프레스킷, YYYY-MM-DD`)** 을 병기한다. **한국어 화면이면 figcaption에 영문 한 줄 요약도 함께 적는다** (KoreaPlug 독자는 한글을 읽지 못한다).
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
- 따라서 `genCount = min(3 - deco, 5 - evidence - deco)` 가 자동 적용된다. **실물 1장을 넣으면 생성이 1장 줄어든다.** 총량 상한 5장은 그대로 유지한다.
- 아마존 핫링크는 WP 미디어가 아니라 분류기에 안 잡힌다. 총량 감각에는 포함해 관리한다.
- **캡처는 전체 페이지 통짜로 넣지 않는다.** 설명에 필요한 영역만 크롭하고, 크롭 후 폭이 **600px 미만이면 쓰지 않는다**(본문 표시폭에서 뭉개진다). 확대 보간 금지.
- 히어로(대표이미지)는 **제품 글이면 제품 공식 이미지**, 그 외에는 생성 이미지를 쓴다. **UI 스크린샷은 히어로로 쓰지 않는다** — 제목 오버레이와 겹쳐 읽히지 않고 썸네일 클릭률이 낮다.

**⑤ 보고**

STEP 8 보고에 실물 이미지별로 ⓐ 조달 경로(프레스킷 / 공식 캡처 / 공식 채널 / 아마존) ⓑ 출처 도메인 ⓒ 확인일 ⓓ **개인정보 노출 없음 확인** 을 남긴다. 판단이 애매하면 넣지 말고 보고에만 적어 사용자 판단을 받는다.

---

#### 3-5. 무료 실사진 조달 — A 슬롯 (v7.0 신설)

> 실재하는 장소를 다루는 글에서 **가장 사진 같은 이미지는 진짜 사진**이다. 장소 오인(2026-09-08 설악산 → 황산 사고)도 원천 차단된다. 단, KoreaPlug는 애드센스·제휴 수익 사이트이므로 **상업적 이용과 변경(크롭·WebP 변환)이 허용된 라이선스만** 쓴다.
> 3-4(공식 출처 = 증빙)와 다르다. 3-4는 제품·화면·요금표처럼 **사실을 증명하는 이미지**이고, 이 절은 **장소의 모습을 보여주는 데코 사진**이다.

**① 허용 라이선스 — 이 목록 밖은 전부 금지**

| 출처 | 허용 | 금지 |
|---|---|---|
| 공공누리(KOGL) | **제1유형**(출처표시만 하면 상업·변경 가능) | 제2유형(상업 금지) · 제3유형(변경 금지) · 제4유형 |
| Wikimedia Commons | **CC0 · Public domain · CC BY · CC BY-SA** | CC BY-NC · CC BY-ND · Fair use · 라이선스 미표기 |
| 그 외 | — | 구글 이미지 검색 결과, 블로그·SNS 사진, 워터마크 스톡, 유료 스톡, Unsplash(분류기가 스톡 교체 대상으로 잡는다) |

라이선스는 **사진 개별 페이지에서** 확인한다. 같은 사이트라도 사진마다 유형이 다르다. 확인하지 못하면 쓰지 않는다.

**② 어디서 찾나 (우선순위)**

1. **Wikimedia Commons API** — 라이선스·저작자·원본 크기를 기계적으로 받을 수 있고, `upload.wikimedia.org` 가 CORS를 허용해 **WP 탭에서 바로 fetch** 된다. 자동화에 가장 적합하다.
2. **한국관광공사(포토코리아·한국관광 콘텐츠랩)·공공누리 포털·지자체 사진** — 한국 장소 커버리지가 가장 넓다. 사진 페이지의 공공누리 마크가 **제1유형**인지 눈으로 확인한다.

Wikimedia 검색 (WP media-new 탭 `javascript_tool`, 1회 호출):

```javascript
const q = 'Banpo Hangang Park';   // 영문 장소명. 결과가 부족하면 한글명(반포한강공원)으로 재시도
const api = 'https://commons.wikimedia.org/w/api.php?action=query&format=json&origin=*'
  + '&generator=search&gsrnamespace=6&gsrlimit=20&gsrsearch=' + encodeURIComponent(q)
  + '&prop=imageinfo&iiprop=url|size|extmetadata&iiurlwidth=1600';
const d = await fetch(api).then(r => r.json());
window._wm = Object.values((d.query || {}).pages || {}).map(p => {
  const ii = p.imageinfo[0], m = ii.extmetadata || {};
  const v = k => ((m[k] || {}).value || '').replace(/<[^>]*>/g, '').trim();
  return {title: p.title, w: ii.width, h: ii.height, thumb: ii.thumburl, page: ii.descriptionurl,
          lic: v('LicenseShortName'), artist: v('Artist').slice(0, 60), date: v('DateTimeOriginal').slice(0, 10)};
}).filter(x => x.w >= 1600 && x.w / x.h >= 1.3 && /^(CC0|Public domain|CC BY(-SA)? [\d.]+)/i.test(x.lic));
window._wm.map((x, i) => i + ' ' + x.title.slice(5, 60).replace(/[?&=]/g, ' ') + ' | ' + x.w + 'x' + x.h + ' | ' + x.lic + ' | ' + x.date).join('\n')
```

- 후보는 **이미지를 직접 보고** 고른다 (제목만 보고 고르지 않는다). 후보 썸네일 URL을 탭에 띄워 원본 스크린샷 1장씩 본다 (scale 없이)
- **촬영 시기**를 본다 — 철거·리모델링 전 사진, 다른 계절 사진(가을 축제 글에 벚꽃) 금지. `date` 가 비어 있으면 화면 속 간판·차량으로 판단한다
- **식별 가능한 사람 얼굴이 크게 나온 사진은 쓰지 않는다** (초상권). 원경 군중은 무방
- 원본 폭 **1600px 이상**만 쓴다 (16:9 크롭 후 1226px 확보). **확대 보간 금지**
- 장소 오인 테스트(3-2B ⑤)는 실사진에도 적용한다 — 같은 이름의 다른 장소·다른 지점 사진을 집지 않았는지 본다

**③ 가공·업로드**

**CORS 허용 호스트(Wikimedia 등)** — WP media-new 탭에서 바로 처리한다 (postMessage 불필요):

```javascript
const K = 0, slot = 'SLOT', slug = 'SLUG', ALT = 'ALT', CREDIT = 'CREDIT';   // slot = '1'|'2'|'3'|'hero'
const src = window._wm[K].thumb;
const bmp = await createImageBitmap(await fetch(src, {mode: 'cors', credentials: 'omit'}).then(r => r.blob()));
const W = 1226, H = 768, r = Math.max(W / bmp.width, H / bmp.height);
if (r > 1) throw new Error('too small — 다른 후보');                       // 확대 금지
const sw = W / r, sh = H / r, sx = (bmp.width - sw) / 2, sy = (bmp.height - sh) / 2;   // 16:9 중앙 크롭
const c = document.createElement('canvas'); c.width = W; c.height = H;
c.getContext('2d').drawImage(bmp, sx, sy, sw, sh, 0, 0, W, H);
const blob = await new Promise(res => c.toBlob(res, 'image/webp', 0.86));
const name = 'koreaplug-photo-' + slug + '-' + slot + '.webp';
const fd = new FormData(); fd.append('file', blob, name);
const j = await fetch('/wp-json/wp/v2/media', {method: 'POST', headers: {'X-WP-Nonce': window._nonce}, body: fd}).then(r => r.json());
await fetch('/wp-json/wp/v2/media/' + j.id, {method: 'POST', headers: {'X-WP-Nonce': window._nonce, 'Content-Type': 'application/json'},
  body: JSON.stringify({alt_text: ALT, caption: CREDIT})});
(window._uploadedIds = window._uploadedIds || []).push({id: j.id, url: j.source_url, alt: ALT, tag: name});
(window._caps = window._caps || {})[slot] = CREDIT;
'photo ' + slot + ' -> ' + j.id + ' ' + Math.round(blob.size / 1024) + 'KB'
```

- 중앙 크롭이 피사체를 자르면 `sx`·`sy` 를 손으로 조정한다 (예: 하늘이 많으면 `sy` 를 아래로)
- **CORS 미허용 호스트(공공누리 사이트 등)**: 그 이미지의 **직접 URL을 새 탭으로 열면** 페이지와 이미지가 동일 출처가 되어 canvas taint가 없다. 그 탭에서 같은 크롭을 하고, `window.open('https://koreaplug.com/wp-admin/media-new.php')` → STEP 6의 postMessage 리스너 경로로 올린다 (Flow와 같은 방식)
- 실사진에는 **그레인을 넣지 않는다.** 이미 진짜다

**④ 출처 표기 — 라이선스 의무다**

figcaption을 `Photo:` 로 시작하는 아래 형식으로 **반드시** 넣는다. 빠지면 저장 금지(7-2.9 `photoCap` 검증).

```
Photo: {저작자} / {출처}, {라이선스}
```

- 공공누리: `Photo: Korea Tourism Organization, KOGL Type 1`
- Wikimedia: `Photo: {Artist} / <a href="{page}">Wikimedia Commons</a>, <a href="{라이선스 URL}">CC BY-SA 4.0</a>` — CC BY·CC BY-SA는 원본 페이지와 라이선스 링크를 함께 건다. 크롭·변환한 경우 `, cropped` 를 덧붙인다
- CC0·PD도 저작자를 적는다 (의무는 아니지만 신뢰도가 오른다)

**⑤ 분류·총량**

- 파일명 `koreaplug-photo-{slug}-{n}.webp` → STEP 2 분류기 ④단계에서 **데코**로 계산된다. 증빙(`evidence-*`)이 아니다
- Draft 루틴의 증빙 캡처가 이미 같은 장소를 보여줬다면 A 슬롯은 다른 지점·각도로 바꾼다

---

#### 3-6. Claude 모션 그래픽 — C 슬롯 (v7.0 신설)

> 설명 컷은 **사진일 필요가 없다.** Claude는 실사 이미지를 생성하지 못하지만, **코드로 그린 그래픽은 글자·숫자가 깨지지 않고 본문 수치와 정확히 일치**한다. 생성 이미지가 원리적으로 못 하는 일이다. 비용도 0원이다 (클라우드 작업공간의 Chromium·ffmpeg 사용).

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

**③-HF HyperFrames 템플릿 경로 (v7.3 · ① 표의 '요금 비교'·'절차' 슬롯만 · 실패하면 그 슬롯은 ③ canvas 경로)**

'요금 비교'와 '절차(예약 → 현장 접수)' 슬롯은 `scene.html` 을 짜지 않고 HyperFrames 템플릿(`stat_bars`·`steps_flow`)에 값만 넣어 렌더한다. 템플릿은 ② 규칙을 이미 지킨다 — 1226×768 · 24fps · 7.4초(마지막 2초 정지) · 배경 `#f6f4ef` · 글자 `#1d232b`·`#6b7280` · 강조 `#c2410c` · 범주 `#2f7d5b`·`#2b6cb0` · 그림자·그라데이션·3D 없음 · 움직임은 나타나기·채워지기·강조 테두리만(튕김·회전·깜빡임 없음) · 1226 폭 기준 최소 30px(788 표시 폭에서 약 19px) · `kp` 테마는 숫자 올라가기를 쓰지 않는다(본문에 없는 숫자를 만들지 않는다).

1. 값 파일 `hfN.json`:
   - 요금 비교 → `stat_bars`: `{"theme":"kp","title":"English title","subtitle":"Adult ticket, weekday","items":[{"label":"On-site counter","value":31000,"text":"₩31,000","tone":"neutral"}],"highlight":번호,"badge":"Cheapest","source":"Source: …, checked YYYY-MM-DD"}`
   - 절차 → `steps_flow`: `{"theme":"kp","title":"…","steps":[{"label":"…","sub":"…"}],"warn":번호,"warn_text":"Foreigners get stuck here","source":"Source: …, checked YYYY-MM-DD"}`
   - 글자는 영어, 한국 고유명사는 로마자(필요하면 한글 병기 — Pretendard 로 렌더). 숫자·날짜·요금은 본문 raw 에서 그대로 복사한다. `value` 는 막대 길이만 정한다.
2. 렌더 (Bash 도구 `timeout` 은 **600000ms** 로 지정 — 첫 실행은 npm 내려받기가 겹친다):
```bash
D=/tmp/kp_motion_SLUG && mkdir -p $D && cd $D
(test -d hfkit || git clone -q --depth 1 https://github.com/leejc0404/blog hfkit) && K=hfkit/tools/hf
timeout 300 python3 $K/hf_render.py stat_bars hfN.json koreaplug-motion-SLUG-N.mp4 --size 1226x768 --poster koreaplug-motion-SLUG-N-poster.webp; echo "exit=$?"
# ⑥ 정지 그래픽이면: timeout 300 python3 $K/hf_render.py stat_bars hfN.json koreaplug-motion-SLUG-N.webp --size 1226x768
```
   - 2026-10-08 클라우드 실측: 7.4초 MP4 292KB · 포스터 39KB · 렌더 14초(첫 실행은 npm 내려받기로 1~2분 더). 파일명이 ③과 같아 ④ 업로드·⑤ 마크업·STEP 2 분류가 그대로 맞는다
   - 용량이 600KB 를 넘으면 그 슬롯은 ③ canvas 경로로 만든다
3. ⛔ **업로드 전 `Read` 로 프레임 3장(시작 0.5초·중간·포스터)을 직접 본다** — ③과 같은 기준(글자 겹침·잘림·오타·숫자 대조). **통과한 뒤에만** ④ 업로드 폴더에 넣는다: `mkdir -p /mnt/user-data/outputs/kp_motion && cp koreaplug-motion-SLUG-N* /mnt/user-data/outputs/kp_motion/`
4. **종료코드 2 · 시간 초과 · 3에서 걸림** → 그 슬롯만 ③ canvas 경로로 처음부터 만든다. 같은 슬롯에서 HF 를 다시 시도하지 않는다. STEP 8 에 사유 한 줄.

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
- 용량 목표 **600KB 이하** (2026-10-02 실측: 7초 104KB). 넘으면 `-crf 30`
- ⛔ **업로드 전 `Read` 로 프레임 3장(시작·중간·마지막)을 직접 본다.** 글자 겹침·잘림·오타를 여기서 잡는다. 2026-10-02 시험 렌더에서 행 라벨(`ON THE WATER`)이 위 칸과 겹친 것을 이 단계에서 발견했다
- 렌더 실패(Chromium·ffmpeg 오류)면 마지막 프레임을 정지 WebP로 대체하거나(⑥), 슬롯을 B로 바꾼다. 유료 대안으로 우회하지 않는다

**④ WP 업로드 — `file_upload` 경로 (postMessage 불필요)**

`mcp__claude-in-chrome__file_upload` 는 세션 outputs 폴더(`/mnt/user-data/outputs/…`)의 파일을 브라우저의 파일 입력에 넣는다 (2026-10-02 실측: 104,119바이트 그대로 전달).

1. WP media-new 탭에 **전용 파일 입력을 직접 만든다**:
```javascript
const i = document.createElement('input'); i.type = 'file'; i.multiple = true;
i.setAttribute('aria-label', 'kp motion picker'); i.style.cssText = 'position:fixed;top:120px;left:20px;z-index:99999';
document.body.appendChild(i); 'added'
```
2. `find` 로 **`kp motion picker`** 라벨을 정확히 지정해 ref를 얻는다. ⛔ WP 기본 `업로드` 버튼(plupload 입력)을 잡으면 **즉시 미디어 라이브러리에 자동 업로드**된다 — 2026-10-02 `find` 가 일반 질의에 이 버튼을 먼저 돌려줬다. 반환된 요소 이름이 `kp motion picker` 인지 확인하고 넣는다
3. `file_upload` 로 mp4와 poster 두 파일을 한 번에 넣는다
4. 같은 탭에서 REST로 올린다:
```javascript
const i = document.querySelector('input[aria-label="kp motion picker"]'), out = [], ALT = 'ALT';
for (const f of i.files) {
  const fd = new FormData(); fd.append('file', f, f.name);
  const j = await fetch('/wp-json/wp/v2/media', {method: 'POST', headers: {'X-WP-Nonce': window._nonce}, body: fd}).then(r => r.json());
  if (!j.id) { out.push(f.name + ' FAIL ' + JSON.stringify(j).slice(0, 120)); continue; }
  await fetch('/wp-json/wp/v2/media/' + j.id, {method: 'POST', headers: {'X-WP-Nonce': window._nonce, 'Content-Type': 'application/json'},
    body: JSON.stringify({alt_text: ALT})});
  (window._uploadedIds = window._uploadedIds || []).push({id: j.id, url: j.source_url, alt: ALT, tag: f.name});
  out.push(f.name + ' -> ' + j.id);
}
i.remove(); out.join(' | ')
```
5. 모션 슬롯의 figcaption 한 줄을 `window._caps[n]` 에 넣는다 (예: `Mon–Thu, only the boat programs run.`)

- STEP 6 리스너 탭과 **같은 media-new 탭**을 써도 된다. 두 경로 모두 `window._uploadedIds` 에 쌓인다

**⑤ 삽입 마크업** — STEP 7의 `_buildSlot` 이 아래 형태를 만든다:

```html
<figure class="kp-motion" style="margin:20px 0">
  <video src="MP4_URL" poster="POSTER_URL" width="1226" height="768" autoplay muted loop playsinline preload="metadata"
         aria-label="ALT" style="width:100%;height:auto;display:block;border-radius:8px;"></video>
  <figcaption>한 줄 설명</figcaption>
</figure>
```

- `muted` + `playsinline` 이 없으면 모바일에서 자동재생되지 않는다
- 같은 정보가 본문 텍스트·표에도 있어야 한다 (모션만으로 정보를 전달하지 않는다 — 접근성·검색)

**⑥ 정지 그래픽 대체** — 움직임이 의미 없는 정보(단일 비교 1장 등)는 마지막 프레임만 `koreaplug-motion-{slug}-{n}.webp` 로 올려 일반 이미지처럼 삽입한다 (`srcset` 적용).

---

#### 5-1. 생성 설정 확인 (v5.6 / v6.0 — 매 실행 필수. '최초 1회'로 끝내지 않는다)

⛔ **① 에이전트 토글 상태를 눈으로 확인한다. 이것이 가장 먼저다.**

입력창 좌하단 `에이전트` 칩이 **밝은 배경 = ON**, **어두운 배경 = OFF** 다. ON이면 클릭해 끄고, **scale 없는 원본 스크린샷**으로 **어두워진 것을 확인한 뒤** 진행한다 (v6.0: `zoom` 금지 — STEP 5 상단 참조).

> 🚨 **2026-08-26 실측**: 토글 ON 상태로 제출한 히어로 프롬프트가 별도 채팅 세션(`제목 없는 세션`)으로 넘어가 재해석됐고("I'm going to generate 2 images based on your detailed description…"), **2장 모두 `실패`** 로 끝났다. 세션 패널이 그리드를 덮어 **실패 사실을 즉시 알아채지도 못했다.** 舊 지침은 "에이전트를 쓰지 않는다"고만 적고 **상태 확인 절차가 없었다** — 그래서 켜져 있는 줄 모른 채 제출했다.
> 복구: 세션 패널 우상단 `✕` 로 닫으면 그리드가 돌아온다. 실패분은 WP에 올라가지 않으므로 삭제 대기 항목이 아니다.

⛔ **② 설정 칩을 열어 4개를 모두 확인한다. 기본값이 바뀌어 있다.**

설정 칩은 입력바 우측의 **`설정 트리거`**(aria-label) 버튼이다. 좌표 대신 아래로 연다:

```javascript
Array.from(document.querySelectorAll('button')).find(b => (b.getAttribute('aria-label')||'') === '설정 트리거').click(); 'opened'
```

- 모드: **이미지** (동영상 아님)
- 비율: **16:9**
- 장수: **x2** — 기본값은 실행마다 **x1** 으로 돌아가 있었다 (2026-08-26·09-04 두 번 모두). 칩이 `x1 x2 x3 x4` 로 붙어 있어 **x3를 잘못 누르기 쉬우니** 재확인
- 모델: **Nano Banana Pro** (v7.2, 2026-10-03 사용자 지시) — 기본값이 **매번 다르다**(2026-08-26 `Nano Banana 2 Lite`, 2026-09-04 `Nano Banana Pro`). 드롭다운 `Nano Banana Pro / Nano Banana 2 / Nano Banana 2 Lite` 중 **맨 위 `Nano Banana Pro`** 를 고른다.
- **(v7.2) 크레딧 폴백**: Pro·x2 선택 후 설정 패널·입력바에 **크레딧 차감(소모 크레딧 수·잔여 크레딧 경고 등)** 이 표시되면, 그 실행에 한해 **`Nano Banana 2`(가운데)·x2** 로 내려가 진행한다 (NB2·x2는 0크레딧 확인, 2026-08-18·10-01). 폴백 사실과 표시된 크레딧 문구를 STEP 8 보고에 **반드시** 남긴다. 다음 실행은 다시 Pro부터 시도한다
- **(v6.0) 「저장」 버튼은 없다.** 칩을 고르는 즉시 반영된다. 舊 v5.6의 "저장을 누르지 않으면 반영되지 않는다"는 現 UI에 해당하지 않는다 — 저장 버튼을 찾느라 호출을 낭비하지 않는다

확인 후 입력바에 **`Nano Banana Pro ▭ x2`**(폴백 시 `Nano Banana 2 ▭ x2`)가 표시되면 정상이다. 이 표시가 5-2 제출 전 마지막 관문이며, **유일한 반영 확인 수단**이다. 스크린샷 대신 아래 한 줄로도 읽을 수 있다:

```javascript
(Array.from(document.querySelectorAll('button')).find(b => (b.getAttribute('aria-label')||'') === '설정 트리거')||{}).textContent
// → (v7.2) 'Nano Banana Pro…x2' 면 정상. 'Lite'·'x1' 이 보이거나, 폴백 사유 없이 'Nano Banana 2' 면 다시 연다
```

설정 패널은 입력창을 클릭(또는 `.focus()`)하면 닫힌다.

#### 5-3. 채택본 선택 (v4.2 — 그리드 스크린샷 1장으로 판정)

⛔ **에디터 뷰에 들어가지 않는다.** 후보를 하나씩 클릭해 여는 것이 舊 실행에서 20회 왕복을 잡아먹은 원인이다.
그리드는 **최신순**이라 방금 만든 8장이 맨 앞에 온다. 뷰포트가 넓으면 스크린샷 **한 장에 모든 후보가 나란히 보이므로** 그 화면에서 바로 판정한다.

🖥️ **(v6.0) 뷰포트가 좁아 그리드가 2열이면 — 행 단위로 스크롤해 찍는다.** 2026-09-04 실측: 941×450 고착 상태에서 그리드가 2열(카드 폭 439px)이 되어 스크린샷 1장에 **프롬프트 1개분(2장)** 만 들어왔다. 이때는 스크롤을 좌표로 하지 말고 DOM으로 행 첫 카드를 맨 위에 붙인 뒤 찍는다. 행 순서는 **최신 제출 → 오래된 제출**이므로 `0·1 = 마지막 제출(히어로가 아니라 4번째로 보낸 것)` 임에 주의한다.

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

스크린샷이 `Page.captureScreenshot timed out` 으로 끊기면 **같은 스크린샷을 단독으로 1회 재호출**한다 (2026-09-04 실측: 재호출은 매번 성공). 배치가 중간에 멈추면 남은 행부터 새 배치로 이어 간다.

🚨 **(v5.9) 판정은 스크린샷으로 끝내는 것이 원칙이다. `computer: zoom` 을 습관적으로 쓰지 않는다.** (v6.0: `scale` 옵션도 같은 고착을 일으키므로 **scale 없이** 찍는다.)
2026-08-31 실측: zoom 1회 호출로 Flow 탭 뷰포트가 **1920×919 → 807×227로 고착**됐고(`outerWidth` 는 1920 그대로, `innerWidth` 만 807), 그 결과 **그리드 lazy load가 6장에서 멈춰 히어로 후보 2장 중 뒤쪽을 끝내 보지 못했다.** `resize_window`·`scrollIntoView`·`scrollTop`·`computer: scroll` 어느 것으로도 복구되지 않았다. 이후 zoom 호출은 `Region exceeds viewport boundaries (807x227)` 처럼 **직전 zoom 결과 이미지 크기**를 뷰포트로 보고하며 연쇄 실패했고, `Page.captureScreenshot timed out` 도 같은 구간에서 3회 났다.
- 세부가 필요하면 먼저 **scale 없는 원본으로 다시 찍는다.** 0.3~0.5로 찍었다면 그것만으로 판정이 안 되는 게 당연하다.
- 그래도 안 되면 zoom을 쓰되 **한 번에 필요한 카드를 모두 포함하는 넓은 영역 1회**로 끝낸다. 카드마다 한 번씩 부르지 않는다.
- zoom `region` 은 **`[x0, y0, x1, y1]`** 이며 좌표계는 **뷰포트(=`innerWidth`×`innerHeight`)** 기준이다. 스크린샷 이미지 픽셀 기준이 아니다.

**뷰포트 고착 감지·복구 (zoom을 썼다면 반드시 확인한다)**

```javascript
'vp:' + innerWidth + 'x' + innerHeight + ' out:' + outerWidth + 'x' + outerHeight
```

- `vp` 와 `out` 의 폭 차이가 크면(예: `vp:807` / `out:1920`) **고착 상태다.**
- ⛔ **캡처(5-4) 전이라면**: 프로젝트 URL로 **재이동**한다. 이것이 유일하게 확인된 복구 방법이다. 이 시점엔 `window._img*` 가 아직 없으므로 재이동해도 잃을 것이 없다.
- ⛔ **캡처 후라면**: **재이동 금지.** `window._img*` 가 전부 날아간다. 고착된 채로 STEP 6 업로드까지 마치고, 다음 라운드 시작 시 재이동으로 복구한다.
- 고착 상태에서 그리드가 6장만 로드된 경우, 그 6장 안에 채택본이 다 들어 있으면 그대로 진행해도 된다. **부족하면 재이동 후 5-2 결과물을 다시 확인한다** (생성물은 서버에 남아 있으므로 재생성은 필요 없다).

아래 기준으로 각 프롬프트의 2장 중 1장을 고른다.

- 핵심 피사체가 **실제 한국 형태**와 일치하는가 (STEP 3-2 기준)
- 🚨 **(v4.1) Nowhere 테스트**: 이 사진에서 한국 지표를 지우면 다른 나라 사진이 되는가? **그렇다면 둘 다 탈락**이다. 채택하지 말고 3-3 ②의 지표 표에서 요소를 더 뽑아 프롬프트를 다시 쓴다.
- 🗺 **(v6.1) 장소 오인 테스트 — 실재 장소가 나오는 글은 이것을 Nowhere 테스트와 함께 본다.** "이 사진을 **다른 나라 여행 기사**에 넣어도 아무도 이상하게 여기지 않는가?" 그렇다면 **탈락**이다. 예뻐도 채택하지 않는다. 2026-09-08 #154 실측: 설악산 히어로 2장이 **중국 황산 사진과 구분되지 않았고**, Nowhere 테스트는 통과했다(침봉·안개·소나무가 "어딘가"로는 충분했기 때문). 탈락 시 3-2B ⑤의 3단계로 돌아가 **그곳에만 있는 지리적 사실**(설악=원경의 동해와 속초 시내)을 넣어 다시 만든다.
- 🚨 **(v4.1) 썸네일 테스트**: 이미지를 손톱만 하게 줄여도 "한국"이 읽히는가? 지표가 원경에만 흐릿하게 있으면 썸네일에서 사라진다.
- 글 제목을 아는 독자가 봤을 때 "글 내용과 맞는 이미지"라고 느낄 것인가
- 왜곡된 손·깨진 글자·서구식 형태 등 이상 요소가 없는가. **글자가 초점 안에 들어와 깨졌다면 탈락** — 배경·아웃포커스로 밀어 다시 만든다
- 🩻 **(v5.3) 해부 검사 — 인물이 있는 후보는 이것을 먼저 본다.** 머리·목·팔·다리 중 **없는 부위가 있는가?** 옷만 있고 그 안이 비어 있는가? 손가락이 6개인가? **하나라도 해당하면 즉시 탈락**이며, 다른 기준이 아무리 좋아도 채택하지 않는다. 후보 2장이 모두 걸리면 3-3 ③의 「몸통이 보이는 인물」 형식으로 수정 재생성한다. 그리드 썸네일에서 인물이 작아 판별이 어려우면 **scale 없는 원본 스크린샷을 먼저 다시 찍고**, 그래도 판별이 안 될 때만 zoom을 쓴다. **(v5.9) zoom은 인물이 있는 카드들을 한 번에 담는 넓은 영역으로 1회만** 부르고, 호출 후 위의 뷰포트 고착 검사를 반드시 돌린다 — 이 항목은 확대 비용을 감수할 가치가 있지만, 고착되면 남은 후보를 못 보게 되므로 순서를 지킨다.
- **둘 다 부적합할 때만** 잘못된 부분을 물리적으로 더 명시한 **수정 프롬프트**로 재생성한다 (동일 프롬프트 재전송 금지). 수정 1회 후에도 어긋나면 해당 이미지 건너뜀.

ℹ️ 2장 중 고르는 구조라 舊 루틴의 "재시도 1회" 규정이 실제로 발동할 일은 거의 없다.

### STEP 7.5: 최종 육안 검증 (필수)

저장 후 **프론트엔드 프리뷰**(`https://koreaplug.com/?p=POST_ID&preview=true`)를 열고 **스크롤하며 삽입된 이미지 전부를 스크린샷으로 확인**한다.

**(v3.4) 먼저 기계 검증을 돌려 수치를 확보한다:**

```javascript
const H = document.documentElement.scrollHeight;
const imgs = Array.from(document.querySelectorAll('article img, .entry-content img')).filter(i => i.naturalWidth > 300);
imgs.map(i => i.src.split('/').pop().split('?')[0].replace('koreaplug-SLUG', 'KP').slice(0, 30)
  + ' nw' + i.naturalWidth + ' @' + Math.round((i.getBoundingClientRect().top + window.scrollY) / H * 100) + '%').join('\n')
 + '\n--- TOC:' + document.querySelectorAll('#ez-toc-container, .ez-toc-container').length
 + ' h2:' + document.querySelectorAll('article h2').length
 + ' tables:' + document.querySelectorAll('article table').length
 + ' broken:' + Array.from(document.querySelectorAll('article img')).filter(i => i.complete && i.naturalWidth === 0).length
```

- **TOC 컨테이너가 정확히 1개**인가? (2개면 본문에 목차가 박제된 것 — STEP 3-1 복구 절차 필요)
- 이미지가 **본문 전체에 고르게 퍼져 있는가?** 히어로 없는 글은 대략 10~15% / 45% / 70%, 히어로 있는 글은 0% / 30% / 50% / 65% 부근
- `broken` 이 0인가? 모든 `nw`(naturalWidth)가 정상인가? (v4.0 Flow 산출물은 원본 `1226`)
- 🖼️ **(v5.4) 브라우저가 실제로 축소본을 골랐는가?** 아래를 돌려 `currentSrc` 가 **`-1024x641` 또는 `-768x481`** 이면 정상이고, 전부 **`full`(접미사 없음)** 이면 `srcset` 이 안 먹은 것이다. 본문 아래쪽 이미지는 `lazy` 라 **스크롤해야 로드된다** — 스크롤 후 다시 측정한다.
- 🚨 **(v5.9) 이 srcset 측정은 반드시 `loading` 속성을 건드리기 전에 한다.** 순서가 뒤집히면 측정 자체가 무의미해진다.
  - `lazy` 이미지가 `scrollIntoView` 만으로 끝내 로드되지 않는 경우가 있다 (2026-08-31 실측: 3장 모두 `complete:false` / `naturalWidth 0` 유지). 이때 `i.setAttribute('loading','eager')` 로 강제 로드하면 확인은 되지만, **레이아웃 확정 전에 로드가 시작돼 브라우저가 `full` 을 고르므로 `currentSrc` 검증 결과가 오염된다.**
  - 권장 순서: ⓐ 자연 스크롤(`window.scrollTo` 를 500px 단위로 훑기)로 로드를 유도해 **먼저 `currentSrc` 를 측정**하고, ⓑ 그래도 로드되지 않은 것이 있으면 그때 `eager` 로 바꿔 **깨짐 여부만** 확인한다. ⓑ 단계의 `currentSrc` 는 판정 근거로 쓰지 않는다.
  - `eager` 강제 후 `naturalWidth` 가 원본 1226이 아닌 값(예: 1920)으로 보고되는 일이 있으나, 이는 측정 시점 문제이므로 **`broken 0` 과 육안 확인으로 갈음**한다.

```javascript
const g = Array.from(document.querySelectorAll('article img')).filter(i => /koreaplug-/.test(i.src));
g.map(i => i.currentSrc.split('/').pop().split('?')[0].replace(/^koreaplug-/, '~').replace(/[^A-Za-z0-9.\-~]/g, '')
  + ' disp' + Math.round(i.getBoundingClientRect().width)
  + ' srcset' + ((i.getAttribute('srcset') || '').split(',').length) + '개'
  + ' ' + (i.getAttribute('loading') || 'NONE')).join('\n')
 + '\n--- full받은수:' + g.filter(i => !/-\d+x\d+\.webp$/.test(i.currentSrc.split('?')[0])).length + ' (히어로 1장만 정상)'
```
- 🎞 **(v7.0) 모션이 재생되는가?** 아래를 돌려 `rs` 2 이상 · `paused:false` · `1226x768` 이어야 한다. 이어서 2초 간격 스크린샷 2장으로 **포스터가 아니라 움직이는지** 확인한다
```javascript
const vs = Array.from(document.querySelectorAll('article video'));
if (vs[0]) vs[0].scrollIntoView({block: 'center'});
await new Promise(r => setTimeout(r, 3000));
vs.map(v => 'rs' + v.readyState + ' t' + v.currentTime.toFixed(1) + '/' + Math.round(v.duration) + 's ' + v.videoWidth + 'x' + v.videoHeight + ' paused:' + v.paused).join('\n') || 'no video'
```
- ℹ️ **(v7.1) MCP 탭이 백그라운드(`document.visibilityState === 'hidden'`)이면 Chrome이 미디어 로딩을 미뤄 `rs0 · 0x0` 이 나온다 — 고장이 아니다** (2026-10-02 실측). 이때는 아래로 **서버 응답을 대신 검증**하고, 포스터가 화면에 보이는지만 스크린샷으로 확인한다. `206 · video/mp4 · ftyp · moovEarly:true` 면 통과다
```javascript
const u = document.querySelector('article video, .entry-content video').getAttribute('src');
const r = await fetch(u, {headers: {Range: 'bytes=0-1023'}}); const b = new Uint8Array(await r.arrayBuffer());
'status:' + r.status + ' type:' + r.headers.get('content-type') + ' ftyp:' + String.fromCharCode(...b.slice(4, 8)) + ' moovEarly:' + (String.fromCharCode(...b).indexOf('moov') >= 0)
```
- 📷 **(v7.0) 실사진 figcaption의 출처 표기가 화면에 보이고, 링크가 살아 있는가?**
- 📱 **(v7.0) Flow 컷이 '폰으로 찍은 사진'처럼 보이는가?** 4장 중 광고·화보처럼 보이는 컷이 있으면 3-3 ⑤ 문법으로 그 1장만 다시 만든다
- h2·표 개수가 삽입 전과 같은가?

**이어서 육안으로 확인한다:**

- 각 이미지의 피사체가 글 내용·주변 섹션과 맞는가?
- 🩻 **(v5.3) 인물이 있는 이미지를 프리뷰에서 다시 한번 본다** — 머리·목·팔·손가락이 온전한가? 이 항목은 그리드 판정(5-3)과 프리뷰(7.5) **두 번 확인한다.** 축소된 썸네일에서는 결손이 잘 안 보이기 때문이다. 결손이 발견되면 해당 이미지만 3-3 ③ 형식으로 재생성해 교체하고, 舊 미디어는 **삭제하지 않고 STEP 8에 삭제 대기로 보고한다.**
- 🚨 **(v4.1) 4장을 한 화면에 놓고 봤을 때 "한국 글"로 보이는가?** 각각은 통과했어도 4장이 전부 무인·무간판 정물이면 글 전체가 Nowhere가 된다. 이 경우 가장 밋밋한 1장을 골라 STEP 5부터 다시 만든다.
- 🚨 **(v4.1) 사람의 흔적이 최소 1장에 있는가? 한국 지표 영역이 3개 이상으로 흩어져 있는가?**
- 히어로/대표이미지가 정상 반영됐는가? (제목 오버레이 마크업이 보존됐는가)
- 증빙 캡처가 원래 자리에 그대로 있는가? (`window._evGuard` 확인)
- **워터마크 흔적(✦)이 남아 있지 않은가?** — 남아 있으면 STEP 5-4의 `cropRight` 값을 늘려 재캡처하거나, 이미 업로드된 파일을 koreaplug.com **동일 출처**에서 canvas로 다시 읽어 재크롭·재업로드한다.
- 표·TOC·내부링크 등 기존 요소가 삽입으로 깨지지 않았는가?
- **글 상태가 원래대로인가?** (`draft` 는 `draft` 그대로여야 한다)

**뒷정리:** 검증이 끝나면 이 루틴이 만든 탭(Flow 탭, media-new 탭)을 `tabs_close_mcp` 로 모두 닫는다. 사용자가 결과를 바로 볼 수 있도록 **프리뷰 탭 1개만 남긴다.**
⚠️ **(v5.9) 처리할 글이 더 남아 있으면 여기서 닫지 않는다.** 뒷정리는 **마지막 글의 7.5가 끝난 뒤 한 번만** 수행한다 (STEP 7.9 참조).

---
