"""Fail-closed orchestration for a bounded Sentinel-2 SCL full-tile batch."""
from __future__ import annotations

from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import threading
from typing import Any, Callable, Mapping

import rasterio

from app.data import service
from app.data.budget import CollectionLedger
from app.ml.province_year_coverage import PinnedFile, sha256_file
from app.ml.province_year_full_tile_collector import (
    FULL_TILE_MAX_RANGE_BYTES,
    FULL_TILE_MAX_SIDE,
    FULL_TILE_METADATA_BUDGET_BYTES,
    FULL_TILE_RESERVATION_BYTES,
)
from app.ml.province_year_pilot_collector import (
    _execution_lock,
    _inside,
    _redact_signed_urls,
    _scl_quality,
    _write_json,
    inspect_preflight,
)


FULL_TILE_BATCH_DECISION_SCHEMA = "province-year-full-tile-batch-decision/1.0"
FULL_TILE_BATCH_REPORT_SCHEMA = "province-year-full-tile-batch/1.0"
FULL_TILE_BATCH_PLAN_SCHEMA = "province-year-scl-full-tile-batch-plan/1.0"
FULL_TILE_SOURCE_PIN_SCHEMA = "province-year-scl-full-tile-source-pin/1.0"
FULL_TILE_BATCH_MAX_ITEMS = 6
FULL_TILE_BATCH_MAX_RESERVATION_BYTES = 384 * 1024 * 1024


class FullTileBatchError(RuntimeError):
    """Raised when a full-tile batch cannot safely proceed."""


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _load_pinned_json(ref: PinnedFile, label: str) -> dict[str, Any]:
    path = Path(ref.path).resolve()
    if not path.is_file() or sha256_file(path) != ref.sha256:
        raise FullTileBatchError(f"{label}_PIN_MISMATCH")
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise FullTileBatchError(f"{label}_JSON_INVALID") from exc
    if not isinstance(value, dict):
        raise FullTileBatchError(f"{label}_OBJECT_REQUIRED")
    return value


def _pin_from_item(item: Mapping[str, Any], field: str) -> PinnedFile:
    value = item.get(field)
    if not isinstance(value, dict):
        raise FullTileBatchError(f"BATCH_ITEM_{field.upper()}_PIN_REQUIRED")
    path = value.get("path")
    digest = value.get("sha256")
    if not isinstance(path, str) or not path or not isinstance(digest, str) or not re.fullmatch(r"[0-9a-f]{64}", digest):
        raise FullTileBatchError(f"BATCH_ITEM_{field.upper()}_PIN_INVALID")
    return PinnedFile(Path(path), digest)


