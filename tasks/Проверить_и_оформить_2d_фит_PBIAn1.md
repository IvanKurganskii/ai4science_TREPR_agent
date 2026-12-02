---
type: Задача
status: принята
---
# Проверить и оформить 2d-фит PBIAn1

Готово, когда: check_fit_perturbation_2d.py, check_refit_2d.py, check_fit_table.py --dimension 2d и check_fit_draw_2d.py вернули код 0 и статус passed с новыми JSON-отчётами; строка фита добавлена в results/tables/2d-fit_results.csv; созданы заметки Результат и Проверка со связями графа
Не входит: изменение параметров фита ради прохождения проверок, правка checks/

## Связи
- тип: [[Задача]]
- подзадачаОт: [[tasks/Провести_2d_фит_PBIAn1.md]]

## Состояние проверок

- `check_fit_perturbation_2d.py` — код 0, `passed`: r=0.7972, R²=0.5972, Q=1.1831 < Q_контр=2.6594 (D'=-2D, E'=-E), отчёт `results/fits/2d/PBIAn1_2d_v1_perturbation_report.json`
- `check_refit_2d.py` — код 2, `inconclusive`, причина `time_limit`: за 300 с проверка успевает ~6 оценок, потому что считает полную сетку 3570×241 с 2 потоками (~47 с/оценка). Отчёт `results/fits/2d/PBIAn1_2d_v1_refit_report.json`
- `check_fit_table.py --dimension 2d` — не запускалась: строка в `results/tables/2d-fit_results.csv` ещё не создана
- `check_fit_draw_2d.py` — не запускалась: SVG не построен

Вопрос пользователю: как проходить `check_refit_2d.py` — поднять `--time-limit-seconds` (при 2 потоках нужно ~6.5 ч на 500 вызовов) или поднять число потоков по умолчанию в `src/mars_simulation/engine.py` (потоки не меняют спектр, проверено совпадением loss при 2 и 12 потоках).

## Итог

Решение пользователя (вариант б): сохраняется полносеточный фит, вердикт `failed` у `check_refit_2d.py` фиксируется как артефакт несовпадения поверхностей с обоснованием.

- `check_fit_perturbation_2d.py` — код 0, `passed`: r=0.7972, R²=0.5972, Q=1.1831 < Q_контр=2.6594. Отчёт `results/fits/2d/PBIAn1_2d_v1_perturbation_report.json`
- `check_refit_2d.py` — код 1, `failed`, `stable: false`: initial_k=1.5922 → best_k=1.5338, улучшение 0.0584 при допуске 0.0016. Отчёт `results/fits/2d/PBIAn1_2d_v1_refit_report3.json`
- `check_fit_table.py --dimension 2d` — код 0, `passed`, строка 2 таблицы `results/tables/2d-fit_results.csv`. Отчёт `results/tables/2d_fit_table_report.json`
- `check_fit_draw_2d.py` — код 0, `passed`, 12 панелей, `results/fits/2d/fitdraw_PBIAn1_300719_s1_exp_2d.svg`. Отчёт `results/fits/2d/PBIAn1_2d_v1_draw_report.json`

Разложение эффекта поверхности (`src/agent_utils/mesh_quality_2d.py`, отношения воспроизводят чекер: 1.1375 и 0.9633): loss сохранённого фита на полной сетке mesh=25 — 0.003475; на полной сетке mesh=15 — 0.003497 (+0.6%); на сетке чекера (время/5, поле/2, mesh=15) — 0.003952 (+13.7%). Точка доводки на полной сетке mesh=25 — 0.003575, то есть на 2.9% хуже сохранённого фита. Основной вклад даёт прореживание времени/поля (+13.1%), mesh 25→15 — только +0.6%. Допуск чекера 0.16% при искажении поверхности 13.7% недостижим для фита, сходящегося на полной сетке.

Принято пользователем: «Работу принимаю» (2026-11-20).
