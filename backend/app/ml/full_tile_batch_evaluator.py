"""Fail-closed QA and finalization for a bounded Sentinel-2 SCL full-tile batch.

This module deliberately does not collect data, mutate the collection ledger, train a
model, or deploy one.  It verifies pinned acquisition reports first, rebuilds the
36-cell inventory once after the complete batch, runs the existing independent raster
validator, and derives an advisory next-batch size from measured bytes and gain.
"""
from __future__ import annotations

from datetime import datetime, timezone
import json
import math
from pathlib import Path
from typing import Any, Callable, Iterable, Sequence

from app.ml.province_year_coverage import PinnedFile, sha256_file
from app.ml.province_year_evidence_builder import (
    build_local_scl_mosaics,
    validate_local_scl_mosaic_manifest,
)


EVALUATION_SCHEMA = "province-year-scl-full-tile-batch-evaluation/1.0"
FULL_TILE_REPORT_SCHEMA = "province-year-scl-full-tile-pilot/1.0"
FULL_TILE_BATCH_REPORT_SCHEMA = "province-year-full-tile-batch/1.0"
MAX_BATCH_TILES = 6
RESERVATION_BYTES_PER_TILE = 64 * 1024 * 1024
ADVISORY_TARGET_PCT = 95.0
SCL_CLEAR = frozenset({4, 5, 6, 7, 11})
SCL_CLOUD = frozenset({8, 9, 10})
SCL_SHADOW = frozenset({2, 3})
SCL_NODATA = frozenset({0, 1})
SCL_DOMAIN = SCL_CLEAR | SCL_CLOUD | SCL_SHADOW | SCL_NODATA


class FullTileBatchEvaluationError(RuntimeError):
    """Raised when a batch cannot be accepted as complete, pinned SCL evidence."""


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _write_json(path: Path, document: dict[str, Any]) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(document, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )


def _load_pinned_json(ref: PinnedFile, label: str) -> dict[str, Any]:
    path = Path(ref.path).resolve()
    if not path.is_file() or sha256_file(path) != ref.sha256:
        raise FullTileBatchEvaluationError(f"{label}_PIN_MISMATCH")
    try:
        document = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise FullTileBatchEvaluationError(f"{label}_JSON_INVALID") from exc
    if not isinstance(document, dict):
        raise FullTileBatchEvaluationError(f"{label}_OBJECT_REQUIRED")
    return document


def _strict_int(value: Any, label: str, *, minimum: int = 0) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < minimum:
        raise FullTileBatchEvaluationError(f"{label}_INVALID")
    return value


def _quality_from_histogram(histogram: dict[str, Any]) -> dict[str, int]:
    parsed: dict[int, int] = {}
    for raw_class, raw_count in histogram.items():
        try:
            scl_class = int(raw_class)
        except (TypeError, ValueError) as exc:
            raise FullTileBatchEvaluationError("SCL_HISTOGRAM_CLASS_INVALID") from exc
        if str(scl_class) != str(raw_class) or scl_class not in SCL_DOMAIN:
            raise FullTileBatchEvaluationError("SCL_HISTOGRAM_CLASS_INVALID")
        if scl_class in parsed:
            raise FullTileBatchEvaluationError("SCL_HISTOGRAM_CLASS_DUPLICATE")
        parsed[scl_class] = _strict_int(raw_count, "SCL_HISTOGRAM_COUNT")

    def total(classes: Iterable[int]) -> int:
        return sum(parsed.get(scl_class, 0) for scl_class in classes)

    return {
        "clear_pixels": total(SCL_CLEAR),
        "cloud_pixels": total(SCL_CLOUD),
        "shadow_pixels": total(SCL_SHADOW),
        "nodata_pixels": total(SCL_NODATA),
        "pixel_count": sum(parsed.values()),
    }


