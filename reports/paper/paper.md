# Spin Hamiltonian and Triplet Kinetics of Perylenebisimide Donor-Acceptor Dyads from Time-Resolved EPR

I. V. Кurganskii, ITC SB RAS, Novosibirsk, Russia

## Abstract

A photoexcited triplet can retain energy after its spin polarization fades. 
Here we use time-resolved electron paramagnetic resonance at 80 K to probe triplet 
formation and decay in two perylenebisimide donor–acceptor dyads, PBI-2-An and PBI-Bis-2-An. 
Their spectra support triplet localization on perylenebisimide and are consistent 
with formation by spin–orbit charge-transfer intersystem crossing. 
Kinetic fits suggest that some spin sublevels decay within 0.8–3.2 μs, 
whereas others remain populated beyond the 20 μs observation window. 
The overall triplet lifetime at 80 K remains unresolved, but this spread in decay rates 
suggests that the 139 μs lifetime reported for PBI-2-An in room-temperature solution may 
reflect the combined decay of several sublevels.

## Introduction

A triplet is a molecular battery. Its key role in modern technologies is to store photoexcitation energy, 
as the lifetime of a photoexcited triplet state is typically several orders of magnitude longer than that of an excited singlet state. 
This property has enabled the use of triplet states in applications such as photocatalysis, photodynamic therapy, and photon upconversion. 
Two factors are essential for these applications: a high triplet quantum yield upon photoexcitation and a long triplet lifetime. 
However, designing new molecules with long-lived triplet states requires not only knowledge of their quantum yields and lifetimes, 
but also an understanding of the mechanisms governing their formation and decay.

An important mechanism for generating long-lived triplet states in donor–acceptor (D–A) molecules is spin–orbit charge-transfer intersystem 
crossing (SOCT-ISC). Its key feature is that strong spin–orbit coupling between the singlet charge-transfer state and the resulting triplet 
state does not necessarily imply equally strong coupling between this triplet and the singlet ground state. Thus, efficient triplet formation 
can be achieved without a corresponding enhancement of its decay. This distinguishes SOCT-ISC from conventional spin–orbit-induced intersystem 
crossing (SO-ISC), which does not involve charge transfer. In the latter case, spin–orbit coupling may mix the triplet state with both its 
excited singlet precursor and the singlet ground state, thereby facilitating both its formation and decay when the corresponding couplings 
are sufficiently strong [@Tait2023].

As its name suggests, SOCT-ISC involves a transition from a charge-transfer (CT) state to a triplet state localized on either the donor 
or the acceptor. For this process to be efficient, the electronic orbitals of the donor and acceptor should have sufficient overlap, while a 
near-orthogonal arrangement of their molecular planes often favors strong spin–orbit coupling between the states. Such a configuration can 
substantially enhance the efficiency of SOCT-ISC [@Tait2023].

Another ISC mechanism operating in D–A molecules is the so-called radical-pair intersystem crossing (RP-ISC). In this case, triplet formation is 
induced not by spin–orbit coupling, but by mixing between the closely spaced $|S\rangle$ and $|T_0\rangle$ sublevels of the charge-transfer state. 
This mechanism requires the exchange interaction ($J$) and hyperfine interactions to be of comparable magnitude. To satisfy this condition, 
the donor and acceptor must be separated by a relatively large distance [@Forbes2013].

An important tool for studying these processes is time-resolved electron paramagnetic resonance (TREPR) spectroscopy. This technique can 
detect transient paramagnetic states of molecules on timescales ranging from 100 ns to 10 ms [@Forbes2013]. It relies on detecting the 
absorption or emission of microwave radiation by a sample placed in the static magnetic field of a spectrometer. The magnetic field lifts 
the degeneracy of states with different spin projections along the field direction through the Zeeman interaction. Microwave radiation at 
resonance, when its photon energy matches the energy separation between the spin levels, induces transitions between them, with intensities 
proportional to the initial population differences. As a result, TREPR provides information on the parameters of the spin Hamiltonian 
(through the magnetic fields at which transitions are observed), the populations of spin sublevels, and their evolution over time. 
Importantly, non-equilibrium (non-Boltzmann) sublevel populations carry information about the selection rules and, indirectly, about 
the processes preceding the formation of the paramagnetic species.

