# Schd_NaverClip — (15번 aipick · 16번 kids) 9번·12번 글의 상품 → 네이버 클립(쇼핑 커넥트) 제작·업로드 루틴 (Cowork 예약 작업용, v2.2 2026-12-01)

> 🖥️ **실행 환경 공통** — 이 블록이 문서 안의 경로·셸 전제보다 우선한다.
> - **연결 폴더 루트 `CR`** = `get_device_info.connectedFolders` 첫 항목(현재 `C:\Users\USER\Documents\Claude`). 문서의 `{CR}`·`$HOME/mnt/Claude` 는 모두 이 폴더. 사용자 이름을 경로에 박아 쓰지 않는다.
> - **셸 모드**(`mcp__remote-devices__device_bash` 있음): PC 파일 읽기·쓰기는 PC 셸, 렌더·음성·OpenMontage·Playwright·누끼는 **클라우드 Bash**(`~/clip_work`). PC 파일은 `device_stage_files` 로 가져오고, 결과는 `/mnt/user-data/outputs/clip-{날짜}-{src}/`(회차마다 새 이름 — 출력 폴더를 지우는 명령은 쓰지 않는다)에 두었다가 `device_commit_files` 로 PC 에 쓴다. 한글 경로 파일은 PC 셸로 영문 이름 폴더에 먼저 복사한 뒤 스테이징한다(11/28 실측: 한글 폴더 직접 스테이징 실패).
> - **브리지 모드**(셸 없음): 목록 = `device_list_dir` · 읽기 = `device_stage_files` · 쓰기 = `device_commit_files`.
> - 클라우드에서 막히는 곳(11/28 실측): `huggingface.co` · `generativelanguage.googleapis.com` · 일부 기관 사이트. `rembg` 모델(GitHub)·npm·pip·Edge 음성은 된다.
> - 폴더 접근 요청은 하지 않는다. 사람이 없는 시간에 실행된다 — 승인이 필요한 호출을 불필요하게 하지 않는다.

**이 루틴이 하는 일**: 9번(aipick-weekly)·12번(kidspick-weekly)이 만든 **리뷰 분석 글의 상품**으로 20~30초 세로 영상을 만들어, **네이버 클립에 쇼핑 커넥트 상품을 붙여 올린다.** 목표는 하나 — **첫 1.5초에 멈추게 하고, 끝에서 상품 버튼을 누르게** 하는 것.

**사용자 지시(2026-11-28, 이 루틴의 출발점)**
- "네이버 클립용 새로운 15번 루틴을 만들어서 돌리자."
- "네이버 클립들을 보고 강한 후킹으로 끌고 오고 거기서 바로 구매를 할 수 있게끔 구성."
- "리뷰에 대한 얘기는 너무 '리뷰리뷰'하지 말고, 그 리뷰에서 나온 내용만큼 그 아이템을 구매하고자 하는 소비자의 욕구를 만족시킬 만한 것으로 표현."
- "실제 이미지를 영상에서 움직이듯이 모션그래픽을 (prompt-motion.com 을 참고해) 다양하게 구현."
- 3D(three.js)는 "어색하다" → **2D 모션그래픽만** 쓴다.
- 음성은 Edge `ko-KR-SunHiNeural` +42%("A가 제일 낫네").
- 소재: 9번 + 12번 둘 다 · 시각: 9번 글 05:00, 12번 글 05:30.

**사용자 지시(2026-11-29, v1.1)**
- "앞으로 영상은 여기에(구글 드라이브 `naver_clip` 폴더). 이런 포멧의 이름으로 올리도록 `2026-11-28_aipick_neck-warmer`."
- "이제부터는 어제 블로그(kids)에 올린걸 클립으로 제작해서 해당 구글드라이브에 클립 영상을 위의 이름 형식으로 업로드까지 하도록해."
- 쇼핑 커넥트 스티커는 네이버 앱(클립 편집 '정보 스티커 → 쇼핑' 또는 올린 뒤 '수정 → 고급')에서 붙인다 → **네이버 클립 업로드·스티커는 사용자가 폰에서**, 루틴은 **구글 드라이브 업로드까지**.

**사용자 지시(2026-11-30, v1.2)**
- "15번 지침은 영상 크기는 제한을 두지 않게 지침을 수정해라."
- → 영상 파일 크기 때문에 화질을 낮추거나 다시 압축하지 않는다. 업로드 경로를 크기에 맞춰 고른다(STEP 8 ③). 11/30 실측: Google Drive 커넥터는 한 호출에 약 3.1MB 파일까지만 실을 수 있어 5.0MB 영상이 막혔다.

**사용자 지시(2026-11-30, v1.3)**
- "영상에 '광고'라고 써져있는건 빼고 영상 초반에 후킹이 필요하다."
- → 화면의 `광고` 알약을 쓰지 않는다(광고·수수료 고지는 `upload.json` 설명 첫 줄에 그대로 둔다). 첫 1.5초 훅 규칙을 STEP 5 ④ '첫 1.5초 훅'으로 강화한다.

**사용자 지시(2026-11-30, v1.4 — 15·16 둘 다)**
- "네이버 클립이 잘되는 그런 케이스를 확인할 수 있으면(mcp나 다양한 우회 방법으로) 그걸 참고해서 영상을 더 깔쌈하고 후킹 가득하게."
- "실제 사용 후기를 알고 있으니까 그 후기를 통해서 스토리나 이야기를 만들어서 해도 좋을 것 같다."
- "옷·악세사리 파는 사람들은 연예인이 그걸 착용한 걸 흥미 위주의 클립으로 만들고 스티커를 그 아이템으로 달아 광고 아닌 광고로 팔고 있더라."
- 광고 표시(사용자 선택 '작게 3번만'): 상시 알약은 쓰지 않고 **0~2초·중간·끝 가격 카드에만 작은 `광고` 글자**(STEP 5 ④). v1.3 의 '영상 속 광고 없음'을 대신한다. 근거: 공정위 '추천·보증 등에 관한 표시·광고 심사지침'(2024.12.1 개정) — 판매 수수료도 경제적 이해관계이고, 숏폼은 설명란만으로는 부족하다는 해석(법률신문 2026.11.05 칼럼).
- → **흥미 위주 '스토리' 형식은 받아들이되 연예인·실존 인물은 쓰지 않는다**(초상권·퍼블리시티권, 광고 숨기기 = 뒷광고). 스토리의 재료는 **실제 후기 속 장면**이다(STEP 2-S · STEP 3 구성 B).
- → 네이버 클립 페이지는 내장 브라우저·Claude in Chrome 둘 다 '안전 제한'으로 열리지 않는다(11/30 실측). 레퍼런스는 STEP W 의 우회 경로(웹 검색 · 사용자 캡처 받은편지함)로 모은다.

