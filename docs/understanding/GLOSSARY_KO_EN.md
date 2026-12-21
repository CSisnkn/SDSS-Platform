# 발표자를 위한 한영 용어 사전

| 필드 | 값 |
|---|---|
| updated_at | 2026-11-25 KST — 레거시 React 공통 결과 검토·proxy·review 용어 추가 |
| source_commit | 기준 76949f650123653f30841507feebc7678aaea151 + 148–157 검증 작업파일 raw SHA (관측 시점 작업파일; 최종 Git 게시의 바이트 보존은 별도 확인) |
| evidence_paths | `docs/implementation/00_next_session_handoff.md`; `evidence/integration/ml-readiness-resume-20261017.json`; `evidence/integration/resume-tests-script-20261017.log`; `backend/app/data/service.py`; `backend/app/ml/service.py`; `frontend/src/GeoQuery.tsx`; `backend/app/dataset_lineage.py`; `docs/implementation/35_dataset_lineage_verification.md`; `evidence/integration/dataset-lineage-tests-20261017.log`; `evidence/integration/dataset-lineage-full-tests-20261017.log`; `evidence/integration/dataset-lineage-synthetic-20261017.json`; `backend/app/dataset_lineage_api.py`; `docs/implementation/36_dataset_lineage_api_plan.md`; `docs/implementation/37_dataset_lineage_ui.md`; `evidence/integration/dataset-lineage-api-independent-tests-20261017.log`; `evidence/integration/dataset-lineage-api-full-tests-20261017.log`; `evidence/integration/dataset-lineage-ui-build-20261017.log`; `evidence/integration/dataset-lineage-api-live-20261017.json`; `backend/app/job_lineage.py`; `backend/app/job_lineage_api.py`; `docs/implementation/38_job_lineage_validation.md`; `docs/implementation/39_job_lineage_ui.md`; `evidence/integration/job-lineage-tests-20261017.log`; `evidence/integration/job-lineage-full-tests-20261017.log`; `evidence/integration/job-lineage-ui-build-20261017.log`; `evidence/integration/job-lineage-live-20261017.json`; `backend/app/workflow_lineage.py`; `backend/app/workflow_lineage_api.py`; `backend/app/lineage_batch.py`; `docs/implementation/40_workflow_lineage_validation.md`; `docs/implementation/41_workflow_lineage_ui.md`; `evidence/integration/workflow-lineage-independent-tests-20261017.log`; `evidence/integration/workflow-lineage-full-tests-20261017.log`; `evidence/integration/workflow-lineage-ui-build-20261017.log`; `evidence/integration/workflow-lineage-live-20261017.json`; `docs/implementation/42_catalog_insights_navigation.md`; `docs/implementation/43_catalog_insight_data_contract.md`; `frontend/src/CatalogInsights.tsx`; `frontend/src/catalogNavigation.ts`; `evidence/integration/catalog-insights-navigation-tests-20261017.log`; `evidence/integration/catalog-navigation-independent-ui-tests-20261017.log`; `evidence/integration/catalog-insights-navigation-build-20261017.log`; `evidence/integration/catalog-insights-browser-20261017.json`; `backend/app/ml/split_validation.py`; `scripts/validate_training_split_repair.py`; `docs/implementation/44_ml_split_repair_validation.md`; `evidence/integration/ml-split-validation-tests-20261017.log`; `evidence/integration/ml-split-validation-independent-20261017.log`; `evidence/integration/ml-split-validation-full-tests-20261017.log`; `evidence/integration/ml-split-repair-validation-live-final-20261017.json`; `evidence/integration/ml-split-validation-live-integrity-20261017.json`; `backend/app/data/recovery_terminal.py`; `scripts/inspect_recovery_terminal.py`; `docs/implementation/45_recovery_terminal_reconciliation.md`; `evidence/integration/recovery-terminal-tests-20261017.log`; `evidence/integration/recovery-terminal-independent-20261017.log`; `evidence/integration/recovery-terminal-full-tests-20261017.log`; `evidence/integration/recovery-terminal-live-final-20261017.json`; `evidence/integration/recovery-terminal-live-integrity-20261017.json`; `backend/app/data/recovery_aggregate.py`; `scripts/inspect_recovery_aggregate.py`; `docs/implementation/46_recovery_aggregate_reconciliation.md`; `evidence/integration/recovery-aggregate-tests-20261017.log`; `evidence/integration/recovery-aggregate-independent-20261017.log`; `evidence/integration/recovery-aggregate-full-tests-20261017.log`; `evidence/integration/recovery-aggregate-live-final-20261017.json`; `evidence/integration/recovery-aggregate-live-integrity-20261017.json`; `backend/app/data/recovery_crop.py`; `scripts/inspect_recovery_crop.py`; `docs/implementation/47_recovery_crop_reconciliation.md`; `evidence/integration/recovery-crop-tests-20261017.log`; `evidence/integration/recovery-crop-independent-20261017.log`; `evidence/integration/recovery-crop-full-tests-20261017.log`; `evidence/integration/recovery-crop-live-final-20261017.json`; `evidence/integration/recovery-crop-live-integrity-20261017.json`; `backend/app/data/recovery_raster_headers.py`; `scripts/inspect_recovery_raster_headers.py`; `docs/implementation/48_recovery_raster_header_validation.md`; `evidence/integration/recovery-raster-headers-tests-20261017.log`; `evidence/integration/recovery-raster-headers-independent-20261017.log`; `evidence/integration/recovery-raster-headers-live-final-20261017.json`; `evidence/integration/recovery-raster-headers-full-tests-20261017.log`; `evidence/integration/recovery-raster-headers-live-integrity-20261017.json`; `backend/app/data/recovery_raster_content.py`; `scripts/inspect_recovery_raster_content.py`; `docs/implementation/49_recovery_raster_content_validation.md`; `evidence/integration/recovery-raster-content-tests-20261017.log`; `evidence/integration/recovery-raster-content-independent-20261017.log`; `evidence/integration/recovery-raster-content-live-final-20261017.json`; `evidence/integration/recovery-raster-content-full-tests-20261017.log`; `evidence/integration/recovery-raster-content-live-integrity-20261017.json`; `backend/app/data/recovery_auxiliary_content.py`; `scripts/inspect_recovery_auxiliary_content.py`; `docs/implementation/50_recovery_auxiliary_content_validation.md`; `evidence/integration/recovery-auxiliary-content-tests-20261017.log`; `evidence/integration/recovery-auxiliary-content-independent-20261017.log`; `evidence/integration/recovery-auxiliary-content-live-final-20261017.json`; `evidence/integration/recovery-auxiliary-content-full-tests-20261017.log`; `evidence/integration/recovery-auxiliary-content-live-integrity-20261017.json`; `backend/app/data/recovery_auxiliary_headers.py`; `scripts/inspect_recovery_auxiliary_headers.py`; `docs/implementation/51_recovery_auxiliary_headers_validation.md`; `evidence/integration/recovery-auxiliary-headers-tests-20261017.log`; `evidence/integration/recovery-auxiliary-headers-independent-20261017.log`; `evidence/integration/recovery-auxiliary-headers-live-final-20261017.json`; `evidence/integration/recovery-auxiliary-headers-full-tests-20261017.log`; `evidence/integration/recovery-auxiliary-headers-live-integrity-20261017.json`; `backend/app/data/recovery_boundary.py`; `scripts/inspect_recovery_boundary.py`; `docs/implementation/52_recovery_boundary_validation.md`; `evidence/integration/recovery-boundary-tests-20261017.log`; `evidence/integration/recovery-boundary-independent-20261017.log`; `evidence/integration/recovery-boundary-live-final-20261017.json`; `evidence/integration/recovery-boundary-full-tests-20261017.log`; `evidence/integration/recovery-boundary-live-integrity-20261017.json`; `backend/app/data/recovery_boundary_topology.py`; `scripts/inspect_recovery_boundary_topology.py`; `docs/implementation/53_recovery_boundary_topology_validation.md`; `evidence/integration/recovery-boundary-topology-tests-20261017.log`; `evidence/integration/recovery-boundary-topology-independent-20261017.log`; `evidence/integration/recovery-boundary-topology-live-final-20261017.json`; `evidence/integration/recovery-boundary-topology-full-tests-20261017.log`; `evidence/integration/recovery-boundary-topology-live-integrity-20261017.json`; `backend/app/data/recovery_boundary_relations.py`; `scripts/inspect_recovery_boundary_relations.py`; `docs/implementation/54_recovery_boundary_relations_validation.md`; `evidence/integration/recovery-boundary-relations-tests-20261017.log`; `evidence/integration/recovery-boundary-relations-independent-20261017.log`; `evidence/integration/recovery-boundary-relations-live-final-20261017.json`; `evidence/integration/recovery-boundary-relations-full-tests-20261017.log`; `evidence/integration/recovery-boundary-relations-live-integrity-20261017.json`; `backend/app/data/recovery_source_footprints.py`; `scripts/inspect_recovery_source_footprints.py`; `docs/implementation/55_recovery_source_footprints_validation.md`; `evidence/integration/recovery-source-footprints-tests-20261017.log`; `evidence/integration/recovery-source-footprints-independent-20261017.log`; `evidence/integration/recovery-source-footprints-live-final-20261017.json`; `evidence/integration/recovery-source-footprints-full-tests-20261017.log`; `evidence/integration/recovery-source-footprints-live-integrity-20261017.json`; `backend/app/data/recovery_source_split_overlap.py`; `scripts/inspect_recovery_source_split_overlap.py`; `docs/implementation/56_recovery_source_split_overlap_validation.md`; `evidence/integration/recovery-source-split-overlap-tests-20261017.log`; `evidence/integration/recovery-source-split-overlap-independent-20261017.log`; `evidence/integration/recovery-source-split-overlap-plan-check-20261017.log`; `evidence/integration/recovery-source-split-overlap-live-final-20261017.json`; `evidence/integration/recovery-source-split-overlap-full-tests-20261017.log`; `evidence/integration/recovery-source-split-overlap-live-integrity-20261017.json`; `backend/app/data/recovery_readiness_comparison.py`; `scripts/inspect_recovery_readiness_comparison.py`; `docs/implementation/57_recovery_readiness_comparison_validation.md`; `evidence/integration/recovery-readiness-comparison-tests-20261017.log`; `evidence/integration/recovery-readiness-comparison-independent-20261017.log`; `evidence/integration/recovery-readiness-comparison-live-final-20261017.json`; `evidence/integration/recovery-readiness-comparison-full-tests-20261017.log`; `evidence/integration/recovery-readiness-comparison-live-integrity-20261017.json`; `backend/app/data/readiness_connectivity_witness.py`; `tests/test_readiness_connectivity_witness.py`; `docs/implementation/58_readiness_connectivity_witness_validation.md`; `evidence/integration/readiness-connectivity-witness-related-20261017.log`; `evidence/integration/readiness-connectivity-witness-independent-20261017.log`; `evidence/integration/readiness-connectivity-witness-live-absence-20261017.json`; `evidence/integration/readiness-connectivity-witness-full-tests-20261017.log`; `evidence/integration/readiness-connectivity-witness-live-integrity-20261017.json`; `backend/app/data/readiness_connectivity_envelope.py`; `tests/test_readiness_connectivity_envelope.py`; `docs/implementation/59_readiness_connectivity_envelope_validation.md`; `evidence/integration/readiness-connectivity-envelope-related-20261017.log`; `evidence/integration/readiness-connectivity-envelope-independent-20261017.log`; `evidence/integration/readiness-connectivity-envelope-live-absence-20261017.json`; `evidence/integration/readiness-connectivity-envelope-live-validation-20261017.json`; `evidence/integration/readiness-connectivity-envelope-full-tests-20261017.log`; `evidence/integration/readiness-connectivity-envelope-live-integrity-20261017.json`; `backend/app/ml/readiness.py`; `backend/app/ml/readiness_connectivity_adapter.py`; `tests/test_readiness_connectivity_adapter.py`; `docs/implementation/60_readiness_connectivity_adapter_validation.md`; `evidence/integration/readiness-connectivity-adapter-related-20261017.log`; `evidence/integration/readiness-connectivity-adapter-independent-20261017.log`; `evidence/integration/readiness-connectivity-adapter-ast-parity-20261017.json`; `evidence/integration/readiness-connectivity-adapter-live-saved-state-20261017.json`; `evidence/integration/readiness-connectivity-adapter-full-tests-20261017.log`; `evidence/integration/readiness-connectivity-adapter-live-integrity-20261017.json`; `scripts/run_experiment.py`; `tests/test_readiness_connectivity_cli.py`; `docs/implementation/61_readiness_connectivity_cli_validation.md`; `evidence/integration/readiness-connectivity-cli-related-20261017.log`; `evidence/integration/readiness-connectivity-cli-independent-20261017.log`; `evidence/integration/readiness-connectivity-cli-live-help-20261017.json`; `evidence/integration/readiness-connectivity-cli-ast-parity-20261017.json`; `evidence/integration/readiness-connectivity-cli-full-tests-20261017.log`; `evidence/integration/readiness-connectivity-cli-live-integrity-20261017.json`; `docs/implementation/62_readiness_connectivity_real_validation.md`; `data/first-group/readiness-connectivity-20261017.json`; `evidence/integration/readiness-connectivity-real-preflight-20261017.json`; `evidence/integration/readiness-connectivity-real-execution-20261017.json`; `evidence/integration/readiness-connectivity-real-validation-20261017.json`; `evidence/integration/readiness-connectivity-real-independent-20261017.log`; `evidence/integration/readiness-connectivity-real-token-membership-20261017.json`; `evidence/integration/readiness-connectivity-real-live-integrity-20261017.json`; `backend/app/data/readiness_connectivity_lineage.py`; `scripts/inspect_readiness_connectivity_lineage.py`; `tests/test_readiness_connectivity_lineage.py`; `docs/implementation/63_readiness_connectivity_lineage_validation.md`; `evidence/integration/readiness-connectivity-lineage-related-20261017.log`; `evidence/integration/readiness-connectivity-lineage-independent-20261017.log`; `evidence/integration/readiness-connectivity-lineage-live-cli-20261017.log`; `evidence/integration/readiness-connectivity-lineage-live-20261017.json`; `evidence/integration/readiness-connectivity-lineage-full-tests-20261017.log`; `evidence/integration/readiness-connectivity-lineage-live-integrity-20261017.json`; `docs/implementation/64_readiness_source_identity_contract.md`; `evidence/integration/readiness-source-identity-related-20261017.log`; `evidence/integration/readiness-source-identity-independent-20261017.log`; `evidence/integration/readiness-source-identity-full-tests-20261017.log`; `evidence/integration/readiness-source-identity-live-integrity-20261017.json`; `docs/implementation/65_readiness_source_identity_consumer.md`; `evidence/integration/readiness-source-identity-consumer-related-20261017.log`; `evidence/integration/readiness-source-identity-consumer-independent-20261017.log`; `evidence/integration/readiness-source-identity-consumer-live-cli-20261017.log`; `evidence/integration/readiness-source-identity-consumer-live-legacy-20261017.json`; `evidence/integration/readiness-source-identity-consumer-live-legacy-validation-20261017.json`; `evidence/integration/readiness-source-identity-consumer-full-tests-20261017.log`; `evidence/integration/readiness-source-identity-consumer-live-integrity-20261017.json`; `data/first-group/readiness-source-identity-20261017.json`; `evidence/integration/readiness-source-identity-real-preflight-20261017.json`; `evidence/integration/readiness-source-identity-real-execution-20261017.json`; `evidence/integration/readiness-source-identity-real-cli-20261017.log`; `evidence/integration/readiness-source-identity-real-lineage-20261017.json`; `evidence/integration/readiness-source-identity-real-lineage-cli-20261017.log`; `evidence/integration/readiness-source-identity-real-validation-20261017.json`; `evidence/integration/readiness-source-identity-real-independent-20261017.json`; `evidence/integration/readiness-source-identity-real-live-integrity-20261017.json`; `docs/implementation/66_readiness_source_identity_real_validation.md`; `backend/app/readiness_source_identity_api.py`; `backend/app/main.py`; `tests/test_readiness_source_identity_api.py`; `frontend/src/AgentCenter.tsx`; `frontend/src/ReadinessSourceIdentityDiagnostics.tsx`; `frontend/src/readinessSourceIdentityAdapter.ts`; `frontend/src/readinessSourceIdentityAdapter.test.mjs`; `frontend/src/readiness-source-identity.css`; `docs/implementation/67_readiness_source_identity_api.md`; `docs/implementation/68_readiness_source_identity_ui.md`; `evidence/integration/readiness-source-identity-api-related-20261017.log`; `evidence/integration/readiness-source-identity-api-independent-20261017.log`; `evidence/integration/readiness-source-identity-api-live-20261017.json`; `evidence/integration/readiness-source-identity-api-ui-full-tests-20261017.log`; `evidence/integration/readiness-source-identity-ui-adapter-20261017.log`; `evidence/integration/readiness-source-identity-ui-tests-20261017.log`; `evidence/integration/readiness-source-identity-ui-build-20261017.log`; `evidence/integration/readiness-source-identity-ui-independent-20261017.log`; `evidence/integration/readiness-source-identity-ui-live-20261017.json`; `evidence/integration/readiness-source-identity-ui-console-20261017.json`; `evidence/integration/readiness-source-identity-api-ui-live-integrity-20261017.json`; `backend/app/ml/candidate_plan_lineage.py`; `scripts/inspect_candidate_plan_lineage.py`; `tests/test_candidate_plan_lineage.py`; `docs/implementation/69_candidate_plan_lineage.md`; `evidence/integration/candidate-plan-lineage-related-20261017.log`; `evidence/integration/candidate-plan-lineage-independent-20261017.log`; `evidence/integration/candidate-plan-lineage-live-20261017.json`; `evidence/integration/candidate-plan-lineage-live-cli-20261017.log`; `evidence/integration/candidate-plan-lineage-full-tests-20261017.log`; `evidence/integration/candidate-plan-lineage-live-integrity-20261017.json`; `backend/app/ml/split_planning.py`; `backend/app/ml/split_json_io.py`; `tests/test_split_bounded_io.py`; `docs/implementation/70_split_bounded_io.md`; `evidence/integration/split-bounded-io-related-20261017.log`; `evidence/integration/split-bounded-io-independent-20261017.log`; `evidence/integration/split-bounded-io-live-20261017.json`; `evidence/integration/split-bounded-io-live-run-20261017.log`; `evidence/integration/split-bounded-io-full-tests-20261017.log`; `evidence/integration/split-bounded-io-live-integrity-20261017.json`; `backend/app/ml/candidate_materialization.py`; `scripts/materialize_split_candidate.py`; `tests/test_candidate_materialization.py`; `docs/implementation/71_candidate_materialization.md`; `evidence/integration/candidate-materialization-related-20261017.log`; `evidence/integration/candidate-materialization-independent-20261017.log`; `evidence/integration/candidate-materialization-live-cli-20261017.log`; `evidence/integration/candidate-materialization-live-validation-20261017.json`; `evidence/integration/candidate-materialization-full-tests-20261017.log`; `evidence/integration/candidate-materialization-live-integrity-20261017.json`; `evidence/integration/candidate-materialization-live-20261017/plan.json`; `evidence/integration/candidate-materialization-live-20261017/candidate.json`; `evidence/integration/candidate-materialization-live-20261017/receipt.json`; `backend/app/ml/candidate_staging.py`; `scripts/stage_split_candidate.py`; `tests/test_candidate_staging.py`; `docs/implementation/72_candidate_staging.md`; `evidence/integration/candidate-staging-related-20261017.log`; `evidence/integration/candidate-staging-independent-20261017.log`; `evidence/integration/candidate-staging-live-cli-20261017.log`; `evidence/integration/candidate-staging-live-validation-20261017.json`; `evidence/integration/candidate-staging-full-tests-20261017.log`; `evidence/integration/candidate-staging-live-integrity-20261017.json`; `data/first-group-candidate-qa-stage-20261017/candidate.json`; `data/first-group-candidate-qa-stage-20261017/staging-receipt.json`; `backend/app/ml/candidate_readiness_qa.py`; `scripts/assess_staged_candidate.py`; `tests/test_candidate_readiness_qa.py`; `docs/implementation/73_candidate_readiness_qa.md`; `evidence/integration/candidate-readiness-qa-related-20261017.log`; `evidence/integration/candidate-readiness-qa-independent-20261017.log`; `evidence/integration/candidate-readiness-qa-live-cli-20261017.log`; `evidence/integration/candidate-readiness-qa-live-execution-20261017.json`; `evidence/integration/candidate-readiness-qa-live-validation-20261017.json`; `evidence/integration/candidate-readiness-qa-full-tests-20261017.log`; `evidence/integration/candidate-readiness-qa-live-integrity-20261017.json`; `data/first-group-candidate-readiness-qa-20261017/readiness.json`; `data/first-group-candidate-readiness-qa-20261017/qa-receipt.json`; `backend/app/ml/candidate_qa_comparison.py`; `backend/app/candidate_qa_comparison_api.py`; `tests/test_candidate_qa_comparison.py`; `frontend/src/CandidateQaComparisonDiagnostics.tsx`; `frontend/src/candidateQaComparisonAdapter.ts`; `frontend/src/candidateQaComparisonAdapter.test.mjs`; `frontend/src/candidate-qa-comparison.css`; `docs/implementation/74_candidate_qa_comparison_api.md`; `docs/implementation/75_candidate_qa_comparison_ui.md`; `evidence/integration/candidate-qa-comparison-related-20261017.log`; `evidence/integration/candidate-qa-comparison-independent-20261017.log`; `evidence/integration/candidate-qa-comparison-ui-adapter-20261017.log`; `evidence/integration/candidate-qa-comparison-ui-tests-20261017.log`; `evidence/integration/candidate-qa-comparison-ui-build-20261017.log`; `evidence/integration/candidate-qa-comparison-ui-independent-20261017.log`; `evidence/integration/candidate-qa-comparison-live-http-20261017.json`; `evidence/integration/candidate-qa-comparison-ui-live-20261017.json`; `evidence/integration/candidate-qa-comparison-ui-console-before-fix-20261017.json`; `evidence/integration/candidate-qa-comparison-ui-console-after-fix-20261017.json`; `evidence/integration/candidate-qa-comparison-full-tests-20261017.log`; `evidence/integration/candidate-qa-comparison-live-integrity-20261017.json`; `backend/app/ml/bare_class_requirements.py`; `scripts/inspect_bare_class_requirements.py`; `tests/test_bare_class_requirements.py`; `docs/implementation/76_bare_class_requirements.md`; `evidence/integration/bare-class-requirements-related-20261017.log`; `evidence/integration/bare-class-requirements-independent-20261017.log`; `evidence/integration/bare-class-requirements-independent-arithmetic-20261017.json`; `evidence/integration/bare-class-requirements-live-20261017.json`; `evidence/integration/bare-class-requirements-live-cli-20261017.log`; `evidence/integration/bare-class-requirements-live-validation-20261017.json`; `evidence/integration/bare-class-requirements-full-tests-20261017.log`; `evidence/integration/bare-class-requirements-live-integrity-20261017.json`; `backend/app/execution_input_binding.py`; `tests/test_execution_input_binding.py`; `docs/implementation/77_execution_input_binding.md`; `evidence/integration/execution-input-binding-related-20261017.log`; `evidence/integration/execution-input-binding-independent-20261017.log`; `evidence/integration/execution-input-binding-live-validation-20261017.json`; `evidence/integration/execution-input-binding-live-replay-20261017.py`; `evidence/integration/execution-input-binding-full-tests-20261017.log`; `evidence/integration/execution-input-binding-live-integrity-20261017.json`; `backend/app/execution_binding_capture.py`; `backend/app/job_inputs.py`; `backend/app/gmais_api.py`; `tests/test_execution_binding_capture.py`; `docs/implementation/78_submission_binding_capture.md`; `evidence/integration/submission-binding-capture-related-20261017.log`; `evidence/integration/submission-binding-capture-independent-20261017.log`; `evidence/integration/submission-binding-capture-compat-before-20261017.json`; `evidence/integration/submission-binding-capture-compat-after-20261017.json`; `evidence/integration/submission-binding-capture-compat-runner-20261017.py`; `evidence/integration/submission-binding-capture-live-legacy-20261017.json`; `evidence/integration/submission-binding-capture-full-tests-20261017.log`; `evidence/integration/submission-binding-capture-live-integrity-20261017.json`; `backend/app/job_execution_binding_capture.py`; `backend/app/job_execution_binding_capture_api.py`; `tests/test_job_execution_binding_capture.py`; `frontend/src/StoredExecutionBindingCapture.tsx`; `frontend/src/storedExecutionBindingCaptureAdapter.ts`; `frontend/src/storedExecutionBindingCaptureAdapter.test.mjs`; `frontend/src/stored-execution-binding-capture.css`; `docs/implementation/79_stored_binding_capture_api.md`; `docs/implementation/80_stored_binding_capture_ui.md`; `evidence/integration/stored-binding-capture-related-20261017.log`; `evidence/integration/stored-binding-capture-live-api-20261017.json`; `evidence/integration/stored-binding-capture-live-ui-20261017.json`; `evidence/integration/stored-binding-capture-ui-adapter-20261017.log`; `evidence/integration/stored-binding-capture-ui-tests-20261017.log`; `evidence/integration/stored-binding-capture-ui-build-20261017.log`; `evidence/integration/job-execution-binding-capture-independent-20261017.log`; `evidence/integration/stored-execution-binding-capture-ui-independent-20261017.log`; `evidence/integration/stored-binding-capture-full-tests-20261017.log`; `evidence/integration/stored-binding-capture-live-integrity-20261017.json`; `backend/app/stored_job_binding_handoff.py`; `tests/test_stored_job_binding_handoff.py`; `docs/implementation/81_stored_job_binding_handoff.md`; `evidence/integration/stored-job-binding-handoff-related-20261017.log`; `evidence/integration/stored-binding-handoff-independent-20261017.log`; `evidence/integration/stored-binding-handoff-live-validation-20261017.json`; `evidence/integration/stored-binding-handoff-live-replay-20261017.py`; `evidence/integration/stored-binding-handoff-full-tests-20261017.log`; `evidence/integration/stored-binding-handoff-live-integrity-20261017.json`; `backend/app/stored_job_binding_handoff_store.py`; `tests/test_stored_job_binding_handoff_store.py`; `docs/implementation/82_stored_job_binding_handoff_store.md`; `evidence/integration/stored-binding-store-adapter-related-20261017.log`; `evidence/integration/stored-binding-store-adapter-independent-20261017.log`; `evidence/integration/stored-binding-store-adapter-live-validation-20261017.json`; `evidence/integration/stored-binding-store-adapter-live-check-20261017.py`; `evidence/integration/stored-binding-store-adapter-full-tests-20261017.log`; `evidence/integration/stored-binding-store-adapter-live-integrity-20261017.json`; `backend/app/stored_current_binding_preflight.py`; `tests/test_stored_current_binding_preflight.py`; `docs/implementation/83_stored_current_binding_preflight.md`; `evidence/integration/stored-current-binding-preflight-related-20261017.log`; `evidence/integration/stored-current-binding-independent-20261017.log`; `evidence/integration/stored-current-binding-live-validation-20261017.json`; `evidence/integration/stored-current-binding-live-check-20261017.py`; `evidence/integration/stored-current-binding-full-tests-20261017.log`; `evidence/integration/stored-current-binding-live-integrity-20261017.json`; `backend/app/stored_current_binding_preflight_api.py`; `tests/test_stored_current_binding_preflight_api.py`; `docs/implementation/84_current_input_preflight_api.md`; `docs/implementation/85_current_input_preflight_ui.md`; `frontend/src/CurrentInputPreflight.tsx`; `frontend/src/currentInputPreflightAdapter.ts`; `frontend/src/currentInputPreflightAdapter.test.mjs`; `frontend/src/current-input-preflight.css`; `evidence/integration/current-input-preflight-api-related-20261017.log`; `evidence/integration/stored-current-binding-api-independent-20261017.log`; `evidence/integration/current-input-preflight-live-api-20261017.json`; `evidence/integration/current-input-preflight-live-ui-20261017.json`; `evidence/integration/current-input-preflight-ui-desktop-20261017.jpg`; `evidence/integration/current-input-preflight-ui-adapter-20261017.log`; `evidence/integration/current-input-preflight-ui-tests-20261017.log`; `evidence/integration/current-input-preflight-ui-independent-20261017.log`; `evidence/integration/current-input-preflight-ui-build-20261017.log`; `evidence/integration/current-input-preflight-full-tests-20261017.log`; `evidence/integration/current-input-preflight-live-integrity-20261017.json`; `backend/app/workflow_node_input_handoff.py`; `tests/test_workflow_node_input_handoff.py`; `docs/implementation/86_workflow_node_input_handoff.md`; `evidence/integration/workflow-node-handoff-related-20261017.log`; `evidence/integration/workflow-node-handoff-independent-20261017.log`; `evidence/integration/workflow-node-handoff-full-tests-20261017.log`; `evidence/integration/workflow-node-handoff-live-integrity-20261017.json`; `evidence/integration/workflow-node-handoff-catalog-observation-20261017.json`; `evidence/integration/workflow-node-handoff-runtime-start-20261017.json`; `evidence/integration/workflow-node-handoff-full-interrupted-before-final-freeze-20261017.log`; `backend/app/workflow_node_input_handoff_api.py`; `tests/test_workflow_node_input_handoff_api.py`; `docs/implementation/87_workflow_node_handoff_api.md`; `docs/implementation/88_workflow_node_handoff_ui.md`; `frontend/src/WorkflowNodeHandoff.tsx`; `frontend/src/workflowNodeHandoffAdapter.ts`; `frontend/src/workflowNodeHandoffAdapter.test.mjs`; `frontend/src/workflow-node-handoff.css`; `evidence/integration/workflow-node-handoff-canonical-fixture-20261017.json`; `evidence/integration/workflow-node-handoff-api-related-20261017.log`; `evidence/integration/workflow-node-handoff-api-independent-20261017.log`; `evidence/integration/workflow-node-handoff-api-live-api-20261017.json`; `evidence/integration/workflow-node-handoff-api-live-ui-20261017.json`; `evidence/integration/workflow-node-handoff-api-full-tests-20261017.log`; `evidence/integration/workflow-node-handoff-api-live-integrity-20261017.json`; `evidence/integration/workflow-node-handoff-ui-adapter-20261017.log`; `evidence/integration/workflow-node-handoff-ui-tests-20261017.log`; `evidence/integration/workflow-node-handoff-ui-independent-20261017.log`; `evidence/integration/workflow-node-handoff-ui-build-20261017.log`; `evidence/integration/workflow-node-handoff-ui-desktop-20261017.jpg`; `backend/app/workflow_job_request_handoff.py`; `tests/test_workflow_job_request_handoff.py`; `docs/implementation/89_workflow_job_request_handoff.md`; `evidence/integration/full-job-handoff-related-20261017.log`; `evidence/integration/full-job-handoff-independent-20261017.log`; `evidence/integration/full-job-handoff-initial-format-gap-20261017.log`; `evidence/integration/full-job-handoff-full-tests-20261017.log`; `evidence/integration/full-job-handoff-live-integrity-20261017.json`; `evidence/integration/full-job-handoff-catalog-observation-20261017.json`; `evidence/integration/full-job-handoff-runtime-start-20261017.json`; `backend/app/workflow_job_request_handoff_api.py`; `tests/test_workflow_job_request_handoff_api.py`; `docs/implementation/90_full_job_handoff_api.md`; `docs/implementation/91_full_job_handoff_ui.md`; `frontend/src/FullJobHandoff.tsx`; `frontend/src/fullJobHandoffAdapter.ts`; `frontend/src/fullJobHandoffAdapter.test.mjs`; `frontend/src/full-job-handoff.css`; `evidence/integration/full-job-handoff-api-related-20261017.log`; `evidence/integration/full-job-handoff-api-independent-20261017.log`; `evidence/integration/full-job-handoff-api-live-api-20261017.json`; `evidence/integration/full-job-handoff-api-live-ui-20261017.json`; `evidence/integration/full-job-handoff-api-full-tests-20261017.log`; `evidence/integration/full-job-handoff-api-live-integrity-20261017.json`; `evidence/integration/full-job-handoff-ui-adapter-20261017.log`; `evidence/integration/full-job-handoff-ui-tests-20261017.log`; `evidence/integration/full-job-handoff-ui-independent-20261017.log`; `evidence/integration/full-job-handoff-ui-build-20261017.log`; `evidence/integration/full-job-handoff-ui-desktop-20261017.jpg`; `backend/app/schema_formats.py`; `tests/test_schema_formats.py`; `docs/implementation/92_common_datetime_validation.md`; `evidence/integration/common-datetime-related-20261017.log`; `evidence/integration/common-datetime-independent-20261017.log`; `evidence/integration/common-datetime-source-runtime-20261017.json`; `evidence/integration/common-datetime-catalog-observation-20261017.json`; `evidence/integration/common-datetime-next-review-20261017.json`; `evidence/integration/common-datetime-full-tests-20261017.log`; `evidence/integration/common-datetime-live-integrity-20261017.json`; `backend/app/agent_capability_contract.py`; `tests/test_agent_capability_contract.py`; `docs/implementation/93_agent_capability_contract.md`; `evidence/integration/agent-capability-original-gmais-20261017.py`; `evidence/integration/agent-capability-related-20261017.log`; `evidence/integration/agent-capability-independent-20261017.log`; `evidence/integration/agent-capability-source-runtime-20261017.json`; `evidence/integration/agent-capability-next-review-20261017.json`; `evidence/integration/agent-capability-full-tests-20261017.log`; `evidence/integration/agent-capability-live-integrity-20261017.json`; `backend/app/workflow_job_registration_handoff.py`; `tests/test_workflow_job_registration_handoff.py`; `tests/test_workflow_job_registration_handoff_api.py`; `docs/implementation/94_full_job_registration_api.md`; `docs/implementation/95_full_job_registration_ui.md`; `frontend/src/fullJobRegistrationAdapter.ts`; `frontend/src/fullJobRegistrationAdapter.test.mjs`; `evidence/integration/full-job-registration-api-related-20261017.log`; `evidence/integration/full-job-registration-api-independent-20261017.log`; `evidence/integration/full-job-registration-api-live-api-20261017.json`; `evidence/integration/full-job-registration-api-live-ui-20261017.json`; `evidence/integration/full-job-registration-api-full-tests-20261017.log`; `evidence/integration/full-job-registration-api-live-integrity-20261017.json`; `evidence/integration/full-job-registration-api-original-20261017.py`; `evidence/integration/full-job-registration-ui-related-20261017.log`; `evidence/integration/full-job-registration-ui-tests-20261017.log`; `evidence/integration/full-job-registration-ui-independent-20261017.log`; `evidence/integration/full-job-registration-ui-build-20261017.log`; `evidence/integration/full-job-registration-ui-desktop-20261017.png`; `evidence/integration/full-job-registration-ui-blocked-20261017.png`; `backend/app/model_reference_contract.py`; `tests/test_model_reference_contract.py`; `docs/implementation/96_model_reference_contract.md`; `evidence/integration/model-ref-related-20261017.log`; `evidence/integration/model-ref-independent-20261017.log`; `evidence/integration/model-ref-source-runtime-20261017.json`; `evidence/integration/model-ref-full-tests-20261017.log`; `evidence/integration/model-ref-live-integrity-20261017.json`; `evidence/integration/model-ref-next-review-20261017.json`; `evidence/integration/model-ref-original-gmais-20261017.py`; `evidence/integration/model-ref-original-handoff-20261017.py`; `backend/app/experiment_registry.py`; `tests/test_model_version_declaration.py`; `docs/implementation/97_model_version_declaration.md`; `evidence/integration/model-version-related-20261017.log`; `evidence/integration/model-version-independent-20261017.log`; `evidence/integration/model-version-catalog-observation-20261017.json`; `evidence/integration/model-version-original-registry-20261017.py`; `evidence/integration/model-version-initial-tests-20261017.log`; `evidence/integration/model-version-full-tests-20261017.log`; `evidence/integration/model-version-live-integrity-20261017.json`; `evidence/integration/model-version-next-review-20261017.json`; `frontend/src/ModelReview.tsx`; `frontend/src/modelVersionRegistrationAdapter.ts`; `frontend/src/modelVersionRegistrationAdapter.test.mjs`; `frontend/src/model-version-registration.css`; `docs/implementation/98_model_version_registration_api.md`; `docs/implementation/99_model_version_registration_ui.md`; `evidence/integration/model-version-api-related-20261017.log`; `evidence/integration/model-version-api-independent-20261017.log`; `evidence/integration/model-version-api-live-api-20261017.json`; `evidence/integration/model-version-api-live-ui-20261017.json`; `evidence/integration/model-version-api-full-tests-20261017.log`; `evidence/integration/model-version-api-full-tests-corrected-20261017.log`; `evidence/integration/model-version-api-live-integrity-20261017.json`; `evidence/integration/model-version-api-original-main-20261017.py`; `evidence/integration/model-version-api-original-ui-20261017.tsx`; `evidence/integration/model-version-api-next-review-20261017.json`; `evidence/integration/model-version-ui-related-20261017.log`; `evidence/integration/model-version-ui-tests-20261017.log`; `evidence/integration/model-version-ui-independent-20261017.log`; `evidence/integration/model-version-ui-build-20261017.log`; `evidence/integration/model-version-ui-related-layout-20261017.log`; `evidence/integration/model-version-ui-tests-layout-20261017.log`; `evidence/integration/model-version-ui-build-layout-20261017.log`; `evidence/integration/model-version-ui-desktop-final-20261017.png`; `backend/app/model_registration_provenance.py`; `tests/test_model_registration_provenance.py`; `docs/implementation/100_model_registration_provenance_observation.md`; `evidence/integration/model-provenance-focused-20261017.log`; `evidence/integration/model-provenance-related-20261017.log`; `evidence/integration/model-provenance-independent-20261017.log`; `evidence/integration/model-provenance-catalog-observation-20261017.json`; `evidence/integration/model-provenance-live-integrity-20261017.json`; `tests/test_model_registration_provenance_api.py`; `docs/implementation/101_model_registration_provenance_api.md`; `docs/implementation/102_model_registration_provenance_ui.md`; `frontend/src/ModelRegistrationProvenance.tsx`; `frontend/src/modelRegistrationProvenanceAdapter.ts`; `frontend/src/modelRegistrationProvenanceAdapter.test.mjs`; `frontend/src/model-registration-provenance.css`; `evidence/integration/model-provenance-api-focused-20261017.log`; `evidence/integration/model-provenance-api-focused-corrected-20261017.log`; `evidence/integration/model-provenance-api-focused-final-20261017.log`; `evidence/integration/model-provenance-api-related-20261017.log`; `evidence/integration/model-provenance-api-independent-20261017.log`; `evidence/integration/model-provenance-api-live-api-20261017.json`; `evidence/integration/model-provenance-api-live-ui-20261017.json`; `evidence/integration/model-provenance-api-full-tests-20261017.log`; `evidence/integration/model-provenance-api-live-integrity-20261017.json`; `evidence/integration/model-provenance-api-next-review-20261017.json`; `evidence/integration/model-provenance-ui-related-20261017.log`; `evidence/integration/model-provenance-ui-tests-20261017.log`; `evidence/integration/model-provenance-ui-independent-20261017.log`; `evidence/integration/model-provenance-ui-build-20261017.log`; `evidence/integration/model-provenance-ui-desktop-20261017.png`; `backend/app/model_reference_record_comparison.py`; `tests/test_model_reference_record_comparison.py`; `docs/implementation/103_model_reference_record_comparison.md`; `evidence/integration/model-reference-record-focused-20261017.log`; `evidence/integration/model-reference-record-related-20261017.log`; `evidence/integration/model-reference-record-independent-20261017.log`; `evidence/integration/model-reference-record-catalog-observation-20261017.json`; `evidence/integration/model-reference-record-live-integrity-20261017.json`; `backend/app/workflow_job_model_record_handoff.py`; `tests/test_workflow_job_model_record_handoff.py`; `docs/implementation/104_workflow_job_model_record_handoff.md`; `evidence/integration/workflow-model-record-focused-20261017.log`; `evidence/integration/workflow-model-record-related-20261017.log`; `evidence/integration/workflow-model-record-independent-20261017.log`; `evidence/integration/workflow-model-record-catalog-observation-20261017.json`; `evidence/integration/workflow-model-record-live-integrity-20261017.json`; `backend/app/workflow_job_model_record_handoff_api.py`; `tests/test_workflow_job_model_record_handoff_api.py`; `docs/implementation/105_workflow_job_model_record_handoff_api.md`; `docs/implementation/106_workflow_model_record_handoff_ui.md`; `frontend/src/WorkflowModelRecordHandoff.tsx`; `frontend/src/workflowModelRecordHandoffAdapter.ts`; `frontend/src/workflowModelRecordHandoffAdapter.test.mjs`; `frontend/src/workflow-model-record-handoff.css`; `evidence/integration/workflow-model-record-api-focused-20261017.log`; `evidence/integration/workflow-model-record-api-related-20261017.log`; `evidence/integration/workflow-model-record-api-independent-20261017.log`; `evidence/integration/workflow-model-record-api-full-tests-20261017.log`; `evidence/integration/workflow-model-record-api-full-tests-final-20261017.log`; `evidence/integration/workflow-model-record-api-live-api-20261017.json`; `evidence/integration/workflow-model-record-api-live-ui-20261017.json`; `evidence/integration/workflow-model-record-api-live-integrity-20261017.json`; `evidence/integration/workflow-model-record-api-test-compat-baseline-20261017.json`; `evidence/integration/workflow-model-record-api-test-compat-focused-20261017.log`; `evidence/integration/workflow-model-record-api-test-compat-original-20261017.py`; `evidence/integration/workflow-model-record-api-test-compat-result-20261017.json`; `evidence/integration/workflow-model-record-api-next-queue-review-20261017.json`; `evidence/integration/workflow-model-record-ui-related-initial-failure-20261017.log`; `evidence/integration/workflow-model-record-ui-related-20261017.log`; `evidence/integration/workflow-model-record-ui-independent-20261017.log`; `evidence/integration/workflow-model-record-ui-tests-20261017.log`; `evidence/integration/workflow-model-record-ui-build-20261017.log`; `evidence/integration/workflow-model-record-ui-desktop-20261017.png`; `backend/app/workflow_dependency_order.py`; `tests/test_workflow_dependency_order.py`; `backend/app/workflow_policy.py`; `docs/implementation/107_workflow_dependency_order.md`; `evidence/integration/workflow-dependency-order-focused-20261017.log`; `evidence/integration/workflow-dependency-order-focused-final-20261017.log`; `evidence/integration/workflow-dependency-order-related-20261017.log`; `evidence/integration/workflow-dependency-order-independent-20261017.log`; `evidence/integration/workflow-dependency-order-independent-review-20261017.json`; `evidence/integration/workflow-dependency-order-full-tests-20261017.log`; `evidence/integration/workflow-dependency-order-live-integrity-20261017.json`; `evidence/integration/workflow-dependency-order-preflight-20261017.json`; `evidence/integration/workflow-dependency-order-original-gmais_api-20261017.py`; `evidence/integration/workflow-dependency-order-original-workflow_lineage-20261017.py`; `evidence/integration/workflow-dependency-order-original-workflow_policy-20261017.py`; `backend/app/ml/bare_patch_feasibility.py`; `scripts/inspect_bare_patch_feasibility.py`; `tests/test_bare_patch_feasibility.py`; `docs/implementation/108_bare_patch_feasibility.md`; `evidence/integration/bare-class-patch-feasibility-focused-20261017.log`; `evidence/integration/bare-class-patch-feasibility-related-20261017.log`; `evidence/integration/bare-class-patch-feasibility-related-corrected-20261017.log`; `evidence/integration/bare-class-patch-feasibility-independent-20261017.log`; `evidence/integration/bare-class-patch-feasibility-independent-review-20261017.json`; `evidence/integration/bare-class-patch-feasibility-live-20261017.json`; `evidence/integration/bare-class-patch-feasibility-live-cli-20261017.log`; `evidence/integration/bare-class-patch-feasibility-live-integrity-20261017.json`; `evidence/integration/bare-class-patch-feasibility-collection-next-review-20261017.json`; `backend/app/data/recovery_commit_contract.py`; `tests/test_recovery_commit_contract.py`; `docs/implementation/109_area_completion_audit.md`; `docs/implementation/110_recovery_commit_contract.md`; `scripts/collect_training_parallel.py`; `backend/app/data/budget.py`; `evidence/integration/recovery-commit-contract-focused-20261017.log`; `evidence/integration/recovery-commit-contract-focused-final-20261017.log`; `evidence/integration/recovery-commit-contract-focused-final2-20261017.log`; `evidence/integration/recovery-commit-contract-related-20261017.log`; `evidence/integration/recovery-commit-contract-related-final-20261017.log`; `evidence/integration/recovery-commit-contract-related-final2-20261017.log`; `evidence/integration/recovery-commit-contract-independent-before-key-guard-20261017.log`; `evidence/integration/recovery-commit-contract-independent-20261017.log`; `evidence/integration/recovery-commit-contract-independent-final3-20261017.log`; `evidence/integration/recovery-commit-contract-preflight-20261017.json`; `evidence/integration/recovery-commit-contract-live-integrity-20261017.json`; `evidence/integration/recovery-commit-contract-external-dependencies-20261017.json`; `docs/implementation/111_data_pipeline_completion.md`; `docs/implementation/112_lcluc_ml_completion.md`; `docs/implementation/113_lcluc_integration_acceptance.md`; `docs/implementation/114_geollm_technical_review.md`; `backend/app/data/collection_registration.py`; `scripts/register_collection.py`; `tests/test_collection_version_registration.py`; `backend/app/ml/error_analysis.py`; `backend/app/ml/network.py`; `tests/test_ml_error_analysis.py`; `scripts/evaluate_geollm_local.py`; `scripts/evaluate_geollm_tools.py`; `tests/test_geollm_local_evaluation.py`; `tests/test_geollm_tool_evaluation.py`; `evidence/integration/data-pipeline-inventory-20261018.json`; `evidence/integration/data-pipeline-focused-final-20261018.log`; `evidence/integration/data-pipeline-related-final-20261018.log`; `evidence/integration/data-pipeline-independent-20261018.log`; `evidence/integration/data-pipeline-independent-review-20261018.json`; `evidence/integration/lcluc-ml-architecture-20261018.json`; `evidence/integration/lcluc-ml-error-analysis-focused-20261018.log`; `evidence/integration/lcluc-ml-error-analysis-related-20261018.log`; `evidence/integration/lcluc-ml-error-analysis-integrity-20261018.json`; `evidence/integration/lcluc-ml-existing-report-error-analysis-20261018.json`; `evidence/integration/geollm-local-evaluation-20261018.json`; `evidence/integration/geollm-native-tools-20261018.json`; `evidence/integration/geollm-runtime-audit-20261018.json`; `evidence/integration/geollm-evaluation-tests-final3-20261018.log`; `evidence/integration/geollm-independent-tests-final-20261018.log`; `evidence/integration/geollm-independent-review-20261018.json`; `evidence/integration/lcluc-geollm-full-tests-20261018.log`; `evidence/integration/lcluc-geollm-live-integrity-final-20261018.json`; `backend/app/lcluc_workflow.py`; `scripts/run_lcluc_workflow.py`; `tests/test_lcluc_workflow.py`; `docs/implementation/115_lcluc_workflow_executor.md`; `evidence/integration/lcluc-workflow-source-freeze-20261018.json`; `evidence/integration/lcluc-workflow-focused-final4-20261018.log`; `evidence/integration/lcluc-workflow-independent-final2-20261018.log`; `evidence/integration/lcluc-workflow-independent-related-20261018.log`; `evidence/integration/lcluc-workflow-independent-review-20261018.json`; `evidence/integration/lcluc-workflow-full-tests-20261018.log`; `evidence/integration/lcluc-workflow-live-integrity-20261018.json`; `backend/app/lcluc_workflow_api.py`; `tests/test_lcluc_workflow_api.py`; `frontend/src/LclucWorkflowPanel.tsx`; `frontend/src/lclucWorkflowAdapter.ts`; `frontend/src/lclucWorkflowClient.ts`; `frontend/src/lcluc-workflow.css`; `frontend/src/ModelAnalysisWorkspace.tsx`; `docs/implementation/116_lcluc_workflow_api.md`; `docs/implementation/117_lcluc_workflow_ui.md`; `evidence/integration/lcluc-workflow-api-focused-final2-20261018.log`; `evidence/integration/lcluc-workflow-api-independent-tests-20261018.log`; `evidence/integration/lcluc-workflow-api-route-preservation-tests-20261018.log`; `evidence/integration/lcluc-workflow-ui-related-final-20261018.log`; `evidence/integration/lcluc-workflow-ui-tests-final-20261018.log`; `evidence/integration/lcluc-workflow-ui-build-final-20261018.log`; `evidence/integration/lcluc-workflow-ui-browser-20261018.json`; `evidence/integration/lcluc-workflow-api-live-integrity-20261018.json`; `evidence/integration/lcluc-workflow-api-live-route-20261018.json`; `evidence/integration/lcluc-workflow-ui-related-final3-20261018.log`; `evidence/integration/lcluc-workflow-ui-tests-final2-20261018.log`; `evidence/integration/lcluc-workflow-ui-build-final2-20261018.log`; `evidence/integration/lcluc-workflow-api-full-tests-20261018.log`; `evidence/integration/lcluc-workflow-api-related-20261018.log`; `evidence/integration/lcluc-workflow-ui-build-final3-20261018.log`; `evidence/integration/lcluc-workflow-ui-synthetic-desktop-final2-20261018.png`; `frontend/src/lclucChangeMapAdapter.ts`; `frontend/src/LclucWorkflowChangeMap.tsx`; `docs/implementation/118_lcluc_workflow_change_map.md`; `evidence/integration/lcluc-change-map-adapter-focused-20261018.log`; `evidence/integration/lcluc-change-map-ui-related-final-20261018.log`; `evidence/integration/lcluc-change-map-generated-fixture-20261018.json`; `evidence/integration/lcluc-change-map-independent-20261018.log`; `evidence/integration/lcluc-change-map-core-focused-20261018.log`; `evidence/integration/lcluc-change-map-core-api-final-20261018.log`; `evidence/integration/lcluc-change-map-nonempty-initial-diagnostic-20261018.log`; `evidence/integration/lcluc-change-map-ui-tests-20261018.log`; `evidence/integration/lcluc-change-map-ui-build-20261018.log`; `evidence/integration/lcluc-change-map-full-backend-20261018.log`; `evidence/integration/lcluc-change-map-live-integrity-20261018.json`; `evidence/integration/lcluc-change-map-browser-20261018.json`; `evidence/integration/lcluc-change-map-nonempty-20261018.png`; `evidence/integration/lcluc-change-map-empty-20261018.png`; `frontend/src/lclucTransitionAdapter.ts`; `frontend/src/LclucTransitionSummary.tsx`; `evidence/integration/lcluc-transition-adapter-focused-final-20261018.log`; `evidence/integration/lcluc-transition-ui-related-20261018.log`; `evidence/integration/lcluc-transition-independent-20261018.log`; `evidence/integration/lcluc-transition-generated-fixture-20261018.json`; `docs/implementation/119_lcluc_transition_matrix.md`; `evidence/integration/lcluc-transition-ui-tests-20261018.log`; `evidence/integration/lcluc-transition-ui-build-20261018.log`; `evidence/integration/lcluc-transition-ui-build-initial-20261018.log`; `evidence/integration/lcluc-transition-browser-20261018.json`; `evidence/integration/lcluc-transition-live-integrity-20261018.json`; `evidence/integration/lcluc-transition-matrix-final-20261018.png`; `evidence/integration/lcluc-transition-class-map-20261018.png`; `backend/app/model_error_analysis_api.py`; `tests/test_model_error_analysis_api.py`; `docs/implementation/120_model_error_analysis_read.md`; `evidence/integration/model-error-analysis-api-focused-final-20261018.log`; `evidence/integration/model-error-analysis-api-related-20261018.log`; `evidence/integration/model-error-read-route-guards-20261018.log`; `frontend/src/ModelErrorAnalysis.tsx`; `frontend/src/modelErrorAnalysisAdapter.ts`; `frontend/src/modelErrorAnalysisClient.ts`; `frontend/src/model-error-analysis.css`; `docs/implementation/121_model_error_analysis_ui.md`; `evidence/integration/model-error-analysis-ui-related-final2-20261018.log`; `evidence/integration/model-error-analysis-ui-tests-final-20261018.log`; `evidence/integration/model-error-analysis-ui-build-final-20261018.log`; `evidence/integration/model-error-read-independent-20261018.json`; `evidence/integration/model-error-read-browser-20261018.json`; `evidence/integration/model-error-read-live-integrity-20261018.json`; `evidence/integration/model-error-read-backend-all-20261018.log`; `backend/app/ml/per_scene_normalization_contract.py`; `tests/test_per_scene_normalization_contract.py`; `backend/app/ml/normalization.py`; `evidence/integration/per-scene-contract-focused-20261018.log`; `evidence/integration/per-scene-contract-existing-boundaries-20261018.log`; `docs/implementation/122_per_scene_normalization_contract.md`; `evidence/integration/per-scene-contract-independent-20261018.json`; `evidence/integration/per-scene-contract-independent-20261018.log`; `evidence/integration/per-scene-contract-runtime-boundary-20261018.json`; `evidence/integration/per-scene-contract-runtime-boundary-20261018.log`; `evidence/integration/per-scene-contract-live-integrity-20261018.json`; `backend/app/ml/per_scene_normalization_files.py`; `tests/test_per_scene_normalization_files.py`; `evidence/integration/per-scene-files-focused-final-20261018.log`; `evidence/integration/per-scene-files-related-20261018.log`; `evidence/integration/per-scene-files-runtime-comparison-20261018.json`; `evidence/integration/per-scene-files-live-integrity-20261018.json`; `docs/implementation/123_per_scene_normalization_files.md`; `evidence/integration/per-scene-files-independent-20261018.json`; `evidence/integration/per-scene-files-independent-20261018.log`; `evidence/integration/per-scene-files-independent-initial-20261018.json`; `evidence/integration/per-scene-files-independent-initial-20261018.log`; `backend/app/ml/model_checkpoint_manifest.py`; `tests/test_model_checkpoint_manifest.py`; `evidence/integration/model-manifest-read-agent-focused-final-20261018.log`; `evidence/integration/model-manifest-read-root-related-20261018.log`; `evidence/integration/model-manifest-read-runtime-20261018.json`; `evidence/integration/model-manifest-read-live-integrity-20261018.json`; `docs/implementation/124_model_checkpoint_manifest.md`; `evidence/integration/model-manifest-read-independent-20261018.json`; `evidence/integration/model-manifest-read-independent-20261018.log`; `evidence/integration/model-manifest-read-agent-focused-20261018.log`; `backend/app/ml/registered_per_scene_files.py`; `tests/test_registered_per_scene_files.py`; `docs/implementation/125_registered_per_scene_files.md`; `backend/app/dataset_registry.py`; `evidence/integration/registry-normalization-agent-focused-20261018.log`; `evidence/integration/registry-normalization-root-related-20261018.log`; `evidence/integration/registry-normalization-runtime-20261018.json`; `evidence/integration/registry-normalization-live-integrity-20261018.json`; `evidence/integration/registry-normalization-independent-20261018.json`; `evidence/integration/registry-normalization-independent-20261018.log`; `backend/app/ml/pinned_scene_normalization.py`; `tests/test_pinned_scene_normalization.py`; `evidence/integration/pinned-scene-agent-20261018-focused.log`; `evidence/integration/pinned-scene-runtime-20261018.json`; `evidence/integration/pinned-scene-operating-inventory-20261018.json`; `docs/implementation/126_pinned_scene_normalization.md`; `evidence/integration/pinned-scene-root-related-20261018.log`; `evidence/integration/pinned-scene-runtime-initial-20261018.log`; `evidence/integration/pinned-scene-live-integrity-20261018.json`; `evidence/integration/pinned-scene-independent-20261018.json`; `evidence/integration/pinned-scene-independent-20261018.log`; `backend/app/ml/pinned_annual_normalization.py`; `tests/test_pinned_annual_normalization.py`; `evidence/integration/annual-normalization-agent-20261018-focused.log`; `evidence/integration/annual-normalization-operating-inventory-20261018.json`; `docs/implementation/127_pinned_annual_normalization.md`; `evidence/integration/annual-normalization-root-related-20261018.log`; `evidence/integration/annual-normalization-runtime-20261018.json`; `evidence/integration/annual-normalization-live-integrity-20261018.json`; `evidence/integration/annual-normalization-independent-20261018.json`; `evidence/integration/annual-normalization-independent-20261018.log`; `backend/app/ml/registry_temporal_normalization.py`; `tests/test_registry_temporal_normalization.py`; `evidence/integration/temporal-normalization-agent-20261018-focused-final.log`; `evidence/integration/temporal-normalization-agent-20261018-focused.log`; `evidence/integration/temporal-normalization-live-integrity-20261018.json`; `evidence/integration/temporal-normalization-operating-inventory-20261018.json`; `docs/implementation/128_registry_temporal_normalization.md`; `evidence/integration/temporal-normalization-root-related-20261018.log`; `evidence/integration/temporal-normalization-runtime-20261018.json`; `evidence/integration/temporal-normalization-independent-20261018.json`; `evidence/integration/temporal-normalization-independent-20261018.log`; `backend/app/ml/registry_raster_grid_normalization.py`; `tests/test_registry_raster_grid_normalization.py`; `evidence/integration/raster-grid-agent-20261018-focused-final.log`; `evidence/integration/raster-grid-agent-20261018-focused.log`; `evidence/integration/raster-grid-live-integrity-20261018.json`; `evidence/integration/raster-grid-operating-inventory-20261018.json`; `docs/implementation/129_registry_raster_grid_normalization.md`; `evidence/integration/raster-grid-root-related-20261018.log`; `evidence/integration/raster-grid-runtime-20261018.json`; `evidence/integration/raster-grid-independent-20261018.json`; `evidence/integration/raster-grid-independent-20261018.log`; `backend/app/ml/registry_spatial_normalization.py`; `tests/test_registry_spatial_normalization.py`; `evidence/integration/registry-spatial-agent-20261018-focused.log`; `evidence/integration/registry-spatial-live-integrity-20261018.json`; `evidence/integration/registry-spatial-operating-inventory-20261018.json`; `docs/implementation/130_registry_spatial_normalization.md`; `evidence/integration/registry-spatial-root-related-20261018.log`; `evidence/integration/registry-spatial-runtime-20261018.json`; `evidence/integration/registry-spatial-independent-20261018.json`; `evidence/integration/registry-spatial-independent-20261018.log`; `backend/app/ml/registered_quality_mask_files.py`; `tests/test_registered_quality_mask_files.py`; `evidence/integration/quality-mask-agent-20261018-focused.log`; `evidence/integration/quality-mask-operating-inventory-20261018.json`; `docs/implementation/131_registered_quality_mask_files.md`; `evidence/integration/quality-mask-agent-20261018-focused-final.log`; `evidence/integration/quality-mask-root-related-20261018.log`; `evidence/integration/quality-mask-runtime-20261018.json`; `evidence/integration/quality-mask-live-integrity-20261018.json`; `evidence/integration/quality-mask-independent-20261018.json`; `evidence/integration/quality-mask-independent-20261018.log`; `backend/app/ml/registered_quality_mask_grid.py`; `tests/test_registered_quality_mask_grid.py`; `docs/implementation/132_registered_quality_mask_grid.md`; `evidence/integration/mask-grid-agent-20261018-focused.log`; `evidence/integration/mask-grid-independent-20261018.json`; `evidence/integration/mask-grid-independent-20261018.log`; `evidence/integration/mask-grid-operating-inventory-20261018.json`; `evidence/integration/mask-grid-root-related-final-20261018.log`; `evidence/integration/mask-grid-root-related-20261018.log`; `evidence/integration/mask-grid-runtime-20261018.json`; `evidence/integration/mask-grid-live-integrity-20261018.json`; `backend/app/ml/registered_binary_mask_values.py`; `tests/test_registered_binary_mask_values.py`; `evidence/integration/binary-mask-agent-20261018-focused.log`; `docs/implementation/133_registered_binary_mask_values.md`; `evidence/integration/binary-mask-root-related-20261018.log`; `evidence/integration/binary-mask-runtime-20261018.json`; `evidence/integration/binary-mask-live-integrity-20261018.json`; `evidence/integration/binary-mask-operating-inventory-20261018.json`; `evidence/integration/binary-mask-independent-20261018.json`; `evidence/integration/binary-mask-independent-20261018.log`; `backend/app/ml/annual_quality_mask_diagnostics.py`; `tests/test_annual_quality_mask_diagnostics.py`; `docs/implementation/134_annual_quality_mask_diagnostics.md`; `evidence/integration/annual-mask-agent-20261018-focused-final.log`; `evidence/integration/annual-mask-agent-20261018-focused.log`; `evidence/integration/annual-mask-root-related-20261018.log`; `evidence/integration/annual-mask-runtime-20261018.json`; `evidence/integration/annual-mask-live-integrity-20261018.json`; `evidence/integration/annual-mask-operating-inventory-20261018.json`; `evidence/integration/annual-mask-independent-20261018.json`; `evidence/integration/annual-mask-independent-20261018.log`; `backend/app/ml/annual_mask_policy.py`; `tests/test_annual_mask_policy.py`; `docs/implementation/135_annual_mask_policy.md`; `evidence/integration/annual-mask-policy-agent-20261018-focused.log`; `evidence/integration/mask-policy-root-related-20261018.log`; `evidence/integration/mask-policy-runtime-20261018.json`; `evidence/integration/mask-policy-live-integrity-20261018.json`; `evidence/integration/mask-policy-operating-inventory-20261018.json`; `evidence/integration/mask-policy-independent-20261018.json`; `evidence/integration/mask-policy-independent-20261018.log`; `backend/app/annual_diagnostics_service.py`; `tests/test_annual_diagnostics_service.py`; `docs/implementation/136_annual_diagnostics_service.md`; `contracts/internal/lcluc-annual-diagnostics-request.schema.json`; `contracts/internal/lcluc-annual-diagnostics-response.schema.json`; `evidence/integration/diagnostic-service-agent-20261018-focused-final.log`; `evidence/integration/diagnostic-service-agent-20261018-focused-final2.log`; `evidence/integration/diagnostic-service-runtime-20261018.json`; `evidence/integration/diagnostic-service-runtime-final-20261018.log`; `evidence/integration/diagnostic-service-live-integrity-20261018.json`; `evidence/integration/diagnostic-service-operating-inventory-20261018.json`; `evidence/integration/diagnostic-service-root-related-final-20261018.log`; `evidence/integration/diagnostic-service-root-related-20261018.log`; `evidence/integration/diagnostic-service-runtime-20261018.log`; `evidence/integration/diagnostic-service-independent-20261018.json`; `evidence/integration/diagnostic-service-independent-20261018.log`; `backend/app/annual_diagnostics_api.py`; `tests/test_annual_diagnostics_api.py`; `frontend/src/AnnualInputDiagnostics.tsx`; `frontend/src/annualInputDiagnosticsAdapter.ts`; `frontend/src/annualInputDiagnosticsClient.ts`; `frontend/src/annual-input-diagnostics.css`; `evidence/integration/diagnostic-api-agent-20261018-focused-final3.log`; `evidence/integration/annual-input-diagnostics-ui-front-20261018.log`; `evidence/integration/annual-input-diagnostics-ui-build-final2-20261018.log`; `docs/implementation/137_annual_diagnostics_api_ui.md`; `evidence/integration/diagnostic-api-live-http-20261018.json`; `evidence/integration/diagnostic-api-browser-20261018.json`; `evidence/integration/diagnostic-api-operating-inventory-20261018.json`; `evidence/integration/diagnostic-api-live-integrity-20261018.json`; `evidence/integration/diagnostic-api-compat-tests-final2-20261018.log`; `evidence/integration/diagnostic-api-compat-tests-final-20261018.log`; `evidence/integration/diagnostic-api-compat-test-update-20261018.json`; `evidence/integration/diagnostic-api-live-integrity-final-20261018.json`; `evidence/integration/diagnostic-api-root-full-backend-20261018.log`; `evidence/integration/diagnostic-api-root-full-backend-final2-20261018.log`; `evidence/integration/diagnostic-api-final-processes-20261018.json`; `backend/app/data/quality_mask_bundle.py`; `tests/test_quality_mask_bundle.py`; `evidence/integration/quality-mask-bundle-agent-20261018.log`; `docs/implementation/138_quality_mask_bundle.md`; `evidence/integration/quality-mask-bundle-root-related-20261018.log`; `evidence/integration/quality-mask-bundle-independent-20261018.json`; `evidence/integration/quality-mask-bundle-independent-20261018.log`; `evidence/integration/quality-mask-bundle-independent-initial-20261018.json`; `evidence/integration/quality-mask-bundle-independent-initial-20261018.log`; `evidence/integration/quality-mask-bundle-live-integrity-final-20261018.json`; `evidence/integration/quality-mask-bundle-operating-inventory-20261018.json`; `backend/app/data/quality_report_completion.py`; `tests/test_quality_report_completion.py`; `docs/implementation/139_quality_report_completion.md`; `evidence/integration/quality-report-completion-agent-20261018.log`; `evidence/integration/quality-report-completion-agent-final-20261018.log`; `evidence/integration/quality-report-completion-root-related-20261018.log`; `evidence/integration/quality-report-completion-root-related-final2-20261018.log`; `evidence/integration/quality-report-completion-independent-20261018.json`; `evidence/integration/quality-report-completion-independent-20261018.log`; `evidence/integration/quality-report-completion-independent-initial-20261018.json`; `evidence/integration/quality-report-completion-independent-initial-20261018.log`; `evidence/integration/quality-report-completion-live-integrity-final-20261018.json`; `evidence/integration/quality-report-completion-operating-inventory-20261018.json`; `backend/app/data/quality_report_storage.py`; `tests/test_quality_report_storage.py`; `docs/implementation/140_quality_report_storage.md`; `evidence/integration/quality-report-storage-agent-20261018.log`; `evidence/integration/quality-report-storage-agent-initial-20261018.log`; `evidence/integration/quality-report-storage-root-related-final-20261018.log`; `evidence/integration/quality-report-storage-root-related-20261018.log`; `evidence/integration/quality-report-storage-root-related-initial-20261018.log`; `evidence/integration/quality-report-storage-independent-20261018.json`; `evidence/integration/quality-report-storage-independent-20261018.log`; `evidence/integration/quality-report-storage-independent-initial-20261018.json`; `evidence/integration/quality-report-storage-independent-initial-20261018.log`; `evidence/integration/quality-report-storage-independent-pre-native-guard-20261018.json`; `evidence/integration/quality-report-storage-independent-pre-native-guard-20261018.log`; `evidence/integration/quality-report-storage-live-integrity-final-20261018.json`; `evidence/integration/quality-report-storage-operating-inventory-20261018.json`; `backend/app/data/quality_report_preflight.py`; `tests/test_quality_report_preflight.py`; `docs/implementation/141_quality_report_preflight.md`; `evidence/integration/quality-report-preflight-agent-20261018.log`; `evidence/integration/quality-report-preflight-agent-initial-20261018.log`; `evidence/integration/quality-report-preflight-root-related-20261018.log`; `evidence/integration/quality-report-preflight-independent-20261018.json`; `evidence/integration/quality-report-preflight-independent-20261018.log`; `evidence/integration/quality-report-preflight-independent-initial-20261018.json`; `evidence/integration/quality-report-preflight-independent-initial-20261018.log`; `evidence/integration/quality-report-preflight-live-integrity-final-20261018.json`; `evidence/integration/quality-report-preflight-operating-inventory-20261018.json`; `backend/app/data/quality_report_registration.py`; `tests/test_quality_report_registration.py`; `docs/implementation/142_quality_report_registration.md`; `evidence/integration/quality-report-registration-agent-20261018.log`; `evidence/integration/quality-report-registration-agent-initial-20261018.log`; `evidence/integration/quality-report-registration-agent-initial2-20261018.log`; `evidence/integration/quality-report-registration-root-related-20261018.log`; `evidence/integration/quality-report-registration-independent-20261018.py`; `evidence/integration/quality-report-registration-independent-20261018.json`; `evidence/integration/quality-report-registration-independent-20261018.log`; `evidence/integration/quality-report-registration-independent-initial-20261018.py`; `evidence/integration/quality-report-registration-independent-initial-20261018.json`; `evidence/integration/quality-report-registration-independent-initial-20261018.log`; `evidence/integration/quality-report-registration-live-integrity-final-20261018.json`; `evidence/integration/quality-report-registration-operating-inventory-20261018.json`; `scripts/quality_report_cli.py`; `tests/test_quality_report_cli.py`; `docs/implementation/143_quality_report_cli.md`; `evidence/integration/quality-report-cli-agent-20261018.log`; `evidence/integration/quality-report-cli-agent-initial-20261018.log`; `evidence/integration/quality-report-cli-root-related-20261018.log`; `evidence/integration/quality-report-cli-independent-20261018.py`; `evidence/integration/quality-report-cli-independent-20261018.json`; `evidence/integration/quality-report-cli-independent-20261018.log`; `evidence/integration/quality-report-cli-live-integrity-final-20261018.json`; `evidence/integration/quality-report-cli-operating-inventory-20261018.json`; `scripts/collect_samples.py`; `tests/test_collection_raster_declarations.py`; `docs/implementation/144_collection_raster_declarations.md`; `evidence/integration/collection-raster-declarations-agent-20261018.log`; `evidence/integration/collection-raster-declarations-agent-initial-20261018.log`; `evidence/integration/collection-raster-declarations-independent-20261018.py`; `evidence/integration/collection-raster-declarations-independent-20261018.json`; `evidence/integration/collection-raster-declarations-independent-20261018.log`; `evidence/integration/collection-raster-declarations-root-related-20261018.log`; `evidence/integration/collection-raster-declarations-source-scope-20261018.json`; `evidence/integration/collection-raster-declarations-full-20261018.log`; `evidence/integration/collection-raster-declarations-operating-inventory-20261018.json`; `evidence/integration/collection-raster-declarations-live-integrity-final-20261018.json`; `evidence/integration/collection-raster-declarations-live-integrity-initial-20261018.json`; `evidence/integration/collection-raster-declarations-source-scope-20261018.py`; `scripts/collect_training_grid.py`; `tests/test_grid_patch_declarations.py`; `evidence/integration/grid-patch-declarations-agent-20261018.log`; `evidence/integration/grid-patch-declarations-agent-initial-20261018.log`; `evidence/integration/grid-patch-declarations-source-scope-20261018.json`; `evidence/integration/grid-patch-declarations-operating-inventory-20261018.json`; `docs/implementation/145_grid_patch_declarations.md`; `evidence/integration/grid-patch-declarations-independent-20261018.py`; `evidence/integration/grid-patch-declarations-independent-20261018.json`; `evidence/integration/grid-patch-declarations-independent-20261018.log`; `evidence/integration/grid-patch-declarations-live-integrity-final-20261018.json`; `evidence/integration/grid-patch-declarations-root-related-20261018.log`; `evidence/integration/grid-patch-declarations-full-20261018.log`; `evidence/integration/grid-patch-declarations-final-processes-20261018.json`; `scripts/register_dataset_version.py`; `tests/test_source_raster_registration_cli.py`; `evidence/integration/source-raster-registration-cli-agent-20261018.log`; `evidence/integration/source-raster-registration-cli-self-catalog-reproduction-20261018.py`; `evidence/integration/source-raster-registration-cli-self-catalog-reproduction-20261018.json`; `evidence/integration/source-raster-registration-cli-self-catalog-reproduction-20261018.log`; `evidence/integration/source-raster-registration-cli-agent-initial-20261018.log`; `docs/implementation/146_source_raster_registration_cli.md`; `evidence/integration/source-raster-registration-cli-independent-20261018.py`; `evidence/integration/source-raster-registration-cli-independent-20261018.json`; `evidence/integration/source-raster-registration-cli-independent-20261018.log`; `evidence/integration/source-raster-registration-cli-independent-initial-20261018.py`; `evidence/integration/source-raster-registration-cli-independent-initial-20261018.json`; `evidence/integration/source-raster-registration-cli-independent-initial-20261018.log`; `evidence/integration/source-raster-registration-cli-live-integrity-final-20261018.json`; `evidence/integration/source-raster-registration-cli-operating-inventory-20261018.json`; `evidence/integration/source-raster-registration-cli-root-related-20261018.log`; `evidence/integration/source-raster-registration-cli-root-related-initial-20261018.log`; `evidence/integration/source-raster-registration-cli-live-integrity-initial-20261018.json`; `evidence/integration/source-raster-registration-cli-final-processes-20261018.json`; `frontend/src/GeoWorkflowEvidence.tsx`; `frontend/src/geollmWorkflowEvidenceAdapter.ts`; `frontend/src/geollmWorkflowEvidenceClient.ts`; `docs/implementation/147_geollm_workflow_evidence_ui.md`; `evidence/integration/geollm-workflow-evidence-ui-focused-20261018.log`; `evidence/integration/geollm-workflow-evidence-root-backend-20261018.log`; `evidence/integration/geollm-workflow-evidence-root-frontend-20261018.log`; `evidence/integration/geollm-workflow-evidence-build-20261018.log`; `evidence/integration/geollm-workflow-evidence-independent-20261018.py`; `evidence/integration/geollm-workflow-evidence-independent-20261018.json`; `evidence/integration/geollm-workflow-evidence-independent-20261018.log`; `evidence/integration/geollm-workflow-evidence-ui-focused-initial-20261018.log`; `evidence/integration/geollm-workflow-evidence-browser-20261018.json`; `evidence/integration/geollm-workflow-evidence-browser-dom-20261018.txt`; `evidence/integration/geollm-workflow-evidence-browser-20261018.png`; `evidence/integration/geollm-workflow-evidence-map-browser-20261018.png`; `evidence/integration/geollm-workflow-evidence-applied-dom-20261018.txt`; `evidence/integration/geollm-workflow-evidence-applied-browser-20261018.png`; `evidence/integration/geollm-workflow-evidence-browser-http-20261018.log`; `evidence/integration/geollm-workflow-evidence-browser-server-initial-20261018.log`; `evidence/integration/geollm-workflow-evidence-browser-server-initial2-20261018.log`; `evidence/integration/geollm-workflow-evidence-live-integrity-final-20261018.json`; `evidence/integration/geollm-workflow-evidence-dev-server-after-20261018.json`; `evidence/integration/geollm-workflow-evidence-final-processes-20261018.json`; `docs/implementation/152_priority_collection.md`; `docs/implementation/152_targeted_bare_collection_rfc.md`; `docs/implementation/153_priority_collection_split_candidate_qa.md`; `docs/implementation/154_collection_progress_ui.md`; `docs/implementation/155_collection_priority_status_contract.md`; `docs/implementation/157_targeted_bare_plan.md`; `scripts/collect_training_priority.py`; `backend/app/collection_priority_status.py`; `backend/app/data/targeted_bare_plan.py`; `frontend/src/CollectionProgress.tsx`; `frontend/src/collectionProgressAdapter.ts`; `evidence/integration/priority-collection-final-20261018.json`; `evidence/integration/priority-collection-root-tests-final-20261018.log`; `evidence/integration/priority-root-related-20261018.log`; `evidence/integration/collection-progress-ui-focused-final-20261018.log`; `evidence/integration/collection-progress-ui-frontend-20261018.log`; `evidence/integration/collection-progress-ui-build-final-20261018.log`; `evidence/integration/targeted-bare-plan-local-20261018.json`; `evidence/integration/priority-collection-round2-final-20261018.json`; `evidence/integration/priority-ml-20261018-summary.json`; `evidence/integration/priority-ml-20261018-final-verification.json`; `evidence/integration/priority-ml-ui-receipt-20261018.json`; `evidence/integration/priority-collection-independent-20261018.json`; `evidence/integration/collection-progress-ui-candidate-browser-20261018.json`; `evidence/integration/collection-progress-ui-candidate-refresh-final-20261018.png`; `evidence/integration/collection-progress-ui-candidate-refresh-dom-20261018.txt`; `evidence/integration/priority-root-related-final-20261018.log`; `evidence/integration/priority-status-tests-final-20261018.log`; `evidence/integration/priority-collection-round3-final-20261018.json`; `evidence/integration/priority-status-api-final-restored-20261018.json`; `evidence/integration/priority-frontend-isolated-source-20261018.json`; `evidence/integration/priority-frontend-isolated-build-20261018.log`; `evidence/integration/priority-frontend-isolated-tests-initial-20261018.log`; `evidence/integration/priority-frontend-isolated-tests-20261018.log`; `docs/implementation/159_next_collection_candidate_qa.md`; `evidence/integration/priority-frontend-isolated-tests-fixtures-partial-20261018.log`; `evidence/integration/collection-progress-ui-final1464-browser-20261018.json`; `evidence/integration/collection-progress-ui-final1464-dom-20261018.txt`; `evidence/integration/collection-progress-ui-final1464-candidate-20261018.png` |
| confidence | round3 정산·153 후보1106 실제QA·최신1464 UI·격리frontend288 PASS/build120 확인; 159 최종은 별도 대기 |
| status | VERIFIED_REAL 실제수집·153 고정후보QA·최신UI / 157 실행BLOCKED·나지4차단 / round4 PLANNED·159 QA 진행 |

