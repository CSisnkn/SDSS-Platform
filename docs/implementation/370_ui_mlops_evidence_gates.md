# Unit 370 — MLOps UI 근거 구분·fail-closed 보강

## 1. 범위와 상태

2026-11-24 모델 학습·독립 검증·사람 승인·배포 흐름을 현재 UI와 API 계약으로 감사했다. 현재 `/v1/mlops/summary`에 없는 새 dataset candidate, KLHK 취득물, 학습 run을 추정해 연결하지 않았다. 이 작업은 UI 계약 보강이며 과학모델 학습 완료나 운영 배포 완료가 아니다.

소유 변경은 `frontend/src/ModelMlopsWorkspace.tsx`, `frontend/src/modelMlopsWorkspace.test.mjs`, 이 문서다. backend, full_tile, 공식 connector, CONTINUOUS_DEVELOPMENT, docs16/20, 이해자료는 수정하지 않았다. 공통 원장·이해자료 통합은 Root에 완료 근거를 인계한다.

## 2. 조사 근거

- `CONTINUOUS_DEVELOPMENT.md`의 Unit360–369 최신 원장
- `backend/app/mlops_router.py`: summary2.2, `model_evidence`, `actions`, `approval_evidence`, `retraining_readiness` 계약
- Unit360 요구 추적, Unit361 재학습 증거·Esri 계보 교정, Unit362 권위 경계·SCL mosaic, Unit363 임시 경계 pilot, Unit364 실패/Unit365 제한 batch, Unit366–367 full-tile 전략, Unit368 자동화·서비스, Unit369 공식 One Map/KLHK connector 기록

Unit368의 검증된 SCL 6타일 수집·관측 4.641155%는 당시 수집 inventory 증거다. 6밴드 학습 영상·전체 주 확보·독립 정확도·사람 승인·배포 완료로 전환할 수 없다. Unit369의 KLHK 조회 실패는 연결 대기이며 One Map·Esri·WorldCover를 KLHK 정답으로 대체하지 않는다. 원격 제공처를 다시 조회하거나 수집을 재실행하지 않았다.

## 3. 발견과 변경

1. 이전 UI는 `actions.retrain_allowed === true || training.action_allowed === true`처럼 구형 필드를 OR로 사용했다. 권위 actions가 false여도 구형 값이 true면 버튼을 열 수 있었다. 현재는 명시적 actions 허용과 필요한 실행 근거를 함께 요구한다. approval도 같은 방식으로 닫았다.
2. 독립 accuracy 숫자와 평균 F1/mIoU는 학습 실행·예측 검증·`metrics_verified:true`·`accuracy.status:verified`가 모두 있어야 표시한다. weak agreement 숫자가 있어도 독립 정확도로 승격하지 않는다. confidence도 verified 상태의 유한한 값만 표시한다.
3. 배포 근거 표시는 독립 검증·사람 승인·승격 허가·배포 실행이 모두 확인되어야 한다. 이 표시는 endpoint 건강 상태·실제 운영 배포 수신 확인을 대신하지 않는다.
4. 화면에 Sentinel 공간피복, KLHK 연차 참조, Dataset candidate, Training, Weak agreement, Independent accuracy, Human approval, Deployment를 각각 명시했다. 현재 API에 KLHK/weak agreement/candidate 결과 manifest 계약이 없으므로 그 부분은 미연결·차단으로 표시한다. dataset 동결은 기존 `dataset_freeze` 단계만 사용한다.
5. summary 조회 실패 시 근거 상태·허용 버튼·수치를 초기화하는 기존 fail-closed 경로를 유지했다. 고정 헤더도 모든 실행 근거가 영구적으로 없다고 단정하는 대신 단계별 근거 판정 안내로 바꿨다.

## 4. 계약·상태 해석

