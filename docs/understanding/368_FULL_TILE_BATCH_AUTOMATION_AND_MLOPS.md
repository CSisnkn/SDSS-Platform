# 368 — 5개 주 Sentinel-2 SCL 제한 batch와 MLOps 상태 연동

- updated_at: 2026-10-27, Unit368 계획·실행·QA·mosaic·MLOps 연동 완료 인계 기준
- source_commit: `90c0302f07cdb2acdf5a1ee1d02c52a557d18087` 위 공유 작업트리의 Unit368 구현. 이 이해자료 작업은 `docs/understanding/`만 수정했다.
- evidence_paths: [계획 evidence](../../evidence/integration/unit368-full-tile-batch-plan-20261027/), [실행 evidence](../../evidence/integration/unit368-full-tile-batch-run-20261027/), [batch 평가](../../evidence/integration/unit368-full-tile-batch-run-20261027/batch-evaluation.json), [최종 mosaic manifest](../../evidence/integration/unit368-full-tile-batch-run-20261027/final-mosaics/province-year-scl-mosaic-manifest.json), [planner](../../backend/app/ml/full_tile_batch_planner.py), [orchestrator](../../backend/app/ml/province_year_full_tile_batch_orchestrator.py), [evaluator](../../backend/app/ml/full_tile_batch_evaluator.py), [MLOps API](../../backend/app/mlops_router.py), [MLOps UI](../../frontend/src/ModelMlopsWorkspace.tsx), [planner 시험](../../tests/test_full_tile_batch_planner.py), [orchestrator 시험](../../tests/test_province_year_full_tile_batch_orchestrator.py), [evaluator 시험](../../tests/test_full_tile_batch_evaluator.py), [API 시험](../../tests/test_mlops_router.py), [UI source 시험](../../frontend/src/modelMlopsWorkspace.test.mjs)
- confidence: 실제 6개 source pin, preflight, 원격 수집 보고서, 원장, 최종 36셀 manifest와 독립 validator를 직접 대조했다. 이어 Root 최종 통합 회귀, frontend 계약·production build, 실행 중 API/UI/WMS와 실제 브라우저 표시까지 확인했다. 이 검증은 서비스 상태 투영 범위이며 과학 승인·경계 승인·모델 성능 검증은 아니다.
- status: 6건 원격 SCL 수집·QA·최종 mosaic validator는 **VERIFIED_REAL**, 통합·frontend 회귀는 **TESTED_SYNTHETIC**, API/UI의 실제 상태 표시는 **VERIFIED_REAL_SERVICE_PRESENTATION**이다. BIG 경계 승인과 전체 completeness는 **BLOCKED**다. 자동화는 **ON_DEMAND_IMPLEMENTED_NOT_SCHEDULED**이고, 재학습·승격·배포는 **0 / BLOCKED_REQUIRES_HUMAN_APPROVAL**이다.

## 1. 쉬운 설명

**Unit368은 “어느 타일을 받을지 고르는 일”부터 “최대 6건을 안전하게 받고, 한 번만 모자이크를 다시 만들고, 그 결과를 MLOps 화면에 보여 주는 일”까지 하나의 제한된 실행 흐름으로 연결했다.**

비유하면 창고 재고조사표에서 빈 칸이 큰 지점을 우선 골라, 배송 목록을 봉인하고, 예산과 중복을 확인한 뒤, 여섯 상자를 순서대로 받는 과정이다. 모든 상자를 검사한 후 재고표를 한 번만 다시 계산한다. 여섯 상자는 실제로 받았지만 다음 배송이 자동 예약되지는 않으며, 이 재고표만으로 모델 재학습이나 배포를 시작할 수도 없다.

실제 실행은 East Java를 제외한 5개 주의 6개 province-year를 대상으로 했다. South Sulawesi가 2025년과 2021년 두 건이고 West Java, Southeast Sulawesi, Gorontalo, Banten이 각 한 건이다. Sentinel-2 L2A의 20m Scene Classification Layer(SCL) full tile 6건을 원격으로 수집하고 모두 QA를 통과시켰다.

결과는 다음과 같다.

