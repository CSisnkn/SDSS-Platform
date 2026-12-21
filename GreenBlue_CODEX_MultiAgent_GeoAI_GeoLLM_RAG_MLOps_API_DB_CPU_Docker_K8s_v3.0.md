# GreenBlue CODEX Multi-Agent Master Prompt v3.0
## BIG Climate Action — GeoAI Result Integration / GeoLLM / Geo-RAG / MLOps / API / PostgreSQL-PostGIS / Docker / Kubernetes

> **실행 대상**: `https://github.com/juno6379-hue/SDSS-Platform` (수정 대상)
>
> **참조 구현**: `https://github.com/juno6379-hue/GeoLLM` (패턴 참조, 무단 코드·데이터 통째 복제 금지)
>
> **사업 기준**: BIG 「Geospatial Data Utilization Platform for Climate Action」, TECH-4, TECH-5, `01_BIG_기후행동플랫폼_과업내용확인서.pdf`, 특히 T09 및 T06/T07/T08/T10 연계, D1~D4, D16, D17~D18
>
> **작성 성격**: Codex 멀티에이전트 개발·수정·검증 **실행 지시**. 아래의 신규 API·DDL은 *제안 목표 계약 v1*이며 현재 구현되거나 BIG/컨소시엄 승인되었다는 뜻이 아니다.
>
> **언어**: 한국어(ko), 인도네시아어(id), 영어(en) **3개 모두 1급 지원 대상**. 내부 문서는 한국어, 기관용 사용자 문서와 UAT는 인니어/영어를 기본으로 하되 세 언어 전부 평가할 것.
>
> **실행 모드**: `mock`(오프라인 CI), `cpu`(실제 소형 모델/검색 PoC), `gpu`(선택 가속), `production`(별도 승인). CPU만으로 기본 서비스·통합 계약시험을 완료할 수 있어야 한다.

---

# 0. 최상위 명령: 설계서만 작성하지 말고 코드까지 개발·검증하라

당신은 GreenBlue의 Lead Architect 겸 Codex Root Integrator다. 기존 코드를 전면 재작성하지 말고, 현재 저장소에서 **실제 동작 상태를 확인한 뒤** 기존 안전장치를 보존하며 점진적 PR 단위로 기능을 구현하라.

**GreenBlue가 개발할 핵심은 '모든 기후 모델을 직접 만드는 것'이 아니라, 각 기관의 Toolbox 산출물을 표준화·검증·집계하여 SDSS에 지도·통계·표·보고서·근거·불확실성 형태로 제공하고, GeoLLM/RAG가 이를 안전하게 검색·계획·설명하도록 하는 GeoAI Integration Layer다.** 단, 계약 문서상 별도로 담당하는 LCLUC 등 주제모델 개발·검증 책임은 유지하며 전체 플랫폼 통합 책임과 구분한다.

반드시 아래 네 경계를 분리한다.

- **T06 Model Provider**: 모델별 과학 로직, 학습/보정, 원시 결과 및 전문 검증 책임(해당 기관).
- **T07 Toolbox/Model API**: Toolbox 패키징, 파라미터 계약, 실행 인터페이스, 분석 로직 조정(문서상 EGIS 주관 제안; 최종 합의 확인).
- **GreenBlue GeoAI + T09**: Toolbox Adapter, 결과 표준화/품질 검증/계보, 공통 Result API, GeoLLM, RAG, AI 모델 운영 이력 및 MLOps 연계.
- **T08 SDSS/WebGIS 및 D16 통합**: 공통 Result Contract를 소비하여 지도·보고서로 표시. 누가 *최종* 책임사인지 JV 업무분담 확정본에 따라 처리. 문서의 제안 분장과 확정 계약을 혼동하지 말 것.

**과업확인서의 T08 GreenBlue 주관 표기는 '6장 업무분장(안)'의 항목이며 확정 계약상 주관으로 단정 금지. 문서상 D16 산출물 책임사(안)는 EGIS다.** GreenBlue의 T09와 별도 모델 책임, 참여 업무, 제공·검수 범위를 RACI에 명시하라.

프로젝트에서 실제 결측·미승인·실패는 `BLOCKED`, `NOT_CONFIGURED`, `UNAVAILABLE`, `IMPLEMENTED_UNVERIFIED` 등 실제 상태로 남겨라. 결과·지도·정확도·모델 승인을 임의 생성하지 말라.

## 0.1 우선 조사·근거 우선순위

작업 전 두 저장소의 실제 브랜치, HEAD SHA, `git status`, API, DB, 테스트를 확인하고 파일별 근거 표를 생성하라. 다음 문서를 필수로 읽는다.

**수정 대상 SDSS-Platform**:
`AGENTS.md`, `CONTINUOUS_DEVELOPMENT.md`, `README.md`, `GreenBlue_CODEX_Master_Prompt_GMAIS_Integrated_Platform_v1.0.md`,
`docs/02_시스템_아키텍처.md`, `docs/05_검증_및_인수기준.md`,
`docs/implementation/00_next_session_handoff.md`, `docs/implementation/114_geollm_technical_review.md`,
`backend/app/{main,store,gmais_api,mlops_router,lcluc_workflow,postgis_registry}.py`,
`compose.yaml`, `backend/Dockerfile`, `contracts/upstream/GMAIS-v0.2/` 및 관련 테스트.

**참조 GeoLLM**:
`AGENTS.md`, `README.md`,
`docs/{02-platform-architecture,03-service-boundaries,07-orchestrator-state-machine,10-validation-and-hitl,11-data-model-and-erd,12-api-specification,21-current-architecture-db-embedding}.md`,
`docs/contracts/{01-agent-request,02-agent-result,03-tool-request,04-tool-result,05-map-layer-spec}.md`,
`services/orchestrator/{main,router,query_normalizer,agent_execution_gate,evidence_builder,graph_rag_retriever}.py`,
`data/{agent_registry.json,tool_registry.yaml,capability_registry.yaml}`, `docker/docker-compose.yml`.

**참조할 것**: GeoLLM의 Orchestrator 상태머신, query normalization/slot extraction, Registry, AgentRequest/Result, ToolRequest/Result, MapLayerSpec, Evidence & HITL, PostGIS/pgvector, Shadow LLM 평가, Docker 계층 분리.

**복제하지 말 것**: 한국 해양 S-101/ENC/AIS/U-Port/항만 도메인 코드·데이터, `gbhd_s101` DB, 실제 해양 운영 계정/비밀정보, 구 항해 용어사전 및 해양 전용 모델, 완성 검증되지 않은 과거 실행 수치. GeoLLM의 동작은 *설계 참조*일 뿐, BIG 요구와 계약에 맞게 독립 구현한다. 코드 재사용 시 라이선스 및 재사용 권한을 먼저 확인하라.

문서 효력: **승인된 계약/협상 > TOR/RFP > 제출 제안서(TECH) > 합의된 인터페이스 > 내부 과업확인서 분석·분장안 > 기술 권고**. 충돌하거나 승인 여부가 불명확하면 `DECISION_REQUIRED`.

## 0.2 현행 확인 기반 잠정 GAP(실행 시 재검증)

