---
type: Задача
status: выполнена
---
# Фиты 1d срезов PBIAn2_exp1

Запрос пользователя: «Получить параметры 1D-фитов двух готовых срезов PBIAn2_exp1: в максимуме сигнала и на поздних задержках.»

Готово, когда: для срезов `PBIAn2_300719s1_exp1_slice_max` и `PBIAn2_300719s1_exp1_slice_late` созданы каталоги `results/fits/1d/<fit_id>/` с `spectrum.csv` (field_G,experiment,fit + `# metadata:`), `parameters.csv`, `parameters.json` (полный снимок), NPZ, конфигурацией подбора, `fitdraw_<spectrum_id>.svg`; для каждого фита четыре проверки (`check_fit_perturbation_1d.py`, `check_refit_1d.py`, `check_fit_table.py --dimension 1d`, `check_fit_draw_1d.py`) дают код 0 и `passed` с новыми JSON-отчётами; строки обоих фитов добавлены в `results/tables/1d-fit_results.csv`; `check_project_workflow.py` → код 0.
Не входит: очистка 2D, получение новых срезов, 2D-фит, физическая интерпретация.

## План
1. Фит среза PBIAn2_exp1 max — спиновые параметры и населённости
2. Фит среза PBIAn2_exp1 late — населённости при фиксированном гамильтониане

## Подзадачи
- [[tasks/Фит_среза_PBIAn2_exp1_max.md]]
- [[tasks/Фит_среза_PBIAn2_exp1_late.md]]

## Итог
Оба среза PBIAn2_300719s1_exp1 отфитированы. Max: `PBIAn2_300719s1_exp1_slice_max_v3` (g=2.0127148, D=1092.110 МГц, E=112.153 МГц, gauss=2.5647 Гс, населённости [0.58817, 0.41183, 0.0], N_FREE=6, r=0.99317, R²=0.98312). Late: `PBIAn2_300719s1_exp1_slice_late_v1` (населённости [0.18539, 0.33847, 0.47614] при том же гамильтониане, N_FREE=2, r=0.91498, R²=0.78737). Для обоих фитов четыре проверки → код 0, `passed`; строки 5 и 6 в `results/tables/1d-fit_results.csv`. Каталоги фитов содержат spectrum.csv, parameters.csv, parameters.json, NPZ, конфиг и SVG.

## Связи
- тип: [[Задача]]

## Правка после ревью раунда 1 (2026-12-03)

Замечание критика: `parameters.json` не принимался `check_fit_perturbation_1d.py` и
`check_refit_1d.py` (exit 2, `invalid`, `Unknown or invalid problem fields`); проверки
проходили только с `checks/parameters_snapshot.json`.

Причина: проверки читают файл `--parameters` как объект `Problem` и допускают только
поля `model, dimension, objective, simulation, calibration, variables, relations,
constraints, fit_normalization, normalization_reference`. Ключи `spectrum_id`,
`fit_id`, `units`, `n_parameters`, `slice` дают `set(value) - allowed` и отказ.

Что сделано в обоих каталогах фитов:
- `parameters.json` заменён на снимок в формате проверок (побайтово равен
  `checks/parameters_snapshot.json`; SHA256 max `d21e22e4…`, late `5e4b7464…`);
- прежний документ с идентификаторами, единицами и происхождением среза сохранён
  без потерь как `parameters_meta.json` и дополнен ссылкой на снимок и его SHA256;
- численные значения, NPZ, `spectrum.csv`, `parameters.csv`, SVG и строки 5–6
  сводной таблицы не менялись, поэтому `fit_id` сохранён.

Проверка схемы: `Problem(json, "1d")` из `paper/Supporting Material/checks/fit_refinement.py`
принимает оба новых `parameters.json` (6 и 2 переменные, `maxabs`, 1 связь).