**사용자 지시(2026-11-30, v1.5 — 16번 kids)**
- "`npx skills add https://github.com/Leonxlnx/taste-skill --skill "design-taste-frontend"` 이걸 통해서 영상을 만들고, 해당 영상은 우리의 1~3위 순위를 공개하는 식으로 꾸며봐. 대신 초반 후킹은 소비자들이 구매를 원하는 욕구를 탐색할 질문을 던지면서 시작하자."
- "좋아. 우선 업로드와 지침을 수정해줘." (11/30 견본 회차 `naver_clip\2026-11-30_kids_tent-top3\` 승인)
- → **16번(kids)의 기본 구성은 구성 C '1~3위 공개'**(STEP 3) · 훅은 `K9` 욕구 탐색 질문 · 디자인은 design-taste-frontend 의 배색·활자·원칙(STEP 5 ⑥) · 쇼핑 스티커는 1위 상품(가능하면 2·3위도). 15번(aipick)은 지금 구성(A·B)을 그대로 쓴다.
- → 10MB 넘는 영상도 재압축 없이 드라이브에 올리는 '분할 결합' 경로를 STEP 8 ③-B2 로 넣는다(11/30 실측 성공 · 해시 일치).

**사용자 지시(2026-11-30, v2.0 — 15번 aipick)**
- "우리는 다양한 리뷰를 시각적으로 보여주고 우리 영상의 1~3위를 공개하는 영상으로 1위 제품을 스티커로 판매하고자 하는 목적이 있다." (쇼릴 프롬프트를 이 목적에 맞게 고쳐 만든 11/30 가습기 영상을 보고) "굿굿. 이대로 지침 바꾸고 영상으로 구글드라이브에 올려줘."
- → **15번(aipick)의 기본 구성 = STEP R '순위형'**(리뷰 카드 → 필터 → 3·2·1위 공개 → 1위 스티커 화살표 · 120BPM 20초 · 내레이션 없음 · 이어지는 물체 = 노란 리뷰 별 ★). v1.5 의 "15번은 구성 A·B 그대로"를 대신한다. 견본 = `naver_clip\2026-11-30_aipick_humidifier\rank\`(드라이브 `2026-11-30_aipick_humidifier_v3.mp4`) · 키트 = `naver_clip\_tools\rank_v1\`.
- → 16번(kids)은 v1.5 구성 C(`_tools\nc5_rank`)를 그대로 쓴다. 구성 A·B 는 순위형을 만들 수 없는 글에서만(STEP R-0).
- → v1.4 의 '작은 `광고` 3번'은 순위형에도 적용한다(0~2초 · 1위 공개 10~12초 · 끝 가격 카드 16.6초~ — 키트에 들어 있음). 11/30 견본은 이 표시를 넣어 다시 렌더해 드라이브 `2026-11-30_aipick_humidifier_v3.mp4` 로 올렸다(v2 는 표시 없는 판).

**사용자 지시(2026-12-01, v2.2 — 15·16 둘 다 · 전체 화면 보기 위치)**
- 실제 게시된 15번 가습기 클립을 **전체 화면(피드 재생)** 으로 본 캡처(12/01 00:45, ironeye)를 보냄 — 11/30 캡처(프로필에서 연 화면)와 버튼 자리가 다르다.
- → 두 화면을 다 피하는 **공통 가림 구역**으로 바꾼다(STEP 5 ④ 표 아래 v2.2 줄). 전체 화면에서는 상품 칩(`AD 상품명`)이 영상 **아래 밖**(설명 줄 밑 'AI 활용 · 광고 · AD 상품' 칩 줄, 가운데쯤)에 붙고, 계정 이름·설명이 영상 아래 y 1720~1890 을, 좋아요·댓글·공유·더보기가 오른쪽 x 950~1080 · y 1340~1920 을 덮는다. 끝 ▼ 화살표는 두 화면의 상품 자리에 다 걸리는 **x 450 안팎**에서 아래를 가리킨다. 캡처 원본: `naver_clip\refs\screen_2026-12-01_fullscreen.png`.

**사용자 지시(2026-11-30, v2.1 — 15·16 둘 다 · 클립 화면 위치)**
- (11/30 첫 업로드 캡처를 보고) "스티커가 아니고 이런식으로 붙네???" · "그럼 이미지가 붙는 스티커는 어떻게 만드는거야??" · "그리고 위치를 기억해서 다음 영상부터는 고려해줘."
- → 쇼핑커넥트는 두 가지로 붙는다: **정보태그**('새 동영상' 화면 → 왼쪽 아래 상품 이름 버튼) · **이미지 스티커**(올리기 전 편집 화면 '스티커 → 정보 스티커 → 쇼핑' — 사용자 11/29 안내 경로, 공식 문서로는 미확인). 둘 다 쓸 수 있게 화면을 비운다.
- → **클립 화면 가림(11/30 실측 — 1080×1920 기준)**: 위 0~300 계정 이름·'분석' 줄 · 왼쪽 아래 정보태그 버튼 x 40~570·y 1640~1730 · 오른쪽 아래 음소거 버튼 x 950~1040·y 1640~1730 · **이미지 스티커 자리 x 80~520·y 1440~1620 은 영상 내내 비운다**(스티커는 처음부터 끝까지 떠 있다). 끝 화살표는 스티커 자리 위에서 아래를 가리키고, 끝 문구는 "왼쪽 아래 상품을 눌러 보세요"(정보태그·스티커 어느 쪽이든 맞는 말).

**절대 지키는 것**
- **네이버 클립에는 올리지 않는다(v1.1).** 완성 영상은 구글 드라이브 `naver_clip` 폴더에만 올린다(비공개 개인 폴더 — 공유 설정을 바꾸지 않는다). 네이버 클립 게시·스티커는 사용자가 폰 앱에서 한다(사용자 지침 ②).
- 9번·12번의 파일(`naver_blog\`, `kids_blog\`)·큐·블로그 글·크리에이터샵은 **읽기만** 한다.
- 삭제(PC 파일·클립·네이버 콘텐츠)는 하지 않는다. 필요해 보이면 알림으로 묻는다(사용자 지침 ①).
- 좋아요·팔로우·댓글·DM 금지(레퍼런스 스캔은 읽기 전용).
- 자격증명 값 출력 금지 · git 커밋 금지 · 사용자 폴더에 백업 사본을 만들지 않는다.
- (v1.4) **연예인·인플루언서·실존 인물의 얼굴·이름·착용 장면을 쓰지 않는다**(사진 차용·합성·닮은 그림·"○○가 쓴 그 텐트" 같은 말 모두). 가상의 인물을 실제 구매자처럼 꾸며 후기를 지어내지 않는다.
- (v1.4) **광고임을 숨기지 않는다** — 영상 속 작은 `광고` 3번(STEP 5 ④) + 설명 첫 줄 고지(STEP 7). '광고 아닌 광고'처럼 보이게 만드는 연출은 하지 않는다.

---

## 실행 자산

| 무엇 | 어디 | 비고 |
|---|---|---|
| 소재(9번) | `{CR}\naver_blog\out\{YYYYMMDD}_{n}_{주제}\` | `발행정보.txt`·`원고.txt`·`models.json`·`analysis.json`·`findings.json`·`tips.json`·`photos\`(m1~m3 · `_g1~g4`)·`photos\gallery.json`·`data\links.json` |
| 소재(12번) | `{CR}\kids_blog\out\{YYYYMMDD}_{n}_{주제}\` | 같은 구성 + `facts_allow.json`·`price_counts.json` |
| 작업 폴더(PC) | `{CR}\naver_clip\{YYYY-MM-DD}_{src}_{영문 slug}\` | `src` = `aipick` 또는 `kids` |
| 원장 | `{CR}\naver_clip\ledger.json` | `{clips: {"{src}:{소재 폴더 이름}:{모델 key}": {date, status, technique[], hook, title, upload{…}}}}` 없으면 만든다 |
| 레퍼런스 | `{CR}\naver_clip\refs\{YYYY-Www}.md` · (v1.4) 받은편지함 `{CR}\naver_clip\refs\inbox\` | STEP W — 받은편지함 = 사용자가 폰에서 본 잘된 클립의 캡처(jpg/png)·링크 메모(txt). 읽기만, 처리한 것은 `refs\inbox\_seen.json` 에 이름만 적는다 |
| 내레이션 | 아래 STEP 4 `tts.py` | Edge SunHi +42%, 낱말 시각 기록 |
| 렌더 | OpenMontage `hyperframes_compose`(커밋 `2e003e65fa99a0f329478a2c1cdcf26bc481933a`, HyperFrames `0.9.80`) + HF 키트(`leejc0404/blog` `tools/hf`) | 8번 루틴과 같은 준비 코드(STEP 5 ①) |
| 효과음·믹스·싱크 | `{CR}\instagram\relay\build_reel_sfx_v2.py` · `{CR}\instagram\2026-11-28\base-rate-hike-loan-interest\mix.py`·`verify_hf_sync.py` | 스테이징해서 복사 |
| 업로드 폴더 | 구글 드라이브 `naver_clip` (folder id `1TKOhyXntKPEDlLSLGla8IgN8rwCa1AOs` · https://drive.google.com/drive/folders/1TKOhyXntKPEDlLSLGla8IgN8rwCa1AOs) | 파일 이름 `{YYYY-MM-DD}_{src}_{영문 slug}.mp4` = PC 작업 폴더 이름 + `.mp4` (예: `2026-11-28_aipick_neck-warmer.mp4`) · **영상 크기 제한 없음(v1.2)** — 경로는 STEP 8 ③ |
| (v1.5) 디자인 스킬 | `design-taste-frontend`(tasteskill 2.5.1 · `npx -y skills add https://github.com/Leonxlnx/taste-skill --skill "design-taste-frontend" -y` → `~/clip_work/.agents/skills/design-taste-frontend/`) | 웹페이지용 스킬 — 영상에는 배색·활자 고르기(`scripts/start.mjs deal`)와 원칙만 쓴다(STEP 5 ⑥). 웹 검사 도구(`gate.mjs`·`consistency.mjs`)는 쓰지 않는다 |
| (v1.5) 순위형 견본 | `{CR}\naver_clip\_tools\nc5_rank\`(`om_index.html`·`build_hf_vars.py`·`conf.json`·`onest-400.woff2`·`onest-500.woff2`) · 결과물 `{CR}\naver_clip\2026-11-30_kids_tent-top3\` | 구성 C 템플릿 `NC5_rank` — 회차마다 복사해 글자·사진·시각만 바꾼다 |
| 12번 발행 일정 | `{CR}\kids_blog\run_state.json` 의 `groups[].publish`(MMDD)·`inbox`·`status` | 16번 소재 선택(STEP 1-K) — 읽기만 |
| (v2.0) 순위형 키트(15번) | `{CR}\naver_clip\_tools\rank_v1\` — `index.html`(화면 · 시간 함수 `window.seek(t)`) · `data.js`(회차 데이터 — **회차마다 이것만 새로 쓴다**) · `audio.js`(120BPM 비트 → `track.wav`) · `render.js`(60fps · 서브프레임 3 · tmix) · `snap.js`(박 점검) | 견본 회차 `naver_clip\2026-11-30_aipick_humidifier\rank\` |
| 견본 회차 | `{CR}\instagram\2026-11-28\neck-warmer-review-4005\v2_2d\` | 2D 점판 → 막대(`om_index.html`·`build_hf_vars.py`) — 구조 참고용. **이 루틴의 구성(STEP 3)은 견본보다 구매 중심이다** |

설정값(v2.0 순위형 · 15번): `DUR = 20초(120BPM 10마디)` · `FPS = 60(서브프레임 3 모션블러)` · `SIZE = 1080×1920` · `VOICE = 없음(비트 + 큰 글자)` · `FONT = Pretendard 하나` · `색 = 바탕 #E7E5E0 · 글자 #111 · 강조 노랑(별·장면 핵심 단어에만)` · `UPLOAD = 아래 줄과 같음`
설정값(구성 A·B·C): `DUR = 20~30초` · `FPS = 30` · `SIZE = 1080×1920` · `VOICE = Edge ko-KR-SunHiNeural +42%, 문장 간격 0.16초` · `BGM = 없음` · `PRODUCT_PER_CLIP = 1(15번) · 3(16번 순위형 — 스티커 기준은 1위)` · `TECHNIQUES = 회차마다 3~4개, 직전 3회차와 시그니처 기법 겹치지 않음` · `UPLOAD = 구글 드라이브 naver_clip 폴더(네이버 클립 게시는 사용자) · 영상 크기 제한 없음 — 크기 때문에 재압축·화질 낮추기 금지(v1.2)`

---

## STEP W. 주간 레퍼런스 — 잘된 네이버 클립 쇼핑 영상 모으기 (월요일 aipick 회차 · 읽기 전용 · v1.4 우회 경로)
> 11/30 실측: `m.search.naver.com`·`clip.naver.com` 은 내장 브라우저·Claude in Chrome 모두 '안전 제한'으로 열리지 않는다. 아래 ①→②→③ 순서로 모으고, 어느 경로로 얼마나 모았는지 `refs\{YYYY-Www}.md` 맨 위에 적는다.
1. **① 사용자 캡처 받은편지함**(가장 우선 — 실제 클립을 본 자료): `naver_clip\refs\inbox\` 의 새 이미지·메모(`_seen.json` 에 없는 것)를 스테이징해 `Read` 로 본다. 사용자는 폰에서 잘된 쇼핑 클립을 보면 첫 화면·중간·끝 캡처와 조회수를 이 폴더에 넣기만 하면 된다(형식 자유).
2. **② 웹 검색 우회**: WebSearch(`extended`)로 최근 30일 안의 "네이버 클립 쇼핑 커넥트 조회수/판매 사례", "{상품군} 클립 후킹", "숏폼 커머스 훅 공식" 같은 기사·블로그·유튜브 분석글 5~10개를 찾아, 본문은 `web-fetch` 에이전트로 요약만 받는다. 수치·주장은 '출처 주장'으로 적고 검증된 사실처럼 쓰지 않는다. 같은 형식의 인스타그램 릴스·유튜브 쇼츠 사례 분석글도 된다(플랫폼이 달라도 훅 형식은 같다).
3. **③ 브라우저 재시도**: 주 1회만 `clip.naver.com` 을 한 번 열어 본다. 막히면 바로 건너뛴다(재시도·다른 우회 금지).
4. 사례마다 기록: 첫 1.5초 화면·첫 문장(훅 유형 — STEP 3 표의 코드) · 스토리 여부(누가·무슨 일·반전) · 제품이 처음 보이는 시각 · 컷 수·길이 · 실물을 어떻게 움직였나 · 자막 방식 · 광고 표시 방식 · 끝 CTA·스티커 위치 · 조회·좋아요(보이면) · "차용할 것(형식) / 복제하지 않을 것".
5. 끝에 **이번 주에 써 볼 훅 2개·스토리 틀 1개·기법 2개**를 적는다 — STEP 3 이 이 줄을 우선 후보로 쓴다. 16번(kids)은 가장 최근 `refs\{YYYY-Www}.md` 를 읽어 같은 후보를 쓴다.
6. 영상·이미지·문구·인물을 복제하지 않는다(형식만). 연예인·인물 착용 클립을 봤다면 '형식(흥미 → 상품 연결)'만 적고 인물 요소는 적지 않는다. 열었던 탭은 닫는다.

## STEP 0. 준비
1. 실행 시각(KST)으로 **소재 원천**을 정한다: 05:00 회차 = `aipick`(`naver_blog\out`, **15번**), 05:30 회차 = `kids`(`kids_blog\out`, **16번**). 예약 본문이 원천을 적었으면 그것을 따른다. 아래 알림·실행 기록의 `{N}` 은 aipick = 15, kids = 16.
2. PC 셸: `mkdir -p "$HOME/mnt/Claude/naver_clip/refs"`, `ledger.json` 이 없으면 `{"clips":{}}` 로 만든다.
3. 클라우드: `mkdir -p ~/clip_work`, `pip install -q edge-tts "rembg[cpu]" --break-system-packages`(이미 있으면 건너뜀).
4. (v1.5 · 16번) 클라우드 `cd ~/clip_work && npx -y skills add https://github.com/Leonxlnx/taste-skill --skill "design-taste-frontend" -y`(이미 있으면 건너뜀) · `npm pack @fontsource/onest@5.1.0` 에서 `onest-latin-400/500-normal.woff2` 를 꺼내 둔다(또는 `_tools\nc5_rank\` 의 사본을 스테이징).

## STEP 1-K. 소재 고르기 — kids(16번) 전용 (v1.1: 어제 블로그에 올라간 글)
1. `kids_blog\run_state.json` 의 `groups` 중 `status` 가 `dropped` 가 아니고 `publish` 가 **어제(KST, MMDD)** 인 글을 고른다. 그 `inbox` 이름의 `kids_blog\out\{inbox}\` 가 소재 폴더다(`run_state.json` 의 `run` 이 다른 묶음이면 `upload_logs\` 의 최근 로그·`upload_queue\` 폴더 이름 끝 `_MMDD` 로 같은 방식으로 찾는다).
2. 그 글의 1위 상품(원고 1위 블록 · 없으면 `meta.json.pick_order[0]`)이 ledger 에 있으면 2위 → 3위. 셋 다 있으면 그 전날 `publish` 글로 하루씩(최대 7일) 거슬러 간다.
3. 어제 발행분이 없으면(12번이 그날 쉼) 7일 안에서 가장 최근 `publish` 글. 그래도 없으면 아래 STEP 1(공통) 규칙으로.
4. 실제 발행 여부는 파일로 확인할 수 없으므로 `publish` 예정일을 발행일로 본다(알림에 "발행 예정일 기준"이라고 적는다).
5. 고른 뒤에는 STEP 1(공통) 5번(복사·스테이징)을 그대로 한다. 완성 여부(`점검.md` ❌ 없음 등)는 STEP 1(공통) 1번 기준을 따른다.
6. **(v1.5) 순위형(구성 C)은 글 단위로 고른다**: 위 1번의 글에서 ledger 키 `kids:{폴더}:rank` 가 없으면 그 글을 쓴다(개별 상품 키 `…:m1` 등이 있어도 순위형은 따로 만든다). 있으면 2번처럼 하루씩 거슬러 간다. 글의 상품이 3개 미만이면 구성 A 로. 복사·스테이징은 **m1~m3 세 상품 모두**(`models.json` 세 항목·`photos\m1~m3*.jpg`·`sample_m1~m3.jsonl`·`topic_counts.json`).

## STEP 1. 소재 고르기 (aipick 15번 · kids 는 STEP 1-K 를 먼저)
1. 원천 폴더에서 **완성된 글**만 후보로 본다: `발행정보.txt`·`점검.md`·`models.json`·`analysis.json`·`photos\` 가 모두 있고, `점검.md` 에 ❌ 줄이 없는 폴더. 9번·12번이 아직 쓰는 중인 폴더(마지막 수정 20분 이내)는 건너뛴다.
2. 최근 14일 안의 폴더를 최신 순으로 보며, 그 글의 **1위 상품**(원고의 "왜 ○○가 1위일까요" 블록 · 없으면 `analysis.json` 에서 따뜻함·만족 등 핵심 라벨 수가 가장 큰 모델)이 ledger 에 없는 첫 글을 고른다. 1위가 이미 있으면 그 글의 2위 → 3위. 모두 있으면 다음 글.
3. 14일 안에 남은 게 없으면 60일 안으로 넓힌다. 그래도 없으면 "소재 없음" → STEP 9 알림 없이 실행 기록만 남기고 끝.
4. ⛔ 시즌이 지난 상품(원고·제목에 지난 날짜·행사가 결론인 글)은 건너뛴다.
5. 고른 상품의 `models.json` 항목(이름·short·가격·커넥트 링크 `link`·커미션)과 `analysis.json`·`findings.json`·`tips.json`·`원고.txt` 를 PC 셸에서 `{CR}\naver_clip\{작업 폴더}\src\` 로 복사(영문 이름: `post.txt`·`post.html`)하고 사진(`photos\{key}*.jpg`)도 같이 복사한 뒤 스테이징한다. (v2.0 · 15번 순위형) 상품 키가 아니라 **글 단위**로 고른다 — ledger 키 `aipick:{폴더}:rank` 가 없는 첫 완성 글. **세 상품 모두**의 사진(`photos\m*.jpg`)·`topic_counts.json`·`models.json` 세 항목을 복사한다.

## STEP R. 순위형 — 리뷰를 보여 주고 1~3위 공개 (v2.0 · 15번 aipick 기본 구성)

### R-0. 갈림길
- 15번(aipick)이고 글에 비교 상품이 3개(`models.json` m1~m3)이며 `topic_counts.json` 이 있으면 **STEP R 로 만든다**(R-1 ~ R-5 → STEP 7·8·9).
- 16번(kids)은 v1.5 구성 C(STEP 3 · `_tools\nc5_rank`). 상품 2개 이하·데이터 없음이면 STEP 2~6(구성 A·B)로 만들고 `concepts.md` 에 이유를 한 줄 적는다.

### R-1. 순위 데이터 → `data.js` (지어낸 숫자 0)
`concepts.md` 맨 위에 근거와 함께 적고, 키트 `data.js` 형식 그대로 쓴다.
1. **순위 기준 = 글 제목의 독자 질문에 맞는 `topic_counts.json` 라벨 하나**(예: "밤에 켜도 조용할까요?" → `조용하다`). 세 상품의 그 라벨 `n` 을 내림차순 → 1·2·3위. 동점이면 질문과 가장 가까운 둘째 라벨(예: `밤·잘 때`)로 가르고, 그 숫자를 2·3위 줄 맨 앞에 보여 준다.
   - 영상 1위 = 글의 1위(원고 "왜 ○○가 1위일까요")여야 한다. 다르면 기준을 글의 1위 근거 문장의 라벨로 바꾼다. 그래도 다르면 STEP 9 실패 알림(`순위 기준 불일치`).
2. `total` = 분석 리뷰 수(`findings.json.reviews`) · `filterCount` = 그 기준 리뷰 수(원고·FAQ 의 값 우선, 없으면 세 상품 기준 라벨 `n` 합) · `filterChip`(4~5자, 예 "조용해요") · `filterHead`·`filterLabel`.
3. `cards` 5장: **원고에 인용된 실제 리뷰만**(세 상품 섞어서) · 기준에 걸리는 카드(`m: true`) 정확히 2장 · 한 줄 22자 이하(넘으면 자르지 말고 다른 인용을 고른다).
4. `rank3`·`rank2`: `name` = `models.json.short` · `cnt` = 기준 `n` · `line` = `{둘째 라벨} {n}명 · {그 상품이 셋 중 가장 많은 라벨(원고 '이런 분께')} {n}명` · `img`·`ar`·`h`(R-2).
5. `cmp` = [[3위 짧은 이름, n], [2위, n], [1위, n]] · `first` = `name1`/`name2`(두 줄로 나눈 short) · `img`·`ar` · `extra`(둘째 라벨, 예 "밤·잘 때 얘기도 156명") · `quote`(원고에 인용된 1위 리뷰 한 줄)·`quoteBy` · `rating`(analysis `avg_rating`) · `reviews`(analysis `N`) · `price`(models `price_won`) · `priceDate`(원고 기준일 "○월 ○일 기준 가격").
6. `hook` = [1줄, 문제 낱말, 해결 낱말(노랑), 3줄(+?)] — 각 2~5자, 독자 질문을 문제 → 해결로(예 ["밤새","시끄러운","조용한","가습기"]). 별이 문제 낱말을 쓸고 지나가면 해결 낱말이 드러난다.
7. ⛔ 데이터에 없는 숫자·후기 금지 · '%' 대신 '명' · 의료·안전 효능 단정 금지. 사실 대조표 `| 화면 값 | 근거 파일·키 |` 를 `concepts.md` 에 남긴다.

### R-2. 실물 이미지 (클라우드)
- 세 상품 사진에서 **제품이 주인공인 컷** 하나씩(사람 얼굴이 주인공인 컷 금지 · 글자 박힌 상세 컷은 피한다) → `rembg`(u2net) 누끼 → `img/cut_r1.png`(1위)·`cut_r2.png`·`cut_r3.png`. 가로세로비 `ar`(가로/세로)를 재서 `data.js` 에 · 2·3위 `h` = 세로로 긴 상품 560 · 정사각형 470(아래 끝 y 1050 이하). 누끼 결과를 한 장으로 붙여 `Read` 로 확인한다.

### R-3. 구성 (고정 · 키트가 그대로 그린다)
이어지는 물체 = **노란 리뷰 별 ★** — 리뷰 별 → 필터 칩 아이콘 → 순위 배지 → 1위 별점 → 스티커를 가리키는 ▼ 화살표.

| 시각(초) | 장면 |
|---|---|
| 0–2 훅 | 큰 글자 3줄이 마스크로 올라옴 → 1.0초 '?' 의 점에서 ★ 가 자라 문제 낱말을 쓸고 지나가며 노랑 해결 낱말이 드러남 |
| 2–4 리뷰 | ★ 가 첫 리뷰 카드 별자리에 앉음 · 카드 5장 펼침 · "리뷰 **{total}개**를 다 읽었어요" · 3.0초 커서가 피드를 끌어올림 |
| 4–6 필터 | ★ 가 '★ {filterChip}' 칩으로 펼쳐짐 → 4.5초 클릭 → 안 걸리는 카드 접힘 → "{filterLabel} **{filterCount}개**" |
| 6–8 3위 · 8–10 2위 | ★ 가 배지 → 숫자 3 → 2 · 누끼가 마스크로 드러남 · 막대 `cnt` · `line` |
| 10 (가장 큰 박) | 배지 **1위** · 1위 누끼 |
| 11–12 | 세 막대 비교에서 1위 막대가 뻗음 · 카메라가 막대로 줌 |
| 12–14 | 커서가 1위 막대 클릭 → 실제 리뷰 카드 펼침 · 13초 `extra` |
| 14–16 | ★ 가 배지에서 빠져 "★ {rating} · 리뷰 {reviews}개" |
| 16–20 끝 | ★ 가 ▼ 로 바뀌어 아래 스티커 자리를 가리킴 · "리뷰로 뽑은 1위 · {이름} · {price}({priceDate})" · "왼쪽 아래 **상품**을 눌러 보세요"(v2.1) · ▼ 화살표가 스티커 자리(x 80~520·y 1440~1620) 바로 위(x 300·y 1340)에서 박마다 툭툭 |

- 움직임 규칙(키트에 들어 있음 — 고칠 때도 지킨다): 갑자기 나타나지 않는다(자라남·펼침·마스크) · 스프링은 작은 오버슈트만 · 카메라는 늘 밀고 들어감 · 박마다 무언가 바뀜 · 빠른 움직임엔 방향 블러 · 금지: 입자·발광·렌즈 플레어·화면 흔들림·RGB 분리·크로스페이드·튀는 이징·0.5초 넘는 정지 · 실존 앱 화면 흉내 금지(리뷰 카드는 일반 카드) · 나가는 글자와 들어오는 글자는 시각을 나눠 겹치지 않게 · 카메라가 키우는 요소에 `will-change` 금지.
- 가림 구역(v2.1 — 11/30 실측, 키트 반영): 위 0~300 계정 줄 → 글자·별은 y 320 아래(리뷰 제목 320 · 칩 490 · 배지 중심 440) · 이미지 스티커 자리 x 80~520·y 1440~1620 은 **0~20초 내내 비움**(1위 장면 리뷰 카드는 1212~1388, 카메라 줌은 +0.06 까지만 — 줌해도 1440 을 넘지 않게) · 정보태그 버튼 x 40~570·y 1640~1730 · 음소거 버튼 x 950~1040·y 1640~1730 · 오른쪽 x 920~1080·y 900~1700 비움 · 박 점검 시트(R-4 ②)에 이 네 구역을 사각형으로 겹쳐 그려 확인한다. (v2.2) 전체 화면 보기까지 맞추려면: 오른쪽 비움을 y 900~1920 으로, 아래 금지 시작을 y 1720 으로, ▼ 화살표 가운데를 x 420~480 · 끝 y 1430 이하로(STEP 5 ④ '두 화면 공통 규칙') — 키트 `index.html` 의 ▼ 가 다르면 회차 사본에서 맞추고 `concepts.md` 에 적는다. 12/01 캡처에서 15번 키트의 ▼(x 약 210 · y 1470~1630)는 전체 화면의 AD 칩(가운데 x 약 530, 영상 아래)과 어긋났다.
- 작은 `광고` 3번(v1.4): 0~2초 · 10~12초 · 16.6초~ (오른쪽 위).

### R-4. 짓기 → 박 점검 → 소리 → 렌더 (클라우드 `~/clip_work/{slug}_rank/`)
1. PC `naver_clip\_tools\rank_v1\` 5개 파일을 스테이징해 복사 · `fonts/`(Pretendard Bold·ExtraBold·Black — `~/clip_work/hfkit` 으로 만든 HyperFrames 작업 공간의 `fonts/`) · `img/` · 회차 `data.js`. **`index.html` 은 고치지 않는다** — 글자 길이로 깨질 때만 그 회차 사본을 고치고 `concepts.md` 에 적는다.
2. **박 점검**: `node snap.js /tmp/rk/b 0 0.5 1 … 19.5`(40장) → 한 장으로 붙여 `Read` — 잘림·겹침·빈 화면·읽기 어려움·숫자 오류·`errors` 가 있으면 고쳐 다시.
3. **소리**: `node audio.js` → `track.wav`(박마다 킥 · 2·4·6·8·16초 히트 · 10초 가장 큰 히트 · 커서 클릭 3.0·4.5·12.0초 · A-A-C-G 베이스).
4. **렌더**(약 3분): `for i in 0 1 2 3; do node render.js $((i*300)) $(((i+1)*300)) part$i.mp4 & done; wait` → `ffmpeg -f concat` 로 잇고 → `track.wav` 를 합쳐 `-t 20` → `reel-final.mp4` · `cover.jpg` = 1.6초 프레임 · `sheet.jpg` = 박 점검 시트.

### R-5. 검수
1. 규격: 1080×1920 · 60fps · yuv420p · 20.0초 · AAC 2ch.
2. 사실 대조: `data.js` 의 모든 숫자·문구가 R-1 대조표의 근거와 같은지 스크립트로.
3. 처음 보는 사람 시험(새 서브에이전트 · STEP 6 ④ 와 같은 방식, 단 프레임 = 0.0·1.0·1.5초 + 1초 간격 20장, 안내 "내레이션 없음 — 화면 글자만"): (0) 무슨 상품이 1위인지 (a) 왜 1위인지 자기 말로 (b) 버튼 0~10 (c) 막힌 말·장면 (e) 첫 1.5초에 넘기겠는가 (g) 속이는 느낌. 통과 기준·v1.1 규칙(점수와 관계없이 업로드, 7 미만 `uploaded_low`)은 STEP 6 과 같다.
4. 이어서 STEP 7(저장) — 순위형은 `script.json`·`hf_vars.json`·`build_hf_vars.py`·`om_index.html` 대신 `data.js`·`index.html`(회차 사본)·`sheet.jpg`·`track.wav` 를 저장하고, ledger 키 `aipick:{폴더}:rank` 에 `structure: "R"`·`format: "rank_v1"`·`basis: "{기준 라벨}"`·`ranks: ["{1위}","{2위}","{3위}"]` 를 적는다. `upload.json.product` = 1위, `extra_products` = 2·3위.

---

## STEP 2. 사고 싶은 이유 뽑기 (리뷰를 '욕구'로 번역)
`concepts.md` 맨 위에 적는다.
1. **누가 · 언제 · 무엇이 불편한가**(장면 1개): `findings.json` 의 `who`·상황 라벨과 원고의 "이런 분께 맞아요"에서. 예: "찬바람에 목·귀가 시린 출근길" · "스키장 리프트 위".
2. **이 상품이 주는 느낌 3개**(구매 욕구의 언어): `analysis.json` 의 만족 라벨 상위·`findings.json` 예시 문장·`tips.json` 에서 **구매자가 실제로 느낀 것**을 감각어로 바꾼다. 예: 라벨 "따뜻함 39.8%" + 예시 "기모가 부드러워서 얼굴이 따뜻하게 감싸져요" → "기모가 얼굴을 폭 감싸요". 예시 "귀가 눌리지 않아서" → "귀가 안 눌려요".
3. **믿을 근거 1개**(한 번만): 숫자 하나 — "써 본 1,405명이 따뜻하다고" 처럼. `리뷰 N개 분석`·`라벨`·`%`·`표본` 같은 분석 말은 화면·음성에 쓰지 않는다(**'리뷰리뷰' 금지**). 근거 숫자는 영상에 1~2번까지.
4. **가격·혜택**: `models.json.price_won`(기준일 `발행정보.txt`/원고의 날짜) — 화면에 "○월 ○일 기준"을 작게. 실제로 있는 쿠폰·할인만(원고·상품 데이터에 있을 때). 가짜 한정·마감 금지.
5. **걸리는 점 1개(선택)**: 원고 꿀팁 블록의 단점(예: 안경 김 서림)을 팁으로 바꿔 말할 수 있으면 — 신뢰를 준다. 단점을 숨기지도, 과장하지도 않는다.
6. ⛔ 글·데이터에 없는 효능·수치·후기 문장 지어내기 금지. 리뷰 원문을 길게 인용하지 않는다(짧은 감각어로 바꿔 말한다). 의료·안전 효능 단정 금지.

## STEP 2-S. 후기 스토리 뽑기 (v1.4 · 구성 B 의 재료)
`concepts.md` 의 '사고 싶은 이유' 아래에 적는다. 재료는 **그 상품의 실제 후기 문장**뿐이다 — `sample_{key}.jsonl`·`findings.json` 의 `examples`·`tips.json` 의 `examples`·원고 인용.
1. **스토리 후보 3개**를 고른다. 좋은 후보 = 한 후기 안에 **전(불편·상황) → 계기(이 상품) → 후(달라진 장면)** 가 다 있는 것. 예: "커튼 옆에 장난감 쌓아 두고 자기 공간처럼 쓰길래 → 이 텐트 → 육퇴 후 장난감 다 집어넣으니 거실이 깔끔". 여러 후기의 같은 장면을 묶어도 된다(그 장면을 말한 후기 수를 함께 적는다).
2. 후보마다 점수: 장면이 눈에 보이나(0~3) · 첫 줄만 들어도 궁금한가(0~3) · 상품의 핵심 효익과 이어지나(0~3) · 같은 장면 후기 수(많을수록 +). 가장 높은 하나를 쓴다. 7점 미만이면 구성 A(STEP 3 기본)로 간다.
3. 말하는 사람: **"후기 속 엄마/아빠/구매자"** 로만 부른다("한 엄마는 ~래요", "사 본 사람들이 ~래요"). 이름·나이·얼굴을 만들지 않는다. 후기에 없는 사건·대사·감정을 더하지 않는다(짧게 바꿔 말하기만).
4. 스토리 문장은 후기 원문과 대조표로 남긴다: `| 대본 문장 | 근거 후기(앞 40자) | 파일·줄 |`. 대조표에 없는 문장은 대본에 쓰지 않는다.

## STEP 3. 대본·구성 (20~30초 · 한 상품)

**구성 (순서 고정)**

| 박 | 시간 | 하는 일 | 화면 |
|---|---|---|---|
| ① 훅 | 0~2초 | 불편·욕구를 찌르는 한 문장(14자 안팎) | 실물 상품이 0프레임부터 크게 + 0.3초 안에 사건(아래 기법) + 굵은 한 줄 |
| ② 해결 장면 | 2~7초 | "이걸 쓰면 이렇게 된다" — 감각 1번 | 상품이 문제 장면을 막는 그림(바람 화살표가 튕겨 나감·차가운 색이 따뜻한 색으로) |
| ③ 사고 싶은 이유 | 7~18초 | 느낌 2~3개 + 근거 숫자 1개 | 실물 사진의 그 부분을 짚으며(핫스팟·줌) 한 줄씩 |
| ④ 누구에게 | 18~23초 | "○○ 하는 분이면 이거" (+ 걸리는 점 팁 선택) | 상황 아이콘·사진 컷 |
| ⑤ 가격·버튼 | 마지막 3~6초 | 가격(기준일) + "아래 상품 버튼에서 바로 볼 수 있어요" | 가격표가 떨어져 꽂힘 + 버튼 자리를 가리키는 화살표·펄스 |

**(v1.5) 구성 C — 1~3위 공개 (16번 kids 기본 · 견본 `naver_clip\2026-11-30_kids_tent-top3\`)**

| 박 | 시간 | 하는 일 | 화면 |
|---|---|---|---|
| ① 욕구 탐색 질문 | 0~5초 | `K9`: "{상품군}, 뭘 보고 고르세요?" → 선택지 3개 "{3위 강점}? {2위 강점}? {1위 강점}?" | 0프레임부터 세 상품 사진 띠가 움직이고 0.3초에 질문 둘째 줄 꽝(강조색)+밑줄 · 0.7/1.25/1.8초 띠가 자리를 바꾸며 섞임 · 선택지 칩이 낱말 시각에 하나씩 |
| ② 다리 | 5~7초 | "후기 많은 순서로, 3위부터 볼게요" | 띠가 내려가며 사라짐 · "후기 많은 순 3 → 1" |
| ③ 3위 | 약 4초 | "3위, {short}" + 강점 한 줄 | 큰 순위 숫자가 아래에서 올라옴 · `{브랜드} · 후기 {n}개` · 사진 2장(밀어 넣기 → 와이프) · 강점 태그 |
| ④ 2위 | 약 4.5초 | "2위, {short}" + 강점 한 줄 | 숫자 넘김(위로 빠지고 새 숫자) · 같은 형식 |
| ⑤ 1위 | 약 6초 | "1위는 {short}" + 강점 2줄 | **바탕이 강조색으로 뒤집힘(한 번뿐인 대비)** · 사진 3장 · 태그 2개 |
| ⑥ 가격·버튼 | 마지막 5~6초 | 가격(같으면 "셋 다 {가격}", 다르면 1위 가격) + "1위 {상품군}은 아래 상품 버튼에서 볼 수 있어요" | 세 썸네일+`1위·2위·3위` 배지(1위 테두리 강조색) · 가격 큰 숫자 · 버튼 안내는 **글자+화살표만**(버튼 모양 금지 — 가짜 버튼처럼 보임, 11/30 시험) |

- **순위 기준은 하나만, 화면에 밝힌다**: 기본 = 후기 수(`models.json.connect_reviews`, `analysis.recommend.sales_rank` 와 같은 순서). 원고가 다른 기준(종합 추천)으로 1위를 정했으면 그 순서를 쓰고 말도 "{원고 기준}으로 고른 순위"로 바꾼다. 장면마다 `{브랜드} · 후기 {n}개`.
- **선택지 = 각 순위의 강점**: 선택지 3개를 3위·2위·1위 강점과 같은 순서로 맞춰, 순위가 질문의 답이 되게 한다. 선택지에 답하지 않는 항목(예: 데이터에 없는 '넓이')을 넣지 않는다(11/30 시험).
- **강점 한 줄의 근거**: 원고의 상품 블록 문장 · `topic_counts.json` 에서 그 상품이 셋 중 가장 많은 항목 · 후기 예시. "셋 중 가장 많았어요"는 `topic_counts` 숫자로 확인한 것만.
- **장면마다 다른 사진**, 그 순위의 강점이 보이는 사진(예: '앞이 활짝'이면 앞이 열린 컷 — 닫힌 컷 금지, 11/30 시험).
- 같은 브랜드끼리의 순위면 "한 브랜드 안 순위"로 보일 수 있다 — 숨기지 않는다(장면마다 브랜드 표시).
- ledger `structure: "C"` · 키 `kids:{폴더}:rank` · `upload.json.product` = 1위, `extra_products` = 2·3위.

**(v1.4) 구성 B — 후기 스토리 (STEP 2-S 점수 7 이상이면 B 를 먼저 쓴다)**

| 박 | 시간 | 하는 일 | 화면 |
|---|---|---|---|
| ① 훅 = 장면 첫 줄 | 0~2초 | 후기 속 '전' 장면을 궁금하게 한 줄(`K8`) 또는 질문 → 2초 안에 답(`K7`) | 실물이 0프레임부터 크게 + 문제 장면 그림(어질러진 거실 아이콘 등) + 0.3초 사건 |
| ② 계기 | 2~6초 | "그래서 들인 게 이거" — 상품 등장 | 시그니처 기법으로 상품이 장면을 바꿈 |
| ③ 후 | 6~16초 | 후기 속 '후' 장면 + 느낌 2개 + 근거 숫자 1개 | 실물 사진을 짚으며 한 줄씩 |
| ④ 누구에게 | 16~21초 | "○○ 하는 집이면" | 상황 컷 스택 |
| ⑤ 가격·버튼 | 마지막 3~6초 | 가격(기준일) + 버튼 안내 | 가격표 + 버튼 화살표 |

- 내레이션은 "~래요·~했대요"(전해 듣는 말)로 쓴다. 스토리 전체에서 근거 숫자는 1번.
- 구성 A·B 중 무엇을 썼는지 ledger `structure: "A"|"B"` 로 남긴다(STEP 10 에서 A·B 성과 비교).

**훅 공식(회차마다 하나 — 직전 2회차와 다르게, STEP W 우선 후보 먼저)**

| 코드 | 공식 | 예 |
|---|---|---|
| `K1` 불편 직격 | 시청자의 지금 불편을 그대로 | "목으로 찬바람 들어오죠?" |
| `K2` 결과 먼저 | 쓰고 난 느낌을 0초에 | "귀까지 뜨끈해요" |
| `K3` 대상 부르기 | 누구 + 약속 | "스키장 가는 분, 이거 하나면 돼요" |
| `K4` 갈아타기 | 익숙한 대안 대신 | "목도리 말고 이거예요" |
| `K5` 숫자 한 방 | 근거 숫자 하나 | "1,405명이 따뜻하다고 한 넥워머" |
| `K6` 가격 반전 | 가격 대비 체감 | "1만3천원인데 이 정도예요" (가격은 데이터 그대로) |
| `K7` 질문 → 2초 안 정답 (v1.4) | 시청자 습관을 묻고, 둘째 문장에서 그림과 함께 답 | "아직 문 닫힌 아기 텐트 쓰세요?" → "이건 앞이 활짝 열려요" (11/30 사용자 피드백 판) |
| `K9` 욕구 탐색 질문 (v1.5 · 구성 C 기본) | 무엇을 보고 고르는지 묻고 선택지 3개 → 순위로 답 | "아기 텐트, 뭘 보고 고르세요?" → "자리? 앞 열림? 설치?" |
| `K8` 후기 장면 첫 줄 (v1.4) | 후기 속 '전' 장면을 그대로 — 결말이 궁금하게 | "장난감을 커튼 옆에 쌓아 두던 아이가 있었대요" (구성 B 전용) |

**문장 규칙**: 친구에게 말하듯 짧게(한 문장 한 마디, 25자 안팎) · 한 문장에 숫자 하나 · 광고 말("꼭"·"무조건"·"역대급"·"지금 사세요") 금지 — 대신 "바로 볼 수 있어요" · 화면 글자는 그 장면 내레이션의 말로만(숫자·버튼 안내 예외) · 숫자는 데이터 표기 그대로(`say` 에만 읽는 말) · 상품명은 `models.json.short` 로.

**대본 시험**: Agent 도구로 새 서브에이전트에게 대본 문장만 주고 "(1) 무슨 상품인지 (2) 사고 싶어졌는지 0~10과 이유 (3) 막힌 말 (4) 첫 문장만 듣고 계속 볼지"를 받는다. (2) ≥ 7 · (3) '모름' 0 · (4) 본다 — 아니면 고쳐 다시(최대 3판, 그래도 안 되면 훅을 다른 공식으로 1판 더).
   - **v1.1: 대본 시험 점수로 회차를 멈추지 않는다.** 4판 뒤에도 7 미만이면 가장 좋은 판으로 STEP 4 이하를 계속하고, 걸림돌(예: 데이터에 없는 크기·옵션)을 `concepts.md` 와 알림에 적는다. 데이터에 없는 정보를 지어 넣지 않는다.

## STEP 4. 내레이션·값 (클라우드)
1. `script.json` = `[{"key":"S1","lines":[{"text":"화면·자막","say":"읽기용(선택)"}]},…]` (S1~S5 = 박 ①~⑤).
2. `tts.py`(아래 그대로) → `python3 tts.py`. 합계 30초를 넘으면 ③의 문장 하나를 뺀다. 20초보다 짧으면 ③에 느낌 하나를 더한다.
```python
# Edge ko-KR-SunHiNeural +42%, 문장마다 따로 만들어 0.16초 간격 · 낱말 시각 → timing.json[k].words
import json, asyncio, os, subprocess, edge_tts
os.makedirs('tts', exist_ok=True)
S = json.load(open('script.json')); P = os.environ.get('HTTPS_PROXY'); GAP = 0.16; out = {}
async def one(txt, f):
    c = edge_tts.Communicate(txt, 'ko-KR-SunHiNeural', rate='+42%', proxy=P, boundary='WordBoundary'); last = 0; wb = []
    with open(f, 'wb') as o:
        async for ch in c.stream():
            if ch['type'] == 'audio': o.write(ch['data'])
            elif ch['type'] == 'WordBoundary':
                a = ch['offset'] / 1e7; b = (ch['offset'] + ch['duration']) / 1e7; wb.append([a, b]); last = b
    return last, wb
def words_for(disp, wb, t0, d):
    dw = disp.split()
    if wb and len(wb) == len(dw): return [[round(t0 + a, 3), round(t0 + b, 3), w] for (a, b), w in zip(wb, dw)]
    tot = sum(len(w) for w in dw) or 1; acc = 0; r = []
    for w in dw:
        a = t0 + d * acc / tot; acc += len(w); r.append([round(a, 3), round(t0 + d * acc / tot, 3), w])
    return r
async def main():
    for sc in S:
        k = sc['key']; t = 0; parts = []; subs = []; words = []
        for i, l in enumerate(sc['lines']):
            f = f'tts/{k}_{i}.mp3'; end, wb = await one(l.get('say', l['text']), f)
            subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f, '-t', str(end + 0.05), '-ar', '24000', '-ac', '1', f'tts/{k}_{i}.wav'], check=True)
            d = end + 0.05; subs.append([round(t, 2), round(t + d + GAP, 2), l['text']])
            words += [w + [i] for w in words_for(l['text'], wb, t, end)]; parts.append(f'tts/{k}_{i}.wav'); t += d + GAP
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'lavfi', '-i', 'anullsrc=r=24000:cl=mono', '-t', str(GAP), 'tts/gap.wav'], check=True)
        with open('tts/list.txt', 'w') as lst:
            for f in parts: lst.write(f"file '{os.path.basename(f)}'\nfile 'gap.wav'\n")
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', 'tts/list.txt', '-c:a', 'libmp3lame', '-q:a', '3', f'tts/{k}.mp3'], check=True)
        out[k] = dict(dur=round(t, 2), subs=subs, words=words)
