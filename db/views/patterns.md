# 패턴 표 (자동 생성)

`python3 db/tools/build.py` 가 `db/records/` 에서 만든 파일이다. 직접 고치지 않는다.

기록 342건. 표기: `(보조)` 보조 포맷 입출력, `(도구)` 도구 로직, `?` 직접 재현하지 않은 기록, `??` NVD 설명만 보고 만든 미검증 기록, `[부]` 부차 분류.

## 1. 기능 × 라이브러리

| 구분 | libpng | libjpeg-turbo | libtiff | 라이브러리 수 |
|---|---|---|---|---|
| `header-parse` | 2007-5269 ??<br>2008-1382 ??<br>2008-6218 ??<br>2010-0205 ??<br>2010-2249 ??<br>2011-2692 ??<br>2011-3045 ??<br>2015-8126<br>2015-8472 ??<br>2017-12652 ?<br>2018-13785 [부]<br>2026-40930 [부]<br>2026-46675 [부] | 2012-2806 ??<br>2013-6629 ?<br>2013-6630 ?<br>2014-9092 ??<br>2021-20205 (보조) [부] | 2004-0804 ??<br>2004-1307 ??<br>2004-1308 ??<br>2005-1544 ??<br>2006-0405 ??<br>2006-2024 ??<br>2006-2025 ??<br>2006-3459 ??<br>2006-3463 ??<br>2006-3464 ??<br>2010-2067 ??<br>2010-2481 ??<br>2010-2630 ??<br>2010-2631 ??<br>2014-8127 ?<br>2014-8128 ??<br>2016-10270 ??<br>2016-9273 ?<br>2016-9297 ?<br>2016-9448 ??<br>2017-11613 ?<br>2017-12944 ??<br>2017-7596 ??<br>2017-7597 ??<br>2017-7598 ??<br>2017-7599 ??<br>2017-7600 ??<br>2017-9403 ??<br>2017-9815 ??<br>2018-15209 ??<br>2018-16335 ??<br>2018-7456 ? [부]<br>2022-0561<br>2022-0562 ?<br>2022-0908 ?<br>2022-40090 ?? | 3 |
| `metadata-api` | 2007-5266 ??<br>2007-5267 ??<br>2011-3048 ??<br>2013-7353 ??<br>2013-7354 ??<br>2015-7981 ??<br>2015-8126 [부]<br>2016-10087 ??<br>2026-33416<br>2026-34757 | - | 2004-0929 ??<br>2006-3465 ??<br>2012-5581 ??<br>2014-8127 ? [부]<br>2015-7554 ?<br>2016-10095 ??<br>2016-3632 ??<br>2016-3634 ??<br>2016-5315 ??<br>2016-5318 ??<br>2016-5322 ??<br>2017-18013 ?<br>2017-9147 ??<br>2018-19210 ?<br>2018-5360 ??<br>2018-7456 ?<br>2022-0909 ??<br>2022-34526<br>2022-3599 ?<br>2022-4645 ??<br>2023-2908 ??<br>2023-30774 ??<br>2024-7006 ?? | 2 |
| `output-geometry` | 2014-9495 ? [부]<br>2015-0973 ? [부]<br>2018-13785 | 2018-1152 (보조)<br>2018-20330 (보조) ??<br>2019-13960 ??<br>2021-20205 (보조)<br>2026-75466 (보조) ?? | 2005-2452 ??<br>2010-2065 ??<br>2010-2597 ??<br>2012-2088 ?<br>2019-14973 ?<br>2023-52355 | 3 |
| `row-decode` | 2015-0973 ?<br>2026-46675 | 2017-9614 ?? | 2004-0803 ??<br>2006-3460 ??<br>2006-3461 ??<br>2006-3462 ??<br>2008-2327 ?<br>2009-2285 ??<br>2009-5022 ??<br>2010-2443 ??<br>2010-2482 ??<br>2010-2596 ??<br>2010-3087 ?<br>2011-1167 ?<br>2012-4447 ??<br>2014-8129 ?<br>2015-1547 ??<br>2015-8781 ??<br>2015-8782 ??<br>2015-8783 ??<br>2015-8784 ??<br>2016-10266 ??<br>2016-10267 ??<br>2016-3622 ?<br>2016-5314 ??<br>2016-5316 ??<br>2016-5317 ??<br>2016-6223 ??<br>2016-9533 ??<br>2016-9535 ??<br>2017-7593 ??<br>2017-7594 ??<br>2017-9404 ??<br>2017-9936 ??<br>2017-9937 ??<br>2018-18557 ?<br>2018-8905 ?<br>2020-35521 ??<br>2020-35522 ??<br>2022-0865 ??<br>2022-1622 ?<br>2022-1623 ??<br>2023-2731 ?<br>2023-6277 ? | 3 |
| `pixel-transform` | 2007-5268 ??<br>2011-0408 ??<br>2011-2690 ??<br>2013-6954 ??<br>2025-64505<br>2025-64720 ?<br>2025-65018 ? [부]<br>2025-66293<br>2026-22695 [부]<br>2026-25646<br>2026-33416 [부]<br>2026-33636 ? | 2018-14498 (보조)<br>2018-19664 (보조)<br>2020-13790 (보조) ?<br>2021-46822 (보조)<br>2023-2804 | 2006-2120 ??<br>2010-2595 ?<br>2015-8665 ?<br>2015-8683 ??<br>2017-7592 ??<br>2026-4775 ?? | 3 |
| `full-image` | 2025-64720 ? [부]<br>2025-65018 ? [부]<br>2025-66293 [부]<br>2026-22695 | - | 2010-2233 ??<br>2010-2483 ??<br>2012-1173 ?<br>2015-8665 ? [부]<br>2019-17546 ?<br>2020-35523 ?<br>2025-9900 ? | 2 |
| `region-edge` | 2009-2042 ??<br>2014-9495 ?<br>2025-65018 ?<br>2026-22695 [부] | 2017-15232 ??<br>2020-35538 ?<br>2021-29390 [부] | 2022-3970<br>2023-52356 ? | 3 |
| `progressive` | 2008-3964 ??<br>2010-1205 ??<br>2012-3425 ??<br>2014-0333 ??<br>2026-40930 | 2021-29390 | - | 2 |
| `encode` | 2006-7244 ??<br>2008-5907 ??<br>2009-5063 ??<br>2015-8540 ??<br>2025-64506 ?<br>2026-22801 | 2020-17541 ? | 2014-8130 ??<br>2016-10269 ??<br>2016-10371 ??<br>2016-3658 ??<br>2016-3990 ?<br>2016-5319 ??<br>2016-9534 ??<br>2017-10688 ??<br>2017-13726 ??<br>2017-13727 ??<br>2017-17942 ??<br>2017-5563 ??<br>2017-7595 ??<br>2018-10779 ?<br>2018-10963 ?<br>2018-17000 ??<br>2018-19210 ? [부]<br>2019-7663 ?<br>2023-26966 ??<br>2023-3618 ?? | 3 |
| `lifecycle-error` | 2004-0421 ??<br>2009-0040 ??<br>2011-2501 ??<br>2011-2691 ??<br>2011-3464 ??<br>2018-14048 ??<br>2019-6129 ??<br>2019-7317<br>2025-28164 ?? | - | 2006-2026 ??<br>2018-10801 ??<br>2023-3316 ?? | 2 |
| `tool-logic` | 2018-14550 (도구) ??<br>2021-4214 (도구) ??<br>2025-28162 (도구) ?? | - | 2004-1183 (도구) ??<br>2006-2193 (도구) ??<br>2006-2656 (도구) ??<br>2009-2347 (도구) ?<br>2010-4665 (도구) ??<br>2012-2113 (도구) ??<br>2012-3401 (도구) ??<br>2012-4564 (도구) ?<br>2013-4231 (도구) ?<br>2013-4232 (도구) ??<br>2013-4243 (도구) ??<br>2013-4244 (도구) ?<br>2014-9330 (도구) ??<br>2015-8668 (도구) ??<br>2015-8870 (도구) ??<br>2016-10092 (도구) ??<br>2016-10093 (도구) ??<br>2016-10094 (도구) ??<br>2016-10268 (도구) ??<br>2016-10271 (도구) ??<br>2016-10272 (도구) ??<br>2016-3186 (도구) ??<br>2016-3619 (도구) ??<br>2016-3620 (도구) ??<br>2016-3621 (도구) ??<br>2016-3623 (도구) ?<br>2016-3624 (도구) ??<br>2016-3625 (도구) ??<br>2016-3631 (도구) ??<br>2016-3633 (도구) ??<br>2016-3945 (도구) ?<br>2016-3991 (도구) ?<br>2016-5102 (도구) ??<br>2016-5321 (도구) ?<br>2016-5323 (도구) ??<br>2016-5652 (도구) ?<br>2016-9453 (도구) ??<br>2016-9532 (도구) ??<br>2016-9536 (도구) ??<br>2016-9537 (도구) ??<br>2016-9538 (도구) ??<br>2016-9539 (도구) ??<br>2016-9540 (도구) ??<br>2017-11335 (도구) ??<br>2017-16232 (도구) ?<br>2017-17095 (도구) ??<br>2017-17973 (도구) ??<br>2017-5225 (도구) ??<br>2017-9117 (도구) ??<br>2017-9935 (도구) ?<br>2018-10126 (도구) ??<br>2018-12900 (도구) ??<br>2018-17100 (도구) ??<br>2018-17101 (도구) ??<br>2018-17795 (도구) ??<br>2018-18661 (도구) ?<br>2018-5784 (도구) ?<br>2019-6128 (도구) ?<br>2020-35524 (도구) ?<br>2022-0891 (도구) ?<br>2022-0907 (도구) ??<br>2022-0924 (도구) ??<br>2022-1056 (도구) ??<br>2022-1210 (도구) ??<br>2022-1354 (도구) ??<br>2022-1355 (도구) ??<br>2022-2056 (도구) ??<br>2022-2057 (도구) ??<br>2022-2058 (도구) ??<br>2022-22844 (도구) ??<br>2022-2519 (도구) ??<br>2022-2520 (도구) ??<br>2022-2521 (도구) ??<br>2022-2867 (도구) ??<br>2022-2868 (도구) ??<br>2022-2869 (도구) ??<br>2022-2953 (도구) ??<br>2022-3570 (도구) ??<br>2022-3597 (도구) ??<br>2022-3598 (도구) ??<br>2022-3626 (도구) ??<br>2022-3627 (도구) ??<br>2022-48281 (도구) ??<br>2023-0795 (도구) ??<br>2023-0796 (도구) ??<br>2023-0797 (도구) ??<br>2023-0798 (도구) ??<br>2023-0799 (도구) ??<br>2023-0800 (도구) ??<br>2023-0801 (도구) ??<br>2023-0802 (도구) ??<br>2023-0803 (도구) ??<br>2023-0804 (도구) ??<br>2023-1916 (도구) ??<br>2023-25433 (도구)<br>2023-25434 (도구) ??<br>2023-25435 (도구) ??<br>2023-26965 (도구)<br>2023-30086 (도구) ??<br>2023-30775 (도구) ??<br>2023-3164 (도구) ??<br>2023-3576 (도구) ??<br>2023-41175 (도구) ??<br>2023-6228 (도구) ??<br>2024-13978 (도구) ?<br>2025-61143 (도구) ??<br>2025-61144 (도구) ?<br>2025-61145 (도구) ??<br>2025-8176 (도구) ?<br>2025-8177 (도구) ??<br>2025-8534 (도구) ?<br>2025-8851 (도구) ?<br>2025-8961 (도구) ??<br>2025-9165 (도구) ? | 2 |
| `unknown` | 2016-3751 ?? | 2021-37972 ?? | 2004-0886 ??<br>2015-7313 ??<br>2016-8331 ??<br>2017-7601 ??<br>2017-7602 ??<br>2020-18768 ??<br>2022-34266 ??<br>2023-40745 ?? | 3 |