def validate_completed_reports(report_refs: Sequence[PinnedFile]) -> list[dict[str, Any]]:
    """Validate 1..6 completed full-tile reports without touching their assets."""
    if not 1 <= len(report_refs) <= MAX_BATCH_TILES:
        raise FullTileBatchEvaluationError("FULL_TILE_REPORT_COUNT_OUT_OF_POLICY")
    verified: list[dict[str, Any]] = []
    cells: set[tuple[str, int]] = set()
    scenes: set[str] = set()
    asset_paths: set[str] = set()
    for index, report_ref in enumerate(report_refs, 1):
        document = _load_pinned_json(report_ref, f"FULL_TILE_REPORT_{index}")
        if document.get("schema_version") not in {FULL_TILE_REPORT_SCHEMA, FULL_TILE_BATCH_REPORT_SCHEMA}:
            raise FullTileBatchEvaluationError("FULL_TILE_REPORT_SCHEMA_MISMATCH")
        if document.get("status") != "COLLECTED_AND_SCL_QA_COMPLETED":
            raise FullTileBatchEvaluationError("FULL_TILE_REPORT_NOT_COMPLETED")
        config = document.get("config")
        asset = document.get("accepted_asset")
        execution = document.get("execution")
        budget = document.get("budget")
        if not all(isinstance(value, dict) for value in (config, asset, execution, budget)):
            raise FullTileBatchEvaluationError("FULL_TILE_REPORT_CONTENT_INVALID")
        assert isinstance(config, dict) and isinstance(asset, dict)
        assert isinstance(execution, dict) and isinstance(budget, dict)
        if (
            execution.get("collector_invoked") is not True
            or execution.get("remote_sentinel_downloads") != 1
            or execution.get("ledger_reserved") is not True
            or execution.get("ledger_settled") is not True
            or execution.get("training_runs") != 0
            or execution.get("deployment_runs") != 0
        ):
            raise FullTileBatchEvaluationError("FULL_TILE_EXECUTION_CONTRACT_MISMATCH")
        province = config.get("province_id")
        year = config.get("year")
        scene = asset.get("scene_id")
        if not isinstance(province, str) or not province or isinstance(year, bool) or not isinstance(year, int):
            raise FullTileBatchEvaluationError("FULL_TILE_CELL_INVALID")
        if not isinstance(scene, str) or not scene or config.get("scene_id") != scene:
            raise FullTileBatchEvaluationError("FULL_TILE_SCENE_INVALID")
        cell = (province, year)
        if cell in cells:
            raise FullTileBatchEvaluationError("FULL_TILE_CELL_DUPLICATE")
        if scene in scenes:
            raise FullTileBatchEvaluationError("FULL_TILE_SCENE_DUPLICATE")
        cells.add(cell)
        scenes.add(scene)

        asset_path = str(asset.get("path", ""))
        if not asset_path or asset_path in asset_paths:
            raise FullTileBatchEvaluationError("FULL_TILE_ASSET_PATH_DUPLICATE_OR_MISSING")
        asset_paths.add(asset_path)
        if asset.get("collection") != "sentinel-2-l2a":
            raise FullTileBatchEvaluationError("FULL_TILE_COLLECTION_MISMATCH")
        shape = asset.get("shape")
        resolution = asset.get("resolution")
        transfer = asset.get("transfer")
        quality = asset.get("quality")
        if (
            not isinstance(shape, list) or len(shape) != 2
            or any(isinstance(side, bool) or not isinstance(side, int) or not 1 <= side <= 8192 for side in shape)
            or resolution != [20.0, 20.0]
            or not isinstance(transfer, dict)
            or not isinstance(quality, dict)
        ):
            raise FullTileBatchEvaluationError("FULL_TILE_RASTER_CONTRACT_MISMATCH")
        if transfer.get("full_tile") is not True or transfer.get("transfer_measurement_known") is not True:
            raise FullTileBatchEvaluationError("FULL_TILE_TRANSFER_NOT_MEASURED")
        range_bytes = _strict_int(transfer.get("http_body_bytes"), "FULL_TILE_RANGE_BYTES", minimum=1)
        max_range_bytes = _strict_int(transfer.get("max_http_body_bytes"), "FULL_TILE_MAX_RANGE_BYTES", minimum=1)
        if range_bytes > max_range_bytes:
            raise FullTileBatchEvaluationError("FULL_TILE_RANGE_BUDGET_EXCEEDED")
        if budget.get("measured_scl_range_body_bytes") != range_bytes:
            raise FullTileBatchEvaluationError("FULL_TILE_RANGE_ACCOUNTING_MISMATCH")
        charge = _strict_int(budget.get("ledger_charge_bytes"), "FULL_TILE_LEDGER_CHARGE", minimum=1)
        if charge < range_bytes or charge > _strict_int(budget.get("reservation_bytes"), "FULL_TILE_RESERVATION", minimum=1):
            raise FullTileBatchEvaluationError("FULL_TILE_LEDGER_CHARGE_OUT_OF_RANGE")

        histogram = quality.get("histogram")
        if not isinstance(histogram, dict):
            raise FullTileBatchEvaluationError("SCL_HISTOGRAM_REQUIRED")
        measured = _quality_from_histogram(histogram)
        expected_pixels = shape[0] * shape[1]
        if measured["pixel_count"] != expected_pixels:
            raise FullTileBatchEvaluationError("SCL_PIXEL_COUNT_SHAPE_MISMATCH")
        for key, measured_value in measured.items():
            if quality.get(key) != measured_value:
                raise FullTileBatchEvaluationError(f"SCL_{key.upper()}_MISMATCH")
        if quality.get("unclassified_pixels") != 0:
            raise FullTileBatchEvaluationError("SCL_UNCLASSIFIED_PIXELS_PRESENT")
        fraction = round(measured["clear_pixels"] / measured["pixel_count"], 6)
        if quality.get("clear_fraction") != fraction:
            raise FullTileBatchEvaluationError("SCL_CLEAR_FRACTION_MISMATCH")
        expected_status = "OBSERVATION_ELIGIBLE" if fraction >= 0.5 else "CAUSE_EVIDENCE_ONLY"
        if quality.get("quality_status") != expected_status:
            raise FullTileBatchEvaluationError("SCL_QUALITY_STATUS_MISMATCH")
        verified.append({
            "province_id": province,
            "year": year,
            "scene_id": scene,
            "report_path": str(Path(report_ref.path).resolve()),
            "report_sha256": report_ref.sha256,
            "range_body_bytes": range_bytes,
            "ledger_charge_bytes": charge,
            "quality_status": expected_status,
            "clear_fraction": fraction,
            **measured,
            "nodata_counted_as_cloud": False,
        })
    return verified


