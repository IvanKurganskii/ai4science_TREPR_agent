---
type: Задача
status: выполнена
---
# Фит среза PBIAn2_exp1 late

Готово, когда: 1D-фит среза `results/spectra/slices/PBIAn2_300719s1_exp1_slice_late.csv` сохранён в `results/fits/1d/<fit_id>/` (spectrum.csv, parameters.csv, parameters.json, NPZ, конфиг, SVG); четыре проверки → код 0 и `passed`; строка в `results/tables/1d-fit_results.csv`.
Не входит: max-срез, 2D-фит.

## Параметры фита (зафиксированы до подбора)
- Срез: `results/spectra/slices/PBIAn2_300719s1_exp1_slice_late.csv`, фактические отсчёты 30000–30487.5 нс (40 точек), mean, центр 30243.75 нс
- Родитель: `results/spectra/processed/cleaned_14b966aa14d04746a7cf00589b5249d4.csv`
- Частота 9.7380386 ГГц, температура 79.985 K
- Гамильтониан и ширины фиксированы из max-фита v3: g=2.0127148, D=1092.110 МГц, E=112.153 МГц, gauss=2.5647 Гс
- Свободны только p_x, p_y (p_z = 1−p_x−p_y) → N_FREE=2
- Нормировка maxabs; допуск доводки atol=0, rtol=0.001
- Окно шума 0–1500 нс (окно среза 487.5 нс требует ≥3 полных блоков)

## Итог
Фит `PBIAn2_300719s1_exp1_slice_late_v1`: населённости xyz [0.18539, 0.33847, 0.47614] при гамильтониане max-фита, N_FREE=2. K=311.488, Pearson r=0.91498, R²=0.78737. Четыре проверки → код 0, `passed`; строка 6 в `results/tables/1d-fit_results.csv`. Артефакты: `results/fits/1d/PBIAn2_300719s1_exp1_slice_late_v1/` (spectrum.csv, parameters.csv, parameters.json, cobyla/cobyla_best_spectrum.npz, fitdraw_*.svg, checks/*.json).

## Связи
- тип: [[Задача]]
- подзадачаОт: [[tasks/Фиты_1d_срезов_PBIAn2_exp1.md]]
