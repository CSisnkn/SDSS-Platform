"""Evaluate a completed, pinned Sentinel-2 SCL full-tile batch."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
BACKEND = ROOT / "backend"
if str(BACKEND) not in sys.path:
    sys.path.insert(0, str(BACKEND))

from app.ml.full_tile_batch_evaluator import (  # noqa: E402
    FullTileBatchEvaluationError,
    evaluate_completed_full_tile_batch,
    rebuild_once_and_evaluate_full_tile_batch,
)
from app.ml.province_year_coverage import PinnedFile  # noqa: E402


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--starting-manifest", type=Path, required=True)
    parser.add_argument("--starting-sha256", required=True)
    parser.add_argument("--final-manifest", type=Path)
    parser.add_argument("--final-sha256")
    parser.add_argument("--boundary", type=Path)
    parser.add_argument("--source-root", type=Path)
    parser.add_argument("--final-output-dir", type=Path)
    parser.add_argument("--report", type=Path, action="append", required=True)
    parser.add_argument("--report-sha256", action="append", required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--advisory-target-pct", type=float, default=95.0)
    return parser


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8")
    args = _parser().parse_args()
    if len(args.report) != len(args.report_sha256):
        print(json.dumps({"status": "BLOCKED", "error": "REPORT_PIN_COUNT_MISMATCH"}))
        return 2
    try:
        reports = [PinnedFile(path, digest) for path, digest in zip(args.report, args.report_sha256)]
        if args.final_manifest is not None or args.final_sha256 is not None:
            if args.final_manifest is None or args.final_sha256 is None:
                raise FullTileBatchEvaluationError("FINAL_MANIFEST_PIN_INCOMPLETE")
            result = evaluate_completed_full_tile_batch(
                starting_manifest=PinnedFile(args.starting_manifest, args.starting_sha256),
                final_manifest=PinnedFile(args.final_manifest, args.final_sha256),
                report_refs=reports,
                output_path=args.output,
                advisory_target_pct=args.advisory_target_pct,
            )
        else:
            if args.boundary is None or args.source_root is None or args.final_output_dir is None:
                raise FullTileBatchEvaluationError("REBUILD_INPUTS_REQUIRED")
            result = rebuild_once_and_evaluate_full_tile_batch(
                boundary_path=args.boundary,
                source_root=args.source_root,
                output_dir=args.final_output_dir,
                starting_manifest=PinnedFile(args.starting_manifest, args.starting_sha256),
                report_refs=reports,
                evaluation_output_path=args.output,
                advisory_target_pct=args.advisory_target_pct,
            )
    except FullTileBatchEvaluationError as exc:
        print(json.dumps({"status": "BLOCKED", "error": str(exc)}))
        return 2
    print(json.dumps({
        "status": result["status"],
        "completed_tiles": result["batch"]["completed_tiles"],
        "observed_gain_pixels": result["mosaic"]["observed_gain_pixels"],
        "recommended_max_full_tiles": result["next_scale_decision"]["recommended_max_full_tiles"],
        "output": str(args.output.resolve()),
    }))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
