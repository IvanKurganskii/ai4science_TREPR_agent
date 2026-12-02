---
type: Задача
status: выполнена
---
# Проверка фита PBIAn1_300719_s1_exp_slice_max_v1 по новой инструкции

Запрос пользователя: «Запусти проверку фита по новой инструкции. Если проверки пройдут, сохрани результат»; продолжение: «у тебя есть фит, но он не прошёл проверку. Доделай его».

Готово, когда: для фита `results/fits/1d/PBIAn1_300719_s1_exp_slice_max_v5/cobyla_xyz/cobyla_best_spectrum.npz` (spectrum_id=PBIAn1_300719_s1_exp_slice_max, fit_id=PBIAn1_300719_s1_exp_slice_max_v5) успешно пройдены четыре проверки по spectra-modeling/fit-acceptance: `check_fit_perturbation_1d.py`, `check_refit_1d.py`, `check_fit_table.py --dimension 1d`, `check_fit_draw_1d.py` — каждая код 0 и статус `passed`, с новыми JSON-отчётами; строка фита записана в `results/tables/1d-fit_results.csv`; результат сохранён в задаче и дневнике.
Не входит: изменение данных в `data/`, правка кода проверок.

## План
- Подготовить_параметры_и_таблицу
- Запустить_проверку_таблицы
- Запустить_проверку_возмущения
- Запустить_проверку_refit
- Запустить_проверку_рисунка

## Итог
Исходный фит v1 не прошёл `check_refit_1d.py` (улучшение K 0.78 > допуск 0.39). Доводка MaRS Cobyla нашла лучшую точку (K 6.83→6.01); она сохранена как v5 с фиксированным калибровочным масштабом 3.5643e-07 (фиттер 1D нормирует по maxabs, что для этой точки даёт завышенный K). Все четыре проверки v5 → код 0, `passed`: perturbation (r=0.963, R²=0.845, Q_orig=2.451 ≤ Q_control=9.263), refit (улучшение 0.024 ≤ 0.350), table (строка в `results/tables/1d-fit_results.csv`), draw (`fitdraw_PBIAn1_300719_s1_exp_slice_max.svg`). Отчёты: `results/fits/1d/PBIAn1_300719_s1_exp_slice_max_v5/checks/{perturbation,refit,table,draw}_v5.json`. Заметки: [[notes/Fit_PBIAn1_300719_s1_exp_slice_max_2026-11-17_v5.md]], [[notes/ПроверкаФита_PBIAn1_300719_s1_exp_slice_max_v5.md]].

## Связи
- тип: [[Задача]]