asyncio.run(main()); json.dump(out, open('tts/timing.json', 'w'), ensure_ascii=False, indent=1)
print({k: v['dur'] for k, v in out.items()}, round(sum(v['dur'] for v in out.values()), 2))
```
3. `build_hf_vars.py` — 견본(`neck-warmer-review-4005\v2_2d\build_hf_vars.py`)처럼 `ev`(모든 사건 시각 — 문장 시작 기준, 그림은 말보다 0~0.3초 먼저) · `txt`(화면 글자) · `subs` · `words` · `scenes` · `photo`(이미지 경로 키는 `…img` 로 끝나게 — 키트가 복사) 를 `hf_vars.json` 에, 효과음 큐(반드시 `ev` 값에서만)를 `reel-final_timeline.json` 에 쓴다. 효과음: 사건 `click`·`tick`·`stamp`, 장면 경계 `whoosh`, 가격 착지 `thud`, 버튼 `chime`.
4. **실물 이미지 준비**: 상품 사진 중 **제품이 주인공인 컷**(사람 얼굴이 주인공이면 쓰지 않는다 — 얼굴이 가려진 착용 컷은 잘라서 제품 부분만) 2~4장. `rembg`(u2net)로 누끼 → `img\p{n}_cut.png`, 착용 컷은 `img\p{n}.jpg`. 격자 미리보기로 짚을 부분(기모·귀 덮개·지퍼 등)의 좌표를 재서 `photo.spots = [[x, y, "그 부분 이름"]]`.

## STEP 5. 화면 짓기 — 2D 모션그래픽 (OpenMontage HyperFrames)
① **준비**(회차 처음 1회 — 클라우드, 8번 루틴 STEP 6-OM ① 과 같다):
```bash
mkdir -p ~/clip_work && cd ~/clip_work
[ -f package.json ] || echo '{"name":"clip-work","private":true}' > package.json
npm i -s hyperframes@0.9.80 >/dev/null 2>&1
[ -d om/.venv ] || (rm -rf om && mkdir om && cd om && git init -q && git remote add origin https://github.com/OpenMontageInc/OpenMontage.git \
  && git fetch -q --depth 1 origin 2e003e65fa99a0f329478a2c1cdcf26bc481933a && git checkout -q FETCH_HEAD \
  && python3 -m venv .venv && .venv/bin/pip install -q -r requirements.txt)
