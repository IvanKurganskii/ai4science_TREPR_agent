# Reproducing the TREPR fits

This package contains the data and Python code for the three field slices and two
time–field fits reported for PBIAn1 and PBIAn2. Run the commands from this
directory in Bash on Linux or WSL. The commands use the archived inputs and write
new outputs under `runs/`.

## 1. Set up the environment

Install `uv` first. Choose one MaRS installation. Both use Python 3.11 and the
package versions in [requirements.txt](requirements.txt).

**Option A. Editable installation from a local GitHub clone.** The first
checkout is for replaying the PBIAn1 maximum slice. The second source revision
listed below is for the later fits. Both checkouts use the same local clone.

```bash
uv venv --python 3.11 .venv
mkdir -p runs/dependencies
git clone https://github.com/ArkadySamsonenkoWork/MaRs.git runs/dependencies/MaRs
git -C runs/dependencies/MaRs checkout --detach fb8ce860b61d5d822c7eaf92f744c2ddf3262447
uv pip install --python .venv/bin/python -r requirements.txt -e 'runs/dependencies/MaRs[opt]'
```

**Option B. Install the packaged MaRS release from PyPI.**
[Release files for `mars-epr 0.0.5.post5`](https://pypi.org/project/mars-epr/0.0.5.post5/)

```bash
uv venv --python 3.11 .venv
uv pip install --python .venv/bin/python -r requirements.txt 'mars-epr[opt]==0.0.5.post5'
```

For either option:

```bash
source .venv/bin/activate
export CUDA_VISIBLE_DEVICES=''
python -c 'from mars.optimization import SpectrumFitter, Spectrum2DFitter'
```

Exact replay of a saved NPZ depends on the MaRS source revision. The Git
revision above reproduces the PBIAn1 maximum slice. Both PBIAn2 slices and both
2D spectra were verified with `e054a60c7a8042dece92b4522341da033b0236ae`.
To select that snapshot in the editable installation, run:

```bash
git -C runs/dependencies/MaRs checkout --detach e054a60c7a8042dece92b4522341da033b0236ae
uv pip install --python .venv/bin/python -r requirements.txt -e 'runs/dependencies/MaRs[opt]'
```

Select the older Git revision again for `PBIAn1-max`. Use individual case
commands when switching between versions. For strict replay of a saved
prediction, use the Git revision verified for that case.

## 2. Data and reference results

| Path | Contents |
|---|---|
| `data/raw_spectra/pars_PBIAn.json` | Original acquisition filenames, spectrometer frequencies and temperatures. |
| `results/spectra/processed/` | `PBI-2-An_cleaned.npz` (PBIAn1) and `PBI-Bis-2-An_cleaned.npz` (PBIAn2), one full cleaned map per compound. |
| `results/spectra/slices/` | PBIAn1 maximum (2380–2400 ns), PBIAn2 maximum (5075–5125 ns) and PBIAn2 late (30000–30487.5 ns). A slice is the field-wise mean of the measured time rows in its window. |
| `results/fits/`, `results/tables/` | Published fit parameters and calculated spectra, acceptance-check JSON reports, five SVGs and parameter tables. The reports record the original checksums when the packaged representation differs. |
| `notes/literature.md` | Literature comparison inputs, original units and source locations. |

Each cleaned map stores `fields_T`, `times_s` and `signal[time, field]` in
`float64`. The workflow starts from these maps. `configs/preprocess/` records
the original baseline-correction and rank-3 SVD settings.

### Prepare slices and 2D inputs

To obtain a field slice, select all measured time rows within the inclusive
window and take the arithmetic mean at each field. The reported slice time
is the mean of the selected times. The late PBIAn2 slice uses 40 points and
has a mean time of 30243.75 ns. The CSV header records the experiment and
the selected times, followed by a row of fields in G and a row of intensities.

| Compound | Slice | Time window (ns) | Time rows |
|---|---|---:|---:|
| PBI-2-An | Maximum | 2380–2400 | 5 |
| PBI-Bis-2-An | Maximum | 5075–5125 | 5 |
| PBI-Bis-2-An | Late | 30000–30487.5 | 40 |

Run the preparation commands individually from the package root:

```bash
python verify.py prepare-slices
python verify.py prepare-crop
python verify.py prepare-2d-plots
```

`prepare-slices` writes three regenerated CSVs to `runs/prepared/slices/`.
The supplied reference CSVs remain available for verification. `prepare-crop`
writes `runs/prepared/PBI-Bis-2-An_0-20us.npz` for fitting or checking PBIAn2 in
2D, retaining the pretrigger noise interval. `prepare-2d-plots` writes full
plotting NPZs under `runs/prepared/`. It takes the experimental arrays from the
cleaned maps at the saved time and field coordinates and restores the normalized
arrays using the saved scaling divisor. The fit checks use the compact stored
predictions directly. Their NPZ keys are `intensity` for 1D and `spectrum` for 2D.

## 3. Run the fitters

The archived parameters and arrays are the reference for the paper. A new
optimization is a separate run. It can converge to a different point depending
on the initial values, search budget, numerical libraries and hardware.

### 1D slices

| Program in `src/fit_1d/` | Inputs and options |
|---|---|
| `tpe_search.py` | Fits a field slice using `--input` (CSV, NPY or NPZ), `--fit-config`, `--n-trials` and `--seed`. Writes the best parameters, spectrum and resolved configuration. |
| `cobyla_fit.py` | Refines a start from `--tpe-results` (parameter CSV, with associated JSON when present) or `--fit-config`. Set `--backend mars` for MaRS COBYLA, and use `--budget` for the evaluation limit. |
| `fit_1d_slice.py` | Runs MaRS TPE followed by MaRS COBYLA. Pass `--slice`, `--fit-config`, `--n-trials`, `--budget`, `--seed`, `--output-dir` and a new `--name`. |

The JSON contract stores `parameters` with `value`, `bounds` and `vary`, and
`settings` with `harmonic` and `mesh`. Override parameters with `--initial`,
`--bounds`, `--fix` and `--vary`. Frequency and D/E are in Hz, linewidths are in
T, and temperature is in K. `--mesh` sets the MaRS orientation grid and takes
precedence over `settings.mesh`. `--normalization maxabs|nnls|range` selects
amplitude matching. `--print-fit-config` inspects the resolved contract.

```bash
fit_slice() {
  python -m src.fit_1d.fit_1d_slice --slice "results/spectra/slices/$1.csv" \
    --field-unit G --fit-config "configs/fit_1d/$2.json" --normalization maxabs \
    --n-trials 300 --budget 500 --seed 42 --name "$2" --output-dir "runs/fit_1d/$2"
}
fit_slice PBIAn1_300719_s1_exp_slice_max PBIAn1_warm_start
fit_slice PBIAn2_300719s1_exp2_slice_max PBIAn2_max
fit_slice PBIAn2_300719s1_exp2_slice_late PBIAn2_late
```

`PBIAn1_warm_start.json` uses the published point and recorded variable bounds.
It is a runnable starting configuration reconstructed from the surviving
artifacts. The commands above set explicit repeat-run budgets. The published
PBIAn1 result was refined with a fixed amplitude calibration. Use
`python verify.py PBIAn1-max --check refit` to run COBYLA with the archived
snapshot, fixed calibration and noise-normalized objective.

### 2D time–field fits

`src/fit_2d/fit_2d_threads.py` is the staged driver used for the maps.
`tpe_search_2d.py` and `cobyla_fit_2d.py` also run individual optimizers, with
`--previous-fit` available to continue from a saved 2D report. Pass a map to
`--input`, its 1D parameter CSV or a complete `spin_model` JSON to `--from-1d`,
and the kinetics JSON to `--fit-config`. `--time-zero-ns` and `--fit-window-ns`
refer to the measured time axis. The fit keeps the Hamiltonian and linewidths
fixed, including the inherited orientation mesh (25 for PBIAn1, 40 for PBIAn2).
The kinetic contract controls the initial populations, relaxation, sublevel loss
and rise time. A different mesh requires a new run with `settings.mesh` changed
in a copy of the `spin_model` JSON.

```bash
fit_map() {
  local sample="$1" input="$2" from_1d="$3" zero="$4" stop="$5" unit_B="$6" unit_t="$7"
  local dir="runs/fit_2d/$sample"
  mkdir -p "$dir"
  for stage in 1 2 3; do
    python -m src.fit_2d.fit_2d_threads --input "$input" --from-1d "$from_1d" \
      --fit-config "configs/fit_2d/$sample.json" --field-unit "$unit_B" --time-unit "$unit_t" \
      --time-zero-ns "$zero" --fit-window-ns "$zero" "$stop" \
      --method staged --stage "$stage" --checkpoint "$dir/checkpoint.json" \
      --n-trials 1000 --budget 1000 --final-budget 100 --seed 42 --threads 12 \
      --output-dir "$dir" --name "${sample}_repeat" || return
  done
}
fit_map PBIAn1 results/spectra/processed/PBI-2-An_cleaned.npz \
  results/fits/1d/PBIAn1_300719_s1_exp_slice_max_v5/cobyla_xyz/cobyla_fit_results.csv \
  2150 19995 T s
python verify.py prepare-crop
fit_map PBIAn2 runs/prepared/PBI-Bis-2-An_0-20us.npz \
  results/fits/1d/PBIAn2_300719s1_exp2_slice_max_v2/cobyla_xyz_v4/cobyla_fit_results.csv \
  4962.5 20000 T s
```

The staged driver takes every fourth field and eighth time point for TPE,
every second field and fourth time point for the first COBYLA stage, then uses
all points for the last stage. The last stage writes the parameter snapshot,
prediction NPZ, resolved fit configuration and report. `--threads` adjusts the
number of CPU threads. See each program’s `--help` for the full CLI.

## 4. Run the checks

Run the data checks and the PBIAn1 slice check with the initial Git checkout:

```bash
python verify.py data
python verify.py PBIAn1-max --check perturbation
python verify.py all --print-commands
```

After switching to the later checkout, use the PBIAn2 slice and 2D commands:

```bash
python verify.py prepare-crop
python verify.py PBIAn2-2d --check refit --time-limit-seconds 1800
```

`verify.py` runs the commands in `checks/` using the published inputs. Case names
are `PBIAn1-max`, `PBIAn2-max`, `PBIAn2-late`, `PBIAn1-2d` and `PBIAn2-2d`.
`all` covers all five cases and the data checks. Use `--check` to select one
fit check. Reports go to `runs/verification/`; set `--output-dir` to a new path
inside the package for another run.

| Check | Inputs and principal options |
|---|---|
| `spectra_cleaned.py`, `spectra_sliced.py` | `--root . --catalog-only` validates the supplied maps or slices against the acquisition catalogue. Checks finite nonzero signal, provenance, frequency and temperature. The slice check also checks its time metadata. |
| `check_fit_perturbation_1d.py`, `check_fit_perturbation_2d.py` | Measured `--slice` or `--data`, `--fit` NPZ, `--fit-key`, `--parameters` JSON snapshot, `--n-parameters` and `--noise-window-ns`. Requires signed Pearson `r >= 0.32`, `R² > 0.2` and `Q_original <= Q_control` with `D'=-2D`, `E'=-E`. |
| `check_refit_1d.py`, `check_refit_2d.py` | Same inputs; pass `--normalization`, `--budget`, `--improvement-atol`, `--improvement-rtol` and `--time-limit-seconds`. Replays the saved prediction, then estimates how much a local MaRS COBYLA search can improve the noise-normalized residual. For 2D the local search uses time stride 5, field stride 2 and `mesh=15`. |
| `check_fit_table.py` | `--dimension`, exact `--spectrum-id` and `--fit-id`, and new `--report`. Checks the row in the included tables and validates fitted parameter ranges. |
| `check_fit_draw_1d.py`, `check_fit_draw_2d.py` | `--figure` SVG, `--fit` NPZ, `--spectrum-id`, `--fit-id` and new `--report`. Checks the saved overlay, its link to the fit, and panel count. To redraw a 2D figure, pass the plotting NPZ from `prepare-2d-plots` to `src/utils/draw_fit_2d.py`. |

For 1D, `--source-2d` points to the full cleaned parent map used to estimate
noise. Use `--slice-operation mean` and specify the window with `--slice-window-ns`.
The late slice needs a 0–1500 ns noise
window to fit three complete noise blocks. The other checks use 0–500 ns.
For 2D, `--fit-time-offset-ns` aligns the saved time axis to the experiment and
`--fit-window-ns` limits comparison. The verifier uses `--alignment none`.
For the fit perturbation and refit checks, exit status `0` indicates a pass,
`1` indicates a failed criterion, and `2` indicates invalid input or an
inconclusive run. The JSON report gives the reason.

The archived fit-table, figure and D/E control checks passed. The archived
500-evaluation 1D refinements passed. For both 2D fits the archived refinement
JSON reports `failed` on its sparse search grid. An earlier PBIAn1 run had timed
out (`inconclusive`). The full-grid fits are the reported results. The code
uses normalized mean squared error and treats `mesh` as an orientational
discretization. The archived JSON contracts give the effective parameter bounds
and other calculation settings.

The grid comparison for PBIAn2 in the paper uses the saved point and the best
point from the archived sparse refit. To recalculate it:

```bash
python -m src.agent_utils.mesh_quality_2d \
  --data runs/prepared/PBI-Bis-2-An_0-20us.npz \
  --from-1d results/fits/1d/PBIAn2_300719s1_exp2_slice_max_v2/cobyla_xyz_v4/cobyla_fit_results.csv \
  --params results/fits/2d/PBIAn2_2d_v1_params.json \
  --refit-report results/fits/2d/PBIAn2_2d_v1_refit_report.json \
  --scale 0.24372726511233828 --sigma 0.00014973997724303042 \
  --time-zero-ns 4962.5 --fit-window-ns 4962.5 20000 --mesh 40
```
