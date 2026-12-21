# Unit 368 — 최대 6건 Sentinel-2 SCL full-tile batch 오케스트레이션

## 목적

Unit 366–367의 단일 full-tile 수집기를 최대 6건의 제한 batch로 확장한다. 수집·SCL QA·모자이크 갱신은 자동화할 수 있지만 재학습, 모델 승격, 배포는 계속 사람 승인형으로 유지한다.

이 단위는 코드와 합성 회귀시험까지 완료했다. 실제 원격 6건 수집은 실행하지 않았으므로 상태는 `IMPLEMENTED_UNVERIFIED_LIVE_BATCH`다.

## 안전 계약

- 한 batch는 1~6개 타일만 허용한다.
- 타일당 예약은 64MiB, 전체 정책 상한은 384MiB다.
- 서로 다른 scene과 province-year만 허용한다.
- 각 후보는 기존 window 수집 보고서의 경로와 SHA-256을 고정한다.
- 기존 `full-tile-asset.json`에 같은 scene이 있으면 preflight에서 차단한다.
- 전역 원장 잔액, HTTP 429 회로, 디스크 여유, execution lock을 기존 preflight로 검사한다.
- 실행은 반드시 순차적이며 첫 실패 또는 HTTP 429 회로 open에서 중지한다.
- 실패한 item은 예약 64MiB를 보수적으로 전액 정산하며 자동 환불·자동 재시도하지 않는다.
- batch 수집 단계는 각 타일의 SCL QA까지만 수행하고 모자이크는 0회다. 완료 산출물의 `next_gate`는 `RUN_BATCH_QA_AND_ONE_MOSAIC_REBUILD`다.
- automatic training, promotion, deployment는 모두 false여야 한다.

## 코드

- `backend/app/ml/province_year_full_tile_batch_orchestrator.py`
  - batch decision 고정 검증
  - source report/STAC/asset pin 검증
  - 기존 full-tile scene 중복 검사
  - 예산·디스크·rate-limit·execution lock preflight
  - 최대 6건 순차 수집, SCL QA, 원장 정산
  - 첫 실패·HTTP 429 중지와 승인 경계 보존
- `scripts/run_provisional_full_tile_batch.py`
  - 기본은 읽기 전용 preflight다.
  - 실제 실행은 명시적인 `--execute`와 비어 있는 `--evidence-dir`이 함께 있어야 한다.
- `tests/test_province_year_full_tile_batch_orchestrator.py`
  - 정책 확대·병렬화 거부
  - 중복 scene/cell 거부
  - 첫 실패와 HTTP 429 회로에서 후속 item 미호출
  - 이미 수집한 full-tile scene preflight 차단

## Decision 필수 항목

`province-year-full-tile-batch-decision/1.0` 문서는 다음을 고정한다.

- `authorized_by=USER_EXPLICIT_INSTRUCTION`
- `decision=RUN_BOUNDED_FULL_TILE_COLLECTION_BATCH`
- boundary 및 starting mosaic SHA-256
- 정확한 최대 6건/64MiB/384MiB/순차/첫 실패·429 중지/모자이크 1회 정책
- collection batch, SCL QA, mosaic update만 true인 승인 경계
- 순번, province, year, scene ID, batch key, source report path/SHA

## 실행 방법

실행 전 점검은 `--execute` 없이 호출한다.

```powershell
python scripts/run_provisional_full_tile_batch.py `
  --boundary <boundary.geojson> --boundary-sha256 <sha256> `
  --starting-mosaic <manifest.json> --starting-mosaic-sha256 <sha256> `
  --batch-decision <batch-decision.json> --batch-decision-sha256 <sha256> `
  --source-root <sentinel-source-root>
```

동일 명령에 `--execute --evidence-dir <empty-directory>`를 추가할 때만 원격 수집과 원장 쓰기가 발생한다. 실제 batch 실행 전에는 후보 selector가 생성한 6개 pin을 Root가 통합 검증해야 한다.

## 검증

- 집중+관련 회귀: 33 PASS, 1 warning, 11 subtests PASS, 5.51초
- 실제 원격 다운로드: 0
- 운영 원장 write: 0
- 실제 mosaic rebuild: 0
- training / promotion / deployment: 0 / 0 / 0

따라서 회귀 결과는 `TESTED_SYNTHETIC`, 새 오케스트레이터는 `IMPLEMENTED_UNVERIFIED_LIVE_BATCH`다. Unit 366–367의 실제 3건 결과를 새 6건 실행 성공으로 확대 해석하지 않는다.

## 후속 인계

1. 후보 selector 결과를 이 decision schema로 고정한다.
2. 읽기 전용 preflight를 실행하고 PASS evidence를 보존한다.
3. Root가 실제 `--execute`를 시작한다.
4. collection completion에서 완료된 item만 독립 QA한다.
5. batch 종료 후 모자이크를 정확히 한 번 재생성하고 독립 validator를 실행한다.
6. observed 증가량과 실제 charge로 다음 batch 규모를 결정한다.

API/UI 계약은 이 단위에서 변경하지 않았다. 서비스 화면에 preflight와 batch 상태를 노출하려면 Root가 별도 API 상태 계약과 프론트 연결, 실제 브라우저 검증을 완료해야 한다.