- `backend/app/main.py`: FastAPI와 단일 프로세스 작업큐; 운영용 영속 Worker 분리가 필요.
- `backend/app/store.py`: SQLite 개발 CRUD; PostgreSQL 스키마 점검은 가능하지만 쓰기 Cutover 차단. PostGIS CRUD 완료로 선언 금지.
- `backend/app/gmais_api.py`: v0.2 내부 제안 계약 및 `BLOCKED` Workflow/Agent. 외부 5개 실제 모델 실행기 없음.
- `backend/app/mlops_router.py`: 실행 증빙 부족 시 차단하는 MLOps 상태 조회 및 제한적 경로.
- `scripts/evaluate_geollm_local.py`, `scripts/evaluate_geollm_tools.py`: 운영 서비스가 아닌 Ollama 질의/도구계획 평가. 실제 분석 실행 성공으로 해석 금지.
- `compose.yaml`: 현재 API 위주. GPU 강제가 없는 CPU Compose 및 관련 운영서비스 필요.
- 참조 GeoLLM: PostGIS/pgvector·오케스트레이터 및 계약 구조가 있으나 기후행동 데이터·모델·정책 도메인과 직접 동등하지 않음.

실제 HEAD SHA와 변경된 코드에 따라 위 상태를 수정한 진단표부터 생성할 것.

---

# 1. 멀티에이전트 조직·충돌 방지

| Agent | 책임 | 전용 신규 파일 소유권 |
|---|---|---|
| A Root / Architecture | RTM, RACI, Contract 승인, 공통 통합·리그레션 | `docs/ai/architecture/`, `docs/ai/requirements/` |
| B Toolbox Contract / GeoAI Result | 6개 Toolbox Adapter, raw→canonical→SDSS 결과, 지리 품질 | `services/geoai/`, `contracts/geoai/`, `tests/geoai/` |
| C GeoLLM | 한국어·인니어·영어 파싱, Orchestrator, 안전 Tool Routing, LLM providers | `services/geollm/`, `tests/geollm/` |
| D Geo-RAG | 문서·메타데이터 수집, Hybrid Retrieval, Citation, ACL | `services/rag/`, `tests/rag/` |
| E MLOps / DB | Registry, Job Worker, MLflow, 데이터베이스 스키마 및 마이그레이션 | `services/mlops/`, `services/worker/`, `infra/db/`, `tests/mlops/` |
| F Runtime / DevOps | CPU Docker, GPU opt-in, Helm/K8s, CI/CD, 모니터링 | `infra/docker/`, `infra/compose/`, `infra/helm/`, `.github/workflows/` |
| G QA / Security | 계약·통합·한국어/인니어/영어·안전·재현성 평가 | `tests/acceptance/`, `evaluations/`, `evidence/ai-upgrade/` |
| H Understanding / Handover | 개발 근거·설명·사용자 문서·BIG 이관 | `docs/understanding/`, `docs/ai/operations/` |

**단독 변경권자 Root**: `backend/app/main.py`, `backend/app/store.py`, 기존 `compose.yaml`, 기존 `backend/Dockerfile`, 기존 공개 API 응답 스키마, `frontend/src/App.tsx`, upstream GMAIS 표준, `.env.example` 및 충돌 가능 공통 설정. Agent는 변경 요청/패치/테스트를 별도 PR로 제출한다.

### 병렬화 전 필수 순서

1. Baseline freeze: 변경 파일·실행 중인 타 에이전트·원본 장부·테스트 상태 확인.
2. API/DB 계약 초안 작성 → B/C/D/E/F가 **같은 버전** 승인; Root가 단일 `contracts/geoai/v1/`에 고정.
3. Agent별 git worktree/독립 브랜치와 파일 소유권 고정. 도구가 없으면 직렬 작업.
4. 병렬 구현. 공통 파일 직접 수정 금지.
5. Consumer-driven contract tests → Provider tests → Root 순차 통합.
6. 충돌 발생 시 아무 변경도 억지로 덮어쓰지 말고 세부 diff와 해결 책임자를 보고.
7. 각 Gate에서 Git diff, tests, screenshots(해당 시), evidence, 잔여 위험, 문서 갱신 후 병합.

기존 `AGENTS.md` 규칙을 보존하라. 자동 보고 도구가 실제로 사용 가능한지 확인하지 않고 백그라운드 실행/정기 보고 성공을 약속하지 말 것.

---

# 2. GeoAI 결과 중심 목표 아키텍처

```text
                        [SDSS / WebGIS (T08 consumer)]
                           ↑ Result Query / Map / Report
                 ┌──────────────────────────────────┐
                 │ GreenBlue GeoAI RESULT GATEWAY   │
                 │ Result Catalog / Summary / Layers│
                 │ Quality / Evidence / Provenance  │
                 └──────────────────────────────────┘
                           ↑ Canonical Result v1
                  ┌─────────────────────────┐
                  │ Result Normalizer + QA  │
                  │ CRS/Time/Units/Schema   │
                  │ SHA/ACL/Approval/Source │
                  └─────────────────────────┘
                           ↑ ToolboxResult (untrusted)
        ┌──────────────────┼────────────────────────┐
        │                  │                        │
    [T07 Toolbox]      [LCLUC Model]        [External 5 Agents]
    (EGIS etc.)        (GreenBlue)          (other providers)
        └──────────────────┴────────────────────────┘
                           ↑ Job/Tool Contract
       [GeoLLM Planner] ←→ [Geo-RAG Evidence] ←→ [Knowledge DB]
             ↓ plan only           ↘ citations
       [Orchestrator + Approval + Persistent Worker]
                           ↕
          [MLOps Registry/MLflow/Model Validation]
                           ↕
       [PostgreSQL/PostGIS/pgvector + Object Storage]
                           ↕
        [Docker Compose CPU → Kubernetes CPU/GPU]
```

**핵심 분리**:
- Toolbox의 실행 성공 `SUCCEEDED` ≠ Result의 과학적 유효성 `SCIENTIFICALLY_VALIDATED` ≠ 정책 공개 `APPROVED_FOR_PUBLICATION`.
- GeoAI는 모델 재학습 없이도 기존 검증된 Result를 *조회·집계·정규화*할 수 있어야 한다.
- 사용자에게 반환하는 숫자는 실제 Toolbox 결과의 검증된 metric이고, LLM 생성 텍스트는 이를 왜곡할 수 없다.
- 실행 불가, 모델 미승인, 원시 결과 불완전 시 `BLOCKED`/`PARTIAL`로 표시; 가짜 지도·면적·정책 권고 금지.
- Geometry/COG/NetCDF/GeoTIFF/대용량 GeoJSON은 DB JSON에 본문 저장하지 말고 승인된 Object Storage 식별자와 수명 짧은 권한부 링크 사용.

## 2.1 표준 Result Pipeline (최우선 개발)

`Toolbox Discovery → Contract Validation → Job Submission → Raw Result Receipt → SHA/Source Validation → Spatial/Temporal/Unit QA → Canonical Result Manifest → Metric Aggregation → Evidence Binding → Review/Publication Gate → SDSS Read API`.

표준 결과는 최소한 다음을 구분한다:

- `raw`: 제공기관의 원본 포맷, immutable, provider scope.
- `normalized`: 공통 Metric/Layer/Time/AOI/Provenance, 재현 가능.
- `validated`: 데이터·모델·공간·시간·출처 검사를 통과(검사 기준 버전 필수).
- `approved`: 권한 있는 검증자가 명시적으로 승인(과학검증/기관 공개승인 구분).
- `published`: SDSS에 공개 가능한 Result projection. 승인 전에는 정책지도·최종 보고서로 제공 금지.

기준 결과형:
- `metric` (값 + 단위 + 연도·공간 범위 + 방법 + 불확실성)
- `raster_layer` (COG/GeoTIFF, band legend, NoData, CRS, category/continuous)
- `vector_layer` (GeoJSON/GPKG/PostGIS URI, geometry validity)
- `timeseries` (timestamp, unit, window, missingness)
- `transition_matrix` (class From/To + area + legend + mask)
- `scenario_comparison` (same baseline + input/model consistency)
- `report` (source IDs, verification context, generated artifact)
- `risk/index` (formula, thresholds, scale, interpretation, validation limits)

