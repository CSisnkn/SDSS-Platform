# Unit 369 — One Map 경계·RTRW와 KLHK 연차 토지피복 커넥터

- 검증 시각: 2026-11-24 18:11 KST
- 구현 상태: `IMPLEMENTED_UNVERIFIED` (코드·모의시험 완료)
- One Map 실서비스: `VERIFIED_REAL`
- KLHK 실서비스: `BLOCKED_SOURCE_ENDPOINT_UNREACHABLE`
- UI/API 변경: 없음. 내부 source connector·CLI이며 서버를 시작하지 않았다.

## 1. 목적과 자료 역할

One Map과 KLHK를 하나의 토지피복 소스로 혼합하지 않고 다음 세 계약으로 분리했다.

| 기관/소스 | 역할 | 현재 인정 범위 |
|---|---|---|
| BIG One Map `BATAS_WILAYAH/MapServer/12` | 6개 주 행정경계 후보 | 메타데이터·query 실증, 법적 현행성·통계 사용 승인 대기 |
| BIG/One Map `PERENCANAAN_RUANG/MapServer/14` | 주 단위 공간계획 RTRWP | 메타데이터·count query 실증, 고시 현행성 별도 검토 |
| KLHK `Penutupan_Lahan_<year>` | 연도별 23개 토지피복 기관 참조 | URL 후보·계약 구현, 현 실행망에서 endpoint 미응답 |

KLHK 연차 자료는 기관 참조이지 자동으로 독립 ground truth가 되지 않는다. One Map의 공개 `Peta Penutup Lahan`는 스키마·용도가 다르며 KLHK 23개 클래스 연차 자료의 fallback으로 사용하지 않는다. WorldCover 2021도 다른 연도의 정답으로 사용하지 않는다.

## 2. 구현

- `backend/app/data/official_spatial_connectors.py`
  - source registry와 역할·대체금지 invariant
  - HTTPS/host pin, timeout, 응답 크기, page/feature 상한, 원자 해시가 있는 JSON transport
  - `OneMapBoundaryConnector`, `OneMapRtrwConnector`
  - `KlhkAnnualLandCoverConnector` 2021~2024 발견 계약
  - 빈 출력 디렉터리에만 metadata·GeoJSON page·manifest를 atomic write
- `scripts/official_spatial_sources.py`
  - `registry`: 네트워크 없이 소스 계약 출력
  - `discover`: `--execute`를 줄 때만 메타데이터 조회
  - `download-onemap`: 6개 주 중 하나의 경계 또는 RTRW 원자 GeoJSON page 스냅샷
  - `download-klhk`: 사람이 확인한 연도·KLHK layer URL·23개 클래스 필드·AOI envelope를 모두 준 경우에만 원자 GeoJSON page 스냅샷
- `tests/test_official_spatial_connectors.py`
  - 역할 분리, 페이징, 해시, 연도별 discovery, OID 필드, host pin, KLHK fail-closed 검증

KLHK 실제 다운로드는 discovery가 반환한 KLHK `MapServer/<layer_id>`와 해당 연도의 23개 분류 필드를 사람이 확인한 뒤, AOI envelope를 명시해 실행하는 구조다. 현 버전은 REST GeoJSON page만 원자 보존하며 Shapefile package export는 구현·검증하지 않았다.

## 3. 실제 검증 결과

| 검증 | 결과 | 상태 |
|---|---|---|
| BIG 주 경계 layer 12 metadata | Feature Layer, polygon, `JSON, geoJSON`, SHA-256 `cc778199...fa85ab` | `VERIFIED_REAL` |
| Banten 경계 snapshot | GeoJSON 8 feature, 1 page | `VERIFIED_REAL`, 권위 승인 대기 |
| One Map RTRWP layer 14 metadata | `RTRWP`, polygon, `JSON, geoJSON`, SHA-256 `afbc9d7f...b2dbef5` | `VERIFIED_REAL` |
| Banten RTRWP count query | 2,410 feature, SHA-256 `9fe48820...e979f4` | `VERIFIED_REAL`, 고시 현행성 미검증 |
| KLHK 2021 SIGAP MapServer | DNS/연결 실패 `SOURCE_REQUEST_FAILED:URLError` | `BLOCKED` |
| 모의 계약시험 | 7 passed | `TESTED_SYNTHETIC` |

KLHK 2021·2022 MapServer와 2023·2024 web map item URL은 발견 후보로 고정했으나, 2026-11-24 검증 시각의 현 실행망에서 `geoportal.menlhk.go.id`과 `spatial.phl.menlhk.go.id`이 응답하지 않았다. ArcGIS Query가 GeoJSON을 지원할 수 있다는 제품 기능과 해당 KLHK layer의 익명 권한·Data capability·다운로드 허용은 별개다. 따라서 현재 근거로는 “Shapefile/GeoJSON을 무료·익명으로 바로 내려받기 검증 완료”라고 판정하지 않는다.

## 4. 재현 명령

```powershell
python scripts/official_spatial_sources.py registry
python scripts/official_spatial_sources.py discover --source onemap-boundary --execute
python scripts/official_spatial_sources.py discover --source onemap-rtrw --execute
python scripts/official_spatial_sources.py discover --source klhk --year 2021 --execute
python scripts/official_spatial_sources.py download-klhk --year 2021 --layer-url <KLHK_MAPSERVER_LAYER_URL> --class-field <NATIVE_CLASS_FIELD> --envelope <XMIN> <YMIN> <XMAX> <YMAX> --output-dir <EMPTY_DIR>
# 위 명령은 plan-only이며, 원격 취득은 확인 후 --execute를 추가한다.
python -m pytest tests/test_official_spatial_connectors.py -q
```

## 5. 다음 Gate

1. KLHK 포털이 접속되는 현지/허용 네트워크에서 layer metadata, 익명 query, token 필요 여부를 다시 검증한다.
2. 연도별 23개 클래스 코드·필드·CRS·갱신일·라이선스·처리방법을 고정한다.
3. 관할 기관이 제공한 원본 Shapefile이 필요하면 REST query 재포장과 구분해 원본 취득 증빙을 받는다.
4. 6개 주×연도 스냅샷은 출처·버전·취득시각·SHA-256을 manifest에 고정한 뒤 약한 참조 일치도 파이프라인에만 연결한다.
5. 독립 현장/전문가 라벨이 없으면 OA/F1/mIoU를 실제 독립 정확도로 보고하지 않는다.
