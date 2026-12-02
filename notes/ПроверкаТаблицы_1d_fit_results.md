---
type: Проверка
---
# ПроверкаТаблицы_1d_fit_results

Проверка итогового состава сводной таблицы results/tables/1d-fit_results.csv: 3 строки данных, по одной на выполненный фит среза. check_fit_table.py запущен отдельно для каждой строки — PBIAn1_300719_s1_exp_slice_max_v5 (строка 2), PBIAn2_300719s1_exp2_slice_max_v2 (строка 3), PBIAn2_300719s1_exp2_slice_late_v1 (строка 4); все три вернули код 0 и статус passed, список ошибок пуст, SHA-256 таблицы d20549296740fe222438ad69f34cd55d99dfde521a813f2796abd6ca89dee893 одинаков во всех трёх отчётах. Срезы PBIAn2_300719s1_exp1_slice_max и PBIAn2_300719s1_exp1_slice_late остаются без фитов по решению пользователя, поэтому строк для них нет.

## Связи
- тип: [[Проверка]]
- решает: [[tasks/Агрегация_1d_fit_results.md]]
- реализованВ: [[results/tables/checks/table_agg_v1_PBIAn1_300719_s1_exp_slice_max_v5.json]]
- реализованВ: [[results/tables/checks/table_agg_v1_PBIAn2_300719s1_exp2_slice_max_v2.json]]
- реализованВ: [[results/tables/checks/table_agg_v1_PBIAn2_300719s1_exp2_slice_late_v1.json]]