## 2. 원인 패턴 × 라이브러리

| 구분 | libpng | libjpeg-turbo | libtiff | 라이브러리 수 |
|---|---|---|---|---|
| `lut-range-mismatch` | 2015-7981 ??<br>2015-8126<br>2025-64505<br>2025-64720 ? [부]<br>2025-66293 [부] | 2018-14498 (보조)<br>2020-13790 (보조) ?<br>2023-2804 [부] | 2006-2120 ??<br>2010-2595 ?<br>2013-4231 (도구) ?<br>2023-26966 ?? | 3 |
| `mul-overflow` | 2013-7353 ??<br>2013-7354 ??<br>2014-9495 ? [부]<br>2018-13785 | 2018-1152 (보조)<br>2018-20330 (보조) ?? | 2004-0886 ??<br>2004-1183 (도구) ??<br>2004-1307 ??<br>2004-1308 ??<br>2006-2025 ??<br>2006-3464 ??<br>2009-2347 (도구) ?<br>2010-2065 ??<br>2010-4665 (도구) ??<br>2012-1173 ?<br>2012-2088 ? [부]<br>2012-2113 (도구) ??<br>2012-4564 (도구) ?<br>2014-9330 (도구) ??<br>2015-8870 (도구) ??<br>2016-10093 (도구) ??<br>2016-10266 ??<br>2016-3945 (도구) ?<br>2016-3991 (도구) ? [부]<br>2016-9532 (도구) ??<br>2018-10779 ?<br>2018-17100 (도구) ??<br>2019-14973 ?<br>2019-17546 ?<br>2022-3970<br>2023-40745 ??<br>2023-41175 (도구) ??<br>2026-4775 ?? | 3 |
| `sub-underflow` | 2011-0408 ??<br>2015-8540 ?? | 2021-29390 | 2016-10268 (도구) ??<br>2016-9453 (도구) ??<br>2022-2867 (도구) ??<br>2022-2869 (도구) ??<br>2023-52356 ? | 3 |
| `dimension-unchecked` | 2014-9495 ?<br>2015-0973 ? | 2021-20205 (보조) | 2004-0804 ??<br>2005-2452 ??<br>2013-4243 (도구) ??<br>2014-8130 ??<br>2015-8668 (도구) ??<br>2016-3623 (도구) ?<br>2016-3624 (도구) ??<br>2016-3991 (도구) ?<br>2017-7595 ??<br>2017-7598 ??<br>2022-0909 ??<br>2022-2056 (도구) ??<br>2022-2057 (도구) ??<br>2022-2058 (도구) ??<br>2024-13978 (도구) ?<br>2025-9900 ? | 3 |
| `alloc-no-cap` | 2010-0205 ??<br>2017-12652 ? | 2019-13960 ?? | 2015-7313 ??<br>2017-11613 ?<br>2017-12944 ??<br>2017-9937 ??<br>2020-35521 ??<br>2020-35522 ??<br>2023-52355<br>2023-6277 ? | 3 |
| `format-buffer-mismatch` | 2025-64506 ?<br>2025-65018 ? | 2018-19664 (보조)<br>2021-46822 (보조) | 2011-1167 ?<br>2014-8129 ?<br>2020-35524 (도구) ? | 3 |
| `unguarded-combination` | 2011-2690 ??<br>2025-64506 ? [부]<br>2025-64720 ?<br>2025-66293 | 2017-15232 ??<br>2020-35538 ?<br>2023-2804<br>2026-75466 (보조) ?? | 2014-8128 ??<br>2015-7554 ?<br>2016-10095 ??<br>2016-3622 ?<br>2016-5318 ??<br>2016-9535 ??<br>2017-5225 (도구) ??<br>2017-9147 ??<br>2022-34526<br>2022-3597 (도구) ??<br>2022-3626 (도구) ??<br>2022-3627 (도구) ??<br>2023-0800 (도구) ??<br>2023-0801 (도구) ??<br>2023-0802 (도구) ??<br>2023-0803 (도구) ??<br>2023-0804 (도구) ?? | 3 |
| `stale-state` | 2016-10087 ??<br>2026-46675 | - | 2008-2327 ?<br>2016-10269 ??<br>2016-9534 ??<br>2017-9935 (도구) ?<br>2022-0865 ??<br>2022-1622 ?<br>2022-1623 ??<br>2022-2519 (도구) ??<br>2022-2520 (도구) ??<br>2022-2521 (도구) ??<br>2023-0795 (도구) ??<br>2023-0796 (도구) ??<br>2023-0797 (도구) ??<br>2023-0798 (도구) ??<br>2023-0799 (도구) ??<br>2023-25433 (도구)<br>2023-25434 (도구) ??<br>2023-25435 (도구) ??<br>2023-26965 (도구)<br>2023-2731 ? | 2 |
| `dangling-alias` | 2026-33416<br>2026-34757 | - | - | 1 |
| `worst-case-underestimate` | - | 2020-17541 ? | 2006-2193 (도구) ??<br>2022-3570 (도구) ??<br>2022-3598 (도구) ?? | 2 |
| `empty-array-null` | 2013-6954 ?? | - | 2010-2443 ??<br>2010-2482 ??<br>2016-9297 ?<br>2016-9448 ??<br>2017-18013 ?<br>2018-17000 ??<br>2019-7663 ?<br>2022-0561<br>2022-0562 ?<br>2022-0908 ? | 2 |
| `error-path-lifetime` | 2019-7317 | - | 2006-2026 ?? | 2 |
| `index-semantics-mismatch` | 2026-25646 | - | - | 1 |
| `stride-size-confusion` | 2026-22695 | - | - | 1 |
| `narrowing-cast` | 2011-3045 ??<br>2026-22801 | - | 2006-3463 ??<br>2010-2233 ??<br>2012-2088 ?<br>2016-9538 (도구) ??<br>2017-7596 ??<br>2017-7597 ??<br>2017-7599 ??<br>2017-7600 ??<br>2020-35523 ? | 2 |
| `parser-desync` | 2026-40930 | - | - | 1 |
| `related-fields-inconsistent` | 2015-8126 [부]<br>2015-8472 ?? | - | 2010-2483 ??<br>2014-8127 ?<br>2015-8665 ?<br>2015-8683 ??<br>2015-8781 ??<br>2016-10270 ??<br>2016-3658 ??<br>2016-9273 ?<br>2018-19210 ?<br>2018-5360 ??<br>2018-7456 ?<br>2022-3599 ?<br>2022-4645 ??<br>2023-30774 ?? | 2 |
| `length-unchecked` | 2007-5269 ??<br>2010-1205 ??<br>2011-2501 ??<br>2011-2692 ??<br>2012-3425 ??<br>2018-14550 (도구) ?? | 2012-2806 ?? | 2006-2656 (도구) ??<br>2006-3459 ??<br>2006-3460 ??<br>2010-2067 ??<br>2010-3087 ?<br>2012-5581 ??<br>2013-4244 (도구) ?<br>2015-8784 ??<br>2016-3186 (도구) ??<br>2016-3631 (도구) ??<br>2016-3990 ?<br>2016-5314 ??<br>2016-5321 (도구) ?<br>2016-5652 (도구) ?<br>2017-9117 (도구) ??<br>2018-17101 (도구) ??<br>2018-18557 ?<br>2018-8905 ?<br>2022-22844 (도구) ?? | 3 |
| `uninit-use` | 2004-0421 ??<br>2008-1382 ??<br>2009-0040 ??<br>2009-2042 ?? | 2013-6629 ?<br>2013-6630 ? | 2012-3401 (도구) ??<br>2015-1547 ??<br>2017-7593 ?? | 3 |
| `chunk-tail-overrun` | 2026-33636 ? | - | 2016-9540 (도구) ?? | 2 |
| `return-unchecked` | 2011-3048 ?? | - | 2012-4564 (도구) ? [부]<br>2013-4232 (도구) ??<br>2016-10267 ??<br>2018-18661 (도구) ?<br>2022-0907 (도구) ??<br>2023-3316 ??<br>2024-7006 ??<br>2025-8534 (도구) ?<br>2025-8851 (도구) ? | 2 |
| `error-path-leak` | 2006-7244 ??<br>2008-6218 ??<br>2009-5063 ??<br>2010-2249 ?? | - | 2017-16232 (도구) ?<br>2017-7594 ??<br>2017-9403 ??<br>2017-9404 ??<br>2017-9815 ??<br>2017-9936 ??<br>2018-10801 ??<br>2019-6128 (도구) ?<br>2025-9165 (도구) ? | 2 |
| `other` | 2007-5266 ??<br>2007-5267 ??<br>2007-5268 ??<br>2008-3964 ??<br>2008-5907 ??<br>2011-2691 ??<br>2011-3464 ??<br>2014-0333 ??<br>2019-6129 ?? | - | 2009-2285 ??<br>2010-2597 ??<br>2016-10092 (도구) ??<br>2016-10094 (도구) ??<br>2016-10271 (도구) ??<br>2016-10272 (도구) ??<br>2016-10371 ??<br>2017-10688 ??<br>2017-13726 ??<br>2017-13727 ??<br>2017-7592 ??<br>2017-7601 ??<br>2017-7602 ??<br>2018-10963 ?<br>2018-5784 (도구) ?<br>2022-0891 (도구) ?<br>2022-40090 ??<br>2022-48281 (도구) ??<br>2025-61144 (도구) ?<br>2025-8176 (도구) ? | 2 |
| `unknown` | 2016-3751 ??<br>2018-14048 ??<br>2021-4214 (도구) ??<br>2025-28162 (도구) ??<br>2025-28164 ?? | 2014-9092 ??<br>2017-9614 ??<br>2021-37972 ?? | 2004-0803 ??<br>2004-0929 ??<br>2005-1544 ??<br>2006-0405 ??<br>2006-2024 ??<br>2006-3461 ??<br>2006-3462 ??<br>2006-3465 ??<br>2009-5022 ??<br>2010-2481 ??<br>2010-2596 ??<br>2010-2630 ??<br>2010-2631 ??<br>2012-4447 ??<br>2015-8782 ??<br>2015-8783 ??<br>2016-3619 (도구) ??<br>2016-3620 (도구) ??<br>2016-3621 (도구) ??<br>2016-3625 (도구) ??<br>2016-3632 ??<br>2016-3633 (도구) ??<br>2016-3634 ??<br>2016-5102 (도구) ??<br>2016-5315 ??<br>2016-5316 ??<br>2016-5317 ??<br>2016-5319 ??<br>2016-5322 ??<br>2016-5323 (도구) ??<br>2016-6223 ??<br>2016-8331 ??<br>2016-9533 ??<br>2016-9536 (도구) ??<br>2016-9537 (도구) ??<br>2016-9539 (도구) ??<br>2017-11335 (도구) ??<br>2017-17095 (도구) ??<br>2017-17942 ??<br>2017-17973 (도구) ??<br>2017-5563 ??<br>2018-10126 (도구) ??<br>2018-12900 (도구) ??<br>2018-15209 ??<br>2018-16335 ??<br>2018-17795 (도구) ??<br>2020-18768 ??<br>2022-0924 (도구) ??<br>2022-1056 (도구) ??<br>2022-1210 (도구) ??<br>2022-1354 (도구) ??<br>2022-1355 (도구) ??<br>2022-2868 (도구) ??<br>2022-2953 (도구) ??<br>2022-34266 ??<br>2023-1916 (도구) ??<br>2023-2908 ??<br>2023-30086 (도구) ??<br>2023-30775 (도구) ??<br>2023-3164 (도구) ??<br>2023-3576 (도구) ??<br>2023-3618 ??<br>2023-6228 (도구) ??<br>2025-61143 (도구) ??<br>2025-61145 (도구) ??<br>2025-8177 (도구) ??<br>2025-8961 (도구) ?? | 3 |

