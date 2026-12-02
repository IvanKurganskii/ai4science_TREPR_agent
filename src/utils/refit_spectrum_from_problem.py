"""Rebuild a 1D fit spectrum from a problem JSON (refit best_parameters).

Usage:
  python src/utils/refit_spectrum_from_problem.py --problem problem.json \
      --slice slice.csv --output-dir DIR [--prefix refit]
"""
import argparse
import json
from pathlib import Path

import torch

from src.fit_utils import tpe_search as T


def main(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument("--problem", required=True)
    p.add_argument("--slice", required=True)
    p.add_argument("--output-dir", required=True)
    p.add_argument("--prefix", default="refit")
    a = p.parse_args(argv)

    prob = json.loads(Path(a.problem).read_text())
    sim = prob["simulation"]
    ham = sim["hamiltonian"]
    pop = sim["populations"]
    st = sim["settings"]

    params = {
        "g_iso": ham["g"], "D": ham["D"], "E": ham["E"],
        "ham_strain": ham.get("ham_strain", 0.0),
        "gauss": ham.get("gauss", 0.0), "lorentz": ham.get("lorentz", 0.0),
        "pop_x": pop["p_x"], "pop_y": pop["p_y"], "pop_z": pop["p_z"],
        "basis": sim.get("population_basis", "xyz"),
        "freq": st["freq"], "temperature": st["temperature"],
        "harmonic": st.get("harmonic", 0), "mesh": st.get("mesh", 20),
    }
    params = T.validate_parameters(params)

    fields, intensity = T.load_spectrum(a.slice, "G")
    simulator = T.TripletSpectraSimulator(params["freq"], params["temperature"],
                                          harmonic=params["harmonic"], mesh=params["mesh"])
    spectrum = simulator(torch.as_tensor(fields, dtype=T.dtype, device=T.device), params)
    normalization = prob.get("fit_normalization", "maxabs")
    loss = T.normalized_mse(spectrum, intensity, normalization)
    print(f"loss={loss:.6g}")
    csv_path, npz_path = T.save_results(
        a.output_dir, a.prefix, params, loss, fields, spectrum, intensity,
        freq=params["freq"], temperature=params["temperature"],
        harmonic=params["harmonic"], mesh=params["mesh"], normalization=normalization)
    print(csv_path)
    print(npz_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
