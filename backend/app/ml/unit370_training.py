"""Unit370: 고정 원본의 파생 후보 QA와 승인 없는 운영 승격을 분리한다."""
import hashlib
import json
import os
import re
from pathlib import Path
from datetime import datetime, timezone

from .dataset import file_digest
from .raster import safe_path
from .readiness import assess, default_policy, verify_files
from .split_planning import plan_split_repair, write_plan
from .split_validation import load_json_document


def _new_json(path, value):
    """기존 증거를 덮지 않는 로컬 append-only 계약이며 WORM 저장소는 아니다."""
    with path.open('x', encoding='utf-8') as stream:
        json.dump(value, stream, ensure_ascii=False, indent=2, allow_nan=False)
        stream.flush()
        os.fsync(stream.fileno())


def freeze_source(source, expected_sha256, destination):
    source, destination = Path(source), Path(destination)
    if not re.fullmatch('[a-f0-9]{64}', str(expected_sha256)):
        raise ValueError('명시적인 source SHA256이 필요합니다.')
    if source.stat().st_size > 96 * 1024 ** 2:
        raise ValueError('원본 manifest 크기 상한 초과')
    raw = source.read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected_sha256:
        raise ValueError('원본 SHA 불일치: 진행 중 자료나 변경된 자료를 사용할 수 없습니다.')
    document = load_json_document(source)
    if document.get('synthetic') or 'collecting' in str(document.get('status', '')).lower():
        raise ValueError('합성/수집 중 manifest는 실제 고정 후보 입력으로 사용할 수 없습니다.')
    if file_digest(source) != expected_sha256:
        raise ValueError('원본이 읽는 동안 변경되었습니다.')
    with destination.open('xb') as stream:
        stream.write(raw)
        stream.flush()
        os.fsync(stream.fileno())
    return {'path': str(source.resolve()), 'sha256': expected_sha256, 'bytes': len(raw),
            'snapshot_path': str(destination.resolve()), 'snapshot_sha256': file_digest(destination)}


def independent_reference_gate(reference):
    """평가 계획만 검사한다. 선언만으로 독립성·정확도·승인을 인증하지 않는다."""
    reference = reference or {}
    blockers = []
    if reference.get('label_origin') in {'esri_io', 'worldcover', 'dynamic_world', 'klhk', 'onemap', 'synthetic'}:
        blockers.append('REFERENCE_NOT_INDEPENDENT_GROUND_TRUTH')
    if reference.get('label_origin') not in {'field_survey', 'expert_interpretation'}:
        blockers.append('INDEPENDENT_LABEL_ORIGIN_UNCONFIRMED')
    if reference.get('reference_kind') != 'expert_independent' or reference.get('independent_ground_truth') is not True:
        blockers.append('INDEPENDENT_GROUND_TRUTH_MISSING')
    for field in ('reviewer', 'label_provenance', 'independent_test_ref', 'acceptance_threshold_ref'):
        if not isinstance(reference.get(field), str) or not reference[field].strip():
            blockers.append('MISSING_' + field.upper())
    return {'ready_for_reference_review': not blockers, 'blockers': blockers,
            'independence_verified': False, 'scientific_accuracy_validated': False,
            'independent_accuracy': {'overall_accuracy': None, 'f1': None, 'mean_iou': None},
            'interpretation': '계획/제출자 진술 검토만 가능; 실제 라벨 해시·분리·전문가 검토와 실측 평가 별도'}


