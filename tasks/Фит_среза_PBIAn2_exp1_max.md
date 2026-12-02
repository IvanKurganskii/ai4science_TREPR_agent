---
type: Задача
status: выполнена
---
# Фит среза PBIAn2_exp1 max

Готово, когда: 1D-фит среза `results/spectra/slices/PBIAn2_300719s1_exp1_slice_max.csv` сохранён в `results/fits/1d/<fit_id>/` (spectrum.csv, parameters.csv, parameters.json, NPZ, конфиг, SVG); четыре проверки → код 0 и `passed`; строка в `results/tables/1d-fit_results.csv`.
Не входит: late-срез, 2D-фит.

## Параметры фита (зафиксированы до подбора)
- Срез: `results/spectra/slices/PBIAn2_300719s1_exp1_slice_max.csv`, окно 5075–5125 нс, mean, центр 5100 нс
- Родитель: `results/spectra/processed/cleaned_14b966aa14d04746a7cf00589b5249d4.csv`
- Частота 9.7380386 ГГц, температура 79.985 K
- Модель high_j, триплет S=1, изотропный g, базис xyz, mesh 40, harmonic 0
- Свободны: g, D, E, gauss, p_x, p_y (p_z = 1−p_x−p_y) → N_FREE=6
- Границы: g [2.0,2.12]; D [5e8,3e9] Гц; E [0,4e8] Гц; gauss [1e-5,0.01] T
- Нормировка maxabs; допуск доводки atol=0, rtol=0.001
- Старт из параметров exp2 (тот же образец): D≈1093 МГц, E≈117.5 МГц, g≈2.0119

## Итог
Фит `PBIAn2_300719s1_exp1_slice_max_v3`: g=2.0127148, D=1092.110 МГц, E=112.153 МГц (E/D=0.10269), gauss=2.5647 Гс, населённости xyz [0.58817, 0.41183, 0.0], N_FREE=6. K=7369.93, Pearson r=0.99317, R²=0.98312. Четыре проверки → код 0, `passed` (perturbation, refit, table, draw); строка 5 в `results/tables/1d-fit_results.csv`. Артефакты: `results/fits/1d/PBIAn2_300719s1_exp1_slice_max_v3/` (spectrum.csv, parameters.csv, parameters.json, cobyla/cobyla_best_spectrum.npz, fitdraw_*.svg, checks/*.json). Промежуточные v1/v2 сохранены.

## Связи
- тип: [[Задача]]
- подзадачаОт: [[tasks/Фиты_1d_срезов_PBIAn2_exp1.md]]