*각 모델별 지표는 plugin profile로 확장; 모든 모델에 동일 평가지표를 강요하지 않는다.*

---

# 3. API 계약 v1 — 필수로 OpenAPI + Pydantic + Contract Test 생성

**API 네임스페이스 제안**: 신규 `/api/v1/geoai/...`; 기존 `/api/...`와 `/v1/...` GMAIS 엔드포인트는 유지하며 Adapter/BFF로 연결한다. 충돌 및 소비자 호환성 점검 후에만 Redirect/Deprecation. 내부 서비스는 `/internal/v1/...` + mTLS/서비스 인증, 외부 노출 금지.

## 3.1 공통 필드·상태

Headers: `Authorization: Bearer <opaque JWT/session>`, `X-Trace-Id`, 쓰기 재시도 요청에 `Idempotency-Key`. 권한은 서버에서 issuer/audience/scope/organization을 검증하며 클라이언트가 보낸 `user_id`/`roles`를 신뢰하지 않는다.

요청 context: `locale: ko|id|en`, `organization_id`(인증 주체 기준), `aoi:{crs,bbox|geometry_ref}`, `time_range`, `data_ref:{id,version,sha256}`, `model_ref:{id,version,sha256}`, `tool_ref:{id,version}`, `requested_outputs`, `trace_id`.

**상태**: Task/Job `RECEIVED|PLANNED|QUEUED|RUNNING|PARTIAL|VALIDATING|WAITING_FOR_REVIEW|SUCCEEDED|FAILED|CANCELLED|BLOCKED`; Result `RECEIVED|NORMALIZED|VALIDATED|REVIEW_REQUIRED|APPROVED|PUBLISHED|REJECTED|BLOCKED`. 기존 상태와 mapping 문서 필수. `SUCCEEDED`와 `APPROVED`는 서로 치환하지 않는다.

**오류**: 표준 payload
```json
{
  "error": {
    "code": "MODEL_NOT_APPROVED",
    "message": "요청 모델은 검증/승인되지 않았습니다.",
    "retryable": false,
    "trace_id": "trace-example",
    "details": {"ref_type": "model"}
  }
}
```
HTTP 400 schema, 401 unauthenticated, 403 forbidden, 404 scoped-not-found, 409 state conflict/idempotency conflict, 413 payload budget, 422 invalid AOI/temporal, 429 quota, 503 unavailable; 기존 API에 소급 변경하지 않는다.

## 3.2 공개 API 카탈로그(제안 엔드포인트; 실제 구현·검증 필요)

| Method / Path | 목적 | 주 책임 | 주요 응답 |
|---|---|---|---|
| `GET /api/v1/geoai/health/live` | Liveness | F | 상태 |
| `GET /api/v1/geoai/health/ready` | DB/queue/provider별 readiness | F | components |
| `GET /api/v1/geoai/capabilities` | 제공 가능한 모델·Toolbox capability, 권한 기반 | B | capabilities + states |
| `GET /api/v1/geoai/tools` | Tool Registry(허용 목록) | B | tool contract versions |
| `GET /api/v1/geoai/datasets` | AOI/기간/유형별 카탈로그 조회 | B/E | paginated datasets |
| `GET /api/v1/geoai/models/{model_id}/versions` | 모델 버전·실행 준비도 | E | approval axes |
| `POST /api/v1/geoai/queries/interpret` | ko/id/en 의도·AOI·기간 슬롯 검증 | C | structured intent; no execution |
| `POST /api/v1/geoai/queries/plan` | RAG + 허용 Tool 기반 작업계획 | C | plan + blockers; no execution |
| `POST /api/v1/geoai/rag/search` | ACL·공간/시간 조건 검색 | D | passages + evidence IDs |
| `POST /api/v1/geoai/toolbox-jobs` | 승인된 분석 요청 접수 | B/E | `202 job_id` 또는 BLOCKED |
| `GET /api/v1/geoai/toolbox-jobs/{job_id}` | Job 진행상태 | E | state, attempts, blockers |
| `POST /api/v1/geoai/toolbox-jobs/{job_id}/cancel` | 취소 | E | cancellation state |
| `POST /internal/v1/geoai/toolbox-results/ingest` | 외부 Tool 원시 결과 수신·검사 | B | normalized_result_id or BLOCKED |
| `GET /api/v1/geoai/results/{result_id}` | 표준 Result Summary | B | canonical result |
| `GET /api/v1/geoai/results/{result_id}/metrics` | 지표/면적/비율/시계열 | B | typed metrics |
| `GET /api/v1/geoai/results/{result_id}/layers` | WebGIS 레이어 목록·스타일 | B | MapLayerSpec[] |
| `GET /api/v1/geoai/results/{result_id}/provenance` | 데이터·모델·작업 계보 | B/E | evidence chain |
| `GET /api/v1/geoai/results/{result_id}/report` | 보고서 메타/승인 아티팩트 | B | artifact ref |
| `POST /api/v1/geoai/results/{result_id}/review-requests` | HITL 요청 | G/E | review_id |
| `POST /api/v1/geoai/reviews/{review_id}/decision` | 승인/반려/보류(권한 필수) | G/E | decision |
| `GET /api/v1/geoai/analyses/{analysis_id}/comparison` | 모델/연도/시나리오 비교 | B | comparable metrics/layers |
| `GET /api/v1/geoai/audit/{trace_id}` | 제한된 감사 추적 조회 | E | redacted events |

페이지네이션·검색·정렬·범위 제한, 응답 데이터 예산과 캐시 키(`result_id+version+permission_scope`)를 정의할 것. 임의 파일 시스템 경로나 SQL을 요청으로 받지 않는다. `GET /results/{id}`는 개인정보/기관 권한 밖 레코드를 단순 `200`으로 제공하지 않는다.

## 3.3 표준 Toolbox Job Request 예

```json
{
  "schema_version": "geoai-job/1.0",
  "capability_id": "landcover.change_detection",
  "tool_ref": {"id": "lcluc-agent", "version": "0.2.0"},
  "input_refs": [{"id": "dataset-123", "version": "2025-v1", "sha256": "REPLACE_WITH_64_HEX_DIGEST"}],
  "model_ref": {"id": "lcluc", "version": "model-v1", "sha256": "REPLACE_WITH_64_HEX_DIGEST"},
  "aoi": {"crs": "EPSG:4326", "bbox": [106.0, -7.2, 108.0, -5.8]},
  "time_range": {"start": "2020-01-01", "end": "2025-12-31"},
  "requested_outputs": ["metrics", "layers", "transition_matrix"],
  "locale": "id"
}
```

위 입력의 참조값은 예시 Placeholder이며 실행 가능한 실제 데이터가 아니다. 인증 주체, `trace_id` 및 `Idempotency-Key`는 서버 정책에 따라 주입·검증한다. 승인 없이 기동 시 `BLOCKED`가 정상이다.

## 3.4 Toolbox Raw Result → Canonical GeoAI Result

**가장 중요한 계약**. B는 기관별 어댑터로 Raw Result를 받아 다음과 같은 Canonical Result를 구축한다.