def authorize_pinned_full_tile_plan(
    *,
    workspace: Path,
    plan: PinnedFile,
    output_path: Path,
    batch_run_id: str = "unit368-fulltile-batch",
) -> dict[str, Any]:
    """Turn a pinned read-only plan into the separate operator decision artifact."""
    workspace = Path(workspace).resolve()
    document = _load_pinned_json(plan, "FULL_TILE_BATCH_PLAN")
    if document.get("schema_version") != FULL_TILE_BATCH_PLAN_SCHEMA:
        raise FullTileBatchError("FULL_TILE_BATCH_PLAN_SCHEMA_MISMATCH")
    if document.get("status") != "PREFLIGHT_READY" or document.get("blockers") != []:
        raise FullTileBatchError("FULL_TILE_BATCH_PLAN_NOT_READY")
    if not re.fullmatch(r"unit\d{3}-fulltile-batch(?:-retry\d+)?", batch_run_id):
        raise FullTileBatchError("FULL_TILE_BATCH_RUN_ID_INVALID")
    candidates = document.get("candidates")
    pins = document.get("pins")
    budget = document.get("budget_policy")
    selection = document.get("selection_policy")
    if not isinstance(candidates, list) or len(candidates) != FULL_TILE_BATCH_MAX_ITEMS:
        raise FullTileBatchError("FULL_TILE_BATCH_PLAN_EXACT_SIX_REQUIRED")
    if not isinstance(pins, dict) or not isinstance(budget, dict) or not isinstance(selection, dict):
        raise FullTileBatchError("FULL_TILE_BATCH_PLAN_CONTRACT_INCOMPLETE")
    if (
        selection.get("max_full_tiles") != FULL_TILE_BATCH_MAX_ITEMS
        or budget.get("reservation_bytes_per_tile") != FULL_TILE_RESERVATION_BYTES
        or budget.get("maximum_batch_reservation_bytes") != FULL_TILE_BATCH_MAX_RESERVATION_BYTES
        or budget.get("stop_on_first_failure") is not True
        or budget.get("stop_on_http_429") is not True
    ):
        raise FullTileBatchError("FULL_TILE_BATCH_PLAN_POLICY_MISMATCH")
    boundary = pins.get("boundary")
    mosaic = pins.get("mosaic_manifest")
    if not isinstance(boundary, dict) or not isinstance(mosaic, dict):
        raise FullTileBatchError("FULL_TILE_BATCH_PLAN_PIN_INCOMPLETE")
    items: list[dict[str, Any]] = []
    for expected_index, candidate in enumerate(candidates, 1):
        if not isinstance(candidate, dict) or candidate.get("candidate_index") != expected_index:
            raise FullTileBatchError("FULL_TILE_BATCH_PLAN_CANDIDATE_INDEX_INVALID")
        source_path = candidate.get("source_report_path")
        source_sha = candidate.get("source_report_sha256")
        if not isinstance(source_path, str) or not isinstance(source_sha, str):
            raise FullTileBatchError("FULL_TILE_BATCH_PLAN_SOURCE_PIN_REQUIRED")
        source_ref = PinnedFile(Path(source_path), source_sha)
        _load_pinned_json(source_ref, f"FULL_TILE_SOURCE_PIN_{expected_index}")
        items.append({
            "index": expected_index,
            "province_id": candidate.get("province_id"),
            "year": candidate.get("year"),
            "scene_id": candidate.get("scene_id"),
            "batch_key": (
                # 후속 실행이 Unit368 원장 key를 재사용하지 않도록 승인한 실행 단위로 분리한다.
                f"{batch_run_id.split('-fulltile-batch')[0]}-fulltile-"
                f"{candidate.get('province_id')}-{candidate.get('year')}-{expected_index:02d}"
            ),
            "source_report": {"path": source_path, "sha256": source_sha},
        })
    decision = {
        "schema_version": FULL_TILE_BATCH_DECISION_SCHEMA,
        "authorized_by": "USER_EXPLICIT_INSTRUCTION",
        "decision": "RUN_BOUNDED_FULL_TILE_COLLECTION_BATCH",
        "batch_run_id": batch_run_id,
        "source_plan": {"path": str(Path(plan.path).resolve()), "sha256": plan.sha256},
        "boundary_sha256": boundary.get("sha256"),
        "starting_mosaic_sha256": mosaic.get("sha256"),
        "policy": {
            "max_full_tiles": FULL_TILE_BATCH_MAX_ITEMS,
            "reservation_bytes_per_tile": FULL_TILE_RESERVATION_BYTES,
            "total_reservation_upper_bound_bytes": FULL_TILE_BATCH_MAX_RESERVATION_BYTES,
            "sequential_execution": True,
            "stop_on_first_failure": True,
            "stop_on_http_429": True,
            "distinct_scene_per_batch": True,
            "mosaic_once_after_batch": True,
        },
        "approvals": {
            "collection_batch": True,
            "automatic_scl_qa": True,
            "automatic_mosaic_update": True,
            "automatic_training": False,
            "automatic_promotion": False,
            "automatic_deployment": False,
        },
        "items": items,
    }
    output_path = _inside(workspace, Path(output_path), "FULL_TILE_BATCH_DECISION_OUTPUT")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    _write_json(output_path, decision, exclusive=True)
    return decision