## 2-1. 라이브러리 안에서의 비율 (도구 제외)

기록 수가 라이브러리마다 크게 달라서, 건수 대신 "그 라이브러리 기록 중 몇 %인가"로 본다. 도구(`component: tool`) 기록과 `unknown`·`other` 는 뺐다. 분모가 작은 라이브러리는 1건이 몇 %씩 움직이므로 건수를 함께 본다.

**기능** (분모: libpng 55건, libjpeg-turbo 19건, libtiff 141건)

| 구분 | libpng | libjpeg-turbo | libtiff | 라이브러리 수 |
|---|---|---|---|---|
| `row-decode` | 4% (2) | 5% (1) | 30% (42) | 3 |
| `output-geometry` | 2% (1) | 26% (5) | 4% (6) | 3 |
| `pixel-transform` | 16% (9) | 26% (5) | 4% (6) | 3 |
| `header-parse` | 18% (10) | 21% (4) | 25% (35) | 3 |
| `metadata-api` | 16% (9) | - | 16% (22) | 2 |
| `lifecycle-error` | 16% (9) | - | 2% (3) | 2 |
| `encode` | 11% (6) | 5% (1) | 13% (19) | 3 |
| `region-edge` | 5% (3) | 11% (2) | 1% (2) | 3 |
| `progressive` | 9% (5) | 5% (1) | - | 2 |
| `full-image` | 2% (1) | - | 4% (6) | 2 |

**원인 패턴** (분모: libpng 44건, libjpeg-turbo 17건, libtiff 104건)

| 구분 | libpng | libjpeg-turbo | libtiff | 라이브러리 수 |
|---|---|---|---|---|
| `unguarded-combination` | 7% (3) | 24% (4) | 8% (8) | 3 |
| `mul-overflow` | 7% (3) | 12% (2) | 13% (14) | 3 |
| `related-fields-inconsistent` | 2% (1) | - | 13% (14) | 2 |
| `lut-range-mismatch` | 7% (3) | 12% (2) | 3% (3) | 3 |
| `format-buffer-mismatch` | 5% (2) | 12% (2) | 2% (2) | 3 |
| `uninit-use` | 9% (4) | 12% (2) | 2% (2) | 3 |
| `length-unchecked` | 11% (5) | 6% (1) | 10% (10) | 3 |
| `empty-array-null` | 2% (1) | - | 10% (10) | 2 |
| `error-path-leak` | 9% (4) | - | 6% (6) | 2 |
| `alloc-no-cap` | 5% (2) | 6% (1) | 8% (8) | 3 |
| `narrowing-cast` | 5% (2) | - | 8% (8) | 2 |
| `dimension-unchecked` | 5% (2) | 6% (1) | 7% (7) | 3 |
| `stale-state` | 5% (2) | - | 7% (7) | 2 |
| `sub-underflow` | 5% (2) | 6% (1) | 1% (1) | 3 |
| `worst-case-underestimate` | - | 6% (1) | - | 1 |
| `dangling-alias` | 5% (2) | - | - | 1 |
| `return-unchecked` | 2% (1) | - | 3% (3) | 2 |
| `error-path-lifetime` | 2% (1) | - | 1% (1) | 2 |
| `index-semantics-mismatch` | 2% (1) | - | - | 1 |
| `stride-size-confusion` | 2% (1) | - | - | 1 |
| `parser-desync` | 2% (1) | - | - | 1 |
| `chunk-tail-overrun` | 2% (1) | - | - | 1 |

## 3. 다음에 볼 후보

두 라이브러리 이상에 사례가 있는 원인 패턴과, 아직 사례가 없는 라이브러리. 빈칸은 '없다'가 아니라 '이 DB에 아직 없다'는 뜻이다.