- observed: 37,703 → 52,147, **+14,444셀**
- provisional 1km inventory 비율: **4.641155%**
- 잔여 gap: **1,071,431셀**
- 고유 source asset: 127 → **133개**
- 실제 Range 본문: **5,608,684B**
- 원장 charge: **5,609,086B**

이 1km EPSG:6933 결과는 “어디에 관측 근거가 있고 왜 비었는지”를 관리하는 수집 인벤토리다. 최종 10m/20m 토지피복 과학 제품, 공식 통계, 학습 완료 결과가 아니다. BIG 경계도 아직 관할기관·통계 승인을 기다린다.

MLOps API와 UI는 이 실제 batch evidence를 읽어 완료 타일 수, observed, gap, 다음 최대 batch 권고와 승인 상태를 표시하도록 연결됐다. Root는 실제 브라우저 `#/view/6`에서 VERIFIED_REAL, 6 tiles, 5 provinces, observed 52,147·4.641155%, +14,444, gap 1,071,431, `ON_DEMAND_IMPLEMENTED_NOT_SCHEDULED`, `HUMAN_APPROVAL_REQUIRED` 표시를 확인했다. 이는 실제 서비스 표현 검증이지 과학적 정확도나 운영 승인 검증이 아니다.

## 2. 이론적 배경

### 결정적 계획과 source pin

자동 수집에서 “현재 가장 비어 보이는 곳”만 즉석에서 선택하면 입력이 바뀌거나 같은 장면을 다시 받기 쉽다. planner는 시작 mosaic, 완료 이력, 경계, 로컬 raw-SCL과 STAC item의 SHA-256을 확인하고 후보별 source report를 만든다. 그 뒤 별도 decision이 정확한 6개 항목과 정책을 승인한다. 계획과 승인 문서를 분리해 `PREFLIGHT_READY`가 곧 실행 승인을 뜻하지 않게 했다.

선택 순서는 대략 다음과 같다.

1. 이미 full tile로 확장한 scene 또는 같은 province-year-MGRS를 제외한다.
2. `OUTSIDE_FOOTPRINT` gap이 남은 셀만 대상으로 한다.
3. 한 셀 안에서는 cloud metadata가 낮은 scene을 고른다.
4. East Java 이외의 주를 먼저 한 건씩 대표시킨다.
5. 한 주 최대 2건, 전체 정확히 최대 6건으로 제한한다.

Unit368 계획은 127개 source asset을 감사하고 기존 full-tile 중복 8개를 제외해, 5개 비 East Java 주의 6건을 `PREFLIGHT_READY`로 고정했다.

### 제한 batch와 fail-closed

batch는 최대 6건, 타일당 예약 64MiB, 전체 예약 상한 384MiB다. 순차 실행, 첫 실패 중지, HTTP 429 회로가 열리면 중지, 전역 execution lock이라는 경계가 있다. 후보 수나 자동 승인 범위를 임의로 늘리면 실행 전에 거부한다.

계획 단계의 384MiB는 최대 예약 상한이다. 실제 성공 charge는 받은 Range body와 제한된 metadata byte를 기반으로 정산됐다. 따라서 402,653,184B를 실제 다운로드량으로 말하면 안 된다.

### SCL QA와 한 번의 mosaic rebuild

SCL 클래스 집합은 다음과 같다.

- clear: `{4, 5, 6, 7, 11}`
- cloud: `{8, 9, 10}`
- shadow: `{2, 3}`
- nodata: `{0, 1}`

평가기에서는 각 report의 histogram을 다시 합산해 픽셀 수, clear fraction, quality status와 실제 raster shape가 일치하는지 확인한다. NoData를 cloud로 합치지 않는다. 6개 report가 모두 완료된 뒤에만 36셀 모자이크를 정확히 한 번 재생성한다. 각 item 뒤에 반복 재생성하지 않으므로 중간 상태가 최종 결과처럼 보이는 위험과 불필요한 I/O를 줄인다.

### observed와 completeness

현재 비율은 다음 계산이다.

\[
\text{observed pct}
=\frac{52{,}147}{1{,}123{,}578}\times100
=4.641155\%
\]

따라서 gap은 `1,123,578 - 52,147 = 1,071,431`이다. observed 증가가 실제여도 95.358845%가 아직 gap이며, 경계 승인도 없다. “6건 batch 성공”과 “6개 주 전체 completeness”는 전혀 다른 상태다.

