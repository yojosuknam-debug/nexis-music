# HANDOFF — 창 인계 기록 (최근 5개, 새 항목이 맨 위)

## 2026-12-05 · end — 예배 영상 성경 봉독 화면 형식 통일 (DESKTOP)
- 상태: render_video.py 커밋+push. 미니PC 크론(worship-nightly.sh)이 매번 `git pull --ff-only` 후 실행 → push가 곧 배포. **이미 올린 영상(12-05 포함)은 그대로 둠(사용자 결정)**, 다음 제작분(12-05 23:40 야간 → 12-06 예배)부터 적용.
- 한 일: 긴 절(예: 사 38:5 영어)이 쉼표에서 두 토막으로 갈라져 둘째 토막이 절 앞머리 매칭 실패 → 큰 말씀 화면에서 작은 자막 띠 화면으로 바뀌던 문제. `find_verse()`가 토막이 절 안에 들어 있으면 같은 절의 큰 화면(slides.scripture)을 유지, 같은 절은 프레임 재사용.
- 확인 못 한 것: 실제 영상 재렌더 확인 없음(사 38:5 KJV로 매칭 로직만 검증). 12-06 영상에서 긴 절 봉독이 큰 화면 유지되는지 확인 필요.
- 다음 할 일: 12-06 아침 영어/한국어 봉독 화면 확인.

## 2026-12-04 19:20 · end — 새 앨범 6개 음악 사이트·라디오 발행 · 발행 문 수정 · 예배 대장 +58곡 (DESKTOP)
- 상태: 커밋+push 완료(98dc492 발행 문 · 4b4f203 예배 대장), 미니PC 레포 pull 완료. 사이트 배포는 미니PC 발행 커밋(d2c83a4 등) push → Actions.
- 한 일:
  - 18:30 자동 발행이 6개(성탄 찬송 1·2집 한영·빈 방석·롤라장 1987)를 '유튜브 대기'로 넘김 → 원인 = data.js가 업로드 전(10:54) 갱신분. `gh workflow run "Update Music Data"` 후 미니PC `auto_publish.py` 수동 실행 → 5개 발행(187페이지, radio.json 반영 확인).
  - 빈 방석: 제목 '빈 방석 — 산사의 명상음악 (The Empty Cushion)'이 대시에서 잘려 '빈방석'(3자)만 남아 매칭 불가 → `release_gate.name_keys`가 대시 앞 원제목의 괄호도 이름으로 쓰게 수정(196앨범 대조, 오판 0) → 발행.
  - 미니PC 발행 커밋 push가 내 push와 겹쳐 거부 → 미니PC에서 pull --rebase·push로 해결.
  - 예배 대장 sync +58곡(성탄 40곡 season christmas, FEAR_NOT 8, Praise from a Thousand Hills 10). 성탄 기도 연주 후보가 7곡이 되자 `(ordinal*7+k)%7` 고정 → `music_library.rotate()`(후보 7의 배수면 하루 1칸). 12-05~10 모의: 여는 찬송·기도 연주 매일 성탄곡으로 바뀜.
- 확인 못 한 것: 실제 12-05 예배 영상에 성탄곡이 나오는지(내일 첫 방송) · 기존 곡 배정이 rotate로 달라졌는지는 7의 배수 후보일 때만이라 영향 작음.
- 다음 할 일: 성탄 곡 곡별 예배 채널 업로드(hymn_songs.json)는 요청 시.

## 2026-12-03 · end — /px 불교음악 조사(장르·시장·기독교 혼합) (DESKTOP)
- 상태: 조사 문서만 커밋+push · 사이트 변화 없음(배포 불필요).
- 한 일: `docs/research/2026-12-03_불교음악-장르-시장-기독교혼합.md`(+_prompts, 색인 1줄). 범패·화청·염불·게송·쇼묘·티베트 챈트, 조계사 성탄 트리 점등(이웃 종교 축하 틀)·뉴진스님 동남아 공연 취소, 금지선(불상 소품·승복·경전 개사·개종 서사). 사용자 방향 = 불교음악 그릇에 기독교·일상 주제(§7). 기존 3장 조회 19~155(§8).
- 다음 할 일: 시험곡 원고는 suno-playlist-video `input/PARABLES_AT_THE_GATE/` — 사용자 Suno 생성·청취 후 확장.
- 주의: 본편 조사는 suno-playlist-video `docs/research/2026-11-24_불교음악-캐럴-퓨전.md`.

## 2026-11-23 22:20 · end — 예배 22시 회차 503 실패 대응: 송출 재시도 + 빈 예정 방송 자동 삭제 (DESKTOP-8ISD10M)
- 상태: fdbdc6f push · 미니PC `/mnt/external/nexis-music` pull 완료(크론이 레포 스크립트를 직접 실행 → 별도 배포 없음)
- 한 일: 11-23 21:55 ko 회차가 `liveBroadcasts.bind` HTTP 503(유튜브 일시 장애, 11-06 이후 약 140회 중 첫 사례)으로 실패 → 공개 '예정 방송' ygzEr9oS8Pk 남은 것 API로 삭제(예정 방송 0개 확인). `scripts/worship/worship_onair.py`에 `call()` 추가 = 5xx·연결오류면 10·30·60초 재시도(스트림 조회·insert·bind), bind 전 실패면 만든 방송 자동 삭제(알림에 표시). 미니PC venv에서 가짜 503/403 시험 3건 통과, 01시 en `--dry` 정상.
- 레포 밖 변경: 유튜브 예배 채널 방송 1개 삭제 · 메모리 radio-worship-plan 갱신.
- 확인 못 한 것: 실제 5xx 발생 시 재시도·자동 삭제 실전 동작(장애가 다시 나야 확인). 22시 회차는 재송출 안 함(사용자 결정).
- 다음 할 일: 11-24 아침 `/mnt/external/nexis-worship/logs/onair-2026-11-24.log`로 01·04·07시 회차 정상 확인. 위 11-22 항목의 hymn_upload.log 확인도 그대로 남음.