> 경로는 프로젝트 루트 기준이다. 2026-10-17 기존 파일·로그의 기록을 설명한다. 이번 문서 작성 중 학습·수집·시험·배포를 새로 실행하지 않았다. 근거의 수치와 상태는 해당 스냅샷 범위이며 운영 승인과 구별한다.

## 1분 설명

이 플랫폼은 관심지역의 영상을 모아 품질을 확인하고, 허가된 모델로 분석한 뒤 지도와 보고서로 보여주는 구조다. 약어를 모두 외우기보다 아래 용어를 입력·검사·출력 순서로 묶으면 쉽다.

| 용어 | 한국어·쉬운 뜻 | 실제 적용·주의 |
|---|---|---|
| AOI, Area of Interest | 관심영역; 분석할 지도 범위 | UI 연구 bbox는 공식 행정경계 승인과 다름 |
| STAC, SpatioTemporal Asset Catalog | 시공간 자산 카탈로그; 영상 목록 검색대 | `search_stac`; 검색 성공≠바이트 다운로드 |
| Scene / Asset | 촬영 장면 / 밴드 등 구성 파일 | 같은 원본 scene이 평가 split에 걸치면 누출 위험 |
| COG, Cloud Optimized GeoTIFF | 필요한 창만 읽기 쉬운 GeoTIFF | `read_cog_window`; 전송 예산 별도 관리 |
| CRS, Coordinate Reference System | 좌표 기준체계 | 다른 CRS를 그대로 포개면 위치가 틀림 |
| Affine / Grid | 픽셀 위치 변환 / 격자 | 영상·라벨·품질 mask 정합 확인 |
| SCL, Scene Classification Layer | 구름 등 촬영 품질 분류층 | 토지피복 정답과 다른 품질자료 |
| SWIR, Shortwave Infrared | 단파적외선 | B11/B12 20m를 10m 격자로 옮겨도 원정보는 20m |
| Pseudo-label | 의사라벨; 다른 지도의 참조 분류 | Esri/WorldCover 일치도≠독립 현장 정확도 |
| LCLUC, Land Cover and Land Use Change | 토지피복·토지이용 변화 | 현재 기준 구현, 실자료 학습 BLOCKED |
| Semantic segmentation | 의미론적 분할; 픽셀별 분류 | `TinyUNet`; 사진 한 장 전체 분류와 다름 |
| Patch / Epoch / Loss | 작은 영상조각 / 학습 한 순회 / 오차 함수 | 패치 개수만으로 대표성 판단 불가 |
| Train / Validation / Test | 학습 / 조정 확인 / 최종 평가 분할 | 현재 628/233/250, 원본 독립성 검사 별도 |
| Spatial holdout | 지역을 떼어 놓은 평가 | 고정 지역이어도 같은 scene 공유를 다시 검사 |
| OA, Overall Accuracy | 전체 정확도 | 맞춘 픽셀/평가 픽셀; 다수 클래스에 유리할 수 있음 |
| IoU / mIoU | 교집합 대 합집합 / 클래스별 IoU 평균 | `ml/service.py:metrics`; 실제 독립 수치는 미확보 |
| Confusion matrix | 혼동행렬; 정답과 예측의 대응표 | 오류 종류·클래스 붕괴 점검 |
| Transition matrix | 전이행렬; 두 시점 분류 간 이동표 | 혼동행렬과 달리 시간 변화 요약 |
| SHA-256 / Lineage | 파일 지문 / 출처와 처리 계보 | 파일 동일성 증거이며 내용의 과학적 참 증명 아님 |
| Manifest / Registry | 기록 명세 / 등록부 | ID·버전·출처를 묶음; 완전 불변 Registry는 후속 |
| Capability / Readiness | 수행 기능 / 지금 실행할 자격 | UI 존재와 readiness READY는 별개 |
| Job / Trace / Result | 작업 / 추적 연결 / 산출물 | 세 ID가 맞아야 같은 실행 근거로 해석 |
| Idempotency | 같은 요청 반복의 중복 방지 | 동일 key·다른 payload 충돌도 검사 |
| DAG | 순환 없는 작업 의존 그래프 | 현재 계획 검사, 실제 스케줄링 미구현 |
| Orchestrator | 작업 순서를 조정하는 지휘자 | Kubernetes의 컨테이너 관리와 역할 다름 |
| MLOps | 모델 학습·검증·승인·배포 관리 | 코드 시험과 과학 승인·운영 인수 분리 |
| Retraining / Recalibration | ML 재학습 / 수치·물리모델 재보정 | 외부5 모두 재학습형이라고 가정하지 않음 |
| Pod / Deployment / Job | 실행 단위 / 서비스 유지 / 배치 작업 | Kubernetes 템플릿 존재, 클러스터 검증 미확인 |
| Probe / Resource / Secret | 건강검사 / 자원 요청·상한 / 비밀 설정 | HTTP 응답 성공만으로 모델 검증 불가 |
| RAG | 검색 근거를 붙이는 답변 생성 | 정책·기관 ACL RAG는 미연결 |
| SDSS | 공간 의사결정 지원 시스템 | 지도·대안 비교 지원, 정책 자동 확정 아님 |
| RDTR / RTRW | 인도네시아 상세/광역 공간계획 명칭 | 공식 데이터·조항·기관 승인은 연결 대기 |
| Evidence status | 증거 검증 상태 | `VERIFIED_REAL` 등 근거 수준. 사람 검토 상태와 별도 |
| Review status | 사람 검토 상태 | `PENDING`·`CHANGES_REQUESTED`·`ACCEPTED`; 과학 승인·기관 승인이 아님 |
| Review revision | 검토 이력 버전 | 수정 요청·검토 완료를 덮어쓰지 않고 순서대로 저장하는 번호 |
| Same-origin proxy | 동일 출처 프록시 | 브라우저는 5174의 `/api/common-results`를 호출하고 Vite가 local 8014로 전달 |
| Optimistic concurrency | 낙관적 동시성 | 예상 revision이 다르면 충돌로 막고 최신 이력을 다시 읽는 방식 |
| Common result registry | 공통 결과 원장 | 고정 증거의 결과 ID·SHA·blocker·review history를 조회하는 Platform2 registry |

