"""Deterministic, fail-closed planning for a bounded SCL full-tile batch."""

from __future__ import annotations

import json
from pathlib import Path
import re
from typing import Any, Mapping

from app.ml.province_year_coverage import PinnedFile, sha256_file


PLAN_SCHEMA = "province-year-scl-full-tile-batch-plan/1.0"
SOURCE_PIN_SCHEMA = "province-year-scl-full-tile-source-pin/1.0"
MOSAIC_SCHEMA = "province-year-scl-mosaic-manifest/1.0"
HISTORY_SCHEMA = "province-year-scl-full-tile-batch-summary/1.0"
MAX_FULL_TILES = 6
RESERVATION_BYTES_PER_TILE = 64 * 1024 * 1024
MAX_BATCH_RESERVATION_BYTES = MAX_FULL_TILES * RESERVATION_BYTES_PER_TILE
_SHA256 = re.compile(r"^[0-9a-f]{64}$")
_MGRS_TILE = re.compile(r"(?:^|_)T(?P<tile>\d{2}[A-Z]{3})(?:_|$)")


class FullTileBatchPlanningError(RuntimeError):
    """Raised when pinned evidence cannot safely produce a batch plan."""


def _inside(workspace: Path, path: Path, label: str) -> Path:
    resolved = Path(path).resolve()
    try:
        resolved.relative_to(workspace)
    except ValueError as exc:
        raise FullTileBatchPlanningError(f"{label}_OUTSIDE_WORKSPACE") from exc
    return resolved


def _load_pinned_json(workspace: Path, ref: PinnedFile, label: str) -> tuple[Path, dict[str, Any]]:
    expected = str(ref.sha256).lower()
    if not _SHA256.fullmatch(expected):
        raise FullTileBatchPlanningError(f"{label}_SHA256_INVALID")
    path = _inside(workspace, Path(ref.path), label)
    if not path.is_file() or sha256_file(path) != expected:
        raise FullTileBatchPlanningError(f"{label}_PIN_MISMATCH")
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise FullTileBatchPlanningError(f"{label}_JSON_INVALID") from exc
    if not isinstance(value, dict):
        raise FullTileBatchPlanningError(f"{label}_OBJECT_REQUIRED")
    return path, value


def _write_json_exclusive(path: Path, value: Mapping[str, Any]) -> None:
    payload = json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    with path.open("x", encoding="utf-8", newline="\n") as handle:
        handle.write(payload)


def _mgrs_tile(scene_id: str) -> str | None:
    match = _MGRS_TILE.search(scene_id)
    return match.group("tile") if match else None


def _number(value: Any, default: float = 1000.0) -> float:
    if isinstance(value, bool):
        return default
    try:
        return float(value)
    except (TypeError, ValueError):
        return default


