ВЕРДИКТ: отклонено

роль: критик
раунд: 1

## Чем проверено

Из корня проекта, `../.mars_env/bin/python`, новые отчёты в `bus/checks_round_1/`.

### Max-фит `PBIAn2_300719s1_exp1_slice_max_v3`
- `check_fit_perturbation_1d.py` с `PARAMETERS_JSON=results/fits/1d/PBIAn2_300719s1_exp1_slice_max_v3/parameters.json` → exit 2, `invalid`, `Unknown or invalid problem fields` (`bus/checks_round_1/max_perturbation.json`).
- То же с `checks/parameters_snapshot.json` → exit 0, `passed`: r=0.9931656, R²=0.9831234, Q_orig=85.8483 ≤ Q_control=1045.8196 (`bus/checks_round_1/max_perturbation_snapshot.json`).
- `check_refit_1d.py` с `parameters.json` → exit 2, `invalid`, `Unknown or invalid problem fields` (`bus/checks_round_1/max_refit.json`).
- То же со снимком → exit 0, `passed`: initial_k=7369.9298 → best_k=7365.1955, improvement=4.7343 ≤ tolerance=7.3699, stable=true (`bus/checks_round_1/max_refit_snapshot.json`).
- `check_fit_table.py --dimension 1d` → exit 0, `passed`, row_line=5 (`bus/checks_round_1/max_table.json`).
- `check_fit_draw_1d.py` → exit 0, `passed`, 1 панель, size=24596 (`bus/checks_round_1/max_draw.json`).

### Late-фит `PBIAn2_300719s1_exp1_slice_late_v1`
- `check_fit_perturbation_1d.py` с `parameters.json` и `--noise-window-ns 0 500` → exit 2, `invalid`, `Need at least three complete pretrigger blocks for this slice window` (`bus/checks_round_1/late_perturbation.json`).
- То же со снимком и `--noise-window-ns 0 1500` → exit 0, `passed`: r=0.9149825, R²=0.7873687, Q_orig=17.6490 ≤ Q_control=61.0791 (`bus/checks_round_1/late_perturbation_snapshot.json`).
- `check_refit_1d.py` с `parameters.json` и `0 1500` → exit 2, `invalid`, `Unknown or invalid problem fields` (`bus/checks_round_1/late_refit.json`).
- То же со снимком и `0 1500` → exit 0, `passed`: initial_k=311.4875 → best_k=311.4822, improvement=0.00536 ≤ tolerance=0.31149, stable=true (`bus/checks_round_1/late_refit_snapshot.json`).
- `check_fit_table.py --dimension 1d` → exit 0, `passed`, row_line=6 (`bus/checks_round_1/late_table.json`).
- `check_fit_draw_1d.py` → exit 0, `passed`, 1 панель, size=24772 (`bus/checks_round_1/late_draw.json`).

## Замечания

1. Строка 35: `parameters.json` назван «совместимым с проверками». Фактически `check_fit_perturbation_1d.py` и `check_refit_1d.py` с этим файлом возвращают exit 2 / `invalid` («Unknown or invalid problem fields»). Обе проверки проходят только с `checks/parameters_snapshot.json`, который в черновике не указан как `PARAMETERS_JSON`. Заявленный вход непригоден.
2. Строка 45: утверждение «Для обоих фитов ... → код 0 и статус `passed`» верно только при подмене `PARAMETERS_JSON` на снимок; с заявленным `parameters.json` две из четырёх проверок не проходят. Черновик не фиксирует это различие.
3. Строка 28 (методическое): буквальная команда с `--noise-window-ns 0 500` для late-среза даёт `invalid` («Need at least three complete pretrigger blocks»); окно 0–1500 нс обосновано (окно среза 487.5 нс) и подтверждено, но отклонение от шаблона команды нужно оговаривать явно.

## Сверка чисел

- Max: D=1092.1100897658195 МГц, E=112.1527672320613 МГц, g=2.012714797576841, gauss=2.564666788674279 Гс, px=0.5881685821852556, py=0.4118314178147445, pz=0.0 — совпадают с `parameters.json`, NPZ и строкой 5 таблицы.
- Late: px=0.18539398486404665, py=0.3384663723312011, pz=0.4761396428047523 — совпадают с `parameters.json`, NPZ и строкой 6 таблицы.
- `spectrum_id`/`fit_id` текущего раунда: max — `PBIAn2_300719s1_exp1_slice_max` / `..._max_v3`; late — `..._late` / `..._late_v1`. В таблице ровно по одной строке (5 и 6).
- `N_FREE`: 6 и 2; при `maxabs` амплитуда не добавляется. Соответствует `n_parameters` в `parameters.json` и отчётам.
- Допуски: `atol=0`, `rtol=0.001`; effective tolerance 7.3699 и 0.31149.

## Итог

Фиты численно согласованы и проходят четыре проверки при использовании `checks/parameters_snapshot.json` и окна 0–1500 нс для late. Однако заявленный в черновике `parameters.json` не принимается perturbation/refit-проверками, а черновик называет его совместимым и не указывает фактический вход. Это замечание не позволяет поставить «принято».