## 5분·10분 읽는 법

5분은 AOI→STAC→COG→정합→readiness→Job/Result→SDSS 순서로 각 용어를 한 문장씩 설명한다. 10분은 scene 누출 사례, SHA의 한계, 의사라벨과 독립 정확도의 차이를 덧붙이고 [FAQ](presentations/FAQ.md)로 마무리한다. 이 표는 프로젝트 코드 해설이며 공식 표준 전체 정의를 새로 검증한 문헌 인용이 아니다.

## 차단 진단과 화면 반영 용어

| 용어 | 쉬운 뜻 | 이번 플랫폼에서의 주의점 |
|---|---|---|
| Local blocker | 해당 단계 자체의 차단 사유 | 입력·Agent 검사에서 나온 원인 |
| Upstream blocker | 실제 선행 단계의 차단 사유 | 의존 경로의 ancestor 중 local 원인이 있는 노드 |
| Policy blocker | 전체 중지 규칙으로 추가되는 사유 | FAIL_ALL의 다른 분기 원인; 실제 선행 원인과 별도 |
| STOP_DEPENDENTS | 의존하는 후속 단계만 중지하는 규칙 | 현재는 계획 원인 진단이며 실제 중지 실행 아님 |
| FAIL_ALL | 모든 분기에 중지를 적용하는 규칙 | 현재는 원인 범위 계산이며 실행 중 작업 취소 아님 |
| Submission snapshot | 접수 당시 검사 기록 | 같은 멱등 Job 재생은 최초 기록; 현재성 재인증 아님 |
| Plan request snapshot | 이번 계획 요청의 검사 기록 | Workflow는 매 요청 현재 자산을 다시 검사 |
| Build / Live UI | 배포용 코드 생성 / 현재 켜진 화면 | build 통과와 실행 서버·브라우저 반영은 각각 확인 |

