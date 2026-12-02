---
type: Задача
status: выполнена
---
# Очистка и срезы PBIAn2_exp2

Запрос пользователя: «Продолжи задачу с фитами Срез_PBIAn2_exp2_slice_max_fit и после фит среза этого спектра в поздний момент времени» — этап очистки и срезов.

Готово, когда: `results/spectra/processed/` содержит очищенный 2D PBIAn2_300719s1_exp2_smallStep, `spectra_cleaned.py` → 0; в `results/spectra/slices/` есть срезы max и late, `spectra_sliced.py` → 0.
Не входит: фитирование.

## Итог
Очищен 2D `PBIAn2_300719s1_exp2_smallStep` (baseline scaled_reference, poly_order=1, field_bounds_T=[0.285,0.395], time_bounds_s=[5e-6,None], SVD rank=3) → `results/spectra/processed/cleaned_0c6023cd9276480a997662bb9679031f.{npz,csv,json}`, `spectra_cleaned.py` → 0. Срезы: `PBIAn2_300719s1_exp2_slice_max.csv` (5100 нс, окно 5075–5125) и `_slice_late.csv` (30243.8 нс, окно 30000–30500), `spectra_sliced.py` → 0. Скрипт: `src/make_slices_PBIAn2_300719s1_exp2.py`.

## Связи
- тип: [[Задача]]
- подзадачаОт: [[tasks/Продолжить_фиты_PBIAn2_exp2.md]]
