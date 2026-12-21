# Unit 368 — 타 주 우선 SCL full-tile 6건 후보 계획기

## 목적

Unit366–367의 실제 full-tile 3건은 모두 East Java였다. 다음 batch가 같은 지역에 편중되지 않도록 최신 36셀 mosaic와 로컬 Sentinel-2 SCL/STAC 자산을 고정하고, 실행하지 않는 최대 6건 계획을 결정적으로 생성한다.

`PREFLIGHT_READY`는 후보별 로컬 source pin이 완전하다는 뜻이다. 예산·디스크·lock·rate-limit 실행 preflight 통과나 다운로드 승인이 아니다. 재학습·승격·배포 승인도 부여하지 않는다.

## 구현

- `backend/app/ml/full_tile_batch_planner.py`
  - mosaic manifest, full-tile 완료 이력, BIG 임시 경계의 path/SHA를 실제 파일과 대조한다.
  - 36셀과 source asset 목록이 없으면 fail-closed한다.
  - 로컬 `raw-SCL.tif` SHA와 `stac-item.json` SHA·scene ID·HTTPS SCL asset을 검증한다.
  - 이전 full-tile scene 또는 같은 province/year/MGRS tile을 제외한다.
  - 다른 5개 주를 먼저 한 건씩 선택하고, 남는 한 건도 비 East Java 고공백 셀에서 선택한다.
  - 한 주 최대 2건, 한 타일 64MiB, 전체 최대 384MiB, 첫 실패/HTTP 429 중지 정책을 고정한다.
  - 후보별 immutable source-pin 보고서와 그 SHA를 `batch-plan.json`에 기록한다.
- `scripts/plan_provisional_full_tile_batch.py`
  - 입력 manifest와 완료 이력의 SHA를 명시해야 하는 one-shot CLI다.
  - `PREFLIGHT_READY`는 exit 0, pin은 생성됐지만 6건 조건을 충족하지 못한 `PLANNED`는 exit 3, 입력 위반은 exit 2다.
- `tests/test_full_tile_batch_planner.py`
  - 타 주 우선 6건 선택, 384MiB 상한, 승인 false, source report SHA를 검증한다.
  - 자산 유실 시 `PLANNED`, 완료 scene 제외, mosaic pin drift 사전 차단을 검증한다.

## 실제 계획 결과

증거: `evidence/integration/unit368-full-tile-batch-plan-20261027/`

입력은 최종 Unit367 mosaic SHA `8285cffc8e151ee6bc79abde1ab50ad1eeebedb3aac6977f0bbfb0cdef789a11`, full-tile 이력 SHA `37086cced3188707dc577b3b407ba817b62f118bc88ceea9736b8769466e1cbb`, BIG 임시 경계 SHA `233c034c0b6a777799b14ab5451afedc3ece9abbe836b28e59292a18f4c2a423`다.

| 순번 | province-year | scene/MGRS | gap | cloud metadata |
|---:|---|---|---:|---:|
|1|South Sulawesi 2025|`S2C...T50MQU...061918` / `50MQU`|45,056|0.342514%|
|2|West Java 2023|`S2A...T49MBN...173422` / `49MBN`|36,897|0.227620%|
|3|Southeast Sulawesi 2023|`S2B...T51MUQ...071257` / `51MUQ`|35,248|0.247843%|
|4|Gorontalo 2023|`S2B...T51NWA...072926` / `51NWA`|11,793|4.094319%|
|5|Banten 2023|`S2A...T48MXT...095925` / `48MXT`|9,159|1.607639%|
|6|South Sulawesi 2021|`S2A...T50MQU...220351` / `50MQU`|45,051|0.201608%|

결과는 6건, 5개 비 East Java 주, source asset 127개 감사, 기존 full-tile 중복 8개 제외, blockers 0의 `PREFLIGHT_READY`다. 실행 계수는 remote download 0, ledger write 0, collector 0, training 0, deployment 0이다.

## 사용법

```powershell
python scripts/plan_provisional_full_tile_batch.py `
  --mosaic <manifest.json> --mosaic-sha256 <sha256> `
  --full-tile-history <summary.json> --full-tile-history-sha256 <sha256> `
  --output-dir <empty-output-directory>
```

출력 디렉터리는 비어 있어야 한다. 같은 출력에 덮어쓰지 않으며, 새 계획은 새 evidence 디렉터리에 생성한다.

## 검증과 상태

- 집중시험: 4 PASS / 66.12초 — `TESTED_SYNTHETIC`
- 실제 127개 로컬 source manifest 감사와 6개 source pin 생성: `VERIFIED_REAL_LOCAL_ARTIFACTS`
- 원격 다운로드·예산 예약·원장 write: 0 — `PLANNED`
- BIG 경계: `PROVISIONAL_BIG_BASELINE`, 관할기관·통계 승인 대기
- 자동 training/deployment: false — 사람 승인형 유지
- UI/API 계약 변경: 없음. 내부 계획 CLI이므로 이번 파일 자체는 서비스 UI 변경을 요구하지 않는다.

다음 실행기는 이 `batch-plan.json`과 후보별 source report SHA를 다시 검증하고, 384MiB·disk·pending·collector·lock·rate-limit preflight를 모두 통과한 경우에만 별도 사용자 batch 승인과 함께 실행해야 한다.

