---
type: Задача
status: выполнена
---
# Увеличить границу gauss и сетку расчёта

Запрос пользователя: «гауссово уширение стоит увеличить. Давай увеличим границу до 10 мТл. Также сетка маленькая, вижу симуляционный шум. Увеличь сетку раза в 2. Сейчас всё это не делаем. Открой задачу, продолжим после сброса лимита токенов»

Готово, когда: в конфиге фита `PBIAn2_300719s1_exp2_slice_max` верхняя граница `gauss` = 0.01 Тл (10 мТл), `mesh` = 40; фит перезапущен с новым fit_id; четыре проверки (perturbation, refit, table, draw) → код 0 и `passed`; рисунок проверен.

Не входит: изменение нижней границы gauss, правка `checks/`, приёмка без слов пользователя.

## Параметры фита (зафиксированы до подбора)
- fit_id: `PBIAn2_300719s1_exp2_slice_max_v2`; конфиг `results/tables/fit_config_PBIAn2_exp2_max_v2.json`
- Срез: `results/spectra/slices/PBIAn2_300719s1_exp2_slice_max.csv` (mean по 5075–5125 нс, центр 5100 нс)
- Родительский 2D: `results/spectra/processed/cleaned_0c6023cd9276480a997662bb9679031f.csv`
- Частота 9.73843874 GHz, T = 79.963 K, модель high_j, базис xyz, ham_strain 0, lorentz 0
- Свободные: g_iso, D, E, gauss, pop_x (pop_y свободна, pop_z = 0 фиксирована, p_x+p_y = 1) → N_FREE = 5
- Границы: g [2.0, 2.12]; D [5e8, 3e9] Hz; E [0, 4e8] Hz при E <= D/3; gauss [1e-5, 0.01] T; pop_x/pop_y [0, 1]
- settings: harmonic 0, mesh 40
- Допуск доводки: improvement_atol = 0, improvement_rtol = 0.001 — тот же, что в `refit_v4` (tolerance 9.091 = 0.001·K); после неудачи не ослабляется
- Бюджеты: TPE 200 проб seed 42; COBYLA MaRS budget 400; refit 500 вызовов / 300 с

## План
1. Новый fit-config v2: `gauss` bounds [1e-5, 0.01] Тл, `mesh` 40; старый конфиг не менять.
2. TPE + COBYLA, новый fit_id.
3. Снимок `problem_1d.json` и четыре проверки (perturbation, refit, table, draw).
4. Строка в `results/tables/1d-fit_results.csv`, рисунок, дневник.

## Замечания
- В фите v1 `gauss` упирался в верхнюю границу 5e-4 Тл во всех кандидатах — расширение границы обосновано данными.
- `refit_v4` (v1) дал improvement 165.6 при допуске 9.09 (1.8 % > 0.1 %), `stable: false`; COBYLA в v1 завершился с `converged=0`.
- Проверки v1 выполнялись на разных кандидатах: perturbation на `cobyla_xyz_v3`, refit на `cobyla_xyz_v5`. В v2 все четыре проверки — на одном NPZ.
- `n_free_model` в CSV v1 = 5 (pop_z фиксирована), хотя в заметке родительской задачи указано 6; для v2 принято фактическое N_FREE = 5.
- Refit-спектр, пересчитанный из `best_parameters` (`cobyla_refit2`, loss 0.0016966), визуально почти совпадает с основным фитом — ожидаемо, параметры отличаются на ~1 %; проверить численно.
- `--initial` и `--tpe-results` в `cobyla_fit.py` применяют параметры некорректно (g_iso 2.032 вместо 2.012, E 40 МГц); обход — `src/utils/refit_spectrum_from_problem.py`.

## Остановка 2026-11-19 (бюджет эпизода + блокировка refit)

Причина остановки: превышен бюджет эпизода (длинные прогоны TPE 200 + COBYLA 400/600/1000/1500/800 и две проверки подряд без учёта лимита). Работа прекращена по указанию пользователя.

Состояние на момент остановки:
- Конфиг v2 создан и проверен: `results/tables/fit_config_PBIAn2_exp2_max_v2.json` (gauss [1e-5, 0.01] Тл, mesh 40) — требование запроса выполнено.
- Основной фит v2: `results/fits/1d/PBIAn2_300719s1_exp2_slice_max_v2/cobyla_xyz_v4/` (loss 0.00170206, gauss 1.2019e-3 Тл, N_FREE 5). Снимок `problem_1d.json` воспроизводит сохранённый спектр точно (отн. макс. расхождение 0.0).
- `check_fit_perturbation_1d.py` → `checks/perturbation_v1.json`: **passed** (r 0.9940, R² 0.9868, Q_original 96.618 <= Q_control 1307.603).
- `check_refit_1d.py` → `checks/refit_v1.json`: **failed** (initial_k 9335.106, best_k 8788.590, improvement 546.516 при допуске 9.335, relative 0.0585, stable false).
- Продолжение COBYLA из точки refit (`cobyla_xyz_v5`) ухудшило loss фитера (0.0017119 против 0.00170206) — точка refit не является улучшением в целевой функции фитера.
- table, draw, строка в `results/tables/1d-fit_results.csv`, дневник по подзадаче — не выполнены.