cd ~/clip_work && rm -rf hfkit && git clone -q --depth 1 https://github.com/leejc0404/blog hfkit
# om_render.py · snap.js 는 8번 루틴(Schd_0and1Life-Insta.md v5.0 STEP 6-OM ①·STEP 5-OM ⑤)의 코드를 그대로 ~/clip_work 에 만든다
```
② **먼저 읽는다**: `om/skills/core/hyperframes.md`(Gotchas·Anti-patterns) · `om/.agents/skills/hyperframes-core/SKILL.md` · `om/.agents/skills/hyperframes-animation/blueprints-index.md` 와 고른 기법에 맞는 청사진·규칙 2~4개.

③ **기법 고르기 — 실물 사진을 움직이는 2D 모션 라이브러리** (prompt-motion.com 갤러리의 갈래 — Kinetic type · Product UI · Photos · Phone · Charts · Shapes · Particles — 의 **제작 어휘만** 빌린다. 원 영상·프롬프트 원문은 쓰지 않는다)

| 코드 | 기법 | 실물 사진을 어떻게 | 어울리는 박 | 기반 규칙 |
|---|---|---|---|---|
| `T1` 누끼 팝 + 그림자 | 누끼 상품이 0프레임부터 크게, 0.3초에 살짝 들리며(스프링) 바닥 그림자가 번짐 | ① | `spring-pop-entrance` |
| `T2` 2.5D 패럴랙스 | 누끼(앞)·배경 색면(뒤)·장식 선(중간)을 다른 속도로 움직여 깊이 | ①② | `viewport-change` |
| `T3` 핫스팟 짚기 | 사진 속 실제 부분(`photo.spots`)에 고리가 그려지고 선이 뻗어 감각어 라벨이 붙음 | ③ | `svg-path-draw`·`coordinate-target-zoom` |
| `T4` 줌 스루 | 카메라가 핫스팟으로 밀고 들어가 질감(기모·니트)을 가득 채움 → 다음 장면으로 빠짐 | ③ | `coordinate-target-zoom`·`multi-phase-camera` |
| `T5` 변화 와이프 | 차가운 색(전) → 따뜻한 색(후)으로 대각선 와이프, 그 위에 상품 | ② | `scale-swap-transition` |
| `T6` 막는 그림 | 바람·물방울 화살표가 날아오다 상품에 닿아 튕겨 나감(닿으면 반응) | ② | `reactive-displacement` |
| `T7` 키네틱 한 줄 | 감각어가 낱말 단위로 꽝꽝(크기 위계), 읽는 동안 정지 | ①③ | `kinetic-beat-slam` |
| `T8` 폰 화면 | 폰 틀 안에서 상품 페이지 같은 일반 카드가 스크롤되다 가격·버튼에서 멈춤(실존 앱 UI 흉내 금지 — 일반 카드) | ⑤ | `3d-page-scroll`(평면) |
| `T9` 가격표 드롭 | 가격 태그가 떨어져 상품에 꽂히고(스프링) 기준일이 작게 붙음 | ⑤ | `spring-pop-entrance` |
| `T10` 상황 컷 스택 | 착용·사용 사진 2~3장이 카드처럼 겹쳐 넘어감(스와이프) | ④ | `split-tilt-cards`(평면) |
| `T11` 근거 점판 | 점(1개 = n명)이 모여 숫자가 됨 — 근거 숫자 1번만 | ③ | `stat-bars-and-fills` |
| `T12` 입자 | 눈송이·김·반짝이 같은 입자가 장면 성격을 말함(장식 아님 — 상품의 쓰임과 연결될 때만) | ①② | `sine-wave-loop`(유한 반복) |
| `T13` 버튼 포인터 | 마지막에 화면 아래 상품 버튼 자리를 큰 화살표가 가리키며 2번 맥박 | ⑤ | `press-release-spring` |

- 회차마다 **3~4개**(⑤의 `T9` 또는 `T8` + `T13` 은 늘 포함), 그중 하나를 **시그니처**로 정한다. 직전 3회차와 시그니처가 겹치지 않게(ledger `technique`). STEP W 의 이번 주 후보를 먼저 본다.
- 공통 문법: 시그니처 장면을 먼저 설계하고 나머지가 그쪽으로 모이게 · 샷마다 카메라 움직임 1개(push-in·pull-out·pan·hold) · 등장 `expo.out`/`power3.out`, 착지·누름은 스프링 · 닿으면 반응 · 주인공에만 빛·그림자 · 발광은 한 곳 · 같은 전환 연속 금지 · 2초 넘게 그대로인 화면 금지 · 그림이 말보다 0~0.3초 먼저.
- **금지**: 3D 장면(사용자 "어색하다") · 모든 요소에 발광 · 이유 없이 도는 물체 · 리뷰 표·라벨·% 그래프 나열 · 실존 앱·쇼핑 화면 흉내 · 브랜드 로고를 따로 그리기(제품 사진에 원래 있는 것은 그대로).

④ **`om_index.html`** — 견본 회차(`v2_2d\om_index.html`)의 뼈대(`<!--HFV-->`·`vendor/gsap.min.js`·`common.css`·`common.js`·`#root[data-composition-id="main"]`·`#stage`·`__W__ __H__ __DUR__`·끝에 `window.__timelines["main"] = tl; tl.seek(0);`)를 따르고:
- 시각은 `V.ev` 에서만, 글자는 `V.txt` 에서만(따옴표 안 한글·숫자 금지 — 기호 `✔ → ↓` 는 됨), 속성 트윈·`tl.set` 만(콜백·`Math.random`·무한 반복 금지, 난수는 `HF.rng`).
- **클립 화면 가림(v2.1 — 11/30 실측으로 확정)**: 글자는 x 80~900 · y 320~1440. 위 0~300(계정 이름·'분석' 줄) · 이미지 스티커 자리 x 80~520·y 1440~1620(**영상 내내 비움**) · 정보태그 버튼 x 40~570·y 1640~1730 · 음소거 버튼 x 950~1040·y 1640~1730 · 오른쪽 x 920~1080·y 900~1700 에는 글자를 두지 않는다. 자막 상자는 아래 끝 y 1440(`bottom: 480px`). 버튼 화살표(`T13`)는 스티커 자리 바로 위에서 아래를 가리키고, 끝 안내는 "왼쪽 아래 상품을 눌러 보세요".
  - **(v2.2) 전체 화면 보기(피드 재생) 실측 — 12/01 캡처, 영상 좌표**: 위 닫기 ✕(x 40~110 · y 190~260)·분석(x 875~1035 · y 175~270) → 위 0~300 규칙 그대로 · **오른쪽 아이콘 열 x 950~1080 · y 1340~1920**(좋아요·댓글·공유·더보기) → 오른쪽 금지 구역을 y 900~1920 으로 넓힌다 · **계정 이름·설명 줄 x 0~900 · y 1720~1890** → 아래 금지 시작을 y 1720 으로 당긴다 · 상품 칩(`AI 활용`·`광고`·`AD 상품명`)은 영상 아래 밖(AD 칩 가운데 x 약 530)이라 영상 안에서 가리지는 않는다.
  - **두 화면 공통 규칙**: 글자·상품·숫자는 x 80~900 · y 320~1440 안 · y 1440~1920 에는 ▼ 화살표 말고 아무것도 두지 않는다 · 오른쪽 x 920~1080 은 y 900 아래 전부 비움 · **▼ 화살표 가운데 x 420~480**(프로필 화면 정보태그 x 40~570 과 전체 화면 AD 칩 x 약 330~740 이 겹치는 자리), 화살촉 끝 y 1430 이하 · 끝 안내 "아래 상품을 눌러 보세요"(왼쪽/가운데를 말하지 않는다 — 화면마다 자리가 다르다).
