# CVE DB (시험판)

`cve/` 의 분석 문서는 사람이 읽는 글이다. 이 폴더는 같은 CVE를 **기계가 비교할 수 있는 기록**으로 따로 모은다.
목적은 "비슷한 기능에는 라이브러리가 달라도 비슷한 취약점이 나온다"는 전제를 확인하고, 그 결과로 퍼징 대상을 고르는 것이다.

`cve/` 문서와 템플릿은 건드리지 않는다.

> **쓰기 전에 알아 둘 것**
> - 기록 342건은 전부 AI(claude)가 만들었고, 사람이 검토한 기록은 아직 0건이다 (`reviewed_by` 가 모두 비어 있다).
> - 그중 249건(`source: nvd-only`)은 NVD 설명만 보고 분류했다. 패턴 표에서 `??` 로 표시된다. 이 기록만으로 된 칸은 근거로 쓰지 말고 먼저 패치를 확인한다.
> - 패턴 표의 빈칸은 "그 라이브러리에 없다"가 아니라 "이 DB에 아직 없다"는 뜻이다.
> - 퍼징 대상을 고르기 전에 `trials/tested-cells.md` 에서 이미 시험한 칸인지 확인한다.

## 구성

```
db/
├── taxonomy.yml        # 분류 기준 (기능, 원인 패턴, 결과, 근거 수준)
├── records/            # CVE 하나당 기록 하나
├── tools/build.py      # 기록 검사 + 패턴 표 생성
├── tools/nvd_candidates.py  # DB에 없는 CVE와 패치 커밋 찾기
├── views/patterns.md   # 자동 생성되는 패턴 표
└── trials/             # 방식 시험 기록 (패턴 표에는 들어가지 않음)
    └── tested-cells.md # 이미 퍼징해 본 칸 목록
```

## 기록의 필드

| 필드 | 내용 |
|---|---|
| `cve`, `library` | CVE 번호, 대상 라이브러리 |
| `component` | 핵심 코드(`core`) / 보조 포맷 입출력(`aux-format`) / 도구 로직(`tool`) |
| `function`, `function_also` | 기능. 세 라이브러리에 공통인 처리 단계 중 하나. 부차 분류는 `_also` |
| `root_cause`, `root_cause_also` | 원인 패턴. 라이브러리 이름 없이 통하는 표현 중 하나 |
| `effect` | 실제로 관찰되는 결과 |
| `vuln_function`, `vuln_file` | 잘못된 메모리 접근이 실제로 일어나는 함수와 파일. 원인이 만들어지는 곳이 다르면 `note` 에 적는다 |
| `entry` | 외부에서 들어오는 API나 도구 |
| `trigger` | 입력을 어떻게 조작하는지 |
| `precondition` | 앱이나 빌드 쪽에 필요한 조건. 퍼저가 닿을 수 있는지 판단할 때 쓴다 |
| `patch_commit` | 수정 커밋 |
| `evidence` | 근거 수준: `reproduced` / `partial` / `public-poc` / `analysis-only` |
| `source` | `human-doc` (사람 문서를 옮김) / `nvd-diff` (NVD와 diff만 보고 AI가 작성) / `nvd-only` (NVD 설명만 보고 AI가 작성) |
| `doc`, `doc_verified_by` | 사람이 쓴 분석 문서와 그 문서의 검증자 |
| `record_by`, `reviewed_by` | 기록을 만든 쪽과, 기록을 검토한 사람 |
| `note` | 주의할 점 |

`component`, `function`, `root_cause`, `effect`, `evidence`, `source` 는 `taxonomy.yml` 에 있는 값만 쓴다.

## 사용법

```bash
python3 db/tools/build.py
```

기록을 검사하고 `views/patterns.md` 를 다시 만든다. `taxonomy.yml` 에 없는 값이 있으면 실패한다.

## 기록을 추가할 때

아직 DB에 없는 CVE와 그 패치 커밋은 `tools/nvd_candidates.py` 로 찾는다. NVD 목록을 받는 방법은 그 파일 맨 위에 적혀 있다.

```bash
python3 db/tools/nvd_candidates.py list nvd/
```

```bash
python3 db/tools/nvd_candidates.py show nvd/ CVE-2019-17546
```

