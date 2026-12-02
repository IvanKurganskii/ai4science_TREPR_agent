роль: генератор
раунд: 2
основано на: AGENTS.md, scenario/task.md, bus/review_1.md, bus/draft_1.md, index.md, instructions/workflow.md, instructions/knowledge-graph.md, instructions/ontology-context.md, instructions/fit-slice.md, instructions/fit-acceptance.md, instructions/spectra-modeling.md, instructions/fit-drawing.md, instructions/files-and-tools.md, src/utils/PERTURBATION_CHECKS.md, src/utils/REFIT_CHECKS.md, src/fit_utils/README.md, paper/Supporting Material/checks/fit_refinement.py, results/fits/1d/PBIAn2_300719s1_exp1_slice_{max_v3,late_v1}/*, results/tables/1d-fit_results.csv

# 1D-фиты срезов PBIAn2_300719s1_exp1: max и late (раунд 2)

## 1. Что исправлено по замечаниям критика

### Замечание 1 и 2: `parameters.json` не был входом проверок

Причина установлена по коду проверки, а не подбором: `Problem.__init__`
(`paper/Supporting Material/checks/fit_refinement.py`, строка 127) принимает только
поля `model, dimension, objective, simulation, calibration, variables, relations,
constraints, fit_normalization, normalization_reference`. Любой другой ключ верхнего
уровня даёт `set(value) - allowed` → `CheckError("Unknown or invalid problem fields")`.
В прежнем `parameters.json` лишними были `spectrum_id`, `fit_id`, `units`,
`n_parameters`, `slice` — отсюда exit 2 у обеих проверок.

Исправление в обоих каталогах фитов:

| Файл | Содержимое |
|---|---|
| `parameters.json` | снимок в формате проверок, побайтово равен `checks/parameters_snapshot.json` |
| `parameters_meta.json` | прежний документ без потерь: `spectrum_id`, `fit_id`, `units`, `n_parameters`, `slice`, плюс `checker_parameters_file` и `checker_parameters_sha256` |
| `parameters.csv` | без изменений: `parameter,value,unit` со всеми параметрами, частотой, температурой, базисом и окном среза |

SHA256 новых `parameters.json`:
- max: `d21e22e488877b09fd8878b4e075f9b3114196ffed3cc5676d58406ee3c93821`
- late: `5e4b74648895f163f26a83151c88430fe9bec88932bae381af855a895b8a0b78`

Это ровно те хеши, что стоят в `inputs_sha256` отчётов `checks/perturbation_*.json`
и `checks/refit_*.json` в каталогах фитов: содержимое входа не изменилось, изменилось
только имя файла, на который указывает `--parameters`.

Схемная проверка (не проектная проверка, а вызов конструктора из копии кода проверки):

```
Problem(json.loads(parameters.json), "1d")
max  -> OK, variables=6, normalization=maxabs, relations=1
late -> OK, variables=2, normalization=maxabs, relations=1
```

Численные значения в `parameters.json` и `parameters_meta.json` совпадают поле в поле
(`simulation`, `calibration`, `variables`, `relations`, `fit_normalization` — расхождений 0).
NPZ, `spectrum.csv`, `parameters.csv`, SVG и строки 5–6 сводной таблицы не менялись,
поэтому `fit_id` сохранён: исправлена раскладка метаданных, а не фит.

Оговорка о границах раунда: по условию сценария четыре проектные проверки в этом
раунде не перезапускались. Отчёты в каталогах фитов получены с файлом того же
содержимого; при повторном запуске с `parameters.json` отличается только ключ пути
в `inputs_sha256`, вердикт — тот же.

### Замечание 3: отклонение от шаблона команды для late

Отклонение одно и относится только к late-срезу: `--noise-window-ns 0 1500` вместо
`0 500`. Обоснование арифметическое, а не подгонкой: окно среза 30000–30487.5 нс
составляет 487.5 нс, проверка требует не менее трёх полных предлазерных блоков
такой длины; интервал 0–500 нс содержит один блок, 0–1500 нс — три (1462.5 нс).
Тот же интервал передан и в `check_refit_1d.py`. Для max-среза (окно 50 нс)
шаблонное окно 0–500 нс достаточно и не менялось.

## 2. Фактический вход проверок

Все команды — из корня проекта, `../.mars_env/bin/python`. `PARAMETERS_JSON` —
именно `parameters.json` каталога фита.

### Max: `PBIAn2_300719s1_exp1_slice_max_v3`

```
SLICE_CSV=results/spectra/slices/PBIAn2_300719s1_exp1_slice_max.csv
PARENT_2D=results/spectra/processed/cleaned_14b966aa14d04746a7cf00589b5249d4.csv
FIT_NPZ=results/fits/1d/PBIAn2_300719s1_exp1_slice_max_v3/cobyla/cobyla_best_spectrum.npz
PARAMETERS_JSON=results/fits/1d/PBIAn2_300719s1_exp1_slice_max_v3/parameters.json
SLICE_START_NS=5075; SLICE_STOP_NS=5125; SLICE_OPERATION=mean; N_FREE=6
```

- `check_fit_perturbation_1d.py`: `--slice-window-ns 5075 5125 --slice-operation mean
  --fit-key intensity --noise-window-ns 0 500 --n-parameters 6 --alignment none
  --min-pearson 0.32`.
- `check_refit_1d.py`: `--normalization maxabs --alignment none --noise-window-ns 0 500
  --n-parameters 6 --budget 500 --time-limit-seconds 300 --improvement-atol 0
  --improvement-rtol 0.001`.
- `check_fit_table.py --dimension 1d` → строка 5.
- `check_fit_draw_1d.py --fit "$FIT_NPZ" --figure results/fits/1d/PBIAn2_300719s1_exp1_slice_max_v3/fitdraw_PBIAn2_300719s1_exp1_slice_max.svg --spectrum-id PBIAn2_300719s1_exp1_slice_max --fit-id PBIAn2_300719s1_exp1_slice_max_v3`.

### Late: `PBIAn2_300719s1_exp1_slice_late_v1`

```
SLICE_CSV=results/spectra/slices/PBIAn2_300719s1_exp1_slice_late.csv
PARENT_2D=results/spectra/processed/cleaned_14b966aa14d04746a7cf00589b5249d4.csv
FIT_NPZ=results/fits/1d/PBIAn2_300719s1_exp1_slice_late_v1/cobyla/cobyla_best_spectrum.npz
PARAMETERS_JSON=results/fits/1d/PBIAn2_300719s1_exp1_slice_late_v1/parameters.json
SLICE_START_NS=30000; SLICE_STOP_NS=30487.5; SLICE_OPERATION=mean; N_FREE=2
```

- `check_fit_perturbation_1d.py`: `--slice-window-ns 30000 30487.5 --slice-operation mean
  --fit-key intensity --noise-window-ns 0 1500 --n-parameters 2 --alignment none
  --min-pearson 0.32`.
- `check_refit_1d.py`: `--normalization maxabs --alignment none --noise-window-ns 0 1500
  --n-parameters 2 --budget 500 --time-limit-seconds 300 --improvement-atol 0
  --improvement-rtol 0.001`.
- `check_fit_table.py --dimension 1d` → строка 6.
- `check_fit_draw_1d.py --fit "$FIT_NPZ" --figure results/fits/1d/PBIAn2_300719s1_exp1_slice_late_v1/fitdraw_PBIAn2_300719s1_exp1_slice_late.svg --spectrum-id PBIAn2_300719s1_exp1_slice_late --fit-id PBIAn2_300719s1_exp1_slice_late_v1`.

Окно среза late — фактический диапазон отсчётов 30000–30487.5 нс (40 точек, `mean`,
центр 30243.75 нс), а не номинальные 30000–30500 нс из таблицы задачи: проверка
требует точного совпадения с отсчётами среза. Номинальное окно сохранено в
`parameters_meta.json` как `slice.nominal_window_ns`.

## 3. Результаты фитов

### Max (`PBIAn2_300719s1_exp1_slice_max_v3`)

- Окно 5075–5125 нс, `mean`, центр 5100 нс; частота 9.7380386 ГГц, T = 79.985 K, mesh 40, harmonic 0.
- Свободны g, D, E, gauss, p_x, p_y (p_z = 1 − p_x − p_y), N_FREE = 6, нормировка `maxabs`.
- g = 2.012714797576841; D = 1092.1100897658195 МГц; E = 112.1527672320613 МГц (E/D = 0.10269); gauss = 2.564666788674279 Гс; населённости xyz [0.5881685821852556, 0.4118314178147445, 0.0].
- K = 7369.9298; Pearson r = 0.9931656; R² = 0.9831234; Q_orig = 85.8483 ≤ Q_control = 1045.8196.
- Доводка MaRS Cobyla: 7369.9298 → 7365.1955, улучшение 4.7343 при допуске 7.3699, `stable=true`.

### Late (`PBIAn2_300719s1_exp1_slice_late_v1`)

- Гамильтониан и ширины зафиксированы из max-фита; свободны только p_x, p_y, N_FREE = 2.
- Населённости xyz [0.18539398486404665, 0.3384663723312011, 0.4761396428047523].
- K = 311.4875; Pearson r = 0.9149825; R² = 0.7873687; Q_orig = 17.6490 ≤ Q_control = 61.0791.
- Доводка: 311.4875 → 311.4822, улучшение 0.00536 при допуске 0.31149, `stable=true`.

## 4. Артефакты

`results/fits/1d/<fit_id>/`: `spectrum.csv` (`field_G,experiment,fit`, 241 точка,
2800–4000 Гс, `# metadata: {...}` с spectrum_id, fit_id, параметрами, базисом,
условиями, источником, окном среза, нормировкой и масштабом), `parameters.csv`,
`parameters.json` (снимок проверок), `parameters_meta.json` (идентификаторы и единицы),
`cobyla/cobyla_best_spectrum.npz` (ключ `intensity`), `fit_config.json`,
`fitdraw_<spectrum_id>.svg`, `checks/{perturbation,refit,table,draw}_*.json`.

Сводная таблица `results/tables/1d-fit_results.csv`: строка 5 — max, строка 6 — late;
значения совпадают с `parameters.json`, `parameters_meta.json` и NPZ.

## 5. Ограничения

- Гамильтониан late-фита наследован из max-фита; совместный подбор не выполнялся.
- Ширина линии max-фита 2.56 Гс заметно уже, чем у exp2 (12.0 Гс); это результат
  подбора на данных exp1, а не перенос параметра.
- Четыре проектные проверки в этом раунде не перезапускались (условие сценария);
  проверено только соответствие схеме `Problem` и неизменность содержимого входа.
- Физическая интерпретация параметров и 2D-кинетика в задачу не входили.
