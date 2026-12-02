"""Рабочая копия 2D-карты: обрезка по времени с сохранением осей и метаданных.

Нужна, когда полная карта превышает max_points движка симуляции, а проверки
требуют предлазерное окно шума. Копия сохраняется в results/, исходный файл
не изменяется.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--npz", required=True)
    parser.add_argument("--time-max-ns", type=float, required=True)
    parser.add_argument("--out", required=True)
    args = parser.parse_args()

    data = np.load(args.npz, allow_pickle=True)
    times_ns = np.asarray(data["times_s"], dtype=float) * 1e9
    keep = times_ns <= args.time_max_ns
    if not keep.any():
        raise SystemExit("no time points inside the requested range")

    payload = {key: data[key][keep] if getattr(data[key], "ndim", 0) and data[key].shape[:1] == times_ns.shape else data[key]
               for key in data.files}
    payload["times_s"] = np.asarray(data["times_s"], dtype=float)[keep]
    payload["signal"] = np.asarray(data["signal"], dtype=float)[keep]

    out = Path(args.out)
    if out.exists():
        raise SystemExit(f"refusing to overwrite {out}")
    np.savez_compressed(out, **payload)

    summary = {
        "source": str(Path(args.npz)),
        "output": str(out),
        "time_max_ns": args.time_max_ns,
        "shape": list(payload["signal"].shape),
        "time_ns": [float(payload["times_s"][0] * 1e9), float(payload["times_s"][-1] * 1e9)],
        "nonfinite": int((~np.isfinite(payload["signal"])).sum()),
        "nonzero": int((payload["signal"] != 0).sum()),
    }
    print(json.dumps(summary, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