| UI 구분 | 사용하는 현재 근거 | 근거 없을 때 |
|---|---|---|
| Sentinel SCL 공간피복 | 기존 collection_automation | BLOCKED/미확인, 학습 영상이나 정답으로 간주하지 않음 |
| KLHK | 현재 summary 계약에 검증 manifest 미연결 | BLOCKED, 다른 소스로 대체하지 않음 |
| Candidate/동결 | retraining_readiness.stages.dataset_freeze | 후보 생성과 불변 dataset/split 적격 동결을 구분 |
| Training | model_evidence.training_executed | BLOCKED, 외부 담당의 미완료 실험 미반영 |
| Weak agreement | 현재 summary의 별도 측정 계약 없음 | 미측정, 독립 OA/F1/mIoU로 표시하지 않음 |
| Independent accuracy | 실행·예측·metrics_verified·accuracy verified | 지표 null/미측정, 승인 요청 차단 |
| Human approval | approval_evidence.human_approval_verified | HUMAN_APPROVAL_REQUIRED |
| Deployment | 독립 검증+사람 승인+promotion_authorized+deployment_executed | BLOCKED |

actions는 서버 허가를 더 엄격하게 소비한다. UI가 서버 차단을 풀거나 새 승인 상태를 생성하지 않는다. 실제 학습을 시작하려면 백엔드의 불변 dataset/split·누수·독립 holdout·승인 계약이 먼저 충족되어야 한다.

## 5. 시험

`node --test frontend/src/modelMlopsWorkspace.test.mjs`는 TSX의 실제 export 판정 함수를 TypeScript로 변환해 실행한다. React 컴포넌트를 가장한 별도 로직을 시험하지 않는다. 네트워크·학습·승인·배포는 실행하지 않는다.

- 명시적 actions=false와 구형 허용=true 충돌 시 차단
- Sentinel 수집·candidate·weak agreement0.99가 독립 검증을 만들지 않음
- 독립 검증과 사람 승인·승격·배포 각 근거 누락 시 배포 차단
- 응답 없음·잘못된 타입에서 실행/승인 허용 false
- 기존 화면·fail-closed·합성 실험 라벨 계약 유지

최종 시험·빌드 결과는 아래 실행 기록을 따른다. 양성 상태 입력도 **TESTED_SYNTHETIC** 계약 시험일 뿐 실자료 독립 정확도나 배포 증거가 아니다.

## 6. 서버 적용·브라우저·인계 한계

검사 시 기존 원장의 API8002/UI5174 listener를 찾지 못했고 실제 loopback HTTP 조회도 연결 실패(HTTP000)였다. 기존 active 작업을 중복 실행하지 않기 위해 서버를 시작·재시작하지 않았다. production build는 코드 산출물 검증이고 실제 서비스 적용·브라우저 검증은 별도다. 현재 브라우저 확인을 완료했다고 주장하지 않는다.

Root 인계: 이 문서·변경된 TSX·행동 시험·최종 빌드 결과를 이해 담당에게 전달해 쉬운 설명/대본/FAQ/INDEX/이력을 갱신해야 한다. web_ui는 docs/understanding를 직접 수정하지 않는다. 새 모델·데이터 산출물의 계약이 확정되면 별도 단위로 화면에 연결하고, 실제 서버 적용 후 8축 차단 상태·버튼·오류를 브라우저에서 확인해야 한다. 전체 프로젝트·10분 역할별 보고는 이 UI 단위 완료로 종료하지 않는다.

### 2026-11-24 실행 기록

최종 관련 프런트 시험은 5 PASS/0 FAIL, 4.8135047초다. git diff --check는 소유 코드·시험·문서 범위에서 종료0이다. 이 행동시험의 양성 상태는 TESTED_SYNTHETIC이고 실제 학습·독립 평가·승인·배포를 실행하지 않았다. API8002/UI5174는 HTTP000 연결 실패로 실행 서버 적용·실제 브라우저는 IMPLEMENTED_UNVERIFIED다. 현재 활성 data/ML 작업과 중복 배정하거나 원장·수집·모델을 변경하지 않았다.

production build도 종료0으로 완료했다. npm.cmd run build에서 TypeScript 통과·131모듈, Vite 번들 단계 3분2초다. dist/index.html0.43kB(gzip0.31), CSS255.05kB(gzip45.04), JS1,896.09kB(gzip534.77)이며 기존 큰 청크 경고만 남았다. 이는 정적 production 산출물 검증이고 실행 중 서버 적용·브라우저 검증이 아니다. 최종 변경 소유 파일은 TSX/해당 test/본370문서이며 생성된 dist 외 backend·데이터·원장·공식 connector·이해자료는 수정하지 않았다.
