---
type: Проверка
---
# ПроверкаПодбора_2d_фита_PBIAn2

Проверка результата ступенчатого подбора PBIAn2_2d_v1. Все три ступени завершились кодом 0: TPE-1000 на 151×151 — loss 0.00018003; COBYLA-1000 на 301×301 — 0.00016778; COBYLA-100 на полной сетке 1204×601 — 0.00017047. Артефакты `results/fits/2d/PBIAn2_2d_v1_{report,params,spectrum,fit_config}` сохранены; N_FREE=7, нормировка maxabs (scale=0.243727), базис xyz. Сверка `PBIAn2_2d_v1_params.json` с контрактом 1D-фита v4: g, D, E, gauss, lorentz, ham_strain, freq, temperature, mesh=40, harmonic=0 совпадают.

## Связи
- тип: [[Проверка]]
- решает: [[tasks/Подобрать_кинетику_2d_фита_PBIAn2.md]]
- реализованВ: [[results/fits/2d/PBIAn2_2d_v1_report.json]]
- реализованВ: [[results/fits/2d/PBIAn2_2d_v1_params.json]]
