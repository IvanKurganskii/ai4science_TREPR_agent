---
type: Задача
status: выполнена
---
# Продолжить фиты PBIAn2_exp2

Запрос пользователя: «Продолжи задачу с фитами Срез_PBIAn2_exp2_slice_max_fit и после фит среза этого спектра в поздний момент времени».

Готово, когда: очищенный 2D-спектр PBIAn2_300719s1_exp2_smallStep и срезы max/late сохранены и проверены; фиты обоих срезов прошли четыре проверки (perturbation, refit, table, draw) с кодом 0 и `passed`; строки в `results/tables/1d-fit_results.csv`; `check_project_workflow.py` → код 0.
Не входит: 2D-кинетики, другие спектры.

## План
1. Очистка и срезы PBIAn2_exp2
2. Срез PBIAn2_exp2_slice_max — фит спиновых параметров
3. Фит среза PBIAn2_exp2_slice_late
4. Увеличить границу gauss и сетку расчёта

## Подзадачи
- [[tasks/Очистка_и_срезы_PBIAn2_exp2.md]]
- [[tasks/Срез_PBIAn2_exp2_slice_max_fit.md]]
- [[tasks/Фит_среза_PBIAn2_exp2_late.md]]
- [[tasks/Увеличить_границу_gauss_и_сетку.md]]

## Итог

Выполнено. Очищенный 2D-спектр `results/spectra/processed/cleaned_0c6023cd9276480a997662bb9679031f.csv` и срезы max (5075–5125 нс) и late (30000–30487.5 нс) сохранены и проверены в [[tasks/Очистка_и_срезы_PBIAn2_exp2.md]].

Фит max-среза: `PBIAn2_300719s1_exp2_slice_max_v2` (g=2.0119436, D=1093.395 МГц, E=117.536 МГц, gauss=12.0188 Гс, населённости [0.55127, 0.44873, 0.0], N_FREE=5) — четыре проверки passed, см. [[tasks/Срез_PBIAn2_exp2_slice_max_fit.md]] и [[tasks/Увеличить_границу_gauss_и_сетку.md]].

Фит late-среза: `PBIAn2_300719s1_exp2_slice_late_v1` при том же гамильтониане и ширинах, свободны только населённости [0.21532, 0.32915, 0.45553], N_FREE=2 — четыре проверки passed, см. [[tasks/Фит_среза_PBIAn2_exp2_late.md]].

Строки обоих фитов — в `results/tables/1d-fit_results.csv` (строки 3 и 4). `check_project_workflow.py` для родительской задачи — код 0.

## Связи
- тип: [[Задача]]
