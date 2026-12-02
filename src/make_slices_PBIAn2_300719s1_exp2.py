#!/usr/bin/env python3
"""Получение срезов по магнитному полю из очищенного 2D ВР ЭПР спектра
PBIAn2_300719s1_exp2.

Срезы:
  - по максимуму абсолютной интенсивности (окно интеграции вокруг максимума);
  - поздний стабильный участок (форма перестала меняться).

Интеграция по времени — усреднение интенсивностей по выбранному окну.
Метаданные записываются комментариями `# ключ: значение` до числовых строк.
"""

import numpy as np
from pathlib import Path

ROOT = Path("/mnt/c/Users/kurga/OneDrive/Документы/YSDA/AI4Science/my_project")
PROCESSED_NPZ = ROOT / "results/spectra/processed/cleaned_0c6023cd9276480a997662bb9679031f.npz"
PROCESSED_REL = "results/spectra/processed/cleaned_0c6023cd9276480a997662bb9679031f.csv"
SLICES_DIR = ROOT / "results/spectra/slices"
SLICES_DIR.mkdir(parents=True, exist_ok=True)

# Окна интеграции по времени (нс)
MAX_WINDOW = (5075, 5125)     # вокруг максимума absint (5100 нс)
LATE_WINDOW = (30000, 30500)  # поздний стабильный участок

METADATA = [
    "# Source file: data/raw_spectra/PBIAn2_300719s1_exp2_smallStep.csv",
    "# Processing: baseline correction (scaled_reference, poly_order=1, "
    "field_bounds_T=[0.285,0.395], time_bounds_s=[5e-6,None]), SVD (rank=3)",
    "# freq_GHz: 9.73843874",
    "# Temperature: 79.963 K",
    "# experiment_id: AN2_300719s1_exp2_smallStep",
]


def integrate_slice(signal, times_ns, window):
    """Усредняет интенсивности по времени в окне [a, b] нс."""
    a, b = window
    idx = np.where((times_ns >= a) & (times_ns <= b))[0]
    if idx.size == 0:
        raise SystemExit(f"Пустое окно интеграции {window}")
    return np.mean(signal[idx], axis=0), times_ns[idx]


def write_slice(path, fields_g, intensities, slice_time_ns, slice_times_ns, label):
    with open(path, "w", newline="") as f:
        for c in METADATA:
            f.write(c + "\n")
        f.write(f"# Slice: {label}\n")
        f.write(f"# Slice time: {slice_time_ns} ns\n")
        f.write(f"# Slice times: {slice_times_ns} ns\n")
        f.write(f"# Processed spectrum: {PROCESSED_REL}\n")
        f.write(",".join(f"{fv:.7f}" for fv in fields_g) + "\n")
        f.write(",".join(f"{iv:.16e}" for iv in intensities) + "\n")


def main():
    d = np.load(PROCESSED_NPZ, allow_pickle=True)
    signal = d["signal"]
    times_ns = d["times_s"] * 1e9
    fields_g = d["fields_T"] * 1e4
    print(f"Processed: {PROCESSED_NPZ.name}")
    print(f"  shape {signal.shape}, times {times_ns[0]:.1f}-{times_ns[-1]:.1f} ns, "
          f"fields {fields_g[0]:.0f}-{fields_g[-1]:.0f} G")

    absd = np.abs(signal)
    per_time = absd.max(axis=1)
    max_idx = int(np.argmax(per_time))
    print(f"  Max absint at t={times_ns[max_idx]:.1f} ns (val {per_time[max_idx]:.6f})")

    max_int, max_times = integrate_slice(signal, times_ns, MAX_WINDOW)
    max_slice_time = float(np.mean(max_times))
    max_name = "PBIAn2_300719s1_exp2_slice_max.csv"
    write_slice(SLICES_DIR / max_name, fields_g, max_int, max_slice_time,
                [float(x) for x in max_times], "max intensity")
    print(f"  Written: {max_name} (slice time {max_slice_time:.1f} ns, "
          f"window {MAX_WINDOW})")

    late_int, late_times = integrate_slice(signal, times_ns, LATE_WINDOW)
    late_slice_time = float(np.mean(late_times))
    late_name = "PBIAn2_300719s1_exp2_slice_late.csv"
    write_slice(SLICES_DIR / late_name, fields_g, late_int, late_slice_time,
                [float(x) for x in late_times], "late stable")
    print(f"  Written: {late_name} (slice time {late_slice_time:.1f} ns, "
          f"window {LATE_WINDOW})")

    for name, arr in [(max_name, max_int), (late_name, late_int)]:
        nz = int(np.sum(np.abs(arr) > 1e-12))
        print(f"  {name}: non-zero {nz}/{len(arr)}, "
              f"min {arr.min():.3e}, max {arr.max():.3e}, "
              f"finite {bool(np.isfinite(arr).all())}")


if __name__ == "__main__":
    main()
