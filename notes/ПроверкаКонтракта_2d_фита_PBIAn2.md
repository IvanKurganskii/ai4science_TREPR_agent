---
type: Проверка
---
# ПроверкаКонтракта_2d_фита_PBIAn2

Проверка контракта 2D-фита PBIAn2_2d_v1 до подбора. `tpe_search_2d.py --print-fit-config` читает `results/tables/fit_config_2d_PBIAn2_v1.json` без изменений: 7 свободных координат кинетики, базис xyz, нормировка maxabs, гамильтониан и уширения в контракте отсутствуют. `load_fixed_model` подтверждает перенос из 1D-фита PBIAn2_300719s1_exp2_slice_max_v2 (cobyla_xyz_v4): g=2.0119436, D=1093.395 МГц, E=117.536 МГц, gauss=12.0188 Гс, freq=9738438740 Гц, T=79.963 K, mesh=40, harmonic=0. Время начала 4962.5 нс и окно 4962.5–20000 нс обоснованы `src/agent_utils/time_zero_2d.py`.

## Связи
- тип: [[Проверка]]
- решает: [[tasks/Подготовить_контракт_2d_фита_PBIAn2.md]]
- реализованВ: [[results/tables/fit_config_2d_PBIAn2_v1.json]]
- реализованВ: [[results/tables/time_zero_PBIAn2_exp2.json]]
