---
type: Задача
status: принята
---
# Рефит 2D PBIAn2: T_rise = 0.5 мкс, p_z = 0

Готово, когда: создан `PBIAn2_2d_v2` с `rise_time_us` = 0.5 и `p_z` = 0 (fixed), свободны `p_x`, `tau_intra`, `tau_out_x/y/z` (N_FREE = 5, зависимая `p_y`); `check_fit_perturbation_2d.py`, `check_refit_2d.py` (`--n-parameters 5`), `check_fit_table.py --dimension 2d`, `check_fit_draw_2d.py` вернули код 0 и `passed` с новыми JSON; строка `PBIAn2_300719s1_exp2,PBIAn2_2d_v2` в `results/tables/2d-fit_results.csv`; SVG с 12 панелями
Не входит: изменение гамильтониана, уширений и условий расчёта из 1D; правка статьи; смена базиса населённостей; фит PBIAn1

## Итог

Причина: `check_refit_2d.py` дважды вернул код 1/`failed`: initial_k=3260.98 → best_k=3247.13, улучшение 13.846 при допуске 3.262 (0.1 % от initial K). Причина — искажение поверхности на сетке чекера (время/5, поле/2, mesh=15), а не сходимость полносеточного фита; пороги не менялись.

Частичный результат: `PBIAn2_2d_v2` создан (`results/fits/2d/PBIAn2_2d_v2_*`), loss 0.00133347, p=(0.062744, 0.937256, 0), tau_intra=333.3967 мкс, tau_out=(9.852832, 0.716343, 0.100019) мкс, rise=0.5 мкс, p_z=0, N_FREE=5. Perturbation — код 0/passed (r=0.90362, R²=0.81419, Q=59.4374 ≤ 213.907); таблица — код 0/passed (строка 5); рисунок — код 0/passed (12 панелей, `results/fits/2d/PBIAn2_2d_v2/fitdraw_PBIAn2_300719s1_exp2.svg`). Отчёты: `PBIAn2_2d_v2_perturbation_report.json`, `PBIAn2_2d_v2_refit_report.json`, `PBIAn2_2d_v2_refit_report2.json`, `2d_fit_table_report_PBIAn2_v2.json`, `PBIAn2_2d_v2_draw_report.json`.

Следующий шаг: решение пользователя — принять сравнение на одной сетке (как для v1) либо изменить критерий/чекер доводки.

Принято пользователем: «Принимаю сравнение» — принято сравнение на одной сетке (как для v1).

## Связи
- тип: [[Задача]]
- подзадачаОт: [[tasks/Рефит_2d_T_rise_0.5.md]]
