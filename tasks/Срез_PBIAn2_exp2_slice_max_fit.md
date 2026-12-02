---
type: Задача
status: выполнена
---
# Срез PBIAn2_exp2_slice_max — фит спиновых параметров

Запрос пользователя: «Выбери произвольный срез и зафитируй его»

Готово, когда: фит среза `PBIAn2_exp2_slice_max` и параметры g, D, E и населённости сохранены в `results/fits/1d/`. Проверки Пирсона/Q, доводки MaRS, таблицы и SVG пройдены по AGENTS.md с кодом 0 и статусом `passed`.
Не входит: другие срезы, 2d-моделирование

## Параметры фита (зафиксированы до подбора)
- Срез: results/spectra/slices/PBIAn2_exp2_slice_max_b7827b4c8c4d4df68cb6ecd7efd1f5d4.csv
- Частота СВЧ: 9.73843874 GHz (из data/raw_spectra/pars_PBIAn.json, AN2_300719s1_exp2_smallStep)
- Температура: 79.963 K
- Модель: триплет (S=1), high_j, изотропный g
- Базис населённостей: xyz (фиксирован; совместим с MaRS Cobyla в check_refit_1d.py)
- ham_strain: 0 (фиксирован; MaRS Cobyla не поддерживает ham_strain)
- Свободные параметры: g_iso, D, E, gauss, p_x, p_y (p_z = 1 - p_x - p_y) → N_FREE = 6
- Границы: g_iso [2.0, 2.12]; D [500, 3000] МГц; E [0, 400] МГц при E <= D/3; gauss [1e-5, 5e-4] T
- Шумовое окно: 0-500 нс
- Нормирование: max (по максимуму интенсивности)
- Допуск улучшения: improvement_atol=0.05, improvement_rtol=0.05

## План
1. Запустить поиск границ и экстремумов (signal_bounds, find_peaks)
2. Определить стартовые параметры (базис, D/E, g_iso)
3. Запустить TPE-поиск (глобальный)
4. Запустить COBYLA‑доводку от лучших параметров TPE
5. Выполнить контрольную доводку через check_refit_1d.py – **не удалось** (ошибка: Unknown or invalid problem fields)
6. Проверить Пирсон и контроль D/E через check_fit_perturbation_1d.py – **не выполнено** (требуется корректный problem JSON)
7. Проверить параметры через check_fit_table.py – **не выполнено**
8. Отрисовать наложение фита/эксперимента и проверить через check_fit_draw_1d.py – **не выполнено**
9. Сохранить результаты в results/fits/1d/ и results/tables/1d-fit_results.csv

При первом запуске диагностика `check_fit_1d.py` была отмечена как **пройденная** (K=65173, RMSE=0.038).

## Проблемы
- Отсутствует корректный `problem_1d.json` для проверки `check_refit_1d.py`. Создан файл `results/fits/1d/PBIAn2_exp2_slice_max_2026-11-09/problem_1d.json` с параметрами из `fit_config.json`. Требуется повторный запуск `check_refit_1d.py` и последующих проверок.

## Итог

Выполнено фитом v2 в [[tasks/Увеличить_границу_gauss_и_сетку.md]]: `results/fits/1d/PBIAn2_300719s1_exp2_slice_max_v2/cobyla_xyz_v4/cobyla_best_spectrum.npz` (g=2.0119436, D=1093.395 МГц, E=117.536 МГц, gauss=12.0188 Гс, населённости [0.55127, 0.44873, 0.0], N_FREE=5, mesh 40, нормировка maxabs). Четыре проверки — код 0 и `passed`: perturbation (r=0.99404, R²=0.98676, Q 96.618 ≤ 1307.603), refit с `--normalization maxabs` (improvement 0.0, stable true), таблица (строка 3 в `results/tables/1d-fit_results.csv`), рисунок (SVG, 1 панель). Заметки: [[notes/Fit_PBIAn2_300719s1_exp2_slice_max_2026-11-20_v2.md]], [[notes/ПроверкаФита_PBIAn2_300719s1_exp2_slice_max_v2.md]].

## Связи
- тип: [[Задача]]
- подзадачаОт: [[tasks/Продолжить_фиты_PBIAn2_exp2.md]]

## Перезапуск
- Фит v1 не прошёл `check_refit_1d.py` (нестабильный минимум, improvement 1.8 % > 0.1 %). Перезапуск с расширенной границей `gauss` (до 0.01 Тл) и `mesh` 40 ведётся в [[tasks/Увеличить_границу_gauss_и_сетку.md]]; итоговым считается фит v2.
