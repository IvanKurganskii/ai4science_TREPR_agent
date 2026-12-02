роль: генератор
раунд: 1
основано на: scenario/task.md, AGENTS.md, index.md, instructions/workflow.md, instructions/knowledge-graph.md, instructions/ontology-context.md, instructions/fit-slice.md, instructions/fit-acceptance.md, instructions/spectra-modeling.md, instructions/fit-drawing.md, instructions/files-and-tools.md, src/fit_utils/README.md, results/spectra/slices/PBIAn2_300719s1_exp1_slice_{max,late}.csv, results/spectra/processed/cleaned_14b966aa14d04746a7cf00589b5249d4.{csv,json}, results/tables/1d-fit_results.csv, results/fits/1d/PBIAn2_300719s1_exp2_slice_{max_v2,late_v1}/*

# 1D-фиты срезов PBIAn2_300719s1_exp1: max и late

## Что сделано

Получены параметры 1D-фитов двух готовых срезов PBIAn2_300719s1_exp1. Очистка, новые срезы и 2D-фит не выполнялись.

Стартовая гипотеза взята из уже принятого фита того же образца (exp2): D≈1093 МГц, E≈117.5 МГц, g≈2.0119, базис xyz. Детекторы `signal_bounds.py` и `find_peaks.py` подтвердили совпадение наблюдаемых особенностей с каноническими полями X/Y (0.332/0.3585 T и 0.3225/0.3715 T). Подбор: TPE → COBYLA (MaRS-совместимый контракт), нормировка maxabs, mesh 40, harmonic 0.

### Max-срез (`PBIAn2_300719s1_exp1_slice_max_v3`)

- Окно 5075–5125 нс, операция mean, центр 5100 нс; частота 9.7380386 ГГц, T=79.985 K.
- Свободны g, D, E, gauss, p_x, p_y (p_z = 1−p_x−p_y), N_FREE=6.
- g = 2.0127148; D = 1092.110 МГц; E = 112.153 МГц (E/D = 0.10269); gauss = 2.5647 Гс (2.5647e-4 T); населённости xyz [0.58817, 0.41183, 0.0].
- K = 7369.93; Pearson r = 0.99317; R² = 0.98312; Q_orig = 85.85 ≤ Q_control = 1045.82.
- Доводка MaRS Cobyla: 7369.93 → 7365.20, улучшение 4.73 при допуске 7.37.

### Late-срез (`PBIAn2_300719s1_exp1_slice_late_v1`)

- Фактические отсчёты 30000–30487.5 нс (40 точек), mean, центр 30243.75 нс. Номинальное окно задачи 30000–30500 нс; чекер требует точного совпадения с отсчётами, поэтому использован фактический диапазон.
- Гамильтониан и ширины зафиксированы из max-фита; свободны только p_x, p_y (p_z = 1−p_x−p_y), N_FREE=2.
- Населённости xyz [0.18539, 0.33847, 0.47614].
- K = 311.488; Pearson r = 0.91498; R² = 0.78737; Q_orig = 17.65 ≤ Q_control = 61.08.
- Доводка: 311.488 → 311.482, улучшение 0.0054 при допуске 0.311.
- Окно шума 0–1500 нс: окно среза 487.5 нс требует ≥3 полных блоков в предлазерном интервале (0–500 нс недостаточно).

## Сохранённые артефакты

Для каждого фита каталог `results/fits/1d/<fit_id>/`:
- `spectrum.csv` — `field_G,experiment,fit` на исходной сетке 2800–4000 Гс (241 точка), перед заголовком `# metadata: {...}` с spectrum_id, fit_id, параметрами, базисом, условиями, источником, окном среза, нормировкой и масштабом;
- `parameters.csv` — `parameter,value,unit` со всеми параметрами модели и эксперимента, включая фиксированные, частоту, температуру, базис и окно;
- `parameters.json` — значения с единицами и идентификаторами плюс полный снимок (simulation, calibration, variables, relations, n_parameters), совместимый с проверками;
- `cobyla/cobyla_best_spectrum.npz` — итоговый NPZ (ключ `intensity` в масштабе эксперимента);
- `fit_config.json` — конфигурация подбора;
- `fitdraw_<spectrum_id>.svg` — наложение эксперимента и фита;
- `checks/{perturbation,refit,table,draw}_*.json` — отчёты четырёх проверок.

Промежуточные версии max-фита (v1, v2) сохранены; в сводной таблице и заметках фигурирует только итоговая v3.

## Проверки

Для обоих фитов `check_fit_perturbation_1d.py`, `check_refit_1d.py`, `check_fit_table.py --dimension 1d`, `check_fit_draw_1d.py` → код 0 и статус `passed`, новые JSON-отчёты. Строки добавлены в `results/tables/1d-fit_results.csv` (строки 5 и 6). `check_project_workflow.py` для родительской задачи → код 0.

## Записи проекта

- Задачи: `tasks/Фиты_1d_срезов_PBIAn2_exp1.md` (выполнена), `tasks/Фит_среза_PBIAn2_exp1_max.md`, `tasks/Фит_среза_PBIAn2_exp1_late.md` (выполнены).
- Заметки: `notes/Fit_PBIAn2_300719s1_exp1_slice_max_2026-12-03_v3.md`, `notes/Fit_PBIAn2_300719s1_exp1_slice_late_2026-12-03_v1.md`, `notes/ПроверкаФита_PBIAn2_300719s1_exp1_slice_max_v3.md`, `notes/ПроверкаФита_PBIAn2_300719s1_exp1_slice_late_v1.md`.
- Дневник: запись от 2026-12-03.

## Ограничения

- Гамильтониан late-фита наследован из max-фита (совместный подбор не выполнялся); это соответствует порядку моделирования «сначала спиновые параметры, затем населённости».
- Ширина линии max-фита (2.56 Гс) заметно уже, чем у exp2 (12.0 Гс); это результат подбора на данных exp1, а не перенос параметра.
- Физическая интерпретация параметров и 2D-кинетика в задачу не входили.