def _source_choice(
    workspace: Path,
    asset: Mapping[str, Any],
    *,
    completed_scene_ids: set[str],
    completed_cell_tiles: set[tuple[str, int, str]],
) -> tuple[dict[str, Any] | None, str | None]:
    try:
        province_id = str(asset["province_id"])
        year = int(asset["year"])
        scene_id = str(asset["stac_item_id"])
        declared_asset_sha = str(asset["sha256"]).lower()
        if not _SHA256.fullmatch(declared_asset_sha):
            return None, "SOURCE_ASSET_SHA256_INVALID"
        raw_path = _inside(workspace, Path(str(asset["path"])), "SOURCE_ASSET")
        stac_path = _inside(workspace, Path(str(asset["stac_item_path"])), "SOURCE_STAC")
    except (KeyError, TypeError, ValueError, FullTileBatchPlanningError):
        return None, "SOURCE_ASSET_FIELDS_INVALID"
    if not raw_path.is_file() or sha256_file(raw_path) != declared_asset_sha:
        return None, "SOURCE_ASSET_PIN_MISMATCH"
    if not stac_path.is_file():
        return None, "SOURCE_STAC_MISSING"
    try:
        stac = json.loads(stac_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None, "SOURCE_STAC_JSON_INVALID"
    if not isinstance(stac, dict) or stac.get("id") != scene_id:
        return None, "SOURCE_STAC_SCENE_MISMATCH"
    scl = (stac.get("assets") or {}).get("SCL")
    if not isinstance(scl, dict) or not isinstance(scl.get("href"), str) or not scl["href"].startswith("https://"):
        return None, "SOURCE_STAC_HTTPS_SCL_MISSING"
    tile = _mgrs_tile(scene_id)
    if tile is None:
        return None, "SOURCE_SCENE_MGRS_TILE_MISSING"
    if scene_id in completed_scene_ids or (province_id, year, tile) in completed_cell_tiles:
        return None, "ALREADY_EXPANDED_FULL_TILE_SCENE_OR_CELL_TILE"
    properties = stac.get("properties") if isinstance(stac.get("properties"), dict) else {}
    return {
        "province_id": province_id,
        "year": year,
        "scene_id": scene_id,
        "mgrs_tile": tile,
        "cloud_cover": _number(properties.get("eo:cloud_cover")),
        "datetime": properties.get("datetime"),
        "collection": stac.get("collection"),
        "source_asset_path": raw_path.as_posix(),
        "source_asset_sha256": declared_asset_sha,
        "source_asset_bytes": raw_path.stat().st_size,
        "stac_item_path": stac_path.as_posix(),
        "stac_item_sha256": sha256_file(stac_path),
        "scl_source_url": scl["href"].split("?", 1)[0],
    }, None


def plan_full_tile_batch(
    *,
    workspace: Path,
    mosaic: PinnedFile,
    full_tile_history: PinnedFile,
    output_dir: Path,
    max_full_tiles: int = MAX_FULL_TILES,
) -> dict[str, Any]:
    """Write source pins and a non-executing plan for at most six full tiles."""
    workspace = Path(workspace).resolve()
    if max_full_tiles != MAX_FULL_TILES:
        raise FullTileBatchPlanningError("MAX_FULL_TILES_MUST_EQUAL_SIX")
    mosaic_path, mosaic_doc = _load_pinned_json(workspace, mosaic, "MOSAIC")
    history_path, history_doc = _load_pinned_json(workspace, full_tile_history, "FULL_TILE_HISTORY")
    if mosaic_doc.get("schema_version") != MOSAIC_SCHEMA:
        raise FullTileBatchPlanningError("MOSAIC_SCHEMA_MISMATCH")
    if history_doc.get("schema_version") != HISTORY_SCHEMA:
        raise FullTileBatchPlanningError("FULL_TILE_HISTORY_SCHEMA_MISMATCH")
    cells = mosaic_doc.get("cells")
    assets = mosaic_doc.get("source_assets")
    if not isinstance(cells, list) or len(cells) != 36 or not isinstance(assets, list):
        raise FullTileBatchPlanningError("MOSAIC_36_CELL_AND_SOURCE_ASSETS_REQUIRED")
    boundary = mosaic_doc.get("boundary")
    if not isinstance(boundary, dict) or not isinstance(boundary.get("path"), str):
        raise FullTileBatchPlanningError("MOSAIC_BOUNDARY_PIN_REQUIRED")
    boundary_path = _inside(workspace, Path(boundary["path"]), "BOUNDARY")
    boundary_sha = str(boundary.get("sha256", "")).lower()
    if not _SHA256.fullmatch(boundary_sha) or not boundary_path.is_file() or sha256_file(boundary_path) != boundary_sha:
        raise FullTileBatchPlanningError("MOSAIC_BOUNDARY_PIN_MISMATCH")

    completed_scene_ids: set[str] = set()
    completed_cell_tiles: set[tuple[str, int, str]] = set()
    history_items = history_doc.get("items")
    if not isinstance(history_items, list):
        raise FullTileBatchPlanningError("FULL_TILE_HISTORY_ITEMS_REQUIRED")
    for item in history_items:
        if not isinstance(item, dict):
            raise FullTileBatchPlanningError("FULL_TILE_HISTORY_ITEM_INVALID")
        scene_id = str(item.get("scene_id", ""))
        tile = _mgrs_tile(scene_id)
        if not scene_id or tile is None:
            raise FullTileBatchPlanningError("FULL_TILE_HISTORY_SCENE_INVALID")
        completed_scene_ids.add(scene_id)
        completed_cell_tiles.add((str(item.get("province_id")), int(item.get("year")), tile))

    gap_by_cell: dict[tuple[str, int], dict[str, int]] = {}
    for cell in cells:
        if not isinstance(cell, dict):
            raise FullTileBatchPlanningError("MOSAIC_CELL_INVALID")
        try:
            key = (str(cell["province_id"]), int(cell["year"]))
            causes = cell["cause_pixels"]
            gap = int(cell["gap_pixels"])
            outside = int(causes["OUTSIDE_FOOTPRINT"])
        except (KeyError, TypeError, ValueError):
            raise FullTileBatchPlanningError("MOSAIC_CELL_GAP_INVALID") from None
        if key in gap_by_cell:
            raise FullTileBatchPlanningError("MOSAIC_DUPLICATE_CELL")
        gap_by_cell[key] = {"gap_pixels": gap, "outside_footprint_pixels": outside}

    choices_by_cell: dict[tuple[str, int], list[dict[str, Any]]] = {}
    audit_rejections: dict[str, int] = {}
    for asset in assets:
        if not isinstance(asset, dict):
            audit_rejections["SOURCE_ASSET_ROW_INVALID"] = audit_rejections.get("SOURCE_ASSET_ROW_INVALID", 0) + 1
            continue
        choice, reason = _source_choice(
            workspace,
            asset,
            completed_scene_ids=completed_scene_ids,
            completed_cell_tiles=completed_cell_tiles,
        )
        if choice is None:
            audit_rejections[reason or "SOURCE_REJECTED"] = audit_rejections.get(reason or "SOURCE_REJECTED", 0) + 1
            continue
        key = (choice["province_id"], choice["year"])
        if key not in gap_by_cell or gap_by_cell[key]["outside_footprint_pixels"] <= 0:
            audit_rejections["CELL_HAS_NO_OUTSIDE_FOOTPRINT_GAP"] = audit_rejections.get(
                "CELL_HAS_NO_OUTSIDE_FOOTPRINT_GAP", 0
            ) + 1
            continue
        choices_by_cell.setdefault(key, []).append(choice)

    best_by_cell: dict[tuple[str, int], dict[str, Any]] = {}
    for key, choices in choices_by_cell.items():
        best_by_cell[key] = sorted(
            choices,
            key=lambda row: (row["cloud_cover"], row["scene_id"], row["source_asset_path"]),
        )[0]

    by_province: dict[str, list[dict[str, Any]]] = {}
    for key, choice in best_by_cell.items():
        rank = {**choice, **gap_by_cell[key]}
        by_province.setdefault(key[0], []).append(rank)
    for province_rows in by_province.values():
        province_rows.sort(
            key=lambda row: (-row["gap_pixels"], -row["outside_footprint_pixels"], row["year"], row["scene_id"])
        )

    province_order = sorted(
        by_province,
        key=lambda province: (
            province == "east_java",
            -by_province[province][0]["gap_pixels"],
            province,
        ),
    )
    selected: list[dict[str, Any]] = []
    selected_keys: set[tuple[str, int]] = set()
    per_province: dict[str, int] = {}
    first_pass = [province for province in province_order if province != "east_java"]
    if not first_pass:
        first_pass = province_order
    for province in first_pass:
        row = by_province[province][0]
        selected.append(row)
        selected_keys.add((province, row["year"]))
        per_province[province] = 1
        if len(selected) == max_full_tiles:
            break
    remaining = [
        row
        for province_rows in by_province.values()
        for row in province_rows
        if (row["province_id"], row["year"]) not in selected_keys
    ]
    remaining.sort(
        key=lambda row: (
            row["province_id"] == "east_java",
            -row["gap_pixels"],
            -row["outside_footprint_pixels"],
            row["province_id"],
            row["year"],
            row["scene_id"],
        )
    )
    for row in remaining:
        province = row["province_id"]
        if len(selected) >= max_full_tiles:
            break
        if per_province.get(province, 0) >= 2:
            continue
        selected.append(row)
        selected_keys.add((province, row["year"]))
        per_province[province] = per_province.get(province, 0) + 1

    output_dir = _inside(workspace, output_dir, "OUTPUT_DIR")
    output_dir.mkdir(parents=True, exist_ok=True)
    if any(output_dir.iterdir()):
        raise FullTileBatchPlanningError("OUTPUT_DIR_NOT_EMPTY")

    candidate_records: list[dict[str, Any]] = []
    for index, row in enumerate(selected, start=1):
        source_report = {
            "schema_version": SOURCE_PIN_SCHEMA,
            "status": "PINNED_LOCAL_SOURCE_EVIDENCE",
            "candidate_index": index,
            "province_id": row["province_id"],
            "year": row["year"],
            "gap_pixels": row["gap_pixels"],
            "outside_footprint_pixels": row["outside_footprint_pixels"],
            "scene_id": row["scene_id"],
            "mgrs_tile": row["mgrs_tile"],
            "cloud_cover": row["cloud_cover"],
            "datetime": row["datetime"],
            "collection": row["collection"],
            "source_asset": {
                "path": row["source_asset_path"],
                "sha256": row["source_asset_sha256"],
                "bytes": row["source_asset_bytes"],
            },
            "stac_item": {
                "path": row["stac_item_path"],
                "sha256": row["stac_item_sha256"],
                "https_scl_url_without_query": row["scl_source_url"],
            },
            "mosaic_manifest_sha256": mosaic.sha256.lower(),
            "execution_authorized": False,
            "training_authorized": False,
            "deployment_authorized": False,
        }
        report_path = output_dir / f"candidate-{index:02d}-source-pin.json"
        _write_json_exclusive(report_path, source_report)
        candidate_records.append(
            {
                "candidate_index": index,
                "province_id": row["province_id"],
                "year": row["year"],
                "gap_pixels": row["gap_pixels"],
                "outside_footprint_pixels": row["outside_footprint_pixels"],
                "scene_id": row["scene_id"],
                "mgrs_tile": row["mgrs_tile"],
                "cloud_cover": row["cloud_cover"],
                "source_report_path": report_path.as_posix(),
                "source_report_sha256": sha256_file(report_path),
                "reservation_bytes": RESERVATION_BYTES_PER_TILE,
            }
        )

    non_east_scope = {province for province in by_province if province != "east_java"}
    selected_non_east = {row["province_id"] for row in selected if row["province_id"] != "east_java"}
    blockers: list[str] = []
    if len(candidate_records) != max_full_tiles:
        blockers.append("SIX_PINNED_CANDIDATES_NOT_AVAILABLE")
    if selected_non_east != non_east_scope:
        blockers.append("ALL_ELIGIBLE_NON_EAST_JAVA_PROVINCES_NOT_REPRESENTED")
    status = "PREFLIGHT_READY" if not blockers else "PLANNED"
    plan = {
        "schema_version": PLAN_SCHEMA,
        "status": status,
        "selection_policy": {
            "max_full_tiles": MAX_FULL_TILES,
            "max_tiles_per_province": 2,
            "prefer_non_east_java": True,
            "first_pass_one_cell_per_province": True,
            "cell_rank": "GAP_DESC_OUTSIDE_FOOTPRINT_DESC_YEAR_ASC",
            "scene_rank": "CLOUD_COVER_ASC_SCENE_ID_ASC_PATH_ASC",
            "exclude_completed_scene_or_same_province_year_mgrs_tile": True,
        },
        "budget_policy": {
            "reservation_bytes_per_tile": RESERVATION_BYTES_PER_TILE,
            "maximum_batch_reservation_bytes": MAX_BATCH_RESERVATION_BYTES,
            "stop_on_first_failure": True,
            "stop_on_http_429": True,
        },
        "pins": {
            "mosaic_manifest": {"path": mosaic_path.as_posix(), "sha256": mosaic.sha256.lower()},
            "full_tile_history": {"path": history_path.as_posix(), "sha256": full_tile_history.sha256.lower()},
            "boundary": {"path": boundary_path.as_posix(), "sha256": boundary_sha},
        },
        "candidates": candidate_records,
        "candidate_count": len(candidate_records),
        "represented_provinces": sorted({row["province_id"] for row in selected}),
        "source_audit": {
            "manifest_source_asset_count": len(assets),
            "eligible_cell_count": len(best_by_cell),
            "rejections_by_reason": dict(sorted(audit_rejections.items())),
        },
        "blockers": blockers,
        "execution": {
            "remote_downloads": 0,
            "ledger_writes": 0,
            "collector_runs": 0,
            "training_runs": 0,
            "deployment_runs": 0,
        },
        "approvals": {
            "batch_execution": False,
            "automatic_training": False,
            "automatic_deployment": False,
        },
        "limitations": [
            "PREFLIGHT_READY_MEANS_SOURCE_PINS_COMPLETE_NOT_EXECUTION_APPROVED",
            "BOUNDARY_REMAINS_PROVISIONAL_UNTIL_COMPETENT_AUTHORITY_APPROVAL",
            "SCL_FULL_TILE_IS_NOT_MULTISPECTRAL_TRAINING_DATA",
        ],
    }
    _write_json_exclusive(output_dir / "batch-plan.json", plan)
    return plan