For triplet states, SO-ISC and SOCT-ISC share an important feature: the triplet sublevel populations they produce depend on molecular 
geometry and, consequently, on the orientation of the molecule and its associated spin interactions relative to the magnetic field. 
One such interaction is zero-field splitting (ZFS), which, in organic molecules, arises from the magnetic dipolar interaction between 
the two unpaired electrons of the triplet. Since these mechanisms are not experimentally distinguishable in this respect, the sublevel 
populations are conventionally specified in the eigenbasis of the ZFS Hamiltonian [@Forbes2013; @Tait2023].

In contrast, the selection rules governing RP-ISC are always associated with the $|T_0\rangle$ state defined by the spin Hamiltonian in 
the spectrometer's magnetic field. Consequently, the resulting triplet polarization pattern is always described as either AEEAAE (for $D>0$) 
or EAAEEA (for $D<0$) [@Forbes2013; @Tait2023]. Here, $D$ is a parameter of the traceless zero-field-splitting tensor, with the corresponding 
Hamiltonian given by

$$
H_{\mathrm{ZFS}}=D(S_Z^2-2/3)+E(S_X^2-S_Y^2).
$$

Beyond the mechanisms of triplet formation, triplet decay is also governed by its own selection rules. Both radiative and nonradiative 
transitions from the triplet state to the singlet ground state are spin-forbidden and can be enabled by spin–orbit coupling. However, in 
molecules composed mainly of light atoms, spin–orbit coupling is generally weak, and molecular vibrations can play an important role in 
facilitating these transitions through spin–vibronic coupling. Such coupling involves the modulation of electronic interactions by nuclear 
motion and can substantially enhance otherwise weak triplet decay pathways. Accordingly, identifying the molecular vibrational modes that 
contribute most strongly to triplet decay may provide a route towards selectively suppressing these pathways and extending 
the triplet lifetime [@Strzelczyk2024].

## Problem statement

We analyse time-resolved EPR (TREPR) spectra of two perylenebisimide
donor--acceptor dyads, `PBI-2-An` and `PBI-Bis-2-An`, measured at
80~K in a glassy solvent. The goal is to extract, from the same data set,
(i) the triplet spin Hamiltonian~[@Forbes2013; @Tait2023] parameters --- the zero-field splitting
$D$, $E$, the isotropic $g$ factor and the inhomogeneous linewidth --- and
(ii) the populations of the triplet sublevels together with their decay
and spin--lattice relaxation times. The two stages are coupled: the
Hamiltonian and the broadening obtained from one-dimensional field slices
are fixed in the two-dimensional kinetic fit, so that only populations and
times are varied.

## Related work

% Intentionally left empty: no access to a complete literature survey.

## Method
The TREPR data for two D--A dyads were processed: PBI-2-An and
PBI-Bis-2-An (structures in Fig.~1). In what follows the samples are
labelled `PBIAn1` and `PBIAn2` after their data files.

Simulations were performed in MaRS~[@Samsonenko2026] with the
rhombic Hamiltonian

$$
\hat H = \mu_B\,\mathbf{B}\cdot\mathbf{g}\cdot\hat{\mathbf{S}}
        + D\left(\hat S_z^2-\tfrac{1}{3}S(S+1)\right)
        + E\left(\hat S_x^2-\hat S_y^2\right),
$$

In the work we adhered to the convention: $D\neq0$,
$0\le E/D<1/3$, and $D$ and $E$ have the same sign when $E\neq0$; tables
list moduli.

The population basis is `xyz` (molecular axes), sublevel
losses are described by $\tau_{\text{out},x,y,z}$, and intra-triplet
relaxation by $\tau_{\text{intra}}$, which plays the role of $T_1$ in the
two-dimensional fit (`eigen` basis).