평가기의 95%는 다음 규모를 계산하기 위한 **운영 권고 목표**일 뿐 공식 인수기준이 아니다. 이번 평균 gain은 14,444/6=2,407.333333셀/타일이고, 단순 외삽한 95% 도달 추정은 422타일이다. 이 수치는 queue나 실행 승인도 아니고 앞으로 같은 효율이 유지된다는 보장도 아니다. 안전 상한 때문에 다음 권고는 다시 최대 6건이다.

### MLOps 상태 투영과 실행 권한의 분리

MLOps summary는 검증된 `batch-evaluation.json`만 읽어 `collection_automation` 상태를 만든다. `completed_tiles=6`, 36셀, 72 raster, final manifest SHA, 학습·승격·배포 차단이 모두 맞아야 `VERIFIED_REAL`로 투영한다. 이 값이 있어도 `retrain_allowed`와 `approval_allowed`는 false다.

즉 수집 실행 단계만 complete로 표시할 수 있고, immutable training dataset·split, 독립 평가, 사람 승인 없이 다음 단계를 건너뛰지 않는다. UI 표시가 생긴 것과 scheduler·학습·배포가 실행된 것은 별개다.

## 3. 코드·데이터 동작

### 전체 구조

```mermaid
flowchart TD
 A[Unit367 36셀 mosaic + full-tile 이력] --> B[full_tile_batch_planner]
 B --> C[6개 source pin + batch-plan]
 C --> D[별도 operator batch-decision]
 D --> E[예산·disk·중복·429·lock preflight]
 E --> F[최대 6건 순차 full SCL Range 수집]
 F --> G[각 타일 histogram·shape·charge QA]
 G --> H[6건 완료 뒤 mosaic 1회 rebuild]
 H --> I[36셀·72 GeoTIFF 독립 validator]
 I --> J[batch-evaluation + next max 6 권고]
 J --> K[/v1/mlops/summary collection_automation]
 K --> L[Model & MLOps 화면 상태 카드]
 L -. 자동 실행 아님 .-> M[ON_DEMAND_IMPLEMENTED_NOT_SCHEDULED]
 J -. 별도 사람 승인 필요 .-> N[재학습·승격·배포 BLOCKED]
```

### 코드 지도

| 파일 | 주요 함수/계약 | 역할 |
|---|---|---|
|`backend/app/ml/full_tile_batch_planner.py`|`plan_full_tile_batch()`|36셀·경계·이력·source SHA를 검증하고 최대 6개 후보와 immutable source pin 생성|
|`scripts/plan_provisional_full_tile_batch.py`|one-shot CLI|계획만 생성하며 다운로드·원장 write·학습·배포는 0|
|`backend/app/ml/province_year_full_tile_batch_orchestrator.py`|`authorize_pinned_full_tile_plan()`, `inspect_full_tile_batch_preflight()`, `run_full_tile_collection_batch()`|계획과 별도 승인, 384MiB·중복·disk·429·lock 검사, 순차 수집과 원장 정산|
|`scripts/authorize_provisional_full_tile_batch.py`|decision CLI|`PREFLIGHT_READY` plan을 사용자 승인 decision으로 변환|
|`scripts/run_provisional_full_tile_batch.py`|preflight/`--execute` CLI|기본은 read-only preflight, 명시적 실행일 때만 원격 수집|
|`backend/app/ml/full_tile_batch_evaluator.py`|`validate_completed_reports()`, `rebuild_once_and_evaluate_full_tile_batch()`, `evaluate_completed_full_tile_batch()`|6개 report 독립 QA, mosaic 1회 생성, validator 호출, 다음 제한 규모 산정|
|`scripts/evaluate_full_tile_batch.py`|read-only 평가 CLI|시작·최종 manifest와 각 report path/SHA를 고정해 평가 JSON 생성|
|`backend/app/mlops_router.py`|`_load_collection_automation_evidence()`, `_build_retraining_readiness()`|summary schema 2.2에 실제 batch 상태를 투영하되 재학습·승인 action은 계속 false|
|`frontend/src/ModelMlopsWorkspace.tsx`|`CollectionAutomationStatus`, `collection-automation-status`|6타일/5주, observed/gap, next max, monitoring·training·deployment 상태 표시|

