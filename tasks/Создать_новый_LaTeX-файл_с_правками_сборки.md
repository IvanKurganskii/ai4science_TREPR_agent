---
type: Задача
status: выполнена
---
# Создать новый LaTeX-файл с правками сборки

Готово, когда: `reports/fits/fits_report_v2.tex` существует; `diff` с `fits_report.tex` показывает только добавленную строку `\DeclareUnicodeCharacter{2212}` и пять замен `\includesvg[width=\linewidth]{` → `\includesvg[width=\linewidth,inkscapelatex=false]{`; исходный файл не изменён (совпадает по SHA256 с прежним).
Не входит: правка содержания, чисел, структуры; изменение `fits_report.tex`.

## Итог

Создан `reports/fits/fits_report_v2.tex` копированием `fits_report.tex`. `diff` даёт ровно 6 изменений: добавлена строка `\DeclareUnicodeCharacter{2212}{\ensuremath{-}}` после `inputenc` и пять замен `\includesvg[width=\linewidth]{` → `\includesvg[width=\linewidth,inkscapelatex=false]{`. Исходный `fits_report.tex` не изменён: `sha256sum -c` — OK.

## Связи
- тип: [[Задача]]
- подзадачаОт: [[tasks/Собрать_PDF_статьи_из_нового_LaTeX-файла.md]]
