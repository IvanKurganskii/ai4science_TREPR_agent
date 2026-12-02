"""Optional diagnostic of fit residuals against pretrigger noise."""

import json
from pathlib import Path
import sys

import numpy as np

# The input readers are also used by the independent checks in YSDA/checks.
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "checks"))
from check_support import fit_data


def check(args, dimension):
    report = fit_data.analyze(args, dimension)
    report["warnings"].insert(0, "K is descriptive; no automatic F-test or proof of noise independence is claimed")
    if args.max_k is None:
        status, code = "diagnostic", 2
        report["warnings"].append("No threshold: use --max-k to compare with a chosen bound")
    else:
        status = "passed" if report["metrics"]["k_variance_ratio"] <= args.max_k else "failed"
        code = 0 if status == "passed" else 1
    return {"status": status, "max_k": args.max_k, **report}, code


def parser(dimension, *, default_max_k=None):
    cli = fit_data.parser(dimension)
    cli.description = __doc__
    k_help = ("Upper bound for K (default: %(default)s)" if default_max_k is not None
              else "Upper bound for K; omission gives diagnostic status/exit 2")
    cli.add_argument("--max-k", type=float, default=default_max_k, help=k_help)
    return cli


def main(dimension, argv=None, *, default_max_k=None):
    args = parser(dimension, default_max_k=default_max_k).parse_args(argv)
    try:
        if args.n_parameters < 0:
            raise fit_data.CheckError("--n-parameters must be nonnegative")
        if args.max_k is not None and (not np.isfinite(args.max_k) or args.max_k <= 0):
            raise fit_data.CheckError("--max-k must be finite and positive")
        for key in ("slice_scale", "slice_offset", "fit_time_offset_ns"):
            if hasattr(args, key) and not np.isfinite(getattr(args, key)):
                raise fit_data.CheckError(f"{key} must be finite")
        if getattr(args, "slice_scale", 1) == 0:
            raise fit_data.CheckError("--slice-scale must be nonzero")
        with np.errstate(over="raise", invalid="raise", divide="raise"):
            report, code = check(args, dimension)
        if args.report:
            report_path = (args.root / args.report).resolve()
            if not report_path.is_relative_to(args.root):
                raise fit_data.CheckError("Report must stay inside the project")
            with report_path.open("x", encoding="utf-8") as handle:
                handle.write(json.dumps(report, ensure_ascii=False, allow_nan=False, indent=2) + "\n")
        print(json.dumps(report, ensure_ascii=False, allow_nan=False, indent=2))
        return code
    except (ValueError, OSError, KeyError, FloatingPointError) as error:
        print(json.dumps({"status": "invalid", "error": str(error)[:700]}, ensure_ascii=False))
        return 2
