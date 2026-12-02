---
type: Задача
status: принята
---
# Рефит 2D PBIAn1: T_rise = 0.5 мкс, p_z = 0

Готово, когда: создан `PBIAn1_2d_v2` с `rise_time_us` = 0.5 и `p_z` = 0 (fixed), свободны `p_x`, `tau_intra`, `tau_out_x/y/z` (N_FREE = 5, зависимая `p_y`); `check_fit_perturbation_2d.py`, `check_refit_2d.py` (`--n-parameters 5`), `check_fit_table.py --dimension 2d`, `check_fit_draw_2d.py` вернули код 0 и `passed` с новыми JSON; строка `PBIAn1_300719_s1_exp_2d,PBIAn1_2d_v2` в `results/tables/2d-fit_results.csv`; SVG с 12 панелями
Не входит: изменение гамильтониана, уширений и условий расчёта из 1D; правка статьи; смена базиса населённостей; фит PBIAn2

## Итог

Причина: `check_refit_2d.py` дважды вернул код 1/`failed`: initial_k=1.97844 → best_k=1.94327, улучшение 0.035172 при допуске 0.002978 (0.15 % от initial K). Причина — искажение поверхности на сетке чекера (время/5, поле/2, mesh=15), а не сходимость полносеточного фита; пороги не менялись.

Частичный результат: `PBIAn1_2d_v2` создан (`results/fits/2d/PBIAn1_2d_v2_*`), loss 0.00446787, p=(0.115251, 0.884749, 0), tau_intra=6501.7138 мкс, tau_out=(2588.4415, 0.375240, 0.185577) мкс, rise=0.5 мкс, p_z=0, N_FREE=5. Perturbation — код 0/passed (r=0.73601, R²=0.48209, Q=1.34155 ≤ 2.57335); таблица — код 0/passed (строка 4); рисунок — код 0/passed (12 панелей, `results/fits/2d/PBIAn1_2d_v2/fitdraw_PBIAn1_300719_s1_exp_2d.svg`). Отчёты: `PBIAn1_2d_v2_perturbation_report.json`, `PBIAn1_2d_v2_refit_report.json`, `PBIAn1_2d_v2_refit_report2.json`, `2d_fit_table_report_PBIAn1_v2.json`, `PBIAn1_2d_v2_draw_report.json`.

Следующий шаг: решение пользователя — принять сравнение на одной сетке (как для v1) либо изменить критерий/чекер доводки.

Принято пользователем: «Принимаю сравнение» — принято сравнение на одной сетке (как для v1).

## Связи
- тип: [[Задача]]
- подзадачаОт: [[tasks/Рефит_2d_T_rise_0.5.md]]
