# Unit 368 — 타 주 Sentinel-2 SCL full-tile 자동화와 MLOps 서비스 통합

## 결과

고공백 province-year 후보 선정부터 pin, 안전 preflight, 최대 6건 순차 수집, SCL QA, batch 종료 후 한 번의 36셀 observed/cause mosaic 재생성, 독립 validator, 다음 batch 규모 결정까지 연결했다. 재학습·승격·배포는 자동 실행하지 않았다.

실제 대상은 South Sulawesi 2025/2021, West Java 2023, Southeast Sulawesi 2023, Gorontalo 2023, Banten 2023이다. East Java는 이전 표본 편중을 줄이기 위해 제외했다.

## 안전 계약

- 최대 6타일, 타일당 64MiB, 총 예약 상한 384MiB
- scene·province-year·batch key 중복 금지
- source raster, STAC item, source-pin, boundary, 시작 mosaic SHA 고정
- 예산·디스크·기존 pending·active collector·execution lock·rate circuit 검사
- 순차 실행, 첫 실패 또는 HTTP 429에서 중지
- SCL QA 후 batch 전체가 완료된 경우에만 mosaic 한 번 재생성
- automatic training, promotion, deployment는 항상 false

## 실제 실행 결과

| 항목 | 결과 |
|---|---:|
|수집|6/6 실제 Sentinel-2 SCL full tile|
|대상 주|5개 주|
|SCL QA|6/6 `OBSERVATION_ELIGIBLE`|
|Range 본문|5,608,684B|
|원장 charge|5,609,086B|
|observed|37,703 → 52,147 (+14,444)|
|관측률|3.355619% → 4.641155%|
|잔여 gap|1,071,431|
|고유 SCL 자산|133|
|최종 manifest SHA|`e3194e0ea78f1e4a6618c061fb1f5349214fb1d3fb4939d3f00117eb4d81f8de`|
|원장 잔액|1,698,396,281B|
|원장 SHA|`34b4cf81b218db27d7a5b2bdea9ff9e518063143db1f570976da7d002df21c8b`|

독립 validator는 36셀·72 GeoTIFF, 고정 pin, 동일 격자, EPSG:6933, 값 domain, 경계 밖 0, 모든 gap 원인 분류를 통과했다. NoData는 cloud로 합치지 않았다.

## 통합 교정 이력

세 병렬 결과의 최초 접점에는 두 계약 차이가 있었다. planner의 source-pin 스키마를 orchestrator가 기존 window report로만 해석했고, evaluator는 batch report 대신 pilot report 스키마만 허용했다. Root가 별도 사용자 승인 decision artifact와 두 스키마의 엄격한 검증 경로를 추가하고 실제 preflight를 통과시켰다.

첫 mosaic 재생성 시도는 evaluator가 기존 builder에 허용되지 않은 추가 execution metadata 필드를 전달해 fail-closed로 중지됐다. 원본·원장에는 영향이 없고 부분 출력은 `final-mosaics-partial-contract-mismatch/`에 보존했다. 필드 계약을 교정한 뒤 정상 output directory에서 한 번 재생성해 최종 validator를 통과했다.

## MLOps API·UI

`/v1/mlops/summary` schema 2.2에 `collection_automation`을 추가했다. 화면은 다음을 실제 API에서 표시한다.

- `VERIFIED_REAL`, 6타일·5개 주
- observed 52,147, 4.641155%, 증가 14,444, gap 1,071,431
- 다음 제한 batch 권고 최대 6건
- `ON_DEMAND_IMPLEMENTED_NOT_SCHEDULED`
- retraining/deployment `HUMAN_APPROVAL_REQUIRED`
- 학습 파이프라인 수집 단계 `6타일 검증 완료`, complete 사유 `VERIFIED_EVIDENCE`

수집 실행 단계는 complete로 표시하지만, BIG 경계 승인과 immutable dataset/split이 없으므로 전체 재학습 pipeline과 `retrain_allowed`는 false다. 상시 scheduler가 실행 중이라는 의미도 아니다.

## 검증

- backend 관련 통합: 51 PASS, 2 warnings, 11 subtests PASS, 13.06초
- frontend 계약: 1 PASS
- frontend production build: 131 modules, 17.53초 PASS
- 서비스: API 8002, UI 5174 및 proxy, WMS 8088 HTTP 200
- 실제 브라우저: `#/view/6`에서 Unit368 수치·자동화 상태·사람 승인 경계 확인

저장소 루트에서 실행한 최초 `npm run build`는 루트에 `package.json`이 없어 실패했으며 제품 결함이 아니다. `frontend/`에서 다시 실행한 production build가 최종 근거다.

## 남은 개발

1. 상시 scheduler·주기 감시·재시작 복구·운영 알림을 별도 운영 승인 아래 구현한다.
2. 승인된 BIG 경계 SHA로 36셀 inventory를 다시 산출한다.
3. 다음 최대 6건도 새 manifest에서 다시 계획하고 별도 preflight한다.
4. multispectral 학습 영상, immutable dataset/split, scene leakage 0을 고정한다.
5. 독립 ground truth로 OA/F1/mIoU와 calibration을 측정한다.
6. 사람 승인 후에만 재학습·승격·staging·production 배포와 rollback drill을 실행한다.

## 증거

- 계획: `evidence/integration/unit368-full-tile-batch-plan-20261027/`
- 실행·평가: `evidence/integration/unit368-full-tile-batch-run-20261027/`
- 최종 mosaic: `evidence/integration/unit368-full-tile-batch-run-20261027/final-mosaics/`