실제 함수는 `workflow_policy.py:diagnose_workflow_blocking`, 응답은 `policy_resolution`과 `dependency_resolution`이다. 원인 없음 진단은 READY가 아니며 자료 무결성·기관 권한·과학 승인·실행 허가는 구분한다. 근거는 `docs/implementation/29_workflow_blocking_policy.md`와 `30_workflow_diagnostics_ui.md`다.

## 계보 검사 용어

- **Transitive lineage / 전이 계보**: 직접 부모뿐 아니라 그 위 조상까지 따라가는 출처 관계다. 이번 함수는 고정참조와현재파일을읽는내부코어다.
- **Diamond / 다이아몬드 경로**: 서로 다른 두 부모가 같은 조상을 공유하는 구조다. 같은자산은한번읽되더깊은경로의깊이한도는재검사한다.
- **Current assets revalidated / 현재 자산 검사 시도**: 응답필드true는resolve를한번이상시도했다는뜻이다. 모든조상의검사성공이나전체원자적snapshot은아니다.
- **Expanded / 부모 순회함**: 해당노드부모참조를순회했다는뜻이며상위모두의성공·운영승인은아니다.

`lineage_integrity_verified`와blocker를함께읽는다. 제한노드의더위계보는조회·출력하지않고권한/실행/과학승인은false다. 실제코드와한계는[데이터설명](01_DATA_PIPELINE.md)의계보절을따른다.

