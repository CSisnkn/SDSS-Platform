# 레거시 React 앱 공통 결과 등록·검토·조회 통합

- updated_at: 2026-11-25 KST
- source_commit: `UNCOMMITTED_WORKTREE`
- evidence_paths: `frontend/src/CommonResultReview.tsx`, `frontend/src/commonResultClient.ts`, `frontend/src/App.tsx`, `frontend/src/PlatformShell.tsx`, `frontend/src/catalogNavigation.ts`, `frontend/vite.config.ts`, `docs/implementation/common_result_react_integration.md`, `E:/SDSS-Platform2/artifacts/ui-continuity/react-results-5174.png`
- confidence: 코드·구현 문서·Root 검증 보고 대조
- status: 로컬 React/Vite/API/Edge 통합과 전체 라이브 클릭 `VERIFIED_REAL`; 라우팅 12 PASS `TESTED_SYNTHETIC`; 운영 배포·기관 인증은 별도

## 1. 쉬운 설명

### 한 문장 요약

기존 GeoAI React 화면의 **리포트 & RDTR** 메뉴에서 서로 다른 도메인의 고정 증거를 등록하고, 상세 근거와 차단 사유를 확인하며, 수정 요청·검토 완료 이력을 남길 수 있게 됐다.

기존 상위 메뉴 7개는 그대로다. 리포트 & RDTR의 기존 세 화면인 `보고서 작성`, `RDTR 공간계획`, `검토·승인 이력` 뒤에 네 번째 **공통 결과 검토**가 추가됐다. 직접 주소는 `#/reports/results`다.

이 기능은 “차단된 결과를 승인된 과학 결과로 바꾸는 화면”이 아니다. 예를 들어 KLHK 결과의 사람 검토를 완료해도 증거 상태 `BLOCKED`는 그대로 남는다. 검토자는 차단 사유를 확인하고 의견을 기록할 뿐, 기관 승인·독립 정확도·학습·배포를 자동 허용하지 않는다.

쉬운 비유로는 **서로 다른 부서의 결과를 받는 공통 접수대**와 같다. 접수대가 문서를 등록하고 검토 도장을 남길 수는 있지만, 토지피복 자료의 사용권이나 모델 정확도를 새로 만들어 주지는 않는다.

### 현재 성과와 한계

| 항목 | 현재 상태 |
|---|---|
| 7개 상위 메뉴와 기존 3개 리포트/RDTR 화면 보존 | `VERIFIED_REAL` 코드·실앱 통합 |
| 네 번째 공통 결과 검토 화면·직접 URL | `VERIFIED_REAL` |
| 5174 same-origin proxy 결과 10건 조회 | `VERIFIED_REAL` |
| 격리 SQLite에서 등록→수정 요청→검토 완료→새로고침 | `VERIFIED_REAL` |
| 검토 이력 2건 저장, KLHK evidence `BLOCKED` 유지 | `VERIFIED_REAL` |
| 라우팅 시험 12 PASS·Vite build 134 modules | `TESTED_SYNTHETIC` / build 검증 |
| 전체 라이브 Edge 클릭 전 구간 | `VERIFIED_REAL`; 기존 3탭→새 화면→10건→필터·증거→390px·새로고침, JS 오류 0 |
| 기관 인증·운영 승인·과학 정확도·학습·배포 | `BLOCKED` 또는 이 Gate 범위 밖 |

## 2. 이론적 배경

### 2.1 증거 상태와 사람 검토 상태의 분리

두 상태는 다른 질문에 답한다.

- `evidence_status`: 근거가 어떤 검증 수준에 있는가? (`VERIFIED_REAL`, `TESTED_SYNTHETIC`, `IMPLEMENTED_UNVERIFIED`, `BLOCKED`, `PLANNED`)
- `review_status`: 사람이 이 결과를 어떻게 검토했는가? (`PENDING`, `CHANGES_REQUESTED`, `ACCEPTED`)