### 계획과 승인

계획 입력은 Unit367 mosaic SHA `8285cffc8e151ee6bc79abde1ab50ad1eeebedb3aac6977f0bbfb0cdef789a11`, full-tile 이력 SHA `37086cced3188707dc577b3b407ba817b62f118bc88ceea9736b8769466e1cbb`, provisional BIG 경계 SHA `233c034c0b6a777799b14ab5451afedc3ece9abbe836b28e59292a18f4c2a423`다.

`batch-plan.json` SHA는 `c195dee5a3e91d973eea9664ae266e1ac70738f7846c503ddbabe05118ba9c76`, 별도 `batch-decision.json` SHA는 `fb3dfc8d38dfe77cac4924608e9ec0c2891d397b2d31df6bb205cd123942b2d3`다. 계획에서 remote download·ledger write·collector·training·deployment는 모두 0이었고, decision이 수집·SCL QA·mosaic update만 true로 승인했다.

### 실제 6타일 실행

|순번|주·연도|scene / MGRS|clear|Range body|charge|
|---:|---|---|---:|---:|---:|
|1|South Sulawesi 2025|`S2C_MSIL2A_20250905T020711_R103_T50MQU_20250905T061918` / `50MQU`|99.4397%|501,601B|502,003B|
|2|West Java 2023|`S2A_MSIL2A_20230720T024531_R132_T49MBN_20240818T173422` / `49MBN`|99.4081%|1,715,981B|1,715,981B|
|3|Southeast Sulawesi 2023|`S2B_MSIL2A_20230819T021349_R060_T51MUQ_20230819T071257` / `51MUQ`|99.4373%|521,050B|521,050B|
|4|Gorontalo 2023|`S2B_MSIL2A_20230928T021349_R060_T51NWA_20230928T072926` / `51NWA`|94.3331%|666,081B|666,081B|
|5|Banten 2023|`S2A_MSIL2A_20230901T025531_R032_T48MXT_20241106T095925` / `48MXT`|97.4744%|1,569,309B|1,569,309B|
|6|South Sulawesi 2021|`S2A_MSIL2A_20210926T022331_R103_T50MQU_20210926T220351` / `50MQU`|99.6039%|634,662B|634,662B|
|합계|6타일·5주|—|—|**5,608,684B**|**5,609,086B**|

모든 타일은 5,490×5,490, 20m SCL이고 `OBSERVATION_ELIGIBLE`이었다. Southeast Sulawesi 2023에는 NoData 58픽셀이 있었으며 cloud에 합산하지 않았다. 완료 기록은 remote downloads 6, SCL QA 6, sequential true, 첫 실패·429 중지 true, collection 단계 mosaic 0, training/promotion/deployment 0이다. 마지막에 execution lock은 해제됐다.

### 최종 mosaic와 원장

|지표|Unit367 시작|Unit368 최종|변화|
|---|---:|---:|---:|
|observed|37,703|52,147|+14,444|
|observed 비율|3.355619%|4.641155%|+1.285536%p|
|gap|1,085,875|1,071,431|-14,444|
|고유 source assets|127|133|+6|

최종 원인 합계는 CLOUD 1,765, SHADOW 1,125, NODATA 4,337, OUTSIDE_FOOTPRINT 1,064,204다. manifest SHA는 `e3194e0ea78f1e4a6618c061fb1f5349214fb1d3fb4939d3f00117eb4d81f8de`, batch evaluation SHA는 `f81aeb01f9b815c1a5dc6e91544b61fd30d92dc041f894a6ecde0efb8aa0ca3d`다.

원장의 Unit368 6개 batch key는 모두 settled다. 남은 추가 예산은 **1,698,396,281B**, 원장 SHA는 `34b4cf81b218db27d7a5b2bdea9ff9e518063143db1f570976da7d002df21c8b`다. 이전 Banten·West Java pending 2건은 그대로 보존됐고, execution lock 없음, rate-limit false다.

### MLOps API와 UI

`GET /v1/mlops/summary`는 schema 2.2의 `collection_automation`에 evidence status, 완료 6타일·5주, Range/charge, observed 전후·증가·비율, gap, assets, final manifest SHA, 다음 최대 6건과 자동화 상태를 제공한다. evidence를 못 읽거나 계약이 다르면 `BLOCKED`로 fail-closed한다.