## 현재 계보 HTTP와 legacy 자료

- **Legacy catalog / 기존 자료목록**: 기존 `datasets`6행이다. 불변 `dataset_versions`의고정ID/version/자산SHA등록과다르며자동추정·등록하지않는다.
- **Read-only POST / 읽기진단POST**: 검사참조·한도를본문에받기위한요청이다. POST라고자료등록·학습/Job실행을수행하는것은아니다.
- **HTTP200 BLOCKED / 진단반환성공·검사차단**: 응답이반환됐다는뜻이며무결성통과가아니다.
- **no-store / 캐시저장금지**: 매요청현재자산검사를과거성공캐시로바꾸지않는다. 그래도여러파일의순차시점검사이며원자적snapshot은아니다.

계보API는현재를검사하고Job입력companion은과거제출기록을읽는다. 둘다권한·실행·과학승인과구분한다.

## Job의 현재 계보·부분 검사

- **Submission snapshot / 제출기록**: 당시 저장 점검표다. 없으면LEGACY지만 저장원요청이남아있을수있다.
- **Current Job lineage / Job 현재 계보**: 저장원요청의고정refs로지금파일을따라읽는별도진단이다. 과거snapshot을바꾸지않는다.
- **Binding checked / 입력 진단 수행**: 진단을수행/재사용했다는뜻이며성공이아니다. false는부분미검사·상충입력일수있다.
- **Reused / 요청내 재사용**: 같은고정root의진단cache다. 요청간과거성공을재생하지않고다른root공유조상검사비용은다시총예산에포함한다.
- **Available / 보고서 있음**: 현재보고서제공여부이며무결성통과나실행허가가아니다.

새GET companion은명시버튼으로만요청하고상태polling마다반복해시하지않는다. 부분검사와합산예산은[최신Gate](gate-notes/GATE_JOB_CURRENT_LINEAGE_20261017.md)를읽는다.

## Workflow 현재 계보·본문 신원

- **Raw request body SHA / 실제 전송본문 지문**: 서버가받은HTTPbytes의SHA다. UI는실제로보내는JSON.stringify(parsedPayload)의UTF8bytes를비교한다. canonical키정렬이나textarea들여쓰기원문hash와다르다.
- **Workflow shared diagnostic / 노드간 공유 진단**: 같은고정root를한요청에서한번검사하고노드들이같은diagnostic_index를쓴다. 요청간cache는없다.
- **DAG validated=false / DAG검증 미수행 가능**: 노드128상한에서DAG계산전종료할수있다. 순환이발견됐다는뜻으로단정하지않는다.
- **Inputs complete / 계보입력일치**: 개별계보의일치범위다. 모든노드가맞아도Workflow는PLAN_ONLY/BLOCKED이고URI·품질·Agent준비도·실행승인전체를검사하지않는다.

선행상한·부분예산·공유cache는[최신Gate](gate-notes/GATE_WORKFLOW_CURRENT_LINEAGE_20261017.md)를따른다.

## 카탈로그 메뉴와 복귀 용어

- **Utilization insight / 활용 인사이트**: 등록자료를입력·이용조건·메타품질·도구·공간관점에서검토하는5화면이다. 과학예측/준비완료판정이아니다.
- **Hash route / URL내 화면경로**: `#/catalog/insights/metadata?dataset=...`처럼화면과명시ID를기록한다. 직접진입/reload·back/forward를지원한다.
- **Session state / 탭내 복귀상태**: 검색초안/적용조건/체크ID와인사이트모델/참조지역을분리보관한다. 저장소차단시reload보존은보장하지않는다.
- **Latest rows resolution / 최신목록으로 상세찾기**: 옛Dataset객체대신ID로성공한최신Registry응답을확인한다. 없는ID를생성하거나추정하지않는다.
- **Navigation generation / 화면요청세대**: 시작URL과요청세대가맞는응답만표시해이전화면의늦은성공·오류가새화면에붙지않게한다. 서버작업취소기능은아니다.

명시상세ID또는유효한체크선택정확히1개는문맥으로만전달한다. Workspace열기와자동데이터주입/실행은다르다.

## 저장 split 계획 검증 용어

- **Caller-pinned inputs / 호출자 고정 입력**: 저장계획안의값을믿는대신별도로준source/readiness SHA·province split로다시계산한다.
- **Typed equality / 타입까지 같은 문서**: true/1·1/1.0과배열순서/키집합을구분한다. 중복키·NaN/Infinity·미지필드변조를거부한다.
- **NOT_REQUESTED/null / 검사 미요청**: 후보옵션을주지않았다는뜻이며후보존재/부재·성공/실패의판정이아니다.
- **METADATA_INTEGRITY_VERIFIED / 계획문서 무결성 일치**: 재계산계획이맞는범위이며실제raster·공간·클래스준비도나과학/학습승인이아니다.
- **CP949 console / Windows 콘솔 인코딩**: UTF8evidence저장과stdout출력의성공은다르다. 최종CLI는ASCIIescape콘솔출력으로exit0을확인했다.

계획예상1,095와실제원본1,111을구분하고후보발행·학습으로확대해석하지않는다.

## 수집 terminal·정산 용어

- **Raw config digest / 변환 전 config 지문**: 원장과비교하는정렬JSON문서digest다. 파일원시bytesSHA나WorkflowHTTP본문SHA와다르다.
- **Normalized config digest / 정규화 config 지문**: years를periods로명시변환한뒤window-state와비교하는digest다. raw지문과같아야하는것은아니다.
- **Terminal artifact / 작업 종료 보고자료**: worker-result/source report등이다. 존재하거나JSON형태라는사실만으로작업완료·전송계측·정산승인이확정되지않는다.
- **CONSISTENT_METADATA / 검사한 메타 일치**: 검사필드에모순없음이다. source-report암호학적신원·완전전송·프로세스종료·정확히한번aggregate반영과별개이며계속BLOCKED다.
- **Upper−measured / 상한과 계측 차이**: 미계측/예약차이표시다. 실제환불가능액으로읽지않는다.
- **Exactly-once aggregate / 정확히 한 번 반영**: 중복/누락없이집계됐는지의별도증거다. 이번inspector는UNKNOWN을유지하고원장을정산하지않는다.

CLI exit0은읽기조사/보고성공이며실제복구·재시작허가가아니다.

## Aggregate 대조 용어

- **Aggregate / 합산 명세**: 여러source report에서만든patch목록이다.1,384명세행조회가raster1,384파일재검사는아니다.
- **Two-field metadata link / 두 필드 메타 연결**: (source_window.path,scene_id)쌍을원천row와대조한다. year/province·cropwindow·raster내용신원은미검사다.
- **Canonical path / 해석한 표준 경로**: 참조별alias를정리해중복/범위/target변경을찾는다. raster파일의존재/내용/SHA를인증하지않는다.
- **Reverse reconciliation / 역방향 대조**: 원장report가합산목록에있는지만아니라목록의참조가원장한건에연결되는지도검사한다. unknown/ambiguous를구별한다.
- **OUT_OF_SCOPE / 현재 집계 범위 밖**: 다른실험output은현재aggregate누락으로세지않는다. 범위를모르는경우를자동으로제외하는뜻은아니다.
- **Patch duplicate / 패치 식별 중복**: patchID/이미지경로중복이다. 같은촬영scene의여러crop은정상이며이검사만으로물리crop·평가split누출을판정하지않는다.

CONSISTENT_METADATA/issues0은정확히한번정산·반영의journal증명이아니고statusBLOCKED/승인false를유지한다.

## Crop 대조에서 구분할 용어

| 용어 | 쉬운 뜻과 경계 |
|---|---|
| EXACT_TYPED_MATCH | 원형 타입과 값이 모두 같음. 정수2023과 문자열"2023"은 다르며 비정상 연도는 같은 값이어도 INVALID |
| VALID_METADATA crop | 정수4좌표·음수 없음·256격자·256×256 기록이 계약에 맞음. 실제 raster 경계 안이라는 뜻은 아님 |
| province context | 원천 보고서와 합산 기록의 지역 문맥. batch config 인증·행정경계·기관 승인과 구분 |
| DUPLICATE_SOURCE_CROP | canonical 원본 경로+scene ID+crop4좌표가 같은 기록. 다른 파일의 동일 영상까지 찾는 검사는 아님 |
| checked flag | 해당 검사를 시도하는 기능 범위. 전체 성공은 행별 상태와 issues로 별도 판단 |

## 영상 헤더를 설명할 때의 용어

| 용어 | 쉬운 뜻과 경계 |
|---|---|
| HEADER_CONTRACT_MATCH | 해당 source/patch의 내부 크기·밴드·dtype·CRS·crop bounds·affine 계약이 맞음. 픽셀/정답 품질 승인이 아님 |
| INTERNAL georef | TIFF 내부의 좌표 기록을 사용함. 외부 PAM/worldfile의 보정값을 대신 적용하지 않음 |
| Affine six coefficients | 픽셀 위치를 좌표로 옮기는6개 계수. crop offset을 적용해 비교하며 회전/skew도 처리 |
| Transform tolerance | abs1e-7·rel1e-12 수치 반올림 허용치. 센서·행정경계의 실제 정확도 기준이 아님 |
| Header-only | 픽셀 배열 미호출. TIFF directory와 내부 좌표 메타데이터 바이트는 읽음 |
| Stat/prefix observation | size·시간·inode 등과 처음16바이트/파일목록의 전후 관측. 전체 내용 SHA 보존 증명과 다름 |

## Streaming SHA에서 사용하는 용어

| 용어 | 쉬운 뜻과 경계 |
|---|---|
| Manifest pin | caller가 기대 manifest SHA를 명시하여 검사 명세를 고정함 |
| RECORDED_SHA_MATCH | 관측 파일 byte SHA가 명세의 기대SHA와 일치함. 픽셀 의미/정답/과학 승인이 아님 |
| Canonical path plan | 같은 resolved 경로의 역할·행을 합쳐1회 읽는 계획. 다른 경로 hardlink는 별도 |
| Actual local bytes | 대상 이미지 파일 read가 반환한 byte 누계. JSON/metadata/실제 디스크 sector I/O 총량이 아님 |
| EOF probe | 여유 예산이 있을 때만 최대1byte 추가 확인. 반환된 byte도 예산에 포함 |
| Same digest different path | 관측SHA 일치가 확인된 여러 경로의 byte 동일성 진단. 기하/split 독립성 판정과 다름 |

## 보조자산의 coverage 용어

| 용어 | 쉬운 뜻과 경계 |
|---|---|
| UNKNOWN_REFERENCE_ABSENT | 경로와 SHA 키가 둘 다 없는 레거시 미기재. 임의 경로 추정 금지 |
| PARTIAL_REFERENCE | 두 키 중 하나만 있음. 손상 계획이며 전체 streaming 시작 거부 |
| INCOMPLETE_REFERENCES | 일부 역할 참조를 모름. 명시 파일 MATCH와 별도 상태 |
| RECORDED_AVAILABLE_SHA_MATCH_PARTIAL | 명시된 파일은 모두 기록SHA와 일치하지만 모든 역할을 확인한 것은 아님 |
| NO_RECORDED_REFERENCES | 대상0/read0. 빈 검사를 SHA MATCH로 표시하지 않음 |
| Recorded rows / unique files | 행별 참조 횟수와 실제 고유 경로 수. source quality1,304행이86파일을 공유할 수 있음 |

## 보조 헤더 정합 용어

| 용어 | 쉬운 뜻과 경계 |
|---|---|
| HEADER_ALIGNMENT_MATCH | 보조 TIFF와 영상짝의 크기·밴드/dtype/nodata·CRS·허용오차 affine계약이 맞음 |
| affine_exact_match |6계수 목록이 정확히 같음. tolerance 통과와 별도 기록 |
| exact_affine_rows | 역할별 정확일치 행 수. 전체 readiness 통과 건수가 아님 |
| FORMAT_AND_CONFLICT_ONLY | 명시 SHA의 형식/같은경로 상충만 검사. 현재 파일 내용을 재해시한 것이 아님 |
| Nodata0 | 헤더의 결측값 계약. 실제 픽셀·quality 의미를 읽은 판정과 다름 |
| OUT_OF_SCOPE boundary | 이번 보조TIFF 헤더 검사의 대상이 아닌 경계자료 |

## 경계 구조 진단 용어

| 용어 | 쉬운 뜻과 경계 |
|---|---|
| province_id linkage | feature의 고유 지역키와 row.province 연결. 공식 행정코드 인증이 아님 |
| UNIQUE_PROVINCE_MATCH | 행의 지역키가 구조유효한 feature1개에 연결. raster포함·행정승인 판정과 다름 |
| STRUCTURE_MATCH | 지원 GeoJSON 부분집합의 형식이 맞음. topology/공식ADM1/권한은 미검증 |
| Closed ring | 첫/끝 위치 동일·4position이상 기록. 자기교차/유효면적/공식위상 증명은 아님 |
| UTF-8 depth scan | parse 전에 문자열 escape를 고려해 중첩깊이를 제한. BOM/NUL·다른 인코딩 거부 |
| Manifest vs boundary bytes | manifest는별도64MiB상한/처음·종료2read, boundary는총4MiB/고유파일1read로 구분 |

## Feature topology 용어

| 용어 | 쉬운 뜻과 경계 |
|---|---|
| VALID_TOPOLOGY | GEOS상 비어있지 않고 valid·유한양수면적. 공식성/권한/공간독립성 승인은 아님 |
| UNKNOWN_ENGINE_ERROR | shape/속성/설명 함수가 실패해 판단 불가. valid로 추정하지 않음 |
| Engine attempt count | feature별 shape/위상 시도수. 성공수나 library import여부와 다름 |
| Square degrees planar | 원래 경위도 숫자의 평면 degree²진단. km²/측지/공식면적이 아님 |
| Cross-feature overlap | 서로다른 feature간겹침. 한 MultiPolygon 내부유효성과 별개이며 이번 미검사 |
| No repair | buffer/make_valid·재투영·geometry쓰기를 하지 않고 진단만 함 |

## Feature pair 관계 용어

| 용어 | 쉬운 뜻과 경계 |
|---|---|
| Unordered pair i<j | 같은파일에서feature둘을순서없이한번선택.6feature는15쌍 |
| BOUNDARY_CONTACT | 교차가empty는아니지만면적0인점/선접촉 |
| POSITIVE_AREA_OVERLAP | 관측유한면적이정확히양수. equal/contains포함·기관오류확정아님 |
| Pair finding | 관측관계발견사항. 공식오류/권한/독립성승인과다름 |
| NO_PAIR_CANDIDATES | 알려진파일이있지만같은파일안후보쌍0. 참조없음과구분 |
| Cross-file OUT_OF_SCOPE | 서로다른파일사이쌍은제외. 전체경계중첩없음으로확장금지 |

## Header-corner footprint 용어

| 용어 | 쉬운 뜻과 경계 |
|---|---|
| Pixel-edge corners | (0,0),(width,0),(width,height),(0,height)의영상외곽격자점. 픽셀중심과구분 |
| Corner-only footprint | 변환된네모서리를직선으로연결한임시윤곽. 곡선가장자리/정확footprint가아님 |
| always_xy / errcheck | 좌표축순서를고정하고 변환오류를숨기지않는옵션 |
| Offline projection | 변환중네트워크를끄고finally에서이전상태복원. 원본raster재투영저장이아님 |
| Unique relation tuple | 같은source/boundary/province의행참조를합친1개관계진단 |
| Independent header diagnosis | 사전계획이유효하면boundary후속문제와별개로sourceheader를읽음. 주관계는UNKNOWN일수있음 |

## Source와 고정 split 후보 용어

| 용어 | 쉬운 뜻과 경계 |
|---|---|
| Physical row scope | quality필터없는물리manifest전체. 적격학습subset과다름 |
| Shared canonical source finding | 같은resolved원본이여러fixedsplit에연결. distinctsource쌍과별도 |
| Split-set cohort | train/val/test의비어있지않은집합별그룹. 최대7개이며전수후보수예산선검사에사용 |
| Diagnostic record vs attempt | 검사불가행을포함한보고서행수와실제GEOSintersection호출수는별도 |
| BOUNDARY_NOT_USED | 이번source간후보진단에서경계파일을사용하지않음. 이전주관계UNKNOWN과구분 |
| Corner overlap candidate | 모서리직선근사의발견사항. 적격누출·표본독립승인아님 |

## Readiness snapshot 비교 용어

| 용어 | 쉬운 뜻과 경계 |
|---|---|
| CONSISTENT_SAVED_SCOPE_METADATA | 고정한저장문서의binding/범위/완료기록이일관됨. 현재영상·적격누출승인이아님 |
| UNKNOWN_NOT_PERSISTED | 원인판정에필요한적격scene/token/bbox증거가저장되지않아모름 |
| Prepared payload null | 적격scene상세를현재저장파일에서제공하지않음. 문장/주연결로대신추론하지않음 |
| Province groups vs group_splits | 연결component와고정6주splitmap은다른개념이며숫자불일치만으로오류가아님 |
| Stored schema check | 저장된header/affine/corner형식을검사. 현재파일읽기나기하변환재계산이아님 |
| Complete snapshot summary | 전수source/pair집합·완료/상태가맞아야저장결과를요약. positive0만으로전수disjoint라하지않음 |

| 추가 용어 | 뜻과 경계 |
|---|---|
| Current policy SHA | 이번비교시점의코드/정책동일성. 저장readiness가생성될당시코드의증명은아님 |
| Physical minus eligible | 계수의산술차이220/39/14. 제외행목록·품질원인·token/bbox witness복원이아님 |

## Connectivity witness 용어

| 용어 | 쉬운 뜻과 경계 |
|---|---|
| CALLER_ASSERTED_NOT_VERIFIED | caller가적격이라고공급한metadata. helper가적격성/신원을승인하지않음 |
| Shared token namespace | source_group·scene_id를같은문자열공간에서비교. 역할prefix추가안함 |
| Last owner | 입력순서의마지막token소유자. no-op연결/같은행역할갱신도기록 |
| Union complete | 규정된연결계산완료. tokenmetadata완전성·실제자료독립승인과다름 |
| TRUNCATED_UNION_COMPLETE | 전체계산은완료했지만저장edge는한도로일부생략. edge목록만으로전체경로복원주장금지 |
| None vs empty | None은근거부재/UNKNOWN, 빈목록은명시0scene. 둘다전체분리를승인하지않음 |

## Envelope 신뢰/직렬화 용어

| 용어 | 쉬운 뜻과 경계 |
|---|---|
| External pins | 봉투밖에서caller가독립신뢰한helper/provenance/inputSHA. 봉투에서꺼낸값만되돌리면보호근거가사라짐 |
| Canonical Python bytes | sortkeys/compact/UTF8규약. RFC8785나타언어동일hash보장은아님 |
| Helper binding claim | caller의코드SHA선언/외부pin일치. 실행코드파일인증아님 |
| Provenance claim | 출처SHA/null선언. 실제파일·eligibility인증이나서명이아님 |
| Body digest vs raw file digest | 자기envelopeSHA필드를뺀body지문과그필드가포함된전체bytes지문은대상이다름 |
| Encode/decode roundtrip | 검증된bytes를읽고다시같게만듦. 파일/DB영속저장·실제장면승인이아님 |

## 선택적 adapter 용어