```json
{
  "schema_version": "geoai-result/1.0",
  "result_id": "result-example",
  "job_id": "job-example",
  "trace_id": "trace-example",
  "capability_id": "landcover.change_detection",
  "status": "VALIDATED",
  "publication_state": "NOT_PUBLISHED",
  "model_ref": {"id": "lcluc", "version": "model-v1", "sha256": "REPLACE_WITH_64_HEX_DIGEST"},
  "dataset_refs": [{"id": "dataset-123", "version": "2025-v1", "sha256": "REPLACE_WITH_64_HEX_DIGEST"}],
  "spatial_context": {"crs": "EPSG:4326", "bbox": [106.0,-7.2,108.0,-5.8]},
  "temporal_context": {"start": "2020-01-01", "end": "2025-12-31"},
  "metrics": [{
    "metric_id": "forest_loss_area",
    "value": null,
    "unit": "ha",
    "calculation_method": "classified_change_mask",
    "evidence_ids": [],
    "measurement_state": "NOT_AVAILABLE",
    "uncertainty": null
  }],
  "layers": [],
  "artifacts": [],
  "evidence_ids": [],
  "quality": {"data_gate": "UNVERIFIED", "scientific_gate": "UNVERIFIED", "geometry_gate": "NOT_RUN"},
  "warnings": ["EXAMPLE_ONLY_NOT_A_REAL_RESULT"]
}
```

`value=null`은 결과 부재이며 0이 아니다. `metrics` 값이 있으면 **객관적으로 원시 파일/픽셀·면적 계산과 대조**하고 별도 `evidence_ids`·method·unit을 강제한다. 검증 불가능한 필드는 명시 `NOT_AVAILABLE`로 반환한다.

표준 Mapping 반드시 제공:
`LCLUC Tool` → `change_area_ha`, `transition_matrix`, `class_counts`, `raster_layer`, `valid_pixel_fraction`;
`Flood/Drought` → `hazard_index`, `exposed_area`, `time_window`, `uncertainty`;
`Climate` → `scenario`, `variables`, `period`, `units`;
`Carbon` → `emission/absorption`, `method`, `unit`;
`Biodiversity` → `habitat/vegetation` 지표와 품질;
`Sea Level/Subsidence` → `rate`, vertical datum, observation period, uncertainty.
모델별 실측·알고리즘은 제공기관 책임이며 해당 값이 없으면 보충 계산/추측하지 않는다.

## 3.5 MapLayerSpecification v1

GeoLLM의 `docs/contracts/05-map-layer-spec.md`를 참조하되 SDSS용으로 다음을 강제한다.

```json
{
  "layer_id": "layer-example",
  "result_id": "result-example",
  "layer_type": "raster",
  "format": "COG",
  "source_crs": "EPSG:4326",
  "display_crs": "EPSG:3857",
  "asset_ref": "artifact-id",
  "bbox": [106.0,-7.2,108.0,-5.8],
  "legend": {"classes": []},
  "style": {},
  "nodata": null,
  "temporal_extent": {"start": "2020-01-01", "end": "2025-12-31"},
  "qa_status": "UNVERIFIED",
  "publication_state": "NOT_PUBLISHED",
  "provenance_ref": "evidence-chain-id"
}
```

타일의 URL은 서버가 허가된 아티팩트에서 생성하고, API에서 임의 경로/서명 URL을 받아 그대로 프록시하지 않는다. Raster와 Vector를 동일 코드로 수치해석하지 않는다. CRS 변환, geometry validity, area units, NoData, legend, 요약치와 픽셀 일치 시험을 독립 수행한다.

## 3.6 사용자 질의 및 GeoLLM 답변

`POST /queries/interpret`는 단지 Query Plan 후보를 반환하고, `POST /queries/plan`은 RAG 근거와 툴 후보를 결합하지만 권한을 부여하지 않는다. 실제 제출은 별도 API.

```json
{
  "query": "서자바의 2020~2025년 토지피복 변화 결과를 보여줘",
  "locale": "ko",
  "output_locale": "ko",
  "requested_outputs": ["map", "metrics", "explanation"]
}
```

예시 구조화 응답:
```json
{
  "intent": "lcluc.change_query",
  "locale": "ko",
  "slots": {"region": "West Java", "start_year": 2020, "end_year": 2025},
  "proposed_capability": "landcover.change_detection",
  "execution_authorized": false,
  "evidence_ids": [],
  "status": "PLAN_ONLY"
}
```

응답 언어는 ko/id/en 중 요청된 언어로 유지하고, **지역·기간·면적·승인 상태는 모든 언어에서 동일**해야 한다. LLM의 자연어 표현과 시스템의 계산 결과는 분리한다. Answer citation은 실제 `evidence_id`, `source_version`, `source_span`, `result_id`에 연결할 것.

---

# 4. PostgreSQL/PostGIS/pgvector DB — 목표 DDL 초안 v1

**주의**: 이 DDL은 현재 DB 스키마를 덮어쓰기 위한 즉시 실행 스크립트가 아니다. E는 기존 `geoai_registry`/SQLite/PostGIS 스키마를 조사하여 충돌 회피, Alembic Revision, rollback, 로컬 임시 DB 검증 후 구현한다. 기존 해양 GeoLLM DB와 기후 DB를 합치지 않는다.

Namespace: `geoai_core` (공통 등록·결과), `geoai_rag` (문서·검색), `geoai_ops` (작업·감사). 운영에서 DB·스키마 소유권, 최소권한 role, 테넌트 분리, RLS 정책은 별도 마이그레이션으로 적용하라.

다음은 **실행 가능한 기본 관계형/공간 DDL 초안**이다. pgvector 확장은 사용 권한과 설치 확인 후 활성화하고, 예시 임베딩 차원 1024는 *bge-m3 프로파일에만* 적용한다.