def _manifest_totals(document: dict[str, Any], label: str) -> dict[str, int]:
    cells = document.get("cells")
    if not isinstance(cells, list) or len(cells) != 36:
        raise FullTileBatchEvaluationError(f"{label}_EXACT_36_CELLS_REQUIRED")
    totals = {
        "boundary_pixels": 0,
        "observed_pixels": 0,
        "gap_pixels": 0,
        "CLOUD": 0,
        "SHADOW": 0,
        "NODATA": 0,
        "OUTSIDE_FOOTPRINT": 0,
    }
    for row in cells:
        if not isinstance(row, dict) or not isinstance(row.get("cause_pixels"), dict):
            raise FullTileBatchEvaluationError(f"{label}_CELL_CONTENT_INVALID")
        totals["boundary_pixels"] += _strict_int(row.get("boundary_pixels"), f"{label}_BOUNDARY")
        totals["observed_pixels"] += _strict_int(row.get("observed_pixels"), f"{label}_OBSERVED")
        totals["gap_pixels"] += _strict_int(row.get("gap_pixels"), f"{label}_GAP")
        for cause in ("CLOUD", "SHADOW", "NODATA", "OUTSIDE_FOOTPRINT"):
            totals[cause] += _strict_int(row["cause_pixels"].get(cause), f"{label}_{cause}")
    if totals["observed_pixels"] + totals["gap_pixels"] != totals["boundary_pixels"]:
        raise FullTileBatchEvaluationError(f"{label}_OBSERVED_GAP_ACCOUNTING_MISMATCH")
    if sum(totals[cause] for cause in ("CLOUD", "SHADOW", "NODATA", "OUTSIDE_FOOTPRINT")) != totals["gap_pixels"]:
        raise FullTileBatchEvaluationError(f"{label}_CAUSE_ACCOUNTING_MISMATCH")
    return totals


def _next_scale(
    *, completed_tiles: int, distinct_provinces: int, observed_gain: int,
    range_body_bytes: int, final_observed: int, boundary_pixels: int,
    advisory_target_pct: float,
) -> dict[str, Any]:
    if not 0.0 < advisory_target_pct <= 100.0:
        raise FullTileBatchEvaluationError("ADVISORY_TARGET_PCT_INVALID")
    final_pct = final_observed * 100.0 / boundary_pixels
    target_pixels = math.ceil(boundary_pixels * advisory_target_pct / 100.0)
    remaining_to_target = max(0, target_pixels - final_observed)
    gain_per_tile = observed_gain / completed_tiles
    if remaining_to_target == 0:
        recommended, estimated = 0, 0
        status = "ADVISORY_TARGET_MET_NO_COLLECTION_RECOMMENDED"
    elif observed_gain <= 0 or range_body_bytes <= 0:
        recommended, estimated = 0, None
        status = "BLOCKED_NO_MEASURED_POSITIVE_GAIN"
    else:
        estimated = math.ceil(remaining_to_target / gain_per_tile)
        diversity_cap = MAX_BATCH_TILES if distinct_provinces >= 2 else 3
        recommended = min(MAX_BATCH_TILES, diversity_cap, estimated)
        status = (
            "PLANNED_MAX_6_REQUIRES_PINNED_CANDIDATES_AND_PREFLIGHT"
            if recommended else "ADVISORY_TARGET_MET_NO_COLLECTION_RECOMMENDED"
        )
    return {
        "status": status,
        "recommended_max_full_tiles": recommended,
        "reservation_upper_bound_bytes": recommended * RESERVATION_BYTES_PER_TILE,
        "measured_observed_gain_pixels": observed_gain,
        "measured_range_body_bytes": range_body_bytes,
        "measured_gain_pixels_per_range_byte": (
            round(observed_gain / range_body_bytes, 12) if observed_gain > 0 and range_body_bytes > 0 else None
        ),
        "measured_mean_gain_pixels_per_tile": round(gain_per_tile, 6),
        "estimated_tiles_to_advisory_target": estimated,
        "final_observed_pct": round(final_pct, 6),
        "advisory_target_pct": advisory_target_pct,
        "official_acceptance_target": False,
        "target_note": "운영 권고 목표이며 발주처·BIG 또는 관할기관 승인 인수기준이 아니다.",
        "automatic_training_authorized": False,
        "automatic_promotion_authorized": False,
        "automatic_deployment_authorized": False,
    }