UI의 “주 전체 보완·재학습 증거 게이트” 안에는 Sentinel 수집 자동화 카드가 추가됐다. `collection_automation.evidence_status=VERIFIED_REAL`이고 `completed_tiles>0`이면 학습 파이프라인의 Step 1 수집만 completed/green과 `6타일 검증 완료`로 표시한다. complete stage의 `reason_code=null`은 화면에서 `VERIFIED_EVIDENCE`로 표시해 성공 상태가 `null`로 보이지 않게 했다. 나머지 재학습·승격·배포는 계속 사람 승인 필요다. Root는 실행 중 API 8002의 summary schema 2.2에서 6 tiles, observed 4.641155%, collection stage complete, `retrain_allowed=false`를 확인했다. UI 5174와 API proxy, WMS 8088은 HTTP 200이었고, 실제 브라우저 `#/view/6`에서 Unit368 수치와 `6타일 검증 완료`·`VERIFIED_EVIDENCE`를 확인했다. 따라서 API/UI 상태 투영은 **VERIFIED_REAL_SERVICE_PRESENTATION**이지만, 서비스 200과 화면 표시는 경계 승인·과학적 정확도·학습·배포 근거가 아니다.

## 4. 테스트 증거와 남은 개발

### 현재 확인된 증거

|항목|결과|상태|
|---|---:|---|
|실제 원격 수집|6 full SCL tiles, 5주|**VERIFIED_REAL**|
|SCL QA|6/6 `OBSERVATION_ELIGIBLE`, histogram 재검산|**VERIFIED_REAL**|
|전송·원장|Range 5,608,684B, charge 5,609,086B, 6 keys settled|**VERIFIED_REAL**|
|최종 mosaic|52,147/1,123,578=4.641155%, gap 1,071,431, assets 133|**VERIFIED_REAL_LOCAL_ARTIFACTS_BOUNDARY_APPROVAL_PENDING**|
|독립 validator|36셀·72 TIFF·133 assets·pin/grid/EPSG:6933/domain/경계/gap 분류 PASS|**VERIFIED_REAL**|
|planner 집중시험|4 PASS, 66.12초|**TESTED_SYNTHETIC**|
|orchestrator 집중·관련 회귀|33 PASS, 1 warning, 11 subtests PASS, 5.51초|**TESTED_SYNTHETIC**|
|evaluator 집중시험|5 PASS, 5.01초|**TESTED_SYNTHETIC**|
|evaluator 관련 회귀|13 PASS, 78 warnings, 23.25초|**TESTED_SYNTHETIC**, 집중시험과 중복 가능하므로 합산 금지|
|backend 통합 회귀|51 PASS, 2 warnings, 11 subtests PASS, 13.06초|**TESTED_SYNTHETIC**|
|frontend 상태 계약|1 PASS|**TESTED_SYNTHETIC**|
|frontend production build|최종 UI 교정 후 131 modules, 17.53초, PASS|빌드 검증 PASS|
|실행 API|8002 summary schema 2.2, collection VERIFIED_REAL, tiles 6, observed 4.641155%, collection stage complete, `retrain_allowed=false`|**VERIFIED_REAL_SERVICE_PRESENTATION**|
|서비스 가용성|UI 5174·proxy, WMS 8088 HTTP 200|실행 서비스 응답 확인; 과학 검증 아님|
|실제 브라우저|`#/view/6`에서 Unit368 수치와 Step 1 green `6타일 검증 완료`, complete reason `VERIFIED_EVIDENCE`, on-demand·사람 승인 상태 확인|**VERIFIED_REAL_SERVICE_PRESENTATION**|
|상시 scheduler|없음|**ON_DEMAND_IMPLEMENTED_NOT_SCHEDULED**|
|BIG 경계 승인·전체 completeness|미확보|**BLOCKED**|
|training/promotion/deployment|0/0/0|**BLOCKED_REQUIRES_HUMAN_APPROVAL**|

실제 batch 평가 자체가 `BATCH_QA_AND_FINAL_MOSAIC_VERIFIED_MORE_GAPS_REMAIN`이다. 성공한 수집·QA와 남아 있는 gap을 한 상태명 안에서 함께 보존한다. Root 최종 통합 회귀와 실제 API·브라우저 표시도 통과했지만, 이는 수집 evidence의 서비스 투영을 검증한 것이며 BIG 승인이나 모델 과학 성능을 추가하지 않는다.

