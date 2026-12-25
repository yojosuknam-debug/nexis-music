# HANDOFF — 창 인계 기록 (최근 5개, 새 항목이 맨 위)

## 2026-12-24 23:10 · end — 라디오 초대곡 2곡 **웹 전용**으로 방송 반영 (DESKTOP)
- 상태: 커밋 9d7d63e push 완료 · 미니PC pull 후 `nexis-radio`만 재시작(승인받음) · 12-24 22:29부터 첫 곡 방송 중.
- 한 일: 초대곡 동안 직통 `live.mp3`(유튜브 라이브 입력)에 무음을 보내고(`Clock.web_only`), 곡 정보도 `yojosuknam Radio`만 알림. nowplaying 항목에 `web_only` 표시 → `youtube_live.py` 화면이 건너뜀. 12-20 항목의 "스트림 분리 불가" 판단은 이걸로 해소.
- 확인함: 로그 `★ 초대곡(웹 전용)` · nowplaying 크레딧·커버 200 · 초대곡 중 live.mp3 -91dB · 유튜브 화면 직전 곡 유지. 음원 4개 미니PC `scripts/radio/guests/` 복사(git 제외 확인).
- 확인 못 한 것: 귀로 듣는 재생 · 두 번째 곡(Bajo la Misma Estrella) 실방송(90~120분 간격, 23:33·0시 안팎 재점검 예약) · 재시작 직후 유튜브 ffmpeg 경고 1회 이후 정상 복구는 화면 로그로만 봄.
- 레포 밖: Dario 회신 메일은 12-25 사용자 결정으로 **보내지 않음**(초안은 대화에만 있었음, 서명·웹 주소 `music.nexis-lab.com` vs `music.yojosuknam.com` 확인 필요). 피클 전달용 정리문도 대화에만 있음.
- 정리 완료(12-25 22:00, 기한 전 사용자 지시로 앞당김): 이 PC·미니PC `scripts/radio/guests/` 음원 삭제, `guests.json` items 비움(b9f51e9), 재시작 없이 일반 곡만 방송 확인. 커버는 R2에서 첫 앨범 경계 때 자동 삭제 여부만 남음.
- 주의: 초대곡 동안 외부 직통(라디오 가든 등)도 무음 — 허락이 웹 주소만이라 의도. 미니PC 접속은 Windows OpenSSH로만.

## 2026-12-20 23:05 · end — 라디오 크리스마스 초대곡 2곡(D.J. Highlanders) 준비 완료, **방송 반영은 답장 대기** (DESKTOP)
- 상태: 코드 커밋+push. **미니PC 반영(음원 복사·nexis-radio 재시작)은 안 함** — 두 곡은 아직 방송에 안 나간다. 음원이 미니PC에 없으면 초대곡은 조용히 건너뛰므로 push·자동 pull 만으로는 나가지 않는다(시험 확인).
- 한 일: `scripts/radio/guests.json`(곡·크레딧·until)·`guests.py`(고르기)·`streamer.py play_guest()`. 앨범 사이에 90분마다 1곡씩 번갈아(실제 90~120분 간격 예상). 2026-12-25 23:59 KST 까지 끝나지 않는 곡은 시작 안 함(자동 종료), 방송용 커버는 R2 `radio/guests/` 에 올렸다가 기간 1시간 뒤 첫 앨범 경계에서 삭제. 로컬 시험: 정상·깨진 설정 둘 다 본방송 유지, 웹 앨범 줄에 크레딧 전문.
- 멈춘 이유: 서면 허락(12-20 수신)은 `music.nexis-lab.com/radio` 만 적혀 있는데, 유튜브 라이브가 같은 소리(`live.mp3`)를 받아 동시에 나간다. 정식 유통곡이라 Content ID 로 라이브가 끊길 수 있음(등록 여부 미확인). 유튜브 포함 허락 + 채널 허용을 묻는 메일은 사용자 말로는 피클이 보냄·답장 대기. 연결된 Gmail 보낸편지함에서는 그 메일이 안 보였음(12-20 22시대 확인).
- 확인 못 한 것: 실방송 송출·ICY 제목·/radio 표시(반영 후 확인) · 유튜브 라이브 화면은 크레딧 뒷부분이 잘림(1줄).
- 다음 할 일(답장이 '유튜브도 OK'면, 재시작은 사용자 승인 후):
  1. 미니PC `/mnt/external/nexis-music` 에서 pull → `.gitignore` 에 `/scripts/radio/guests/` 가 들어온 것 확인 **후에** 이 PC `scripts/radio/guests/` 의 mp3 2·jpg 2 를 같은 경로로 복사(순서가 바뀌면 자동 발행의 `git add -A` 가 음원을 GitHub 에 올린다).
  2. `docker restart nexis-radio` 만(빌드 불필요, 다른 컨테이너 금지). 재시작 직후 첫 곡이 초대곡 → 로그 `★ 초대곡`·live.mp3·ICY·/radio·유튜브 라이브 확인.
  3. Dario 에게 on air 회신(웹·직통·@yojosuknamradio 링크).
  4. 12-26: 미니PC·이 PC 의 `scripts/radio/guests/` 음원 삭제, guests.json `items` 비우기. 12-25 까지 답이 없으면 반영하지 않고 이것만 한다.
- 주의: 음원·커버는 재배포 금지(git 제외). 프레스킷의 나머지 3개(zip·Só Nós Dois·UN CERCHIO DI LUCE)는 허락 밖. 미니PC 접속은 Windows OpenSSH(`C:/Windows/System32/OpenSSH/ssh.exe`)로만 됨.

## 2026-12-11 · end — 발행 문 채널 오판 수정(MADANG_GROOVE) · 희망 6앨범 업로드 진행 중 (DESKTOP)
- 상태: release_gate.py 커밋+push. 미니PC auto_publish가 실행 때 `git pull --ff-only` → push가 곧 배포. 18:30 자동 발행부터 적용.
- 한 일: MADANG_GROOVE(다 온다! 판소리 그루브 마당)가 유튜브엔 있는데 '유튜브 대기'에 영구히 걸림 → album.md 채널 줄 'Miso Beats (miso) — 12-08 … gudi → miso 이동'의 메모에서 gudi를 읽어 채널을 굳이 송으로 오판. `is_released`가 채널 표기의 ' — ' 앞만 읽게 수정. 시험: MADANG_GROOVE True · 빈 방석 True(회귀 없음) · 미업로드 극지 기지 False.
- 레포 밖: 미니PC 배치 1211_1242(희망 6앨범 롱폼+3시간판, 쇼츠 6) 진행 중 → 공개되면 18:30 자동 발행. album-upload 스킬(이 PC에만)에 `앨범:N,M` 다중 쇼츠·`--queue` 추가.
- 확인 못 한 것: 실제 사이트에 MADANG_GROOVE 페이지가 생기는지(오늘 18:30 또는 배치가 돌면 미뤄짐) · 6앨범 업로드 완료.
- 다음 할 일: 12-12 `~/jukebox-auto.log`로 MADANG_GROOVE·희망 6앨범 발행 확인. 업로드 이른 날은 data.js 갱신 전이면 하루 밀림(`gh workflow run "Update Music Data"` 후 auto_publish 수동).
- 주의: suno-playlist-video output/의 미업로드 10앨범(POLAR_STATION_302 등)은 **사용자가 들어보고 판단 — 손대지 말 것**.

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

