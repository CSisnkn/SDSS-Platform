# Unit371 데이터 — Unit370 기준 다음 고유 SCL full-tile batch

## 최종 결과 — 2026-11-24 19:08:25 KST

명시 실행은 exit0으로 종료했다. **6/6 실제 수집·SCL QA·단일 mosaic·독립 validator PASS**이며 상태는 `BATCH_QA_AND_FINAL_MOSAIC_VERIFIED_MORE_GAPS_REMAIN`이다. 사용자 후속 지시에 따라 **Unit371에서 종료하며 다음 batch를 자동 시작하지 않는다.** 다른 프로젝트 경로·데이터와 혼합하지 않았다.

| province-year | 전체 타일 clear % | Range B | 정산 B | 경계 내1km observed 전→후 | gap 전→후 |
|---|---:|---:|---:|---:|---:|
|South Sulawesi2022|97.0362|584,019|584,419|353→1,087|44,979→44,245|
|West Java2025|97.0988|1,983,458|1,983,458|179→11,670|36,896→25,405|
|Southeast Sulawesi2025|97.4270|543,091|543,091|232→3,034|35,221→32,419|
|Gorontalo2022|80.2242|1,196,246|1,196,246|262→2,113|11,740→9,889|
|Banten2024|84.7863|471,154|471,154|369→2,627|9,001→6,743|
|South Sulawesi2020|98.7345|522,525|522,525|405→1,336|44,927→43,996|

- 실제 Range본문 **5,300,493B**, 계측 메타데이터400B 포함 정산 **5,300,893B**. 예약384MiB를 실제 수신량으로 주장하지 않는다.
- 오류0·HTTP429 0. 잔여예산 **1,685,992,536B**. 기존 historical pin·과거 pending2건 보존, rate-limit false.
- observed **66,573→86,640 (+20,067)**, 관측률 **5.925089→7.711080%**, gap **1,057,005→1,036,938**.
- 최종 원인 CLOUD3,164 /SHADOW2,016 /NODATA4,451 /OUTSIDE_FOOTPRINT1,027,307. NoData와 미수집 footprint를 구름으로 합치지 않았다.
- **145고유SCL·36셀·72TIFF**, pin/동일격자/EPSG:6933/domain/경계밖0/gap 전수원인 독립 validator PASS.
- 최종 mosaic SHA **`ed6a38c81e8020bd7e2d0a408aab5618eace901096895f9044dc361a68ace7d6`**.
- 최종 ledger SHA **`8e98e9ba033f015e4e289860166b87f67d81a10e12fee66c9b45481296caa44a`**.
- 수집 실행 프로세스0·execution lock 없음 확인. 이후 batch 미시작.
- 기존 학습 manifest SHA **`0c149628ccfa916ee976e561c5da05f9ccc810cbeab7d233a05b9bc7eff54658`** 불변. 6밴드 패치 추가0, 학습·승격·배포 각각0.

실제 검증은 `result.json`, `batch-evaluation.json`, `per-cell-gains.json`, `post-collection-integrity.json`에 남겼다. 독립 validator는 이 관측 inventory의 로컬 무결성을 확인한 것이며, BIG 경계 승인·원본20m 전수 통계 승인·토지피복 독립 정확도를 뜻하지 않는다. 전체 관측공백 해소는 미완료다.

## 범위와 시작 pin

사용자의 지속 관측공백 보완 지시에 따라 Unit370의 완료 산출물을 시작점으로 최대6건을 계획·preflight·명시 실행한다. **SCL-only 관측 inventory**이며 학습용 6밴드·패치 확보, 참조 정답 수집, 학습·승격·배포가 아니다. KLHK/One Map 커넥터와 기관 원본, 기존 학습용 annual manifest를 수정하지 않는다.

