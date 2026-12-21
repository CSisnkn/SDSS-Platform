"""Preflight or run one pinned, bounded Sentinel-2 SCL full-tile batch."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "backend"))

from app.ml.province_year_coverage import PinnedFile  # noqa: E402
from app.ml.province_year_full_tile_batch_orchestrator import (  # noqa: E402
    inspect_full_tile_batch_preflight,
    run_full_tile_collection_batch,
)


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--boundary", type=Path, required=True)
    parser.add_argument("--boundary-sha256", required=True)
    parser.add_argument("--starting-mosaic", type=Path, required=True)
    parser.add_argument("--starting-mosaic-sha256", required=True)
    parser.add_argument("--batch-decision", type=Path, required=True)
    parser.add_argument("--batch-decision-sha256", required=True)
    parser.add_argument("--source-root", type=Path, required=True)
    parser.add_argument("--evidence-dir", type=Path)
    parser.add_argument(
        "--ledger",
        type=Path,
        default=ROOT / "data/first-group-training-budget/global-ledger.json",
    )
    parser.add_argument(
        "--execution-lock",
        type=Path,
        default=ROOT / "data/first-group-training-budget/global-ledger.execution.lock",
    )
    parser.add_argument(
        "--execute",
        action="store_true",
        help="Perform the authorized remote collection. Without this flag the command is read-only.",
    )
    args = parser.parse_args()
    common = {
        "workspace": ROOT,
        "boundary": PinnedFile(args.boundary, args.boundary_sha256),
        "starting_mosaic": PinnedFile(args.starting_mosaic, args.starting_mosaic_sha256),
        "batch_decision": PinnedFile(args.batch_decision, args.batch_decision_sha256),
        "source_root": args.source_root,
        "ledger_path": args.ledger,
        "execution_lock": args.execution_lock,
    }
    try:
        if args.execute:
            if args.evidence_dir is None:
                parser.error("--evidence-dir is required with --execute")
            result = run_full_tile_collection_batch(
                **common,
                evidence_dir=args.evidence_dir,
            )
        else:
            result = inspect_full_tile_batch_preflight(**common)
            result = {key: value for key, value in result.items() if key != "prepared_items"}
    except Exception as exc:
        print(json.dumps({
            "status": "FAILED",
            "error_type": type(exc).__name__,
            "error": str(exc),
        }, ensure_ascii=False))
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result.get("status") == "PASS" or args.execute else 2


if __name__ == "__main__":
    raise SystemExit(main())