- **(v1.4) `광고` 표시 — 작게 3번만**(v1.3 '표시 없음'을 대신함): 상시 알약은 쓰지 않는다. ① 0.0~2.0초 ② 박 ③ 시작부터 2초 ③ 박 ⑤ 가격 카드가 나온 뒤부터 끝까지 — 세 구간에만 오른쪽 위(x 760~900 · y 300 안팎)에 작은 반투명 알약 `광고`(글자 30~34px, 배경과 구분되는 색). 훅 글자·상품을 가리지 않는다. 설명 첫 줄 고지(STEP 7)는 그대로.
- **낱말 강조 자막**: 8번 루틴 v5.0 STEP 5-OM ③ 의 자막 코드를 그대로(위치만 `bottom: 480px`).
- 첫 화면: 상품 이름이 아니라 **훅 문장이 가장 큰 글자**(최대 144px) + 실물 상품(화면 폭 60% 이상 — 세로로 긴 상품은 높이 700px 이상) + 0.3초 안 사건. 상품명은 ②에서 처음 작게.
- **(v1.3) 첫 1.5초 훅 — 다섯 가지를 모두 넣는다**(견본: `naver_clip\2026-11-30_aipick_humidifier\om_index.html` 의 ① 블록):
  1. **0프레임부터 움직임**: 0.0초 화면이 이미 사건 중이어야 한다(상품 흔들림·문제 그림 진동 등). 정지 화면으로 시작하지 않는다.
  2. **훅 문장 두 줄 키네틱**: 훅을 의미 단위 두 줄(`txt.hook1a`·`txt.hook1b`, 110~140px)로 나눠 첫 줄은 0프레임에 크게 꽂히고, 핵심 둘째 줄은 강조색으로 `ev.crack`(0.3초)에 크게 날아와 꽂힌다.
  3. **문제 → 해결 반전을 0.3초에**: 0~0.3초는 문제 상태(예: 빨간 테두리 번쩍임·소음 막대 진동), 0.3초에 해결 상태로 뒤집는다(빨강이 꺼지고 막대가 납작해지는 식). 상품의 쓰임과 연결된 반전만 쓴다.
  4. **0.5~1.5초에 두 번째 사건**: 상품의 실제 작동을 보여 주는 움직임(김·물·빛 등) 또는 상품명 알약 등장. 1.5초까지 화면이 멈춰 있지 않는다.
  5. **계속 밀고 들어가기**: 착지한 상품을 ② 전까지 천천히 확대(push-in)한다.
  - 처음 보는 사람 시험 (e)에서 '넘긴다'가 나오면 이 다섯 가지 중 빠진 것을 채워 다시 렌더한다.

