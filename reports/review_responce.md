# Ответы рецензентам

Источники чисел: `results/fits/2d/PBIAn1_2d_v1_refit_report3.json`,
`results/fits/2d/PBIAn2_2d_v1_refit_report.json`, запись дневника 2026-11-20
(пересчёт `src/agent_utils/mesh_quality_2d.py`).

## 1. Контрольная доводка (stationarity check): K на обеих сетках

Рецензент просит для PBIAn1 то же, что для PBIAn2: K на обеих сетках.

| Величина | PBIAn1 | PBIAn2 |
|---|---|---|
| K сохранённого фита, полная сетка | **1.3998** (mesh=25) | 7602.66 (mesh=40) |
| K сохранённого фита, сетка чекера (t/5, f/2, mesh=15) | **1.5922** | 9545.65 |
| K точки доводки, сетка чекера | **1.5338** | 7948.24 |
| K точки доводки, полная сетка | **1.4401** | 8828.98 |
| выигрыш доводки на сетке чекера | 3.7 % | 16.7 % |
| изменение на полной сетке | +2.9 % (хуже) | +16.1 % (хуже) |
| искажение поверхности сеткой чекера | 13.7 % | 25.6 % |

Разложение для PBIAn1 (loss): полная mesh=25 — 0.003475; mesh=15 — 0.003497
(+0.6 %); сетка чекера — 0.003952 (+13.7 %). Прореживание время/поле даёт
13.0 %, mesh 25→15 — 0.6 %. Отношения воспроизводят чекер: 1.5922/1.3998 =
1.1375, 1.5338/1.5922 = 0.9633.

Вывод: доводка отыгрывает 3.7 % из 13.7 % искажения (около четверти артефакта),
на полной сетке точка доводки хуже сохранённого фита на 2.9 %. Ранжирование
переворачивается так же, как у PBIAn2; выигрыш меньше искажения. Вердикт
`failed` для PBIAn1 — артефакт сетки, а не лучшее физическое решение.

**Нестыковка в статье.** В Table 4 у PBIAn1 стоит `refit: status inconclusive`,
но числа той же строки (1.59 → 1.53) взяты из `refit_report3.json`, где статус
`failed` (improvement 0.0584 при допуске 0.0016). `inconclusive` — более ранний
прогон, прерванный лимитом 300 с. Метку нужно исправить.

### Черновик ответа (EN)

> We agree that by our own criterion the control refinement is a blocking check,
> and that Section 8 quantified the grid effect only for PBIAn2. The
> recalculation with `mesh_quality_2d.py` had in fact been performed for PBIAn1
> as well; it was omitted from the manuscript. We now report K on both grids for
> both fits (Table 4 and Section 8).
>
> For PBIAn1, evaluating the stored fit on the checker grid raises K from 1.3998
> to 1.5922 (+13.7 %; 13.0 % from the time/field decimation, 0.6 % from
> `mesh` 25→15). COBYLA recovers 3.7 % of this 13.7 %, i.e. about a quarter of
> the artefact, and on the full grid the recovered point is 2.9 % worse than the
> stored fit (1.4401 vs 1.3998). The ranking therefore inverts in the same way as
> for PBIAn2, and the gain is smaller than the distortion. We conclude that the
> `failed` verdict for PBIAn1 is likewise a grid artefact, not evidence of a
> better physical solution.
>
> We also correct Table 4: the PBIAn1 refinement status is `failed`, not
> `inconclusive`. The `inconclusive` entry came from an earlier run terminated by
> the 300 s limit; the final run (500 calls, 116 s) completed and returned
> `failed` (K_initial 1.5922 → K_best 1.5338, improvement 0.0584 against a
> tolerance of 0.0016). The K values in Table 4 were already taken from that
> final run; only the status label was stale.
>
> We do not claim that the fit is stationary. The check is local and bounded
> (500 calls) and cannot prove a global optimum; this remains in Limitations
> (items 5 and 8).

## 2. Отсутствие раздела «Related work»

Заголовок раздела 3 остался после удаления дублирующего текста (он повторял
Введение и п. 6.3). Заголовок удаляется, нумерация разделов исправляется.

### Черновик ответа (EN)

> The heading was left over from an earlier version whose content duplicated the
> Introduction and Section 6.3; the text was removed, the heading was not. We
> have deleted the empty heading and renumbered the sections. The literature
> comparison itself is in Section 6.3 and is unchanged.

## 3. Достоверность кинетических параметров (Table 2)

Ответ совпадает с п. 1: статус доводки исправляется на `failed`, причина
количественно разложена (13.7 % искажения против 3.7 % выигрыша, смена знака на
полной сетке). Дополнительно: контроль локальный и ограничен 500 вызовами, он
не доказывает глобальный оптимум; это уже записано в Limitations, пп. 5 и 8.
Формулировку п. 5 предлагается уточнить: «контрольная доводка не различает фит и
артефакт сетки», а не «не подтверждает стационарность».

### Черновик ответа (EN)

> The reliability of the kinetic parameters is limited by the local, bounded
> nature of the check (500 calls), not by a demonstrated defect of the fit. The
> quantitative decomposition in Section 8 shows that the refinement gain is a
> quarter of the grid artefact and changes sign on the full grid. We have
> reworded Limitation 5 accordingly and kept the statement that the reported
> times are not proven to be global optima.

## 4. Правки статьи

1. Table 4: `inconclusive` → `failed` для PBIAn1; добавить строки K на полной
   сетке для обоих фитов.
2. Section 8: заменить «For PBIAn1 the refinement report is `inconclusive`» на
   разложение с числами.
3. Limitations п. 5: переформулировать (см. п. 3).
4. Удалить пустой заголовок раздела 3, исправить нумерацию.
