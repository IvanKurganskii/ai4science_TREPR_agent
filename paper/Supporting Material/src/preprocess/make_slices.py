"""Rebuild the three published field slices by averaging experimental time windows."""

import argparse
import json
from pathlib import Path

import numpy as np

from src.mars_cleaning.data import DatasetLoader
from src.preprocess.prepare_fit_inputs import PBIAN1_MAP, PBIAN2_MAP


ROOT = Path(__file__).resolve().parents[2]
PROCESSED = Path("results/spectra/processed")
RAW = Path("data/raw_spectra")
PBIAN1 = "PBIAn1_300719_s1_exp"
PBIAN2 = "PBIAn2_300719s1_exp2"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pbi-an1", type=Path, default=PROCESSED / PBIAN1_MAP)
    parser.add_argument("--pbi-an2", type=Path, default=PROCESSED / PBIAN2_MAP)
    parser.add_argument("--output-dir", type=Path, default=Path("runs/prepared/slices"))
    args = parser.parse_args()

    cases = (
        (args.pbi_an1, PBIAN1, "AN1_300719_s1_exp", PBIAN1, "max", 2380, 2400),
        (args.pbi_an2, PBIAN2 + "_smallStep", "AN2_300719s1_exp2_smallStep", PBIAN2, "max", 5075, 5125),
        (args.pbi_an2, PBIAN2 + "_smallStep", "AN2_300719s1_exp2_smallStep", PBIAN2, "late", 30000, 30487.5),
    )
    output = ROOT / args.output_dir
    catalog = json.loads((ROOT / RAW / "pars_PBIAn.json").read_text(encoding="utf-8"))
    maps = {}
    pending = {}
    for source, raw_name, experiment, name, label, start, stop in cases:
        filename = output / f"{name}_slice_{label}.csv"
        if filename.exists():
            parser.error(f"{filename} already exists; choose another --output-dir")
        if source not in maps:
            options = {"path": str(source)}
            if source.suffix.lower() == ".csv":
                options.update(field_unit="G", time_unit="ns")
            maps[source] = DatasetLoader(ROOT).load(options)
        measured = maps[source]
        times_ns = measured.times_s * 1e9
        selected = (times_ns >= start - 1e-7) & (times_ns <= stop + 1e-7)
        if not np.any(selected):
            parser.error(f"{source} has no points from {start} to {stop} ns")
        metadata = catalog[experiment]
        pending[filename] = (
            f"Source file: {(RAW / (raw_name + '.csv')).as_posix()}\n"
            "Processing: scaled_reference baseline correction, rank-3 SVD and time-window mean\n"
            f"freq_GHz: {metadata['freq_GHz']}\nTemperature: {metadata['Temperature']} K\n"
            f"experiment_id: {experiment}\nProcessed spectrum: {source.as_posix()}\n"
            f"Slice time: {times_ns[selected].mean():.8f} ns\n"
            f"Slice times: {json.dumps(times_ns[selected].round(8).tolist())} ns",
            np.vstack((measured.fields_T * 1e4, measured.signal[selected].mean(axis=0))),
        )
    output.mkdir(parents=True, exist_ok=True)
    for filename, (header, values) in pending.items():
        with filename.open("x", encoding="utf-8") as handle:
            np.savetxt(handle, values, delimiter=",", header=header)
        print(filename)


if __name__ == "__main__":
    main()