| 용어 | 쉬운 뜻과 경계 |
|---|---|
| Default-off capture | 명시True일때만원판정후별도관측. False는원결과유지 |
| Detached deepcopy | 진단에복사본만전달해변조후예외에도원report/정책을보호 |
| ALL_APPENDED_ASSESS_SCENES | 0patch도포함한내부scene전체. 적격patchsubset/역사manifest index가아님 |
| CAPTURED_COMPONENTS_MATCH | 지원metadata진단map과gate연결map일치. 적격/학습/과학승인은아님 |
| NOT_CAPTURED | 지원밖정책/순서/metadata·예산등으로진단미포착. 기존gate를변경하지않음 |
| Outer gate vs child diagnostic | 원판정ready와진단자체BLOCKED/승인권한없음을분리 |
| Historical code SHA | 과거report에기록된코드지문. 현재선택hook추가SHA로덮어쓰지않음 |

raw bytes SHA는 파일을그대로읽은지문이고 normalized text SHA는줄바꿈을정규화한문자열지문이다. 현재readiness raw는90b6b3...·정규화text는2f70b1...로다르며 AST비교의동등성과 rawfile동일성은별도근거다.

## CLI 진단출력 용어

| 용어 | 쉬운 뜻과 경계 |
|---|---|
| Explicit new readiness output | 진단True요청의필수새파일. 기존report/입력/plan별칭거부 |
| Exclusive x | 최종새파일만생성하며다른writer기존파일덮어쓰기금지. 전체원자적FS보장은아님 |
| Partial new file retained | 쓰기실패의부분새파일을흔적으로보존. 자동삭제/동일경로재쓰기안함 |
| NOT_REPORTED | 반환report에진단객체가없음. execute최종experiment에도가능하며성공추정금지 |
| ASCII summary vs stdout UTF8 | 새요약은ASCII구성·기존stdoutUTF8재설정유지. CP949고정출력주장아님 |
| Separate readiness/experiment reports | 진단원문은readiness-output. 최종실험report로자동전파하지않음 |

## 현재 관측과 과거 근거 구분

| 용어 | 뜻과 경계 |
|---|---|
| Current real connectivity observation | 이번실자료assess의scene/토큰/bbox근거. 과거보고서생성원인소급인증아님 |
| Token event vs membership | lastowner 직접event1건과같은token을가진전체28scene은다름. 양쪽positivepatch회원도존재 |
| Current zero-patch scenes | 이번1,384scene중273개. 과거scene목록/개수증명이나삭제승인이아님 |
| Full JSON graph verification | 현재metadata전수bbox/토큰재계산. 잘린prefix추론·새unittest/full회귀·원본영상독립검사와다름 |
| Adapter additional IO0 | 순수추가진단만의범위. 전체실제assess는영상/라벨hash·픽셀QA수행 |
| Sampled RSS peak |135개표본의214,724,608B 관측. hard cap/순간최대보장이아님 |

## Lineage 후보와 원본신원 용어

| 용어 | 뜻과 경계 |
|---|---|
| UNIQUE_METADATA_CANDIDATE | 같은key후보1개. 정확원본행/파일인증은아님 |
| AMBIGUOUS_MATCH_SET | 후보가여러개라첫행/같은번호를선택하지않음 |
| Candidate link count | report회원별후보길이의합. 고유raw행/파일수와다름 |
| Literal vs active token | 문자열이query에맞아도 falsygroup이면양token역할skip으로active아닐수있음 |
| Declared image path/SHA | JSON선언값. 후보이미지resolve/stat/hash/읽기를하지않음 |
| Output cap vs full count | 출력저장한도로잘려도전수회원/후보계수는따로유지 |

## Source identity 선언 계약 용어

| 용어 | 쉬운 설명·한계 |
|---|---|
| source_identity | 기존 assess 메타데이터의 경로·지문을 추가 IO 없이 전달하는 선택적 보조 객체 |
| identity_schema_version | 보조 객체 자체의 버전1; 기존 연결 진단 schema1/projected5키와 구분 |
| DECLARED_PATH_AND_SHA256 | 두 선언의 형식이 유효함; 파일·출처·원본행 인증이 아님 |
| PARTIAL_DECLARATION | 일부 키 부재; 확인 가능한 전체 단서가 아님 |
| UNKNOWN_NOT_PROVIDED | 두 키 모두 없음; 누락을 성공이나 거짓 값으로 채우지 않음 |
| INVALID_DECLARATION | null·잘못된 타입/길이·형식 등으로 사용할 수 없는 선언 |
| NOT_CAPTURED_ERROR | 보조 단서 생성 실패; 기존 helper/gate 판정 변경 권한 없음 |

## 선언 단서 소비 용어

| 용어 | 의미·한계 |
|---|---|
| source_identity_refinement | 넓은 원후보를 변경하지 않고 선언 단서로 따로 좁히는 결과 |
| DECLARED_METADATA_ONLY | 문자열 선언 대조이며 파일·출처·원본행 인증 아님 |
| UNIQUE_DECLARED_METADATA_CANDIDATE | 선언 경로·SHA가 맞는 후보1개; exact binding false |
| UNKNOWN_ORIGINAL_CANDIDATES_PRESERVED | 근거 부족/비교 불가로 원래 후보를 보존한 상태 |
| lexical path comparison | 파일 IO 없이 경로 성분을 비교; Windows casefold/POSIX case sensitive 규약이며 실제 동일 파일 증명 아님 |

## 실자료 선언 대조 범위

| 용어 | 구분 |
|---|---|
| COMPLETE_DECLARED_METADATA 1,384 | 모든 현재 장면의 단서 필드 선언 완전성; 원본행/출처 인증 아님 |
| 넓은 후보400 / refinement28 | 명시 token28회원의 두 별도 후보표가 공존; 원래 모호성을 삭제한 것 아님 |
| UNIQUE_DECLARED_METADATA_CANDIDATE 실제 관측 | 선언 경로·SHA가 유일하게 맞는 후보; DECLARED_METADATA_ONLY·인증false |
| 실제 assess IO / adapter 추가IO | 전체 검사는 영상·라벨 read/hash를 포함하고 보조 단서 전달은 추가IO0 |

## 저장 진단 조회 API·UI 용어

| 용어 | 의미·한계 |
|---|---|
| minimal projection | 고정12계수·해시·상태·8false만 반환하며 원본경로/행/큰JSON 비노출 |
| PINNED_STORED_REPORT_DECLARATIONS_ONLY | 저장 보고서의 선언 관측 범위; 현재 원본 파일 재검증 아님 |
| explicit manual query | 사용자 조회 버튼만 호출; 화면진입/선택/이동 자동 호출 없음 |
| process-local single worker | 한 API프로세스에서 동시1진단; 전역분산 자원제한 보장 아님 |
| no-store | 성공·오류 HTTP응답 캐시 금지 지시; 과학/운영 승인과 별개 |
| nullable count | 미제공/미수집4계수는null; 실제0과 구분 |

## 후보계획 참조 패키지 용어

| 용어 | 의미·한계 |
|---|---|
| CANDIDATE_PLAN_DECLARED_LINEAGE_REFERENCE | 다섯 고정문서의 선택 metadata와 선언 계보를 연결하는 계획참조 |
| CALLER_DECLARED_REFERENCES_ONLY | 순수코어 참조는 호출자 선언이며 실제 파일바이트핀은 wrapper가 검증 |
| full_planner_recomputation NOT_PERFORMED | 저장계획 선택필드 대조이며 전체계획알고리즘/우선순위 재실행 아님 |
| EXCLUDED_FROM_NEW_CANDIDATE_ONLY | 새 후보계획에서 제외 예정이며 원본행 실제삭제/제외/재배정 아님 |
| CONSERVATIVE_BOUNDS_ONLY | 클래스 상하한 산술대조이며 정확후보 클래스/부족해소 검증 아님 |

## 선택적 split JSON IO 용어

| 용어 | 의미·한계 |
|---|---|
| io_policy None | 기존 경로 유지; opt-in에만 bounded경로 적용 |
| BoundedJSONIO | 역할별 바이트/깊이와 최초대상/stat/SHA 재읽기 일관성을 공유하는 context |
| measure before write | 요청된 plan/candidate 출력 모두 byte측정 후쓰기; 두파일트랜잭션 보장은 아님 |
| per-read/per-output cap | 개별byte상한이며 누적IO·RAM·CPU하드제한 아님 |
| candidate NOT_REQUESTED | 선택후보검증을 요청하지 않음; 후보존재/부재 인증 아님 |

## 후보 materialization·receipt 용어

| 용어 | 의미·한계 |
|---|---|
| evidence-only candidate | 새evidence디렉터리의파생metadata이며운영등록/학습Dataset아님 |
| METADATA_ROUNDTRIP_VERIFIED | 기존fullvalidator의exactcandidate문서일치; raster준비성/과학승인아님 |
| receipt-last | 최종핀/경로검사뒤마지막exclusive검수증쓰기; 원자snapshot아님 |
| incomplete candidate | receipt부재/무효·출력SHA미검증상태; 파일존재만으로완료아님 |
| partial artifacts preserved | 실패한새파일은보존하며자동삭제/원장정리없음 |

## DATA metadata staging 용어

| 용어 | 의미·한계 |
|---|---|
| METADATA_STAGED_FOR_QA | 같은SHA후보JSON을새DATA경로에준비; QA완료아님 |
| qa_status NOT_PERFORMED | 실제후보raster/준비성검사미실행 |
| staging-receipt | 최종핀/같은바이트복사확인후마지막기록; 무효/부재면미완료 |
| receipt SHA + 외부3핀 | receipt자체와source/readiness/savedplan을서로분리해고정 |
| raw metadata copy | JSON바이트복사이며영상/라벨복사·재직렬화/정책변경아님 |

## 후보readiness QA guard 용어

| 용어 | 의미·한계 |
|---|---|
| effective_policy | default_policy와caller정책merge전체; oldpolicy와typed같아야함 |
| QA_COMPLETED | 검사완료이며BLOCKED결과가능; 학습/운영승인아님 |
| observed_gate_ready_for_training | 기존gate관측값; receipt readyfalse/실행권한과별개 |
| QA-only literal call | executeFalse/resumeFalse/diagnosticsTrue고정; readyTrue도prepare/train/infer없음 |
| post-run report cap | 생성후신뢰/완료처리상한; 기존run내부쓰기·RAM/IO하드제한아님 |

## 저장QA비교 용어

| 용어 | 의미·한계 |
|---|---|
| PINNED_REPORT_COMPARISON_ONLY | 네고정보고서/확인서만비교; 새QA/거대manifest/영상읽기아님 |
| blocker frequency | 같은코드의분할별중복횟수보존; 코드종류수와전체차단수구분 |
| oldphysical NOT_PERSISTED | 원본보고서미저장null; 패치수/선언값으로채우지않음 |
| declared vs captured rows | staging선언행수와후보저장QA관측을분리 |
| response display stop | 화면응답무효화이며서버요청취소계약아님 |

## 나지부족요구조건 용어

| 용어 | 의미·한계 |
|---|---|
| split_pixel_shortfall | 저장split최소픽셀과현재bare픽셀차; 전체자료추가량아님 |
| contributing_patch_shortfall | 패치안최소bare픽셀을넘는기여패치의부족; 새장면/새patch수확정아님 |
| bare_ratio denominator | 같은split의9클래스저장픽셀합; 적격patch수/영상면적아님 |
| stored_balance_exact_match | 저장배열/정책의pure산술결과와wholetyped동일; 현재raster재검사아님 |
| requirements_are_full_gatefalse | 나지저장조건만설명하며전체준비성/과학승인대체아님 |

## 실행입력binding 용어

| 용어 | 의미·한계 |
|---|---|
| ordered binding declaration | 순서/index/id/version/assetSHA·선택role/manifestpin선언 |
| legacy manifestpin UNKNOWN | expected미기록을supplied/다른row로역채움하지않음 |
| expected_bindings_sha256 | expected배열만hash; Job/Agent/Trace전체identitydigest아님 |
| trusted expected adapter | 신뢰된제출capture에서expected를구성할후속경계; 현재미통합 |
| local replay | 저장선언을로컬재구성한비교이며실제executor전달capture아님 |

## 제출binding capture 용어

| 용어 | 의미·한계 |
|---|---|
| samepass expected capture | 같은resolver검증record선택pin으로새Job기대선언기록 |
| RECORDED | metadata형식기록성공; quality/ACL/실행승인아님 |
| whole UNAVAILABLE | 일부실패시부분envelope/hash없이안전code/index만기록 |
| additional_* zero | capture로추가된IO0; 기존resolver/Job저장동작은유지 |
| selfcompare MATCH | expected자체shape검증; 실제executor전달MATCH아님 |

## 저장capture조회 용어

| 용어 | 의미·한계 |
|---|---|
| STORED_SUBMISSION_BINDING_ONLY | 저장제출선언만대조; 현재Registry/bytes/executor아님 |
| stored_binding_integrity_match | RECORDED의저장형식/hash/request연결일치; 실행승인아님 |
| LEGACY vs INVALID | capturekey부재vs잘못된Job/capture; nullkey를미기록으로바꾸지않음 |
| nullable capture count | 미기록/미수집/무효는null;0개추정아님 |
| request_job_sha256 | 요청Jobliteralhash; expectedbindings배열hash와다름 |

## 저장expected handoff 용어

| 용어 | 의미·한계 |
|---|---|
| STORED_EXPECTED_TO_SUPPLIED_DECLARATIONS_ONLY | 저장검증된expected와caller전달선언대조만수행 |
| stored_job_origin_verifiedfalse | passedJob이신뢰저장소에서왔는지guard자체는인증하지않음 |
| visible request-link mismatch | legacy라도보이는Job/Agent/Trace/ref차이는BLOCKED |
| supplied_bindings_sha256 | 형식상유효supplied배열만hash; 실제executorcapture인증아님 |
| 15false / 7IOzero | guard승인·현재검증없음/순수호출범위; RootharnessDB읽기와별개 |

## Store handoff adapter 용어

| 용어 | 의미·한계 |
|---|---|
| store_read_observed | configuredget반환관측; Job정상/출처인증/실행승인아님 |
| store_get_calls | adapter호출시도0/1; 내부SQL/read횟수와다름 |
| outer/inner scope | Store조회상태와81purebindingcomparison상태/IO를분리 |
| malformed OBSERVED | 반환관측성공이지만innerJob검증BLOCKED |
| Store full body parsing | 기존json.loads전체로드가남아선택상한으로RAM하드제한을보장하지않음 |


## 83 추가 용어

| 용어 | 쉬운 뜻과 한계 |
|---|---|
| stored-to-current preflight | 저장 목록과 현재 직접 입력을 비교하는 비실행 검사. 실행 승인 아님 |
| three-axis diagnosis | 저장 근거·현재 integrity/quality/PUBLIC·선언 일치를 분리하는 설명 |
| current NOT_RUN | 현재 검사를 하지 않음. 정상 0건으로 추정하지 않음 |
| same-pass current capture | 기존 resolver 검증 record에서 현재 pin을 얻음. 비교용 추가 Registry 조회 없음 |
| quality/PUBLIC diagnostics | 제한된 품질·공개 상태의 관측. 기관 ACL·과학 승인 아님 |


## 84/85 추가 용어

| 용어 | 쉬운 뜻과 한계 |
|---|---|
| input-preflight GET | 현재 직접 입력을 명시 재검증하는 읽기 통로. 저장 조회와 비용이 다름 |
| PREFLIGHT_BUSY | 같은 프로세스/router의 실제 검사 진행 중. 전역 실행 잠금 아님 |
| display stop | 화면 결과 표시 중단. 실제 worker 취소 아님 |
| no-store | 진단 응답을 캐시에 저장하지 않도록 하는 HTTP 지시 |
| unique failed index | 여러 오류가 같은 입력을 가리키면 실패 입력 1개로 세는 기준 |


## 86 추가 용어

| 용어 | 쉬운 뜻과 한계 |
|---|---|
| proposed Job metadata | 담당 Agent·capability·trace·입력 선언 네 필드. 완성 Job 아님 |
| whole Workflow request pin | 선택 외 노드·정책·dependency까지 포함한 caller 선언 지문. 원본 인증 아님 |
| ordered handoff equality | 순서와 선택 키의 존재까지 같은 전달 선언. 실제 파일 검사 아님 |
| dag_validated=false | 다중 노드 순환을 검사하지 않았다는 명시적 경계 |


## 87/88 추가 용어

| 용어 | 쉬운 뜻과 한계 |
|---|---|
| raw outer request SHA | 실제 전송한 전체 봉투 bytes의 지문. 공백도 반영 |
| canonical Workflow pin | 전체 Workflow 구조의 Python 규약 지문. raw요청SHA·공식원본인증과다름 |
| source JSON text | 중복키를숨기지않고서버가직접파싱할JSON원문 |
| handoff RFC diagnostic | 선택입력의선언비교. Job제출·실행이아님 |


## 89 추가 용어

| 용어 | 쉬운 뜻과 한계 |
|---|---|
| full Job draft | 사용자가 이미 채운 전체 초안. 이 helper가 대신 생성하지 않음 |
| full_job_request_sha256 | 전체 초안의 관측 지문. 외부 고정 pin 검증·원본 인증 아님 |
| extracted_metadata_sha256 | 담당자·작업·trace·입력만의 지문. AOI/output 변경과 별개 |
| detached FormatChecker | 기존 cached checker를 바꾸지 않는 날짜 검사기 |
| schema_files_read=null | schema 읽기 횟수 미계측. 전체 IO0 아님 |


## 90/91 추가 용어

| 용어 | 쉬운 뜻과 한계 |
|---|---|
| finite decimal transport | 좌표 소수·지수의 유한 표현을 지원하는 별도 전송 규약 |
| underflow-to-zero | 0이 아닌 숫자가 표현 한계로0이 되는 경우. 이 API는 거부 |
| schema resource503 | 양식검사 자원을 사용할 수 없음. 정상 차단200과 구분 |
| server draft observation hash | Python 전체 초안 지문. 브라우저 float canonical 검증이나 외부pin 아님 |


## 92 추가 용어

| 용어 | 쉬운 뜻과 한계 |
|---|---|
| shared detached factory | 새 검사기에 공통 날짜 규칙을 등록하는 제작 함수. 기존 객체를 후행 변조하지 않음 |
| supported date-time subset | 달력·시계·명시timezone 지원 범위. leap second/year0000 제외 |
| source vs live application | 새 소스의 동작과 실행 중 서버의 적용은 별도 근거 |
| format vs interval policy | 날짜 모양의 유효성과 기간 순서·사업 적합성은 다름 |


## 93 추가 용어

| 용어 | 쉬운 뜻과 한계 |
|---|---|
| registration membership | 선택된 manifest에 요청 업무가 적혀 있는 관계. 실제능력·승인아님 |
| selector ownership | Job첫선택·Workflow마지막선택을기존caller가계속담당 |
| original-handler parity | 바이트핀원핸들러와변경handler의격리응답·접근·기록동등성 |
| pure-helper IO scope | 작은함수의IO없음. 전체handler/시험IO와구분 |


## 94/95 추가 용어

| 용어 | 쉬운 뜻과 한계 |
|---|---|
| RFC2 opt-in | 사용자가 정확int2 버전을 명시 선택하는 별도 진단. RFC1자동승격아님 |
| local_manifest_registration | 로컬 정적명부의 이름 등록관계. 실제capability지원아님 |
| checked | 관측완료. 미등록에도true가능 |
| outer vs inner status | 새등록축차단과기존초안일치를분리한상태 |


## 96 추가 용어

| 용어 | 쉬운 뜻과 한계 |
|---|---|
| fixed model text declaration | 모델 이름·버전·role의지원문자검사. 실제버전/파일인증아님 |
| accepted-input narrowing | 받던일부입력을새로거부하는변경. 동등refactor아님 |
| absent vs explicit null | helper중립None과요청키생략/명시nullschema거부를구분 |
| authoritative model version | 실제버전을판정할권위계약. 현재없어resolverBLOCKED |


## 97 추가 용어

| 용어 | 쉬운 뜻과 한계 |
|---|---|
| OMITTED sentinel | 옵션 생략과 명시None을 구분하는 내부표식 |
| model_version_declaration | caller버전·기존checkpoint/reportSHA의메모. 권위/승인아님 |
| raw carry-over | 생략시training임의필드의기존복사. shape로생성경위인증불가 |
| nontransactional two puts | dataset후model별도쓰기. 두번째실패/경쟁가능 |
| absent science field | 기존record의부재/null은false로대체하지않음 |


## 98/99 추가 용어

| 용어 | 쉬운 뜻과 한계 |
|---|---|
| key-presence dispatch | 키부재와명시null을나눠내부옵션전달 |
| registration vs refresh | 서버등록성공과목록갱신성공은다른단계 |
| presentation invalidation | 늦은표시폐기. 서버취소/rollback아님 |
| isolated positive evidence | TempStore/mock성공. 운영등록/지문실검증아님 |


## 100 추가 용어

| 용어 | 쉬운 뜻과 한계 |
|---|---|
| CONSISTENT_UNVERIFIED | 알려진metadata는일관하지만출처/파일/권위는미검증 |
| PARENT_BINDING_UNKNOWN | 필수부모SHA부재로대조미확인. optionalversion부재와다름 |
| RECORD_CONFLICT | 알려진값충돌. 다른부모부재보다우선 |
| diagnostic false scope | 이번진단이확인/승인하지않음. 기존모델필드수정아님 |


## 101/102 추가 용어

