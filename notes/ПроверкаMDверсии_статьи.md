---
type: Проверка
status: passed
---
# Проверка MD-версии статьи для правок

Создан `reports/paper/paper_v2.md` — Markdown-копия текущей версии статьи,
собранная из `reports/paper/paper.tex` (а не из прежнего `paper.md`, в котором
не хватало нескольких предложений раздела Method). 217 строк, 23 160 символов.

- Разделы: Abstract, Introduction, Problem statement, Related work, Method,
  Verification, Experiment (Spin Hamiltonians, Triplet kinetics, Comparison with
  related dyads), Limitations, Conclusion, Reproducibility — все заголовки на месте.
- Abstract и Conclusion оставлены пустыми (`*(to be written)*`) для авторского
  текста; Related work помечен как недоступный.
- Рисунки не вставлены: подписи Figure 1–6 приведены текстом, изображения
  остаются в `paper.pdf`. Таблицы 1–4 перенесены в pipe-таблицы.
- Проверка разметки: 0 вхождений `\texttt`, `\paragraph`, `\cite`, `\ref`,
  `\begin`, `\item`, `\_` и `~`; 3 блочные формулы (`$$` × 6), все inline-`$`
  парные; во всех таблицах одинаковое число колонок в блоке.
- Кириллицы в тексте нет (кроме служебного HTML-комментария в начале файла);
  имя автора набрано латиницей.
- Числа сверены с `results/tables/1d-fit_results.csv` и
  `results/tables/2d-fit_results.csv`: D = 1234/1093/1093 МГц,
  E = 124/118/118 МГц, g = 2.0116/2.0119, ширины 1.00/12.02 Гс,
  населённости и времена совпадают после округления (2 и 1 знак).
- Все 10 ключей цитирования (`[@...]`) определены в `paper.bib`, отсутствующих нет.

## Связи
- тип: [[Проверка]]
- решает: [[tasks/Подготовить_MD-версию_статьи_для_правок.md]]
