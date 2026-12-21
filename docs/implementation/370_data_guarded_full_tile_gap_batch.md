# Unit370 데이터 — BIG 경계 기반 SCL 공백 제한 batch

## 실제 완료 결과 — 2026-11-24 18:59:55 KST

상태는 `VERIFIED_REAL` / `BATCH_QA_AND_FINAL_MOSAIC_VERIFIED_MORE_GAPS_REMAIN`이다. 위 재현 명령의 실제 실행은 exit0으로 종료했고, **6/6 SCL full tile 수신·QA**, **단일 mosaic 재생성**, **독립 validator**를 통과했다. 학습·승격·배포는 각각0이다.

| province-year | 전체 타일 clear % | Range 본문 B | 정산 B | 경계 내 1km observed 전→후 | gap 전→후 |
|---|---:|---:|---:|---:|---:|
| South Sulawesi2024 |99.2453|385,907|386,309|288→1,193|45,044→44,139|
| West Java2024 |98.1818|1,695,211|1,695,211|179→4,140|36,896→32,935|
| Southeast Sulawesi2022 |94.4629|794,901|794,901|227→2,772|35,226→32,681|
| Gorontalo2021 |86.3474|1,280,807|1,280,807|255→2,504|11,747→9,498|
| Banten2025 |98.9644|1,256,965|1,256,965|323→4,152|9,047→5,218|
| South Sulawesi2023 |99.9257|1,688,659|1,688,659|297→1,234|45,035→44,098|

전체 타일 clear는 바다·주 경계 밖도 포함하는 SCL 통계로, 주 관측률과 다르다. 모두 `OBSERVATION_ELIGIBLE`이며 총 Range본문 **7,102,450B**, 계측 메타데이터 포함 원장 정산 **7,102,852B**다. 오류0·HTTP429 0이다. 예약384MiB를 실제 다운로드했다고 표현하지 않는다.

- observed **52,147→66,573 (+14,426)**, 관측률 **4.641155→5.925089%**.
- gap **1,071,431→1,057,005**; 최종 CLOUD2,265 /SHADOW1,462 /NODATA4,337 /OUTSIDE_FOOTPRINT1,048,941. NoData를 cloud로 합치지 않았다.
- 고유 source **133→139**, 36셀·72TIFF. Pin/동일격자/EPSG:6933/domain/경계밖0/전수 gap 원인 validator PASS.
- 최종 mosaic SHA **`f2d3796ef6aa09a98f7f8021fae654ec59fc85335b7ee2deabdea87f3d62719e`**.
- 잔액 **1,691,293,429B**, ledger SHA **`a789c62f02b58252c6ec4dae9ea5ecd51c9c5963282a9fd8481de4e08b19e995`**.
- 과거 historical 원장 pin·기존 pending2건 동일, rate-limit false, execution lock 해제, 수집 실행 프로세스 종료 확인.
- 기존 학습용 annual manifest SHA **`0c149628ccfa916ee976e561c5da05f9ccc810cbeab7d233a05b9bc7eff54658`** 불변. 새 6밴드 학습 패치 추가0.

상세 결과는 `evidence/unit370-data-20261124/result.json`, `batch-evaluation.json`, `per-cell-gains.json`, `post-collection-integrity.json`을 참조한다. 다음 최대6건은 evaluator의 권고일 뿐 자동 실행 예약이 아니다. 다음 단계는 최신 mosaic의 고공백 셀에서 새 source pin을 고정하고 동일 안전 Gate를 다시 통과하는 별도 batch다.

## 목적과 승인 범위

사용자가 요청한 미관측 공간 보완을 기존 Unit362~368 실행 계약으로 이어간다. 이번 산출물은 **Sentinel-2 L2A SCL만** 수집한 관측 증거와 EPSG:6933·1km observed/cause inventory다. B02/B03/B04/B08/B11/B12 학습용 영상, 학습 패치 추가, 모델 추론·재학습·승격·배포가 아니다.

경계는 Unit362 BIG 공개 원본에서 만든 6주 병합 SHA `233c034c0b6a777799b14ab5451afedc3ece9abbe836b28e59292a18f4c2a423`를 그대로 사용한다. `PROVISIONAL_BIG_BASELINE`이며 법적 현행성·관할기관·통계 사용 승인은 대기 중이다. One Map RTRWP와 KLHK 커넥터 및 원본을 수정하지 않는다. One Map 토지피복이나 WorldCover2021을 KLHK 연차 정답으로 대체하지 않는다.

## 시작 상태와 계획