def evaluate_completed_full_tile_batch(
    *,
    starting_manifest: PinnedFile,
    final_manifest: PinnedFile,
    report_refs: Sequence[PinnedFile],
    output_path: Path | None = None,
    advisory_target_pct: float = ADVISORY_TARGET_PCT,
    validator: Callable[..., dict[str, Any]] = validate_local_scl_mosaic_manifest,
) -> dict[str, Any]:
    """Validate a complete batch, its final mosaic, and recommend the next bound."""
    reports = validate_completed_reports(report_refs)
    start_document = _load_pinned_json(starting_manifest, "STARTING_MOSAIC")
    final_document = _load_pinned_json(final_manifest, "FINAL_MOSAIC")
    start = _manifest_totals(start_document, "STARTING_MOSAIC")
    final = _manifest_totals(final_document, "FINAL_MOSAIC")
    if final["boundary_pixels"] != start["boundary_pixels"]:
        raise FullTileBatchEvaluationError("MOSAIC_BOUNDARY_DENOMINATOR_CHANGED")
    observed_gain = final["observed_pixels"] - start["observed_pixels"]
    if observed_gain < 0 or final["gap_pixels"] > start["gap_pixels"]:
        raise FullTileBatchEvaluationError("MOSAIC_OBSERVED_REGRESSION")
    execution = final_document.get("execution")
    if not isinstance(execution, dict) or (
        execution.get("collector_invoked") is not True
        or execution.get("ledger_written") is not True
        or execution.get("remote_sentinel_downloads") != len(reports)
    ):
        raise FullTileBatchEvaluationError("FINAL_MOSAIC_EXECUTION_COUNT_MISMATCH")
    start_assets = start_document.get("source_assets")
    final_assets = final_document.get("source_assets")
    if not isinstance(start_assets, list) or not isinstance(final_assets, list):
        raise FullTileBatchEvaluationError("MOSAIC_SOURCE_ASSETS_REQUIRED")
    if len(final_assets) - len(start_assets) != len(reports):
        raise FullTileBatchEvaluationError("MOSAIC_SOURCE_ASSET_DELTA_MISMATCH")
    validation = validator(Path(final_manifest.path).resolve(), allow_execution=True)
    expected_validation = {
        "cell_count": 36,
        "source_asset_count": len(final_assets),
        "unique_source_asset_count": len(final_assets),
        "total_boundary_pixels": final["boundary_pixels"],
        "total_observed_pixels": final["observed_pixels"],
        "total_gap_pixels": final["gap_pixels"],
        "cause_pixels": {cause: final[cause] for cause in ("CLOUD", "SHADOW", "NODATA", "OUTSIDE_FOOTPRINT")},
    }
    if any(validation.get(key) != value for key, value in expected_validation.items()):
        raise FullTileBatchEvaluationError("INDEPENDENT_VALIDATOR_RESULT_MISMATCH")
    checks = validation.get("checks")
    required_checks = {
        "all_pins_match", "all_same_grid_per_cell", "all_epsg_6933", "all_nodata_unset",
        "all_value_domains_valid", "all_outside_boundary_zero", "all_gap_pixels_classified",
    }
    if not isinstance(checks, dict) or not all(checks.get(key) is True for key in required_checks):
        raise FullTileBatchEvaluationError("INDEPENDENT_VALIDATOR_CHECK_FAILED")

    range_bytes = sum(report["range_body_bytes"] for report in reports)
    provinces = {report["province_id"] for report in reports}
    result = {
        "schema_version": EVALUATION_SCHEMA,
        "status": "BATCH_QA_AND_FINAL_MOSAIC_VERIFIED_MORE_GAPS_REMAIN",
        "evaluated_at": _utc_now(),
        "batch": {
            "completed_tiles": len(reports),
            "distinct_provinces": len(provinces),
            "reports": reports,
            "total_range_body_bytes": range_bytes,
            "total_ledger_charge_bytes": sum(report["ledger_charge_bytes"] for report in reports),
        },
        "scl_quality_contract": {
            "clear_classes": sorted(SCL_CLEAR),
            "cloud_classes": sorted(SCL_CLOUD),
            "shadow_classes": sorted(SCL_SHADOW),
            "nodata_classes": sorted(SCL_NODATA),
            "nodata_counted_as_cloud": False,
        },
        "mosaic": {
            "starting_manifest_sha256": starting_manifest.sha256,
            "final_manifest_sha256": final_manifest.sha256,
            "rebuild_policy": "ONE_REBUILD_AFTER_ALL_REPORTS_COMPLETED",
            "cell_count": 36,
            "raster_count": 72,
            "boundary_pixels": final["boundary_pixels"],
            "observed_before": start["observed_pixels"],
            "observed_after": final["observed_pixels"],
            "observed_gain_pixels": observed_gain,
            "gap_after": final["gap_pixels"],
            "cause_pixels": expected_validation["cause_pixels"],
            "independent_validation": validation,
        },
        "next_scale_decision": _next_scale(
            completed_tiles=len(reports),
            distinct_provinces=len(provinces),
            observed_gain=observed_gain,
            range_body_bytes=range_bytes,
            final_observed=final["observed_pixels"],
            boundary_pixels=final["boundary_pixels"],
            advisory_target_pct=advisory_target_pct,
        ),
        "gates": {
            "boundary": "PROVISIONAL_BIG_BASELINE_BOUNDARY_APPROVAL_PENDING",
            "full_collection_completeness": "BLOCKED_MORE_GAPS_REMAIN",
            "training": "BLOCKED_REQUIRES_HUMAN_APPROVAL",
            "promotion": "BLOCKED_REQUIRES_HUMAN_APPROVAL",
            "deployment": "BLOCKED_REQUIRES_HUMAN_APPROVAL",
        },
    }
    if result["next_scale_decision"]["recommended_max_full_tiles"] == 0 and final["gap_pixels"] == 0:
        result["status"] = "BATCH_QA_AND_FINAL_MOSAIC_VERIFIED_NO_GAPS"
        result["gates"]["full_collection_completeness"] = "LOCAL_INVENTORY_COMPLETE_BOUNDARY_APPROVAL_PENDING"
    if output_path is not None:
        _write_json(Path(output_path), result)
    return result


