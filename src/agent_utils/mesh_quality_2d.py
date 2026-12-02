"""Recompute fit quality on the checker's surface (mesh=15, time/5, field/2).

Compares the saved fit with the refit's best point on the same and on the
original surface, so the mesh effect is separated from a real improvement.
"""
import argparse
import copy
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from src.fit_utils.fit_2d_context import ContextFitProblem, load_fixed_model
from src.mars_cleaning.data import DatasetLoader
from src.mars_simulation.engine import SimulationEngine


def point(source):
    if "simulation" in source:
        ctx = source["simulation"]["context"]
        rise = source["simulation"]["rise_time_us"]
    else:
        ctx = {k.split(".")[-1]: v for k, v in source.items() if ".context." in k}
        rise = source["simulation.rise_time_us"]
    return {"p_x": ctx["p_x"], "p_y": ctx["p_y"], "p_z": ctx["p_z"],
            "tau_intra": ctx["tau_intra"], "tau_out_x": ctx["tau_out_x"],
            "tau_out_y": ctx["tau_out_y"], "tau_out_z": ctx["tau_out_z"],
            "rise_time_us": rise}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", required=True)
    parser.add_argument("--from-1d", required=True)
    parser.add_argument("--params", required=True)
    parser.add_argument("--refit-report", required=True)
    parser.add_argument("--scale", type=float, required=True)
    parser.add_argument("--sigma", type=float, required=True)
    parser.add_argument("--time-zero-ns", type=float, required=True)
    parser.add_argument("--fit-window-ns", nargs=2, type=float, default=None)
    parser.add_argument("--mesh", type=int, default=25)
    parser.add_argument("--field-unit", default=None)
    parser.add_argument("--time-unit", default=None)
    parser.add_argument("--threads", type=int, default=12)
    args = parser.parse_args()

    snapshot, _, _ = load_fixed_model(args.from_1d)
    source = {"path": str(Path(args.data).resolve())}
    if args.field_unit:
        source["field_unit"] = args.field_unit
    if args.time_unit:
        source["time_unit"] = args.time_unit
    data = DatasetLoader().load(source)
    engine = SimulationEngine(threads=args.threads)
    saved = json.loads(Path(args.params).read_text(encoding="utf-8"))
    report = json.loads(Path(args.refit_report).read_text(encoding="utf-8"))
    time_zero_s = args.time_zero_ns / 1e9
    window = [v / 1e9 for v in args.fit_window_ns] if args.fit_window_ns else None

    def quality(params, mesh, time_stride=1, field_stride=1):
        snap = copy.deepcopy(snapshot)
        snap["settings"]["mesh"] = mesh
        problem = ContextFitProblem(data.fields_T[::field_stride],
                                    data.times_s[::time_stride],
                                    data.signal[::time_stride][:, ::field_stride],
                                    snap, None, time_zero_s=time_zero_s,
                                    fit_window_s=window, scale=args.scale,
                                    engine=engine)
        loss, _ = problem.evaluate(params)
        return loss, loss / args.sigma ** 2

    saved_p = point(saved)
    best_p = point(report["best_parameters"])
    rows = [
        (f"saved  full  mesh={args.mesh}", saved_p, args.mesh, 1, 1),
        ("saved  full  mesh=15", saved_p, 15, 1, 1),
        ("saved  t/5 f/2 mesh=15", saved_p, 15, 5, 2),
        ("best   t/5 f/2 mesh=15", best_p, 15, 5, 2),
        (f"best   full  mesh={args.mesh}", best_p, args.mesh, 1, 1),
        ("best   full  mesh=15", best_p, 15, 1, 1),
    ]
    print(f"{'configuration':24s} {'loss':>12s} {'K':>9s}")
    for label, params, mesh, ts, fs in rows:
        loss, k = quality(params, mesh, ts, fs)
        print(f"{label:24s} {loss:12.6f} {k:9.4f}")
    print(f"checker: saved_k={report.get('saved_k')} initial_k={report.get('initial_k')} "
          f"best_k={report.get('best_k')}")
    print("best params:", json.dumps(best_p))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