- Unit368 최종 mosaic SHA `e3194e0ea78f1e4a6618c061fb1f5349214fb1d3fb4939d3f00117eb4d81f8de` 고정.
- 36셀의 경계 내 총 1,123,578개 1km 픽셀 중 observed 52,147(4.641155%), gap 1,071,431.
- 기존 full-tile 완료 9건의 실제 원본 SHA를 재검사한 별도 history를 만들고 기존 scene 및 같은 province/year/MGRS를 제외한다.
- active Python collector 0, 실행 lock 부재, 원장 잔액 1,698,396,281B, 과거 pending 2건 보존, rate-limit false를 확인했다.
- 후보: South Sulawesi2024, West Java2024, Southeast Sulawesi2022, Gorontalo2021, Banten2025, South Sulawesi2023. 서로 다른 province-year이며 최대 한 주 2건이다.
- 1건당 예약64MiB, 최대6건/384MiB, 순차 실행, 첫 실패/HTTP429 중단. 원장은 기존 전역 추가4GiB 한도를 확대하지 않는다.

## 구현 변경

`province_year_full_tile_batch_orchestrator.py`에서 승인 decision의 item key가 Unit368로 고정되던 부분을 실제 `batch_run_id`의 Unit 번호로 분리했다. 기존 settled key는 수정하지 않는다.

`scripts/run_guarded_full_tile_gap_batch.py`는 기존 planner/orchestrator/evaluator를 연결한다. 기본 호출은 로컬 계획·고정·preflight만 수행한다. 실행에는 별도의 `--execute`가 필요하다. 준비 이후 원장 SHA가 달라지면 collector 호출 전에 중지하고, 부분 완료/실패일 때 완료 mosaic 재생성을 호출하지 않는다. 모두 완료된 경우에만 원본 SCL histogram 재검산 → mosaic 단일 재생성 → 기존 독립 raster validator 순서로 진행한다. 관측 안 된 부분을 모두 구름으로 분류하지 않고 CLOUD/SHADOW/NODATA/OUTSIDE_FOOTPRINT를 구분한다.

## 재현 명령

```powershell
python -X utf8 scripts/run_guarded_full_tile_gap_batch.py --output-dir evidence/unit370-data-20261124 --starting-mosaic evidence/integration/unit368-full-tile-batch-run-20261027/final-mosaics/province-year-scl-mosaic-manifest.json
python -X utf8 scripts/run_guarded_full_tile_gap_batch.py --output-dir evidence/unit370-data-20261124 --execute
```

위 실행은 one-shot이며 같은 output-dir을 덮어쓰거나 현재 실행 중에 다시 호출하지 않는다. 후속 batch는 새 evidence·Unit ID와 최신 mosaic pin으로 별도 계획해야 한다. 원장 pending·과거 실패 예약을 임의 환불하거나 원장을 새로 만들어 사용량을 우회하지 않는다.

## 시험과 증거

- planner/evaluator/orchestrator/full-tile collector 집중 회귀: **20 PASS /19.88초**.
- 준비 후 원장 drift가 collector 전에 차단됨, 부분/실패 batch가 mosaic를 생성하지 않음: **2 PASS /10.28초**.
- 모의시험은 `TESTED_SYNTHETIC`이며 실제 수신 성공·과학 정확도 증거와 구분한다.
- 상세 시험: `evidence/unit370-data-20261124/test-evidence.json`.
- 계획·승인·source pins·preflight·before 원장: 같은 evidence 디렉터리의 `plan/`, `batch-decision.json`, `execution-spec.json`, `preflight-before-execute.json`, `ledger-before.json`.
- 성공 시 개별 실제 report·완료: `run/batch-item-*-report.json`, `run/collection-completion.json`.
- 성공 시 최종 판정: `batch-evaluation.json`, `final-mosaics/province-year-scl-mosaic-manifest.json`, `result.json`.

## 인계와 서비스 영향

기존 학습용 annual-window-report·6밴드·패치 집계는 변경하지 않는다. 이번 신규 SCL은 sources의 고유 Unit370 디렉터리에 보존한다. API/UI 코드·실행 서버를 변경하지 않으며 새 evidence가 기존 서비스의 고정 Unit368 projection에 자동 반영됐다고 주장하지 않는다. Root가 후속 서비스 projection과 이해자료·발표·FAQ·INDEX·변경 이력을 완료된 증거에 연결한다.

현재 전체 프로젝트는 미완료다. 95%는 운영 권고이고 공식 인수기준이 아니다. 관측피복 확대만으로 승인 경계, 독립 정답·정확도, immutable 학습 dataset/split gate가 충족되지 않는다.