Slices were obtained by integrating the cleaned maps over a time window:
PBIAn1 --- 2380--2400~ns (slice at 2390~ns); PBIAn2 --- 5075--5125~ns
(slice at 5100~ns, ``max'') and 30000--30487.5~ns (``late''). For PBIAn2
both slices were fitted with the same Hamiltonian: in the ``late'' fit only
populations varied ($n_{\text{free}}=2$), in the ``max'' fit $g$, $D$, $E$,
the width and the populations varied ($n_{\text{free}}=5$). For PBIAn1
$g$, $D$, $E$, the width, $p_x$ and $p_y$ varied ($n_{\text{free}}=6$).
The fit conditions and quality metrics of all slices and of both
two-dimensional fits are collected in Tables S2 and S3 (Supplementary
Information).

The two-dimensional fit uses the Hamiltonian and broadening fixed in the
first stage; only populations and times vary ($n_{\text{free}}=7$). The
signal model is [@Hors1979]

$$
S(B,t)=S_0(B)\,&\Big[p_x e^{-t/\tau_{\mathrm{out},x}}
+p_y e^{-t/\tau_{\mathrm{out},y}}\\
&+p_z e^{-t/\tau_{\mathrm{out},z}}\Big]\,
e^{-t/\tau_{\mathrm{intra}}}\Big(1-e^{-t/t_{\mathrm{rise}}}\Big),
$$

where $S_0(B)$ is the triplet spectrum and $t$ is counted from
`time\_zero`.


## Verification

All three slice fits passed the mandatory checks with exit code~0 and
status `passed`: `check\_fit\_perturbation\_1d.py` (control
$D'=-2D$, $E'=-E$), `check\_refit\_1d.py` (MaRS COBYLA, 500 calls),
`check\_fit\_table.py` and `check\_fit\_draw\_1d.py`. The
refinement changed the objective from $K:6.0084$ to $5.9843$ for PBIAn1,
from $9335.1057$ to $9335.1057$ for PBIAn2 max (already stationary) and
from $7833.0729$ to $7833.0728$ for the late slice.

For the two-dimensional fits the control model with $D'=-2D$, $E'=-E$
loses to the original in both cases ($Q<Q_{\text{ctrl}}$), so the sign and
magnitude of the zero-field splitting are determined by the data rather
than by the fit. The description quality is markedly higher for PBIAn2
($R^2=0.976$ versus $0.597$), consistent with its larger linewidth: a
smoother spectrum is easier to describe with an isotropic $g$ and Gaussian
broadening.

Numerical values of all checks are collected in Table 4 (Section Reproducibility).

## Experiment

### Spin Hamiltonians

*Spin Hamiltonian parameters from the slice fits. $D$, $E$ in MHz;
$g$ dimensionless; width Gaussian, in G.*

| Parameter | PBIAn1 (max) | PBIAn2 (max) | PBIAn2 (late) |
|---|---|---|---|
| $D$, MHz | 1234 | 1093 | 1093 |
| $E$, MHz | 124 | 118 | 118 |
| $E/D$ | 0.10 | 0.11 | 0.11 |
| $g$ | 2.0116 | 2.0119 | 2.0119 |
| width, G | 1.00 | 12.02 | 12.02 |
| `lorentz`, G | 0 | 0 | 0 |
| `ham\_strain` | 0 | 0 | 0 |
| `mesh` | 25 | 40 | 40 |
| $p_x$ | 0.96 | 0.55 | 0.22 |
| $p_y$ | 0.04 | 0.45 | 0.33 |
| $p_z$ | $0.00$ | 0 | 0.46 |

Both samples give practically the same isotropic $g\approx2.0116$--$2.0119$,
as expected for one class of dyads, which confirms the consistency of the
field calibration. The zero-field splitting differs by $\approx11\,\%$:
$D=1234$~MHz (PBIAn1) versus $1093$~MHz (PBIAn2), at similar
rhombicity $E/D=0.10$ and $0.107$. Both values lie in the physically
reasonable range for triplet states of perylenebisimide dyads,
$|D|\sim10^{3}$~MHz and $0\le E/D<1/3$.

