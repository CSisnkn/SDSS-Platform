# Unit370 — 실제 고정 원본의 파생 학습 후보와 평가·배포 차단

기준일: 2026-11-24. 담당: ml_pipeline. 기존 ML·수집·MLOps API를 재작성하지 않고 새 내부 CLI/계약을 추가했다. `CONTINUOUS_DEVELOPMENT.md`와 Unit360~369를 우선 읽었다. 전체 개발 완료나 모델 배포 완료를 뜻하지 않는다.

## 1. 출처와 인정 범위

- Unit360의 fail-closed 교정: 기존 원본 1,779행/적격 1,407, 원본 scene split conflict 1, 클래스 불균형과 baseline 미고정 상태를 출발점으로 삼았다. 과거 `ready=true`, 고정 OA/F1/mIoU, 합성 prediction·confidence를 현재 성과로 재사용하지 않는다.
- Unit361~368의 SCL full-tile와 1km observed/cause mosaic는 관측공백 inventory다. 원본 DN 6밴드·같은 해 라벨·외부 품질 마스크로 구성된 학습 패치가 아니며 학습 개수에 더하지 않는다. GISTARU 생략 결정이나 BIG 임시 경계도 독립 정답·통계 승인으로 확장하지 않는다.
- Unit369의 One Map 경계/RTRWP와 KLHK 연차 참조는 역할이 다르다. KLHK 다운로드·23개 클래스 스키마·사용조건·독립성이 미확인된 상태에서 Esri 대체 정답이나 독립 현장 정답으로 사용하지 않는다.
- data_pipeline과 협의하여 신규 SCL 수집은 별도 고유 디렉터리만 사용하고 기존 6밴드 source manifest를 수정하지 않음을 확인했다. 그 실행 중 manifest나 새 수집물은 이번 후보에 읽거나 혼합하지 않는다.

고정 입력은 `data/first-group-training-esri-v1/annual-window-report.json`, 69,564,847B, SHA256 `0c149628ccfa916ee976e561c5da05f9ccc810cbeab7d233a05b9bc7eff54658`이다. 기존 1,095개 후보의 lineage source SHA는 `cdc374...`로 이 원본과 다르므로 기존 후보/QA를 새 원본의 준비성 증거로 간주하지 않는다. 기존 파일은 그대로 보존한다.

## 2. 구현 순서와 파일 소유권

1. `backend/app/ml/unit370_training.py`에 source SHA/크기/수집 상태 검사, byte snapshot pin, 기존 split planner 재사용과 실제 파일 readiness 재검사를 연결했다.
2. `scripts/unit370_ml_candidate.py`는 명시적 source/SHA/새 출력 디렉터리를 요구한다. 기본 동작은 QA뿐이며 학습은 `--execute-smoke`와 정식 readiness 통과가 모두 필요하다.
3. `tests/test_unit370_ml_training.py`는 pin 변조/덮어쓰기/진행 중·합성 원본 거부, 원본 scene 누출 배제, QA 중 source drift, gate 실패 시 학습 호출 0, CPU budget과 weak/independent 의미 분리를 검증한다.

기존 `mlops_router.py`, frontend, full_tile 모듈, official connector, 수집 원장, 운영 모델·catalog는 수정하지 않았다. 내부 CLI/증거만 추가하므로 이번 단계의 UI 동작 변경은 없다. 새 결과를 기존 MLOps API에 자동 등록·게시하지 않는다. root에게 완료 코드·시험·실제 QA를 전달하여 이해 담당의 설명/FAQ/INDEX 갱신을 요청한다. 이 작업자는 소유권 밖 `docs/understanding`을 편집하지 않는다.

## 3. 고정 후보와 누출 방지

출력은 `data/unit370-ml-20261124/`다. source.json은 원본 byte 복사이고 SHA가 같아야 한다. 기존 출력 덮어쓰기를 금지하며 새 후보·계획·정책·readiness·report를 각각 남긴다. 이는 응용 프로그램 수준의 hash pin/append-only 계약이며 OS WORM, 기관 권위 인증, 전역 immutable Registry 또는 DB 트랜잭션을 의미하지 않는다.

기존 `split_planning.plan_split_repair()`의 test→val→train 고정 우선순위를 그대로 사용했다. 클래스/성능을 보지 않고 같은 scene/source group/기록된 image hash component를 한 split에만 남긴다. 원본 행의 split/라벨/통계를 재배정하거나 변경하지 않는다. 새로운 파생 후보에서 충돌 행을 제외한다.

실제 source metadata 계획 결과는 다음과 같다. 이는 계획 단계이며 raster QA 통과를 미리 선언하지 않는다.

- source 1,779행 → candidate 1,763행(16개 행 제외)
- 원본 적격 선언: train865/val292/test250, 총1,407
- 파생 적격 예상: train865/val276/test250, 총1,391
- 충돌 scene: `S2A_MSIL2A_20210812T025551_R032_T48MXT_20210812T132431`
- test를 보존하고 Banten val 원본 indexes288~303을 제외; 36개 주·연도 조합은 유지
- 파생 버전: `split-repair-v1-36fd1f3d6b56966b`

## 4. 실제 학습·독립 평가 계약

`readiness.assess()`의 기존 기준을 완화하지 않는다. 실제 image/label/quality·XML/scale-offset·hash·grid·공간 중첩·분류 의미·분포를 검사한다. 1,000~3,000개, train600/val100/test100, 학습 주별50개/공간32곳, 주요 클래스0.5%/기여패치5개/단일지배90% 기준을 그대로 적용한다. 전체 검증 파일을 학습 직전 다시 해시 확인한다.