따라서 `BLOCKED + ACCEPTED`가 가능하다. 이는 “차단 사실과 등록 내용을 사람이 검토했다”는 뜻이지, 과학적 사용이나 운영 배포가 승인됐다는 뜻이 아니다.

### 2.2 동일 출처 프록시

브라우저는 `5174`와 다른 포트의 API를 직접 부를 때 출처 정책과 API 보안 경계를 신경 써야 한다. 이 구현은 브라우저가 항상 현재 React origin의 `/api/common-results`를 호출하게 하고, Vite 개발 서버가 해당 경로만 Platform2의 `8014 /api/results`로 전달한다.

기존 `/api`, `/v1`, `/healthz` 등은 계속 원래 GeoAI API `8002`로 간다. 즉, 공통 결과 기능을 붙이기 위해 기존 API 전체를 교체하지 않았다.

### 2.3 낙관적 동시성 검토

검토 저장 시 화면이 알고 있는 `expected_revision`을 함께 보낸다. 다른 검토가 먼저 저장돼 revision이 달라지면 `REVIEW_CONFLICT`로 처리하고 최신 결과를 다시 읽는다. 이는 두 검토자가 서로의 결정을 조용히 덮어쓰는 일을 막는다.

### 2.4 고정 증거와 멱등 등록

화면은 서버가 제공한 고정 source만 등록한다. 같은 source와 같은 고정 내용은 같은 결과 ID로 돌아온다. UI가 임의 경로·SHA를 만들어 등록하지 않는다. 파일 SHA 일치는 동일성 근거이지 과학 정확도·라이선스·기관 승인의 증명은 아니다.

## 3. 코드·데이터 동작

### 3.1 현재 구조

```mermaid
flowchart LR
    U[사용자 · Edge] --> R[React 5174<br/>#/reports/results]
    R --> C[CommonResultReview]
    C --> P[/api/common-results]
    P -->|전용 rewrite| A[Platform2 8014<br/>/api/results]
    A --> G[(격리 또는 프로젝트 SQLite registry)]
    R --> E[기존 /api · /v1]
    E --> B[GeoAI API 8002]
    G --> C
```

### 3.2 코드 지도

| 파일 | 역할 |
|---|---|
| `frontend/src/CommonResultReview.tsx` | 목록·분야/검토상태 필터, 상세 증거·SHA·차단 사유, 등록, 수정 요청·검토 완료, revision 충돌 처리 |
| `frontend/src/commonResultClient.ts` | `/api/common-results` 목록·source·상세·등록·review HTTP 계약과 오류 변환 |
| `frontend/src/App.tsx` | step 31에서 공통 결과 화면을 렌더링하고 기존 화면 상태와 분리 |
| `frontend/src/PlatformShell.tsx` | 7번째 상위 메뉴의 네 번째 하위 화면으로 `공통 결과 검토` 추가 |
| `frontend/src/catalogNavigation.ts` | `COMMON_RESULT_STEP=31`, `#/reports/results` 왕복·정규화, dataset query 제거 |
| `frontend/vite.config.ts` | 결과 전용 local HTTP origin 검증과 `/api/common-results`→`/api/results` rewrite; 기존 8002 proxy 유지 |

### 3.3 입력 → 처리 → 출력

1. 화면이 `/api/common-results/sources`와 `/api/common-results?limit=100`을 요청한다.
2. 사용자는 분야와 `PENDING`·`CHANGES_REQUESTED`·`ACCEPTED`로 목록을 필터한다.
3. 결과를 선택하면 증거 파일 경로·SHA-256·byte, blocker, 검토 이력을 조회한다.
4. 고정 source를 등록하면 결과 원장이 같은 ID 또는 새 등록 결과를 반환한다.
5. 검토자 이름·내용과 `expected_revision`을 보내 수정 요청 또는 검토 완료를 append한다.
6. 충돌 시 최신 상세를 다시 읽고 사용자가 내용을 확인한 뒤 재제출하게 한다.
7. 새로고침 후에도 저장된 두 review event와 독립적인 evidence state를 다시 조회한다.

