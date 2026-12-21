# Unit 368 — Full-tile batch SCL QA, 단일 mosaic 최종화, 다음 규모 산정

## 결과

최대 6개 Sentinel-2 L2A SCL full tile batch가 끝난 뒤 사용하는 fail-closed 평가기를 추가했다. 각 acquisition report의 SCL histogram을 다시 합산해 `CLEAR`, `CLOUD`, `SHADOW`, `NODATA`를 독립적으로 검산하고, 모든 report가 완료된 경우에만 36셀 observed/cause mosaic를 **한 번** 재생성할 수 있다. 생성된 72개 GeoTIFF는 기존 독립 validator로 pin, 동일 격자, EPSG:6933, 값 domain, 경계 밖 0, 모든 gap 원인 분류를 재검사한다.

이 평가는 원격 수집, 원장 변경, 학습, 모델 승격, 배포를 수행하지 않는다. 다음 batch 크기도 실행 승인이 아니라 실제 관측 증가량과 Range 본문 바이트를 이용한 권고값이다.

## 구현

- `backend/app/ml/full_tile_batch_evaluator.py`
  - `validate_completed_reports()`는 1~6개 pinned full-tile report만 허용한다.
  - 완료 상태, Sentinel-2 L2A, 20m, 최대 8192 side, 실제 Range 계측, 예약·정산, 학습/배포 0을 확인한다.
  - SCL class는 clear `{4,5,6,7,11}`, cloud `{8,9,10}`, shadow `{2,3}`, nodata `{0,1}`로 다시 합산한다.
  - histogram 총합과 raster shape, 보고된 pixel count·clear fraction·quality status가 다르면 차단한다.
  - 같은 province-year, scene, asset path 중복을 차단한다.
  - `rebuild_once_and_evaluate_full_tile_batch()`는 report 전수 검증 후 builder를 정확히 한 번 호출하고 final manifest를 SHA로 고정한다.
  - `evaluate_completed_full_tile_batch()`는 시작/최종 manifest의 36셀 분모 불변, source asset 증가, observed 비감소, 실행 건수 일치를 확인한 뒤 기존 독립 validator를 호출한다.
  - 다음 규모는 95% 운영 권고 목표까지 남은 픽셀과 실제 batch 평균 gain으로 계산하되 최대 6건, 단일 주 표본이면 최대 3건으로 제한한다.
- `scripts/evaluate_full_tile_batch.py`
  - 시작/최종 manifest와 각 report의 path/SHA를 모두 명시하는 read-only 평가 CLI다.
- `tests/test_full_tile_batch_evaluator.py`
  - 정상 평가, NoData-cloud 혼합 거부, 중복 셀 거부, 단일 rebuild, 미완료 report의 rebuild 전 차단을 검증한다.

## 상태와 승인 경계

| 항목 | 상태 |
|---|---|
| 신규 evaluator 코드 | `IMPLEMENTED_UNVERIFIED`에서 집중·관련 회귀 통과 후 `TESTED_SYNTHETIC` |
| Unit366–367 기존 실제 report 3건 재검산 | `VERIFIED_REAL` 입력의 read-only QA PASS |
| 신규 최대 6건 실제 수집 | 아직 실행 전, 별도 orchestrator·preflight 결과 필요 |
| 신규 batch final mosaic | 아직 생성 전 |
| BIG 경계 | `PROVISIONAL_BIG_BASELINE_BOUNDARY_APPROVAL_PENDING` |
| 95% | 운영 권고 목표, 공식 인수기준 아님 |
| 학습·승격·배포 | 모두 `BLOCKED_REQUIRES_HUMAN_APPROVAL` |

기존 Unit366–367 report 3건을 신규 report validator로 읽기 전용 재검사한 결과 Range 본문 합계 8,717,673B와 다음 SCL 분류가 일치했다.

| 셀 | clear | cloud | shadow | nodata |
|---|---:|---:|---:|---:|
| East Java 2021 | 21,859,156 | 1,298,174 | 997,162 | 5,985,608 |
| East Java 2023 | 30,015,525 | 32,988 | 91,587 | 0 |
| East Java 2024 | 23,229,944 | 567,841 | 284,728 | 6,057,587 |

NoData는 cloud에 합산되지 않는다. 위 재검사는 신규 수집이나 신규 mosaic 갱신이 아니다.

## 시험

```text
PYTHONPATH=backend python -m pytest -q \
  tests/test_full_tile_batch_evaluator.py \
  tests/test_province_year_full_tile_collector.py \
  tests/test_province_year_evidence_builder.py

13 passed, 78 warnings, 23.25s
```

신규 집중시험만 실행한 결과는 `5 passed, 5.01s`다. warnings는 기존 rasterio transform의 PendingDeprecationWarning이다.

## 사용법

```powershell
python scripts/evaluate_full_tile_batch.py `
  --starting-manifest <start-manifest.json> `
  --starting-sha256 <sha256> `
  --final-manifest <final-manifest.json> `
  --final-sha256 <sha256> `
  --report <item-1-report.json> --report-sha256 <sha256> `
  --report <item-2-report.json> --report-sha256 <sha256> `
  --output <batch-evaluation.json>
```

report path와 SHA 개수는 같아야 한다. 성공 결과도 자동 수집·학습·배포 권한을 만들지 않는다.

## UI·서비스 영향

신규 코드는 내부 evaluator와 CLI이며 기존 HTTP API schema나 UI 상태 계약을 변경하지 않는다. 따라서 이번 담당 범위에는 프론트 변경이 없다. Root가 MLOps 서비스에 projection을 연결할 경우 API 계약시험, 프론트 표시, 실제 브라우저 검증을 별도로 수행해야 한다.

## 인계

orchestrator는 각 item 뒤에 mosaic를 반복 생성하지 말고, 최대 6건의 수집 loop가 정상 종료된 뒤 `rebuild_once_and_evaluate_full_tile_batch()`를 한 번 호출해야 한다. 첫 실패나 HTTP 429로 부분 종료된 경우에는 성공 report 수, 원장 정산 상태와 정책에 맞는 별도 partial-finalization 결정 없이 이 완료 평가기를 호출하지 않는다.
