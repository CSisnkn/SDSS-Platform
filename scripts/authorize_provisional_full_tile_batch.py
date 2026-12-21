"""Create the explicit bounded-collection decision from a pinned plan."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "backend"))

from app.ml.province_year_coverage import PinnedFile, sha256_file  # noqa: E402
from app.ml.province_year_full_tile_batch_orchestrator import authorize_pinned_full_tile_plan  # noqa: E402


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--plan", type=Path, required=True)
    parser.add_argument("--plan-sha256", required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--batch-run-id", default="unit368-fulltile-batch")
    args = parser.parse_args()
    try:
        result = authorize_pinned_full_tile_plan(
            workspace=ROOT,
            plan=PinnedFile(args.plan, args.plan_sha256),
            output_path=args.output,
            batch_run_id=args.batch_run_id,
        )
    except Exception as exc:
        print(json.dumps({"status": "FAILED", "error_type": type(exc).__name__, "error": str(exc)}))
        return 2
    print(json.dumps({
        "status": "AUTHORIZED",
        "decision_path": str(args.output.resolve()),
        "decision_sha256": sha256_file(args.output),
        "item_count": len(result["items"]),
        "automatic_training": False,
        "automatic_promotion": False,
        "automatic_deployment": False,
    }, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
