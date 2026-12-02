---
type: Задача
status: выполнена
---
# Очистка и срезы PBIAn1_300719_s1_exp

Запрос пользователя: «Задача: выбери сырой спектр, очисти его и получи нужные срезы по протоколу»

Готово, когда: очищенный 2D спектр в results/spectra/processed/ с кодом 0 проверки spectra_cleaned.py; срезы в results/spectra/slices/ с кодом 0 проверки spectra_sliced.py; метаданные заполнены; заметки графа и дневник обновлены.
Не входит: моделирование/фитирование срезов, интерпретация параметров.

## План
- Очистка_2D_PBIAn1_300719_s1_exp
- Срезы_PBIAn1_300719_s1_exp

## Итог
Обе подзадачи выполнены.
- Очистка_2D: очищенный 2D спектр results/spectra/processed/cleaned_bb0b395ba3b74a2f96e8f84892d8d28c.csv/.npz/.json (baseline scaled_reference poly_order=1, SVD rank=3), проверка spectra_cleaned.py → код 0.
- Срезы: срез по максимуму в results/spectra/slices/ (max 2390 нс) с метаданными, проверка spectra_sliced.py → код 0. Поздний срез (late 16050 нс) удалён по решению пользователя (2026-11-16).
Заметки графа: [[notes/НаборДанных_PBIAn1_exp_processed_bb0b395ba3b74a2f96e8f84892d8d28c.md]], [[notes/Срез_PBIAn1_300719_s1_exp_slice_max.md]].

## Связи
- тип: [[Задача]]