### 3.4 프록시와 보안 경계

`VITE_RESULTS_PROXY_TARGET`은 `http://127.0.0.1:<port>`, `http://localhost:<port>` 또는 loopback IPv6의 **origin만** 허용한다. 경로가 붙거나 외부 host·HTTPS가 들어오면 Vite 설정이 실패한다. 결과 전용 정규식 경로를 먼저 등록하고, 그 밖의 기존 `/api`와 `/v1`은 기존 `VITE_API_PROXY_TARGET`으로 보낸다.

이것은 개발 환경의 local proxy 안전장치다. 운영 인증·기관 사용자 identity·감사 서명·TLS 배포를 구현했다고 뜻하지 않는다. 화면의 검토자 이름은 로컬 입력값이다.

## 4. 테스트 증거

### 확인된 증거

| 시험/실행 | 결과 | 상태와 해석 |
|---|---:|---|
| React 5174 전용 proxy 조회 | 결과·source 10건, 기존 8002 API 동시 유지 | `VERIFIED_REAL` 로컬 통합 |
| 실제 React·Vite·결과 API·Edge + 격리 SQLite | 등록→수정 요청→검토 완료→새로고침/재조회 통과 | `VERIFIED_REAL` |
| review history | 2건 저장 | `VERIFIED_REAL`; 운영 기관 승인 아님 |
| KLHK evidence state | 검토 완료 뒤에도 `BLOCKED` 유지 | `VERIFIED_REAL` 상태 분리 |
| 실제 5174 전체 라이브 Edge | Dashboard의 Reports & RDTR→기존 3탭→공통 결과→10건→One Map 필터·증거 선택→390px·새로고침, JS 오류 0 | `VERIFIED_REAL` |
| 실제 프로젝트 원장 | 10건 모두 `PENDING` | `VERIFIED_REAL`; 격리 검토 이력을 운영 결정으로 복사하지 않음 |
| `catalogNavigation.test.mjs` | 12 PASS | `TESTED_SYNTHETIC`; URL·기존 경로 회귀 계약 |
| 기존 frontend Node 전체 회귀 | 352 PASS | 기존 화면 포함 회귀 검증 |
| TypeScript `noEmit` | PASS | 정적 타입 검증 |
| Vite production build | 134 modules | build 성공; 운영 배포 증거 아님 |

### 검증 범위 밖

- 격리 SQLite 검토 이력은 프로젝트 운영기관의 결정이 아니다.
- Vite 개발 proxy 동작은 운영 reverse proxy·인증·TLS·가용성 검증이 아니다.
- UI에서 `ACCEPTED`를 선택해도 KLHK 공식 23-class, 라이선스, 독립 ground truth, 모델 학습·배포 blocker는 해제되지 않는다.
- WorldCover 2021은 다른 연도의 정답이 아니며 weak agreement와 independent accuracy를 분리한다.

## 5. 발표 스크립트

### 1분 설명

“기존 React 앱의 리포트 & RDTR 메뉴에 공통 결과 검토 화면을 추가했습니다. 사용자는 고정 증거를 등록하고 SHA와 차단 사유를 본 뒤 수정 요청이나 검토 완료 이력을 남길 수 있습니다. 실제 5174 앱에서 기존 세 탭과 새 화면, 결과 10건, One Map 필터·증거 선택, 390픽셀 반응형과 새로고침을 확인했고 JavaScript 오류는 0이었습니다. 별도 격리 원장에서는 두 번의 검토 이력을 확인했지만 KLHK의 BLOCKED 상태는 유지됐습니다. 기관 승인·학습·배포는 실행하지 않았습니다.”

### 5분 설명

