# 기존 React 앱의 공통 결과 등록·검토·조회

**리포트 & RDTR → 공통 결과 검토**를 열거나 `http://127.0.0.1:5174/#/reports/results`로 이동한다. React 앱의 기존 상위 메뉴 7개와 리포트의 보고서 작성, RDTR 공간계획, 검토·승인 이력 경로를 사용한다. 공통 결과 검토는 네 번째 탭이다.

## 화면과 계약

- 왼쪽 목록에서 분야와 검토 상태를 선택한다. 항목을 누르면 결과의 증거 파일, SHA-256, 차단 사유, 검토 이력을 조회한다.
- **고정 증거 등록**에서 서버가 제공한 출처를 선택해 결과를 등록한다. 같은 출처와 같은 고정 내용의 재등록은 같은 결과 ID를 반환한다.
- **수정 요청**과 **검토 완료**는 이름과 의견을 결과 원장에 기록한다. 검토 버전 충돌 시 최신 이력을 다시 가져오며 다시 제출하기 전에 그 기록을 확인한다. 증거 검증 상태와 사람 검토 상태는 독립이다.

| React 동일 출처 요청 | Platform2 결과 API |
| --- | --- |
| `GET /api/common-results` | `GET /api/results` |
| `GET /api/common-results/sources` | `GET /api/results/sources` |
| `POST /api/common-results` | `POST /api/results` |
| `GET /api/common-results/{id}` | `GET /api/results/{id}` |
| `POST /api/common-results/{id}/reviews` | `POST /api/results/{id}/reviews` |

Vite의 전용 경로만 Platform2 결과 API로 전달한다. 기존 `/api`와 `/v1`은 GeoAI–MLOps–SDSS API에 연결한다. 결과 API의 loopback·동일 출처 검사를 적용하고, 검토는 Platform2의 `data/curated/results/registry.sqlite3`에 저장한다. 로컬 검토자 이름은 입력값이며 기관 인증과 운영 승인에는 별도 연계가 필요하다.

## 로컬 실행

GeoAI–MLOps–SDSS 저장소에서 `scripts/start-api.ps1 -Port 8002`로 기존 API를 연다. SDSS-Platform2에서는 `python -X utf8 -m uvicorn services.api.app:app --host 127.0.0.1 --port 8014`로 결과 API를 연다. React 실행 환경은 다음과 같다.

```powershell
Set-Location frontend
$env:VITE_API_PROXY_TARGET = 'http://127.0.0.1:8002'
$env:VITE_RESULTS_PROXY_TARGET = 'http://127.0.0.1:8014'
$env:VITE_FIXTURE_MODE = 'false'
npm run dev -- --port 5174 --strictPort
```

## 검증 근거

- `VERIFIED_REAL` 5174의 전용 경로에서 실제 원장의 결과 및 출처 10건과 기존 8002 `/api/health` 응답을 확인했다.
- `VERIFIED_REAL` 실제 5174의 Edge에서 상위 메뉴 7개를 확인하고 Reports & RDTR → 보고서 작성 → RDTR 공간계획 → 검토·승인 이력 → 공통 결과 검토 순서로 눌렀다. 공통 결과 10건, One Map 필터와 상세 근거, 390px 및 새로고침을 확인했다. 실제 원장의 10건은 모두 검토 대기다.
- `VERIFIED_REAL` 실제 React·Vite·FastAPI와 격리 SQLite 원장을 연결해 Edge에서 고정 증거 등록, 수정 요청, 검토 완료, 새로고침 후 이력 재조회를 확인했다. 검토 이벤트 두 건을 저장했고 KLHK 증거 상태는 `BLOCKED`로 유지됐다.
- `TESTED_SYNTHETIC` 저장소 루트에서 프론트엔드 Node 회귀 352건을 통과했다. 그중 라우팅 시험은 12건이다. TypeScript 검사와 Vite 빌드도 통과했다.