def rebuild_once_and_evaluate_full_tile_batch(
    *,
    boundary_path: Path,
    source_root: Path,
    output_dir: Path,
    starting_manifest: PinnedFile,
    report_refs: Sequence[PinnedFile],
    evaluation_output_path: Path | None = None,
    advisory_target_pct: float = ADVISORY_TARGET_PCT,
    builder: Callable[..., Path] = build_local_scl_mosaics,
    validator: Callable[..., dict[str, Any]] = validate_local_scl_mosaic_manifest,
) -> dict[str, Any]:
    """Require all reports first, then create exactly one final mosaic and evaluate it."""
    verified = validate_completed_reports(report_refs)
    output_dir = Path(output_dir).resolve()
    if output_dir.exists() and any(output_dir.iterdir()):
        raise FullTileBatchEvaluationError("FINAL_MOSAIC_OUTPUT_DIR_NOT_EMPTY")
    manifest_path = builder(
        Path(boundary_path).resolve(),
        Path(source_root).resolve(),
        output_dir,
        resolution_m=1000.0,
        execution_metadata={
            "collector_invoked": True,
            "remote_sentinel_downloads": len(verified),
            "ledger_written": True,
            "execution_lock_acquired": True,
        },
    )
    final_manifest = PinnedFile(path=Path(manifest_path).resolve(), sha256=sha256_file(Path(manifest_path)))
    return evaluate_completed_full_tile_batch(
        starting_manifest=starting_manifest,
        final_manifest=final_manifest,
        report_refs=report_refs,
        output_path=evaluation_output_path,
        advisory_target_pct=advisory_target_pct,
        validator=validator,
    )