The most pronounced difference is the linewidth: $1.00$~G for PBIAn1
versus $12.02$~G for PBIAn2, that is, an order of magnitude. This points
to a substantially larger inhomogeneity of the environment (or unresolved
hyperfine and conformational spread) in the second sample and explains why
the PBIAn2 slice is broader and less structured. The width is stable: it
reproduces in the ``late'' slice, where it was not varied.

The populations at the slice time reflect the triplet sublevel occupancy
right after excitation: in PBIAn1 almost all population is in the
$x$ state ($p_x=0.96$), whereas in PBIAn2 the distribution is much more
uniform ($p_x=0.55$, $p_y=0.45$, $p_z=0$). By 30~$\mu$s (the ``late''
slice) the PBIAn2 population is redistributed into $z$ ($p_z=0.46$),
which sets the initial condition for the kinetic model.

### Triplet kinetics

The populations relax as a sum of exponentials with a common rise term, following the 
standard TREPR description of spin-polarized kinetics~[@Hors1979].

*Kinetic parameters and populations from the two-dimensional fits.
Times in $\mu$s; $T_1\equiv\tau_{\text{intra}}$.

| Parameter | PBIAn1\_2d\_v1 | PBIAn2\_2d\_v1 |
|---|---|---|
| $p_x$ | 0.42 | 0.47 |
| $p_y$ | 0.30 | 0.39 |
| $p_z$ | 0.28 | 0.14 |
| $\sum p_i$ | 1.00000 | 1.00000 |
| $\tau_{\text{out},x}$ | 584.9 | 573.5 |
| $\tau_{\text{out},y}$ | 3.2 | 658.6 |
| $\tau_{\text{out},z}$ | 2.9 | 0.8 |
| $T_1=\tau_{\text{intra}}$ | 1.9 | 1.1 |
| $t_{\text{rise}}$ | --- | 0.05 |

The populations at the start of the fit window are close to uniform in both
samples, with different emphasis: PBIAn1 --- $p_x=0.42$, $p_y=0.30$,
$p_z=0.28$; PBIAn2 --- $p_x=0.47$, $p_y=0.39$, $p_z=0.14$. The sum is
normalised to unity within $10^{-6}$.

The loss times are strongly anisotropic. In PBIAn1 one time is very long
($\tau_{\text{out},x}=584.9$~$\mu$s, so that the $x$ sublevel practically
does not lose population within the 20~$\mu$s window), while the other two
are a few microseconds ($3.2$ and $2.9$~$\mu$s). In PBIAn2 the picture
is different: $\tau_{\text{out},x}=573.5$~$\mu$s and
$\tau_{\text{out},y}=658.6$~$\mu$s, whereas $\tau_{\text{out},z}=0.8$~$\mu$s.
Thus in PBIAn2 the fast loss is concentrated in the $z$ channel, while $x$
and $y$ outlive the observation window; in PBIAn1 the fast channels are
$y$ and $z$.

Intra-triplet relaxation $T_1$ is $1.9$~$\mu$s (PBIAn1) and
$1.1$~$\mu$s (PBIAn2); it is the fastest of the resolved times and sets
the overall signal decay. The rise time in PBIAn2 is
$t_{\text{rise}}=0.05$~$\mu$s (46~ns), comparable to the time step (12.5~ns) and to the
instrumental response; in PBIAn1 the rise was not separated in the
contract.

### Comparison with related dyads

The comparison covers four studies of related perylenebisimide
donor--acceptor systems: PBI--Cz [@rehmat2020], BDP--PBI [@chen2023],
thionated S--PBI [@chen2025] and the julolidine--anthracene dyad DMJ--An
[@dance2008]. The dyad PBI--AN of [@rehmat2021] is the same molecule as
our PBI-2-An, so it is used as a direct reference rather than as an
independent system. Frequencies were converted from mT at $g=2.0023$
($1$~mT $=28.0247$~MHz).