1. `records/CVE-YYYY-NNNNN.yml` 을 만든다. 필드는 기존 기록을 따른다. 모르는 값은 추측하지 말고 비워 둔다.
2. 맞는 기능이나 원인 패턴이 없으면 `other` 로 두고, 비슷한 것이 2건 모이면 `taxonomy.yml` 에 새 값을 추가한다.
3. `python3 db/tools/build.py` 를 실행한다.
4. 사람이 내용을 확인했으면 `reviewed_by` 에 이름을 적는다.

## 지금 상태와 한계

- 기록은 342건이다 (libtiff 263, libpng 59, libjpeg-turbo 20). 사람이 검토한 기록은 아직 없다.
  - 31건 (`source: human-doc`): 23건은 main의 `cve/` 문서와 `references/function-reference.md` 를, 8건은 아직 병합 전인 PR(#34, #35, #38~#43)의 분석 문서를 읽고 AI가 옮겼다.
  - 62건 (`source: nvd-diff`): NVD 설명과 패치 커밋만 보고 AI가 썼다. 모르는 필드는 비워 두었다.
  - 249건 (`source: nvd-only`): NVD 설명(과 있으면 수정 커밋 제목)만 보고 AI가 썼다. 근거 수준은 모두 `unverified` 다.
- 구성 요소별로는 핵심 코드 217건, 도구 117건, 보조 포맷 8건이다. 도구 기록은 대부분 libtiff 것이라, 라이브러리끼리 비교할 때는 핵심 코드 기록만 보는 편이 맞다.
- 같은 커밋으로 고쳐진 CVE가 여럿이면 하나만 넣고 나머지 번호는 `note` 에 적은 경우가 있다.
- `nvd-diff` 방식은 8건으로 한 번 시험했다. 결과는 `trials/nvd-diff/RESULT.md` 에 있다. 시험 대상은 대부분 libpng였고, 커밋 메시지가 짧은 libtiff 기록의 정확도는 따로 확인하지 않았다.
- 기능과 원인 패턴 목록은 초안이다. 기록이 늘면 바뀌고, 분류 기준을 바꾸면 기존 기록도 다시 분류해야 한다.
- NVD 대비 수록 현황은 `trials/nvd-coverage/MISSING-2026-12-16.md` 에 있다. CVE 번호 없이 키워드로만 잡히는 60건은 넣지 않았다.
- 패턴 표의 빈칸은 "그 라이브러리에 없다"가 아니라 "이 DB에 아직 없다"는 뜻이다.

## 미검증 기록과 검증 절차 (2026-12-16 추가)

DB는 NVD에 있는 세 라이브러리의 CVE를 전부 담는 것을 목표로 한다. 분석이 끝난 것만 넣으면 칸이 얇아서 "같은 기능 × 같은 패턴이 몰린 곳"이 보이지 않기 때문이다.
대신 기록마다 얼마나 믿을 수 있는지를 `source` 와 `evidence` 로 구분한다.

| `source` | `evidence` | 만든 방법 | 패턴 표의 표기 |
|---|---|---|---|
| `human-doc` | `reproduced` 등 | 사람이 쓴 분석 문서를 옮김 | 표기 없음 또는 `?` |
| `nvd-diff` | `analysis-only` | NVD와 패치 diff를 읽고 AI가 작성 | `?` |
| `nvd-only` | `unverified` | NVD 설명(과 있으면 수정 커밋 제목)만 보고 AI가 작성 | `??` |

`nvd-only` 기록의 규칙:

- 설명에서 알 수 없는 값은 추측하지 않는다. `function` 과 `root_cause` 는 `unknown`, 나머지는 빈 문자열로 둔다.
- `patch_commit` 은 후보일 뿐이다. 이슈 번호로 로컬 이력에서 찾은 커밋은 다른 수정일 수 있다.
- 퍼징 대상을 고를 때 `??` 기록만으로 된 칸은 근거로 쓰지 않는다. 먼저 그 칸의 기록을 검증한다.

CVE 분석 문서(`cve/`)가 새로 생기면 그 CVE의 기록을 이렇게 처리한다.

1. 기록의 분류(`function`, `root_cause`, `effect`, `vuln_function`)를 문서와 비교한다.
2. 문서 기준으로 기록을 고치고 `source: human-doc`, `evidence`, `doc`, `doc_verified_by` 를 채운다.
3. 고치기 전 분류가 맞았는지 틀렸는지를 `trials/verification-log.md` 에 한 줄로 남긴다. 이 로그로 미검증 기록의 분류가 얼마나 맞는지 추적한다.