### 초기 실패와 최종 성공의 구분

- 첫 frontend production build는 저장소 root에서 `npm`을 실행해 package 위치를 찾지 못한 **작업 디렉터리 오류**였다. 제품 코드·TypeScript 실패로 판정하지 않았고, 올바른 frontend 디렉터리의 최종 UI 교정 후 build에서 131 modules/17.53초 PASS를 확인했다.
- 첫 mosaic 통합 시도는 부분 산출물의 **metadata contract mismatch**로 실패했다. 이 `final-mosaics-partial-contract-mismatch` 산출물은 최종 근거로 채택하지 않았다. metadata 계약을 맞춘 최종 mosaic를 다시 만들고 독립 validator, backend 통합 회귀와 서비스 투영을 통과시켰다. 최초 오류를 숨기거나 최종 성공 횟수에 합산하지 않는다.

### 현재 사용할 수 있는 것

- 사용 가능: 고정된 계획·승인 문서로 최대 6건을 on-demand 실행하고, SCL QA와 단일 mosaic rebuild·독립 validator를 수행하는 흐름
- 사용 가능: 실제 batch evaluation을 MLOps summary 2.2와 UI 카드로 투영하는 경로. 실행 API와 실제 브라우저 표시까지 확인됨
- 아직 불가: 상시·주기 scheduler, 무인 다음 batch 승인, 경계 승인 전 공식 completeness 통계
- 아직 불가: SCL inventory를 multispectral 학습 데이터로 간주하는 것
- 아직 불가: 자동 재학습, 모델 승격, 운영 배포

### 앞으로 완성해야 할 항목

1. BIG provisional baseline을 관할기관·통계 승인 경계로 교체하고 36셀 분모와 모든 mosaic를 재산출한다.
2. 남은 gap 1,071,431셀을 최신 manifest 기준으로 다시 계획하되, 다음 최대 6건도 새 source pin·중복 감사·384MiB/disk/ledger/lock/429 preflight와 별도 승인을 거친다.
3. 한 batch 평균 gain과 422타일 외삽을 확정 처리량으로 보지 말고 주·MGRS·해안·cloud 조건별 실제 효율을 누적한다.
4. 확인된 MLOps summary 2.2와 UI 카드 계약을 이후 batch에서도 회귀 검증하고, evidence 부재·손상 시 `BLOCKED` fallback이 유지되는지 운영 점검한다.
5. 상시 scheduler가 필요하다면 별도 운영 설계로 주기, 동시성, 비용 한도, 실패 알림, 재시도 승인, 감사로그를 정의한다. 현재 on-demand 구현을 scheduler로 오해하지 않는다.
6. multispectral 밴드·label·고정 split·scene leakage 검사·독립 QA가 포함된 immutable dataset을 별도로 동결한다.
7. 학습 실행, 고정 holdout 예측, confidence calibration, 독립 accuracy/F1/mIoU, 사람 승인을 순서대로 충족한 뒤에만 승격·배포를 검토한다.

## 5. 발표 스크립트

### 1분 발표

“Unit368에서는 결측이 큰 지역을 자동으로 고르고, 최대 6개 Sentinel-2 SCL full tile을 안전하게 수집한 뒤, 모자이크를 한 번만 다시 만드는 흐름을 완성했습니다. 실제로 South Sulawesi 두 건과 West Java, Southeast Sulawesi, Gorontalo, Banten 각 한 건, 총 6건을 수집하고 QA했습니다. 실제 Range는 5,608,684바이트, 원장 charge는 5,609,086바이트였습니다. 1km inventory의 observed는 37,703에서 52,147로 14,444셀 늘어 4.641155%가 됐고, 133개 asset의 36셀·72 TIFF를 독립 validator가 통과시켰습니다. API summary 2.2와 실제 브라우저에서도 동일한 6타일·5주·observed·gap 및 승인 상태를 확인했습니다. 다만 `ON_DEMAND_IMPLEMENTED_NOT_SCHEDULED`라 상시 자동 실행은 아니며, BIG 경계 승인과 전체 completeness는 차단 상태이고 재학습·승격·배포는 0입니다.”