*Triplet parameters: our fits and literature. For literature,
$p_x:p_y:p_z$ are relative sublevel population rates and $\tau$ is the
triplet lifetime; for our fits $\tau$ is the intra-triplet relaxation
$T_1$.*

| System | $D$, MHz | $E$, MHz | $E/D$ | $p_x:p_y:p_z$ | $\tau$, $\mu$s |
|---|---|---|---|---|---|
| PBIAn1, 2390 ns | 1234 | 124 | 0.10 | $0.96:0.04:<10^{-7}$ | $T_1=1.9$ |
| PBIAn2, 5100 ns | 1093 | 118 | 0.11 | $0.55:0.45:0$ | $T_1=1.1$ |
| PBIAn2, 30.2 $\mu$s | 1093 | 118 | 0.11 | $0.22:0.33:0.46$ | --- |
| PBI, neat [@chen2025] | 1166 | --- | --- | --- | $\sim130$ |
| PBI--Cz, 530 nm [@rehmat2020] | 1303--1312 | 118--123 | 0.090--0.094 | $1:1:0$ | --- |
| BDP--PBI [@chen2023] | --- | --- | --- | --- | 179.8 |
| S--PBI [@chen2025] | 1625--1992 | --- | --- | --- | 0.12--0.78 |
| DMJ--An [@dance2008] | 2101 | 224.5 | 0.107 | $0.26:1.00:0.21$ | --- |

\paragraph{Zero-field splitting.}
Our $D$ values lie between those of neat PBI ($1166$~MHz [@chen2025])
and PBI--Cz ($1303$--$1320$~MHz [@rehmat2020]): PBIAn1 is $5.8\,\%$
above neat PBI and $5.3\,\%$ below PBI--Cz; PBIAn2 is $6.3\,\%$ below neat
PBI and $16.1\,\%$ below PBI--Cz. The parameter $E$ agrees with literature
almost exactly ($117$--$124$ versus $118$--$123$~MHz, a difference of
$0.1$--$5.7\,\%$). The rhombicity $E/D=0.10$ and $0.11$ falls into the
range reported for SOCT-ISC dyads ($0.090$--$0.094$ for PBI--Cz,
$0.104$--$0.113$ for DMJ--An) and is far from the reference value of
ordinary PBI-ISC, $E/D=0.193$ [@rehmat2020]. The rhombicity therefore lies in the range typical of
SOCT-ISC dyads and differs markedly from the value reported for ordinary
PBI-ISC.

\paragraph{Sublevel populations.}
At early slices $p_z\approx0$ (PBIAn1: $7\cdot10^{-8}$; PBIAn2: exactly
0), which coincides with $P_Z=0$ for the PBI-localised triplet in PBI--Cz
[@rehmat2020]. At the late PBIAn2 slice $p_z=0.46$: the population is
redistributed on a time scale of tens of microseconds. This agrees with
the observation of an inverted ESP pattern at long delays
[@chen2025] and means that the static TREPR fit and our kinetic fit
describe different stages of one process. The vanishing $p_z$ at
early delays and its growth to $0.46$ on a tens-of-microseconds scale
indicate that the triplet is initially formed with no population along
the out-of-plane axis and then relaxes towards a Boltzmann-like
distribution. Such an initial condition is compatible with SOCT-ISC,
where the CT state lies in the molecular plane, and is difficult to
reconcile with RP-ISC, which populates $T_0$ and hence $z$ from the
start.

\paragraph{Times.}
Our $\tau_{\text{out}}$ ($0.82$–$659$~$\mu$s) and $T_1$ ($1.1$–$1.9$~$\mu$s) 
characterize sublevel-specific population loss and intra-triplet relaxation, 
respectively, rather than the overall triplet lifetime. Reported triplet 
lifetimes ($\tau_T$) range from $130$ to $180$~$\mu$s for PBI [@chen2025; @chen2023], 
with a value of $139$~$\mu$s for PBI-2-An, and from $0.12$ to $0.78$~$\mu$s 
for thionated derivatives [@chen2025]. These lifetimes were measured in 
liquid solutions at room temperature (approximately $20,^\circ$C).

