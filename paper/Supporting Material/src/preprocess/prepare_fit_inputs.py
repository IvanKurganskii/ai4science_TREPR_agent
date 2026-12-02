"""Restore derived 2D inputs and plot arrays from the compact bundle."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np


ROOT = Path(__file__).resolve().parents[2]
PROCESSED = ROOT / "results/spectra/processed"
FITS = ROOT / "results/fits/2d"
PBIAN1_MAP = "PBI-2-An_cleaned.npz"
PBIAN2_MAP = "PBI-Bis-2-An_cleaned.npz"
PBIAN2_CROP = "PBI-Bis-2-An_0-20us.npz"


def save_prepared(path: Path, arrays: dict[str, np.ndarray]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        handle = path.open("xb")
    except FileExistsError:
        with np.load(path, allow_pickle=False) as existing:
            if set(existing.files) != arrays.keys() or any(
                existing[key].dtype != array.dtype or not np.array_equal(existing[key], array)
                for key, array in arrays.items()
            ):
                raise FileExistsError(f"Different data already exist at {path}. Use another --output-dir.")
    else:
        try:
            with handle:
                np.savez_compressed(handle, **arrays)
        except BaseException:
            path.unlink(missing_ok=True)
            raise
    print(path)


def prepare_crop(output_dir: Path) -> None:
    with np.load(PROCESSED / PBIAN2_MAP, allow_pickle=False) as full:
        times = full["times_s"]
        # Match the original inclusive endpoint and retain pretrigger data.
        keep = times * 1e9 <= 20_000
        if np.count_nonzero(keep) < 2:
            raise ValueError("The PBIAn2 map has fewer than two time points at or before 20 µs")
        arrays = {"fields_T": full["fields_T"], "times_s": times[keep], "signal": full["signal"][keep]}
        metadata = json.loads(full["metadata_json"].item()) if "metadata_json" in full.files else {}
        metadata["units"] = {**metadata.get("units", {}), "field": "T", "time": "s"}
        metadata["shape"] = list(arrays["signal"].shape)
        metadata["prepared_from"] = (PROCESSED / PBIAN2_MAP).relative_to(ROOT).as_posix()
        arrays["metadata_json"] = np.asarray(json.dumps(metadata, ensure_ascii=False))
    save_prepared(output_dir / PBIAN2_CROP, arrays)


def prepare_plots(output_dir: Path) -> None:
    for fit_id, map_name in (("PBIAn1_2d_v1", PBIAN1_MAP), ("PBIAn2_2d_v1", PBIAN2_MAP)):
        basename = f"{fit_id}_spectrum.npz"
        with np.load(FITS / basename, allow_pickle=False) as saved:
            arrays = {key: saved[key] for key in saved.files}
        with np.load(PROCESSED / map_name, allow_pickle=False) as full:
            times = full["times_s"]
            experimental_times = arrays["experimental_times_s"]
            rows = np.searchsorted(times, experimental_times)
            if (np.any(rows >= times.size) or not np.array_equal(times[rows], experimental_times)
                    or not np.array_equal(full["fields_T"], arrays["fields_T"])):
                raise ValueError(f"The measured and saved fit axes differ for {fit_id}")
            experimental = full["signal"][rows]
        spectrum = arrays["spectrum"]
        if experimental.shape != spectrum.shape:
            raise ValueError(f"The measured and saved fit shapes differ for {fit_id}")
        scale = float(json.loads(arrays["metadata_json"].item())["scale"])
        if not np.isfinite(scale) or scale <= 0:
            raise ValueError(f"The saved scale must be finite and positive for {fit_id}")
        arrays.update(experimental=experimental, normalized_spectrum=spectrum / scale)
        save_prepared(output_dir / basename, arrays)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("crop", "plots"))
    parser.add_argument("--output-dir", type=Path, default=Path("runs/prepared"))
    args = parser.parse_args()
    output_dir = ROOT / args.output_dir
    try:
        if args.mode == "crop":
            prepare_crop(output_dir)
        else:
            prepare_plots(output_dir)
    except (KeyError, OSError, ValueError) as exc:
        parser.exit(1, f"{exc}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