### 5분 발표

“앞선 Unit366–367에서는 East Java 세 타일만 실제 비교했습니다. Unit368은 그 다음 batch가 한 지역에 편중되지 않도록 최신 36셀 mosaic와 완료 이력, 로컬 SCL·STAC SHA를 읽는 planner를 추가했습니다. planner는 이미 확장한 scene과 같은 province-year-MGRS를 제외하고, East Java 이외의 주를 우선 대표시켜 5개 주 6건을 골랐습니다. 계획은 source pin만 만들고 실행하지 않으며, 별도 operator decision이 수집·SCL QA·mosaic만 승인합니다.

실행 전에는 6건 상한, 타일당 64MiB와 전체 384MiB 예약, 디스크, 중복, 기존 pending, HTTP 429 회로와 전역 lock을 검사했습니다. 실제 실행은 병렬이 아니라 순차였습니다. 첫 실패나 429면 멈추도록 했지만 이번에는 여섯 타일이 모두 완료됐습니다. clear 비율은 94.3331%에서 99.6039% 사이였고, 한 타일의 NoData 58픽셀도 cloud와 분리했습니다. Range 본문 합계는 5,608,684B이고 charge는 5,609,086B였습니다. 수집 loop 안에서는 mosaic를 만들지 않았고, 여섯 report가 모두 완료된 뒤 evaluator가 histogram과 raster 계약을 다시 검산한 후 정확히 한 번만 최종 mosaic를 만들었습니다.

결과 observed는 37,703에서 52,147로 14,444셀 늘었고, provisional 1km inventory 비율은 4.641155%입니다. gap은 1,071,431셀, asset은 133개입니다. 독립 validator가 36셀, 72개 GeoTIFF, 동일 grid, EPSG:6933, 값 domain, 경계 밖 0, 모든 gap 원인과 pin을 통과시켰습니다. 원장 잔액은 1,698,396,281B이며 기존 pending 2건은 보존됐고 lock은 없고 rate-limit은 false입니다.

평가기는 실제 gain을 바탕으로 다음 batch도 최대 6건을 권고했습니다. 95%까지 422타일이라는 값은 단순 외삽이며 공식 인수기준도, 실행 queue도 아닙니다. 다음 6건 역시 새 후보 pin, preflight와 사람 승인이 필요합니다.

MLOps summary 2.2는 이 batch evaluation을 읽어 6타일·5주, observed/gap, 다음 최대 6건과 승인 경계를 UI에 보여 줍니다. 통합 backend 51건과 frontend 계약·production build가 통과했고, 실행 API와 실제 브라우저 `#/view/6`에서 동일한 수치를 확인했습니다. 수집 실행 단계만 complete가 되고 `retrain_allowed=false`, 재학습·승격·배포는 `HUMAN_APPROVAL_REQUIRED`입니다. 화면의 `ON_DEMAND_IMPLEMENTED_NOT_SCHEDULED`는 상시 scheduler가 아니라는 뜻입니다. 이 서비스 표현 검증을 BIG 경계 승인이나 과학적 정확도로 확대하지 않습니다.”

### 권장 슬라이드 제목

1. East Java 실험에서 5개 주 제한 batch로
2. SHA pin 기반 후보 선택과 별도 실행 승인
3. 최대 6건·384MiB·순차 실행 안전 경계
4. 6개 실제 SCL full tile의 QA와 비용
5. mosaic 한 번 재생성과 독립 validator
6. observed 4.641155%, 아직 gap 1,071,431
7. MLOps 상태 투영과 사람 승인 경계
8. ON_DEMAND이지 scheduler가 아니다

## 6. Q&A

### Q1. Unit368에서 실제로 몇 타일을 받았습니까?

6개다. South Sulawesi 2025·2021 두 건, West Java 2023, Southeast Sulawesi 2023, Gorontalo 2023, Banten 2023 각 한 건이다. 모두 실제 원격 Sentinel-2 L2A 20m SCL full tile이다.

### Q2. 6개 주를 모두 수집했습니까?