| 용어 | 쉬운 뜻과 한계 |
|---|---|
| observation200 | 유효한관측응답. INVALID/ABSENT도포함하며승인아님 |
| keyed model panel | 모델선택변경시이전component/결과를폐기 |
| display generation guard | 늦은표시방어. IDwrapper/서명인증아님 |
| fixed503 | 예외상세를숨긴고정관측실패안내 |


## 103 참조·카드 대조 용어

| 용어 | 쉬운 뜻과 한계 |
|---|---|
| reference_identity | 호출자가 명시 추출한 id/version/sha256 세 키. 전체 model_ref가 아니다. |
| RECORD_NOT_PROVIDED | 카드 미제공. 실제 DB 조회의 미발견이 아니다. |
| REFERENCE_NOT_COMPARABLE | 같은 ID 카드의 내부 메모가 비교 가능한 일관 상태가 아님. 100 관측 이유를 함께 본다. |
| MATCH_UNVERIFIED | 선언 세 값의 일치. 현재 파일·출처·기관 권위나 실행 승인이 아니다. |
| inspection_calls | 100 내부 관측 함수의0/1 호출 수. 파일/DB 검사 횟수가 아니다. |



## 104 모델 카드 wrapper 용어

| 용어 | 쉬운 뜻과 한계 |
|---|---|
| HANDOFF_BLOCKED | 기존89 검토가 차단되어 wrapper의 후속 모델 대조를 하지 않음.89 자체 검사는 수행한다. |
| MODEL_REFERENCE_ABSENT |89 MATCH 뒤 참조 키가 없음. explicit null을 부재로 바꾸지 않는다. |
| MODEL_REFERENCE_OBSERVED |103을 실행했음. 안쪽 결과가 미제공·오류·충돌이어도 이 흐름 상태다. |
| identity_projection_performed | 검증된 세 키를 명시 추출했음. 모델 조회·원본 인증이 아니다. |
| model_comparison_calls |103 호출 수0/1.103 안의 inspection_calls 및89 comparator_calls와 다르다. |



## 105/106 원문·재검증·표시 용어

| 용어 | 뜻과 경계 |
|---|---|
| model_record_json | 사용자가 준 카드 JSON 원문 문자열. 생략과 문자열 null은 미제공, transport null은 오류다. |
| RAW body SHA | 새 요청 전체 UTF8 바이트 지문. nested89 네 필드 결합 지문 및 모델 원본 인증과 다르다. |
| typed 재검증 | false와0 등 값만 같아 보이는 오염을 거부하는 정확한 타입 대조. |
| 생산 카운터 | 응답에 담긴 core의 호출 수. API 추가 검증 호출 수는 별도다. |
| 응답 표시 중단 | 늦은 결과를 화면에 붙이지 않음. 서버 처리 취소가 아니다. |



## 107 계층별 의존 정렬 용어

| 용어 | 뜻과 한계 |
|---|---|
| Kahn 위상 정렬 | 의존이 없는 노드를 제거하며 순서를 얻는 방식. 실제 작업 실행이 아니다. |
| sorted ready layers | 지금 준비된 모든 노드를 정렬한 한 묶음으로 처리. 새 노드는 다음 반복에서 처리한다. |
| global heap order | 매번 전역 최소를 꺼내는 다른 순서. 이번에 이 방식으로 바꾸지 않았다. |
| validated dependency map | caller가 형식·간선 등을 먼저 검증한 map. helper가 전체 요청 검증을 대신하지 않는다. |



## 108 나지 기여 범위 용어

| 용어 | 뜻과 한계 |
|---|---|
| contributing patch | 한 패치의 나지 픽셀이256 이상인 경우.1픽셀 존재와 다르다. |
| aggregate feasibility bound | 같은 적격 집계의 단일 class 정수용량 모형에서 가능한 수의 범위. 실제 분포 복원이 아니다. |
| necessary total shortfall | 요구5개×256의 필요총량과 저장총량 차이. 미래 수집량이 아니다. |
| split pixel floor shortfall |76의 split총량256 바닥 차이.108의 기여5개 필요총량과 다른 조건이다. |
| source_commit 미커밋 | Git은 연결됐지만 작성 변경분은 원격 기준commit에 포함된 것으로 인증하지 않음. evidence SHA를 함께 본다. |



## 110 단계 선언·재관측 용어

| 용어 | 뜻과 한계 |
|---|---|
| INITIAL_PREPARED | 이전선언없이처음받은준비단계. 실제준비파일완료인증아님. |
| NEXT_PHASE | 두선언이인접단계와값조건을만족. 실제저장발생증거아님. |
| IDENTICAL_REPLAY | 전체필드가동일한같은단계메모재관측. 실제정산멱등성아님. |
| phase_evidence_sha256 | 불투명caller지문주장. journal·terminal원본인증아님. |
| exactly_once UNKNOWN | 실제일회적용·정산보장이검증/구현되지않음. |
| 독립검증라벨 미제공 | 약한라벨학습입력의부재를뜻하지않으며독립정확도검증정답은별도로없음. |



## 111~114 등록·오류 분석·GeoLLM 용어

| 용어 | 뜻과 한계 |
|---|---|
| RAW/STAGED document 등록 | 출처보고서와파일SHA의공통버전기록. VALIDATED 학습품질인증아님. |
| direct lineage | 직접부모고정참조재확인. 전이전체DAG/기관ACL과다름. |
| selected best error analysis | validation으로고른best의val·최종test혼동설명. test튜닝·독립승인아님. |
| omission/commission | 참조누락/FN과예측오탐/FP비율. 분모없으면null로평가불가. |
| predefined-pattern | 정해진조건의실제저장기록조회.현재앱은LLM mock이나LLM추론이아님. |
| local embedding smoke | 소량내부문서임베딩/메모리cosine확인.영속vectorDB·생산RAG와다름. |
| runtime 설치 vs 앱 사용 | Ollama/PostGIS설치·리스너존재와provider/DB연결은별도. |



## 115 local workflow 용어

| 용어 | 뜻과 한계 |
|---|---|
| admission | 새실행직전모델/입력상태·파일지문검사.기관권위·독립성자체공인아님. |
| claim | SQLite단일RUNNING실행권리확보.파일생성/최종DB다중원자commit과다름. |
| successful replay | 저장산출물지문확인후과거성공조회.현재입력gate재실행/새승인아님. |
| fabricated admission fixture | 임시장부에명시적으로만든승인/품질메타데이터.실제전문가평가와다름. |
| fixed global tile v1 | 고정scale/offset·작은TinyUNet타일범위.현재per_scene6밴드후보는후속. |



## 116/117 — LCLUC 수동 실행·조회 API와 화면

| Historical read | 과거 실행 기록 읽기 | 현재 모델의 새 실행 승인 아님 |
| Verified byte copy | 검증한 복사 바이트 전송 | 허용목록 파일을 복사·SHA 대조한 뒤 응답 |
| Preclaim blocked | 실행 권리 확보 전 차단 |409 receipt·기록 없음·같은 ID GET404 |
| Display invalidation | 응답 표시 무효화 | 늦은 UI 갱신 폐기이며 서버 취소 아님 |


## 118 — 검증된 선택 변화쌍 지도

| Vector subset | 일부 벡터 도형 | 최대5000개 표시·truncated이면 전체 래스터 통계와 분리 |
| Rendering structure check | 지도 렌더링 구조 검사 | finite WGS84 좌표·ring·class 관계 검사, topology/정답 인증 아님 |
| Empty bounds | 빈 결과 범위 | features0이면 bounds null, 가짜 지도 도형 없음 |
| Canonical JSON equivalence | JSON 직렬화 동치 | tuple/list 차이는 허용, bool/int 값 타입 차이는 거부 |


## 119 — 전체 래스터 전이행렬·범례·단위

| Transition matrix | 시점 간 전이행렬 | 행=이전, 열=이후; 독립 정답의 혼동행렬과 다름 |
| Class net area | 클래스 순면적 변화 | 이후 열합−이전 행합 |
| Display palette | 표시용 색상표 | 숫자ID별 색이며 taxonomy·성능/승인 정의 아님 |
| Area-based change rate | 면적 기준 변화율 | 비대각 면적합/전체면적, 분모0이면null |


## 120/121 — 고정 모델의 오류분석 읽기

| False negative, FN | 놓친 참조 픽셀 | 참조 행합−TP |
| False positive, FP | 잘못 추가 예측한 픽셀 | 예측 열합−TP |
| Nullable metric | 평가 불가 비율 | 분모0이면null이며0%가 아님 |
| Pinned error-analysis read | 고정 오류분석 읽기 | 저장 best val/test 재검산·조회, 새 평가/승인 아님 |


## 122 — per_scene 정규화 선언 계약

| Per-scene normalization | 영상별 정규화 | 제품별 scale/offset·근거를 따로 전달 |
| Declaration consistency | 선언 일관성 | 제품/밴드/숫자 일치이며 실제 bytes/기관 인증 아님 |
| OUT_OF_SCOPE | 진단 범위 밖 | global/다른 mode의 나머지를 검사하지 않음, 통과 인증 아님 |


## 123 — per_scene 세 역할 파일 지문 대조

| Role-bound byte verification | 역할별 바이트 대조 | image/evidence/metadata 각각 선언 SHA와 읽은 바이트 비교 |
| Sequential snapshots | 순차 파일 snapshot | 파일별 전후 확인이며 다중파일 같은 시점 보장 아님 |
| FILES_MATCHED_UNVERIFIED | 파일 지문 일치·미승인 | 세 역할 bytes만 확인, 모델/기관/과학/실행 미확인 |


## 124 — 실제 checkpoint manifest와 고정 모델 참조

| Actual checkpoint manifest | 실제 모델파일 내부 manifest | report의 복사 input_signature와 구별 |
| weights_only load | 제한된 가중치 형식 읽기 | state_dict 호환/추론 검증이나 완전 sandbox가 아님 |
| Ambient allowlist | 상속한 허용목록 | 설치Torch/호출 환경 정책, 새 코드가 비우거나 추가하지 않음 |


## 125 — 등록3참조와 명시 장면 파일

| Explicit scene extension | 명시 장면 확장 | 내부 source.scene_id/band_names, product에서 추정하지 않음 |
| Registry reference observation | 등록참조 관측 | canonical identity·SHA·타입/선언 검사, 권위/승인 아님 |
| Internal lineage role | 내부 계보 역할 | image와 source metadata의 직접 부모 pin 결합, 기관 공식 표준 아님 |


## 126 — actual 모델과 등록 단일 장면 결합

| Pinned single-scene composition | 고정 단일 장면 결합 | actual 모델manifest와 등록3참조 읽기의 자동 연결 |
| Aggregate byte flag | 전체 바이트 확인 flag | 양쪽 성공의 bytes 조건을 묶으며 실행 승인 아님 |
| Historical observation flags | 단계별 관측 이력 | 뒤 단계 실패에도 앞의 확인true가 남을 수 있음 |


## 127 — 요청2~6연도 순차 읽기

| Requested year label | 요청 연도 라벨 | 실제 manifest/header 촬영연도 검증과 다름 |
| Fail-fast annual read | 첫 실패 중단 읽기 | 실패 뒤 행은 NOT_CHECKED, 통과로 요약하지 않음 |
| Attempt count | 검사 시도 수 | checked_rows/calls는 성공 수와 다름 |


## 128 — 등록시간과 요청 UTC연도 결합

| Registry temporal binding | 등록시간 결합 | 같은 image manifest의 UTC window와 요청연도 대조 |
| Physical acquisition year | 실제 취득연도 | 등록선언 일치와 별도, 현재 미검증 |
| Same-get copy | 같은 조회 복사 | 시간검사와125가 같은 record copy 사용, 추가 get 없음 |


## 129 — 실제 GTiff header와 장면간 격자

| Raster header | 래스터 header | shape/밴드설명/CRS/affine, 픽셀 품질과 별도 |
| Cross-scene grid | 장면 간 격자 일치 | WKT·shape·affine6계수 exact 비교 |
| North-up metre grid | 북향 미터 격자 | projected metre/factor1·회전 없는 유한 affine의 내부 지원범위 |


## 130 — 등록 bbox와 표본화 영상 envelope

| Sampled raster envelope | 표본화 영상 사각범위 | 유한edge 변환근사, exact footprint/보수상한 보장 아님 |
| Registry bbox containment | 등록bbox 포함 | 근사envelope 포함, 실제 주전체coverage/기관AOI 승인 아님 |
| Spatial NOT_CHECKED | 공간 미검사 | 포함수학 전단계이며 하위파일은 읽었을 수 있음 |


## 131 — 등록 품질보고서와 명시 mask 파일

| Quality-report binding | 품질보고서 대상결합 | image/mask 고정ref·quality선언 연결, 품질승인 아님 |
| Opaque mask bytes | 미해석mask 바이트 | 지문만 확인, header/grid/pixel의미 미검증 |
| Partial binding history | 부분결합 이력 | 앞단true/MATCH와 전체성공을 분리 |


## 132 — 실제 영상과 mask header·격자

| Mask grid diagnostic | mask격자 진단 | header/정렬 확인, 값/구름/QA의미 승인 아님 |
| Re-snapshot SHA | 재스냅샷 지문 확인 | 131뒤 bytes변경 탐지, 원자snapshot 보장 아님 |
| Header-history scope | header관측 범위 | 하위131false와 상위132true는 범위 차이 |


## 133 — 명시 이진 마스크 값과 품질 승인 구분

| 용어 | 현재 의미와 한계 |
|---|---|
| binary_validity | 명시 정수1=유효·0=무효 내부 선언. 실제 지표 정답 인증은 아님 |
| mask_values_verified | 실제 배열이0·1이고 개수가 일치한다는 관측 |
| minimum_validity_policy_verified | 사용할 픽셀이 충분한지의 별도 정책. 이번은 항상false |
| all_valid intrinsic flags | 파일 내부 유효성 mask가 모든 픽셀을 통과시키는 상태. 배열 값이 전부1이라는 뜻은 아님 |


## 134 — 연차 공간·명시 마스크 관측과 등록 지문 연결

| 용어 | 현재 의미와 한계 |
|---|---|
| registry_manifest_join_verified | 두 읽기 단계가 관측한 영상 manifest digest의 일치. 기관 권위·원자 snapshot은 아님 |
| checked_rows | 마스크 검사를 시도한 행 수. 실패 행도 포함 |
| NOT_CHECKED mask row | 후행133을 호출하지 않은 행. 앞선130 영상 파일I/O가 없었다는 뜻은 아님 |


## 135 — 명시 분수 기준의 연차 계산과 공식 승인 구분

| 용어 | 현재 의미와 한계 |
|---|---|
| caller_policy_evaluated | 계수 전수 선검사 뒤 모든 연도의 명시 기준을 계산함 |
| caller_policy_met | 모든 연도가 호출자 비율 기준을 충족함. 기관 정책 채택/품질 승인은 아님 |
| rational threshold | 정수 분자/분모의 기준. valid×denominator와total×numerator를 비교 |
| policy NOT_CHECKED | 정책 계산을 하지 않음. 하위 파일I/O가0이라는 뜻은 아님 |


## 136 — 제한된 요청과 경로 없는 내부 안전 요약

| 용어 | 현재 의미와 한계 |
|---|---|
| request_sha256 | 검증된 JSON 값의 canonical UTF-8 지문. raw 전송 SHA·서명·권한 인증은 아님 |
| safe projection | 허용한 상태·계수만 재검산해 구성하며 경로·원 nested를 제외 |
| OUTPUT_INVALID | parent 오염/예외를 고정 결과로 바꿈. 일부 요약 성공을 반환하지 않음 |
| Draft2020-12 integer | 수학적 정수1.0도 가능.136 runtime의 float문법 거부와 차이 |


## 137 — 필수 인증 수동 API와 모델 화면의 연차 진단

| 용어 | 현재 의미와 한계 |
|---|---|
| process-local worker slot | 한 프로세스에서 진단1개. 다중 서버 전역 lock은 아님 |
| 응답 표시 중단 | 늦은 응답과 표시를 폐기. 서버 읽기 즉시 취소·rollback 보장은 아님 |
| DIAGNOSTIC_BUSY | 작업 점유 시429/Retry-After1. 자동 재시도는 없음 |
| 필수 모델 pins | 명시 version·checkpoint SHA·training report SHA. 실제 파일은 조회 전 미검증 |


## 138 — 보고서 바이트·미등록 초안 준비와 별도 출처 메타데이터

| 용어 | 현재 의미와 한계 |
|---|---|
| REPORT_METADATA_REQUIRED_UNREGISTERED | 보고서 내용은 준비됐지만 별도 메타데이터가 필요한 미등록 상태 |
| report_manifest_patch | 등록 완성본이 아닌7개 필드 초안 |
| report_metadata_required | source/spatial/temporal/quality_status/access_class의5개 별도 선언 |
| report_bytes | 메모리의 canonical UTF-8 본문. 디스크 파일 존재 증명은 아님 |


## 139 — 명시 report 메타데이터의 완성 초안과 실제 등록 구분

| 용어 | 현재 의미와 한계 |
|---|---|
| UNREGISTERED_REPORT_MANIFEST_PREPARED | 명시 메타데이터로12키 초안 완성. 실제 등록/저장 아님 |
| typed exact comparison | 같은 값처럼 보여도False와0·custom type·float-0 원형을 구분 |
| report asset metadata | 보고서 자체의 source/spatial/temporal/quality/access. 영상 사실을 자동복사하지 않음 |


## 140 — 두 새 출력의 배타적 저장과 부분 실패 보존

| 용어 | 현재 의미와 한계 |
|---|---|
| FILES_WRITTEN_UNREGISTERED | 새 출력2파일 검산. Registry 등록 아님 |
| PARTIAL_FILES_PRESERVED | 이번 생성 후 실패해 파일을 보존. 자동복구/삭제 아님 |
| stored_outputs_verified | 새 report/manifest 바이트만 확인. 원영상 artifact 승인 아님 |
| O_EXCL | 이미 존재하거나 경쟁자가 만든 항목을 덮지 않는 생성 조건 |


## 141 — 저장2파일 등록 전 읽기와 schema 확인

| 용어 | 현재 의미와 한계 |
|---|---|
| STORED_REPORT_FILES_VERIFIED_UNREGISTERED | 저장 report2파일·schema 확인. 아직 미등록 |
| manifest_schema_verified | 설치 schema의 선언 수용·canonical digest 동등. 기관/실자료 승인 아님 |
| fresh null failure | 실패 때 부분 draft/SHA/refs를 반환하지 않음. 읽기0이라는 뜻은 아님 |
| final stat | 두 번째 파일·schema 뒤 첫 파일도 재확인. 동시 원자 snapshot은 아님 |


## 142 — 보고서1버전 명시 등록과 결과 미확정 구분

| 용어 | 현재 의미와 한계 |
|---|---|
| REPORT_REGISTERED_UNAPPROVED | report 등록·readback 확인. 품질/실행 승인은 아님 |
| REGISTRATION_OUTCOME_UNCONFIRMED | 호출 뒤 확인 실패. 이미 commit됐을 수 있음 |
| registration_attempted | register 호출 직전에true. 성공 보장은 아님 |
| source_dataset_refs_verified | 기존 source2버전·파일SHA·raw manifest의 이번 관측. 전체 DAG/품질 승인은 아님 |

142의 확정 시험·보존 범위는 집중 10 PASS·관련 79 PASS·독립 12 PASS/1 SKIP이다. 실제 등록은 Temp에 한정하며 운영 DatasetVersion 0·후보 차단 4개·미승인 상태를 유지한다. 상세 시간과 초기 시험 구성 오류는 Gate142에서 구분한다.


## 143 — 명시 CLI의 점검·등록과 종료 코드 구분

명시 CLI(explicit CLI)는 기본 동작 없이 명령과 입력을 전부 지정하는 진입점이다. 결과 미확정(outcome unconfirmed)은 저장이 없었다는 뜻이 아니라 관측으로 확정하지 못했다는 뜻이다. 읽기 전용 catalog 사전 확인(read-only catalog precheck)은 기존 DB 구조 조회이며 뒤따르는 정상 Store 생성자의 모든 동작까지 읽기 전용으로 만드는 것은 아니다. 종료 코드(exit code) 0/2/3은 성공/차단/미확정을 구분하며 승인 등급이 아니다.


## 144 — 새 수집 영상의 밴드 설명과 scene mask 선언

밴드 설명(band description)은 영상 각 밴드의 이름 metadata이며 실제 물리 정체 인증이 아니다. 유한값(finite value)은 NaN과 ±Inf를 제외한 값이다. nodata=None인 binary validity mask의 0은 명시 invalid 값이며 저장 부재로 숨기지 않는다. all_valid는 GDAL의 기본 band-mask flag 관측이지 scene의 모든 픽셀이 유효하거나 품질이 승인됐다는 뜻이 아니다. scene image-quality mask와 label/AOI 결합 지원 mask를 구분한다.

144의 확정 보존 범위는 기존 snapshot 326개와 Git 고정 수집기 원문 한 개를 합친 소스 327개 중 수집기만 변경·326개 불변이다. 보호 141개·이전 증거 1381개·운영 catalog/예약을 보존했고 운영 수집·등록·학습·추론은 실행하지 않았다.


## 145 — 패치 밴드 설명 전파와 학습 지원 mask 구분

