---
type: Задача
status: принята
---
# Оценить доверительные интервалы фита среза PBIAn2_exp2_slice_max

Запрос пользователя: «Оцени доверительные интервалы для фита среза в максимуме PBIAn2»

Готово, когда: для сохранённого фита `PBIAn2_300719s1_exp2_slice_max_v2` (NPZ `results/fits/1d/PBIAn2_300719s1_exp2_slice_max_v2/cobyla_xyz_v4/cobyla_best_spectrum.npz`) выполнен бутстрэп остатков с параметрами g_iso, D, E, gauss, pop_x, pop_y; получена таблица 95 % процентильных интервалов, сохранён новый файл отчёта в каталоге фита; результат записан в задачу и дневник; `check_project_workflow.py` вернул код 0.
Не входит: повторный фит и изменение параметров, правка `results/tables/1d-fit_results.csv`, 2D-моделирование, физическая интерпретация параметров.

## План
1. Подготовить снимок параметров фита с границами.
2. Запустить бутстрэп остатков.
3. Проверить отчёт и записать результат.

## Итог

Бутстрэп остатков выполнен для фита `PBIAn2_300719s1_exp2_slice_max_v2` (NPZ `results/fits/1d/PBIAn2_300719s1_exp2_slice_max_v2/cobyla_xyz_v4/cobyla_best_spectrum.npz`) по срезу `results/spectra/slices/PBIAn2_300719s1_exp2_slice_max.csv`. Параметры и границы взяты из снимка `bootstrap_parameters.json`; свободные — g_iso, D, E, gauss, pop_x, pop_y (pop_z = 0, сумма населённостей 1). 100 повторов, бюджет 60, seed 42, нормировка maxabs, mesh 40. Отчёт: `results/fits/1d/PBIAn2_300719s1_exp2_slice_max_v2/bootstrap_parameters_bootstrap.json`; результат: [[notes/Бутстрэп_PBIAn2_300719s1_exp2_slice_max_v2.md]]; эксперимент: [[notes/БутстрэпОстатков_PBIAn2_300719s1_exp2_slice_max_v2.md]]. Проверено: интервалы конечны и упорядочены, `n_bootstrap=100`, `confidence=0.95`; `check_project_workflow.py` — см. запись дневника.

Принято пользователем: «Принимаю»

## Связи
- тип: [[Задача]]
