"""Prepare data and run the archived fit checks using this bundle."""

import argparse
import shlex
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent
PROCESSED = Path("results/spectra/processed")
PREPARED = Path("runs/prepared")
MAP_1 = PROCESSED / "PBI-2-An_cleaned.npz"
MAP_2 = PROCESSED / "PBI-Bis-2-An_cleaned.npz"
MAP_2_FIT = PREPARED / "PBI-Bis-2-An_0-20us.npz"
PREPARATION = {
    "prepare-slices": ("src.preprocess.make_slices", (), PREPARED / "slices"),
    "prepare-crop": ("src.preprocess.prepare_fit_inputs", ("crop",), PREPARED),
    "prepare-2d-plots": ("src.preprocess.prepare_fit_inputs", ("plots",), PREPARED),
}


def slice_case(spectrum_id, version, output, parameters, parent, window, n, noise_stop, absolute, relative,
               *, figure_at_root=False):
    fit_id = f"{spectrum_id}_{version}"
    base = Path("results/fits/1d") / fit_id
    return dict(
        dimension="1d", spectrum_id=spectrum_id, fit_id=fit_id,
        fit=base / output / "cobyla_best_spectrum.npz", snapshot=base / parameters,
        figure=base / ("" if figure_at_root else output) / f"fitdraw_{spectrum_id}.svg",
        fit_key="intensity", n=n, noise_stop=noise_stop,
        data=["--slice", Path("results/spectra/slices") / f"{spectrum_id}.csv", "--source-2d", parent,
              "--slice-operation", "mean", "--slice-window-ns", *window],
        mode="fixed" if parent == MAP_1 else "maxabs", absolute=absolute, relative=relative,
    )


def map_case(spectrum_id, fit_id, source, origin, stop, absolute):
    base = Path("results/fits/2d")
    return dict(
        dimension="2d", spectrum_id=spectrum_id, fit_id=fit_id,
        fit=base / f"{fit_id}_spectrum.npz", snapshot=base / f"{fit_id}_params.json",
        figure=base / f"fitdraw_{spectrum_id}.svg", fit_key="spectrum", n=7, noise_stop=500,
        data=["--data", source, "--fit-time-offset-ns", origin, "--fit-window-ns", origin, stop],
        mode="maxabs", absolute=absolute, relative=0.001,
    )


CASES = {
    "PBIAn1-max": slice_case("PBIAn1_300719_s1_exp_slice_max", "v5", "cobyla_xyz",
                              "checks/parameters_snapshot.json", MAP_1, (2380, 2400), 6, 500, 0.05, 0.05,
                              figure_at_root=True),
    "PBIAn2-max": slice_case("PBIAn2_300719s1_exp2_slice_max", "v2", "cobyla_xyz_v4",
                              "problem_1d_maxabs.json", MAP_2, (5075, 5125), 5, 500, 0.0, 0.001),
    "PBIAn2-late": slice_case("PBIAn2_300719s1_exp2_slice_late", "v1", "cobyla_xyz",
                               "problem_1d.json", MAP_2, (30000, 30487.5), 2, 1500, 0.0, 0.001),
    "PBIAn1-2d": map_case("PBIAn1_300719_s1_exp_2d", "PBIAn1_2d_v1", MAP_1, 2150, 19995, 1e-6),
    "PBIAn2-2d": map_case("PBIAn2_300719s1_exp2", "PBIAn2_2d_v1", MAP_2_FIT, 4962.5, 20000, 0.0),
}
FIT_CHECKS = ("perturbation", "refit", "table", "draw")


def fit_command(case, check, report, time_limit):
    dim = case["dimension"]
    if check in ("perturbation", "refit"):
        args = [f"check_fit_perturbation_{dim}.py" if check == "perturbation" else f"check_refit_{dim}.py",
                *case["data"], "--fit", case["fit"], "--fit-key", case["fit_key"],
                "--parameters", case["snapshot"], "--n-parameters", case["n"], "--alignment", "none",
                "--noise-window-ns", 0, case["noise_stop"], "--time-limit-seconds", time_limit]
        if check == "refit":
            args += ["--normalization", case["mode"], "--budget", 500,
                     "--improvement-atol", case["absolute"], "--improvement-rtol", case["relative"]]
        else:
            args += ["--min-pearson", 0.32]
    else:
        args = ["--spectrum-id", case["spectrum_id"], "--fit-id", case["fit_id"]]
        if check == "table":
            args = ["check_fit_table.py", "--dimension", dim, *args]
        else:
            args = [f"check_fit_draw_{dim}.py", "--figure", case["figure"], "--fit", case["fit"], *args]
    return [f"checks/{args[0]}", "--root", ".", *args[1:], "--report", report]


def run_commands(commands, print_only):
    exit_code = 0
    for command in commands:
        argv = [sys.executable, "-B", *map(str, command)]
        print(shlex.join(argv), flush=True)
        if not print_only:
            exit_code = max(exit_code, subprocess.run(argv, cwd=ROOT, check=False).returncode)
    return exit_code


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", choices=(*PREPARATION, *CASES, "data", "all"))
    parser.add_argument("--check", choices=(*FIT_CHECKS, "all"), default="all")
    parser.add_argument("--time-limit-seconds", type=float, default=1800)
    parser.add_argument("--output-dir", type=Path, help="Report or preparation output directory")
    parser.add_argument("--print-commands", action="store_true")
    args = parser.parse_args()

    if args.case in PREPARATION:
        module, options, default_output = PREPARATION[args.case]
        command = ["-m", module, *options, "--output-dir", args.output_dir or default_output]
        return run_commands([command], args.print_commands)

    commands = []
    if args.case in ("data", "all"):
        commands += [[f"checks/{name}.py", "--root", ".", "--catalog-only"]
                     for name in ("spectra_cleaned", "spectra_sliced")]
    cases = CASES if args.case == "all" else ([] if args.case == "data" else [args.case])
    checks = FIT_CHECKS if args.check == "all" else (args.check,)
    output = (ROOT / (args.output_dir or "runs/verification")).resolve()
    if cases and not output.is_relative_to(ROOT):
        parser.error("--output-dir must be inside Supporting Material")
    if (not args.print_commands and "PBIAn2-2d" in cases and
            {"refit", "perturbation"}.intersection(checks) and not (ROOT / MAP_2_FIT).is_file()):
        parser.error("Run python verify.py prepare-crop before checking the PBIAn2 2D spectrum")
    for name in cases:
        for check in checks:
            report = output.relative_to(ROOT) / f"{name}_{check}.json"
            if not args.print_commands and (ROOT / report).exists():
                parser.error(f"{report} already exists; choose another --output-dir")
            commands.append(fit_command(CASES[name], check, report, args.time_limit_seconds))

    if cases and not args.print_commands:
        output.mkdir(parents=True, exist_ok=True)
    return run_commands(commands, args.print_commands)


if __name__ == "__main__":
    raise SystemExit(main())
