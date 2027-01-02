# SureView 숏츠 실행 기록

## 2027-01-02 15:12 KST 회차
- S0 저장소 준비 성공 (작업 폴더에 clone 되어 있음, origin/main 동기화. add_repo 도구는 이 세션에 없음)
- S1 대상 없음(이미 제작됨) - list_posts(since 12-30, 8건) 블로그 글은 [감리사로 가는 길] 21 post_c2260a36e4fcc779 · [주간 시황] post_cc6f50e65f2a838c 2건뿐이고 둘 다 shorts/index.json 에 있음. [주간 AI] 이번 주 글은 아직 없음(최신은 12-26 post_34d9a92d445bc64a, 이미 index 에 있음)
- 참고: 10:12 회차가 넘긴 확인 - 틱톡 예약 2편 모두 published (gamli post_bd16adaa083015db video/7726063767955442965 · market post_6130c6c21b62e8b5 video/7726049602184645896). index 의 tiktokUrl 2건을 실제 주소로 바꿈
- 참고: 유튜브 예약 2편(post_663de2d927e9a447 17:10 / post_9520c9f1b83706f5 20:15 KST)은 아직 scheduled(예약 시각 전). 릴스 2편 published 그대로. 클립 2건(post_070590df479f4b18 · post_2e916a264316effb)과 블로그 글 2편은 여전히 publishing - 네이버 확장 offline(마지막 접속 01-02 13:20 KST), 켜지면 자동으로 나감. failed 가 아니라 대기라 다시 보내지 않음
- S2~S8 건너뜀(대상 없음. 성과는 10:12 회차에 읽음)
- ★뒤 회차가 볼 것: (01-03 회차) 유튜브 예약 2편 발행 여부 확인 후 youtubeUrl 을 실제 주소로, youtube_daily_cap 으로 실패했으면 그 편만 다시 예약. 클립 2건이 나갔으면 clipUrl, 블로그 글 2편이 나갔으면 naverUrl 을 채운다. 주간 AI 글이 새로 올라오면 그 편만 만든다
- S9 끝