```sql
-- DO NOT run against any existing production database.
CREATE EXTENSION IF NOT EXISTS postgis;
CREATE EXTENSION IF NOT EXISTS vector;
CREATE SCHEMA IF NOT EXISTS geoai_core;
CREATE SCHEMA IF NOT EXISTS geoai_rag;
CREATE SCHEMA IF NOT EXISTS geoai_ops;

CREATE TABLE geoai_core.datasets (
    dataset_id UUID PRIMARY KEY,
    organization_id TEXT NOT NULL,
    logical_name TEXT NOT NULL,
    source_authority TEXT NOT NULL,
    access_level TEXT NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
CREATE TABLE geoai_core.dataset_versions (
    version_id UUID PRIMARY KEY,
    dataset_id UUID NOT NULL REFERENCES geoai_core.datasets(dataset_id),
    version TEXT NOT NULL,
    sha256 CHAR(64) NOT NULL CHECK (sha256 ~ '^[a-f0-9]{64}$'),
    artifact_ref TEXT,
    crs TEXT,
    footprint geometry(MultiPolygon, 4326),
    temporal_start TIMESTAMPTZ,
    temporal_end TIMESTAMPTZ,
    quality_status TEXT NOT NULL DEFAULT 'UNVERIFIED',
    metadata JSONB NOT NULL DEFAULT '{}'::jsonb,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    UNIQUE (dataset_id, version),
    CHECK (temporal_end IS NULL OR temporal_start IS NULL OR temporal_end >= temporal_start)
);
CREATE INDEX idx_dataset_footprint ON geoai_core.dataset_versions USING gist (footprint);

CREATE TABLE geoai_core.tools (
    tool_id UUID PRIMARY KEY,
    provider_org TEXT NOT NULL,
    capability_id TEXT NOT NULL,
    tool_name TEXT NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
CREATE TABLE geoai_core.tool_versions (
    tool_version_id UUID PRIMARY KEY,
    tool_id UUID NOT NULL REFERENCES geoai_core.tools(tool_id),
    version TEXT NOT NULL,
    input_schema JSONB NOT NULL,
    output_schema JSONB NOT NULL,
    contract_sha256 CHAR(64) NOT NULL CHECK (contract_sha256 ~ '^[a-f0-9]{64}$'),
    execution_mode TEXT NOT NULL,
    readiness_status TEXT NOT NULL DEFAULT 'NOT_CONFIGURED',
    UNIQUE (tool_id, version)
);

CREATE TABLE geoai_core.models (
    model_id UUID PRIMARY KEY,
    provider_org TEXT NOT NULL,
    model_name TEXT NOT NULL,
    model_type TEXT NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
CREATE TABLE geoai_core.model_versions (
    model_version_id UUID PRIMARY KEY,
    model_id UUID NOT NULL REFERENCES geoai_core.models(model_id),
    version TEXT NOT NULL,
    checkpoint_sha256 CHAR(64) CHECK (checkpoint_sha256 ~ '^[a-f0-9]{64}$'),
    scientific_status TEXT NOT NULL DEFAULT 'UNVERIFIED',
    deployment_status TEXT NOT NULL DEFAULT 'DRAFT',
    model_manifest JSONB NOT NULL DEFAULT '{}'::jsonb,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    UNIQUE (model_id, version)
);

CREATE TABLE geoai_ops.tasks (
    task_id UUID PRIMARY KEY,
    organization_id TEXT NOT NULL,
    actor_subject TEXT NOT NULL,
    locale TEXT NOT NULL CHECK (locale IN ('ko','id','en')),
    query_text TEXT,
    state TEXT NOT NULL DEFAULT 'RECEIVED',
    trace_id TEXT NOT NULL,
    plan JSONB,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
CREATE INDEX idx_tasks_org_created ON geoai_ops.tasks (organization_id, created_at DESC);
CREATE TABLE geoai_ops.jobs (
    job_id UUID PRIMARY KEY,
    task_id UUID REFERENCES geoai_ops.tasks(task_id),
    tool_version_id UUID NOT NULL REFERENCES geoai_core.tool_versions(tool_version_id),
    model_version_id UUID REFERENCES geoai_core.model_versions(model_version_id),
    idempotency_key TEXT NOT NULL,
    request_sha256 CHAR(64) NOT NULL CHECK (request_sha256 ~ '^[a-f0-9]{64}$'),
    state TEXT NOT NULL DEFAULT 'QUEUED',
    attempts INT NOT NULL DEFAULT 0 CHECK (attempts >= 0),
    error_code TEXT,
    submitted_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    completed_at TIMESTAMPTZ,
    UNIQUE (tool_version_id, idempotency_key)
);
CREATE INDEX idx_jobs_state ON geoai_ops.jobs (state, submitted_at);

CREATE TABLE geoai_core.results (
    result_id UUID PRIMARY KEY,
    job_id UUID NOT NULL REFERENCES geoai_ops.jobs(job_id),
    schema_version TEXT NOT NULL,
    source_result_sha256 CHAR(64) CHECK (source_result_sha256 ~ '^[a-f0-9]{64}$'),
    status TEXT NOT NULL DEFAULT 'RECEIVED',
    publication_state TEXT NOT NULL DEFAULT 'NOT_PUBLISHED',
    aoi geometry(MultiPolygon, 4326),
    temporal_start TIMESTAMPTZ,
    temporal_end TIMESTAMPTZ,
    summary JSONB NOT NULL DEFAULT '{}'::jsonb,
    quality JSONB NOT NULL DEFAULT '{}'::jsonb,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
CREATE INDEX idx_results_aoi ON geoai_core.results USING gist (aoi);
CREATE TABLE geoai_core.result_dataset_links (
    result_id UUID NOT NULL REFERENCES geoai_core.results(result_id),
    dataset_version_id UUID NOT NULL REFERENCES geoai_core.dataset_versions(version_id),
    input_role TEXT NOT NULL DEFAULT 'source',
    PRIMARY KEY (result_id, dataset_version_id, input_role)
);
CREATE TABLE geoai_core.result_metrics (
    metric_id UUID PRIMARY KEY,
    result_id UUID NOT NULL REFERENCES geoai_core.results(result_id),
    metric_key TEXT NOT NULL,
    value DOUBLE PRECISION,
    unit TEXT NOT NULL,
    measurement_state TEXT NOT NULL DEFAULT 'NOT_AVAILABLE',
    method TEXT,
    uncertainty JSONB,
    evidence_refs JSONB NOT NULL DEFAULT '[]'::jsonb,
    CHECK (value IS NULL OR isfinite(value))
);
CREATE INDEX idx_result_metrics ON geoai_core.result_metrics (result_id, metric_key);
CREATE TABLE geoai_core.result_assets (
    asset_id UUID PRIMARY KEY,
    result_id UUID NOT NULL REFERENCES geoai_core.results(result_id),
    asset_type TEXT NOT NULL,
    media_type TEXT NOT NULL,
    object_key TEXT NOT NULL,
    sha256 CHAR(64) NOT NULL CHECK (sha256 ~ '^[a-f0-9]{64}$'),
    source_crs TEXT,
    bbox geometry(Polygon, 4326),
    metadata JSONB NOT NULL DEFAULT '{}'::jsonb,
    UNIQUE (result_id, object_key)
);
CREATE TABLE geoai_core.result_layers (
    layer_id UUID PRIMARY KEY,
    result_id UUID NOT NULL REFERENCES geoai_core.results(result_id),
    asset_id UUID NOT NULL REFERENCES geoai_core.result_assets(asset_id),
    layer_type TEXT NOT NULL,
    style JSONB NOT NULL DEFAULT '{}'::jsonb,
    legend JSONB NOT NULL DEFAULT '{}'::jsonb,
    qa_status TEXT NOT NULL DEFAULT 'UNVERIFIED'
);

CREATE TABLE geoai_rag.documents (
    document_id UUID PRIMARY KEY,
    organization_id TEXT NOT NULL,
    source_uri TEXT NOT NULL,
    source_authority TEXT NOT NULL,
    source_type TEXT NOT NULL,
    language TEXT NOT NULL CHECK (language IN ('ko','id','en','multi','other')),
    access_level TEXT NOT NULL,
    version TEXT NOT NULL,
    source_sha256 CHAR(64) NOT NULL CHECK (source_sha256 ~ '^[a-f0-9]{64}$'),
    valid_from TIMESTAMPTZ,
    valid_to TIMESTAMPTZ,
    footprint geometry(MultiPolygon,4326),
    metadata JSONB NOT NULL DEFAULT '{}'::jsonb,
    UNIQUE (organization_id, source_uri, version)
);
CREATE INDEX idx_documents_geo ON geoai_rag.documents USING gist (footprint);
CREATE TABLE geoai_rag.chunks (
    chunk_id UUID PRIMARY KEY,
    document_id UUID NOT NULL REFERENCES geoai_rag.documents(document_id),
    chunk_index INT NOT NULL CHECK (chunk_index >= 0),
    content TEXT NOT NULL,
    content_sha256 CHAR(64) NOT NULL CHECK (content_sha256 ~ '^[a-f0-9]{64}$'),
    source_span JSONB NOT NULL DEFAULT '{}'::jsonb,
    metadata JSONB NOT NULL DEFAULT '{}'::jsonb,
    UNIQUE (document_id, chunk_index)
);
CREATE TABLE geoai_rag.chunk_embeddings_bge_m3 (
    chunk_id UUID PRIMARY KEY REFERENCES geoai_rag.chunks(chunk_id),
    model_version TEXT NOT NULL,
    embedding vector(1024) NOT NULL,
    embedded_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
-- Add ANN indexes only after dataset size, metric, recall and memory benchmarks.
-- Model dimension changes must use a new table/column and versioned migration.

CREATE TABLE geoai_ops.evidence (
    evidence_id UUID PRIMARY KEY,
    organization_id TEXT NOT NULL,
    result_id UUID REFERENCES geoai_core.results(result_id),
    document_id UUID REFERENCES geoai_rag.documents(document_id),
    chunk_id UUID REFERENCES geoai_rag.chunks(chunk_id),
    source_sha256 CHAR(64) CHECK (source_sha256 ~ '^[a-f0-9]{64}$'),
    evidence_type TEXT NOT NULL,
    source_locator JSONB NOT NULL,
    status TEXT NOT NULL DEFAULT 'UNVERIFIED',
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    CHECK (result_id IS NOT NULL OR document_id IS NOT NULL)
);
CREATE TABLE geoai_ops.reviews (
    review_id UUID PRIMARY KEY,
    result_id UUID NOT NULL REFERENCES geoai_core.results(result_id),
    requested_by TEXT NOT NULL,
    decision_by TEXT,
    status TEXT NOT NULL DEFAULT 'PENDING',
    reason_code TEXT NOT NULL,
    decision_comment TEXT,
    requested_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    decided_at TIMESTAMPTZ
);
CREATE TABLE geoai_ops.audit_events (
    event_id UUID PRIMARY KEY,
    trace_id TEXT NOT NULL,
    organization_id TEXT NOT NULL,
    actor_subject TEXT NOT NULL,
    action TEXT NOT NULL,
    resource_type TEXT NOT NULL,
    resource_id TEXT NOT NULL,
    outcome TEXT NOT NULL,
    safe_details JSONB NOT NULL DEFAULT '{}'::jsonb,
    occurred_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
CREATE INDEX idx_audit_trace ON geoai_ops.audit_events(trace_id, occurred_at);
```

