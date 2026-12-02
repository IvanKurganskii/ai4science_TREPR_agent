#!/usr/bin/env python3
"""Получение срезов по магнитному полю из очищенного 2D ВР ЭПР спектра
PBIAn1_300719_s1_exp.

Срезы:
  - по максимуму абсолютной интенсивности (окно интеграции вокруг максимума);
  - поздний стабильный участок (форма перестала меняться).

Интеграция по времени — усреднение интенсивностей по выбранному окну.
Метаданные записываются комментариями `# ключ: значение` до числовых строк.
"""

import numpy as np
from pathlib import Path

ROOT = Path("/mnt/c/Users/kurga/OneDrive/Документы/YSDA/AI4Science/my_project")
PROCESSED = ROOT / "results/spectra/processed/cleaned_bb0b395ba3b74a2f96e8f84892d8d28c.csv"
SLICES_DIR = ROOT / "results/spectra/slices"
SLICES_DIR.mkdir(parents=True, exist_ok=True)

# Окна интеграции по времени (нс)
MAX_WINDOW = (2380, 2400)   # вокруг максимума absint (2385 нс)
LATE_WINDOW = (15800, 16300)  # поздний стабильный участок


def read_processed(path):
    """Читает обработанный 2D CSV: комментарии, поля, времена, данные."""
    comments = []
    rows = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if line.startswith("#"):
                comments.append(line)
            else:
                rows.append([float(x) for x in line.split(",")])
    rows = np.array(rows)
    fields = rows[0, 1:]
    times = rows[1:, 0]
    data = rows[1:, 1:]
    return comments, fields, times, data


def integrate_slice(data, times, window):
    """Усредняет интенсивности по времени в окне [a, b]."""
    a, b = window
    idx = np.where((times >= a) & (times <= b))[0]
    return np.mean(data[idx], axis=0), times[idx]


def write_slice(path, comments, fields, intensities, slice_time_ns,
                slice_times_ns, processed_path, label):
    with open(path, "w", newline="") as f:
        for c in comments:
            f.write(c + "\n")
        f.write(f"# Slice: {label}\n")
        f.write(f"# Slice time: {slice_time_ns} ns\n")
        f.write(f"# Slice times: {slice_times_ns} ns\n")
        f.write(f"# Processed spectrum: {processed_path}\n")
        f.write(",".join(f"{fv:.7f}" for fv in fields) + "\n")
        f.write(",".join(f"{iv:.16e}" for iv in intensities) + "\n")


def main():
    comments, fields, times, data = read_processed(PROCESSED)
    print(f"Processed: {PROCESSED.name}")
    print(f"  shape {data.shape}, times {times[0]:.0f}-{times[-1]:.0f} ns, "
          f"fields {fields[0]:.0f}-{fields[-1]:.0f} G")

    # Максимум absint
    absd = np.abs(data)
    maxper = np.max(absd, axis=1)
    max_idx = int(np.argmax(maxper))
    print(f"  Max absint at t={times[max_idx]:.0f} ns (val {maxper[max_idx]:.6f})")

    # Срез по максимуму
    max_int, max_times = integrate_slice(data, times, MAX_WINDOW)
    max_slice_time = float(np.mean(max_times))
    max_name = "PBIAn1_300719_s1_exp_slice_max.csv"
    write_slice(SLICES_DIR / max_name, comments, fields, max_int,
                max_slice_time, list(map(float, max_times)),
                "results/spectra/processed/cleaned_bb0b395ba3b74a2f96e8f84892d8d28c.csv",
                "max intensity")
    print(f"  Written: {max_name} (slice time {max_slice_time:.0f} ns, "
          f"window {MAX_WINDOW})")

    # Поздний срез
    late_int, late_times = integrate_slice(data, times, LATE_WINDOW)
    late_slice_time = float(np.mean(late_times))
    late_name = "PBIAn1_300719_s1_exp_slice_late.csv"
    write_slice(SLICES_DIR / late_name, comments, fields, late_int,
                late_slice_time, list(map(float, late_times)),
                "results/spectra/processed/cleaned_bb0b395ba3b74a2f96e8f84892d8d28c.csv",
                "late stable")
    print(f"  Written: {late_name} (slice time {late_slice_time:.0f} ns, "
          f"window {LATE_WINDOW})")

    # Проверка ненулевых значений
    for name, arr in [(max_name, max_int), (late_name, late_int)]:
        nz = np.sum(np.abs(arr) > 1e-12)
        print(f"  {name}: non-zero {nz}/{len(arr)}, "
              f"min {arr.min():.3e}, max {arr.max():.3e}")


if __name__ == "__main__":
    main()
