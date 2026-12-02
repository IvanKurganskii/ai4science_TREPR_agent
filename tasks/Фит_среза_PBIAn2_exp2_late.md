---
type: Задача
status: выполнена
---
# Фит среза PBIAn2_exp2_slice_late

Запрос пользователя: «Продолжи задачу с фитами Срез_PBIAn2_exp2_slice_max_fit и после фит среза этого спектра в поздний момент времени»

Готово, когда: фит позднего среза с гамильтонианом, зафиксированным по max-срезу, сохранён; четыре проверки → 0/passed; строка в CSV.
Не входит: изменение параметров гамильтониана.

## Контракт фита (зафиксирован до подбора)
- fit_id: `PBIAn2_300719s1_exp2_slice_late_v1`; конфиг `results/tables/fit_config_PBIAn2_exp2_late_v1.json`
- Срез: `results/spectra/slices/PBIAn2_300719s1_exp2_slice_late.csv` (mean по 30000–30243.75 нс, центр 30243.75 нс)
- Родительский 2D: `results/spectra/processed/cleaned_0c6023cd9276480a997662bb9679031f.csv`
- Частота 9.73843874 GHz, T = 79.963 K, модель high_j, базис xyz, harmonic 0, mesh 40
- Гамильтониан и ширины фиксированы по max-срезу v2: g = 2.011943616357732, D = 1093395128.230916 Hz, E = 117536251.76661108 Hz, gauss = 0.0012018756152549104 T, lorentz = 0, ham_strain = 0
- Свободны только населённости: pop_x, pop_y (pop_z — зависимая из суммы 1) → N_FREE = 2
- Старт населённостей: [0.10, 0.32, 0.58] — по сеточному МНК-разложению по трём базисным спектрам (r ≈ 0.931, R² ≈ 0.854)
- Нормировка: maxabs (та же, что в max-фите v2)
- Бюджеты: TPE 60 проб seed 42; COBYLA MaRS budget 200; refit 500 вызовов / 300 с
- Допуск доводки: improvement_atol = 0, improvement_rtol = 0.001

## План
1. TPE + COBYLA при фиксированном гамильтониане, новый fit_id.
2. Снимок `problem_1d.json` с `fit_normalization: maxabs`.
3. Четыре проверки: perturbation, refit, table, draw.
4. Строка в `results/tables/1d-fit_results.csv`, заметки, дневник.

## Итог

Выполнено. Фит `PBIAn2_300719s1_exp2_slice_late_v1`: `results/fits/1d/PBIAn2_300719s1_exp2_slice_late_v1/cobyla_xyz/cobyla_best_spectrum.npz`. Гамильтониан и ширины взяты из max-среза v2 без изменений (g=2.0119436, D=1093.395 МГц, E=117.536 МГц, gauss=12.0188 Гс); свободны только населённости [0.21532, 0.32915, 0.45553], N_FREE=2, loss_mse 0.013904, нормировка maxabs, масштаб 8.4983e-07. TPE 60 проб (40 с) + COBYLA MaRS budget 200 (45 с).

Четыре проверки — код 0 и `passed`: `checks/perturbation_v2.json` (r=0.93108, R²=0.85375, Q 88.505 ≤ 353.604); `checks/refit_v1.json` (`--normalization maxabs`, improvement 0.000155 ≤ 7.833, stable true, 500 вызовов, 48 с); `checks/table_v1.json` (строка 4 в `results/tables/1d-fit_results.csv`); `checks/draw_v1.json` (SVG 34616 байт, 1 панель). Рисунок проверен: подписи 280–400 мТ, Intensity (a.u.), легенда Experiment/Fit, кривые 594 и 175 сегментов.

Окно шума 0–1500 нс вместо 0–500 нс: срез интегрирован по 487.5 нс, проверке нужны три полных предсигнальных блока; сигнал начинается около 4750 нс, участок 0–1500 нс — шум (mean|S| ≈ 2e-4). Заметки: [[notes/Fit_PBIAn2_300719s1_exp2_slice_late_2026-11-20_v1.md]], [[notes/ПроверкаФита_PBIAn2_300719s1_exp2_slice_late_v1.md]].

## Связи
- тип: [[Задача]]
- подзадачаОт: [[tasks/Продолжить_фиты_PBIAn2_exp2.md]]
