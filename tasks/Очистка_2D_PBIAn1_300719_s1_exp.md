---
type: Задача
status: выполнена
---
# Очистка 2D PBIAn1_300719_s1_exp

Готово, когда: очищенный 2D спектр сохранён в results/spectra/processed/ с метаданными (source file, processing, freq_GHz, temperature_K) и проверка spectra_cleaned.py вернула код 0.
Не входит: получение срезов (отдельная подзадача).

## Итог
Очищенный 2D спектр PBIAn1_300719_s1_exp сохранён: results/spectra/processed/cleaned_bb0b395ba3b74a2f96e8f84892d8d28c.csv/.npz/.json. Методы: baseline (scaled_reference, poly_order=1, field_bounds_T=[0.295,0.40], time_bounds_s=[2e-6,None]), SVD rank=3. Метаданные (source_file, processing, freq_GHz=9.70794454, temperature_K=80.031) добавлены в CSV и JSON. Проверка spectra_cleaned.py → OK, код 0.

## Связи
- тип: [[Задача]]
- подзадачаОт: [[Очистка_и_срезы_PBIAn1_300719_s1_exp]]