def validate_full_tile_batch_decision(
    decision: PinnedFile,
    *,
    boundary_sha256: str,
    starting_mosaic_sha256: str,
) -> dict[str, Any]:
    document = _load_pinned_json(decision, "FULL_TILE_BATCH_DECISION")
    if document.get("schema_version") != FULL_TILE_BATCH_DECISION_SCHEMA:
        raise FullTileBatchError("FULL_TILE_BATCH_DECISION_SCHEMA_MISMATCH")
    if document.get("authorized_by") != "USER_EXPLICIT_INSTRUCTION":
        raise FullTileBatchError("FULL_TILE_BATCH_USER_AUTHORIZATION_REQUIRED")
    if document.get("decision") != "RUN_BOUNDED_FULL_TILE_COLLECTION_BATCH":
        raise FullTileBatchError("FULL_TILE_BATCH_DECISION_MISMATCH")
    batch_run_id = document.get("batch_run_id")
    if not isinstance(batch_run_id, str) or not re.fullmatch(
        r"unit\d{3}-fulltile-batch(?:-retry\d+)?", batch_run_id
    ):
        raise FullTileBatchError("FULL_TILE_BATCH_RUN_ID_INVALID")
    if document.get("boundary_sha256") != boundary_sha256:
        raise FullTileBatchError("FULL_TILE_BATCH_BOUNDARY_SHA_MISMATCH")
    if document.get("starting_mosaic_sha256") != starting_mosaic_sha256:
        raise FullTileBatchError("FULL_TILE_BATCH_MOSAIC_SHA_MISMATCH")
    policy = document.get("policy")
    if not isinstance(policy, dict) or (
        policy.get("max_full_tiles") != FULL_TILE_BATCH_MAX_ITEMS
        or policy.get("reservation_bytes_per_tile") != FULL_TILE_RESERVATION_BYTES
        or policy.get("total_reservation_upper_bound_bytes") != FULL_TILE_BATCH_MAX_RESERVATION_BYTES
        or policy.get("sequential_execution") is not True
        or policy.get("stop_on_first_failure") is not True
        or policy.get("stop_on_http_429") is not True
        or policy.get("distinct_scene_per_batch") is not True
        or policy.get("mosaic_once_after_batch") is not True
    ):
        raise FullTileBatchError("FULL_TILE_BATCH_POLICY_MISMATCH")
    approvals = document.get("approvals")
    if not isinstance(approvals, dict) or (
        approvals.get("collection_batch") is not True
        or approvals.get("automatic_scl_qa") is not True
        or approvals.get("automatic_mosaic_update") is not True
        or approvals.get("automatic_training") is not False
        or approvals.get("automatic_promotion") is not False
        or approvals.get("automatic_deployment") is not False
    ):
        raise FullTileBatchError("FULL_TILE_BATCH_APPROVAL_BOUNDARY_MISMATCH")
    items = document.get("items")
    if not isinstance(items, list) or not 1 <= len(items) <= FULL_TILE_BATCH_MAX_ITEMS:
        raise FullTileBatchError("FULL_TILE_BATCH_ITEM_COUNT_INVALID")
    scenes: set[str] = set()
    cells: set[tuple[str, int]] = set()
    keys: set[str] = set()
    for expected_index, item in enumerate(items, 1):
        if not isinstance(item, dict) or item.get("index") != expected_index:
            raise FullTileBatchError("FULL_TILE_BATCH_ITEM_INDEX_INVALID")
        province_id = item.get("province_id")
        year = item.get("year")
        scene_id = item.get("scene_id")
        batch_key = item.get("batch_key")
        if not isinstance(province_id, str) or not re.fullmatch(r"[a-z][a-z0-9_]{1,63}", province_id):
            raise FullTileBatchError("FULL_TILE_BATCH_PROVINCE_INVALID")
        if not isinstance(year, int) or isinstance(year, bool) or not 2020 <= year <= 2025:
            raise FullTileBatchError("FULL_TILE_BATCH_YEAR_INVALID")
        if not isinstance(scene_id, str) or not 8 <= len(scene_id) <= 200:
            raise FullTileBatchError("FULL_TILE_BATCH_SCENE_INVALID")
        if not isinstance(batch_key, str) or not re.fullmatch(r"unit\d{3}-fulltile-[a-z0-9_]+-20\d{2}-\d{2}", batch_key):
            raise FullTileBatchError("FULL_TILE_BATCH_KEY_INVALID")
        _pin_from_item(item, "source_report")
        if scene_id in scenes or (province_id, year) in cells or batch_key in keys:
            raise FullTileBatchError("FULL_TILE_BATCH_DUPLICATE_ITEM")
        scenes.add(scene_id)
        cells.add((province_id, year))
        keys.add(batch_key)
    return document


def _existing_full_tile_scene_ids(source_root: Path) -> set[str]:
    result: set[str] = set()
    for path in source_root.rglob("full-tile-asset.json"):
        try:
            value = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        scene_id = value.get("scene_id")
        if isinstance(scene_id, str) and scene_id:
            result.add(scene_id)
    return result