def audit_and_optional_smoke(source, expected_sha256, data_root, output_dir, *, execute_smoke=False,
                             epochs=1, max_seconds=120):
    """threshold를 완화하지 않고 실제 파일 QA 후에만 제한 CPU 실험을 허용한다."""
    if type(execute_smoke) is not bool or type(epochs) is not int or not 1 <= epochs <= 2:
        raise ValueError('명시적 실행 선택과 1~2 epoch만 허용합니다.')
    if type(max_seconds) not in (int, float) or not 0 < max_seconds <= 120:
        raise ValueError('CPU smoke 시간은 0초 초과 120초 이하입니다.')
    root = Path(data_root).resolve()
    source = safe_path(root, source)
    output = safe_path(root, output_dir)
    if output.exists() or output == root or output.is_symlink():
        raise ValueError('새로운 data_root 내부 출력 디렉터리가 필요합니다.')
    # 잘못된 입력에는 출력도 만들지 않는다.
    if file_digest(source) != expected_sha256:
        raise ValueError('원본 SHA 불일치')
    output.mkdir(parents=True)
    pins = freeze_source(source, expected_sha256, output / 'source.json')
    policy = default_policy()
    plan = plan_split_repair(output / 'source.json', expected_sha256, province_splits=policy['province_splits'])
    write_plan(plan, output / 'split-plan.json', derived_manifest=output / 'candidate.json')
    _new_json(output / 'policy.json', policy)
    readiness = assess([output / 'candidate.json'], root, policy)
    _new_json(output / 'readiness.json', readiness)
    report = {'schema_version': 1, 'unit': 370, 'created_at': datetime.now(timezone.utc).isoformat(),
              'status': 'QA_COMPLETED_TRAINING_BLOCKED' if not readiness['ready_for_training'] else 'READY_FOR_DEVELOPMENT_SMOKE',
              'input_pin': pins, 'candidate_sha256': file_digest(output / 'candidate.json'),
              'split_plan_sha256': file_digest(output / 'split-plan.json'),
              'source_rows': len(load_json_document(output / 'source.json')['scenes']),
              'candidate_rows': len(plan['retained_row_indexes']), 'excluded_row_indexes': plan['excluded_row_indexes'],
              'original_scene_conflicts': plan['conflicts'],
              'patch_counts_by_split': readiness['patch_counts_by_split'],
              'class_counts_by_split': readiness['class_counts_by_split'],
              'reference_balance_by_split': readiness['reference_balance_by_split'],
              'blockers': readiness['blockers'], 'ready_for_training': readiness['ready_for_training'],
              'metric_kind': 'weak_label_agreement', 'independent_evaluation': False,
              'scientific_accuracy_validated': False, 'independent_reference_review': independent_reference_gate(None),
              'training_attempted': False, 'training_executed': False, 'completed_training_epochs': 0,
              'training': None, 'checkpoint_path': None, 'checkpoint_sha256': None,
              'promotion_allowed': False, 'deployment_allowed': False, 'registered': False,
              'limitations': ['공개 참조라벨 일치도는 독립 현장 정확도가 아니다.',
                              'SCL full-tile/1km 관측 inventory는 6밴드 학습 패치가 아니다.',
                              '로컬 pin은 해시 기반 불변성 검사이며 WORM/기관 승인/전역 트랜잭션이 아니다.']}
    # QA 도중 원본/후보의 바이트가 변하면 학습 단계에 들어가지 않는다.
    if file_digest(source) != expected_sha256 or file_digest(output / 'source.json') != expected_sha256:
        raise ValueError('QA 도중 고정 원본이 변경되었습니다.')
    verify_files(readiness['verified_files'], root)
    if execute_smoke and readiness['ready_for_training']:
        from .service import prepare_dataset, train_model
        identifier = 'unit370_' + report['candidate_sha256'][:12] + '_' + output.name
        if not re.fullmatch('[A-Za-z0-9_-]{1,80}', identifier):
            raise ValueError('출력 디렉터리 이름은 짧은 영문/숫자/_/-를 사용하세요.')
        prepared = prepare_dataset({**readiness['prepared_payload'], 'dataset_id': identifier}, root)
        trained = train_model({'dataset_path': prepared['manifest_path'], 'model_id': identifier,
                               'device': 'cpu', 'epochs': epochs, 'batch_size': 1, 'cpu_threads': 2,
                               'max_seconds': max_seconds, 'seed': policy['seed']}, root)
        completed = trained.get('epochs_executed', 0)
        report.update(training_attempted=True, training_executed=completed > 0, completed_training_epochs=completed,
                      training=trained, dataset=prepared, checkpoint_path=trained.get('checkpoint_path'),
                      checkpoint_sha256=trained.get('checkpoint_sha256'), status='DEVELOPMENT_SMOKE_' + trained['training_state'].upper())
    _new_json(output / 'report.json', report)
    return report


def write_handoff(data_root, output_dir):
    """완료된 QA의 원문을 보존하고 해시 결속된 인계 요약을 새 파일로 작성한다."""
    root = Path(data_root).resolve()
    output = safe_path(root, output_dir)
    report = load_json_document(output / 'report.json')
    readiness = load_json_document(output / 'readiness.json')
    if file_digest(output / 'candidate.json') != report['candidate_sha256'] or file_digest(output / 'source.json') != report['input_pin']['sha256']:
        raise ValueError('고정 후보/원본 변경으로 인계할 수 없습니다.')
    if report['patch_counts_by_split'] != readiness['patch_counts_by_split'] or report['blockers'] != readiness['blockers']:
        raise ValueError('실제 QA와 인계 보고서가 다릅니다.')
    trained = report.get('training') or {}
    result = {'schema_version': 1, 'status': report['status'], 'metric_kind': 'weak_label_agreement',
              'source_sha256': report['input_pin']['sha256'], 'candidate_sha256': report['candidate_sha256'],
              'readiness_sha256': file_digest(output / 'readiness.json'), 'report_sha256': file_digest(output / 'report.json'),
              'source_rows': report['source_rows'], 'candidate_rows': report['candidate_rows'],
              'patch_counts_by_split': readiness['patch_counts_by_split'],
              'class_counts_by_split': readiness['class_counts_by_split'], 'blockers': readiness['blockers'],
              'training_executed': report['training_executed'], 'completed_training_epochs': trained.get('epochs_executed', 0),
              'weak_label_test_metrics': trained.get('test_metrics'), 'checkpoint_path': report.get('checkpoint_path'),
              'checkpoint_sha256': trained.get('checkpoint_sha256'), 'independent_evaluation': False,
              'independent_accuracy': {'overall_accuracy': None, 'f1': None, 'mean_iou': None},
              'scientific_accuracy_validated': False, 'promotion_allowed': False, 'deployment_allowed': False,
              'registered': False, 'note': 'QA 원문 보존; 독립 정답/실측/전문가 승인 없는 운영 승격 불가'}
    _new_json(output / 'handoff.json', result)
    return result
