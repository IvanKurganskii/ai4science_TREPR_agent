"""Subtract a polynomial baseline from a 1D EPR slice.

Signal boundaries are located with ``find_signal_bounds`` from
``src.utils.signal_bounds`` (the project's spectrum-boundary detector).
Baseline points are those outside the located signal interval; a polynomial
is fitted to them and subtracted from the whole trace.

A constant/linear drift on the wings can prevent the boundary detector from
finding the far edge (``end_reference_incompatible``). In that case a coarse
linear baseline from the edge windows is removed first, boundaries are
re-detected on the flattened trace, and the final polynomial is fitted to the
original trace outside the refined signal interval.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

if __package__ in (None, ""):
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from src.utils.signal_bounds import find_signal_bounds, load_trace


def _edge_linear_baseline(axis, intensity, noise_points):
    """Coarse linear baseline through the means of the two edge windows."""
    left = slice(0, noise_points)
    right = slice(-noise_points, None)
    x0, y0 = float(axis[left].mean()), float(intensity[left].mean())
    x1, y1 = float(axis[right].mean()), float(intensity[right].mean())
    if abs(x1 - x0) <= np.finfo(float).eps:
        raise ValueError("Edge windows collapse to a single field coordinate")
    slope = (y1 - y0) / (x1 - x0)
    intercept = y0 - slope * x0
    return slope * axis + intercept


def _locate_signal(axis, intensity, *, noise_points, factor, min_run, margin):
    """Return (left, right) field coordinates of the signal, or None per side."""
    report = find_signal_bounds(
        axis, intensity, direction="both", noise_points=noise_points,
        factor=factor, min_run=min_run, margin=margin,
        axis_kind="field", axis_unit="T",
    )
    left = report["boundaries"]["left"]
    right = report["boundaries"]["right"]
    return (
        left["coordinate"] if left["status"] == "found" else None,
        right["coordinate"] if right["status"] == "found" else None,
        report,
    )


def subtract_baseline(
    axis,
    intensity,
    *,
    poly_order=1,
    noise_points=10,
    factor=3.0,
    min_run=3,
    margin=3,
):
    """Return (corrected, info) where corrected has the baseline removed.

    ``info`` carries the located signal boundaries, the fitted polynomial
    coefficients and the boundary-detection report for provenance.
    """
    if poly_order < 0:
        raise ValueError("poly_order must be a non-negative integer")
    if axis.ndim != 1 or intensity.ndim != 1 or axis.size != intensity.size:
        raise ValueError("axis and intensity must be equal-length 1D arrays")
    if not np.all(np.isfinite(axis)) or not np.all(np.isfinite(intensity)):
        raise ValueError("axis/intensity contain NaN or Inf")

    left, right, report = _locate_signal(
        axis, intensity, noise_points=noise_points, factor=factor,
        min_run=min_run, margin=margin,
    )

    # A wing drift can hide the far edge; flatten it, re-detect, then fit the
    # final polynomial on the original trace outside the refined interval.
    if left is None or right is None:
        flat = intensity - _edge_linear_baseline(axis, intensity, noise_points)
        left, right, report = _locate_signal(
            axis, flat, noise_points=noise_points, factor=factor,
            min_run=min_run, margin=margin,
        )

    if left is None or right is None:
        raise ValueError(
            "signal_bounds could not locate both signal edges; "
            "adjust noise_points/factor/min_run or inspect the trace"
        )

    baseline_mask = (axis < left) | (axis > right)
    if np.count_nonzero(baseline_mask) < poly_order + 1:
        raise ValueError(
            f"baseline region has {np.count_nonzero(baseline_mask)} points, "
            f"fewer than the {poly_order + 1} required for a degree-{poly_order} polynomial"
        )

    coefficients = np.polyfit(axis[baseline_mask], intensity[baseline_mask], poly_order)
    baseline = np.polyval(coefficients, axis)
    corrected = intensity - baseline

    info = {
        "signal_bounds": {"left_T": left, "right_T": right},
        "baseline_mask_points": int(np.count_nonzero(baseline_mask)),
        "poly_order": poly_order,
        "poly_coefficients": [float(c) for c in coefficients],
        "boundary_report": report,
    }
    return corrected, info


def _read_source_metadata(path):
    """Read freq_GHz / temperature_K from '#' comment lines of a CSV source."""
    meta = {}
    if path.suffix.lower() != ".csv":
        return meta
    try:
        with path.open("r", encoding="utf-8") as handle:
            for line in handle:
                if not line.lstrip().startswith("#"):
                    break
                name, colon, value = line.lstrip("# ").partition(":")
                if not colon:
                    continue
                key = name.strip()
                val = value.strip()
                if key in ("freq_GHz", "freq_Hz", "Temperature", "temperature_K"):
                    meta[key] = val
    except OSError:
        pass
    return meta


def _write_csv(path, axis, intensity, metadata, *, field_unit="T"):
    """Write a two-row CSV keeping the field axis in the source unit.

    ``axis`` is in SI (T); ``field_unit`` is the unit of the input trace
    (e.g. "G"), so the axis is converted back to that unit for the CSV.
    """
    scale = {"T": 1.0, "mT": 1e3, "G": 1e4}[field_unit]
    out_axis = axis * scale
    lines = [f"# {k}: {v}" for k, v in metadata.items()]
    lines.append(",".join(f"{v:.7f}" for v in out_axis))
    lines.append(",".join(f"{v:.12e}" for v in intensity))
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def _write_npz(path, axis, intensity, metadata):
    np.savez(path, fields_T=axis, intensity=intensity, metadata_json=json.dumps(metadata))


def main(argv=None):
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--input", type=Path, required=True)
    cli.add_argument("--output", type=Path, required=True)
    cli.add_argument("--poly-order", type=int, default=1)
    cli.add_argument("--noise-points", type=int, default=10)
    cli.add_argument("--factor", type=float, default=3.0)
    cli.add_argument("--min-run", type=int, default=3)
    cli.add_argument("--margin", type=int, default=3)
    cli.add_argument("--field-unit", choices=("T", "mT", "G"))
    cli.add_argument("--time-unit", choices=("s", "ms", "us", "ns", "ps"))
    cli.add_argument("--report", type=Path, help="Optional new JSON report path")
    args = cli.parse_args(argv)

    try:
        axis, intensity, info = load_trace(
            args.input, axis_kind="field", field_unit=args.field_unit,
            time_unit=args.time_unit,
        )
        corrected, result = subtract_baseline(
            axis, intensity, poly_order=args.poly_order,
            noise_points=args.noise_points, factor=args.factor,
            min_run=args.min_run, margin=args.margin,
        )

        with args.input.open("rb") as handle:
            digest = hashlib.file_digest(handle, "sha256").hexdigest()
        metadata = {
            "Source file": str(args.input),
            "Source sha256": digest,
            "Processing": (
                f"baseline subtraction (poly_order={args.poly_order}, "
                f"signal_bounds noise_points={args.noise_points}, factor={args.factor})"
            ),
            "Signal bounds T": f"[{result['signal_bounds']['left_T']}, {result['signal_bounds']['right_T']}]",
        }
        src_meta = _read_source_metadata(args.input)
        if "freq_GHz" in src_meta:
            metadata["freq_GHz"] = src_meta["freq_GHz"]
        elif "freq_Hz" in src_meta:
            metadata["freq_Hz"] = src_meta["freq_Hz"]
        if "Temperature" in src_meta:
            metadata["temperature_K"] = src_meta["Temperature"]
        elif "temperature_K" in src_meta:
            metadata["temperature_K"] = src_meta["temperature_K"]
        args.output.parent.mkdir(parents=True, exist_ok=True)
        if args.output.suffix.lower() == ".npz":
            _write_npz(args.output, axis, corrected, metadata)
        else:
            _write_csv(
                args.output, axis, corrected, metadata,
                field_unit=info.get("input_unit", "T"),
            )

        result["output"] = str(args.output)
        result["source"] = {"path": str(args.input), "sha256": digest}
        payload = json.dumps(result, ensure_ascii=False, allow_nan=False) + "\n"
        if args.report:
            args.report.parent.mkdir(parents=True, exist_ok=True)
            with args.report.open("x", encoding="utf-8") as handle:
                handle.write(payload)
        print(payload, end="")
        return 0
    except (OSError, ValueError, TypeError, KeyError, FloatingPointError) as exc:
        print(json.dumps({"status": "invalid", "error": str(exc)}, ensure_ascii=False, allow_nan=False))
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