1. 기존 상위 7개 메뉴와 리포트/RDTR 세 화면을 유지하고 네 번째 공통 결과 화면만 추가했다.
2. 직접 URL은 `#/reports/results`이며 잘못된 dataset query를 결과 화면에 전달하지 않는다.
3. React는 same-origin `/api/common-results`만 호출한다.
4. Vite는 그 경로만 Platform2 `8014 /api/results`로 rewrite하고 기존 API는 계속 `8002`로 보낸다.
5. 사용자는 결과 목록·필터·상세 증거·SHA·blocker·검토 이력을 확인한다.
6. 수정 요청과 검토 완료는 revision으로 누적되며 충돌 시 최신 상태를 다시 읽는다.
7. 실제 격리 SQLite와 Edge에서 두 검토 이력·새로고침을 확인했고 KLHK evidence는 계속 `BLOCKED`였다.
8. 실제 5174 전체 클릭은 기존 3탭 보존, 10건 조회, One Map 필터·증거, 390px·새로고침, JS 오류 0을 확인했다.
9. 라우팅 12 PASS, 기존 frontend Node 회귀 352 PASS, TypeScript noEmit, 134-module build를 통과했지만 과학 정확도·운영 배포 증거는 아니다.
10. 다음 Gate는 운영 인증·감사 identity, reverse proxy·공용 registry 운영 전환이다.

### 발표 슬라이드 제목

1. 기존 7개 메뉴를 유지한 공통 결과 접수대
2. evidence status와 review status의 분리
3. 5174 → 8014 전용 proxy, 기존 8002 공존
4. 실제 Edge 격리 원장 검증과 남은 운영 Gate

## 6. Q&A

**Q. 검토 완료를 누르면 BLOCKED 결과가 승인됩니까?**

아니다. 사람의 `ACCEPTED`와 evidence `BLOCKED`는 독립이다. 실제 검증에서도 KLHK는 검토 이력 두 건 뒤에도 `BLOCKED`였다.

**Q. 기존 GeoAI API 8002를 Platform2 8014로 교체했습니까?**

아니다. `/api/common-results`만 8014로 전달한다. 기존 `/api`, `/v1` 등은 계속 8002를 사용한다.

**Q. 브라우저에서 8014를 직접 호출합니까?**

아니다. 브라우저는 현재 5174 origin의 `/api/common-results`를 호출하고 Vite가 local 8014로 rewrite한다.

**Q. 실제 검토 이력이 저장됐습니까?**

예. 격리 SQLite에서 수정 요청과 검토 완료 두 event를 저장하고 새로고침 뒤 다시 읽었다. 다만 운영기관의 공식 승인 DB는 아니다.

**Q. 동시에 두 사람이 검토하면 앞선 내용이 사라집니까?**

revision이 다르면 충돌로 처리하고 최신 결과를 다시 불러온다. 사용자가 최신 이력을 확인한 뒤 다시 제출해야 한다.

**Q. 10건 조회는 10개 분석을 새로 실행했다는 뜻입니까?**

아니다. Platform2 결과 원장에 등록된 결과·source를 조회한 것이다. 이 React Gate가 수집·학습·배포를 실행하지 않는다.

**Q. build 134 modules이면 운영 배포가 끝났습니까?**

아니다. production bundle 생성 성공이다. 운영 reverse proxy, 인증, TLS, 복구와 가용성은 별도 검증 대상이다.

**Q. 전체 라이브 클릭도 끝났습니까?**

예. 5174 대시보드에서 Reports & RDTR, 기존 3탭, 새 공통 결과, 10건, One Map 필터·증거 선택, 390px 반응형, 새로고침까지 확인했고 JavaScript 오류는 0이었다. 다만 운영 배포나 과학 정확도 검증은 아니다.

**Q. WorldCover 또는 KLHK 일치도가 독립 정확도입니까?**

아니다. WorldCover 2021은 타 연도 정답이 아니며 기관 참조와의 weak agreement와 독립 현장 정확도를 분리한다.
