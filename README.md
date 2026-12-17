# ASC 1조 팀 프로젝트 - 이미지 라이브러리 CVE 분석

이미지 처리 라이브러리(libtiff, libpng, libjpeg-turbo)의 CVE를 체계적으로 분석하는 프로젝트.

## 프로젝트 구조

```
├── library-analysis/       # 라이브러리 선행 분석
│   ├── README.md           # 파일 구조 / 라이브러리 구조 비교표
│   ├── libtiff.md          # TIFF 파일 포맷 + libtiff 분석
│   ├── libpng.md           # PNG 파일 포맷 + libpng 분석
│   └── libjpeg-turbo.md    # JPEG 파일 포맷 + libjpeg-turbo 분석
├── cve/                    # CVE 개별 분석
│   ├── README.md           # CVE 분석 목록 + 기여 가이드
│   ├── template.md         # 분석 템플릿
│   └── images/
└── references/             # 참고 자료
    ├── hwajin-report.md    # 라이브러리 분석 보고서
    └── function-reference.md # 핵심 함수 비교 레퍼런스
```

## CVE 분석 목록

<!-- CVE_TABLE_START -->
| CVE | CWE | 취약점 | 대상 | 분석자 |
|-----|-----|--------|------|--------|
| [CVE-2015-8126](cve/CVE-2015-8126.md) | CWE-120 | OOB Write | libpng | Sn0wyDay |
| [CVE-2018-1152](cve/CVE-2018-1152.md) | CWE-369 | Divide by Zero | libjpeg-turbo | Sn0wyDay |
| [CVE-2018-13785](cve/CVE-2018-13785.md) | CWE-369 | Integer Overflow / Divide By Zero | libpng | 이지원  |
| [CVE-2018-19664](cve/CVE-2018-19664.md) | CWE-125 | OOB Read | libjpeg-turbo | 안민기 |
| [CVE-2019-7317](cve/CVE-2019-7317.md) | CWE-416 | UAF | libpng | 오동규 |
| [CVE-2020-13790](cve/CVE-2020-13790.md) | CWE-125 | OOB Read | libjpeg-turbo | Hwajin |
| [CVE-2020-17541](cve/CVE-2020-17541.md) | CWE-787 | OOB Write | libjpeg-turbo | 오동규 |
| [CVE-2021-20205](cve/CVE-2021-20205.md) | CWE-369 | Divide By Zero | libjpeg-turbo | 오동규 |
| [CVE-2021-29390](cve/CVE-2021-29390.md) | CWE-787 | OOB Read | libjpeg-turbo | Sn0wyDay |
| [CVE-2021-46822](cve/CVE-2021-46822.md) | - | Heap Buffer Overflow | libjpeg-turbo | 이지원  |
| [CVE-2022-0561](cve/CVE-2022-0561.md) | CWE-476 | NULL Pointer Dereference | libtiff | 오동규 |
| [CVE-2022-34526](cve/CVE-2022-34526.md) | CWE-787 | OOB Write | libtiff | 오동규 |
| [CVE-2022-3970](cve/CVE-2022-3970.md) | CWE-189 | Integer Overflow | libtiff | 이지원 |
| [CVE-2023-25433](cve/CVE-2023-25433.md) | CWE-120 | Heap Buffer Overflow | libtiff | 안민기 |
| [CVE-2023-26965](cve/CVE-2023-26965.md) | CWE-787 | Use After Free | libtiff | 이지원  |
| [CVE-2023-2804](cve/CVE-2023-2804.md) | CWE-125 | OOB Read | libjpeg-turbo | 오동규 |
| [CVE-2023-52355](cve/CVE-2023-52355.md) | CWE-400 | OOM | libtiff | 안민기 |
| [CVE-2023-52356](cve/CVE-2023-52356.md) |  |  | libtiff | 유창하 |
| [CVE-2023-6277](cve/CVE-2023-6277.md) | CWE-400 | OOM | libtiff | 이화진 |
| [CVE-2025-64505](cve/CVE-2025-64505.md) | CWE-125 | OOB Read | libpng | 오동규 |
| [CVE-2025-65018](cve/CVE-2025-65018.md) | CWE-122 | Heap Buffer Overflow | libpng | 오동규 |
| [CVE-2025-9900](cve/CVE-2025-9900.md) | CWE-123 | OOB Write | libtiff | 이화진 |
| [CVE-2026-22695](cve/CVE-2026-22695.md) | CWE-125 | OOB Read | libpng | 오동규 |
| [CVE-2026-22801](cve/CVE-2026-22801.md) | CWE-125 | OOB Read | libpng | 오동규 |
| [CVE-2026-25646](cve/CVE-2026-25646.md) | CWE-126 | OOB Read | libpng | 오동규 |
| [CVE-2026-33416](cve/CVE-2026-33416.md) | CWE-416 | Use After Free | libpng | 오동규 |
| [CVE-2026-34757](cve/CVE-2026-34757.md) | CWE-416 | Use After Free | libpng | 오동규 |
| [CVE-2026-40930](cve/CVE-2026-40930.md) | CWE-436 | Chunk Smuggling (Interpretation Conflict) | libpng | 오동규 |
| [CVE-2026-46675](cve/CVE-2026-46675.md) | CWE-416 | Use After Free | libpng | 오동규 |

<!-- CVE_TABLE_END -->

## 라이브러리 선행 분석

| 라이브러리 | 분석 문서 |
|-----------|----------|
| libtiff | [TIFF 및 libtiff 분석](library-analysis/libtiff.md) |
| libpng | [PNG 및 libpng 분석](library-analysis/libpng.md) |
| libjpeg-turbo | [JPEG 및 libjpeg-turbo 분석](library-analysis/libjpeg-turbo.md) |
| 비교 개요 | [파일 구조 / 라이브러리 구조 / 보안 특징 비교](library-analysis/) |