아니다. 이번 batch는 5개 주다. East Java는 Unit366–367에서 이미 3개 full tile을 수집했기 때문에 planner가 비 East Java를 우선했다. “5개 주 batch”와 “6개 주 전체 completeness”를 혼동하면 안 된다.

### Q3. 384MiB를 실제로 다운로드했습니까?

아니다. 384MiB는 6×64MiB의 예약 상한이다. 실제 Range body는 5,608,684B이고 실제 원장 charge는 5,609,086B다.

### Q4. 수집한 자료는 모델 학습 데이터입니까?

아니다. 현재 자료는 SCL 단일 band의 관측 가능성과 구름·그림자·NoData 원인 증거다. multispectral 입력 band, label, immutable split과 독립 QA를 갖춘 학습 데이터셋은 별도 gate다.

### Q5. observed 4.641155%는 공식 커버리지입니까?

아니다. 승인 전 BIG 경계와 1km EPSG:6933 격자를 사용하는 수집 인벤토리다. 실제 파일과 계산은 검증됐지만 공식 통계·최종 10m/20m 과학 제품은 아니다.

### Q6. 왜 mosaic를 각 타일 뒤가 아니라 마지막에 한 번만 만듭니까?

모든 report의 QA가 끝난 동일한 완료 집합으로 최종 상태를 계산하기 위해서다. 중간 결과를 최종처럼 노출하는 위험과 반복 I/O를 줄이고, 정확히 1회의 rebuild 계약을 시험할 수 있다.

### Q7. 다음 6건은 자동으로 실행됩니까?

아니다. `recommended_max_full_tiles=6`은 규모 권고다. 새 후보 pin, 중복 감사, 예산·disk·lock·429 preflight와 별도 사람 승인이 필요하다.

### Q8. 422타일이면 95%가 보장됩니까?

아니다. 이번 batch 평균 gain을 직선 외삽한 거친 추정이다. 95%도 공식 인수기준이 아니며, 타일 중첩·해안·cloud·주별 geometry에 따라 효율이 달라질 수 있다.

### Q9. 자동화가 구현됐는데 scheduler도 가동 중입니까?

아니다. 상태는 `ON_DEMAND_IMPLEMENTED_NOT_SCHEDULED`다. 명시적 요청과 승인으로 one-shot 실행할 수 있지만, 주기적 background scheduler나 무인 재시도·다음 batch 자동 승인은 없다.

### Q10. MLOps 화면에서 VERIFIED_REAL이면 재학습할 수 있습니까?

아니다. VERIFIED_REAL은 수집·SCL QA·mosaic evidence에만 해당한다. API의 `retrain_allowed`와 `approval_allowed`는 false이고, UI도 재학습·배포를 `HUMAN_APPROVAL_REQUIRED`로 표시한다.

### Q11. API/UI 통합까지 실제 브라우저에서 확인됐습니까?

그렇다. API 8002 summary schema 2.2에서 collection VERIFIED_REAL, tiles 6, observed 4.641155%, collection stage complete, `retrain_allowed=false`를 확인했다. 실제 브라우저 `#/view/6`에서도 6 tiles·5 provinces·52,147·4.641155%·+14,444·gap 1,071,431과 함께 Step 1 green `6타일 검증 완료`, complete reason `VERIFIED_EVIDENCE`, on-demand·사람 승인 상태를 확인했다. 이는 서비스 표현 검증이지 과학 승인이나 모델 성능 검증은 아니다.

### Q12. 처음 발생한 build·mosaic 오류는 최종 결과를 무효화합니까?

아니다. 첫 npm 오류는 저장소 root에서 실행한 작업 디렉터리 오류였고, 올바른 frontend 디렉터리에서 최종 UI 교정 후 131 modules/17.53초 build가 통과했다. 첫 mosaic 통합은 metadata contract mismatch로 실패해 최종 근거에서 제외했고, 계약을 맞춘 최종 mosaic가 독립 validator와 통합 회귀를 통과했다. 초기 실패를 최종 성공으로 세거나 숨기지는 않는다.

### Q13. 현재 가장 큰 차단 요인은 무엇입니까?

BIG 경계의 관할기관·통계 승인, 1,071,431셀의 남은 gap, 학습용 multispectral/label/split 동결, 독립 평가와 사람 승인이다. 실제 수집 batch 성공이 이 네 gate를 대신하지 않는다.
