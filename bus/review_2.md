ВЕРДИКТ: принято

роль: критик
раунд: 2

## Чем проверено

Из корня проекта, `../.mars_env/bin/python`, новые отчёты в `bus/checks_round_2/`.
Входы взяты из `bus/draft_2.md` (строки 67–108) и `parameters.json` фитов.

### Max `PBIAn2_300719s1_exp1_slice_max_v3`

- `check_fit_perturbation_1d.py` (`--slice-window-ns 5075 5125 --slice-operation mean --fit-key intensity --noise-window-ns 0 500 --n-parameters 6 --alignment none --min-pearson 0.32`) → exit 0, `passed`; r=0.9931656199187587, R²=0.9831233912951485, Q_orig=85.84829511881446 ≤ Q_control=1045.8196111139066; `bus/checks_round_2/max_perturbation.json`.
- `check_refit_1d.py` (`--normalization maxabs --alignment none --noise-window-ns 0 500 --n-parameters 6 --budget 500 --time-limit-seconds 300 --improvement-atol 0 --improvement-rtol 0.001`) → exit 0, `passed`; initial_k=7369.929774807064 → best_k=7365.195476986894, improvement=4.734297820169559 ≤ tolerance=7.369929774807064, `stable=true`; `bus/checks_round_2/max_refit.json`.
- `check_fit_table.py --dimension 1d` → exit 0, `passed`, matching_rows=1, row_line=5; `bus/checks_round_2/max_table.json`.
- `check_fit_draw_1d.py` → exit 0, `passed`, n_panels=1, size_bytes=24596; `bus/checks_round_2/max_draw.json`.

### Late `PBIAn2_300719s1_exp1_slice_late_v1`

- `check_fit_perturbation_1d.py` с `--noise-window-ns 0 500` → exit 2, `invalid`, `Need at least three complete pretrigger blocks for this slice window`; `bus/checks_round_2/late_perturbation_0_500.json`.
- То же с `--noise-window-ns 0 1500` (заявленный вход, строки 96–98) → exit 0, `passed`; r=0.9149824778453665, R²=0.7873686658493215, Q_orig=17.64900918568848 ≤ Q_control=61.07911856187019; `bus/checks_round_2/late_perturbation.json`.
- `check_refit_1d.py` с `--noise-window-ns 0 500` → exit 2, `invalid`, та же причина; `bus/checks_round_2/late_refit_0_500.json`.
- То же с `--noise-window-ns 0 1500` → exit 0, `passed`; initial_k=311.4875252365163 → best_k=311.48216466387794, improvement=0.005360572638380745 ≤ tolerance=0.31148752523651635, `stable=true`; `bus/checks_round_2/late_refit.json`.
- `check_fit_table.py --dimension 1d` → exit 0, `passed`, matching_rows=1, row_line=6; `bus/checks_round_2/late_table.json`.
- `check_fit_draw_1d.py` → exit 0, `passed`, n_panels=1, size_bytes=24772; `bus/checks_round_2/late_draw.json`.

Буквальная команда с `--noise-window-ns 0 500` для late неприменима: чекер требует не менее трёх полных предлазерных блоков окна среза (487.5 нс), 0–1500 нс — минимальный подходящий интервал. Отклонение раскрыто в черновике (строки 53–60) и подтверждено сообщением чекера; для max окно 0–500 нс применимо и использовано.

## Сверка чисел

- Max: g=2.012714797576841, D=1092.1100897658195 МГц, E=112.1527672320613 МГц (E/D=0.1026936), gauss=2.564666788674279 Гс, px=0.5881685821852556, py=0.4118314178147445, pz=0.0, N_FREE=6, normalization=maxabs — совпадают с `parameters.json`, `parameters_meta.json`, NPZ и строкой 5 таблицы.
- Late: px=0.18539398486404665, py=0.3384663723312011, pz=0.4761396428047523, N_FREE=2 — совпадают с `parameters.json`, `parameters_meta.json`, NPZ и строкой 6 таблицы.
- `parameters.json` побайтово равен `checks/parameters_snapshot.json`: SHA256 max `d21e22e488877b09fd8878b4e075f9b3114196ffed3cc5676d58406ee3c93821`, late `5e4b74648895f163f26a83151c88430fe9bec88932bae381af855a895b8a0b78`; отчёты раунда 1 в каталогах фитов ссылаются на те же хеши.
- NPZ `intensity` и `spectrum.csv` `fit` совпадают (maxdiff 5.0e-12 и 4.1e-13); `experiment` и NPZ `experimental` — 4.7e-12 и 4.6e-13.
- Окна среза: max 5075–5125 нс (5 отсчётов), late 30000–30487.5 нс (40 отсчётов, центр 30243.75 нс) — совпадают с `Slice times` CSV и `parameters_meta.json`.
- `spectrum_id`/`fit_id` совпадают с файлами и строками 5–6; `fit_id` унаследован из раунда 1, поскольку численный фит не менялся (NPZ/spectrum.csv/таблица от 02:19–02:24, `parameters.json` от 02:43); черновик объясняет это в строках 45–46.
- Отчёты в каталогах фитов — от раунда 1 (02:20–02:26); новых отчётов генератора в каталогах нет, черновик раскрывает это в строках 48–51. Рецензия опирается на новые отчёты `bus/checks_round_2/`.

## Замечания

нет.