학습 지원 mask(training support mask)는 scene QA·AOI·라벨 존재·finite/nonzero 영상 조건을 결합한 학습용 영역이다. 순수 영상 품질 mask(binary validity)와 범위가 다르다. 설명 전파(description propagation)는 원 image의 밴드 metadata를 같은 순서로 옮기는 일이며 물리 밴드 인증이나 빈 이름 복원이 아니다. 배열 동등(array equality)과 파일 바이트/SHA 동등은 metadata 때문에 다를 수 있다.

145 최종 전체는 1431 PASS/1 SKIP이며 tracked source 431개 중 허용 grid 한 개만 변경·430개 불변이다. 보호 141개·이전 증거 1399개·운영 catalog/예약 보존과 운영 호출 0을 확인했다. 기존 frontend 271건은 이번 재시험 결과가 아니다.


## 146 — 완성 source manifest 한 개의 명시 등록 CLI

완성 source manifest는 id/version·자산 URI/SHA·기관/시간/공간 등 caller가 직접 명시한 등록 선언이다. 미승인 등록(unapproved registration)은 행과 digest/readback을 확인한 것이며 실제 raster 형식이나 품질 인증이 아니다. opaque 반례는 임의 바이트도 raster 선언/SHA로 등록될 수 있음을 보이는 경계 시험이다. 초기화 시작과 등록 시도는 별도 flag이며 미확정은 부재를 의미하지 않는다.

146 최종 검증은 집중 12 PASS/1 SKIP·관련 126 PASS/1 SKIP·독립 10 PASS/1 SKIP이다. 새 CLI의 DB/sidecar·같은 파일 alias 거부를 보강했고 기존 소스 432개·보호 141개·이전 증거 1416개·운영 catalog/예약을 보존했다. 실제 운영 등록은 없다.


## 147 — GeoQuery의 수동 local LCLUC workflow 근거 조회

저장 workflow 근거(read-only workflow evidence)는 과거 실행 이력·보고서를 결합해 읽는 기능이다. raw SHA 결합은 상태 기록의 artifact pin과 실제 report bytes 대조이며 출처 기관 인증이 아니다. 세대 무효화(generation invalidation)는 예전 비동기 결과가 현재 화면에 붙지 않게 하는 client 방어다. 표시 중단과 서버 취소는 다르며 local workflow와 legacy analysis의 namespace도 다르다.

147 최종은 집중9·독립7·front280·build116·backend관련34 PASS이며 실제 main Temp 브라우저와 운영5174 빈ID/disabled 적용을 확인했다. 운영 workflow GET·학습·추론은 0이고 LLM/RAG 연결 완료가 아니다. 지연 경쟁은 단위 시험, 브라우저 중단/뒤로 가기는 응답 완료 후 확인한 범위다.


최신 가용성 정정: 재개 후 재조회에서 기존 API 8000/8001/8002·Temp API8003·frontend5174/5180의 이전 세션은 관측되지 않았다. Ollama만 남은 상태에서 frontend5174만 hidden detached PID34484로 복원했고 API는 Store 복구 부작용을 피하려고 재시작하지 않았다. 따라서 앞선 실제 main Temp 브라우저 PASS와 운영5174 적용 확인은 당시 이력이며 현재 API 서비스 정상 가용성으로 표현하지 않는다. 세션 종료 원인과 Temp fixture 정리 여부는 미확인이다. dev-server-after JSON의 기록 시각은 09:39:17이며 재보존 감사는 09:39:32이다. 원래 사용자 탭 URL 보존과 API offline 상태도 구분한다.

## 재개·학습 보완 용어 추가

| 용어 | 쉬운 뜻과 이번 적용 |
|---|---|
| pending reservation / 미정산 예약 | 전송결과가확정되지않아전액남긴예산; 기존 2 건 136314880B 이며환불 가정 금지 |
| unrelated pending continuation / 다른 작업 계속 | 기존 pending key 와설정 SHA 를보존하고다른미예약 job 만실행후보에넣는명시옵션 |
| contributing patch / 클래스 기여 패치 | 이진단에서한 patch 에대상클래스 256 픽셀이상; 나지는분할별 5patch 필요 |
| same-year weak label / 동년 약한 라벨 | 영상관측연도와같은 ESRI 참조; 독립현장 정답인증과다름 |
| integration closeout / 통합 마감 | 코드/API/오류/브라우저/문서·시험증거/Git 을같은완료단위로고정; 현재서버가용성과별개 |

[147 마감·수집 중단·학습 보완 통합 해설](gate-notes/GATE_RESUME_AND_DATA_REMEDIATION_20261018.md) 참조.

## 수집 재개 결과와 학습 검사 범위 — 2026-10-18 09:57 KST

실제 최대2건 수집이 정상 완료됐다(VERIFIED_REAL). 남술라웨시2021은 거의 숲인 참조창을 기존 다양성 정책으로 보류해 신규0패치,2022는16패치 생성/11적격 증가다. 누계는 물리1400·적격1122이며 새 두 작업 계상 합계19548647B,429회로=false다. 기존 중단2건의 예약136314880B와 부분파일은 보존했다. 두 작업으로 제한한 정상 종료이며 계속 실행중이라고 보고하지 않는다.

최초 실제 학습 준비도 검사는 병렬 수집의 원본 aggregate·원장 갱신을 SHA 대조에서 감지해 성공summary 없이 종료했고 실패근거를 보존했다. 고정1095후보의 별도 재검사와 신규수집분을 포함하는 새 후보 QA는 서로 다르다. 적격1122는 수집 누계이며 정식 학습 승인으로 해석하지 않는다. 최종 근거와 재검사 상태는 [통합 Gate](gate-notes/GATE_RESUME_AND_DATA_REMEDIATION_20261018.md)의 최신 관측 절을 읽는다.

09:58 최종 감사: 적격 train/val/test639/233/250, 신규16중 적격11·부적격5다. 신규 나지 픽셀 총수는 **0픽셀**이므로 나지 차단 해결은 아니다. 실행lock 해제·기존 pending2만 보존·신규 잔여2341906244B를 확인했다(`collection-resume-audit-20261018-final-outcome.json`).

### API 복원 후속 — 앞선 offline은 과거 관측

Root가 기존 `main.authorized`의 토큰 미설정 localhost 개발 모드를 확인한 뒤 기존 코드·토큰·브라우저 인증 설정을 바꾸지 않고8002 API를 PID33956으로 복원했다. API와 Vite는 모두127.0.0.1에만 바인딩했다. 앞선150의 인증 재사용 조건부 보류는 초기 보수적 판단 이력이며 현재의 영구 차단이 아니다. 실제 GET·브라우저·catalog 보존 최종 검증은 담당의 후속 근거에서 확정한다. API 실행과 학습 준비·모델 승인도 별개다.


## 10:01 KST 확정 — 고정 후보 재검사와 서비스 복원

**VERIFIED_REAL:** 고정1095후보의 실제 raster 재검사는296.625초에 완료됐다. 고정 후보·정책·과거 QA·수집 전 보존 사본4개 SHA가 유지됐고, 파일 기록4285개를 검증했다. 적격628/217/250, 나지 차단4건, `ready_for_training=false`, `scientific_accuracy_validated=false`가 과거 후보 QA와 같음을 확인했다. summary의 `same_as_stored_candidate_QA` 아래 true는 ‘과거 결과와 같음’이라는 비교 결과이며 준비·정확도 승인 true가 아니다. 새1122 수집누계에 대한 새 후보 QA는 여전히 별도 후속이다. 최초 병렬수집 pin 대조 실패도 보존했다(`ml-resume-audit-20261018-candidate-only-summary.json`).

**VERIFIED_REAL:** 10:01:35 API PID33956에서 `/healthz`, `/readyz`, `/api/health`와 Vite5174 경유 `/api/health`가 모두GET200으로 응답했다. 기존 사용자 탭의 상태 새로고침에서도 ‘로컬 분석 서버 연결됨’을 확인했다. catalog14행의 raw·canonical SHA가 전후 같고 현재 access log의 POST는0이다. API/Vite는127.0.0.1이며 토큰 미설정인 기존 localhost 개발 모드, 인증·토큰·브라우저 설정 변경0이다. 앞선 API offline/보류는 초기 관측 이력이다. 이 복원은 공유 운영 배포·모델 정확도·학습 준비 인증이 아니다(`147-local-service-restore-20261018-verified.json`).


## 최종 동결 — 2026-10-18 10:07 KST

이번148 변경 뒤 전체 백엔드 회귀는 **1452건 중1450 PASS·2 SKIP·1046.064초·종료0**이다(`collection-resume-root-full-20261018.log`, `collection-resume-closeout-20261018.json`). 두 SKIP은 Windows 실제 symlink 권한 제한으로, `test_collection_recovery.RecoveryPlanTests.test_artifact_symlink_cannot_read_outside_data_root`와 `test_source_raster_registration_cli.SourceRasterRegistrationCLITests.test_actual_symlink_to_catalog_rejected_or_permission_skip`이다. 후자는1314 권한 오류를 명시한다. 이전145 전체1431 PASS·1 SKIP은 과거 이력이며 이번 결과와 구분한다. 집중7·독립7·전체 회귀는 겹치므로 합산하지 않는다. 코드시험 통과는 운영 모델 정확도·독립 정답·기관 승인이 아니다.

고정1095후보는 실제 QA 뒤4285파일을28.188초에 다시 SHA 계산하여 불일치0을 확인했다(`ml-resume-audit-20261018-final-verification.json`). 후속150 실제 브라우저에서 서버 연결과147 빈 ID/조회 disabled를 확인했고 catalog14행 SHA 보존·운영 POST0을 유지했다. 전체 프로젝트는 미완료이며 학습은 나지4차단으로 BLOCKED다.

**PLANNED — 다음152:** 기존1024창을 넓혀 받으면 중복되는 반텐 나지 검토 위치를256×256 표적창으로 명시 계획하는 RFC를 작성 중이다. 이는 아직 실행 코드나 새 수집 성공이 아니다. 원본 정합·동년 참조·공유 예산·고정 split·기존 공간/scene 중복 방지·품질 검사를 보존하는 설계가 필요하다. 기존 pending2건 정산을 합성하거나 중복방지 기준을 낮추지 않는다.


## 156 통합 — 부족 셀 우선 수집·별도 후보 QA·나지 표적 준비

셀 부족(cell deficit)은 각 주·연도 적격수와 바닥28의 차이 max(0,28-n)를 모두 더한 값이며 초과 셀로 상쇄하지 않는다. 전체 목표 부족(target gap)은 max(0,1200-적격합)으로 별도다. 고정 cohort는 특정 source SHA의 행 집합이며 뒤의 수집이 자동 포함되지 않는다. 나지 기여 패치는 적용 valid 안에 ESRI8/모델7 픽셀이256개 이상 있는 패치이며 단순14픽셀 증가와 다르다. 로컬 표적 검산은 실행 허용이 아니다.


round2 최종: EastJava2025 g01/g02는 모두 AOI 중심점이 COG 범위 밖이어서 failed였다. 원장 정산은 끝났지만 수집 성공은 아니며 신규 물리·적격·나지는 0이다. 계상 비용은1325635B, 잔여2296542772B이고 누계1432/1141/291·목표부족59·셀부족132는 유지됐다.429는 false이며 기존 pending 두 건과136314880B 예약을 보존했다. round2 stdout은 worker 시작/종료 각각2개를 전달했고 첫 round stdout 부재 이력과 다르다. 상태·수치는 각 실행 시점의 순차 관측이며 실제 후보 QA에 자동 포함되지 않는다.


153 최종 실제 QA: 고정 원본 1400행/적격 1122개(639/233/250)의 차단 5건을 230.906초에 확인했다. 반텐 16행을 새 후보에서만 제외해 1384행/적격 1106개(639/217/250)가 됐다. 후보 QA는 239.188초에 나지 차단 4건과 학습 준비 false를 확인했다. 보존 행과 원본의 일치·완전한 제외/보존 partition·scene/source group/image SHA의 분할 간 충돌 0을 추가 검산했다. 파일 4335개의 SHA도 9.125초에 다시 계산해 불일치 0이었다. 원본 snapshot SHA921152…·정책·구1095 후보는 불변이며 이후 1432행 수집은 이 QA에 포함되지 않는다. 공유 source 차단 미관측은 완전 공간 독립성·현장 정답·과학 승인과 다르다.

현재 round3 EastJava2025g03·Gorontalo2022g03의 제한2건을 시작했으며 실정산·적격 증가량은 아직 대기다. round1/2 완료 값과 실행 중인 round3를 구분한다. 후보 pointer는 source/candidate/QA 세 pin을 검산해 발행했고 API 후보 available=true·현재 원본과 cohort 일치=false를 확인했다. 후보의 실제 화면 표시와 원본 cohort 불일치 경고를 최종 검증했다.


154 최종 실브라우저는 현재 원본1432물리/1141적격/291적격 외·split658/233/250·목표부족59/셀부족132와 고정 후보1106적격·split639/217/250·차단4건·ready=false를 분리 표시했다. 현재 원본 SHA7eac…와 후보 생성 원본 SHA921152…가 달라 새 수집분을 자동 포함한 후보가 아니라는 경고를 확인했다. 수동 새로 조회 시 이전 표를 지우고 단일 busy 뒤 재표시했고 관측 console error/warn0·가로 넘침0이었다. 최초 후보 GET은 수 분 걸렸으므로 SLA로 표현하지 않는다. 모바일·강제 지연·인증 실패는 실제 화면 미재현이며 단위 시험과 구분한다.

최종 추가 관련 회귀는48 PASS/5.326초다. stale 현재 원본 SHA를 먼저 확인해 과거 readiness4335개 불필요 재해시를 생략하되 source_matches_current_manifest=false 판정은 유지했다. 실제 서버 재적용·성능 SLA는 코드 시험과 별도다. 이전47 PASS/11.479초와 묶음을 합산하지 않는다.153의 source1400/후보1106 결과는 확정했으며, 별도로 시작한159 source1432 snapshot QA와 round3 제한 수집은 아직 진행 중이다. 이후 결과를 이번153 cohort에 소급하지 않는다.


### round3 완료 후 관측 정정 — 앞선 수집·UI 수치는 각 시점 이력

10:35:17 round3는 두 작업 정산을 마쳤다. 신규 물리32개·적격23개·저장 참조 나지148픽셀을 더해 누계1464물리/1164적격/300적격 외, split681/233/250이다. 셀 부족은132→109, 전체1200 목표 부족은36이다. 이번 세 round 합계는 신규64물리·42적격·저장 나지162픽셀, 계상87636806B이며 잔여2254269438B다.429는false,실행 잠금은 정상 해제됐고 기존 pending 두 건의136314880B는 보존했다. 나지162픽셀을 새 기여 patch·분할별0.5%·학습 차단 해소로 해석하지 않는다.

기존 UI의1432/1141 관측은 당시 이력이다. API8002를 PID36400으로 재적용해 /api/health200·catalog14 SHA 보존을 확인했다. 최신 GET의 원본1164와 고정 후보1106은 서로 다른 cohort이며 source_matches_current_manifest=false다. 실제 새 UI refresh 확인은 후속이다. GET15.838초는 한 번의 관측이며 SLA가 아니다. 기존153 후보의 나지4차단·4335파일 pin 불일치0과 구1095 보존은 그대로다.

159는1432행 snapshot을 고정한 별도 후속이다. 원본 단계의 적격1141/차단5건·164.672초 관측과 진행 중인 전체 후보 생성/QA를 구분한다. 이후 round3의 새32행은 이 snapshot에 포함되지 않는다. 최종 후보 수량은 영수증·summary·파일 재검산이 끝나기 전 확정하지 않는다.

Root는 병행 Toolbox 작업을 제외한 공개 HEAD와 이번7개 frontend 파일만 격리해 build120모듈/32.33초를 통과했다. 최초 격리시험193 PASS/33 FAIL은 fixture 미수출 ENOENT 이력으로 보존했다. fixture 연결 후 현재 로그는260건 중254 PASS/6 FAIL/22.7347215초이며 최종 검증은 아직 대기다. 초기 fixture 준비 오류와 이후6 FAIL의 원인·최종 결과를 구분해 확인하며 이 실패를 숨기거나 전체 통과로 기록하지 않는다. 앞선 front288/병행 build123과 격리 build120은 서로 다른 소스 범위다.


격리 frontend 최종 정정: 공개 HEAD76949와 동결된 이번 UI7파일만 합친 범위에서288 PASS/0 FAIL/36.4999934초, build120모듈/32.33초를 확인했다. 병행 Toolbox WIP·App·PShell 변경은 이 격리 범위에 포함하지 않았다. 최초33 FAIL은 evidence fixture 미수출, 다음6 FAIL은 Python 시험 import 의존성 연결 누락이었다. 원로그를 보존하고 fixtures/backend/contracts/tests/.runtime/scripts 참조 junction을 보완해 제품 소스 변경 없이 최종 통과했다. 복사·pin metadata 출력 뒤 cp949 경로 print 오류도 준비 도구 이력으로 보존하며 복사 실패나 제품 결함으로 확대하지 않는다. 앞선254 PASS/6 FAIL은 보완 전 이력이며 현재 최종으로 사용하지 않는다. 최신 원본1464/1164의 실제 UI refresh와159 후보 QA는 별도 후속이다.


최신 UI 실제 재조회 확정: 응답 시각2026-10-18 10:41:01 KST의 실제5174→8002 화면은 원본1464물리/1164적격/300적격 외·split681/233/250·목표 부족36/셀 부족109·source SHA c57a…를 표시했다. 고정 후보는 source1400 SHA921152…의1106적격(639/217/250)·나지4차단·ready=false를 유지했고 현재 원본과 불일치 경고를 확인했다. 관측 console error/warn0·가로 넘침0·동결 UI7개 SHA 불일치0이다. 모바일·강제 지연은 실브라우저 미검증이며 저장 품질 집계를 새 native QA로 해석하지 않는다.

격리 frontend 최종288 PASS/36.4999934초·build120모듈/32.33초와 초기 준비 오류 이력을 분리했다. 이전1432 UI는 당시 관측으로 보존한다. round4 반텐2025 g01/g02는 계획 선정만 했으며 아직 실행 전이다.159의 source1432 기반 새 후보 native QA는 진행 중이고 source1400 기반153 후보 완료와 구분한다. 현재 원본1464나 round4 결과를159 QA에 자동 포함됐다고 쓰지 않는다. 전체 개발·독립 정답·나지 보완·기관/학습/배포 승인은 계속 미완료다.


### 159 후속 후보 QA 완료 — 2026-10-18 10:48 KST

PLANNED→VERIFIED_REAL(고정 원본의 파일/래스터 검사 범위):1432행 시점 원본의 새후보는 반텐16행을 제외해1416행/1125적격(train658/val217/test250)이다. sourceQA164.672초·candidateQA216.0초·별도4435파일 SHA10.328초 검사에서 불일치0·source identity 교차분할0을 확인했다. 나지1432/209/1025픽셀·기여0/0/0·차단4·학습미준비/독립정확도미검증은 유지된다. 부가 connectivity 진단은1001820쌍이 기존100만cap을 넘어 NOT_CAPTURED_BUDGET이며 가드를 완화하지 않았다. 최신1464 원본의 나머지23적격은 포함하지 않는다. UI pointer는 아직검증된153의1106후보를 표시한다.1125후보의 API/UI 승계는 다음작업이며 실제화면 반영완료로 표현하지 않는다. 근거:docs/implementation/159_next_collection_candidate_qa.md,evidence/integration/priority-ml-next-20261018-summary.json,priority-ml-next-20261018-final-verification.json.


### 161 후속 UI·수집 완료 근거 — 2026-10-18 10:54 KST

VERIFIED_REAL(수집·파일검사·실제조회범위):4차완료1496물리/1196적격(681/265/250),셀부족97/목표부족4,원본val나지600픽셀·기여1개다. 검증후보1125(658/217/250)를3핀검산·이전receipt보존후UIpointer로승계했고실제브라우저에서차단4·미준비·현재원본과고정source불일치를확인했다. 최신55적격은후보QA밖이다. 나지0.5%/기여5개·독립정답·표적집행미연결차단은미해소다.5차동자바2021 g02/g03 PID33756은시작/완료미확인이다. 보고10분ACTIVE와실제collector/학습0을구분한다. 쉬운설명·이론·동작·증거·발표·Q&A는[161 이해노트](gate-notes/GATE_CANDIDATE159_UI_ROUND4_20261018.md)에모았다.


### 최신 5차 완료 관측 — 2026-10-18 11:00 KST

VERIFIED_REAL(실제수집·고정후보·조회범위): 원본1512물리/1212적격(697/265/250), 셀 부족85·전체1200 수량 부족0이다. 누출16행을 제외한 고정 후보1125(658/217/250)는 UI에 연결됐지만 이후71적격은 QA 범위 밖이다. 나지1586/600/1025픽셀·기여0/1/0, 나지4차단·학습미준비와 독립정확도미검증은 유지한다.5차 한 batch는 COG 범위 오류0개, 다른 batch는16적격/나지6픽셀이며 실제 검사9.4286137초를 완료했다. 감사helper의 scene-level 실패처리 초기로그를 보존했다.6차 동자바2024 두창은 PID8688로 시작/완료미확인이다. 전체개발·나지목표 완료가 아니며10분 보고를 계속한다. 근거: `evidence/integration/priority-collection-round5-final-20261018.json`, `evidence/integration/priority-collection-independent-round5-20261018.json`, `evidence/integration/priority-ml-next-ui-round5-20261018.json`, `evidence/integration/priority-collection-round6-launch-20261018.json`.