| 원인 패턴 | 설명 | 사례가 있는 곳 | 사례가 없는 곳 | 사례가 나온 기능 |
|---|---|---|---|---|
| `lut-range-mismatch` | 조회 테이블(팔레트 포함)의 크기와 인덱스로 쓰는 값의 범위가 맞지 않음 | libpng, libjpeg-turbo, libtiff | - | encode, header-parse, metadata-api, pixel-transform, tool-logic |
| `mul-overflow` | 크기·오프셋 곱셈을 좁은 정수 폭으로 계산해 값이 돌아감 | libpng, libjpeg-turbo, libtiff | - | encode, full-image, header-parse, metadata-api, output-geometry, pixel-transform, region-edge, row-decode, tool-logic, unknown |
| `sub-underflow` | 부호 없는 뺄셈이 0 아래로 내려가 큰 값이 됨 (가장자리·남은 길이 계산) | libpng, libjpeg-turbo, libtiff | - | encode, pixel-transform, progressive, region-edge, tool-logic |
| `dimension-unchecked` | 헤더의 치수 값(0, 과대)을 유효 범위 검증 없이 계산에 사용 | libpng, libjpeg-turbo, libtiff | - | encode, full-image, header-parse, metadata-api, output-geometry, region-edge, row-decode, tool-logic |
| `alloc-no-cap` | 입력 값으로 계산한 할당 크기에 상한이 없음 | libpng, libjpeg-turbo, libtiff | - | header-parse, output-geometry, row-decode, unknown |
| `format-buffer-mismatch` | 픽셀 형식·변환 상태와 버퍼 크기에 대한 가정이 서로 다름 | libpng, libjpeg-turbo, libtiff | - | encode, pixel-transform, region-edge, row-decode, tool-logic |
| `unguarded-combination` | 기능·빌드 조합이 기존 코드의 가정을 깨는데 그 조합을 막는 검사가 없음 | libpng, libjpeg-turbo, libtiff | - | header-parse, metadata-api, output-geometry, pixel-transform, region-edge, row-decode, tool-logic |
| `stale-state` | 자원을 놓거나 다시 할당한 뒤 남은 상태(포인터·크기)를 갱신하지 않음 | libpng, libtiff | libjpeg-turbo | encode, metadata-api, row-decode, tool-logic |
| `worst-case-underestimate` | 출력의 최악 크기를 작게 잡음 | libjpeg-turbo, libtiff | libpng | encode, tool-logic |
| `empty-array-null` | 빈 배열(개수 0)이 NULL로 오는 경우를 확인하지 않음 | libpng, libtiff | libjpeg-turbo | encode, header-parse, metadata-api, pixel-transform, row-decode |
| `error-path-lifetime` | 에러 처리 경로에서 이미 해제한 객체를 사용 | libpng, libtiff | libjpeg-turbo | lifecycle-error |
| `narrowing-cast` | 좁은 타입으로 캐스팅해 부호나 상위 비트가 잘림 (mul-overflow 와 같은 정수 폭 계열) | libpng, libtiff | libjpeg-turbo | encode, full-image, header-parse, output-geometry, tool-logic |
| `related-fields-inconsistent` | 서로 맞아야 하는 두 헤더 필드(개수·채널 수 등)의 관계를 검증하지 않음 | libpng, libtiff | libjpeg-turbo | encode, full-image, header-parse, metadata-api, pixel-transform, row-decode |
| `length-unchecked` | 입력이 정하는 길이·개수를 버퍼 용량과 비교하지 않고 복사 | libpng, libjpeg-turbo, libtiff | - | encode, header-parse, lifecycle-error, metadata-api, progressive, row-decode, tool-logic |
| `uninit-use` | 일부만 채운 메모리를 초기화하지 않은 채 사용 | libpng, libjpeg-turbo, libtiff | - | header-parse, lifecycle-error, region-edge, row-decode, tool-logic |
| `chunk-tail-overrun` | 고정 크기 묶음으로 도는 루프가 마지막 남은 부분을 확인하지 않음 | libpng, libtiff | libjpeg-turbo | pixel-transform, tool-logic |
| `return-unchecked` | 실패할 수 있는 호출의 반환값을 확인하지 않고 사용 | libpng, libtiff | libjpeg-turbo | lifecycle-error, metadata-api, row-decode, tool-logic |
| `error-path-leak` | 에러 경로에서 자원 해제를 빠뜨림 | libpng, libtiff | libjpeg-turbo | encode, header-parse, lifecycle-error, row-decode, tool-logic |
| `other` | 위 어디에도 안 맞음 (비슷한 것이 2건 모이면 새 패턴으로 올린다) | libpng, libtiff | libjpeg-turbo | encode, header-parse, lifecycle-error, metadata-api, output-geometry, pixel-transform, progressive, row-decode, tool-logic, unknown |

## 4. 기록 현황

- **라이브러리**: libtiff 263, libpng 59, libjpeg-turbo 20
- **구성 요소**: core 217, tool 117, aux-format 8
- **근거 수준**: unverified 249, analysis-only 65, reproduced 23, public-poc 3, partial 2
- **출처**: nvd-only 249, nvd-diff 62, human-doc 31
- **사람이 검토한 기록**: 0 / 342

## 5. 전체 기록