- 시작 mosaic: `evidence/unit370-data-20261124/final-mosaics/province-year-scl-mosaic-manifest.json`
- mosaic SHA: `f2d3796ef6aa09a98f7f8021fae654ec59fc85335b7ee2deabdea87f3d62719e`
- 시작 observed66,573 /5.925089%, gap1,057,005, 139고유SCL.
- 시작 ledger SHA: `a789c62f02b58252c6ec4dae9ea5ecd51c9c5963282a9fd8481de4e08b19e995`
- 원장 잔액1,691,293,429B, 디스크 여유1,967,463,215,104B, collector0·execution lock 없음·rate-limit false를 실행 전 확인했다.
- BIG 경계 SHA `233c034c0b6a777799b14ab5451afedc3ece9abbe836b28e59292a18f4c2a423` 유지. 법적 현행성·기관·통계 승인은 대기 중이다.

## 후보와 안전계약

기존 실물 full-tile15건(과거9+Unit370의6)의 SHA를 고정한 history를 만들고 제외했다. 새6건은 기존 scene 중복0·기존 province-year 중복0·batch 내 셀 중복0이다. `selection-integrity.json`에 검산을 남겼다.

| 순번 | province-year | 시작 gap | MGRS |
|---|---|---:|---|
|1|South Sulawesi2022|44,979|50MQU|
|2|West Java2025|36,896|48MYT|
|3|Southeast Sulawesi2025|35,221|51MUQ|
|4|Gorontalo2022|11,740|51NWA|
|5|Banten2024|9,001|48MWT|
|6|South Sulawesi2020|44,927|50MQU|

타일당64MiB·전체384MiB 예약 상한, 기존 전역 추가4GiB 원장을 유지한다. 순차 실행이며 첫 실패·429·예산/디스크/lock 이상에 중지한다. 부분 실패면 완료 mosaic 평가를 호출하지 않고 증거와 보수적 정산을 보존한다. 기존 pending2건을 삭제하거나 환불하지 않는다.

## 실제 호출

```powershell
python -X utf8 scripts/run_guarded_full_tile_gap_batch.py --output-dir evidence/unit371-data-20261124 --starting-mosaic evidence/unit370-data-20261124/final-mosaics/province-year-scl-mosaic-manifest.json --batch-run-id unit371-fulltile-batch
python -X utf8 scripts/run_guarded_full_tile_gap_batch.py --output-dir evidence/unit371-data-20261124 --execute
```

첫 명령은 네트워크 없는 계획·source pin·승인 artifact·preflight이며 `PREFLIGHT_READY`를 확인했다. 두 번째 명령이 실제 취득이다. 실행 중 같은 명령을 중복 호출하지 않는다. 실행 전 원장 pin이 바뀌면 기존 안전 실행기가 중지한다.

## 검증·인계

이번 batch에는 코드 변경이 없다. 실행기·planner·orchestrator·evaluator의 Unit370 회귀22PASS 근거를 재사용하며 새 시험 실행으로 표현하지 않는다. 실제 취득의 인정 근거는 이번 디렉터리의 개별 report·완료·mosaic·독립validator 결과다.

`evidence/unit371-data-20261124/` 아래 `plan/`, `batch-decision.json`, `preflight-before-execute.json`, `execution-spec.json`, `ledger-before.json`, `selection-integrity.json`이 계획·실행 전 증거다. 성공 후 `run/collection-completion.json`, `batch-evaluation.json`, `result.json`, `final-mosaics/`가 실제 완료 증거다.

원격 수집이 정상 종료된 때만 SCL histogram QA→1km mosaic 단일 재생성→72TIFF pin/grid/EPSG:6933/domain/경계밖0/gap 전수 분류 독립검사를 수행한다. NoData를 cloud로 합치지 않는다. 전체 타일 clear 비율은 경계 내 주 관측률과 다르다.

API/UI와 실행 서버는 변경하지 않는다. 새 수치가 기존 서비스에 자동 적용됐다고 표현하지 않는다. 완료 후 Root에게 이해자료·서비스 projection 인계를 보낸다. 95%는 운영 권고이며 공식 인수기준이 아니고, 학습 승인과 독립 정확도는 계속 별도 Gate다.
