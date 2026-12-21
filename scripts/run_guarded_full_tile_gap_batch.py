"""고정된 SCL 공백 batch를 계획·preflight하고 명시적으로 실행·독립 검증한다."""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "backend"))

from app.ml.province_year_coverage import PinnedFile, sha256_file
from app.ml.full_tile_batch_planner import plan_full_tile_batch
from app.ml.province_year_full_tile_batch_orchestrator import (
    authorize_pinned_full_tile_plan, inspect_full_tile_batch_preflight,
    run_full_tile_collection_batch,
)
from app.ml.full_tile_batch_evaluator import rebuild_once_and_evaluate_full_tile_batch


def write_new(path: Path, value: dict) -> None:
    with path.open("x", encoding="utf-8") as handle:
        json.dump(value, handle, ensure_ascii=False, indent=2)
        handle.write("\n")


def pin(path: Path) -> dict:
    return {"path": str(path.resolve()), "sha256": sha256_file(path)}


def ref(value: dict) -> PinnedFile:
    return PinnedFile(Path(value["path"]), value["sha256"])


def prepare(output: Path, mosaic: Path, run_id: str) -> dict:
    # 원본/완료 이력을 고치지 않고 현재 mosaic의 실물 full-tile pin만 별도 집계한다.
    if output.exists() and any(output.iterdir()):
        raise RuntimeError("OUTPUT_DIRECTORY_NOT_EMPTY")
    output.mkdir(parents=True, exist_ok=True)
    doc = json.loads(mosaic.read_text(encoding="utf-8"))
    history = []
    for asset in doc["source_assets"]:
        raw = Path(asset["path"])
        metadata = raw.with_name("full-tile-asset.json")
        if metadata.is_file():
            item = json.loads(metadata.read_text(encoding="utf-8"))
            if sha256_file(raw) != item["sha256"] or item["sha256"] != asset["sha256"]:
                raise RuntimeError("HISTORY_ASSET_PIN_MISMATCH")
            history.append({"province_id": asset["province_id"], "year": asset["year"],
                            "scene_id": item["scene_id"], "asset": pin(metadata)})
    history_path = output / "full-tile-history.json"
    write_new(history_path, {"schema_version": "province-year-scl-full-tile-batch-summary/1.0",
                             "items": history})
    plan = plan_full_tile_batch(workspace=ROOT, mosaic=ref(pin(mosaic)),
                               full_tile_history=ref(pin(history_path)), output_dir=output / "plan")
    if plan["status"] != "PREFLIGHT_READY":
        raise RuntimeError("PLAN_NOT_READY")
    decision_path = output / "batch-decision.json"
    authorize_pinned_full_tile_plan(workspace=ROOT, plan=ref(pin(output / "plan/batch-plan.json")),
                                   output_path=decision_path, batch_run_id=run_id)
    spec = {"created_at": datetime.now(timezone.utc).isoformat(), "scope": "SCL_ONLY_NOT_SIX_BAND_TRAINING",
            "mosaic": pin(mosaic), "boundary": doc["boundary"], "decision": pin(decision_path),
            "source_root": str(ROOT / "data/first-group-training-esri-v1/sources"),
            "ledger": str(ROOT / "data/first-group-training-budget/global-ledger.json"),
            "execution_lock": str(ROOT / "data/first-group-training-budget/global-ledger.execution.lock")}
    common = arguments(spec)
    preflight = inspect_full_tile_batch_preflight(**common)
    write_new(output / "preflight-before-execute.json", {k: v for k, v in preflight.items() if k != "prepared_items"})
    if preflight["status"] != "PASS":
        raise RuntimeError("PREFLIGHT_BLOCKED")
    spec["ledger_before"] = pin(Path(spec["ledger"]))
    write_new(output / "ledger-before.json", json.loads(Path(spec["ledger"]).read_text(encoding="utf-8")))
    write_new(output / "execution-spec.json", spec)
    return {"status": "PREFLIGHT_READY", "scope": spec["scope"], "candidate_count": len(plan["candidates"]),
            "candidates": [{k: row[k] for k in ("province_id", "year", "scene_id", "gap_pixels")} for row in plan["candidates"]]}


def arguments(spec: dict) -> dict:
    return {"workspace": ROOT, "boundary": ref(spec["boundary"]), "starting_mosaic": ref(spec["mosaic"]),
            "batch_decision": ref(spec["decision"]), "source_root": Path(spec["source_root"]),
            "ledger_path": Path(spec["ledger"]), "execution_lock": Path(spec["execution_lock"])}


def execute(output: Path) -> dict:
    spec = json.loads((output / "execution-spec.json").read_text(encoding="utf-8"))
    if sha256_file(Path(spec["ledger"])) != spec["ledger_before"]["sha256"]:
        raise RuntimeError("LEDGER_CHANGED_AFTER_PREFLIGHT_STOP")
    # 첫 실패/429가 있으면 기존 실행기가 후속 item을 중지한다. 부분 batch를 완료로 평가하지 않는다.
    completion = run_full_tile_collection_batch(**arguments(spec), evidence_dir=output / "run")
    if completion["status"] != "COLLECTION_BATCH_COMPLETED_QA_MOSAIC_PENDING":
        raise RuntimeError("COLLECTION_STOPPED_NO_MOSAIC_REBUILD")
    reports = [ref(pin(output / f"run/batch-item-{row['index']:02d}-report.json")) for row in completion["reports"]]
    evaluation = rebuild_once_and_evaluate_full_tile_batch(
        boundary_path=Path(spec["boundary"]["path"]), source_root=Path(spec["source_root"]),
        output_dir=output / "final-mosaics", starting_manifest=ref(spec["mosaic"]),
        report_refs=reports, evaluation_output_path=output / "batch-evaluation.json")
    write_new(output / "ledger-after.json", json.loads(Path(spec["ledger"]).read_text(encoding="utf-8")))
    return {"status": evaluation["status"], "scope": spec["scope"], "batch": evaluation["batch"],
            "mosaic": evaluation["mosaic"], "ledger_after": pin(Path(spec["ledger"]))}


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--starting-mosaic", type=Path)
    parser.add_argument("--batch-run-id", default="unit370-fulltile-batch")
    parser.add_argument("--execute", action="store_true")
    args = parser.parse_args()
    output = args.output_dir.resolve()
    # 실행 증거와 산출물은 작업공간 안에서만 생성한다.
    output.relative_to(ROOT)
    try:
        if args.execute:
            result = execute(output)
        else:
            if args.starting_mosaic is None:
                parser.error("--starting-mosaic is required for planning")
            result = prepare(output, args.starting_mosaic.resolve(), args.batch_run_id)
        write_new(output / ("result.json" if args.execute else "plan-summary.json"), result)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    except Exception as exc:
        failure = {"status": "STOPPED", "error_type": type(exc).__name__, "error": str(exc)}
        if output.is_dir() and not (output / "failure.json").exists():
            write_new(output / "failure.json", failure)
        print(json.dumps(failure, ensure_ascii=False))
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
