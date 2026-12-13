[루틴 : KoreaPlug-Verdict — v1.0 · 2026-12-13]

조치의 결과를 숫자로 판정해 **저장소와 Notion 두 곳에 남기는** 루틴이다. 2026-11-26 조치의 14일 판정이 실행만 되고 기록이 사라진 일이 있어 만들었다. 모든 출력은 한글.

## 판정 대상 (이 표만 고친다)

| 라벨 | 조치일 | 조치 | 대상 글(슬러그) | 판정일 |
|---|---|---|---|---|
| `full-review-1126` | 2026-11-26 | 지침 v13.11~13.13 · 제목 교체 · 약과 본문 재구성 | yakgwa-korean-traditional-dessert-revival, why-do-koreans-say-imnida, korea-airport-liquid-rules, korea-bus-tap-out, eating-on-korean-subway, gwangjang-market-chuseok, korean-drinking-age | 14일 완료(2026-12-13) · 28일 2026-12-27 이후 |
| `yakgwa-restore` | 2026-12-13 | 약과 글을 10-29 판(2,481단어)으로 복원 | yakgwa-korean-traditional-dessert-revival | 14일 2026-12-30 이후 · 28일 2027-01-13 이후 |
| `strike-cleanup` | 2026-12-13 | 철회된 파업 내용 삭제·제목 교체 | korail-strike, seoul-subway-strike | 14일 2026-12-30 이후 |
| `imnida-title-restore` | 2026-12-13 | imnida 제목을 11-25 이전 문구로 복원(11-26·11-30 교체 뒤 14일 클릭 12 → 3, 노출 동일) | why-do-koreans-say-imnida | 14일 2026-12-30 이후 |
| `titles-1210` | 2026-12-10 | 제목 재교체 3편(11-26 교체분의 14일 클릭: 공항 액체 10 → 1 · 버스 하차 10 → 3 · KTX 식사 13 → 5). **판정 기준: 뒤 14일 클릭이 11-12~11-25의 클릭(10 · 10 · 13)에 못 미치면 11-25 이전 제목으로 되돌린다** — 이전 제목: `Korea Airport Liquid Rules: 10.7 Tons of Kimchi Never Left Incheon` / `Korea Bus Tap Out: The Beep at the Back Door Is Worth ₩1,500` / `Eating on Korean Subway: No Law Stops You. Article 34 Might.` | korea-airport-liquid-rules, korea-bus-tap-out, eating-on-korean-subway | 14일 2026-12-27 이후 |
| `drinking-age-685` | 2026-12-10 | 음주 연령 글 본문 2,244 → 685단어 | korean-drinking-age | 14일 2026-12-27 이후 · 28일 2027-01-10 이후 |

## 절차

1. 오늘(KST)이 판정일을 지난 행마다 실행한다. 지난 행이 없으면 `⏭️ KoreaPlug-Verdict — 오늘 판정할 조치 없음` 한 줄만 내고 끝낸다. 같은 라벨·같은 일수의 `reports/KoreaPlug-Verdict-{라벨}-*.md`가 이미 있으면 다시 만들지 않는다.
   ```bash
   python3 tools/kp_verdict.py --action {조치일} --days {14|28} --label {라벨}-{14|28}d --pages {슬러그,슬러그}
   ```
   키는 `GSC_SA_JSON`(`tools/gsc_pull.py`와 같다). 수집 실패면 원인을 4번 알림에 적고 끝낸다 — 숫자를 추정해 쓰지 않는다.
2. 생성된 `reports/KoreaPlug-Verdict-*.md`를 읽고 맨 아래에 `## 판정` 을 덧붙인다: 대상 글의 증감과 '나머지(대조)'의 증감을 나란히 적고 `효과 있음 / 없음 / 판단 불가(클릭 10 미만 또는 대조와 같은 방향)` 중 하나로 쓴다. 구글 코어 업데이트 진행 기간이 구간에 걸치면 그 사실을 적는다.
3. **남기기 (둘 다 필수)**: ① 그 파일을 커밋하고 이 세션에 지정된 브랜치로 푸시한다 ② Notion `📈 KoreaPlug GSC 월간 성과 리포트`(398bfe4a-2ae1-8150-93c4-fb98977c64bf) 「리포트 (최신순)」 맨 위에 `> 📏 {오늘} 조치 판정 — {라벨}: {대상 클릭 앞→뒤} / 대조 {앞→뒤} → {판정}` 한 줄을 넣는다.
4. PushNotification 1회: `📏 KoreaPlug 판정 {라벨}: 대상 {±n%} / 대조 {±n%} → {판정}`.

## 지키는 것

- 글·제목·설정을 고치지 않는다 — 이 루틴은 읽고 기록만 한다. 표에 '되돌린다'고 적힌 판정 기준에 걸리면 되돌리지 말고 알림에 `되돌림 필요: {슬러그}`를 적어 사용자가 정하게 한다
- 새 조치를 하면 위 표에 행을 추가한다(라벨 · 조치일 · 대상 글 · 판정일). 표에 없는 조치는 판정되지 않는다
- 자격증명 값은 출력하지 않는다
