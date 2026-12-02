---
type: Проверка
---
# ПроверкаФита_PBIAn1_300719_s1_exp_2d_2d_v2

Проверка 2D-фита PBIAn1_2d_v2 по четырём обязательным критериям. Perturbation — код 0, passed: r=0.73601, R²=0.48209, Q_orig=1.34155 ≤ Q_control=2.57335 (D'=-2D, E'=-E). Таблица — код 0, passed, строка 4 в `results/tables/2d-fit_results.csv`. Рисунок — код 0, passed, 12 панелей, `results/fits/2d/PBIAn1_2d_v2/fitdraw_PBIAn1_300719_s1_exp_2d.svg`. Доводка MaRS Cobyla — код 1, failed дважды (отчёты `PBIAn1_2d_v2_refit_report.json` и `..._report2.json`): initial_k=1.97844 → best_k=1.94327, улучшение 0.035172 при допуске 0.002978 (0.15 % от initial K). Причина — искажение поверхности на сетке чекера (время/5, поле/2, mesh=15), а не сходимость полносеточного фита; пороги не менялись.

## Связи
- тип: [[Проверка]]
- решает: [[tasks/Рефит_2d_PBIAn1_T_rise_0.5.md]]
- реализованВ: [[results/fits/2d/PBIAn1_2d_v2_perturbation_report.json]]
- реализованВ: [[results/fits/2d/PBIAn1_2d_v2_refit_report.json]]
- реализованВ: [[results/tables/2d_fit_table_report_PBIAn1_v2.json]]
- реализованВ: [[results/fits/2d/PBIAn1_2d_v2_draw_report.json]]