Причина блокировки (одна и та же для v1 и v2): расхождение целевых функций.
- Фитер минимизирует `normalized_mse` (`src/fit_utils/tpe_search.py`): независимая maxabs-нормировка модели и эксперимента, метрика масштабно-инвариантна.
- `check_refit_1d.py` минимизирует K при **фиксированном** калибровочном масштабе из снимка (8.106070e-06).
- Численно для точки v4: s_ls 8.036404e-06, rss_ls 0.059513, K_ls 9282.4; s_max 8.106070e-06, rss_max 0.059851, K_max 9335.1.
- Для точки refit: s_ls 8.100340e-06, rss_ls 0.056345, K_ls 8788.2; s_max 9.028329e-06, rss_max 0.115425, K_max 18003.2.
- То есть точка refit лучше по МНК-масштабу и хуже по maxabs-масштабу: проверка и фитер решают разные задачи. По `src/utils/REFIT_CHECKS.md` это нарушение контракта: «Основной подбор должен решать эту же задачу либо эквивалентную ей MSE при том же нормировании».

Вопрос пользователю: как согласовать цель фитера с проверкой — (а) подбирать при фиксированном калибровочном масштабе (maxabs сохранённой модели), (б) добавить в фитер режим objective с фиксированным масштабом, (в) иное решение. До ответа подбор не возобновляю.

## Возобновление 2026-11-20 (управляемая нормировка)

Инструменты обновлены: `check_refit_1d.py` принимает `--normalization maxabs|nnls|range` и пересчитывает коэффициент на каждой пробной модели по `src/fit_utils/normalization.py`; снимок хранит `fit_normalization` в корне.

Решение: режим `maxabs` — тот же, что применял основной фит (умолчание, в `cobyla_fit_config.json` поле `normalization` отсутствует, `scale` NPZ 8.106069642029087e-06). При maxabs K проверки пропорциональна `normalized_mse` фитера: `sum((exp - model*s)^2) = exp_max^2 * N * normalized_mse`, поэтому цель подбора и цель доводки совпадают.

Действия: новый снимок `problem_1d_maxabs.json` (параметры без изменений, добавлено `fit_normalization: maxabs`); старый `problem_1d.json` сохранён; повторно perturbation и refit на новом снимке, затем table, draw.

## Итог

Выполнено. Конфиг v2: `gauss` [1e-5, 0.01] Тл, `mesh` 40 (`results/tables/fit_config_PBIAn2_exp2_max_v2.json`). Итоговый фит — `results/fits/1d/PBIAn2_300719s1_exp2_slice_max_v2/cobyla_xyz_v4/cobyla_best_spectrum.npz`: g=2.0119436, D=1093.395 МГц, E=117.536 МГц (E/D=0.10750), gauss=12.0188 Гс, населённости [0.55127, 0.44873, 0.0], N_FREE=5, нормировка maxabs.

Четыре проверки — код 0 и `passed`: `checks/perturbation_v2.json` (r=0.99404, R²=0.98676, Q 96.618 ≤ 1307.603); `checks/refit_v2.json` (`--normalization maxabs`, improvement 0.0 ≤ 9.335, stable true, 500 вызовов, 65 с); `checks/table_v1.json` (строка в `results/tables/1d-fit_results.csv`); `checks/draw_v1.json` (SVG, 1 панель). Рисунок проверен: подписи осей, легенда Experiment/Fit, кривые 601 и 205 сегментов.

Согласование цели: снимок `problem_1d_maxabs.json` с `fit_normalization: maxabs`; при maxabs K проверки пропорциональна `normalized_mse` фитера, поэтому доводка и подбор решают одну задачу. Заметки: [[notes/Fit_PBIAn2_300719s1_exp2_slice_max_2026-11-20_v2.md]], [[notes/ПроверкаФита_PBIAn2_300719s1_exp2_slice_max_v2.md]].

## Связи
- тип: [[Задача]]
- подзадачаОт: [[tasks/Продолжить_фиты_PBIAn2_exp2.md]]