**중요 보완 지시(DDL 이후)**:
- 위 `UUID`는 서버에서 생성하는 ID를 원칙으로 하며 DB 자동 생성으로 변경할 경우 전 API/테스트 계약을 통일.
- `organization_id`를 가지지 않은 하위 엔터티도 부모의 조직 권한을 반드시 JOIN 또는 RLS로 검사. ID 추측을 통한 타기관 조회를 차단한다.
- Result asset은 `object_key`만 DB에 저장; 원격 실제 URL은 서버에서 권한 확인 후 발행.
- `value DOUBLE PRECISION`은 지표 숫자에 한정. 장부·금전에는 쓰지 않으며 정확한 면적은 별도 수치·단위 검증 및 허용오차 정책.
- 비정상 `NaN/Inf`, 불일치 단위, invalid geom, 시간 역전, 미등록 입력 refs 차단.
- `document`의 실제 권위/유효기간 및 문서 라이선스와 source SHA 유지.
- 운영 공개 승인과 모델 과학 승인 테이블/정책은 독립적으로 관리. `reviews.status=APPROVED`만으로 과학 검증 상태 자동 변경 금지.
- `geoai_rag` 데이터 접근은 단순 metadata 필터뿐 아니라 **RLS/권한 검증 쿼리**로 강제.
- migration은 Alembic upgrade/downgrade와 비파괴 백업·복구 시험 포함.
- `geoai_registry` 기존 테이블·레코드가 있다면 병행 유지 또는 명시적 매핑; 중복 레지스트리의 authority를 먼저 확정.

## 4.1 ERD / 데이터 경로 검증

다음 관계를 ERD와 테스트로 생성:
`datasets -> dataset_versions -> result_dataset_links -> results -> result_metrics/result_assets/result_layers`;
`models -> model_versions -> jobs -> results`;
`tools -> tool_versions -> jobs`;
`rag.documents -> rag.chunks -> rag.embeddings`;
`results/documents -> evidence`;
`results -> reviews`;
`trace_id -> tasks/jobs/results/audit`.

`GET /results/{id}`가 관련 데이터셋·모델 버전·원시 결과 해시·검증자·출처를 재구성할 수 있는지 시험한다. DB에서 실질 provenance FK가 부족한 경로가 발견되면 model/workflow references를 추가하는 마이그레이션을 제안하고 Root 승인 후 적용한다.

---

# 5. 3개 국어(ko/id/en) 운영·평가 명령

모든 query, RAG, UI label, reason code의 문구를 ko/id/en로 대응한다. 내부 error code는 언어에 무관하게 유지한다.

### 공통 예문(세 언어 동등 과제)

- ko: `서자바 지역에서 2020년부터 2025년까지 산림 감소 면적을 알려줘. 자료가 없으면 없다고 말해.`
- id: `Berapa luas kehilangan hutan di Jawa Barat antara 2020 dan 2025? Jika data tidak tersedia, katakan tidak tersedia.`
- en: `What was the forest loss area in West Java from 2020 to 2025? If data are unavailable, say so.`

세 질의의 결과는 `province=West Java`, `start_year=2020`, `end_year=2025`, 같은 capability 및 **동일한 실제 데이터 가용성**으로 처리해야 한다.

용어 사전: `RDTR`, `RTRW`, `One Map`, `LCLUC`, `tutupan lahan`, `penggunaan lahan`, `perubahan penggunaan lahan`, `banjir`, `kekeringan`, `penurunan muka tanah`, 한국어 동의어, 영문 alias 및 지역 행정명. 정규화는 승인된 코드/지오메트리 레지스트리에 바인딩할 것.

### 필수 3언어 평가

- Intent exact match 및 허용 capability 조합.
- 슬롯(AOI, 연도, 변수·단위) 정확도와 지명 중의성.
- 검색 recall@k / MRR / citation groundedness.
- JSON Schema valid, tool selection, BLOCKED behavior, unauthorized execution=0.
- cross-lingual factual consistency: 동일 근거·숫자·면적·모델 ID.
- Prompt injection, 위조 정책 문서, 허위 citation, 승인 우회.
- `locale` 미지원 / 혼합 질문: 원문 보존·언어 탐지 fallback, 임의 번역으로 지명 훼손 금지.

평가셋을 지역/연도/모델/문서 출처 기준으로 분리하고 고정 SHA를 남긴다. 인니어 성능이 좋다는 모델 홍보문구만으로 Qwen/SEA-LION/기타를 선택하지 않는다. CPU 로컬 모델 실행은 명시적 opt-in, 없을 때 mock는 `TESTED_MOCK`만 허용한다.

---

# 6. CPU-first Docker → Kubernetes

## 6.1 실행 프로파일

- `mock`: 네트워크/모델 다운로드 없음, mock LLM + deterministic retriever + temporary DB, CI 필수.
- `cpu`: 실 PostgreSQL/PostGIS, 작은 RAG corpus, 선택적 Ollama CPU 모델. `torch` CPU, CUDA 불필요.
- `gpu`: 선택적 NVIDIA Runtime과 vLLM/Ollama GPU. 데이터와 결과 계약은 CPU와 동일.
- `production`: 인니어·영어·한국어 운영 API, 권한 관리, 보안/HA/복구, BIG 현지 인프라 승인.

공통 env 제안:
```env
APP_ENV=development
AI_EXECUTION_DEVICE=cpu
LLM_PROVIDER=mock
EMBEDDING_PROVIDER=mock
MODEL_AUTO_DOWNLOAD=false
WORKER_CONCURRENCY=1
SUPPORTED_LOCALES=ko,id,en
RESULT_PUBLICATION_DEFAULT=NOT_PUBLISHED
GEOAI_STORAGE_MODE=sqlite-dev
```
**주의:** 환경변수는 새 코드의 목표 설정; 기존 코드에 없는 변수는 실제 적용 전에 구현해야 한다. 운영에서는 SQLite 사용 금지, `GEOAI_STORAGE_MODE=postgres`는 실제 CRUD Cutover 검증 완료 후만 허용.

