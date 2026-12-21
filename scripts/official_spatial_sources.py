from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from backend.app.data.official_spatial_connectors import (  # noqa: E402
    KlhkAnnualLandCoverConnector,
    OneMapBoundaryConnector,
    OneMapRtrwConnector,
    OfficialSpatialConnectorError,
    source_registry,
)


def parser() -> argparse.ArgumentParser:
    result = argparse.ArgumentParser(description="Discover or snapshot pinned official spatial sources.")
    sub = result.add_subparsers(dest="command", required=True)
    sub.add_parser("registry", help="Print the connector registry without network access.")

    discover = sub.add_parser("discover", help="Read bounded service metadata only.")
    discover.add_argument("--source", choices=("onemap-boundary", "onemap-rtrw", "klhk"), required=True)
    discover.add_argument("--year", type=int)
    discover.add_argument("--execute", action="store_true")

    download = sub.add_parser("download-onemap", help="Download one First Group province as raw GeoJSON pages.")
    download.add_argument("--source", choices=("boundary", "rtrw"), required=True)
    download.add_argument("--province", required=True)
    download.add_argument("--output-dir", type=Path, required=True)
    download.add_argument("--execute", action="store_true")

    klhk_download = sub.add_parser(
        "download-klhk",
        help="Download a bounded AOI from a human-confirmed KLHK feature layer.",
    )
    klhk_download.add_argument("--year", type=int, required=True)
    klhk_download.add_argument("--layer-url", required=True)
    klhk_download.add_argument("--class-field", required=True)
    klhk_download.add_argument(
        "--envelope", type=float, nargs=4, metavar=("XMIN", "YMIN", "XMAX", "YMAX"), required=True
    )
    klhk_download.add_argument("--output-dir", type=Path, required=True)
    klhk_download.add_argument("--page-size", type=int, default=1000)
    klhk_download.add_argument("--max-features", type=int, default=250_000)
    klhk_download.add_argument("--execute", action="store_true")

    klhk_metadata = sub.add_parser(
        "snapshot-klhk-metadata",
        help="Preserve official KLHK metadata and query-access evidence without substitution.",
    )
    klhk_metadata.add_argument("--year", type=int, required=True)
    klhk_metadata.add_argument("--output-dir", type=Path, required=True)
    klhk_metadata.add_argument("--execute", action="store_true")
    return result


def main() -> int:
    args = parser().parse_args()
    if args.command == "registry":
        value = source_registry()
    elif not args.execute:
        value = {
            "status": "PLAN_ONLY_NOT_EXECUTED",
            "command": args.command,
            "source": getattr(args, "source", None),
            "year": getattr(args, "year", None),
            "province": getattr(args, "province", None),
        }
    elif args.command == "discover":
        if args.source == "onemap-boundary":
            value = OneMapBoundaryConnector().discover()
        elif args.source == "onemap-rtrw":
            value = OneMapRtrwConnector().discover()
        else:
            if args.year is None:
                raise SystemExit("--year is required for KLHK discovery")
            value = KlhkAnnualLandCoverConnector().discover_year_safe(args.year)
    elif args.command == "download-onemap":
        connector = OneMapBoundaryConnector() if args.source == "boundary" else OneMapRtrwConnector()
        value = connector.download_province(args.province, args.output_dir)
    elif args.command == "download-klhk":
        value = KlhkAnnualLandCoverConnector().download_by_envelope(
            year=args.year,
            layer_url=args.layer_url,
            class_field=args.class_field,
            envelope=tuple(args.envelope),
            output_dir=args.output_dir,
            page_size=args.page_size,
            max_features=args.max_features,
        )
    else:
        value = KlhkAnnualLandCoverConnector().snapshot_year_metadata(
            args.year, args.output_dir
        )
    print(json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except OfficialSpatialConnectorError as exc:
        print(json.dumps({"status": "BLOCKED", "reason_code": str(exc)}, ensure_ascii=False), file=sys.stderr)
        raise SystemExit(2)