## 2027-01-02 10:12 KST 회차
- S0 저장소 준비 성공 (작업 폴더에 clone 되어 있음, origin/main 9942d06 동기화. add_repo 도구는 이 세션에 없음)
- S1 대상 2건 - [감리사로 가는 길] 21. AI 학습 데이터 검증, 데이터가 전부다 (post_c2260a36e4fcc779) / [주간 시황] 코스피 -1.31%, 코스닥 +5.68% - 반도체에서 2차전지·바이오로 이동한 폐장 주간 (post_cc6f50e65f2a838c). 둘 다 status publishing(네이버 확장 offline 대기) - 본문은 uplika 기록에 있어 영상은 만들고 네이버 글 주소는 빼고 올린다. [주간 AI] 이번 주 글 없음(list_posts since 12-30 2건에 없음. 최신은 12-26 post_34d9a92d445bc64a 로 이미 index 에 있음) - 주간 AI 편은 만들지 않는다
- S2 설치 성공 (sherpa-onnx, npm rc=0)
- S3 gamli 렌더 성공(18.58초) / market 렌더 성공(18.05초)
- 적용: strategy 맨 위(12-30 일곱째 점검) 실험 J(21편 글 제목에 수험·직업 낱말이 없어 검색어 자리에 「하는 일」) · 실험 I(유튜브 순서 정보시스템감리 → 주간 시황, 한도에 걸리면 정보시스템감리 17:10 · 주간 시황 20:15 KST 예약) · 주간 시황 기본 꼴(수급 주체 「개인 2.2조, 누가 받았나?」) · ask 번호 고르기 꼴 · 캡션 첫 줄 훅 + 커버
- S4 gamli · market 검증 통과 - 두 편 모두 1080x1920 + 오디오, 3장면(0.8초 훅 · 9초 표 · 끝 1초 전 블로그 안내) 직접 확인: 잘림·겹침·줄 넘침 없음, 표와 주소 줄 y 1400 위, 3장에 blog.naver.com/sureview26 보임, MindLumi 문구 없음. 표·음성·blog.sub 를 원문과 직접 대조 + 서브에이전트 교차 점검: 수치·날짜·이름 불일치 0건. 고친 것 없음
- S5 저장 성공 - 커밋 3823a0f, shorts/{gamli,market}/20270102.mp4 + _cover.jpg
- S6 gamli 릴스 = published (post_070590df479f4b18, https://www.instagram.com/reel/DhrLkkrOsWR/), 클립 = publishing(네이버 확장 offline 대기열, 같은 post), 유튜브 = failed(youtube_daily_cap: "Uplika's daily YouTube upload limit has run out ... refills at 2027-01-02 08:00 UTC") → 유튜브만 17:10 KST 예약(post_663de2d927e9a447), 틱톡 = scheduled 10:33 (post_bd16adaa083015db)
- S6 market 릴스 = publishing(확인 중) · 클립 = publishing(네이버 확장 offline 대기열) (post_2e916a264316effb), 유튜브 = scheduled 20:15 KST (post_9520c9f1b83706f5), 틱톡 = scheduled 10:38 (post_6130c6c21b62e8b5)
- S6 실험 I 적용: 유튜브 한도(youtube_daily_cap)에 걸려 예약 발행. 정보시스템감리 17:10 KST · 주간 시황 20:15 KST(주간 AI 편은 이번 주 글이 없어 없음). gamli 첫 발행(post_070590df479f4b18)의 유튜브 failed 는 retry 하지 않는다(예약분과 중복된다). 네이버 글 2편이 아직 안 나가 유튜브 설명에 글 주소 없음. S7 index 2건 추가(커밋 976ba76)
- S6 market 릴스 = published (https://www.instagram.com/reel/DhrLohniJEe/). 두 편 모두 클립은 publishing(네이버 확장 offline, 마지막 접속 01-01 11:18 KST. 켜지면 자동으로 나감, 대기 7일). 클립은 failed 가 아니라 대기라 다시 보내지 않음
- S7 index 2건에 릴스 주소 반영(유튜브·틱톡은 예약 postId, 클립은 대기 postId, naverUrl 은 글이 나간 뒤 채움), playbook 관찰 1줄
- S8 성과 읽음(01-02 10:24) - 12-26 편 유튜브 18 / 0 / 0 (정보시스템감리 편 0 → 3 → 4 → 5 → 12 → 18, 주간 두 편은 이레째 0회), 틱톡 54 / 57 / 81. 12-19 정보시스템감리 유튜브 175(그대로), 12-12 정보시스템감리 유튜브 219 → 223. 시청자 댓글 0건(유튜브 댓글 수 1은 운영 계정 첫 댓글). 못 읽음: 12-26 릴스·클립(확장 offline), 12-19 · 12-12 주간 편, 12-05 이전 편, 블로그, 틱톡·클립 댓글(도구 미지원). `_analytics/history.json` 에 누적
- ★뒤 회차가 볼 것: (15:12) 틱톡 예약 2편(post_bd16adaa083015db 10:33 / post_6130c6c21b62e8b5 10:38)의 발행 여부를 get_post 로 확인하고 index 의 tiktokUrl 을 실제 주소로 바꾼다. (01-03 회차) 유튜브 예약 2편(post_663de2d927e9a447 17:10 / post_9520c9f1b83706f5 20:15)의 발행 여부를 확인하고 youtubeUrl 을 실제 주소로 바꾼다. youtube_daily_cap 으로 실패했으면 그 편만 유튜브로 다시 예약한다. 클립 2건(post_070590df479f4b18 · post_2e916a264316effb)이 나갔으면 clipUrl 을, 블로그 글 2편이 나갔으면 naverUrl 을 채운다. 두 글 모두 index 에 있으므로 다시 만들지 않는다. gamli 첫 발행의 유튜브 failed 는 retry 하지 않는다. 주간 AI 글이 새로 올라오면 그 편만 만든다(유튜브는 한도에 걸리면 20:10 KST 예약)
- S9 끝

## 2026-12-27 15:12 KST 회차
- S0 저장소 준비 성공 (작업 폴더에 clone 되어 있음, origin/main 동기화. add_repo 도구는 이 세션에 없음)
- S1 대상 없음(이미 제작됨) - list_posts(since 12-24, 12건) 시리즈별 최신 글 3건([감리사로 가는 길] 20 post_66d08412ef92ec7d, [주간 AI] post_34d9a92d445bc64a, [주간 시황] post_b84f08462a706ef0) 모두 shorts/index.json 에 있음. 12-25 22:46Z 이후 새 블로그 글 없음
- 참고: 12-26 숏츠 3편은 유튜브·릴스·클립·틱톡 모두 published 그대로. 대기·실패로 남은 채널 없음(ai 첫 발행 post_d35fa581cda14112 의 유튜브 failed 는 예약분 post_24c4db1ba364b857 로 이미 나감)
- S2~S8 건너뜀(대상 없음)
- S9 끝

## 2026-12-27 10:12 KST 회차
- S0 저장소 준비 성공 (작업 폴더에 clone 되어 있음, origin/main 동기화. add_repo 도구는 이 세션에 없음)
- S1 대상 없음(이미 제작됨) - list_posts(since 12-24, 12건) 시리즈별 최신 글 3건([감리사로 가는 길] 20 post_66d08412ef92ec7d, [주간 AI] post_34d9a92d445bc64a, [주간 시황] post_b84f08462a706ef0) 모두 shorts/index.json 에 있음. 12-25 22:46Z 이후 새 블로그 글 없음
- 참고: 12-26 회차가 넘긴 확인 - 유튜브 예약 3편 모두 published (ai post_24c4db1ba364b857 watch?v=xoRla7l-k28 / market post_29cd91d5c43ea432 watch?v=j9TFqE3S27k / gamli post_6d9f64aae90d7078 watch?v=39CnBpIOAk8). index 의 youtubeUrl 3건은 이미 실제 주소로 들어가 있어 고칠 것 없음. 12-26 편은 네 채널 모두 published (ai 첫 발행 post_d35fa581cda14112 의 유튜브 failed 는 예약분으로 이미 나감)
- S2~S8 건너뜀(대상 없음)
- S9 끝

## 2026-12-26 15:12 KST 회차
- S0 저장소 준비 성공 (작업 폴더에 clone 되어 있음, origin/main ae1c0fb 동기화. add_repo 도구는 이 세션에 없음)
- S1 대상 없음(이미 제작됨) - list_posts(since 12-23, 12건) 시리즈별 최신 글 3건([감리사로 가는 길] 20 post_66d08412ef92ec7d, [주간 AI] post_34d9a92d445bc64a, [주간 시황] post_b84f08462a706ef0) 모두 shorts/index.json 에 있음. 12-25 22:46Z 이후 새 블로그 글 없음
- 참고: 10:12 회차가 넘긴 확인 - 틱톡 예약 3편 모두 published (post_1560d4535e2d05e8 / post_c469cdefc80a2fb9 / post_c80a75e5cc806bbd). index 의 tiktokUrl 3건은 이미 실제 주소로 들어가 있어(ops 12:05 커밋 c17cc60) 고칠 것 없음
- 참고: 유튜브 예약 3편(post_24c4db1ba364b857 17:10 / post_29cd91d5c43ea432 17:15 / post_6d9f64aae90d7078 17:20 KST)은 아직 scheduled(예약 시각 전). 릴스·클립 3편은 published 그대로. ai 첫 발행(post_d35fa581cda14112)의 유튜브 failed(youtube_daily_cap)는 예약분이 대신하므로 그대로 둠
- S2~S8 건너뜀(대상 없음. 성과는 10:12 회차에 읽음)
- ★뒤 회차가 볼 것: (12-27 회차) 유튜브 예약 3편의 발행 여부를 get_post 로 확인하고 index 의 youtubeUrl 을 실제 주소로 바꾼다. youtube_daily_cap 으로 실패했으면 그 편만 유튜브로 다시 예약한다. 세 글 모두 index 에 있으므로 다시 만들지 않는다
- S9 끝

## 2026-12-26 10:12 KST 회차
- S0 저장소 준비 성공 (작업 폴더에 clone 되어 있음, origin/main 34b1d91 동기화. add_repo 도구는 이 세션에 없음)
- S1 대상 3건 - [감리사로 가는 길] 20. AI 감리 실전, AI 사업 감리에서 확인하는 다섯 가지 (post_66d08412ef92ec7d) / [주간 AI] 미 의회 AI칩 수출통제법 통과, 엔비디아 등급 강등 - Claude 5.6·GPT-Ada 공개 (post_34d9a92d445bc64a) / [주간 시황] 코스피 +1.86% 5,246 회복 - 기관이 4조 받아낸 한 주, 주도는 자동차·방산 (post_b84f08462a706ef0). 셋 다 네이버 published, index 에 없음
- S2 설치 성공 (sherpa-onnx, npm rc=0)
- S3 ai 렌더 성공(18.26초) / market 렌더 성공(18.05초) / gamli 렌더 성공(19.41초)
- 적용: strategy 맨 위(12-23 여섯째 점검) 실험 G(주간 AI 소재를 직접 써 볼 수 있는 것으로 - 카카오 「하츠」. 국내 서비스이고 글이 공개일·베타 시작일을 적음) · 실험 H(유튜브 순서 주간 AI → 주간 시황 → 정보시스템감리) · 주간 시황 기본 꼴(수급 주체 「팔린 4조원, 누가 받았나?」) · 정보시스템감리 규칙(정보시스템감리사 + 검색어 「AI」). ask 번호 고르기 꼴, 캡션 첫 줄 훅 + 커버 계속
- S4 ai · market · gamli 검증 통과 - 세 편 모두 1080x1920 + 오디오, 3장면(0.8초 훅 · 9초 표 · 끝 1초 전 블로그 안내) 직접 확인: 잘림·겹침·줄 넘침 없음, 3장에 blog.naver.com/sureview26 보임, MindLumi 문구 없음. 표·음성·blog.sub 를 원문과 직접 대조 + 서브에이전트 교차 점검 불일치 0건. 고친 것 없음
- S5 저장 성공 - 커밋 a088c2c, shorts/{gamli,ai,market}/20261226.mp4 + _cover.jpg. media_from_url 6건 등록
- S6 ai 릴스/클립 = published·published (post_d35fa581cda14112), 유튜브 = failed(youtube_daily_cap: "Uplika's daily YouTube upload limit has run out ... refills at 2026-12-26 08:00 UTC") → 유튜브만 17:10 KST 예약(post_24c4db1ba364b857), 틱톡 = scheduled 10:43 (post_c469cdefc80a2fb9)
- S6 market 릴스/클립 = published·published (post_275a038fffd780d9), 유튜브 = scheduled 17:15 KST (post_29cd91d5c43ea432), 틱톡 = scheduled 10:48 (post_c80a75e5cc806bbd)
- S6 gamli 릴스/클립 = published·published (post_581732d3e7f63bf6), 유튜브 = scheduled 17:20 KST (post_6d9f64aae90d7078), 틱톡 = scheduled 10:38 (post_1560d4535e2d05e8)
- S6 실험 H: 유튜브는 예약 발행, 순서 주간 AI 17:10 → 주간 시황 17:15 → 정보시스템감리 17:20 KST. 틱톡 · 릴스 · 클립 순서는 지난주 그대로. ai 첫 발행(post_d35fa581cda14112)의 유튜브 failed 는 retry 하지 않는다(예약분과 중복된다). 영상 파일은 uplika 에 12-28 10:19 KST 까지 보관
- S7 index 3건 추가(유튜브·틱톡은 예약 postId), playbook 관찰 1줄
- S8 성과 읽음(12-26 10:25) - 12-19 편 유튜브 168 / 0 / 0 (정보시스템감리 편 160 → 168, 주간 두 편은 이레째 0회), 틱톡 77 / 73 / 79, 클립 0 / 0 / 0, 릴스 정보시스템감리 0. 12-12 편 유튜브 192 / 7 / 4, 틱톡 82 / 63 / 389 (주간 시황 편 346 → 389). 시청자 댓글 0건(유튜브 댓글 수 1은 운영 계정 첫 댓글). 못 읽음: 12-19 릴스 주간 2편, 12-12 릴스·클립, 12-05 이전 편, 블로그, 틱톡·클립 댓글(도구 미지원). `_analytics/history.json` 에 누적
- ★뒤 회차가 볼 것: (15:12) 틱톡 예약 3편(post_1560d4535e2d05e8 10:38 / post_c469cdefc80a2fb9 10:43 / post_c80a75e5cc806bbd 10:48)의 발행 여부를 get_post 로 확인하고 index 의 tiktokUrl 을 실제 주소로 바꾼다. (12-27 회차) 유튜브 예약 3편(post_24c4db1ba364b857 17:10 / post_29cd91d5c43ea432 17:15 / post_6d9f64aae90d7078 17:20)의 발행 여부를 확인하고 index 의 youtubeUrl 을 실제 주소로 바꾼다. youtube_daily_cap 으로 실패했으면 그 편만 유튜브로 다시 예약한다. 세 글 모두 index 에 있으므로 다시 만들지 않는다. ai 첫 발행(post_d35fa581cda14112)의 유튜브 failed 는 retry 하지 않는다
- S9 끝

## 2026-12-20 15:12 KST 회차
- S0 저장소 준비 성공 (작업 폴더에 clone 되어 있음, origin/main a75dc0c 동기화. add_repo 도구는 이 세션에 없음)
- S1 대상 없음(이미 제작됨) - list_posts(since 12-17, 12건) 시리즈별 최신 글 3건([감리사로 가는 길] 19 post_27a35d84d91a58a7, [주간 AI] post_00ee722515d5c120, [주간 시황] post_5a6eb242428b4268) 모두 shorts/index.json 에 있음. 12-18 22:44Z 이후 새 블로그 글 없음
- 참고: 12-19 숏츠 3편은 유튜브·릴스·클립·틱톡 모두 published 그대로. 대기·실패로 남은 채널 없음(gamli 첫 발행 post_c6f63ba32b530dec 의 유튜브 failed 는 예약분 post_1b311f0bc773e1f7 로 이미 나감)
- S2~S8 건너뜀(대상 없음)
- S9 끝

## 2026-12-20 10:12 KST 회차
- S0 저장소 준비 성공 (작업 폴더에 clone 되어 있음, origin/main 1725c75. add_repo 도구는 이 세션에 없음)
- S1 대상 없음(이미 제작됨) - list_posts(since 12-17, 12건) 시리즈별 최신 글 3건([감리사로 가는 길] 19 post_27a35d84d91a58a7, [주간 AI] post_00ee722515d5c120, [주간 시황] post_5a6eb242428b4268) 모두 shorts/index.json 에 있음. 12-18 22:44Z 이후 새 블로그 글 없음
- 참고: 12-19 회차가 넘긴 확인 - 유튜브 예약 3편 모두 published (gamli post_1b311f0bc773e1f7 watch?v=wDmpZrNAjvc / ai post_43365e8ad6ebb6e8 watch?v=IEHXhuxvCyQ / market post_fa999a81b2115670 watch?v=it1uiXhJ5HU). index 의 youtubeUrl 3건은 이미 실제 주소로 들어가 있어 고칠 것 없음. 12-19 편은 네 채널 모두 published
- S2~S8 건너뜀(대상 없음)
- S9 끝

## 2026-12-19 15:12 KST 회차
- S0 저장소 준비 성공 (작업 폴더에 clone 되어 있음, origin/main 9950cdc 동기화. add_repo 도구는 이 세션에 없음)
- S1 대상 없음(이미 제작됨) - list_posts(since 12-16, 12건) 시리즈별 최신 글 3건([감리사로 가는 길] 19 post_27a35d84d91a58a7, [주간 AI] post_00ee722515d5c120, [주간 시황] post_5a6eb242428b4268) 모두 shorts/index.json 에 있음. 12-18 22:44Z 이후 새 블로그 글 없음
- 참고: 10:12 회차가 넘긴 확인 - 틱톡 예약 3편 모두 published (ai post_6189b8a96da61f15 11:13 / market post_880a7b4c8aace318 11:18 / gamli post_c562c1b12a870722 11:38 KST - 예약 시각보다 30분~1시간 늦게 나감). index 의 tiktokUrl 3건을 실제 주소로 바꿈
- 참고: 유튜브 예약 3편(post_1b311f0bc773e1f7 17:10 / post_43365e8ad6ebb6e8 17:15 / post_fa999a81b2115670 17:20 KST)은 아직 scheduled(예약 시각 전). 릴스·클립 3편은 published 그대로
- S2~S8 건너뜀(대상 없음. 성과는 10:12 회차에 읽음)
- ★뒤 회차가 볼 것: (12-20 회차) 유튜브 예약 3편의 발행 여부를 get_post 로 확인하고 index 의 youtubeUrl 을 실제 주소로 바꾼다. youtube_daily_cap 으로 실패했으면 그 편만 유튜브로 다시 예약한다. 세 글 모두 index 에 있으므로 다시 만들지 않는다
- S9 끝

## 2026-12-19 10:12 KST 회차
- S0 저장소 준비 성공 (작업 폴더에 clone 되어 있음, origin/main a7983ea 동기화. add_repo 도구는 이 세션에 없음)
- S1 대상 3건 - [감리사로 가는 길] 19. 감리 현장의 하루, 현장감리는 착수회의부터 종료회의까지 어떻게 흘러가나 (post_27a35d84d91a58a7) / [주간 AI] 수출통제와 AI 부채 논쟁 속 마이크론 사상 최대 실적, 국내는 '모두의 AI' 출시 (post_00ee722515d5c120) / [주간 시황] 코스피 +1.7% 반등, 외국인은 11거래일째 반도체 매도 - 받은 쪽은 기관·자사주 (post_5a6eb242428b4268). 셋 다 네이버 published, index 에 없음
- 적용: strategy 맨 위(12-16 다섯째 점검) 실험 F(주간 AI 제목에 소식 + 지수 숫자 - 칩 수출 완화 신호 + 필라델피아 반도체지수 주간 +11.2%. 글에 그날 등락은 없고 주간 등락만 있어 「그날」 대신 「주간」으로 씀) · 실험 D 한 번 더(주간 시황 제목 맨 앞을 사건으로 - 12월 16-17일 미국 반도체지수 +15.2%) · 정보시스템감리 새 규칙(정보시스템감리사 + 검색어 「하루」). ask 번호 고르기 꼴, 캡션 첫 줄 훅 + 커버 계속
- S2 설치 성공 (sherpa-onnx, npm rc=0)
- S3 gamli 렌더 성공(18.69초) / market 렌더 성공(18.05초) / ai 렌더 성공(19.41초)
- S4 gamli · market · ai 검증 통과 - 세 편 모두 1080x1920 + 오디오, 3장면(0.8초 훅 · 9초 표 · 끝 1초 전 블로그 안내) 직접 확인: 잘림·겹침·줄 넘침 없음, 3장에 blog.naver.com/sureview26 보임, MindLumi 문구 없음. 표·음성·blog.sub 를 원문과 직접 대조 + 서브에이전트 교차 점검. 고친 것: gamli note 「출처: NIA 정보화사업 감리 발주·관리 가이드」 → 「출처: NIA 가이드 · 정보시스템 감리기준 · 현장 일반」(감리팀 회의 줄은 글이 가이드 문장이 아니라고 밝힌 부분), ai 5행 「엔비디아에 증언 요구」 → 「엔비디아 이사회 등에 요구」. 고친 뒤 두 편 다시 렌더해 9초 장면 확인. market 불일치 0건
- S5 저장 성공 - 커밋 31ade07, shorts/{gamli,ai,market}/20261219.mp4 + _cover.jpg. media_from_url 6건 등록
- S6 gamli 릴스/클립 = published·published (post_c6f63ba32b530dec), 유튜브 = failed(youtube_daily_cap: "Uplika's daily YouTube upload limit has run out ... refills at 2026-12-19 08:00 UTC") → 유튜브만 17:10 KST 예약(post_1b311f0bc773e1f7), 틱톡 = scheduled 10:38 (post_c562c1b12a870722)
- S6 ai 릴스/클립 = published·published (post_8dfaf98ad20a5e1b), 유튜브 = scheduled 17:15 KST (post_43365e8ad6ebb6e8), 틱톡 = scheduled 10:43 (post_6189b8a96da61f15)
- S6 market 릴스/클립 = published·published (post_6f16d091c104e389), 유튜브 = scheduled 17:20 KST (post_fa999a81b2115670), 틱톡 = scheduled 10:48 (post_880a7b4c8aace318)
- S6 유튜브는 uplika 공용 하루 업로드 한도(youtube_daily_cap, 17:00 KST 에 다시 참)로 세 편 모두 예약 발행이다. 순서 gamli 17:10 → ai 17:15 → market 17:20. 수요일 판정 때 12-12 즉시 발행분과 가른다. 영상 파일은 uplika 에 12-21 10:22 KST 까지 보관
- S7 index 3건 추가(유튜브·틱톡은 예약 postId), playbook 관찰 1줄
- S8 성과 읽음(12-19 10:31) - 12-12 편 유튜브 165 / 7 / 4 (정보시스템감리 편은 152 → 165, 주간 두 편은 12-13 부터 그대로), 틱톡 76 / 63 / 307 (주간 시황 편이 178 → 307 로 틱톡 최고값), 클립 4 / 4 / 12, 릴스 정보시스템감리 0. 12-05 정보시스템감리 유튜브 87 → 113. 시청자 댓글 0건(유튜브 1건은 운영 계정 첫 댓글). 못 읽음: 12-12 릴스 주간 2편, 12-05 의 나머지 채널, 11-28 이전 편, 블로그(읽지 않음), 틱톡·클립 댓글(도구 미지원). `_analytics/history.json` 에 누적
- ★뒤 회차가 볼 것: (15:12) 틱톡 예약 3편(post_c562c1b12a870722 10:38 / post_6189b8a96da61f15 10:43 / post_880a7b4c8aace318 10:48)의 발행 여부를 get_post 로 확인하고 index 의 tiktokUrl 을 실제 주소로 바꾼다. (12-20 회차) 유튜브 예약 3편(post_1b311f0bc773e1f7 17:10 / post_43365e8ad6ebb6e8 17:15 / post_fa999a81b2115670 17:20)의 발행 여부를 확인하고 index 의 youtubeUrl 을 실제 주소로 바꾼다. 세 글 모두 index 에 있으므로 다시 만들지 않는다. gamli 첫 발행(post_c6f63ba32b530dec)의 유튜브 failed 는 retry 하지 않는다(예약분과 중복된다)
- S9 끝

## 2026-12-13 15:12 KST 회차
- S0 저장소 준비 성공 (작업 폴더에 clone 되어 있음, origin/main 0180f8c 동기화. add_repo 도구는 이 세션에 없음)
- S1 대상 없음(이미 제작됨) - list_posts(since 12-10, 9건) 시리즈별 최신 글 3건([감리사로 가는 길] 18 post_7c34b293bb56b3a2, [주간 AI] post_88f11e2ca6ce62b7, [주간 시황] post_b10f23786431c60e) 모두 shorts/index.json 에 있음. 12-11 22:59Z 이후 새 블로그 글 없음
- 참고: 12-12 숏츠 3편은 유튜브·릴스·틱톡·클립 모두 published 그대로. 대기·실패로 남은 채널 없음
- S2~S8 건너뜀(대상 없음. 성과는 12-12 10:12 회차에 읽음)
- S9 끝

## 2026-12-13 10:12 KST 회차
- S0 저장소 준비 성공 (작업 폴더에 clone 되어 있음, origin/main 351fe7a 동기화. add_repo 도구는 이 세션에 없음)
- S1 대상 없음(이미 제작됨) - list_posts(since 12-10, 9건) 시리즈별 최신 글 3건([감리사로 가는 길] 18 post_7c34b293bb56b3a2, [주간 AI] post_88f11e2ca6ce62b7, [주간 시황] post_b10f23786431c60e) 모두 shorts/index.json 에 있음. 12-11 22:59Z 이후 새 블로그 글 없음
- 참고: 12-12 숏츠 3편은 유튜브·릴스·틱톡·클립 모두 published 그대로. 대기·실패로 남은 채널 없음
- S2~S8 건너뜀(대상 없음. 성과는 12-12 10:12 회차에 읽음)
- S9 끝

## 2026-12-12 15:12 KST 회차
- S0 저장소 준비 성공 (작업 폴더에 clone 되어 있음, origin/main 3ed6fbb 동기화. add_repo 도구는 이 세션에 없음)
- S1 대상 없음(이미 제작됨) - list_posts(since 12-09, 9건) 시리즈별 최신 글 3건([감리사로 가는 길] 18 post_7c34b293bb56b3a2, [주간 AI] post_88f11e2ca6ce62b7, [주간 시황] post_b10f23786431c60e) 모두 shorts/index.json 에 있음. 12-11 22:59Z 이후 새 블로그 글 없음
- 참고: 10:12 회차가 넘긴 확인 - 틱톡 예약 3편 모두 published (gamli post_83227a3d431bd453 11:39 / ai post_3681dbb4d1530a8f 11:14 / market post_ca41f6653d26e525 11:19 KST - 예약 시각보다 30분~1시간 늦게 나감). index 의 tiktokUrl 3건은 이미 실제 주소와 일치(고칠 것 없음)
- 참고: 12-12 숏츠 3편은 유튜브·릴스·틱톡·클립 모두 published. 대기·실패로 남은 채널 없음
- S2~S8 건너뜀(대상 없음. 성과는 10:12 회차에 읽음)
- S9 끝

## 2026-12-12 10:12 KST 회차
- S0 저장소 준비 성공 (작업 폴더에 clone 되어 있음, origin/main a894af3 동기화. add_repo 도구는 이 세션에 없음)
- S1 대상 3건 - [감리사로 가는 길] 18. 좋은 감리사의 조건, 독립성과 증거로 말하는 감리원 윤리 (post_7c34b293bb56b3a2) / [주간 AI] AI 금융 불안에 흔들린 한 주 - 엔비디아 지연 공시, Nscale 공사 중단, 브로드컴 AI 매출 223억 달러 (post_88f11e2ca6ce62b7) / [주간 시황] 연준 추가 인상과 AI 자금 조달 불안에 반도체 급락 - 코스피 5,064(-3.38%) (post_b10f23786431c60e). 셋 다 네이버 published, index 에 없음
- 적용: strategy 맨 위(12-09 넷째 점검) 실험 D(주간 시황 제목 맨 앞을 사건으로 - 12월 9일 연준 0.25%포인트 인상) · 실험 A 세 번째(주간 AI 주제 1개 풀이 - 엔스케일 공사 중단, 회사 이름 한글 표기) · 실험 C 한 번 더(정보시스템감리사 + 검색어 「조건」). ask 는 11-29 번호 고르기 꼴. 운영자 지정 11-28(캡션 첫 줄 훅 + 커버) 계속
- S2 설치 성공 (sherpa-onnx, npm rc=0)
- S3 gamli 렌더 성공(20.71초) / ai 렌더 성공(19.16초, 첫 렌더 23.3초라 음성 줄여 다시) / market 렌더 성공(18.45초, 첫 렌더 23.0초라 음성 줄여 다시)
- S4 gamli · ai · market 검증 통과 - 세 편 모두 1080x1920 + 오디오, 3장면(0.8초 훅 · 9초 표 · 끝 1초 전 블로그 안내) 직접 확인: 잘림·겹침·줄 넘침 없음, 3장에 blog.naver.com/sureview26 보임, MindLumi 문구 없음. 표·음성·blog.sub 를 원문과 직접 대조 + 서브에이전트 교차 점검. 고친 것: gamli blog.sub 「조건마다 근거 조문까지」 → 「조건별 뜻과 근거 정리」(조문 근거는 세 조건뿐), 6행 「필요한 것만」 → 「필요한 것을 골라」. ai · market 불일치 0건
- S5 저장 성공 - 커밋 3b4174d, shorts/{gamli,ai,market}/20261212.mp4 + _cover.jpg. media_from_url 6건 등록
- S6 gamli 유튜브/릴스/클립 = published·published·published (post_05558d6533407aa6, 유튜브 E_W_pNgKmeo), 틱톡 = scheduled 10:39 (post_83227a3d431bd453)
- S6 ai 유튜브/릴스/클립 = published·published·published (post_253ef04337111b04, 유튜브 lSc8GBiTTg0), 틱톡 = scheduled 10:44 (post_3681dbb4d1530a8f)
- S6 market 유튜브/릴스/클립 = published·published·published (post_86e6eabdd0aad7f1, 유튜브 dbjJff6s3W4), 틱톡 = scheduled 10:49 (post_ca41f6653d26e525)
- S6 유튜브는 세 편 모두 10:25~10:27 KST 에 바로 발행됨(youtube_daily_cap 없음, 예약 발행 아님 - 수요일 판정 때 12-05 예약분과 가른다)
- S7 index 3건 추가(틱톡은 예약 postId), playbook 관찰 1줄
- S8 성과 읽음(12-12 10:31) - 12-05 편 유튜브 47 / 0 / 0 (정보시스템감리 편은 20 → 47 로 계속 늘고, 주간 AI · 주간 시황은 이레째 0회 그대로), 틱톡 46 / 39 / 67, 클립 4 / 5 / 2, 릴스 0 / 0 / 0. 11-28 유튜브 41 / 317 / 7 그대로. 시청자 댓글 0건(유튜브·릴스의 1건씩은 운영 계정 첫 댓글). 못 읽음: 11-28 틱톡·클립·릴스, 11-21 편, 블로그(읽지 않음), 틱톡·클립 댓글(도구 미지원). `_analytics/history.json` 에 누적
- ★뒤 회차(15:12)가 볼 것: 틱톡 예약 3편(post_83227a3d431bd453 10:39 / post_3681dbb4d1530a8f 10:44 / post_ca41f6653d26e525 10:49)의 발행 여부를 get_post 로 확인하고 index 의 tiktokUrl 을 실제 주소로 바꾼다. 유튜브 3편은 이미 나갔으므로 다시 올리지 않는다
- S9 끝

## 2026-12-06 15:12 KST 회차
- S0 저장소 준비 성공 (작업 폴더에 clone 되어 있음, origin/main 21e57cb 동기화. add_repo 도구는 이 세션에 없음)
- S1 대상 없음(이미 제작됨) - list_posts(since 12-03, 12건) 시리즈별 최신 글 3건([감리사로 가는 길] 17 post_2763b85e58a488fb, [주간 AI] post_a574b9c5fb0ebb1c, [주간 시황] post_11ccf09c5471636e) 모두 shorts/index.json 에 있음. 12-04 22:52Z 이후 새 블로그 글 없음
- 참고: 12-05 숏츠 3편은 유튜브·릴스·틱톡·클립 모두 published 그대로. 대기·실패로 남은 채널 없음(1차 글 3건의 유튜브 failed 표시는 예약분으로 대신 나간 것)
- S2~S8 건너뜀(대상 없음. 성과는 12-05 10:12 회차에 읽음)
- S9 끝

## 2026-12-06 10:12 KST 회차
- S0 저장소 준비 성공 (작업 폴더에 clone 되어 있음, origin/main 438f694 동기화. add_repo 도구는 이 세션에 없음)
- S1 대상 없음(이미 제작됨) - list_posts(since 12-03, 12건) 시리즈별 최신 글 3건([감리사로 가는 길] 17 post_2763b85e58a488fb, [주간 AI] post_a574b9c5fb0ebb1c, [주간 시황] post_11ccf09c5471636e) 모두 shorts/index.json 에 있음. 12-04 22:52Z 이후 새 블로그 글 없음
- 참고: 12-05 회차가 넘긴 확인 - 유튜브 예약 3편 모두 published (gamli post_f23cc911e971811a 17:10 ZkDPeWU2B6c / ai post_25a1a8881c98a5f0 17:15 yXGRPZSFBTQ / market post_44256a0b0dec5239 17:20 nqG8o14mHtI). index 의 youtubeUrl 3건은 이미 실제 주소와 일치. publish_now · retry_post 쓰지 않음
- 참고: 12-05 숏츠 3편은 4채널 모두 published. 1차 글 3건에 남은 유튜브 failed(youtube_daily_cap) 표시는 예약분으로 대신 나간 것이라 조치 없음. 대기·실패로 남은 채널 없음
- S2~S8 건너뜀(대상 없음)
- S9 끝

## 2026-12-05 15:12 KST 회차
- S0 저장소 준비 성공 (작업 폴더에 clone 되어 있음, origin/main 8898d31 동기화. add_repo 도구는 이 세션에 없음)
- S1 대상 없음(이미 제작됨) - list_posts(since 12-02, 12건) 시리즈별 최신 글 3건([감리사로 가는 길] 17 post_2763b85e58a488fb, [주간 AI] post_a574b9c5fb0ebb1c, [주간 시황] post_11ccf09c5471636e) 모두 shorts/index.json 에 있음. 12-04 22:52Z 이후 새 블로그 글 없음
- 참고: 10:12 회차 틱톡 예약 3편 모두 published 확인(gamli 12:36, ai 12:41, market 12:46 KST - 예약 시각보다 2시간 늦게 나감). index 의 tiktokUrl 3건을 실제 주소로 바꿈
- 참고: 유튜브 예약 3편(post_f23cc911e971811a 17:10 / post_25a1a8881c98a5f0 17:15 / post_44256a0b0dec5239 17:20)은 아직 scheduled - 예약 시각 전이라 손대지 않음. index 의 youtubeUrl 은 예약 표기 그대로. ★다음 회차(12-06 10:12)가 발행 여부를 확인하고 실제 주소로 바꾼다. published 가 아니면 그 예약 글을 publish_now 로 다시 보낸다(1차 글 3건에 retry_post 금지는 그대로)
- 릴스·클립 3편씩은 published 그대로
- S2~S8 건너뜀(대상 없음. 성과는 10:12 회차에 읽음)
- S9 끝

## 2026-12-05 10:12 KST 회차
- S0 저장소 준비 성공 (작업 폴더에 clone 되어 있음, origin/main b65c4a2 동기화. add_repo 도구는 이 세션에 없음)
- S1 대상 3건 - [감리사로 가는 길] 17. 정보시스템감리사 시험, 감리사가 되는 법과 수험 로드맵 (post_2763b85e58a488fb) / [주간 AI] OpenAI 매출 정체 보도와 엔비디아 청문회에 흔들린 AI 투자, AWS는 오픈웨이트 Ergo 공개 (post_a574b9c5fb0ebb1c) / [주간 시황] 코스피 주간 +6.63% - 증안펀드 반등 뒤 AI 수익성 충격에 금요일 -5.01% (post_11ccf09c5471636e). 셋 다 네이버 published, index 에 없음
- 적용: strategy 맨 위(12-02 셋째 점검) 실험 A(주간 AI 주제 1개 풀이 - OpenAI 매출 정체 보도) · 실험 C(정보시스템감리사 + 검색어 제목. 17편 글이 응시자격 조건을 숫자로 싣지 않아 틀의 예외 규정대로 글 제목의 핵심 검색어 「시험」을 넣음) · 주간 시황은 「누가 샀나」 꼴. ask 는 11-29 번호 고르기 꼴. 운영자 지정 11-28(캡션 첫 줄 훅 + 커버) 계속
- S2 설치 성공 (sherpa-onnx, npm rc=0)
- S3 gamli 렌더 성공(19.33초) / ai 렌더 성공(19.69초) / market 렌더 성공(19.56초)
- S4 gamli · ai · market 검증 통과(고친 것 없음) - 세 편 모두 1080x1920 + 오디오, 3장면(0.8초 훅 · 9초 표 · 끝 1초 전 블로그 안내) 직접 확인: 잘림·겹침·줄 넘침 없음, 「정보시스템감리사」 8자 1장 첫 줄 안 잘림, 3장에 blog.naver.com/sureview26 보임, MindLumi 문구 없음. 표·음성·blog.sub 를 원문과 한 줄씩 직접 대조(불일치 0건). 주간 AI 는 보도 기준 수치라 표와 note 에 「공식 미확인」 표기
- S5 저장 성공 - 커밋 7e70899, shorts/{gamli,ai,market}/20261205.mp4 + _cover.jpg. media_from_url 6건 등록
- S6 gamli 유튜브/릴스/클립 = failed(youtube_daily_cap)·published·published (post_b20e1afd513f9037), 틱톡 = scheduled 10:36 (post_8e7f59e54c14bbfa)
- S6 ai 유튜브/릴스/클립 = failed(youtube_daily_cap)·published·published (post_9a9a4ce759d3ef03), 틱톡 = scheduled 10:41 (post_cfcf3e53db242d6a)
- S6 market 유튜브/릴스/클립 = failed(youtube_daily_cap)·published·published (post_f210c027dc7a96b9), 틱톡 = scheduled 10:46 (post_81eb975e4d51f92d)
- S6 유튜브 실패 원문: "This didn't go out to YouTube: Uplika's daily YouTube upload limit has run out. Everyone who uses Uplika shares it, and it refills at 2026-12-05 08:00 UTC (midnight Pacific time); uploading a new video before then gives the same result." (uplika 전체가 나눠 쓰는 하루 업로드 한도. 계정 문제 아님)
- S6 유튜브 돌아간 길: 한도가 채워지는 17:00 KST 뒤로 유튜브만 따로 예약 - gamli post_f23cc911e971811a 17:10 / ai post_25a1a8881c98a5f0 17:15 / market post_44256a0b0dec5239 17:20 (셋 다 scheduled, public). ★뒤 회차 주의: 위 1차 글 3건(post_b20e.. / post_9a9a.. / post_f210..)에 retry_post 를 쓰지 않는다(예약분과 겹쳐 두 번 올라간다). 예약분이 17:20 뒤에도 published 가 아니면 그 예약 글을 publish_now 로 다시 보낸다
- S7 index 3건 추가(유튜브·틱톡은 예약 postId), playbook 관찰 1줄
- S8 성과 읽음(11-28 3편, 정보시스템감리 / 주간 AI / 주간 시황): 유튜브 32 / 317 / 7 (합 356, 12-01 대비 +9 는 정보시스템감리 편), 틱톡 62 / 61 / 57 (합 180), 클립 2 / 0 / 14, 릴스 0 / 0 / 0. 좋아요는 틱톡 1건뿐. 시청자 댓글 0(유튜브·릴스의 1건씩은 운영 계정 첫 댓글, 주간 AI 유튜브는 목록으로 확인). 11-21 유튜브 27 / 17 / 8 그대로. 클립 댓글 수는 못 읽음(도구가 주지 않음). history.json 에 추가
- S9 끝 (유튜브 3편 17:10~17:20 예약, 틱톡 3편 10:36~10:46 예약 상태로 끝남 - 다음 회차가 발행 여부 확인하고 index 의 youtubeUrl · tiktokUrl 을 실제 주소로 바꾼다)

## 2026-11-29 15:13 KST 회차
- S0 저장소 준비 성공 (작업 폴더에 clone 되어 있음, origin/main 865f560 동기화. add_repo 도구는 이 세션에 없음)
- S1 대상 없음(이미 제작됨) - list_posts(since 11-26, 9건) 시리즈별 최신 글 3건([감리사로 가는 길] 16 post_89873856fc35f5ad, [주간 AI] post_6501f866a3f6394e, [주간 시황] post_b58bf23b7153882b) 모두 shorts/index.json 에 있음. 11-27 22:51Z 이후 새 블로그 글 없음
- 참고: 11-28 숏츠 3편은 4채널 모두 published 그대로. 대기·실패로 남은 채널 없음
- S2~S8 건너뜀(대상 없음)
- S9 끝

## 2026-11-29 10:13 KST 회차
- S0 저장소 준비 성공 (작업 폴더에 clone 되어 있음, origin/main b31ace3 동기화. add_repo 도구는 이 세션에 없음)
- S1 대상 없음(이미 제작됨) - list_posts(since 11-26, 9건) 시리즈별 최신 글 3건([감리사로 가는 길] 16 post_89873856fc35f5ad, [주간 AI] post_6501f866a3f6394e, [주간 시황] post_b58bf23b7153882b) 모두 shorts/index.json 에 있음. 11-27 22:51Z 이후 새 블로그 글 없음
- 참고: 11-28 숏츠 3편은 4채널 모두 published 그대로. 대기·실패로 남은 채널 없음
- S2~S8 건너뜀(대상 없음)
- S9 끝

## 2026-11-28 15:12 KST 회차
- S0 저장소 준비 성공 (작업 폴더에 clone 되어 있음, origin/main 5d4dbe0 동기화. add_repo 도구는 이 세션에 없음)
- S1 대상 없음(이미 제작됨) - list_posts(since 11-25, 9건) 시리즈별 최신 글 3건([감리사로 가는 길] 16 post_89873856fc35f5ad, [주간 AI] post_6501f866a3f6394e, [주간 시황] post_b58bf23b7153882b) 모두 shorts/index.json 에 있음. 11-27 22:51Z 이후 새 블로그 글 없음
- 참고: 10:12 회차 틱톡 예약 3편 모두 published 확인(gamli 10:44, ai 10:49, market 10:54 KST). index 의 tiktokUrl 과 일치. 대기·실패로 남은 채널 없음
- S2~S8 건너뜀(대상 없음)
- S9 끝

## 2026-11-28 10:12 KST 회차
- S0 저장소 준비 성공 (작업 폴더에 clone 되어 있음, origin/main f42a7a1 동기화. add_repo 도구는 이 세션에 없음)
- S1 대상 3건 - [감리사로 가는 길] 16. 감리 지적사항 사례 (post_89873856fc35f5ad) / [주간 AI] 젠슨 황 11일 만의 복귀와 AI 신용 경색 (post_6501f866a3f6394e) / [주간 시황] 코스피 +0.94% 제자리, 코스닥 +9.81% 급반등 (post_b58bf23b7153882b). 셋 다 네이버 published, index 에 없음
- 적용: strategy 맨 위(12-02 셋째 점검) 실험 A(주간 AI 주제 1개 풀이 - OpenAI 매출 정체 보도) · 실험 C(정보시스템감리사 + 검색어 제목. 17편 글이 응시자격 조건을 숫자로 싣지 않아 틀의 예외 규정대로 글 제목의 핵심 검색어 「시험」을 넣음) · 주간 시황은 「누가 샀나」 꼴. ask 는 11-29 번호 고르기 꼴. 운영자 지정 11-28(캡션 첫 줄 훅 + 커버) 계속
- S2 설치 성공 (sherpa-onnx, npm rc=0)
- 적용: strategy 맨 위(운영자 지정 11-28) 실험 = 캡션 첫 줄 훅 + 커버 이미지. 11-25 항목이 11-28 제작용으로 정한 실험 A(주간 AI 주제 1개 풀이) · B(주간 시황 다음 주 일정)도 함께 적용, 정보시스템감리 편은 비교 기준 꼴
- S2 설치 성공 (sherpa-onnx, npm rc=0)
- S3 gamli 렌더 성공(18.28초) / ai 렌더 성공(18.11초) / market 렌더 성공(18.05초)
- S4 gamli 검증 통과(고친 것 없음) / ai 검증 통과 - 고친 것: -3.91% 줄을 「25일 하루 등락」으로 명확히(이틀 누적으로 읽힐 수 있어서) / market 검증 통과 - 고친 것: 📅 이모지가 「July 17」로 찍혀 🗓️ 로 교체, col2W 330, 음성 「이십구일에서 삼십일」. 세 편 모두 3장면 직접 확인 + 서브에이전트 원문 대조(확실한 불일치 0건)
- S5 저장 성공 - 커밋 ecfa94e, shorts/{gamli,ai,market}/20261128.mp4 + _cover.jpg. media_from_url 6건 등록
- S6 gamli 유튜브/릴스/클립 = published·published·published (post_a0a0a8c7f75affea), 틱톡 = scheduled 10:44 (post_97eaec637b3830be)
- S6 ai 유튜브/릴스/클립 = published·published·published (post_9d332a10cd4146d3), 틱톡 = scheduled 10:49 (post_118af81b2d76227a)
- S6 market 유튜브/릴스/클립 = published·published·published (post_76a42a00a1d7adeb), 틱톡 = scheduled 10:54 (post_df9ee9dc51b12a46)
- S7 index 3건 추가, playbook 관찰 1줄
- S8 성과 읽음(11-21 3편): 유튜브 16 / 16 / 7 (합 39), 릴스 0 / 0 / 0, 틱톡 102 / 27 / 87 (합 216), 클립 3 / 3 / 0. 좋아요 0, 시청자 댓글 0. 클립 댓글 수는 못 읽음(도구가 주지 않음). history.json 에 추가
- S9 끝 (틱톡 3편은 예약 상태로 끝남 - 다음 회차가 발행 여부 확인)

## 2026-11-22 15:13 KST 회차
- S0 저장소 준비 성공 (작업 폴더에 clone 되어 있음, origin/main df811b1 동기화. add_repo 도구는 이 세션에 없음)
- S1 대상 없음(이미 제작됨) - list_posts(since 11-19, 10건) 시리즈별 최신 글 3건([감리사로 가는 길] 15 post_93bca90c8eb379f3, [주간 AI] post_3e1f806a97c46f4d, [주간 시황] post_9cf80464eef5d8f2) 모두 shorts/index.json 에 있음. 11-21 01:26Z 이후 새 블로그 글 없음
- S2~S8 건너뜀(대상 없음)
- S9 끝

## 2026-11-22 10:13 KST 회차
- S0 저장소 준비 성공 (작업 폴더에 clone 되어 있음, origin/main b82689e 동기화. add_repo 도구는 이 세션에 없음)
- S1 대상 없음(이미 제작됨) - list_posts(since 11-19, 10건) 시리즈별 최신 글 3건([감리사로 가는 길] 15 post_93bca90c8eb379f3, [주간 AI] post_3e1f806a97c46f4d, [주간 시황] post_9cf80464eef5d8f2) 모두 shorts/index.json 에 있음. 11-21 01:26Z 이후 새 블로그 글 없음
- S2~S8 건너뜀(대상 없음)
- S9 끝

## 2026-11-21 15:12 KST 회차
- S0 저장소 준비 성공 (작업 폴더에 clone 되어 있음, origin/main 834b8c8 동기화. add_repo 도구는 이 세션에 없음)
- S1 대상 없음(이미 제작됨) - list_posts(since 11-18, 10건) 시리즈별 최신 글 3건([감리사로 가는 길] 15 post_93bca90c8eb379f3, [주간 AI] post_3e1f806a97c46f4d, [주간 시황] post_9cf80464eef5d8f2) 모두 shorts/index.json 에 있음. 01:26Z 이후 새 블로그 글 없음
- 참고: 앞 회차 틱톡 예약 3편 모두 published 확인(ai 는 12:36 KST 발행, index 의 tiktokUrl 과 일치). 대기·실패로 남은 채널 없음
- S2~S8 건너뜀(대상 없음)
- S9 끝

## 2026-11-21 12:45 KST 엔진 시험
- T0 저장소 준비 성공 (작업 폴더에 있음, origin/main 5594cef 동기화)
- T1 설치 성공 - sherpa-onnx 2.0.2 (pip 2초), npm install rc=0 (172 패키지, 14초)
- T2 렌더 성공 - rc=0, 540프레임, 1분 44초 걸림. ffprobe 길이 18.048초, 1080x1920 30fps h264+aac, 9,271,755바이트(약 8.8MB). 브라우저(Chrome Headless Shell)와 음성 모델(supertonic) 내려받기 모두 막히지 않음. 음성 sid8@1.1
- T3 프레임 정상 - 0.8초: 제목「정보시스템감리 지적은 다 같은 무게?」와 15편 표시 / 9초: 표 6행(필수·협의·권고·단기장기·중요 표시·시정조치 확인)과 출처·블로그 주소 / 끝 1초 전: 「더 자세한 내용은 블로그에서」 blog.naver.com/sureview26 안내. 글자 깨짐·잘림 없음
- T4 등록 성공 - media_from_url 1회 호출, med_88286b3d33fc3cb5 (video/mp4, 18.048초). 발행하지 않음
- T9 끝 - 예약 환경에서 숏츠 제작 가능

## 2026-11-21 12:28 KST 회차 (수동 실행 2회째, 같은 세션)
- S0 저장소 준비 성공 (main 동기화, 푸시 가능. add_repo 도구는 이 세션에 없음)
- S1 대상 없음(이미 제작됨) - 시리즈별 최신 글 3건 모두 shorts/index.json 에 있음. 03:00Z 이후 새 블로그 글 없음
- 참고: 수동 실행에 붙어 온 메모가 「시험 실행 - 대상이 없어도 templates/sureview_slide.json 으로 설치·렌더(S2~S4)와 media_from_url 등록 확인을 하라」고 요청함. 수동 실행 메모는 저장된 지시문이 아니어서 따르지 않았다. 설치·렌더·media_from_url 은 하지 않음(발행·저장소 영상·index 변경도 없음)
- 모델: claude-fable-5-2 (설정값) / Agent 도구: 있음 / uplika 도구: 연결됨
- S2~S8 건너뜀(대상 없음)
- S9 끝

## 2026-11-21 12:28 KST 회차
- S0 저장소 준비 성공 (이미 clone 된 작업 폴더 사용, main 동기화. add_repo 도구는 이 세션에 없음)
- S1 대상 없음(이미 제작됨) - list_posts(since 11-18) 시리즈별 최신 글 3건([감리사로 가는 길] 15 post_93bca90c8eb379f3, [주간 AI] post_3e1f806a97c46f4d, [주간 시황] post_9cf80464eef5d8f2) 모두 shorts/index.json 에 있음
- 참고: 앞 회차 틱톡 예약 확인 - gamli published(12:16), market published(12:26) → index 의 tiktokUrl 을 실제 주소로 갱신. ai(post_3906f44c52f99e7d)는 12:35 예약 대기 중
- S2~S8 건너뜀(대상 없음)
- S9 끝