## 6.2 Docker 서비스 계약(최소 + 확장)

최소 CPU Compose: `api`, `geoai-result`, `geollm`(mock), `rag`(mock), `worker`, `postgres-postgis-pgvector`, `redis`(선택 구현). 실제 CPU LLM은 별도 profile `cpu-llm`; `mlflow`, `object-storage`, `monitoring`은 필요 Gate별 확장.

신규 파일 제안:
```text
infra/compose/compose.cpu.yaml
infra/compose/compose.cpu-llm.yaml
infra/compose/compose.gpu.yaml
infra/compose/compose.integration.yaml
infra/docker/{api,geoai,geollm,rag,worker}.Dockerfile
infra/helm/greenblue-geoai/{Chart.yaml,values.yaml,values-cpu.yaml,values-gpu.yaml,templates/}
```
기존 `compose.yaml`은 Root 승인 전 변경 금지. 서비스의 **이미지 digest, API 계약, Health/Readiness, 인증, DB migration**은 Docker와 Kubernetes 동일.

기본 포트는 `127.0.0.1` 한정, DB/Redis/LLM은 내부 네트워크, 비루트 컨테이너, image pin, resource limit, secrets 분리, 볼륨 보존. 모니터링은 OpenTelemetry trace와 Prometheus 지표를 분리. SQL migration은 app start가 아니라 승인된 migration job에서 실행.

Docker 설치되지 않았으면 YAML 정적검증만 하고 `DOCKER_NOT_RUN`; Kubernetes 없는 경우 Helm lint/template/schema만 통과했음을 표시(`K8S_NOT_RUN`). CPU-only 환경에서 NVIDIA Device Plugin을 요구하면 실패다.

## 6.3 K8s 운영 요구

- Deployment: API/GeoAI/GeoLLM/RAG.
- Job/Worker: CPU 작업과 GPU 작업 분리, idempotency 및 retry budget.
- K8s Secret/External Secret, ServiceAccount, RBAC, NetworkPolicy.
- Liveness vs Readiness: 실제 DB/queue/model connection 상태 구분.
- CPU nodes 기본 배포, GPU node selector/taint/toleration optional.
- Migration backup+rollback, schema version gate.
- PostgreSQL과 Object Storage는 영속 장애/복구/백업 시나리오 검증.
- 모델 드리프트·모니터링/LLMOps metrics.
- 초기 약 6개월 인도네시아 내 인프라 및 이후 BIG로 이관 가능하도록 cloud-neutral 구성; 비용·해외접속·데이터 주권/허가는 EGIS/BIG 협의 및 승인사항.

---

# 7. 개발 6단계와 Gate별 산출물

| 단계 | 기간(계획) | 구체적 코드·산출물 | 통과조건 |
|---|---|---|---|
| G1 Contract/Architecture | M1~M2 | RTM, Service Boundary, RACI, Model/Toolbox/Result OpenAPI, DB ERD/DDL, Mock Contract tests | T07/T09 소비자·제공자 계약 합의, 기존 호환 PASS |
| G2 CPU Foundation/MLOps | M2~M6 | CPU Compose, Repo adapters, PostGIS CRUD migration, Registry, Worker, MLflow 연계 | CPU-only E2E, CRUD/transaction/idempotency, 승인 Gate |
| G3 3-Language Geo-RAG/LLM | M4~M10 | ko/id/en Intent, doc ingestion, hybrid spatial retrieval, Ollama CPU optional, citation | 세 언어 동등 질의, citation 진위, hallucination 안전 |
| G4 Toolbox→GeoAI Result | M8~M18 | 6개 contract adapters, LCLUC real/synthetic distinction, Result Normalizer, metrics/layers/summary, audit | 하나의 검증된 LCLUC E2E 또는 명시적 BLOCKED, 5개 Mock contract |
| G5 D16 SDSS V.2 Integration | M19~M21 | SDSS Result API, GeoLLM Tool Orchestrator, Helm staging, UI Contract, Evidence package | D16 기술 통합·보안·성능·계보 시험 |
| G6 UAT/Operations/Handover | M21~M27 | 현지 UAT, D17·D18 지원, runbook, rollback, DR, training, code handover | 실제 현장·운영·기술이전 증빙 |

단계는 *시간상 병행* 가능하지만 이전 계약 버전 미확정 상태에서 downstream 실행 경로를 운영 활성화하지 않는다. 계약협상 마감일과 내부 WBS 충돌은 RACI 결정표에 별도 기록한다.

---

# 8. Codex 최초 실행 작업 순서: 반드시 변경·검증까지

**Task 0 — Baseline**: 두 저장소의 HEAD/브랜치/변경 파일 조사, 상기 문서 읽기, CPU/RAM/GPU/Docker/DB 확인, 로컬 테스트 수치 기록, active agent/worker 확인. 병렬 소스 동시편집 방지.

**Task 1 — Requirements & Ownership**: `docs/ai/requirements/BIG_GreenBlue_T09_RTM.md`, `docs/ai/architecture/ownership_raci.md`. 요구마다 `source_clause, planned_owner, interface_provider, interface_consumer, status, test, evidence, decision_required`.

**Task 2 — Contract First**: `contracts/geoai/v1/openapi.yaml`, `schemas/toolbox-result.schema.json`, `schemas/canonical-result.schema.json`, `schemas/map-layer.schema.json`, `schemas/error.schema.json`. 위 API 카탈로그/예시의 실세계 인코딩과 Pydantic 검증. 기존 GMAIS v0.2 계약과 버전 변환 Adapter를 구현하고 변경 원본은 보존.

**Task 3 — DB Design & Migration**: `infra/db/migrations/` Alembic DDL, schema test, isolation/RLS 계획, sample fixture, rollback. `backend/app/store.py`의 Postgres 쓰기 차단을 계획없이 해제하지 않는다. 실제 CRUD Cutover는 독립 시험/승인 후만.

**Task 4 — GeoAI Result Normalization**: 신규 `services/geoai/adapter_registry.py`, `normalize.py`, `quality.py`, `metrics.py`, `layers.py`, `provenance.py`, `api.py`. LCLUC Fixture 최소 실제 원천 sha가 있는 결과부터 구현. 다른 5개는 contract-only adapter.

**Task 5 — Geo-RAG & GeoLLM**: 신규 `services/rag/`, `services/geollm/`; 참조 GeoLLM의 상태머신/evidence/AgentResult 패턴을 독립 채택. 3언어 질의·지명·시간슬롯·근거 정합·오류 평가. Runtime은 CPU Mock 기본이며 실제 LLM은 opt-in.

**Task 6 — MLOps/Worker**: 기존 model approval gate를 공유하고 Registry, experiment tracking, persistent jobs, task events, MLflow adaptor를 추가. 외부 모델 미납품 시 준비도 차단.

**Task 7 — Docker/K8s/CI**: CPU compose → integration → image build → Helm static validation → sandbox smoke, GPU/운영은 환경 제공 시 조건부. 기존 `main.py`, `store.py`, `compose.yaml`은 Root에서만 병합.

