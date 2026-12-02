//
# Общий комментарий вне конкурса

Фит действительно получился достаточно плохого качества. В реальную публикацию такое бы, конечно не пропустил. Только вот Гусь на такой задаче съедает суточный лимит быстрее, чем получает что-то стоящее. Поэтому просить его довести всё до идеала было невозможно в условиях нашего курса. С прожориливостью Гуся ещё разбираюсь. Буду благодарен советам, как это можно победить

Те детали оформления, которые Вы оба отметили, всегда были мои слабым местом. Особенно тяжело их заметить, когда не сам пишешь статью. Про тот же заголовок -- вычитывал текст. На заголовки забыл посмотреть
//

# Ответ рецензенту 1

**1. Related work.** Спасибо за замечание. Заголовок остался после удаления текста, дублировавшего введение и раздел 6.3. Удалим его и поправим нумерацию.

**2–3. Доводка и интервалы.** Кинетику подбирали по всей 2D-карте в выбранном окне. Доводка снизила $K$ на прореженной сетке, но на полной исходные фиты лучше. Исправим статус PBIAn1 в табл. 4. Бутстрэп пока не завершён. Интервалы по гессиану оценим для определяемых параметров при фиксированных параметрах первого этапа.

Неразрешённые времена обозначим в табл. 2 как `Inf` и поясним в подписи. Короткие времена округлим до целых мкс, точные значения для воспроизводимости приведём в СИ.

**4–5. Нарастание сигнала.** Для PBIAn2 0,05 мкс — около четырёх шагов дискретизации. Эта оценка описывает начальную ступеньку. В фите PBIAn1 параметр тоже есть, хотя в таблице стоит прочерк. Отметим оба времени как неразрешённые. В дополнительных прогонах фиксировали $t_{\mathrm{rise}}=0.5$ мкс и $p_z=0$.

# Ответ рецензенту 2

**1. Related work.** We will remove the leftover heading and keep the comparison with related dyads in the discussion.

**2 (Q3). Control refit.** For PBIAn1, $K$ fell from 1.5922 to 1.5338 on the checker grid. On the full grid, the same points give 1.3998 and 1.4401, reversing the ranking as for PBIAn2. This is why we retained the original fits. We will correct the PBIAn1 status to `failed` (500-call run) and distinguish the checker verdict from the grid comparison.

**3 (Q2). Long loss times.** We will mark $x$ for PBIAn1 and $x,y$ for PBIAn2 as unresolved (`Inf`) in Table 2 and give the simulation values in the Supporting Material. The loss under the proposed upper bound remains untested.

**4. Rise time.** The additional fits held the rise time fixed at 0.5 µs. We will mark both rise times as unresolved pending a fit with a justified lower bound.

**5 (Q4). Covariance.** The interpretation rests on shared ZFS and polarization features. Residual baseline error in PBIAn1 may affect the differences in $D$ and $E/D$, which we will report as point estimates. We have no validated covariance estimate. A 2D estimate would be conditional on the Hamiltonian and linewidth fixed in the first stage.

**6. Triplet formation.** The $xyz$ fits reproduce the early polarization with populations defined in the molecular frame. In PBIAn2, for example, the low-field $X$ and $Z$ features are both emissive. Conventional $S$–$T_0$ RP-ISC predicts opposite signs at these features for either sign of $D$. The signs rule out this RP-ISC mechanism and identify spin–orbit-mediated ISC. Charge-transfer evidence supports SOCT-ISC. [Dance et al.](https://doi.org/10.1021/jp800561g) [Rehmat et al.](https://doi.org/10.1002/chem.202005285)

The early slices at the signal maxima constrain population differences. Subtracting the common $p_z$ component from the 2D populations and renormalizing gives $(0.872,0.128,0)$ for PBIAn1 and $(0.567,0.433,0)$ for PBIAn2. The early slices and 2D fits thus agree that $z$ is the least populated sublevel. The 2D model retains the common component because it can affect the subsequent kinetics.

**7 (Q1). Tables 1 and 2.** We will link the tables and specify the times. The field slices were taken at 2.39 µs for PBIAn1 and 5.10 and 30.2 µs for PBIAn2. The 2D populations initialize the model at 2.15 and 4.9625 µs on the experimental time axis, respectively.

**8. Metrics.** We will define $K$ in Section 5 as the residual variance, with $N-p$ degrees of freedom, divided by the variance of the detrended pre-trigger noise. $Q=\sqrt{K}$. The control uses $D'=-2D$ and $E'=-E$ with the other parameters and calibration fixed. The checks in Table 4 use different grids.

**9. Figures 5 and 6.** We will keep one figure per dyad so the kinetics and spectra can be read together. The captions will explain their common calibration and separate vertical limits. Each trace combines several transitions. The Supporting Material provides arrays for calculating residuals.

**10. Triplet lifetime.** Even at 80 K, some sublevel loss times are around 2 µs, more than an order of magnitude shorter than the 139 µs ensemble lifetime from nanosecond transient absorption of PBI-2-An in room-temperature solution [7]. Cooling and vitrification generally favour a longer overall lifetime. Section 6.3 will explain this comparison [1, 2, 7] and how loss from individual sublevels and relaxation between them may shape the optical decay.

**11. Stretched decay.** We agree that averaging over orientations with substantially different $T_1$ can yield a stretched decay. Pulsed EPR phase-memory decays are a familiar example. In our TREPR data, we saw no clear indication of stretching, so we used a common, orientation-independent $T_1$ scale with detailed balance. The full-map fit accounts for overlapping signals from neighbouring orientations through orientational averaging and finite linewidths.

**12. Late polarization.** The late PBIAn2 slice retains absorption and emission. We will describe how its nonequilibrium polarization can evolve through partial spin–lattice relaxation and sublevel-selective loss. The uphill return to the charge-separated state makes repeated SOCT-ISC implausible at 80 K [7]. Delayed recombination and spin diffusion remain possible.
