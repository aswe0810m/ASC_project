# 이미 시험한 칸 (2026-12-17 기준)

패턴 표에서 칸을 골라 퍼징하거나 코드를 읽어 본 기록이다. 같은 칸을 두 번 보지 않도록 대상을 고르기 전에 확인한다.
새로 시험하면 한 줄을 추가한다.

작성: claude. 사람 검토: 없음.

## 방식 두 가지

- **빈칸 채우기**: 한 라이브러리에 사례가 있는 원인 패턴을, 사례가 없는 다른 라이브러리의 같은 기능에 대 본다.
- **밀집 칸**: 한 라이브러리의 "기능 × 원인 패턴" 칸에 CVE가 몰려 있으면 그 칸을 다시 판다.

## 목록

퍼저는 모두 libFuzzer(ASan)이고, 하네스는 그 칸에 맞춰 새로 짠 것이다. 실행량은 최신 버전 실행만 센 것이다.

| # | 방식 | 라이브러리 × 기능 × 원인 패턴 | 대상 버전 | 단계 | 실행량 | 결과 |
|---|---|---|---|---|---|---|
| 1 | 빈칸 채우기 | libjpeg-turbo × header-parse·metadata-api·encode × `empty-array-null` | `5b2e0e9` | 코드 읽기 | – | 기각. 읽은 지점마다 검사가 있다 |
| 2 | 빈칸 채우기 | libpng × progressive·region-edge·encode·metadata-api·header-parse·row-decode × `sub-underflow` | `1de8239f` | 코드 읽기 | – | 기각. 읽은 지점마다 검사가 있다 |
| 3 | 빈칸 채우기 | libtiff × encode × `unguarded-combination` (쓰기 API의 태그 조합·호출 순서) | `19be6e0a` (2026-12-15) | 퍼징 | 약 12시간, 약 2억 회 | 후보 있음. 2건은 upstream 이슈 #1186, #1187로 보고 |
| 4 | 빈칸 채우기 | libpng × pixel-transform·progressive × `unguarded-combination` (읽기 변환 조합·순서, 점진 읽기) | `1de8239f` (2026-11-27) | 퍼징 | 1시간, 약 1,185만 회 | 크래시 0건 |
| 5 | 빈칸 채우기 | libpng × encode × `unguarded-combination` (쓰기 변환 조합·순서, `png_write_png`, 단순화 쓰기 API) | `1de8239f` | 퍼징 | 5시간, 약 4억 350만 회 | 크래시 0건 |
| 6 | 빈칸 채우기 | libjpeg-turbo × encode × `unguarded-combination` (libjpeg API 압축 파라미터 조합·순서, 객체 재사용) | `1c00544b` (2026-12-15) | 퍼징 | 3시간씩 두 빌드, 약 7,630만 회 | 후보 있음 |
| 7 | 밀집 칸 | libtiff × row-decode × `stale-state` (같은 핸들에서 스트립·타일 다시 읽기, 순서 바꾸기, 읽기 방식 섞기, 디렉터리 오가기) | `4cd13d56` (2026-12-15) | 퍼징 | 약 3시간, 약 1,300만 회 | 크래시 0건 (정리 중) |

"후보 있음"의 상세(위치, 재현 조건)는 upstream에 보고하기 전이라 이 저장소에 적지 않는다. 필요하면 팀장(오동규)에게 묻는다.

## 읽을 때 주의할 점

- "크래시 0건"은 그 칸에 버그가 없다는 뜻이 아니다. 그 하네스로 그 시간 동안 나오지 않았다는 뜻이다.
- 하네스가 문제를 찾을 수 있는지는 구버전에서 기존 CVE가 다시 나오는지로 확인했다. 3~7번은 구버전에서 크래시가 나왔지만, 하네스의 모든 경로가 그렇게 확인된 것은 아니다.
- 4, 5, 6번은 커버리지가 처음 몇 분 안에 멈췄다. 실행 시간을 늘리는 것보다 하네스가 만드는 조합을 넓히는 쪽이 의미가 있다.
- 7번이 본 칸은 upstream 자체 퍼저(`tiff_decode_fuzzer` 등)가 2026년 11월부터 일부 다루고 있다.
- 같은 칸을 다른 퍼저(AFL++ 등)나 다른 하네스로 다시 보는 것은 겹치는 것이 아니다. 입력을 바꾸는 방식이 달라서 다른 결과가 나올 수 있다.

## 아직 시험하지 않은 밀집 칸 (핵심 코드 기록 기준)

| 칸 | 기록 수 |
|---|---|
| libtiff × metadata-api × `related-fields-inconsistent` | 6 |
| libtiff × header-parse × `empty-array-null` | 5 |
| libtiff × row-decode × `alloc-no-cap` | 4 |
| libpng × pixel-transform × `unguarded-combination` | 3 (4번이 일부 다룸) |
