"""고정된 기존 원본만 새 후보로 pin하고 실제 파일 QA/선택 CPU smoke를 실행한다."""
import argparse
import json
from pathlib import Path
import sys

PROJECT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT))
from backend.app.ml.unit370_training import audit_and_optional_smoke, write_handoff


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', required=True, type=Path)
    parser.add_argument('--source-sha256', required=True)
    parser.add_argument('--data-root', type=Path, default=PROJECT / 'data')
    parser.add_argument('--output', required=True, type=Path)
    parser.add_argument('--execute-smoke', action='store_true')
    parser.add_argument('--epochs', type=int, default=1)
    parser.add_argument('--max-seconds', type=float, default=120)
    args = parser.parse_args()
    result = audit_and_optional_smoke(args.source, args.source_sha256, args.data_root, args.output,
                                      execute_smoke=args.execute_smoke, epochs=args.epochs, max_seconds=args.max_seconds)
    write_handoff(args.data_root, args.output)
    print(json.dumps({k: result[k] for k in ('status', 'candidate_rows', 'patch_counts_by_split', 'training_executed', 'metric_kind', 'blockers')}, ensure_ascii=True))


if __name__ == '__main__':
    main()