Interestingly, comparison with the kinetic parameters obtained from our 
two-dimensional fits (Table: Kinetic parameters and populations from the 
two-dimensional fits) suggests that the long triplet lifetimes observed 
in liquid solutions may represent effective lifetimes arising from the 
combined decay and relaxation dynamics of the individual triplet sublevels. 
Indeed, our results reveal that the sublevel-specific loss times differ by 
orders of magnitude, with the longest ones extending beyond the experimental 
observation window. 

$T_1$ being two orders of magnitude shorter than $\tau_T$ is physically
expected: spin--lattice relaxation is faster than triplet decay. Direct
literature values for sublevel relaxation of PBI under our conditions are
not available, so this comparison remains qualitative.

\paragraph{Scope of the comparison.}
Literature spectra were
recorded at $80$--$130$~K in glassy matrices, as is unavoidable for TREPR;
our measurements were made at 80~K in a glassy solvent, so the conditions
are close.
Finally, literature $p_i$ are population rates from a static fit, whereas
ours are populations at the slice time from a kinetic fit; these are
different quantities, and the coincidence $p_z\approx0$ reflects a common
initial condition rather than equal parameters.

## Limitations

- The model is isotropic in $g$; the anisotropy of the $g$ tensor was
not varied, and the conclusion would change if the $g$ tensor were
appreciably anisotropic.
- The linewidth is fixed as Gaussian, with a zero Lorentzian
component. This is common for triplet states of organic compounds, where
Gaussian broadening dominates; the conclusion would change if a
Lorentzian component were present.
- The two-dimensional fit is limited to a 20~$\mu$s window; beyond
20~$\mu$s only a drifting baseline remainder without kinetic information
is left, and the conclusion about the long-lived sublevels would change if
kinetic information were present beyond 20~$\mu$s.
- The times $\tau_{\text{out},x}$ and $\tau_{\text{out},y}$ of PBIAn2
($\sim6\cdot10^{2}$~$\mu$s) greatly exceed the observation window and are
therefore poorly determined: the data constrain only their lower bounds,
and the conclusion that these sublevels outlive the window would change if
the true times were comparable to 20~$\mu$s.
- The control refinement does not confirm stationarity of the point on
the thinned grid; this is a limitation of the verification procedure, not
an established defect of the fit, and the conclusion that the reported
point is a local minimum would change if refinement on the full grid moved
it appreciably.
- The rise time is not resolved: for PBIAn2 it is fitted as
$0.05$~$\mu$s, below the $12.5$~ns time step and below the
$\gtrsim0.2$~$\mu$s typical of the experiment, and for PBIAn1 it was not
separated at all. A refit with a lower bound of $0.2$~$\mu$s is required
before the rise can be interpreted, and the conclusion about the rise
would change if it were constrained above $0.2$~$\mu$s.
- The comparison with literature is limited to the downloaded and cited studies and does
not replace an independent measurement of $D$, $E$ and $g$ on the same
samples; the conclusion about the agreement with literature would change
if such a measurement gave different values.
- T_1 and tau_T are correlated parameters but their correlation and other possible local 
minima of loss function in the respective parameter space due to the limited
amounts of tokens on an experiment. The current version of the worker Agent require about
2 mil tokens for a fit. The conclusion would change if a deeper minimum existed elsewhere
in the parameter space.

## Conclusion

We investigated the time-resolved EPR (TREPR) spectra of the lowest excited triplet states 
of two compounds, PBI-2-An and PBI-Bis-2-An (hereafter referred to as PBIAn1 and PBIAn2, respectively). 
Comparison of the measured zero-field splitting (ZFS) parameters with literature values indicates 
that the triplet states in these donor–acceptor (D–A) polyads are localized on their PBI moieties.