def _prepare_item(workspace: Path, item: Mapping[str, Any]) -> dict[str, Any]:
    source_ref = _pin_from_item(item, "source_report")
    source = _load_pinned_json(source_ref, "SOURCE_REPORT")
    if source.get("schema_version") == FULL_TILE_SOURCE_PIN_SCHEMA:
        source_asset = source.get("source_asset")
        source_stac = source.get("stac_item")
        if not isinstance(source_asset, dict) or not isinstance(source_stac, dict):
            raise FullTileBatchError("SOURCE_PIN_CONTENT_INVALID")
        if (
            source.get("status") != "PINNED_LOCAL_SOURCE_EVIDENCE"
            or source.get("scene_id") != item["scene_id"]
            or source.get("province_id") != item["province_id"]
            or source.get("year") != item["year"]
        ):
            raise FullTileBatchError("SOURCE_REPORT_ITEM_MISMATCH")
        asset_path = _inside(workspace, Path(str(source_asset.get("path"))), "SOURCE_ASSET")
        if not asset_path.is_file() or sha256_file(asset_path) != source_asset.get("sha256"):
            raise FullTileBatchError("SOURCE_ASSET_PIN_MISMATCH")
        stac_path = _inside(workspace, Path(str(source_stac.get("path"))), "SOURCE_STAC")
        if not stac_path.is_file() or sha256_file(stac_path) != source_stac.get("sha256"):
            raise FullTileBatchError("SOURCE_STAC_PIN_MISMATCH")
        accepted = {
            "path": str(asset_path),
            "sha256": source_asset.get("sha256"),
            "scene_id": source.get("scene_id"),
            "collection": source.get("collection"),
            "datetime": source.get("datetime"),
            "cloud_cover": source.get("cloud_cover"),
        }
    else:
        accepted = source.get("accepted_asset")
        config = source.get("config")
        if not isinstance(accepted, dict) or not isinstance(config, dict):
            raise FullTileBatchError("SOURCE_REPORT_CONTENT_INVALID")
        if (
            accepted.get("scene_id") != item["scene_id"]
            or str(config.get("province_id")) != item["province_id"]
            or int(config.get("year")) != item["year"]
        ):
            raise FullTileBatchError("SOURCE_REPORT_ITEM_MISMATCH")
        asset_path = _inside(workspace, Path(str(accepted.get("path"))), "SOURCE_ASSET")
        if not asset_path.is_file() or sha256_file(asset_path) != accepted.get("sha256"):
            raise FullTileBatchError("SOURCE_ASSET_PIN_MISMATCH")
        stac_path = asset_path.with_name("stac-item.json")
    try:
        stac_item = json.loads(stac_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise FullTileBatchError("SOURCE_STAC_ITEM_INVALID") from exc
    if stac_item.get("id") != item["scene_id"]:
        raise FullTileBatchError("SOURCE_STAC_SCENE_MISMATCH")
    scl = (stac_item.get("assets") or {}).get("SCL")
    if not isinstance(scl, dict) or not isinstance(scl.get("href"), str):
        raise FullTileBatchError("SOURCE_STAC_SCL_MISSING")
    return {
        "item": dict(item),
        "source_ref": source_ref,
        "source": source,
        "accepted": accepted,
        "stac_item": stac_item,
        "scl_asset": scl,
    }


def inspect_full_tile_batch_preflight(
    *,
    workspace: Path,
    boundary: PinnedFile,
    starting_mosaic: PinnedFile,
    batch_decision: PinnedFile,
    source_root: Path,
    ledger_path: Path,
    execution_lock: Path,
) -> dict[str, Any]:
    workspace = workspace.resolve()
    source_root = _inside(workspace, source_root, "SOURCE_ROOT")
    if sha256_file(Path(boundary.path)) != boundary.sha256:
        raise FullTileBatchError("BOUNDARY_PIN_MISMATCH")
    if sha256_file(Path(starting_mosaic.path)) != starting_mosaic.sha256:
        raise FullTileBatchError("STARTING_MOSAIC_PIN_MISMATCH")
    decision = validate_full_tile_batch_decision(
        batch_decision,
        boundary_sha256=boundary.sha256,
        starting_mosaic_sha256=starting_mosaic.sha256,
    )
    prepared = [_prepare_item(workspace, item) for item in decision["items"]]
    existing_full_tiles = _existing_full_tile_scene_ids(source_root)
    duplicate_scenes = sorted({entry["item"]["scene_id"] for entry in prepared} & existing_full_tiles)
    priority = {"selected": {
        "province_id": prepared[0]["item"]["province_id"],
        "year": prepared[0]["item"]["year"],
        "cause": "OUTSIDE_FOOTPRINT",
    }}
    reservation = len(prepared) * FULL_TILE_RESERVATION_BYTES
    base = inspect_preflight(
        workspace=workspace,
        source_root=source_root,
        ledger_path=ledger_path,
        execution_lock=execution_lock,
        priority=priority,
        reservation_bytes=reservation,
    )
    errors = list(base["errors"])
    if duplicate_scenes:
        errors.append("FULL_TILE_SCENE_ALREADY_COLLECTED")
    return {
        "schema_version": "province-year-full-tile-batch-preflight/1.0",
        "checked_at": _utc_now(),
        "status": "PASS" if not errors else "BLOCKED",
        "errors": errors,
        "batch_run_id": decision["batch_run_id"],
        "item_count": len(prepared),
        "reservation": {
            "bytes_per_tile": FULL_TILE_RESERVATION_BYTES,
            "total_bytes": reservation,
            "policy_upper_bound_bytes": FULL_TILE_BATCH_MAX_RESERVATION_BYTES,
        },
        "duplicates": {
            "existing_full_tile_scene_count": len(existing_full_tiles),
            "duplicate_scene_ids": duplicate_scenes,
        },
        "collector_exclusivity": {
            "mechanism": "EXCLUSIVE_EXECUTION_LOCK",
            "lock_path": str(Path(execution_lock).resolve()),
            "lock_exists": Path(execution_lock).exists(),
        },
        "base_preflight": base,
        "prepared_items": prepared,
    }


def execute_items_sequentially(
    items: list[dict[str, Any]],
    executor: Callable[[dict[str, Any]], dict[str, Any]],
    *,
    circuit: threading.Event,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    reports: list[dict[str, Any]] = []
    errors: list[dict[str, Any]] = []
    for item in items:
        if circuit.is_set():
            errors.append({
                "index": item["item"]["index"],
                "error_type": "HTTP_429_CIRCUIT",
                "error": "shared collection circuit opened before item",
            })
            break
        try:
            reports.append(executor(item))
        except Exception as exc:
            errors.append({
                "index": item["item"]["index"],
                "error_type": type(exc).__name__,
                "error": str(exc),
                "circuit": service.request_circuit_status(),
            })
            break
        if circuit.is_set():
            errors.append({
                "index": item["item"]["index"],
                "error_type": "HTTP_429_CIRCUIT",
                "error": "shared collection circuit opened after item",
                "circuit": service.request_circuit_status(),
            })
            break
    return reports, errors


def _live_item_executor(
    *,
    workspace: Path,
    source_root: Path,
    evidence_dir: Path,
    ledger: CollectionLedger,
    decision_sha256: str,
) -> Callable[[dict[str, Any]], dict[str, Any]]:
    def execute(prepared: dict[str, Any]) -> dict[str, Any]:
        item = prepared["item"]
        batch_key = item["batch_key"]
        run_config = {
            "schema_version": FULL_TILE_BATCH_REPORT_SCHEMA,
            "batch_key": batch_key,
            "batch_decision_sha256": decision_sha256,
            "index": item["index"],
            "province_id": item["province_id"],
            "year": item["year"],
            "scene_id": item["scene_id"],
            "source_report_sha256": prepared["source_ref"].sha256,
            "reservation_bytes": FULL_TILE_RESERVATION_BYTES,
            "max_range_bytes": FULL_TILE_MAX_RANGE_BYTES,
            "max_side": FULL_TILE_MAX_SIDE,
        }
        config_sha = hashlib.sha256(
            json.dumps(run_config, sort_keys=True, separators=(",", ":")).encode("utf-8")
        ).hexdigest()
        report_path = evidence_dir / f"batch-item-{item['index']:02d}-report.json"
        report: dict[str, Any] = {
            "schema_version": FULL_TILE_BATCH_REPORT_SCHEMA,
            "status": "EXECUTING",
            "started_at": _utc_now(),
            "config": run_config,
            "config_sha256": config_sha,
            "execution": {
                "collector_invoked": True,
                "remote_sentinel_downloads": 0,
                "ledger_reserved": False,
                "ledger_settled": False,
                "scl_qa_runs": 0,
                "training_runs": 0,
                "promotion_runs": 0,
                "deployment_runs": 0,
            },
        }
        reserved = False
        settled = False
        try:
            reserved = ledger.reserve(batch_key, FULL_TILE_RESERVATION_BYTES, config_sha)
            if not reserved:
                raise FullTileBatchError("FULL_TILE_BATCH_ITEM_ALREADY_SETTLED")
            report["execution"]["ledger_reserved"] = True
            service.configure_metadata_budget(FULL_TILE_METADATA_BUDGET_BYTES)
            pixels, profile, transfer = service.read_cog_full_tile(
                prepared["scl_asset"]["href"],
                max_transfer_bytes=FULL_TILE_MAX_RANGE_BYTES,
                max_side=FULL_TILE_MAX_SIDE,
            )
            quality = _scl_quality(pixels[0])
            report["execution"]["scl_qa_runs"] = 1
            resolution = [abs(float(profile["transform"].a)), abs(float(profile["transform"].e))]
            if max(abs(value - 20.0) for value in resolution) > 0.001:
                raise FullTileBatchError("FULL_TILE_SCL_RESOLUTION_INVALID")
            expected_shape = prepared["scl_asset"].get("proj:shape")
            shape = [int(pixels.shape[1]), int(pixels.shape[2])]
            if isinstance(expected_shape, list) and [int(value) for value in expected_shape] != shape:
                raise FullTileBatchError("FULL_TILE_STAC_SHAPE_MISMATCH")
            cell_root = source_root / run_config["batch_key"] / (
                f"{item['province_id']}-fulltile-{item['index']:02d}-{item['year']}"
            )
            cell_root.mkdir(parents=True, exist_ok=False)
            raw_scl = cell_root / "raw-SCL.tif"
            output_profile = {
                **profile,
                "driver": "GTiff",
                "count": 1,
                "dtype": "uint8",
                "compress": "deflate",
            }
            for field in ("blockxsize", "blockysize", "tiled"):
                output_profile.pop(field, None)
            with rasterio.open(raw_scl, "w", **output_profile) as dataset:
                dataset.write(pixels.astype("uint8"))
            _write_json(cell_root / "stac-item.json", _redact_signed_urls(prepared["stac_item"]))
            asset = {
                "path": str(raw_scl),
                "sha256": sha256_file(raw_scl),
                "bytes": raw_scl.stat().st_size,
                "scene_id": item["scene_id"],
                "expands_source_asset_sha256": prepared["accepted"]["sha256"],
                "collection": prepared["accepted"].get("collection"),
                "datetime": prepared["accepted"].get("datetime"),
                "cloud_cover": prepared["accepted"].get("cloud_cover"),
                "source_url": str(prepared["scl_asset"]["href"]).split("?", 1)[0],
                "source_role": "SENTINEL_2_L2A_SCL_FULL_TILE_BATCH_EVIDENCE",
                "shape": shape,
                "resolution": resolution,
                "quality": quality,
                "transfer": transfer,
            }
            _write_json(cell_root / "full-tile-asset.json", asset)
            metadata = service.metadata_budget_status()
            charge = int(transfer["http_body_bytes"]) + int(metadata["charged_bytes"])
            if charge > FULL_TILE_RESERVATION_BYTES:
                raise FullTileBatchError("FULL_TILE_MEASURED_CHARGE_EXCEEDS_RESERVATION")
            report.update(
                status="COLLECTED_AND_SCL_QA_COMPLETED",
                completed_at=_utc_now(),
                accepted_asset=asset,
                budget={
                    "reservation_bytes": FULL_TILE_RESERVATION_BYTES,
                    "metadata": metadata,
                    "measured_scl_range_body_bytes": int(transfer["http_body_bytes"]),
                    "ledger_charge_bytes": charge,
                },
            )
            report["execution"]["remote_sentinel_downloads"] = 1
            _write_json(report_path, report)
            ledger.settle(batch_key, charge, str(report_path))
            settled = True
            report["execution"]["ledger_settled"] = True
            _write_json(report_path, report)
            return report
        except Exception as exc:
            circuit_reason = service.request_circuit_status()
            report.update(
                status="FAILED",
                completed_at=_utc_now(),
                error_type=type(exc).__name__,
                error=str(exc),
                circuit=circuit_reason,
            )
            if reserved and not settled:
                ledger.settle(
                    batch_key,
                    FULL_TILE_RESERVATION_BYTES,
                    str(report_path),
                    rate_limit=circuit_reason,
                )
                report["execution"]["ledger_settled"] = True
                report["budget_failure_policy"] = "FULL_RESERVATION_CHARGED_NO_AUTOMATIC_REFUND"
            _write_json(report_path, report)
            raise
        finally:
            service.configure_metadata_budget(None)

    return execute


def run_full_tile_collection_batch(
    *,
    workspace: Path,
    boundary: PinnedFile,
    starting_mosaic: PinnedFile,
    batch_decision: PinnedFile,
    source_root: Path,
    evidence_dir: Path,
    ledger_path: Path,
    execution_lock: Path,
    item_executor: Callable[[dict[str, Any]], dict[str, Any]] | None = None,
) -> dict[str, Any]:
    workspace = workspace.resolve()
    source_root = _inside(workspace, source_root, "SOURCE_ROOT")
    evidence_dir = _inside(workspace, evidence_dir, "EVIDENCE_DIR")
    ledger_path = _inside(workspace, ledger_path, "LEDGER")
    preflight = inspect_full_tile_batch_preflight(
        workspace=workspace,
        boundary=boundary,
        starting_mosaic=starting_mosaic,
        batch_decision=batch_decision,
        source_root=source_root,
        ledger_path=ledger_path,
        execution_lock=execution_lock,
    )
    evidence_dir.mkdir(parents=True, exist_ok=True)
    if any(evidence_dir.iterdir()):
        raise FullTileBatchError("FULL_TILE_BATCH_EVIDENCE_DIR_NOT_EMPTY")
    serializable_preflight = {key: value for key, value in preflight.items() if key != "prepared_items"}
    _write_json(evidence_dir / "preflight.json", serializable_preflight, exclusive=True)
    if preflight["status"] != "PASS":
        raise FullTileBatchError("FULL_TILE_BATCH_PREFLIGHT_BLOCKED:" + ",".join(preflight["errors"]))
    historical = [
        workspace / "data/first-group-annual/run-result.json",
        workspace / "data/first-group-recovery32/run-result.json",
    ]
    ledger = CollectionLedger(ledger_path, historical, additional_budget=4 * 1024 ** 3)
    executor = item_executor or _live_item_executor(
        workspace=workspace,
        source_root=source_root,
        evidence_dir=evidence_dir,
        ledger=ledger,
        decision_sha256=batch_decision.sha256,
    )
    circuit = threading.Event()
    service.configure_request_circuit(circuit)
    service.configure_request_spacing(1)
    try:
        with _execution_lock(execution_lock):
            reports, errors = execute_items_sequentially(
                preflight["prepared_items"], executor, circuit=circuit,
            )
    finally:
        service.configure_request_circuit(None)
        service.configure_request_spacing(0)
    completion = {
        "schema_version": "province-year-full-tile-batch-completion/1.0",
        "status": (
            "COLLECTION_BATCH_COMPLETED_QA_MOSAIC_PENDING"
            if len(reports) == preflight["item_count"] and not errors
            else "COLLECTION_BATCH_PARTIAL_STOPPED_QA_MOSAIC_PENDING"
            if reports
            else "COLLECTION_BATCH_STOPPED_WITHOUT_NEW_ASSET"
        ),
        "completed_at": _utc_now(),
        "batch_run_id": preflight["batch_run_id"],
        "batch_size_planned": preflight["item_count"],
        "batch_size_completed": len(reports),
        "errors": errors,
        "reports": [{
            "index": report["config"]["index"],
            "province_id": report["config"]["province_id"],
            "year": report["config"]["year"],
            "scene_id": report["accepted_asset"]["scene_id"],
            "asset_sha256": report["accepted_asset"]["sha256"],
            "quality": report["accepted_asset"]["quality"],
            "range_body_bytes": report["accepted_asset"]["transfer"]["http_body_bytes"],
            "ledger_charge_bytes": report["budget"]["ledger_charge_bytes"],
        } for report in reports],
        "execution": {
            "sequential": True,
            "stop_on_first_failure": True,
            "stop_on_http_429": True,
            "remote_sentinel_downloads": len(reports),
            "scl_qa_runs": len(reports),
            "mosaic_runs": 0,
            "training_runs": 0,
            "promotion_runs": 0,
            "deployment_runs": 0,
            "execution_lock_released": not Path(execution_lock).exists(),
        },
        "next_gate": "RUN_BATCH_QA_AND_ONE_MOSAIC_REBUILD",
    }
    _write_json(evidence_dir / "collection-completion.json", completion, exclusive=True)
    return completion
