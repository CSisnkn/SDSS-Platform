# 369 — One Map 경계·RTRW와 KLHK 연차 토지피복 커넥터

- updated_at: 2026-11-24 18:20 KST
- source_commit: `WORKTREE_UNCOMMITTED_UNIT369` — 이 이해자료는 `docs/understanding/`만 수정했다.
- evidence_paths: [구현 해설](../implementation/369_official_onemap_klhk_connectors.md), [커넥터](../../backend/app/data/official_spatial_connectors.py), [CLI](../../scripts/official_spatial_sources.py), [계약시험](../../tests/test_official_spatial_connectors.py)
- confidence: 코드·시험·Root 실서비스 실행 결과를 대조했다. KLHK 실제 layer 메타데이터와 다운로드 권한은 endpoint 미응답으로 확인하지 못했다.
- status: One Map metadata·query는 **VERIFIED_REAL**, 7개 계약시험은 **TESTED_SYNTHETIC**, KLHK discovery/download 코드는 **IMPLEMENTED_UNVERIFIED**, KLHK 2021 실접속은 **BLOCKED**이다.

## 1. 쉬운 설명

**한 문장 요약:** 행정경계·용도지역·연차 토지피복을 한 지도로 뭉뚱그려 받지 않고, 출처와 역할이 다른 세 개의 공식 자료 통로로 분리했다.

건물 설계에 비유하면 One Map 주 경계는 “대지 경계선”, RTRW(Rencana Tata Ruang Wilayah, 권역 공간계획)는 “법정 용도 계획도”, KLHK 연차 토지피복은 “해당 연도 현장을 판독한 기관 지도”에 가깝다. 세 자료는 서로 대체할 수 없다.

One Map은 실제 서비스가 응답했다. Banten 경계 8건과 RTRWP 2,410건 수를 직접 확인했다. 다만 이 숫자는 법적 현행성·통계 사용 승인을 의미하지 않는다.

KLHK 2021·2022 MapServer와 2023·2024 web map 후보를 고정했지만, 2026-11-24 실행망에서 KLHK host가 응답하지 않았다. 따라서 “무료 Shapefile/GeoJSON 다운로드 가능”은 아직 **미확인**이며, One Map의 다른 토지피복 layer로 대체하지 않았다.

## 2. 이론적 배경과 역할 분리

| 소스 | 질문 | 인정 범위 |
|---|---|---|
| BIG One Map 주 경계 | “주 범위가 어디인가?” | 경계 후보; 권위·통계 승인 대기 |
| One Map RTRWP | “어떤 공간이 어떤 용도로 계획되었나?” | 공간계획 참조; 고시 현행성 재검토 필요 |
| KLHK 연차 Penutupan Lahan | “해당 연도의 토지피복은 무엇인가?” | 23개 클래스 기관 참조; 독립 ground truth 아님 |

공간계획은 “어떻게 사용하도록 정했는지”, 토지피복은 “실제로 무엇이 덮여 있는지”를 다룬다. 둘의 차이를 자동으로 불법·오류로 확정할 수는 없다.

KLHK 지도가 국가기관 자료라도 현 프로젝트 모델과 독립적으로 수집한 현장 정답은 아니다. 일치도는 “기관 참조와 얼마나 같은가”를 보여 줄 뿐 실제 독립 정확도를 보장하지 않는다. WorldCover 2021을 2020·2022~2025의 정답으로 사용하지 않는 이유도 같다.

## 3. 코드와 데이터 동작

```mermaid
flowchart LR
  C[official_spatial_sources.py] --> R[source_registry]
  C --> B[OneMapBoundaryConnector]
  C --> T[OneMapRtrwConnector]
  C --> K[KlhkAnnualLandCoverConnector]
  B --> M1[BIG MapServer/12]
  T --> M2[One Map MapServer/14]
  K --> D{KLHK discovery}
  D -->|2021-2022| MS[KLHK MapServer]
  D -->|2023-2024| WM[KLHK Web Map Item]
  M1 --> S[metadata + GeoJSON pages + SHA manifest]
  M2 --> S
  MS -->|endpoint 정상 후| S
  WM -->|layer URL 확인 후| S
  S --> G[권위·라이선스·과학 게이트]
```

- `source_registry()`: 경계·RTRW·KLHK를 다른 role로 등록하고, KLHK←One Map 대체 금지·WorldCover 타 연도 대체 금지를 기록한다.
- `UrllibJsonTransport.fetch()`: HTTPS·host allowlist, redirect host, timeout, 응답 크기, ArcGIS error, JSON 형식을 검사한다.
- `ArcGisLayerConnector._download_query()`: OID 필드를 찾고 페이징·feature 상한·빈 출력 디렉터리를 검사한 뒤 원자 GeoJSON page와 SHA-256 manifest를 쓴다.
- `KlhkAnnualLandCoverConnector.discover_year_safe()`: KLHK가 안 열리면 fallback으로 넘어가지 않고 `BLOCKED_SOURCE_ENDPOINT_UNREACHABLE`을 반환한다.
- `download_by_envelope()`: KLHK host·MapServer layer·클래스 필드·WGS84 AOI envelope가 명시된 경우에만 GeoJSON 스냅샷을 준비한다.