Analysis of the triplet sublevel populations and their time evolution reveals that, first, ISC in both 
compounds produces a spin polarization pattern defined in the molecular frame, with preferential population 
of the in-plane $|T_x\rangle$ and $|T_y\rangle$ sublevels (in the principal-axis frame of the ZFS tensor). 
This is consistent with spin–orbit-mediated ISC and does not contradict the SOCT-ISC mechanism. 
Based on comparisons with previous studies of similar D–A compounds, and considering that pristine 
PBI does not exhibit appreciable ISC, we propose that SOCT-ISC is also responsible for triplet 
formation in the compounds studied here.

Second, the analysis of population kinetics shows that the decay of the TREPR signal is governed 
by both spin–lattice relaxation ($T_1$), which leads to the loss of spin polarization, and population 
decay from the individual triplet sublevels (tau_T). Moreover, comparison with literature reports of triplet 
lifetimes for PBI-2-An and related PBI-based D–A compounds suggests that the previously reported lifetimes 
of approximately $100$~$\mu$s may represent effective values arising from the averaging of substantially different 
sublevel-specific decay rates in liquid solutions.

## Reproducibility

Table 4 lists the numerical outcome of the mandatory checks for both two-dimensional fits.

*Mandatory checks of the two-dimensional fits. $r$ is the Pearson
coefficient, $Q$ the normalised residual, $Q_{\text{ctrl}}$ the control
$D'=-2D$, $E'=-E$.}

| Check | PBIAn1\_2d\_v1 | PBIAn2\_2d\_v1 |
|---|---|---|
| `perturbation`: $r$ | 0.80 | 0.99 |
| `perturbation`: $R^2$ | 0.60 | 0.98 |
| `perturbation`: $Q$ | 1.18 | 21.25 |
| `perturbation`: $Q_{\text{ctrl}}$ | 2.66 | 215.63 |
| `perturbation`: status | passed | passed |
| `refit`: $K$ initial | 1.59 | 542.98 |
| `refit`: $K$ best | 1.53 | 459.18 |
| `refit`: status | inconclusive | failed |
| `table`: status | passed | passed |
| `draw`: panels | 12 | 12 |
| `draw`: status | passed | passed |

The control refinement does not reach `passed` for either fit. For
PBIAn2 the reason is quantified: the checker evaluates the surface on a
thinned grid (time/5, field/2, `mesh`=15), whereas the fit converged
on the full grid (`mesh`=40). Recalculation with
`mesh\_quality\_2d.py` gives $K=9545.65$ for the stored fit on the
check grid and $7602.66$ on the full grid; the refinement point gives
$7948.24$ and $8828.98$. The ranking inverts: the refinement gain on the
check grid (16.7\,\%) is smaller than the surface distortion caused by the
grid change (25.6\,\%) and changes sign on the full grid ($-16.1\,\%$).
The full-grid fit is therefore retained, and the `failed` status is
recorded as a grid artefact rather than as evidence of poor fit quality.
For PBIAn1 the refinement report is `inconclusive`.

- Tables: `results/tables/1d-fit\_results.csv`,
      `results/tables/2d-fit\_results.csv`.
- Hamiltonian parameters: `cobyla\_fit\_results.csv` in
      `results/fits/1d/<fit\_id>/`.
- Two-dimensional fits:
      `results/fits/2d/PBIAn\{1,2\}\_2d\_v1\_report.json`,
      `\_params.json`, `\_spectrum.npz`.
- Checks: `*\_perturbation\_report.json`,
      `*\_refit\_report.json`, `*\_draw\_report.json`,
      reports of `check\_fit\_table.py`.
- Grid-quality recalculation: `src/agent\_utils/mesh\_quality\_2d.py`.
- Figures: `results/fits/1d/.../fitdraw\_*.svg`,
      `results/fits/2d/fitdraw\_*.svg`.
- Literature parameters and their provenance: source notes in
      `notes/`.


