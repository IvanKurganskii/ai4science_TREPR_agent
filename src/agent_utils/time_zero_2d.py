"""Оценка времени начала полезного сигнала на 2D-карте ВР ЭПР.

Печатает краткую сводку: оси, шум в предлазерном окне, нарастание |S| по времени
и первое время, где средний |S| по полю превышает шум на заданное число сигм.
Массивы в контекст не выводятся.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--npz", required=True)
    parser.add_argument("--noise-window-ns", nargs=2, type=float, default=(0.0, 500.0))
    parser.add_argument("--sigma", type=float, default=5.0)
    parser.add_argument("--rows", type=int, default=12)
    parser.add_argument("--report", default=None)
    args = parser.parse_args()

    data = np.load(args.npz, allow_pickle=True)
    times_ns = np.asarray(data["times_s"], dtype=float) * 1e9
    fields_T = np.asarray(data["fields_T"], dtype=float)
    signal = np.asarray(data["signal"], dtype=float)

    if signal.shape != (times_ns.size, fields_T.size):
        raise SystemExit(f"shape mismatch: {signal.shape}")

    finite = np.isfinite(signal)
    abs_mean = np.nanmean(np.abs(signal), axis=1)
    abs_max = np.nanmax(np.abs(signal), axis=1)

    lo, hi = args.noise_window_ns
    noise_mask = (times_ns >= lo) & (times_ns <= hi)
    noise_mean = float(np.mean(abs_mean[noise_mask]))
    noise_std = float(np.std(abs_mean[noise_mask]))
    threshold = noise_mean + args.sigma * noise_std

    above = np.flatnonzero(abs_mean > threshold)
    onset_idx = int(above[0]) if above.size else None

    dt = np.diff(times_ns)
    summary = {
        "npz": str(Path(args.npz)),
        "shape": list(signal.shape),
        "time_ns": [float(times_ns[0]), float(times_ns[-1])],
        "time_step_ns": [float(dt.min()), float(dt.max())],
        "field_T": [float(fields_T[0]), float(fields_T[-1])],
        "nonfinite": int((~finite).sum()),
        "noise_window_ns": [lo, hi],
        "noise_mean_abs": noise_mean,
        "noise_std_abs": noise_std,
        "threshold": threshold,
        "onset_ns": None if onset_idx is None else float(times_ns[onset_idx]),
        "onset_index": onset_idx,
    }

    print(json.dumps(summary, ensure_ascii=False, indent=1))

    if onset_idx is not None:
        start = max(0, onset_idx - 4)
        stop = min(times_ns.size, onset_idx + args.rows)
        print("time_ns  mean|S|  max|S|")
        for i in range(start, stop):
            print(f"{times_ns[i]:9.1f} {abs_mean[i]:8.4f} {abs_max[i]:8.4f}")

    if args.report:
        Path(args.report).write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