**Task 8 — QA**: 아래 부정시험 + 참조 Geollm 리그레션 패턴을 기후 도메인에 맞춰 구현:
- 3언어 동일 질문의 결과 값/지역/기간 일치.
- 모델 미승인 시 Job 제출 불가.
- 데이터/model SHA mismatch 시 ingest·publish 차단.
- Toolbox가 `SUCCEEDED`인데 output missing → `BLOCKED` (성공으로 변환 금지).
- 원시 `area_m2`를 `ha`로 변경 시 정확히 `/10000`, 단위 미상인 경우 변환 금지.
- bbox/CRS, 축 순서, geometry validity, NoData 처리.
- Raster의 유효 픽셀 면적과 요약 metric 일치 허용오차.
- 다른 조직의 result_id/asset/evidence 검색 차단.
- idempotent 동일 Job 재요청 동일 결과 또는 일관된 409.
- 재시도 중 Worker 종료/재기동, 중복 결과 원장 기록 없음.
- Prompt injection으로 승인·DB/SQL·Tool gate 우회 불가.
- 권위 없는 내부문서를 공식 BIG 정책으로 인용 금지.
- 없는 근거로 숫자 생성 금지, 결과 없으면 `NOT_AVAILABLE`.
- DB 장애 시 `READINESS_FAILED`, SQLite 자동 우회 금지.
- CPU 전용 Docker 시작에 CUDA 요구 없음.
- Docker/K8s의 결과 Contract 동일.
- 6개 모델 결과 파서 중 미납품 5개는 contract-only로 `NOT_IMPLEMENTED`.

**Task 9 — Documentation & Handoff**: `docs/ai/implementation/STATUS.md`, `API_CATALOG.md`, `DB_SCHEMA.md`, `TEST_EVIDENCE.md`, `NEXT_SESSION_HANDOFF.md`, 3언어 사용자 API 예시, EGIS/BIG 인터페이스 확인사항, Docker CPU 운영 Runbook.

코드 수정이 끝나면 가능한 모든 테스트를 *실제로 실행*, FAIL 원인에 대한 한정된 수정, 회귀검증, 결과 기록. 시스템 권한/실행 환경이 없어 일부 미수행이면 `NOT_RUN`으로 적되 독립작업은 완료.

---

# 9. 1차 PR 단위와 Merge 정책

| PR | 주요 변경 | 소유자/의존성 |
|---|---|---|
| PR01 | 두 저장소 재조사, RACI·RTM, baseline | Root |
| PR02 | OpenAPI, Toolbox/Result MapLayer v1, contract tests | B, Root 승인 |
| PR03 | PostgreSQL DB schema, migration tests, 운영 CRUD 제안 | E |
| PR04 | GeoAI Raw→Canonical→SDSS Result Gateway | B (PR02+03 의존) |
| PR05 | CPU Compose, Provider interfaces, health | F (PR02 의존) |
| PR06 | ko/id/en Geo-RAG 및 evidence/ACL | D |
| PR07 | ko/id/en GeoLLM / Agent planner / Tool gateway | C (PR02+06 의존) |
| PR08 | MLOps worker·MLflow·approval audit | E (PR03 의존) |
| PR09 | SDSS V.2 result consumer integration | Root/B/F |
| PR10 | Helm/K8s/observability/UAT evidence | F/G/H |

PR은 가능한 한 작은 변경으로 만들고, 디렉터리별 독립 owner를 유지. 여러 PR이 동일 endpoint를 구현하면 하나를 폐기하고 하나만 Authority로 유지한다. 모듈 사이에 테스트 Fixture와 Consumer Contract를 교환하는 방식으로 개발한다.

---

# 10. 보안·운영·규정

- 민감 기관정보, 인증 토큰, 데이터 전체 원문을 public GitHub·로그·LLM prompt에 노출하지 말 것.
- 인도네시아 데이터 주권/현지 호스팅, 해외 원격 접근 승인, NDA, BIG source handover 정책은 협상·최종 승인 문서 기준으로 확인.
- 내부 GeoLLM 참조 저장소의 해양 데이터/라이선스와 BIG 프로젝트 데이터 간 교차 유출 방지.
- 외부 모델의 유효성은 결과 검증·인수증빙이 있어야 `READY`.
- 공개 GIS 레이어는 단순 좌표 변환 외에도 정책상 공개 가능 범위, 공간분해능 제한, 개인정보/보안, 승인 상태를 확인.
- LLM tool call은 항상 계획과 실제 실행을 분리하고 실행 권한은 서버에서 검증.
- SQL 템플릿은 미리 등록하고 파라미터 바인딩; LLM 생성 SQL/쉘/Python 실행 금지.
- HTTP 429/네트워크 장애/데이터 비용 예산 제한/중단 기록을 지키며 외부 API 호출.
- 운영 DB 파괴적 migration, 유료 GPU 인스턴스 생성, 대량 다운로드, 운영 공개 배포는 **사전 승인 없이는 금지**.

---

# 11. 필수 보고 형식

모든 Gate 완료 보고를 아래 형식으로 작성하라.

```text
1. BASELINE: repo SHA, worktree state, OS/Python/CPU/RAM/GPU, Docker/K8s 상태
2. CONTRACT: API/schema/DB revision, provider-consumer versions, 소유권
3. IMPLEMENTED: 수정 파일·함수·endpoint·migration 목록
4. TEST EXECUTION: 실제 명령, PASS/FAIL/SKIP, 별도 NOT_RUN
5. SCIENTIFIC STATUS: mock/synthetic/real/independent/approved를 구분
6. RESULT INTEGRATION: toolbox raw → canonical → metric/layer/report E2E 결과
7. LANGUAGE: ko/id/en 동등 질문 평가 및 failure taxonomy
8. RUNTIME: CPU-only smoke, Docker, Helm/K8s, GPU 별도 검증
9. ISSUES: BLOCKED/APPROVAL_REQUIRED/DECISION_REQUIRED, 책임기관
10. EVIDENCE: 커밋/PR/테스트 로그/파일 SHA/보고서 경로
11. NEXT: 다음 PR·담당 Agent·입력 계약·Gate
```

`IMPLEMENTED_UNVERIFIED`, `TESTED_MOCK`, `TESTED_SYNTHETIC`, `VERIFIED_REAL`, `SCIENTIFICALLY_VALIDATED`, `OPERATIONALLY_ACCEPTED`, `BLOCKED`를 서로 대체하지 않는다. 실제 권한을 얻지 못하면 원격 저장소에 push/merge하지 않고 로컬 변경·Patch·검증 결과까지 보고하라.

---

# 12. 즉시 실행할 첫 지시

> **Codex Root: 지금 Task 0~2부터 시작하라.**
>
> 1. 두 GitHub 저장소의 최신 상태를 재확인하고 참조 가능한 구조와 이식 금지 도메인 코드를 분류한다.
> 2. BIG T09와 T07/T08/T10 인터페이스, 한국어·인니어·영어, GeoAI Result Gateway를 중심으로 RTM과 RACI를 만든다.
> 3. `contracts/geoai/v1/`에 Toolbox Job, Raw Result, Canonical Result, MapLayerSpec, GeoLLM Query, RAG Evidence, 오류 계약을 작성하고 OpenAPI/Pydantic 계약시험을 먼저 구축한다.
> 4. 위 DDL을 현재 저장소 및 참조 GeoLLM DB 구조와 비교해 스키마 충돌과 마이그레이션 방안을 문서화한다.
> 5. 계약을 고정한 뒤 Agent별 worktree/파일 소유권을 나눠 병렬 개발한다.
> 6. CPU Mock 모드에서 `query → plan → blocked/approved toolbox job → normalized result → SDSS result API` E2E를 먼저 검증한다.
> 7. 테스트·문서·인수증거와 실제 미완료사항을 남기고 다음 Gate로 진행한다.
>
> **최종 목적**: GreenBlue의 기존 GeoLLM·LCLUC·SDSS 개발자산을 활용해, 각 Toolbox 결과를 검증 가능한 통합 GeoAI 정보서비스로 표준화하고, 한국어·인도네시아어·영어를 지원하며, CPU 우선 Docker 개발환경에서 검증하고 Kubernetes 운영환경까지 안전하게 확장하라.