실제 readiness가 통과한 경우에만 선택적 CPU smoke가 가능하다. epoch1~2, batch1, CPU thread2, 호출 시간120초 이하로 제한하며 기존 train_model의 체크포인트·마지막 완료 epoch 재개 semantics를 사용한다. 중단된 run이나 0개 완료 epoch를 완료 모델/독립 성능으로 표시하지 않는다. 과거 checkpoint를 덮지 않는다.

120초는 기존 train_model의 배치 경계에서 확인하는 학습·평가 연산 예산이다. source pin, 실제 파일 QA, NPZ 준비 및 초기 검증 시간은 별도이며 전체 CLI의 OS 강제 종료 timeout은 아니다. 한 배치가 끝나는 시간만큼 예산을 초과할 수 있음을 함께 기록한다.

결과 `metric_kind`는 `weak_label_agreement`다. 실제 학습이 실행되더라도 Esri 라벨 test 수치는 참조제품 일치도이고 독립 현장 OA/F1/mIoU가 아니다. `independent_reference_gate()`는 평가 계획의 전문가/출처/holdout/기준 참조를 검사할 뿐 독립성 자체를 공인하지 않는다. Esri/WC/DW/KLHK/OneMap/합성을 boolean 하나로 독립 정답으로 바꾸는 요청을 거부한다. 현재 독립 라벨이 없으므로 independent OA/F1/mIoU는 null, scientific_accuracy_validated=false, promotion/deployment=false다.

## 5. 실행 명령과 검증 증거

```powershell
python -B scripts/unit370_ml_candidate.py --source first-group-training-esri-v1/annual-window-report.json --source-sha256 0c149628ccfa916ee976e561c5da05f9ccc810cbeab7d233a05b9bc7eff54658 --output unit370-ml-20261124
python -B -m unittest discover -s tests -p test_unit370_ml_training.py -v
```

신규 9개 계약시험은 최종 1.835초에 PASS했다. positive training adapter 시험은 mock이며 실제 데이터 학습 성과로 세지 않는다. full source/candidate 파일 QA는 위 CLI의 새 출력에 보존하며 결과는 아래 후속 기록을 따른다. 원래 readiness·후보·원본 파일을 덮지 않는다.

## 6. 후속 Gate

클래스 gate가 실패하면 임계값을 낮추거나 클래스 코드를 제거하는 대신 같은 split의 실제 희귀 클래스 공간·동년 참조·라벨 QA를 보충해야 한다. 경계 승인, 참조자료 독립성, 모델 비교, confidence calibration, 사람 승인, 운영 배포/rollback은 별도 Gate다. 내부 smoke 허용은 Production 승인이나 기관 검수를 대체하지 않는다.

## 7. 실제 재QA 완료 결과

전체 실제 image/label/quality raster 및 제품 보정 근거를 검사하고 검증 파일 해시를 재확인했다. CLI는 종료0이며 상태는 `QA_COMPLETED_TRAINING_BLOCKED`다. 적격1,391개(865/276/250), 36/36셀, 학습 주 고유 공간56/91/85/83개를 확인했다. source-group와 실제 공간 검사에서 지역 holdout을 가로지르는 conflict 차단 사유는 남지 않았다. 형식·정합·SHA·제품 보정·지역연도·수량 기준을 통과했지만 다음 세 가지 클래스 차단 사유를 보존했다.

| split | bare 픽셀 | bare 비율 | 256픽셀 이상 포함된 패치 | 결과 |
|---|---:|---:|---:|---|
| train | 2,562 | 0.004647% | 1 | 0.5% 및 5개 미달 |
| validation | 2,998 | 0.016865% | 2 | 0.5% 및 5개 미달 |
| test | 1,025 | 0.006307% | 0 | 0.5% 및 5개 미달 |

세 차단 코드는 `REFERENCE_CLASS_IMBALANCE`이며 상세 이유는 `class7_pixel_ratio`, `class7_patch_representation`이다. 다른 필수 클래스·단일 지배 비율은 현재 개발 정책을 충족했다. 이 수치는 실제 참조라벨 분포이지 모델 예측이나 정확도가 아니다. 학습0/완료epoch0/checkpoint null/weak-label test metrics null/independent OA·F1·mIoU null/등록0/승격·배포false다. 실패한 gate를 우회한 실제 CPU smoke는 수행하지 않았다.

| 실제 산출물 | SHA256 |
|---|---|
| `source.json` | `0c149628ccfa916ee976e561c5da05f9ccc810cbeab7d233a05b9bc7eff54658` |
| `candidate.json` | `af64dee1274f7ccf125a8941c89f5ac68c1cb23348e8b7ab560b35e09a61b080` |
| `readiness.json` | `152c56a16d896ff8bba1977160216ecf4c0c0566ef2f4b9a6c688f8a20d59d7c` |
| 실제 QA `report.json` | `6e6a1d26a6554339c850a025e6df03e2eebf7471a0c873e175e4fcaf10caa1ef` |

위 경로는 모두 `data/unit370-ml-20261124/` 아래다. `handoff.json`은 이 파일들의 해시에 결속된 기계 판정용 인계 요약이다. 장기 QA 실행의 원래 report는 당시의 상세 `independent_evaluation` 객체를 보존하고, 인계 요약에서는 독립평가 boolean false와 독립 metrics null을 명시했다. 최신 CLI는 boolean과 `independent_reference_review` 상세를 분리하여 새 report를 쓰며 기존 증거는 소급 수정하지 않는다. `write_handoff()`의 후보 변경·출력 덮어쓰기 거부도 신규 시험으로 검증했다.