## 2026-11-22 21:55 · end — 11-22 배치 6앨범 반영·곡별 영상 대기 확인(점검만, 코드 변경 없음) (DESKTOP-8ISD10M)
- 상태: 코드 변경 없음 · 이 HANDOFF 커밋만 · 배포 불필요
- 한 일: 6앨범(COAT_POCKETS·FEAR_NOT·TEA_ROOM_DAY·LEGENDS_SUNG_ANYWAY·THIRTY_MINUTES_BEFORE·KEEPERS_HOURS) 텔레그램 /jukebox 발행(f079504) 확인 → 라이브 radio.json 173앨범·1274곡, 6앨범 페이지·표지·첫/끝 곡 음원 200, 미니PC 레포 f079504. 미니PC hymn_upload_loop2.sh 실행 중(11-23 16:25까지 sleep), dry-run = 1집 10곡 done · 30곡 todo(mp4·설명문 모두 있음), 하루 5곡 → 11-28경 완료.
- 확인 못 한 것: 곡별 영상 2차 첫 업로드(11-23 16:25) 결과.
- 다음 할 일: 11-23 저녁 미니PC `/mnt/external/nexis-worship/logs/hymn_upload.log`에 "(2차)" 5곡(ko1-03·en1-03·ko1-01·en1-01·ko1-09) 확인. 성탄 찬송 앨범 건은 아래 항목 그대로.
- 주의: 데스크탑 Git Bash `ssh minipc`는 publickey 거부 → PowerShell `C:\Windows\System32\OpenSSH\ssh.exe minipc` 사용. 원격 명령에 큰따옴표+파이프 섞으면 따옴표가 깨져 명령이 멈춤.

## 2026-11-22 · end — 라디오·주크박스·예배 최신 곡 점검 + 예배 곡별 영상 30곡 준비 + 성탄 절기 선곡 (DESKTOP-8ISD10M)
- 상태: d14db16(music.json sync)·e9e0e9d(hymn_upload 여러 앨범·hymn_songs.json 30곡·music_library 절기) push · 사이트 변화 없는 scripts 변경이라 배포 불필요 · 미니PC 레포 pull 완료(e9e0e9d)
- 한 일: 사이트·라디오 167앨범·1226곡 일치 확인(누락=오늘 16:15 배치 6앨범 COAT_POCKETS·FEAR_NOT·TEA_ROOM_DAY·LEGENDS_SUNG_ANYWAY·THIRTY_MINUTES_BEFORE·KEEPERS_HOURS, 유튜브 업로드 중). 예배 대장 sync → 새 찬송 없음, 크리스마스 합창 Every Voice Tonight 8곡(ccm) 추가·선곡 0회 확인. 예배 곡별 영상: 11월 예배에서 실제 부른 1집 나머지 5·2집 6·3집 4 × 한·영 = 30곡 설명문(`scripts/worship/hymn_songs.json`, 개역한글·KJV 인용 대조 수정) + hymn_upload.py ALBUMS 표(1집 10곡 키·제목 동일 확인). 절기: music.json `season: christmas`(sync가 앨범 제목 성탄/대림/Christmas/Advent+찬송이면 자동) → 대림절 첫 주일(2026-11-29)~1/5에만, 기간 중 여는 찬송·기도회 배경 우선(모의 확인).
- 레포 밖 변경: 미니PC `/mnt/external/nexis-worship/hymn_upload_loop2.sh`(레포 최신본 실행, 매일 16:25 5곡, 11-23~ 약 6일, 로그 `logs/hymn_upload.log`, 백그라운드 실행 중) · 데스크탑 대기 작업(배치 끝나면 Update Music Data 수동 실행 → 미니PC auto_publish → 확인, 이 창 종료 시 함께 꺼질 수 있음) · 메모리 radio-worship-plan·hymn-albums-2026 갱신.
- 확인 못 한 것: 오늘 배치 6앨범 주크박스·라디오 반영(대기 작업이 못 끝내면 → 내일 Update Music Data 후 18:30 auto_publish가 자동 발행) · 곡별 영상 첫 업로드(11-23 16:25) 결과.
- 다음 할 일: 11-23 저녁 radio.json에 6앨범 있는지·`logs/hymn_upload.log` 5곡 확인. 성탄 찬송 앨범(youtube-playlist album-drafts/CHRISTMAS_HYMNS_KO·EN) mp3 업로드되면 주크박스 반영 → `music_library.py sync`(season 자동) → hymn_songs.json에 곡별 영상 추가.
- 주의: 곡별 영상 새 곡 = hymn_songs.json 항목 추가(1집 처음 10곡 키 ko02 등은 바꾸지 말 것). Git Bash heredoc은 백슬래시가 깨지니 파이썬 패치는 파일로.