| CVE | 라이브러리 | 구성 | 기능 | 원인 패턴 | 결과 | 근거 | 취약 함수 |
|---|---|---|---|---|---|---|---|
| CVE-2004-0421 | libpng | core | lifecycle-error | uninit-use | oob-read | unverified | `png_format_buffer` |
| CVE-2004-0803 | libtiff | core | row-decode | unknown | oob-write | unverified | `` |
| CVE-2004-0804 | libtiff | core | header-parse | dimension-unchecked | div-zero | unverified | `` |
| CVE-2004-0886 | libtiff | core | unknown | mul-overflow | oob-write | unverified | `` |
| CVE-2004-0929 | libtiff | core | metadata-api | unknown | oob-write | unverified | `OJPEGVSetField` |
| CVE-2004-1183 | libtiff | tool | tool-logic | mul-overflow | other | unverified | `` |
| CVE-2004-1307 | libtiff | core | header-parse | mul-overflow | oob-write | unverified | `TIFFFetchStripThing` |
| CVE-2004-1308 | libtiff | core | header-parse | mul-overflow | oob-write | unverified | `` |
| CVE-2005-1544 | libtiff | core | header-parse | unknown | oob-write | unverified | `` |
| CVE-2005-2452 | libtiff | core | output-geometry | dimension-unchecked | div-zero | unverified | `` |
| CVE-2006-0405 | libtiff | core | header-parse | unknown | null-deref | unverified | `TIFFFetchShortPair` |
| CVE-2006-2024 | libtiff | core | header-parse | unknown | other | unverified | `TIFFFetchAnyArray 등` |
| CVE-2006-2025 | libtiff | core | header-parse | mul-overflow | other | unverified | `TIFFFetchData` |
| CVE-2006-2026 | libtiff | core | lifecycle-error | error-path-lifetime | uaf | unverified | `` |
| CVE-2006-2120 | libtiff | core | pixel-transform | lut-range-mismatch | oob-read | unverified | `TIFFToRGB` |
| CVE-2006-2193 | libtiff | tool | tool-logic | worst-case-underestimate | oob-write | unverified | `t2p_write_pdf_string` |
| CVE-2006-2656 | libtiff | tool | tool-logic | length-unchecked | oob-write | unverified | `` |
| CVE-2006-3459 | libtiff | core | header-parse | length-unchecked | oob-write | unverified | `TIFFFetchShortPair` |
| CVE-2006-3460 | libtiff | core | row-decode | length-unchecked | oob-write | unverified | `` |
| CVE-2006-3461 | libtiff | core | row-decode | unknown | oob-write | unverified | `` |
| CVE-2006-3462 | libtiff | core | row-decode | unknown | oob-write | unverified | `` |
| CVE-2006-3463 | libtiff | core | header-parse | narrowing-cast | hang | unverified | `EstimateStripByteCounts` |
| CVE-2006-3464 | libtiff | core | header-parse | mul-overflow | other | unverified | `` |
| CVE-2006-3465 | libtiff | core | metadata-api | unknown | other | unverified | `` |
| CVE-2006-7244 | libpng | core | encode | error-path-leak | leak | unverified | `` |
| CVE-2007-5266 | libpng | core | metadata-api | other | other | unverified | `png_set_iCCP` |
| CVE-2007-5267 | libpng | core | metadata-api | other | other | unverified | `png_set_iCCP` |
| CVE-2007-5268 | libpng | core | pixel-transform | other | other | unverified | `` |
| CVE-2007-5269 | libpng | core | header-parse | length-unchecked | oob-read | unverified | `png_handle_pCAL, png_handle_sCAL, png_push_read_tEXt, png_handle_iTXt, png_handle_zTXt` |
| CVE-2008-1382 | libpng | core | header-parse | uninit-use | uninit-read | unverified | `` |
| CVE-2008-2327 | libtiff | core | row-decode | stale-state | oob-write | analysis-only | `LZWDecode, LZWDecodeCompat` |
| CVE-2008-3964 | libpng | core | progressive | other | other | unverified | `png_push_read_zTXt` |
| CVE-2008-5907 | libpng | core | encode | other | oob-write | unverified | `png_check_keyword` |
| CVE-2008-6218 | libpng | core | header-parse | error-path-leak | leak | unverified | `png_handle_tEXt` |
| CVE-2009-0040 | libpng | core | lifecycle-error | uninit-use | other | unverified | `png_read_png 등` |
| CVE-2009-2042 | libpng | core | region-edge | uninit-use | uninit-read | unverified | `` |
| CVE-2009-2285 | libtiff | core | row-decode | other | other | unverified | `LZWDecodeCompat` |
| CVE-2009-2347 | libtiff | tool | tool-logic | mul-overflow | oob-write | analysis-only | `cvt_whole_image (tiff2rgba), tiffcvt (rgb2ycbcr)` |
| CVE-2009-5022 | libtiff | core | row-decode | unknown | oob-write | unverified | `` |
| CVE-2009-5063 | libpng | core | encode | error-path-leak | leak | unverified | `` |
| CVE-2010-0205 | libpng | core | header-parse | alloc-no-cap | oom | unverified | `png_decompress_chunk` |
| CVE-2010-1205 | libpng | core | progressive | length-unchecked | oob-write | unverified | `` |
| CVE-2010-2065 | libtiff | core | output-geometry | mul-overflow | oob-write | unverified | `TIFFroundup (매크로)` |
| CVE-2010-2067 | libtiff | core | header-parse | length-unchecked | oob-write | unverified | `TIFFFetchSubjectDistance` |
| CVE-2010-2233 | libtiff | core | full-image | narrowing-cast | other | unverified | `` |
| CVE-2010-2249 | libpng | core | header-parse | error-path-leak | leak | unverified | `` |
| CVE-2010-2443 | libtiff | core | row-decode | empty-array-null | null-deref | unverified | `OJPEGReadBufferFill` |
| CVE-2010-2481 | libtiff | core | header-parse | unknown | oob-read | unverified | `TIFFExtractData (매크로)` |
| CVE-2010-2482 | libtiff | core | row-decode | empty-array-null | null-deref | unverified | `` |
| CVE-2010-2483 | libtiff | core | full-image | related-fields-inconsistent | oob-read | unverified | `TIFFRGBAImageGet` |
| CVE-2010-2595 | libtiff | core | pixel-transform | lut-range-mismatch | oob-read | analysis-only | `TIFFYCbCrtoRGB` |
| CVE-2010-2596 | libtiff | core | row-decode | unknown | other | unverified | `OJPEGPostDecode` |
| CVE-2010-2597 | libtiff | core | output-geometry | other | div-zero | unverified | `TIFFVStripSize` |
| CVE-2010-2630 | libtiff | core | header-parse | unknown | other | unverified | `TIFFReadDirectory` |
| CVE-2010-2631 | libtiff | core | header-parse | unknown | other | unverified | `` |
| CVE-2010-3087 | libtiff | core | row-decode | length-unchecked | oob-write | analysis-only | `JPEGDecodeRaw` |
| CVE-2010-4665 | libtiff | tool | tool-logic | mul-overflow | other | unverified | `ReadDirectory` |
| CVE-2011-0408 | libpng | core | pixel-transform | sub-underflow | oob-write | unverified | `png_do_expand_palette, png_do_rgb_to_gray` |
| CVE-2011-1167 | libtiff | core | row-decode | format-buffer-mismatch | oob-write | analysis-only | `ThunderDecode` |
| CVE-2011-2501 | libpng | core | lifecycle-error | length-unchecked | oob-read | unverified | `png_format_buffer` |
| CVE-2011-2690 | libpng | core | pixel-transform | unguarded-combination | oob-write | unverified | `` |
| CVE-2011-2691 | libpng | core | lifecycle-error | other | null-deref | unverified | `png_err` |
| CVE-2011-2692 | libpng | core | header-parse | length-unchecked | other | unverified | `png_handle_sCAL` |
| CVE-2011-3045 | libpng | core | header-parse | narrowing-cast | other | unverified | `png_inflate` |
| CVE-2011-3048 | libpng | core | metadata-api | return-unchecked | oob-write | unverified | `png_set_text_2` |
| CVE-2011-3464 | libpng | core | lifecycle-error | other | oob-write | unverified | `png_formatted_warning` |
| CVE-2012-1173 | libtiff | core | full-image | mul-overflow | oob-write | analysis-only | `gtTileSeparate, gtStripSeparate` |
| CVE-2012-2088 | libtiff | core | output-geometry | narrowing-cast | oob-write | analysis-only | `TIFFVStripSize` |
| CVE-2012-2113 | libtiff | tool | tool-logic | mul-overflow | oob-write | unverified | `` |
| CVE-2012-2806 | libjpeg-turbo | core | header-parse | length-unchecked | oob-write | unverified | `get_sos` |
| CVE-2012-3401 | libtiff | tool | tool-logic | uninit-use | oob-write | unverified | `t2p_read_tiff_init` |
| CVE-2012-3425 | libpng | core | progressive | length-unchecked | oob-read | unverified | `png_push_read_zTXt` |
| CVE-2012-4447 | libtiff | core | row-decode | unknown | oob-write | unverified | `` |
| CVE-2012-4564 | libtiff | tool | tool-logic | mul-overflow | oob-write | analysis-only | `` |
| CVE-2012-5581 | libtiff | core | metadata-api | length-unchecked | oob-write | unverified | `` |
| CVE-2013-4231 | libtiff | tool | tool-logic | lut-range-mismatch | oob-write | analysis-only | `readraster` |
| CVE-2013-4232 | libtiff | tool | tool-logic | return-unchecked | uaf | unverified | `t2p_readwrite_pdf_image` |
| CVE-2013-4243 | libtiff | tool | tool-logic | dimension-unchecked | oob-write | unverified | `readgifimage` |
| CVE-2013-4244 | libtiff | tool | tool-logic | length-unchecked | oob-write | analysis-only | `` |
| CVE-2013-6629 | libjpeg-turbo | core | header-parse | uninit-use | uninit-read | analysis-only | `get_sos` |
| CVE-2013-6630 | libjpeg-turbo | core | header-parse | uninit-use | uninit-read | analysis-only | `get_dht` |
| CVE-2013-6954 | libpng | core | pixel-transform | empty-array-null | null-deref | unverified | `png_do_expand_palette` |
| CVE-2013-7353 | libpng | core | metadata-api | mul-overflow | oob-write | unverified | `png_set_unknown_chunks` |
| CVE-2013-7354 | libpng | core | metadata-api | mul-overflow | oob-write | unverified | `png_set_sPLT, png_set_text_2` |
| CVE-2014-0333 | libpng | core | progressive | other | hang | unverified | `png_push_read_chunk` |
| CVE-2014-8127 | libtiff | core | header-parse | related-fields-inconsistent | oob-read | analysis-only | `` |
| CVE-2014-8128 | libtiff | core | header-parse | unguarded-combination | oob-write | unverified | `` |
| CVE-2014-8129 | libtiff | core | row-decode | format-buffer-mismatch | oob-write | analysis-only | `NeXTDecode` |
| CVE-2014-8130 | libtiff | core | encode | dimension-unchecked | div-zero | unverified | `_TIFFmalloc` |
| CVE-2014-9092 | libjpeg-turbo | core | header-parse | unknown | other | unverified | `` |
| CVE-2014-9330 | libtiff | tool | tool-logic | mul-overflow | oob-read | unverified | `` |
| CVE-2014-9495 | libpng | core | region-edge | dimension-unchecked | oob-write | analysis-only | `png_combine_row` |
| CVE-2015-0973 | libpng | core | row-decode | dimension-unchecked | oob-write | analysis-only | `png_read_IDAT_data` |
| CVE-2015-1547 | libtiff | core | row-decode | uninit-use | uninit-read | unverified | `NeXTDecode` |
| CVE-2015-7313 | libtiff | core | unknown | alloc-no-cap | oom | unverified | `` |
| CVE-2015-7554 | libtiff | core | metadata-api | unguarded-combination | oob-write | analysis-only | `_TIFFVGetField` |
| CVE-2015-7981 | libpng | core | metadata-api | lut-range-mismatch | oob-read | unverified | `png_convert_to_rfc1123` |
| CVE-2015-8126 | libpng | core | header-parse | lut-range-mismatch | oob-write | reproduced | `png_set_PLTE / png_get_PLTE` |
| CVE-2015-8472 | libpng | core | header-parse | related-fields-inconsistent | oob-write | unverified | `png_set_PLTE` |
| CVE-2015-8540 | libpng | core | encode | sub-underflow | oob-read | unverified | `png_check_keyword` |
| CVE-2015-8665 | libtiff | core | pixel-transform | related-fields-inconsistent | oob-read | analysis-only | `TIFFRGBAImage 의 put* 루틴` |
| CVE-2015-8668 | libtiff | tool | tool-logic | dimension-unchecked | oob-write | unverified | `PackBitsPreEncode` |
| CVE-2015-8683 | libtiff | core | pixel-transform | related-fields-inconsistent | oob-read | unverified | `putcontig8bitCIELab` |
| CVE-2015-8781 | libtiff | core | row-decode | related-fields-inconsistent | oob-write | unverified | `` |
| CVE-2015-8782 | libtiff | core | row-decode | unknown | oob-write | unverified | `` |
| CVE-2015-8783 | libtiff | core | row-decode | unknown | oob-read | unverified | `` |
| CVE-2015-8784 | libtiff | core | row-decode | length-unchecked | oob-write | unverified | `NeXTDecode` |
| CVE-2015-8870 | libtiff | tool | tool-logic | mul-overflow | oob-read | unverified | `` |
| CVE-2016-10087 | libpng | core | metadata-api | stale-state | null-deref | unverified | `png_set_text_2` |
| CVE-2016-10092 | libtiff | tool | tool-logic | other | oob-write | unverified | `readContigStripsIntoBuffer` |
| CVE-2016-10093 | libtiff | tool | tool-logic | mul-overflow | oob-write | unverified | `` |
| CVE-2016-10094 | libtiff | tool | tool-logic | other | oob-write | unverified | `t2p_readwrite_pdf_image_tile` |
| CVE-2016-10095 | libtiff | core | metadata-api | unguarded-combination | oob-write | unverified | `_TIFFVGetField` |
| CVE-2016-10266 | libtiff | core | row-decode | mul-overflow | div-zero | unverified | `TIFFReadEncodedStrip` |
| CVE-2016-10267 | libtiff | core | row-decode | return-unchecked | div-zero | unverified | `OJPEGDecode` |
| CVE-2016-10268 | libtiff | tool | tool-logic | sub-underflow | oob-read | unverified | `cpDecodedStrips` |
| CVE-2016-10269 | libtiff | core | encode | stale-state | oob-read | unverified | `` |
| CVE-2016-10270 | libtiff | core | header-parse | related-fields-inconsistent | oob-read | unverified | `ChopUpSingleUncompressedStrip` |
| CVE-2016-10271 | libtiff | tool | tool-logic | other | oob-read | unverified | `readContigStripsIntoBuffer` |
| CVE-2016-10272 | libtiff | tool | tool-logic | other | oob-write | unverified | `readContigStripsIntoBuffer` |
| CVE-2016-10371 | libtiff | core | encode | other | other | unverified | `TIFFWriteDirectoryTagCheckedRational` |
| CVE-2016-3186 | libtiff | tool | tool-logic | length-unchecked | oob-write | unverified | `readextension` |
| CVE-2016-3619 | libtiff | tool | tool-logic | unknown | oob-read | unverified | `DumpModeEncode` |
| CVE-2016-3620 | libtiff | tool | tool-logic | unknown | oob-read | unverified | `ZIPEncode` |
| CVE-2016-3621 | libtiff | tool | tool-logic | unknown | oob-read | unverified | `LZWEncode` |
| CVE-2016-3622 | libtiff | core | row-decode | unguarded-combination | div-zero | analysis-only | `fpAcc` |
| CVE-2016-3623 | libtiff | tool | tool-logic | dimension-unchecked | div-zero | analysis-only | `` |
| CVE-2016-3624 | libtiff | tool | tool-logic | dimension-unchecked | oob-write | unverified | `cvtClump` |
| CVE-2016-3625 | libtiff | tool | tool-logic | unknown | oob-read | unverified | `` |
| CVE-2016-3631 | libtiff | tool | tool-logic | length-unchecked | oob-read | unverified | `cpStrips, cpTiles` |
| CVE-2016-3632 | libtiff | core | metadata-api | unknown | oob-write | unverified | `_TIFFVGetField` |
| CVE-2016-3633 | libtiff | tool | tool-logic | unknown | oob-read | unverified | `setrow` |
| CVE-2016-3634 | libtiff | core | metadata-api | unknown | oob-read | unverified | `tagCompare` |
| CVE-2016-3658 | libtiff | core | encode | related-fields-inconsistent | oob-read | unverified | `TIFFWriteDirectoryTagLongLong8Array` |
| CVE-2016-3751 | libpng | core | unknown | unknown | other | unverified | `` |
| CVE-2016-3945 | libtiff | tool | tool-logic | mul-overflow | oob-write | analysis-only | `cvt_by_strip, cvt_by_tile` |
| CVE-2016-3990 | libtiff | core | encode | length-unchecked | oob-write | analysis-only | `horizontalDifference8 (PixarLogEncode)` |
| CVE-2016-3991 | libtiff | tool | tool-logic | dimension-unchecked | oob-write | analysis-only | `loadImage (readContigTilesIntoBuffer)` |
| CVE-2016-5102 | libtiff | tool | tool-logic | unknown | oob-write | unverified | `readgifimage` |
| CVE-2016-5314 | libtiff | core | row-decode | length-unchecked | oob-write | unverified | `PixarLogDecode` |
| CVE-2016-5315 | libtiff | core | metadata-api | unknown | oob-read | unverified | `setByteArray` |
| CVE-2016-5316 | libtiff | core | row-decode | unknown | oob-read | unverified | `PixarLogCleanup` |
| CVE-2016-5317 | libtiff | core | row-decode | unknown | oob-write | unverified | `PixarLogDecode` |
| CVE-2016-5318 | libtiff | core | metadata-api | unguarded-combination | oob-write | unverified | `_TIFFVGetField` |
| CVE-2016-5319 | libtiff | core | encode | unknown | oob-write | unverified | `` |
| CVE-2016-5321 | libtiff | tool | tool-logic | length-unchecked | oob-read | analysis-only | `DumpModeDecode` |
| CVE-2016-5322 | libtiff | core | metadata-api | unknown | oob-read | unverified | `setByteArray` |
| CVE-2016-5323 | libtiff | tool | tool-logic | unknown | div-zero | unverified | `_TIFFFax3fillruns` |
| CVE-2016-5652 | libtiff | tool | tool-logic | length-unchecked | oob-write | analysis-only | `t2p_readwrite_pdf_image_tile` |
| CVE-2016-6223 | libtiff | core | row-decode | unknown | oob-read | unverified | `TIFFReadRawStrip1, TIFFReadRawTile1` |
| CVE-2016-8331 | libtiff | core | unknown | unknown | other | unverified | `` |
| CVE-2016-9273 | libtiff | core | header-parse | related-fields-inconsistent | oob-read | analysis-only | `ChopUpSingleUncompressedStrip` |
| CVE-2016-9297 | libtiff | core | header-parse | empty-array-null | oob-read | analysis-only | `TIFFFetchNormalTag` |
| CVE-2016-9448 | libtiff | core | header-parse | empty-array-null | null-deref | unverified | `TIFFFetchNormalTag` |
| CVE-2016-9453 | libtiff | tool | tool-logic | sub-underflow | oob-write | unverified | `t2p_readwrite_pdf_image_tile` |
| CVE-2016-9532 | libtiff | tool | tool-logic | mul-overflow | oob-read | unverified | `writeBufferToSeparateStrips` |
| CVE-2016-9533 | libtiff | core | row-decode | unknown | oob-write | unverified | `horizontalDifference` |
| CVE-2016-9534 | libtiff | core | encode | stale-state | oob-write | unverified | `TIFFFlushData1` |
| CVE-2016-9535 | libtiff | core | row-decode | unguarded-combination | oob-write | unverified | `` |
| CVE-2016-9536 | libtiff | tool | tool-logic | unknown | oob-write | unverified | `t2p_process_jpeg_strip` |
| CVE-2016-9537 | libtiff | tool | tool-logic | unknown | oob-write | unverified | `` |
| CVE-2016-9538 | libtiff | tool | tool-logic | narrowing-cast | uninit-read | unverified | `readContigStripsIntoBuffer` |
| CVE-2016-9539 | libtiff | tool | tool-logic | unknown | oob-read | unverified | `readContigTilesIntoBuffer` |
| CVE-2016-9540 | libtiff | tool | tool-logic | chunk-tail-overrun | oob-write | unverified | `cpStripToTile` |
| CVE-2017-10688 | libtiff | core | encode | other | other | unverified | `TIFFWriteDirectoryTagCheckedLong8Array` |
| CVE-2017-11335 | libtiff | tool | tool-logic | unknown | oob-write | unverified | `` |
| CVE-2017-11613 | libtiff | core | header-parse | alloc-no-cap | oom | analysis-only | `ChopUpSingleUncompressedStrip` |
| CVE-2017-12652 | libpng | core | header-parse | alloc-no-cap | oom | analysis-only | `png_read_chunk_header, png_push_read_chunk` |
| CVE-2017-12944 | libtiff | core | header-parse | alloc-no-cap | oom | unverified | `TIFFReadDirEntryArray` |
| CVE-2017-13726 | libtiff | core | encode | other | other | unverified | `TIFFWriteDirectorySec` |
| CVE-2017-13727 | libtiff | core | encode | other | other | unverified | `TIFFWriteDirectoryTagSubifd` |
| CVE-2017-15232 | libjpeg-turbo | core | region-edge | unguarded-combination | null-deref | unverified | `` |
| CVE-2017-16232 | libtiff | tool | tool-logic | error-path-leak | leak | analysis-only | `` |
| CVE-2017-17095 | libtiff | tool | tool-logic | unknown | oob-write | unverified | `` |
| CVE-2017-17942 | libtiff | core | encode | unknown | oob-read | unverified | `PackBitsEncode` |
| CVE-2017-17973 | libtiff | tool | tool-logic | unknown | uaf | unverified | `t2p_writeproc` |
| CVE-2017-18013 | libtiff | core | metadata-api | empty-array-null | null-deref | analysis-only | `TIFFPrintDirectory` |
| CVE-2017-5225 | libtiff | tool | tool-logic | unguarded-combination | oob-write | unverified | `cpContig2SeparateByRow, cpSeparate2ContigByRow` |
| CVE-2017-5563 | libtiff | core | encode | unknown | oob-read | unverified | `` |
| CVE-2017-7592 | libtiff | core | pixel-transform | other | other | unverified | `putagreytile` |
| CVE-2017-7593 | libtiff | core | row-decode | uninit-use | uninit-read | unverified | `` |
| CVE-2017-7594 | libtiff | core | row-decode | error-path-leak | leak | unverified | `OJPEGReadHeaderInfoSecTablesDcTable` |
| CVE-2017-7595 | libtiff | core | encode | dimension-unchecked | div-zero | unverified | `JPEGSetupEncode` |
| CVE-2017-7596 | libtiff | core | header-parse | narrowing-cast | other | unverified | `` |
| CVE-2017-7597 | libtiff | core | header-parse | narrowing-cast | other | unverified | `` |
| CVE-2017-7598 | libtiff | core | header-parse | dimension-unchecked | div-zero | unverified | `` |
| CVE-2017-7599 | libtiff | core | header-parse | narrowing-cast | other | unverified | `` |
| CVE-2017-7600 | libtiff | core | header-parse | narrowing-cast | other | unverified | `` |
| CVE-2017-7601 | libtiff | core | unknown | other | other | unverified | `` |
| CVE-2017-7602 | libtiff | core | unknown | other | other | unverified | `` |
| CVE-2017-9117 | libtiff | tool | tool-logic | length-unchecked | oob-read | unverified | `` |
| CVE-2017-9147 | libtiff | core | metadata-api | unguarded-combination | oob-read | unverified | `_TIFFVGetField` |
| CVE-2017-9403 | libtiff | core | header-parse | error-path-leak | leak | unverified | `TIFFReadDirEntryLong8Array` |
| CVE-2017-9404 | libtiff | core | row-decode | error-path-leak | leak | unverified | `OJPEGReadHeaderInfoSecTablesQTable` |
| CVE-2017-9614 | libjpeg-turbo | core | row-decode | unknown | other | unverified | `fill_input_buffer` |
| CVE-2017-9815 | libtiff | core | header-parse | error-path-leak | leak | unverified | `TIFFReadDirEntryLong8Array` |
| CVE-2017-9935 | libtiff | tool | tool-logic | stale-state | oob-write | analysis-only | `t2p_write_pdf` |
| CVE-2017-9936 | libtiff | core | row-decode | error-path-leak | leak | unverified | `JBIGDecode` |
| CVE-2017-9937 | libtiff | core | row-decode | alloc-no-cap | oom | unverified | `` |
| CVE-2018-10126 | libtiff | tool | tool-logic | unknown | null-deref | unverified | `jpeg_fdct_16x16` |
| CVE-2018-10779 | libtiff | core | encode | mul-overflow | oob-read | analysis-only | `TIFFWriteScanline` |
| CVE-2018-10801 | libtiff | core | lifecycle-error | error-path-leak | leak | unverified | `TIFFClientOpen` |
| CVE-2018-10963 | libtiff | core | encode | other | other | analysis-only | `TIFFWriteDirectorySec` |
| CVE-2018-1152 | libjpeg-turbo | aux-format | output-geometry | mul-overflow | div-zero | reproduced | `alloc_sarray` |
| CVE-2018-12900 | libtiff | tool | tool-logic | unknown | oob-write | unverified | `cpSeparateBufToContigBuf` |
| CVE-2018-13785 | libpng | core | output-geometry | mul-overflow | div-zero | partial | `png_check_chunk_length` |
| CVE-2018-14048 | libpng | core | lifecycle-error | unknown | other | unverified | `png_free_data` |
| CVE-2018-14498 | libjpeg-turbo | aux-format | pixel-transform | lut-range-mismatch | oob-read | reproduced | `get_8bit_row` |
| CVE-2018-14550 | libpng | tool | tool-logic | length-unchecked | oob-write | unverified | `get_token` |
| CVE-2018-15209 | libtiff | core | header-parse | unknown | oob-write | unverified | `ChopUpSingleUncompressedStrip` |
| CVE-2018-16335 | libtiff | core | header-parse | unknown | oob-write | unverified | `ChopUpSingleUncompressedStrip` |
| CVE-2018-17000 | libtiff | core | encode | empty-array-null | null-deref | unverified | `TIFFWriteDirectoryTagTransferfunction` |
| CVE-2018-17100 | libtiff | tool | tool-logic | mul-overflow | other | unverified | `multiply_ms` |
| CVE-2018-17101 | libtiff | tool | tool-logic | length-unchecked | oob-write | unverified | `cpTags` |
| CVE-2018-17795 | libtiff | tool | tool-logic | unknown | oob-write | unverified | `t2p_write_pdf` |
| CVE-2018-18557 | libtiff | core | row-decode | length-unchecked | oob-write | analysis-only | `JBIGDecode` |
| CVE-2018-18661 | libtiff | tool | tool-logic | return-unchecked | null-deref | analysis-only | `LZWDecode` |
| CVE-2018-19210 | libtiff | core | metadata-api | related-fields-inconsistent | null-deref | analysis-only | `TIFFWriteDirectorySec` |
| CVE-2018-19664 | libjpeg-turbo | aux-format | pixel-transform | format-buffer-mismatch | oob-read | reproduced | `put_pixel_rows` |
| CVE-2018-20330 | libjpeg-turbo | aux-format | output-geometry | mul-overflow | oob-write | unverified | `tjLoadImage` |
| CVE-2018-5360 | libtiff | core | metadata-api | related-fields-inconsistent | oob-read | unverified | `` |
| CVE-2018-5784 | libtiff | tool | tool-logic | other | hang | analysis-only | `TIFFSetDirectory` |
| CVE-2018-7456 | libtiff | core | metadata-api | related-fields-inconsistent | null-deref | analysis-only | `TIFFPrintDirectory` |
| CVE-2018-8905 | libtiff | core | row-decode | length-unchecked | oob-write | analysis-only | `LZWDecodeCompat` |
| CVE-2019-13960 | libjpeg-turbo | core | output-geometry | alloc-no-cap | oom | unverified | `` |
| CVE-2019-14973 | libtiff | core | output-geometry | mul-overflow | other | analysis-only | `_TIFFCheckMalloc, _TIFFCheckRealloc` |
| CVE-2019-17546 | libtiff | core | full-image | mul-overflow | oob-write | analysis-only | `gtStripContig, gtStripSeparate` |
| CVE-2019-6128 | libtiff | tool | tool-logic | error-path-leak | leak | analysis-only | `` |
| CVE-2019-6129 | libpng | core | lifecycle-error | other | leak | unverified | `png_create_info_struct` |
| CVE-2019-7317 | libpng | core | lifecycle-error | error-path-lifetime | uaf | reproduced | `png_safe_execute` |
| CVE-2019-7663 | libtiff | core | encode | empty-array-null | null-deref | analysis-only | `TIFFWriteDirectoryTagTransferfunction` |
| CVE-2020-13790 | libjpeg-turbo | aux-format | pixel-transform | lut-range-mismatch | oob-read | public-poc | `get_rgb_row` |
| CVE-2020-17541 | libjpeg-turbo | core | encode | worst-case-underestimate | oob-write | analysis-only | `encode_one_block` |
| CVE-2020-18768 | libtiff | core | unknown | unknown | oob-write | unverified | `_TIFFmemcpy` |
| CVE-2020-35521 | libtiff | core | row-decode | alloc-no-cap | oom | unverified | `` |
| CVE-2020-35522 | libtiff | core | row-decode | alloc-no-cap | oom | unverified | `` |
| CVE-2020-35523 | libtiff | core | full-image | narrowing-cast | oob-write | analysis-only | `gtTileContig` |
| CVE-2020-35524 | libtiff | tool | tool-logic | format-buffer-mismatch | oob-write | analysis-only | `t2p_read_tiff_size` |
| CVE-2020-35538 | libjpeg-turbo | core | region-edge | unguarded-combination | null-deref | analysis-only | `read_and_discard_scanlines (jcopy_sample_rows 에서 크래시)` |
| CVE-2021-20205 | libjpeg-turbo | aux-format | output-geometry | dimension-unchecked | div-zero | reproduced | `alloc_sarray` |
| CVE-2021-29390 | libjpeg-turbo | core | progressive | sub-underflow | oob-read | reproduced | `decompress_smooth_data` |
| CVE-2021-37972 | libjpeg-turbo | core | unknown | unknown | oob-read | unverified | `` |
| CVE-2021-4214 | libpng | tool | tool-logic | unknown | oob-write | unverified | `` |
| CVE-2021-46822 | libjpeg-turbo | aux-format | pixel-transform | format-buffer-mismatch | oob-write | reproduced | `get_word_rgb_row` |
| CVE-2022-0561 | libtiff | core | header-parse | empty-array-null | null-deref | reproduced | `TIFFFetchStripThing` |
| CVE-2022-0562 | libtiff | core | header-parse | empty-array-null | null-deref | analysis-only | `TIFFReadDirectory` |
| CVE-2022-0865 | libtiff | core | row-decode | stale-state | other | unverified | `` |
| CVE-2022-0891 | libtiff | tool | tool-logic | other | oob-write | analysis-only | `extractImageSection` |
| CVE-2022-0907 | libtiff | tool | tool-logic | return-unchecked | null-deref | unverified | `` |
| CVE-2022-0908 | libtiff | core | header-parse | empty-array-null | null-deref | analysis-only | `TIFFFetchNormalTag` |
| CVE-2022-0909 | libtiff | core | metadata-api | dimension-unchecked | div-zero | unverified | `` |
| CVE-2022-0924 | libtiff | tool | tool-logic | unknown | oob-read | unverified | `` |
| CVE-2022-1056 | libtiff | tool | tool-logic | unknown | oob-read | unverified | `` |
| CVE-2022-1210 | libtiff | tool | tool-logic | unknown | other | unverified | `` |
| CVE-2022-1354 | libtiff | tool | tool-logic | unknown | oob-read | unverified | `TIFFReadRawDataStriped` |
| CVE-2022-1355 | libtiff | tool | tool-logic | unknown | oob-write | unverified | `main` |
| CVE-2022-1622 | libtiff | core | row-decode | stale-state | oob-read | analysis-only | `LZWDecode` |
| CVE-2022-1623 | libtiff | core | row-decode | stale-state | oob-read | unverified | `LZWDecode` |
| CVE-2022-2056 | libtiff | tool | tool-logic | dimension-unchecked | div-zero | unverified | `` |
| CVE-2022-2057 | libtiff | tool | tool-logic | dimension-unchecked | div-zero | unverified | `` |
| CVE-2022-2058 | libtiff | tool | tool-logic | dimension-unchecked | div-zero | unverified | `` |
| CVE-2022-22844 | libtiff | tool | tool-logic | length-unchecked | oob-read | unverified | `` |
| CVE-2022-2519 | libtiff | tool | tool-logic | stale-state | uaf | unverified | `rotateImage` |
| CVE-2022-2520 | libtiff | tool | tool-logic | stale-state | other | unverified | `rotateImage` |
| CVE-2022-2521 | libtiff | tool | tool-logic | stale-state | other | unverified | `TIFFClose` |
| CVE-2022-2867 | libtiff | tool | tool-logic | sub-underflow | oob-write | unverified | `` |
| CVE-2022-2868 | libtiff | tool | tool-logic | unknown | oob-read | unverified | `` |
| CVE-2022-2869 | libtiff | tool | tool-logic | sub-underflow | oob-write | unverified | `extractContigSamples8bits` |
| CVE-2022-2953 | libtiff | tool | tool-logic | unknown | oob-read | unverified | `extractImageSection` |
| CVE-2022-34266 | libtiff | core | unknown | unknown | other | unverified | `` |
| CVE-2022-34526 | libtiff | core | metadata-api | unguarded-combination | oob-write | reproduced | `_TIFFVGetField` |
| CVE-2022-3570 | libtiff | tool | tool-logic | worst-case-underestimate | oob-write | unverified | `` |
| CVE-2022-3597 | libtiff | tool | tool-logic | unguarded-combination | oob-write | unverified | `extractImageSection` |
| CVE-2022-3598 | libtiff | tool | tool-logic | worst-case-underestimate | oob-write | unverified | `extractContigSamplesShifted24bits` |
| CVE-2022-3599 | libtiff | core | metadata-api | related-fields-inconsistent | oob-read | analysis-only | `writeSingleSection` |
| CVE-2022-3626 | libtiff | tool | tool-logic | unguarded-combination | oob-write | unverified | `processCropSelections` |
| CVE-2022-3627 | libtiff | tool | tool-logic | unguarded-combination | oob-write | unverified | `extractImageSection` |
| CVE-2022-3970 | libtiff | core | region-edge | mul-overflow | oob-write | partial | `TIFFReadRGBATileExt` |
| CVE-2022-40090 | libtiff | core | header-parse | other | hang | unverified | `TIFFReadDirectory` |
| CVE-2022-4645 | libtiff | core | metadata-api | related-fields-inconsistent | oob-read | unverified | `` |
| CVE-2022-48281 | libtiff | tool | tool-logic | other | oob-write | unverified | `processCropSelections` |
| CVE-2023-0795 | libtiff | tool | tool-logic | stale-state | oob-read | unverified | `` |
| CVE-2023-0796 | libtiff | tool | tool-logic | stale-state | oob-read | unverified | `` |
| CVE-2023-0797 | libtiff | tool | tool-logic | stale-state | oob-read | unverified | `` |
| CVE-2023-0798 | libtiff | tool | tool-logic | stale-state | oob-read | unverified | `` |
| CVE-2023-0799 | libtiff | tool | tool-logic | stale-state | oob-read | unverified | `` |
| CVE-2023-0800 | libtiff | tool | tool-logic | unguarded-combination | oob-write | unverified | `` |
| CVE-2023-0801 | libtiff | tool | tool-logic | unguarded-combination | oob-write | unverified | `` |
| CVE-2023-0802 | libtiff | tool | tool-logic | unguarded-combination | oob-write | unverified | `` |
| CVE-2023-0803 | libtiff | tool | tool-logic | unguarded-combination | oob-write | unverified | `` |
| CVE-2023-0804 | libtiff | tool | tool-logic | unguarded-combination | oob-write | unverified | `` |
| CVE-2023-1916 | libtiff | tool | tool-logic | unknown | oob-read | unverified | `extractImageSection` |
| CVE-2023-25433 | libtiff | tool | tool-logic | stale-state | oob-write | reproduced | `processCropSelections` |
| CVE-2023-25434 | libtiff | tool | tool-logic | stale-state | oob-read | unverified | `extractContigSamplesBytes` |
| CVE-2023-25435 | libtiff | tool | tool-logic | stale-state | oob-read | unverified | `extractContigSamplesShifted8bits` |
| CVE-2023-26965 | libtiff | tool | tool-logic | stale-state | oob-write | reproduced | `loadImage` |
| CVE-2023-26966 | libtiff | core | encode | lut-range-mismatch | oob-read | unverified | `uv_encode` |
| CVE-2023-2731 | libtiff | core | row-decode | stale-state | null-deref | analysis-only | `LZWDecode` |
| CVE-2023-2804 | libjpeg-turbo | core | pixel-transform | unguarded-combination | oob-read | reproduced | `h2v2_merged_upsample_internal` |
| CVE-2023-2908 | libtiff | core | metadata-api | unknown | null-deref | unverified | `` |
| CVE-2023-30086 | libtiff | tool | tool-logic | unknown | oob-write | unverified | `` |
| CVE-2023-30774 | libtiff | core | metadata-api | related-fields-inconsistent | oob-write | unverified | `` |
| CVE-2023-30775 | libtiff | tool | tool-logic | unknown | oob-write | unverified | `extractContigSamples32bits` |
| CVE-2023-3164 | libtiff | tool | tool-logic | unknown | oob-write | unverified | `extractImageSection` |
| CVE-2023-3316 | libtiff | core | lifecycle-error | return-unchecked | null-deref | unverified | `TIFFClose` |
| CVE-2023-3576 | libtiff | tool | tool-logic | unknown | leak | unverified | `` |
| CVE-2023-3618 | libtiff | core | encode | unknown | other | unverified | `Fax3Encode` |
| CVE-2023-40745 | libtiff | core | unknown | mul-overflow | oob-write | unverified | `` |
| CVE-2023-41175 | libtiff | tool | tool-logic | mul-overflow | oob-write | unverified | `` |
| CVE-2023-52355 | libtiff | core | output-geometry | alloc-no-cap | oom | reproduced | `TIFFRasterScanlineSize64` |
| CVE-2023-52356 | libtiff | core | region-edge | sub-underflow | oob-read | analysis-only | `TIFFReadRGBATileExt` |
| CVE-2023-6228 | libtiff | tool | tool-logic | unknown | oob-write | unverified | `` |
| CVE-2023-6277 | libtiff | core | row-decode | alloc-no-cap | oom | public-poc | `PixarLogSetupDecode` |
| CVE-2024-13978 | libtiff | tool | tool-logic | dimension-unchecked | null-deref | analysis-only | `t2p_read_tiff_init` |
| CVE-2024-7006 | libtiff | core | metadata-api | return-unchecked | null-deref | unverified | `` |
| CVE-2025-28162 | libpng | tool | tool-logic | unknown | leak | unverified | `` |
| CVE-2025-28164 | libpng | core | lifecycle-error | unknown | other | unverified | `png_create_read_struct` |
| CVE-2025-61143 | libtiff | tool | tool-logic | unknown | null-deref | unverified | `` |
| CVE-2025-61144 | libtiff | tool | tool-logic | other | oob-write | analysis-only | `readSeparateStripsIntoBuffer` |
| CVE-2025-61145 | libtiff | tool | tool-logic | unknown | uaf | unverified | `` |
| CVE-2025-64505 | libpng | core | pixel-transform | lut-range-mismatch | oob-read | reproduced | `png_do_quantize` |
| CVE-2025-64506 | libpng | core | encode | format-buffer-mismatch | oob-read | analysis-only | `png_write_image_8bit` |
| CVE-2025-64720 | libpng | core | pixel-transform | unguarded-combination | oob-read | analysis-only | `png_image_read_composite` |
| CVE-2025-65018 | libpng | core | region-edge | format-buffer-mismatch | oob-write | public-poc | `png_combine_row` |
| CVE-2025-66293 | libpng | core | pixel-transform | unguarded-combination | oob-read | reproduced | `png_image_read_composite` |
| CVE-2025-8176 | libtiff | tool | tool-logic | other | uaf | analysis-only | `get_histogram` |
| CVE-2025-8177 | libtiff | tool | tool-logic | unknown | oob-write | unverified | `setrow` |
| CVE-2025-8534 | libtiff | tool | tool-logic | return-unchecked | null-deref | analysis-only | `PS_Lvl2page` |
| CVE-2025-8851 | libtiff | tool | tool-logic | return-unchecked | oob-write | analysis-only | `readSeparateStripsIntoBuffer` |
| CVE-2025-8961 | libtiff | tool | tool-logic | unknown | other | unverified | `main` |
| CVE-2025-9165 | libtiff | tool | tool-logic | error-path-leak | leak | analysis-only | `` |
| CVE-2025-9900 | libtiff | core | full-image | dimension-unchecked | oob-write | analysis-only | `gtTileRGBA, gtStripRGBA` |
| CVE-2026-22695 | libpng | core | full-image | stride-size-confusion | oob-read | reproduced | `png_image_read_direct_scaled` |
| CVE-2026-22801 | libpng | core | encode | narrowing-cast | oob-read | reproduced | `png_write_image_16bit, png_write_image_8bit` |
| CVE-2026-25646 | libpng | core | pixel-transform | index-semantics-mismatch | oob-read | reproduced | `png_set_quantize` |
| CVE-2026-33416 | libpng | core | metadata-api | dangling-alias | uaf | reproduced | `png_init_palette_transformations, png_do_expand_palette` |
| CVE-2026-33636 | libpng | core | pixel-transform | chunk-tail-overrun | oob-write | analysis-only | `png_do_expand_palette_rgba8_neon, png_do_expand_palette_rgb8_neon` |
| CVE-2026-34757 | libpng | core | metadata-api | dangling-alias | uaf | reproduced | `png_set_PLTE, png_set_tRNS, png_set_hIST` |
| CVE-2026-40930 | libpng | core | progressive | parser-desync | other | reproduced | `png_push_read_chunk` |
| CVE-2026-46675 | libpng | core | row-decode | stale-state | uaf | reproduced | `png_zlib_inflate (png_read_IDAT_data 경유)` |
| CVE-2026-4775 | libtiff | core | pixel-transform | mul-overflow | oob-write | unverified | `putcontig8bitYCbCr44tile` |
| CVE-2026-75466 | libjpeg-turbo | aux-format | output-geometry | unguarded-combination | div-zero | unverified | `alloc_sarray` |
