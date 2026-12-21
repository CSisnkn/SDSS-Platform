"""Create a pinned, non-executing plan for the next six SCL full tiles."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "backend"))

from app.ml.full_tile_batch_planner import plan_full_tile_batch  # noqa: E402
from app.ml.province_year_coverage import PinnedFile  # noqa: E402


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--mosaic", type=Path, required=True)
    parser.add_argument("--mosaic-sha256", required=True)
    parser.add_argument("--full-tile-history", type=Path, required=True)
    parser.add_argument("--full-tile-history-sha256", required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    try:
        result = plan_full_tile_batch(
            workspace=ROOT,
            mosaic=PinnedFile(args.mosaic, args.mosaic_sha256),
            full_tile_history=PinnedFile(args.full_tile_history, args.full_tile_history_sha256),
            output_dir=args.output_dir,
        )
    except Exception as exc:
        print(json.dumps({"status": "FAILED", "error_type": type(exc).__name__, "error": str(exc)}))
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["status"] == "PREFLIGHT_READY" else 3


if __name__ == "__main__":
    raise SystemExit(main())

