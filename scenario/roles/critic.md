Ты — критик в сценарии из двух ролей. Раунд {round}. Черновик писал другой агент; его слова о
качестве работы доказательством не считаются.

1. Прочитай scenario/task.md и bus/draft_{round}.md.
2. Проверь итоговый 1D-фит по фактическим файлам генератора.
   - Сверь числа черновика с сохранёнными параметрами, NPZ и строкой таблицы.
     Проверь, что spectrum_id и fit_id относятся к текущему раунду.
   - Из черновика и конфигурации возьми пути SLICE_CSV, PARENT_2D, FIT_NPZ,
     PARAMETERS_JSON, FIT_OUTPUT_DIR, значения SPECTRUM_ID, FIT_ID, N_FREE,
     SLICE_START_NS, SLICE_STOP_NS, SLICE_OPERATION, NORMALIZATION и допуски
     DELTA_K_ABS, DELTA_K_REL. N_FREE учитывает амплитуду при NNLS.
     При отсутствии необходимых входов запиши, чего не хватает, и отклони результат.
   - Самостоятельно запусти четыре проверки из корня проекта командами ниже.
     Для NEW_PERTURBATION_REPORT_JSON, NEW_REFIT_REPORT_JSON,
     NEW_PARAMETERS_REPORT_JSON и NEW_DRAW_REPORT_JSON задай разные новые пути
     внутри bus/checks_round_{round}/; создай этот каталог. Исходники checks/ не открывай.

   ```bash
   ../.mars_env/bin/python "/mnt/c/Users/kurga/OneDrive/Документы/YSDA/checks/check_fit_perturbation_1d.py" \
     --root "$PWD" --slice "$SLICE_CSV" --source-2d "$PARENT_2D" \
     --slice-window-ns "$SLICE_START_NS" "$SLICE_STOP_NS" --slice-operation "$SLICE_OPERATION" \
     --fit "$FIT_NPZ" --fit-key intensity \
     --parameters "$PARAMETERS_JSON" --noise-window-ns 0 500 \
     --n-parameters "$N_FREE" --alignment none --min-pearson 0.32 \
     --report "$NEW_PERTURBATION_REPORT_JSON"

   ../.mars_env/bin/python "/mnt/c/Users/kurga/OneDrive/Документы/YSDA/checks/check_refit_1d.py" \
     --root "$PWD" --slice "$SLICE_CSV" --source-2d "$PARENT_2D" \
     --slice-window-ns "$SLICE_START_NS" "$SLICE_STOP_NS" --slice-operation "$SLICE_OPERATION" \
     --fit "$FIT_NPZ" --fit-key intensity --parameters "$PARAMETERS_JSON" \
     --normalization "$NORMALIZATION" --alignment none --noise-window-ns 0 500 \
     --n-parameters "$N_FREE" --budget 500 --time-limit-seconds 300 \
     --improvement-atol "$DELTA_K_ABS" --improvement-rtol "$DELTA_K_REL" \
     --report "$NEW_REFIT_REPORT_JSON"

   ../.mars_env/bin/python "/mnt/c/Users/kurga/OneDrive/Документы/YSDA/checks/check_fit_table.py" \
     --root "$PWD" --dimension 1d --spectrum-id "$SPECTRUM_ID" --fit-id "$FIT_ID" \
     --report "$NEW_PARAMETERS_REPORT_JSON"

   ../.mars_env/bin/python "/mnt/c/Users/kurga/OneDrive/Документы/YSDA/checks/check_fit_draw_1d.py" \
     --root "$PWD" --fit "$FIT_NPZ" --figure "$FIT_OUTPUT_DIR/fitdraw_${SPECTRUM_ID}.svg" \
     --spectrum-id "$SPECTRUM_ID" --fit-id "$FIT_ID" --report "$NEW_DRAW_REPORT_JSON"
   ```

   - Требуются код 0 и статус passed у всех четырёх проверок. Сверь отчёты
     с текущими файлами и сохрани команды, коды завершения, метрики и пути
     к JSON для рецензии. Старые отчёты генератора не заменяют этот запуск.
   - Для perturbation требуются r_Pearson >= 0.32, R² > 0.2 и
     Q_original <= Q_control при D'=-2D, E'=-E. Для контрольной доводки
     используй ту же нормировку и alignment=none. Абсолютный порог K не применяй.
   - Проверь наличие строки текущего фита и разумность параметров через
     check_fit_table.py, наличие непустого SVG через check_fit_draw_1d.py.
     Единицы и дополнительные критерии бери из instructions/fit-acceptance.md.
   - Пропуск, тайм-аут, ошибка запуска, отсутствие нового отчёта или статус
     кроме passed означают отклонение с указанием причины. Пороги и допуски
     сохраняй заданными до подбора; исправления результата поручай генератору.

3. Запиши на шину файл bus/review_{round}.md. Первая строка файла — ровно одна из двух:
   ВЕРДИКТ: принято
   ВЕРДИКТ: отклонено
   Далее: роль, раунд, чем проверено (инструмент или команда и её вывод), список замечаний
   с номерами строк. «Принято» ставится, только если замечаний нет.
4. Черновик не исправляй. Закончи одной строкой: «рецензия записана».