⑥ **(v1.5 · 16번) design-taste-frontend 적용**: 회차마다 `cd ~/clip_work/{slug} && node ~/clip_work/.agents/skills/design-taste-frontend/scripts/start.mjs deal --page product --trade consumer-product --history ~/clip_work/.taste-skill/history.json` 로 배색·활자를 받고 **첫 번째를 쓴다**(11/30: 팔레트 `card-pastels` 바탕 #F7F7F5·잉크 #000·강조 #D0106F, 활자 `onest`). 바뀐 값은 `conf.json.look` 에. 원칙:
- 평면 바탕(그라데이션·발광·입자 없음) · 대비 바탕은 한 번(1위) · 보라·라벤더 금지
- 큰 활자: 숫자는 Onest 400(자간 -6%), 한글 제목은 Pretendard 600(자간 -4%) · 상품을 크게(사진 카드 920×680)
- 장면마다 다른 사진 · 같은 사실을 두 번 말하지 않음 · 사진 아래 설명 글 없음(태그는 사진 위 짧게)
- 모먼트 하나(순위 숫자 넘김) · 꾸밈 그림·아이콘 없음
- 웹 검사(`gate.mjs` 등)는 쓰지 않고 STEP 6 검수로 대신한다

⑤ **작업 공간 → 샷 점검 → 검사 → 렌더**:
```bash
cd ~/clip_work/{slug}
NEWF="C{nn}_{기법이름}"; T=~/clip_work/hfkit/tools/hf/templates/$NEWF; mkdir -p "$T" && cp om_index.html "$T/index.html" && echo '{"w":1080,"h":1920,"dur":30,"fps":30}' > "$T/template.json"
rm -rf om_ws && mkdir om_ws && NEWF=$NEWF python3 - <<'PY'
import json, os, sys; from pathlib import Path
sys.path.insert(0, os.path.expanduser("~/clip_work/hfkit/tools/hf")); import hf_render
V = json.load(open("hf_vars.json"))
hf_render.build_project(os.environ["NEWF"], V, 1080, 1920, V["dur"], 30, Path("om_ws"))
p = Path("om_ws/common.css"); p.write_text(p.read_text().replace(', "Noto Sans CJK KR"', ""))
PY
NODE_PATH=$(npm root -g) node ~/clip_work/snap.js om_ws /tmp/shot 0 0.6 {샷마다 시각…}      # 한 장으로 붙여 Read — 잘림·겹침·빈 화면·pageerror
~/clip_work/om/.venv/bin/python ~/clip_work/om_render.py om_ws reel-hf.mp4 check          # 오류 0
timeout 560 ~/clip_work/om/.venv/bin/python ~/clip_work/om_render.py om_ws reel-hf.mp4
# (11/30 실측) OM 래퍼가 실패하면: cd om_ws && HYPERFRAMES_SKIP_SKILLS=1 timeout 560 npx -y hyperframes@0.9.80 render -o ../reel-hf.mp4 --fps 30  (반드시 포그라운드 — 백그라운드는 render_cancelled_parent_exited)
python3 build_reel_sfx_v2.py reel-final_timeline.json sfx.wav && python3 mix.py && python3 verify_hf_sync.py   # 종료코드 0
```
- 검사 `errors` 는 고친다(`content_overlap` 은 퇴장을 0.2초 당기기·위치 이동). `verify_hf_sync.py` 의 정지 큐는 그 시각 사건을 크게.

## STEP 6. 검수
1. **규격**: 1080×1920 · 30fps · yuv420p · 20~30초 · AAC 2ch.
2. **숫자·사실 대조**: 화면·자막·설명의 모든 숫자·가격·감각어의 근거가 `analysis.json`·`findings.json`·`tips.json`·`models.json`·`post.txt` 에 있는지 스크립트+눈으로. 없으면 고친다.
3. **대표 프레임**(박마다 처음·가운데·끝) 한 장 → `Read`: 가림 구역에 글자 없음 · 실물 상품이 박마다 보임 · `광고` 작은 표시가 0~2초·③ 시작·⑤ 에 보임(v1.4) · 0.0·0.3·1.0·1.5초 프레임에 첫 1.5초 훅 다섯 가지가 보임(v1.3) · 버튼 화살표.
4. **처음 보는 사람 시험**(새 서브에이전트, 판마다 새로): 실제 재생 시각대로 12~16장(자막 조각마다 가운데 1장 + 0.0·1.0·1.5초) + 안내("이 장면들 외에 아무것도 보지 마세요" · "아래 자막 = 내레이션") → (0) 무슨 상품인지 (a) 왜 사고 싶어지는지(또는 왜 아닌지) (b) 끝나고 상품 버튼을 누르겠는가 0~10·이유 (c) 막힌 말·장면('모름'/'짐작') (e) 0.0·1.0·1.5초만 보고 넘기겠는가 (g) 광고처럼 거슬리는 곳·말투 (h)(구성 B 일 때) 이야기가 무엇이었는지 한 줄 — 실제 후기처럼 믿기는지.
   - **통과**: (0) 맞음 · (a) STEP 2 의 느낌 중 하나 이상을 자기 말로 · (b) ≥ 7 · (c) '모름' 0 · (e) 안 넘긴다 · (g) "속이는 느낌" 없음.
   - 실패면 지적을 한 번에 고쳐 다시 렌더·시험(최대 4판). 4판에도 안 되면 가장 점수가 높은 판을 쓴다.
   - **v1.1: 시험 점수와 관계없이 STEP 8(드라이브 업로드)까지 간다.** 7 미만이면 ledger `status: "uploaded_low"`·알림에 점수와 걸림돌을 적는다(올릴지는 사용자가 영상을 보고 정한다). 렌더 자체가 실패했을 때만 `retry`.

## STEP 7. 저장 (PC)
- `{CR}\naver_clip\{작업 폴더}\` 에: `reel-final.mp4` · `cover.jpg`(첫 화면 사건·훅·상품이 다 보이는 시각) · `stills.jpg` · `script.json` · `hf_vars.json` · `build_hf_vars.py` · `om_index.html` · `concepts.md`(사고 싶은 이유·훅·기법·시그니처·시험 판별 기록) · `upload.json`(아래) · `src\`.
- `upload.json`:
```json
{"title": "{30자 안팎 — 효익이 드러나는 상품 말 + 상황, 예: 귀까지 덮는 겨울 넥워머, 찬바람 막는 법}",
 "description": "광고 · 쇼핑 커넥트 활동으로 판매 시 수수료를 받을 수 있어요\n{사고 싶은 이유 2줄}\n{가격} ({기준일} 기준)\n{걸리는 점 팁 1줄(선택)}",
 "hashtags": ["{주제어}", "{상품군}", "{상황}", "{발행정보.txt 태그 중 2개}"],
 "product": {"name": "{models.json.name}", "short": "{short}", "connect_link": "{link}", "connect_pid": "{connect_pid}", "price_won": 0},
 "visibility_wanted": "private_first"}
```
  설명 첫 줄은 항상 광고·수수료 고지. 해시태그 3~5개.
- ledger: `clips["{src}:{폴더}:{key}"] = {date, status: "ready", hook, technique: [...], signature, title, blind: "{점수·판}"}`.

## STEP 8. 업로드 — 구글 드라이브 (v1.1 · 네이버 클립에는 올리지 않는다)
1. 파일 이름 `NAME = {작업 폴더 이름}.mp4`(예: `2026-11-29_kids_dino-toy.mp4` — 날짜 = 이 회차 실행일 KST, slug = 영문 소문자·하이픈).
2. Google Drive 커넥터로 폴더 `1TKOhyXntKPEDlLSLGla8IgN8rwCa1AOs` 의 자식 목록을 읽어 같은 이름이 있는지 본다. 있으면 덮어쓰거나 지우지 않고 `…_v2.mp4`(그다음 `_v3`)로 올린다.
3. **(v1.2) 영상 크기 제한 없음 — 크기에 맞춰 경로를 고른다.** 영상의 길이·화질·비트레이트는 STEP 5·6 에서 정한 그대로 두고, 업로드 때문에 다시 인코딩하거나 압축하지 않는다. 먼저 PC 작업 폴더의 `reel-final.mp4` 크기(바이트)와 SHA-256 을 PC 셸에서 잰다(`device_commit_files` 로 내려간 파일은 저장소가 메타데이터 상자를 붙여 클라우드 사본과 해시가 다를 수 있다 — 11/30 실측. 해시는 **올릴 그 파일**에서 잰다).
   - **③-A 커넥터(약 3.1MB 이하)**: 클라우드 사본을 `create_file`(`parentId` = 위 폴더, `contentMimeType: "video/mp4"`, `disableConversionToGoogleType: true`, `base64Content` = 파일 참조 `sha256:{그 파일의 해시}:{절대경로}`)로 올린다.
   - **③-B 브라우저(③-A 한도 초과 또는 ③-A 가 '한도 초과'로 거절)** — 11/30 실측으로 성공한 방법:
     1. 클라우드에서 `reel-final.mp4` 를 `/mnt/user-data/outputs/clip-{날짜}-{src}/{NAME}` 으로 복사한다. **`file_upload` 경로는 이 클라우드 출력 경로**다(PC 경로 `C:\…` 는 "읽을 수 없는 파일"로 거절됨 — 11/30 실측).
     2. Claude in Chrome: `tabs_context_mcp` → 새 탭에서 `https://drive.google.com/drive/folders/1TKOhyXntKPEDlLSLGla8IgN8rwCa1AOs` 를 연다.
     3. 파일 선택 창이 뜨지 않게 `javascript_tool` 로 먼저 막는다: `window.__origClick = HTMLInputElement.prototype.click; HTMLInputElement.prototype.click = function(){ if (this.type === 'file') { if (!this.isConnected) { this.style.display='none'; document.body.appendChild(this); } return; } return window.__origClick.apply(this, arguments); }`
     4. 화면의 `새로 만들기`(+ 신규) → 메뉴 `파일 업로드` 를 누른다(창은 막혀 있어 열리지 않고 숨은 `input[type=file]` 만 생긴다). `find` 로 그 `file-input` 의 ref 를 찾아 `file_upload`(paths = 1번 경로)로 올린다.
     5. 오른쪽 아래 '업로드 완료'가 보일 때까지 기다린 뒤 `HTMLInputElement.prototype.click = window.__origClick` 로 되돌리고 탭을 닫는다. Chrome 도구 한 호출 한도는 10MB 미만이다.
   - **③-B2 분할 결합(10MB 이상 · v1.5, 11/30 실측 성공 12.4MB)** — 재압축 없이 올린다:
     1. 클라우드: `split -b 6300000 -d reel-final.mp4 /tmp/part` → `/mnt/user-data/outputs/clip-{날짜}-{src}/{slug}.part0`·`.part1`(…)로 복사, 몇 초 뒤 `cat part0 part1 | sha256sum` 이 원본 해시와 같은지 확인.
     2. Claude in Chrome 새 탭에서 드라이브 폴더를 열고 `javascript_tool` 로 ③-B 3번의 클릭 막기 + 조각 수만큼 `<input type=file id=cpart{i} aria-label="cpart{i} upload">` 를 붙인다(화면 왼쪽 위 고정).
     3. `find` 로 각 input ref → `file_upload` 로 조각을 하나씩(한 호출 10MB 미만).
     4. `javascript_tool`: `window.__f = new File([...조각 files], '{NAME}', {type:'video/mp4'})` → `crypto.subtle.digest('SHA-256', …)` 값이 원본 해시와 같은지 **같음/다름만** 반환(해시 문자열을 그대로 돌려받으면 도구가 막는다).
     5. `신규` → `파일 업로드`(창은 막혀 있음) → `window.__lastFileInput` 에 `DataTransfer` 로 `__f` 를 넣고 `change` 이벤트 → 오른쪽 아래 '업로드 완료' 확인.
     6. 클릭 원복·임시 input 제거 → 탭 닫기 → `search_files` 로 이름·바이트 확인. `drive.route = "browser-split"`.
   - **③-C 사용자 몫(③-B·③-B2 를 모두 쓸 수 없을 때)**: 영상은 PC 작업 폴더에 `{NAME}` 으로 둔다. 이것은 **실패가 아니다** — ledger `status: "ready_manual_upload"`, 알림 첫 줄에 `📤 드라이브 수동 업로드 필요 {NAME} ({크기}MB)` 를 쓴다.
   - 올린 뒤(③-A·③-B) Google Drive 커넥터 `search_files`(`parentId = '{폴더 id}' and title contains '{slug}'`)로 이름·크기(바이트)가 올린 파일과 맞는지 확인한다.
4. ③-A·③-B·③-B2 가 오류로 실패하면 같은 경로로 1회 재시도 → 그래도 실패면 다음 경로(③-A → ③-B → ③-B2 → ③-C)로 내려간다. ③-C 에 이르면 PC 작업 폴더의 영상은 그대로 두고 알림에 이유를 한 줄 적는다.
5. `upload.json` 에 `drive = {name, file_id, url, route: "connector"|"browser"|"browser-split"|"manual", bytes}` 를 더하고, ledger `upload = {drive_name, drive_url, date, route}`·`status = "uploaded"`(시험 7 미만이면 `"uploaded_low"` · ③-C 면 `"ready_manual_upload"`).
6. 사용자 몫(알림에 적는다): 드라이브에서 영상을 폰에 받아 네이버 앱으로 클립 업로드 → (v2.1) **이미지 스티커**: 올리기 전 편집 화면 '스티커 → 정보 스티커 → 쇼핑'에서 `upload.json.product.short`(또는 `connect_pid`)로 상품 1개(순위형은 1위 · 여러 개를 붙일 수 있으면 `extra_products` 2·3위도)를 고르고 **스티커 자리(왼쪽 아래, 끝 ▼ 화살표 바로 아래)** 에 놓는다 → '새 동영상' 화면의 **정보태그**에도 같은 상품(정보태그는 왼쪽 아래 상품 이름 버튼으로 붙는다) → `upload.json` 의 제목·설명·해시태그 붙여넣기 · 커버 = 1.6초 장면 · 전체 공개는 끄고 먼저 확인 · AI 활용 켜기 · 광고·협찬은 자동으로 켜진 그대로. 이미 올린 클립은 '수정 → 고급'에서 스티커를 붙인다(미확인 경로 — 메뉴가 다르면 사용자 캡처로 고친다).
7. ⛔ 드라이브 공유 설정 변경·파일 삭제·다른 폴더 이동 금지. 네이버 로그인·클립 게시 금지.

## STEP 9. 알림 (PushNotification 1회 · 한글)
- (v2.0) 순위형(15번) 완료: 첫 줄은 아래 완료와 같고 + `🏆 순위: 1 {1위}({n}) · 2 {2위}({n}) · 3 {3위}({n}) — 기준 '{라벨}'` · `🧪 시험: 버튼 {b}/10` · `🛒 스티커: "{1위 short}"` · `📋 제목` · `🔗` (훅 코드·기법 줄은 쓰지 않는다).
- 완료: `🎬 {N}. 네이버 클립 {날짜} {src} — {short} {길이}초 · 드라이브 업로드 완료 {파일 이름}` + 줄: `📝 소재: {블로그 제목}(발행 예정일 {MM/DD} 기준)` · `🪝 훅: {코드} "{첫 문장}"` · `✨ 기법: {T 코드들}(시그니처 {T})` · `🧪 시험: 버튼 {b}/10 · {판}판{ · 걸림돌: …(7 미만일 때)}` · `🛒 스티커: 앱 '정보 스티커 → 쇼핑'에서 "{short}"` · `📋 제목: {upload.json.title}` · `🔗 {드라이브 파일 주소}`.
- 소재 없음: 알림 보내지 않는다(실행 기록만).
- 실패: `⏸️ {N}. 네이버 클립 {날짜} {src} — {단계}에서 멈춤: {사유 한 줄}`.
- (v1.2) 드라이브 수동 업로드(STEP 8 ③-C): 완료 알림 형식 그대로, 첫 줄만 `📤 {N}. 네이버 클립 {날짜} {src} — {short} {길이}초 · 드라이브 수동 업로드 필요 {파일 이름} ({크기}MB)` + `📁 PC: naver_clip\{작업 폴더}\{파일 이름}`.

## STEP 10. 성과 (매주 월요일 aipick 회차에서만)
- 공개된 클립(ledger `status: "posted"`)의 조회·좋아요를 클립 크리에이터 화면에서 읽기만 해서 ledger `stats[날짜]` 에 적고, 14번(쇼핑 커넥트 실적 수집)의 상품별 클릭·판매 기록(`{CR}\…` 14번 문서가 적는 파일)이 있으면 같은 상품의 클립 공개일 전후를 나란히 적는다. 훅 공식·시그니처 기법별 평균을 `refs\{YYYY-Www}.md` 끝에 표로 — 3편 이상 쌓인 것 중 가장 나쁜 조합은 다음 주에 쓰지 않는다.

---

## 🚨 오류 처리

| 상황 | 조치 |
|---|---|
| PC 미연결 | 아무것도 바꾸지 않고 실패 알림 |
| 소재 없음 | 실행 기록만(알림 없음) |
| Edge 음성 실패 | 1회 재시도 → 실패 알림, `retry` |
| OpenMontage 준비·렌더 실패 | 1회 재시도 → 키트 기본 렌더(`hf_render.py`, 같은 작업 공간 템플릿) → 실패면 `retry` |
| 싱크·시험 불통과 | STEP 6 대로 고쳐 다시(통과 전에는 업로드하지 않는다) |
| 구글 드라이브 업로드 실패 | (v1.2) 크기 때문에 재압축하지 않는다 · ③-A 커넥터 → ③-B 브라우저 → ③-B2 분할 결합(v1.5) → ③-C 사용자 몫 순으로 내려간다(STEP 8 ③·④) · PC 폴더에 영상 보존 |
| (v1.5) design-taste-frontend 설치 실패 | `_tools\nc5_rank\conf.json` 의 11/30 배색·활자를 그대로 쓰고 경고 한 줄 |
| (v1.5) 글의 상품이 3개 미만(순위형 불가) | 구성 A 로 진행 |
| 어제 발행 kids 글 없음 | STEP 1-K 3번(최근 7일) → STEP 1 공통 |
| 9번·12번이 아직 쓰는 중 | 그 폴더 건너뜀 |
| (v1.4) 네이버 클립 페이지가 브라우저에서 안 열림 | 막힌 것으로 끝(우회 재시도 금지) — STEP W ①·② 경로로 레퍼런스를 모은다 |
| (v1.4) 스토리 재료 부족(STEP 2-S 7점 미만) | 구성 A 로 진행, `concepts.md` 에 이유 한 줄 |

## ⚠️ 전제조건 (사용자 몫)

| 항목 | 상태 |
|---|---|
| 이 문서 `{CR}\blog\Schd_NaverClip.md` 저장 | ⬜ |
| 예약 작업 2개: `15. 네이버 클립 — aipick`(매일 05:00) · `16. 네이버 클립 — kids`(매일 05:30) — 같은 이 문서를 쓴다 | ✅ 2026-11-28 등록 · 두 작업에 '이 컴퓨터 필요' 켜기 ⬜ |
| 네이버 클립 채널(aipick·kidspick 계정) · 쇼핑 커넥트 크리에이터 연결 | ⬜ 확인 필요 — 어느 네이버 계정으로 올릴지 |
| 브라우저(내장 또는 Chrome)에 그 계정 로그인 | ⬜ |
| 첫 업로드 뒤 폰 화면 캡처 1장(가림 구역 확정) | ✅ 2026-11-30 정보태그 버튼 캡처로 확정(v2.1) · ✅ 2026-12-01 전체 화면 보기 캡처(v2.2) · 이미지 스티커를 붙인 화면 캡처 1장 ⬜(스티커 크기 확인용) |
| (v1.4) 잘된 쇼핑 클립을 보면 캡처·링크를 `naver_clip\refs\inbox\` 에 넣기(STEP W ①) | ⬜ 수시 |
| (v1.4) 네이버 클립 앱에 광고 표시(유료 광고 포함) 설정이 있으면 업로드 때 켜기 | ⬜ 확인 권장 |
| 상품 사진 사용(판매자 상세 사진) 가능 여부 — 쇼핑 커넥트 이용 조건 | ⬜ 확인 권장 |

## 원라이너
(v2.0 · 15번 기본) 원천 정하기(0) → 완성 글 고르기·세 상품 데이터 복사(1) → 갈림길(R-0) → 순위 데이터 `data.js`(R-1) → 세 상품 누끼(R-2) → 키트로 박 점검·비트·60fps 렌더(R-4) → 규격·사실 대조·처음 보는 사람 시험(R-5) → 저장(7) → 드라이브 업로드(8) → 알림(9) → 실행 기록.
(16번 · 구성 A·B·C) 원천 정하기(0) → kids 는 어제 발행 예정 글 전체로 1~3위 순위형(1-K 6 · 구성 C · 욕구 탐색 질문 훅 · design-taste-frontend 배색·활자) · aipick 은 완성된 글의 1위 상품 중 아직 클립이 없는 것(1) → 리뷰를 사고 싶은 이유로 번역(2) → 후기 스토리 뽑기(2-S) → 훅 공식·구성 A/B 5박 대본·대본 시험(3) → Edge 음성 + 낱말 시각(4) → 실물 사진 누끼·핫스팟 → 2D 기법 3~4개(시그니처 1)로 회차 화면 → 샷 점검·검사·렌더·싱크(5) → 규격·사실 대조·처음 보는 사람 시험(버튼 ≥ 7)(6) → PC 저장·`upload.json`(7) → 구글 드라이브 `naver_clip` 에 `{날짜}_{src}_{slug}.mp4` 업로드(8 — 크기 제한 없음: 커넥터 → 브라우저 → 사용자 몫, 클립 게시·스티커는 사용자 폰) → 알림(9) → 주 1회 성과(10) → 실행 기록.

---

## 🧾 마지막 STEP — 실행 기록 한 줄 (관제탑용)
어떤 경로로 끝나든 끝내기 직전에 `{CR}\control_tower\runs\YYYY-MM.jsonl` 에 한 줄(없으면 만든다, 기존 줄은 고치지 않는다).
```bash
python3 - <<'PY'
import json, os, datetime
now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))
root = os.path.expanduser("~/mnt/Claude/control_tower/runs"); os.makedirs(root, exist_ok=True)
rec = {"routine": "{N}. 네이버 클립", "file": "Schd_NaverClip.md", "date": now.strftime("%Y-%m-%d"),
       "start": "{시작 HH:MM}", "end": now.strftime("%H:%M"), "result": "{성공|부분|건너뜀|실패}",
       "count": 0, "summary": "{src} {한 줄 요약}", "warnings": []}
with open(os.path.join(root, now.strftime("%Y-%m") + ".jsonl"), "a", encoding="utf-8") as f:
    f.write(json.dumps(rec, ensure_ascii=False) + "\n")
PY
```