입력은 source ID 또는 KLHK year·layer URL·class field·WGS84 envelope다. 처리는 metadata → field/OID → `outSR=4326` paged query → page hash 순서다. 출력은 `metadata.json`, `pages/page-*.geojson`, `manifest.json`이다. 후속에서 버전·취득시각·라이선스·법적 현행성·23개 클래스 코드를 검증해야 한다.

## 4. 시험 증거

| 근거 | 결과 | 상태 |
|---|---:|---|
| One Map 경계 layer 12 metadata | Feature Layer, polygon, JSON/GeoJSON | `VERIFIED_REAL` |
| Banten 경계 query | 8 feature, 1 page | `VERIFIED_REAL` / 권위 승인 대기 |
| One Map RTRWP layer 14 | metadata 확인, Banten count 2,410 | `VERIFIED_REAL` / 고시 현행성 미검증 |
| 신규 계약시험 | 7 PASS | `TESTED_SYNTHETIC` |
| 관련 통합 회귀 | 26 PASS, 96 warnings | `TESTED_SYNTHETIC` |
| KLHK 2021 SIGAP | `SOURCE_REQUEST_FAILED:URLError` | `BLOCKED` |

26 PASS에 7개 신규 시험이 포함되므로 합산하지 않는다. 시험 통과는 페이징·해시·fail-closed 규칙의 코드 검증이지 KLHK 자료 취득, 정확도, 법적 허용을 증명하지 않는다.

## 5. 한계와 향후

- KLHK 익명/무료 다운로드, Shapefile export, 23개 클래스 스키마를 실서비스에서 확정할 수 없다.
- One Map/RTRW를 현행 법정경계·고시로 자동 승인할 수 없다.
- KLHK 일치도를 OA/F1/mIoU 같은 독립 정확도로 보고할 수 없다.
- UI/API 표시, 자동 예약, Sentinel-2 수집, 학습·승격·배포를 시작하지 않았다.

다음은 KLHK가 접속되는 현지/허용 망에서 token·익명 query·Data capability를 확인하고, layer ID·class field/code 23개·CRS·갱신일·라이선스를 고정해야 한다. 원본 Shapefile은 REST GeoJSON 재포장과 구분해야 한다.

## 6. 발표 대본

### 1분

“이번에는 One Map과 KLHK를 한 자료로 섞지 않고, 경계·공간계획·연차 토지피복의 역할을 나눈 커넥터를 만들었습니다. One Map은 실서비스에서 Banten 경계 8건과 RTRWP 2,410건을 확인했습니다. KLHK는 2021~2024 후보 URL과 안전한 수집 계약은 구현했지만 현 네트워크에서 endpoint가 안 열려 실제 무료 Shapefile/GeoJSON 다운로드는 미확인입니다. 따라서 다른 지도로 대체하지 않고 차단 상태로 보존했습니다.”

### 5분 핵심 순서

1. 문제: 경계·계획·피복을 혼동하면 출처·의미·연도가 왜곡된다.
2. 해결: 세 source role과 fallback 금지 invariant를 registry에 고정했다.
3. 안전: host pin, 크기·page·feature 상한, atomic write, SHA manifest, `--execute`를 적용했다.
4. 증거: One Map은 실 metadata/query, 계약은 7 PASS·관련 26 PASS다.
5. 한계: KLHK endpoint가 BLOCKED이며 Shapefile/GeoJSON 권한·23개 클래스·라이선스는 미확인이다.
6. 다음: 현지/허용 망에서 KLHK를 재검증하고, 기관 참조 일치도와 독립 정확도를 분리한다.

발표 슬라이드는 `세 지도, 세 역할` → `Fail-closed 커넥터` → `One Map 실증·KLHK 차단` → `약한 참조 ≠ 독립 정확도` → `KLHK 재검증 Gate` 순서다.

## 7. Q&A

**Q1. KLHK 자료를 지금 바로 받을 수 있나?**  
현 실행망에서는 아니다. 코드는 구현됐지만 endpoint가 `URLError`로 차단됐다.

**Q2. 포털 소개처럼 Shapefile과 GeoJSON이 무료인가?**  
현 근거만으로는 확정할 수 없다. ArcGIS REST의 GeoJSON 기능, 해당 layer의 Data capability, 익명 권한, 원본 Shapefile export는 서로 다른 확인 항목이다.

**Q3. KLHK가 불가하면 One Map 토지피복을 쓰면 되지 않나?**  
안 된다. 스키마·연도·용도가 다르며 커넥터도 fallback을 명시적으로 금지한다.

**Q4. One Map 2,410건은 Banten 용도지역이 공식 확정됐다는 뜻인가?**  
아니다. 서비스가 반환한 feature 수다. 현행 고시·기준일·중복·통계 사용 승인을 별도로 확인해야 한다.

**Q5. KLHK가 공식이면 독립 정확도로 쓸 수 있나?**  
기관 참조와 독립 현장 정답은 다르다. KLHK 일치도는 약한 참조 지표로 보고하고 OA/F1/mIoU는 별도 독립 라벨로 계산해야 한다.

**Q6. 이번에 UI와 자동 수집기도 바뀌었나?**  
아니다. 내부 커넥터·CLI와 문서만 변경했고 API/UI 계약, 서버, Sentinel-2 수집, 학습·승격·배포는 변경·시작하지 않았다.

확정할 수 없는 질문에는 “현재 확인된 실서비스 근거로는 확정할 수 없습니다. 필요한 네트워크·권한·메타데이터를 확인한 뒤 갱신하겠습니다”라고 답한다.
