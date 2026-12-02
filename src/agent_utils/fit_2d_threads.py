"""2D context fit driver with an explicit thread count and staged grids.

Same physics, contract and artifacts as src/fit_utils/fit_2d_context.py, but the
SimulationEngine thread count is a CLI option and the main run is split into
resumable stages on decimated grids (see src/fit_utils/README_2D.md):

  stage 1  TPE      field/4, time/8   -> checkpoint
  stage 2  Cobyla   field/2, time/4   -> checkpoint
  stage 3  Cobyla   full grid         -> saved artifacts (checked)

Decimation is a subsample of the original nodes; the contract, the fixed spin
model and the experimental scale (taken from the full post-origin grid) are the
same at every stage, so the losses are comparable.
"""

import argparse
import copy
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from src.fit_utils.context_parameters import ContextFitConfig
from src.fit_utils.fit_2d_context import (ContextFitProblem, _fingerprint, artifact_paths,
                                          load_fixed_model, run_cobyla, run_tpe,
                                          run_two_stage, save_results)
from src.mars_simulation.engine import SimulationEngine
from src.mars_cleaning.data import DatasetLoader


class ProgressProblem(ContextFitProblem):
    """ContextFitProblem that reports evaluation progress to stderr."""

    def __init__(self, *args, log_every=25, **kwargs):
        super().__init__(*args, **kwargs)
        self._calls = 0
        self._best = float("inf")
        self._log_every = log_every
        self._t0 = time.monotonic()

    def evaluate(self, params):
        loss, spectrum = super().evaluate(params)
        self._calls += 1
        if loss < self._best:
            self._best = loss
        if self._calls % self._log_every == 0:
            elapsed = time.monotonic() - self._t0
            print(f"[progress] calls={self._calls} best={self._best:.6g} "
                  f"last={loss:.6g} elapsed={elapsed:.0f}s "
                  f"per_call={elapsed / self._calls:.2f}s", file=sys.stderr, flush=True)
        return loss, spectrum


