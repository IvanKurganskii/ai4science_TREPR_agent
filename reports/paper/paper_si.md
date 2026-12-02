# Supplementary Information

## S1. Fit procedure

Both stages used the same engine (MaRS, `high_j` model, $S=1$) and the same
normalisation. The objective was the $\ell_1$ norm of the residual after
scaling the model to the experiment by the maximum absolute value
(`maxabs`), which fixes the amplitude without adding a free parameter.

Slice fits (1D) were started from a coarse grid over $D$ and $E/D$ and
refined by TPE, then by COBYLA. Two-dimensional fits inherited the spin
Hamiltonian, linewidths and simulation settings from the corresponding
slice fit and varied only the populations, the sublevel loss times, the
intra-triplet relaxation time and the rise time. The Hamiltonian
parameters, linewidths and calculation conditions were held fixed.

## S1.1 Varied parameters and bounds (Table S1)

| Parameter | Lower bound | Upper bound | Status |
|---|---|---|---|
| $p_x$, $p_y$ | 0 | 1 | free |
| $\tau_{\text{intra}}$ | 0.1 | 100000 | free, $\mu$s |
| $\tau_{\text{out},x,y,z}$ | 0.1 | 100000 | free, $\mu$s |
| rise time | 0.01 | 1.0 | free, $\mu$s |
| $D$, $E$, $g$, width | --- | --- | fixed from 1D |

## S2. Fit conditions and quality (Tables S2, S3)

*Slice fit conditions and quality. $n_{\text{free}}$ is the number
of free parameters, `mesh` the field-grid step.*

| Slice | version | $n_{\text{free}}$ | mesh | loss (MSE) | $E/D$ |
|---|---|---|---|---|---|
| PBIAn1 max (2390 ns) | `\_v5` | 6 | 25 | $1.0329\cdot10^{-2}$ | 0.10 |
| PBIAn2 max (5100 ns) | `\_v2` | 5 | 40 | $1.7021\cdot10^{-3}$ | 0.11 |
| PBIAn2 late (30.2 $\mu$s) | `\_v1` | 2 | 40 | $1.3904\cdot10^{-2}$ | 0.11 |

*Two-dimensional fit conditions. Times in $\mu$s, window along the
experimental axis; `scale` is the `maxabs` divisor.*

|  | PBIAn1\_2d\_v1 | PBIAn2\_2d\_v1 |
|---|---|---|
| Spectrum | `PBIAn1\_...\_exp\_2d` | `PBIAn2\_...\_exp2` |
| `time\_zero`, $\mu$s | 2.15 | 4.9625 |
| Fit window, $\mu$s | 2.15--19.995 | 4.9625--20.0 |
| $n_{\text{free}}$ | 7 | 7 |
| `scale` | 0.093759 | 0.243727 |
| loss (MSE/scale$^2$) | $3.4750\cdot10^{-3}$ | $1.7047\cdot10^{-4}$ |
| Population basis | xyz | xyz |
| Relaxation basis | eigen | eigen |

## S3. $g$ factor

The isotropic $g=2.0116$ (PBIAn1) and $2.0119$ (PBIAn2) exceed the
literature values for PBI monoanions ($2.0036$--$2.0086$ [@chen2025])
by $0.003$--$0.008$. The comparison is not direct: the literature $g$
values refer to doublet anion radicals rather than to a triplet and were
obtained in CW mode. Moreover, $g$ is isotropic in our model and its
anisotropy was not varied, so the powder-line centre may shift. The
systematic excess of $g$ should be kept in mind but is not a
contradiction.

## S4. Linewidth

The widths differ by an order of magnitude: $1.00$~G (PBIAn1) and
$12.02$~G (PBIAn2). For PBI monoanions the literature reports widths of
$0.051$--$0.138$~mT, that is $0.5$--$1.4$~G [@chen2025]. PBIAn1 falls
into this scale, while PBIAn2 is an order of magnitude broader, which
indicates unresolved structure or sample inhomogeneity and explains the
higher $R^2$ for PBIAn2.