def decimated(full, snapshot, config, engine, time_zero_s, field_stride, time_stride):
    """Subsample the measured grid; keep the full-grid experimental scale."""
    return ProgressProblem(full.fields_T[::field_stride],
                           full.experimental_times_s[::time_stride],
                           full.measured[::time_stride][:, ::field_stride],
                           snapshot, config, time_zero_s=time_zero_s,
                           engine=engine, scale=full.scale)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--from-1d", dest="from_1d", type=Path, required=True)
    parser.add_argument("--time-zero-ns", type=float, required=True)
    parser.add_argument("--fit-window-ns", type=float, nargs=2, metavar=("START", "STOP"))
    parser.add_argument("--fit-config", type=Path, required=True)
    parser.add_argument("--method", choices=("tpe", "cobyla", "two-stage", "staged"),
                        default="staged")
    parser.add_argument("--stage", type=int, choices=(1, 2, 3), default=1)
    parser.add_argument("--checkpoint", type=Path, default=Path("results/fits/2d/checkpoint.json"))
    parser.add_argument("--n-trials", type=int, default=1000)
    parser.add_argument("--budget", type=int, default=1000)
    parser.add_argument("--final-budget", type=int, default=100)
    parser.add_argument("--tpe-field-stride", type=int, default=4)
    parser.add_argument("--tpe-time-stride", type=int, default=8)
    parser.add_argument("--cobyla-field-stride", type=int, default=2)
    parser.add_argument("--cobyla-time-stride", type=int, default=4)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--threads", type=int, default=12)
    parser.add_argument("--field-unit", default="G")
    parser.add_argument("--time-unit", default="ns")
    parser.add_argument("--output-dir", default="results/fits/2d")
    parser.add_argument("--name", required=True)
    args = parser.parse_args(argv)

    snapshot, seeds, sources = load_fixed_model(args.from_1d)
    cfg = ContextFitConfig.from_dict(json.loads(args.fit_config.read_text(encoding="utf-8")))
    artifact_paths(args.output_dir, args.name)
    source = {"path": str(args.input.resolve()), "field_unit": args.field_unit,
              "time_unit": args.time_unit}
    data = DatasetLoader().load(source)
    engine = SimulationEngine(threads=args.threads)
    time_zero_s = args.time_zero_ns / 1e9
    problem = ProgressProblem(data.fields_T, data.times_s, data.signal, snapshot, cfg,
                              time_zero_s=time_zero_s,
                              fit_window_s=([v / 1e9 for v in args.fit_window_ns]
                                            if args.fit_window_ns else None),
                              engine=engine)
    print(f"[stage] method={args.method} stage={args.stage} threads={args.threads} "
          f"n_free={cfg.n_free_model} full_grid={problem.times_s.size}x{problem.fields_T.size}",
          file=sys.stderr, flush=True)

    if args.method == "staged":
        if args.stage == 1:
            coarse = decimated(problem, snapshot, cfg, engine, time_zero_s,
                               args.tpe_field_stride, args.tpe_time_stride)
            print(f"[stage] TPE grid={coarse.times_s.size}x{coarse.fields_T.size} "
                  f"trials={args.n_trials}", file=sys.stderr, flush=True)
            result = run_tpe(coarse, n_trials=args.n_trials, seed=args.seed)
            args.checkpoint.write_text(json.dumps(
                {"stage": 1, "loss": result["loss"], "params": result["params"],
                 "n_evaluations": result["n_evaluations"],
                 "grid": [coarse.times_s.size, coarse.fields_T.size]}, indent=2), encoding="utf-8")
            print(json.dumps({"stage": 1, "loss": result["loss"],
                              "checkpoint": str(args.checkpoint)}), flush=True)
            return 0
        previous = json.loads(args.checkpoint.read_text(encoding="utf-8"))
        stage_cfg = ContextFitConfig.from_dict(cfg.to_dict(previous["params"]))
        if args.stage == 2:
            medium = decimated(problem, snapshot, stage_cfg, engine, time_zero_s,
                               args.cobyla_field_stride, args.cobyla_time_stride)
            print(f"[stage] COBYLA grid={medium.times_s.size}x{medium.fields_T.size} "
                  f"budget={args.budget}", file=sys.stderr, flush=True)
            result = run_cobyla(medium, budget=args.budget, seed=args.seed)
            args.checkpoint.write_text(json.dumps(
                {"stage": 2, "loss": result["loss"], "params": result["params"],
                 "n_evaluations": result["n_evaluations"], "stage1_loss": previous["loss"],
                 "grid": [medium.times_s.size, medium.fields_T.size]}, indent=2), encoding="utf-8")
            print(json.dumps({"stage": 2, "loss": result["loss"],
                              "checkpoint": str(args.checkpoint)}), flush=True)
            return 0
        print(f"[stage] FINAL grid={problem.times_s.size}x{problem.fields_T.size} "
              f"budget={args.final_budget}", file=sys.stderr, flush=True)
        result = run_cobyla(problem.with_config(stage_cfg), budget=args.final_budget, seed=args.seed)
        result.update(method="staged", stage1_loss=previous.get("stage1_loss"),
                      stage2_loss=previous["loss"], final_loss=result["loss"],
                      grids={"stage1": previous.get("grid"),
                             "final": [problem.times_s.size, problem.fields_T.size]})
    elif args.method == "tpe":
        result = run_tpe(problem, n_trials=args.n_trials, seed=args.seed)
    elif args.method == "cobyla":
        result = run_cobyla(problem, budget=args.budget, seed=args.seed)
    else:
        result = run_two_stage(problem, n_trials=args.n_trials, budget=args.budget, seed=args.seed)

    paths = save_results(problem, result, args.output_dir, args.name,
                         source={**_fingerprint(source["path"]), "loader": copy.deepcopy(source)},
                         fixed_model_sources=sources)
    print(json.dumps({"status": "optimized_unchecked", "loss_mse_scaled": result["loss"],
                      "n_free_model": cfg.n_free_model, "grid": [problem.times_s.size,
                      problem.fields_T.size], "threads": args.threads,
                      "artifacts": {k: str(p) for k, p in paths.items()}}, allow_nan=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
