"""Check saved 2D spectra under results/spectra/processed, relative to the project root."""

import argparse
from decimal import Decimal, DecimalException
import json
from pathlib import Path, PurePosixPath, PureWindowsPath
import pickle
import re
from zipfile import BadZipFile

import numpy as np


TEXT_FORMATS = {".csv", ".tsv", ".txt", ".dat", ".asc"}
DATA_FORMATS = TEXT_FORMATS | {".npy", ".npz", ".pkl", ".pickle"}
AUXILIARY_FORMATS = {".json", ".png", ".svg", ".jpg", ".jpeg", ".pdf"}
FREQUENCY_UNITS = {"hz": 1, "mhz": 10**6, "ghz": 10**9}
TIME_UNITS = {unit: Decimal(scale) for unit, scale in {
    "s": "1", "ms": "1e-3", "us": "1e-6", "ns": "1e-9", "ps": "1e-12",
}.items()}
EMPTY = {"", "none", "null", "nan", "inf", "infinity", "n/a", "-"}
QUANTITY = re.compile(r"\s*([+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?)\s*([a-zA-Zµμ]*)\s*")


def key_name(name):
    return re.sub(r"[^a-z0-9]+", "_", name.casefold()).strip("_")


def sections(metadata):
    if not isinstance(metadata, dict):
        raise ValueError("metadata must be a JSON object")
    yield {key_name(name): value for name, value in metadata.items()}
    for name in ("metadata", "experiment", "parameters"):
        if isinstance(metadata.get(name), dict):
            yield from sections(metadata[name])


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"), parse_float=Decimal)


def read_header(path):
    header = {}
    with path.open(encoding="utf-8-sig") as stream:
        for line in stream:
            line = line.strip()
            if not line:
                continue
            if not line.startswith("#"):
                delimiter = next((value for value in (",", ";", "\t") if value in line), None)
                return header, delimiter
            name, colon, value = line.lstrip("# ").partition(":")
            if colon:
                name = key_name(name)
                value = value.strip()
                if name in header and header[name] != value:
                    raise ValueError(f"conflicting header values for {name}")
                header[name] = value
    return header, None


def field_values(records, *keys):
    return [record[key] for record in records for key in keys if key in record]


def filled_text(value):
    return isinstance(value, str) and value.strip().casefold() not in EMPTY


def processing_filled(value):
    if isinstance(value, dict):
        return any(processing_filled(item) for item in value.values())
    if isinstance(value, list):
        return bool(value) and all(processing_filled(item) for item in value)
    return filled_text(value)


def quantity(value, units, default_unit=None):
    match = QUANTITY.fullmatch(str(value))
    if match is None:
        raise ValueError("expected a finite numeric value")
    written_unit = match[2].casefold().replace("µ", "u").replace("μ", "u")
    if written_unit and default_unit and written_unit != default_unit:
        raise ValueError(f"unit {written_unit} contradicts the field's unit {default_unit}")
    unit = written_unit or default_unit
    if unit not in units:
        raise ValueError("expected a unit from " + ", ".join(units))
    return Decimal(match[1]) * units[unit]


def frequency(records, *, required=True):
    values = set()
    for name in ("freq", "frequency", "microwave_frequency", "spectrometer_frequency"):
        for key, unit in [(name, None), *((f"{name}_{unit}", unit) for unit in FREQUENCY_UNITS)]:
            for value in field_values(records, key):
                try:
                    freq = quantity(value, FREQUENCY_UNITS, unit)
                    if freq <= 0:
                        raise ValueError("expected a positive value")
                except (ValueError, DecimalException) as exc:
                    raise ValueError(f"{key}: {exc}") from exc
                values.add(freq)
    if len(values) > 1:
        raise ValueError("conflicting spectrometer frequencies")
    if not values and required:
        raise ValueError("missing spectrometer frequency (freq_GHz or freq_Hz)")
    return next(iter(values), None)


def check_slice_time(records):
    found = False
    for name in ("slice_time", "slice_times", "integration_time_range"):
        for key, unit in ((name, None), (name + "_ns", "ns"), (name + "_s", "s")):
            for value in field_values(records, key):
                if isinstance(value, str) and value.lstrip().startswith("["):
                    match = re.fullmatch(r"\s*\[([^\[\]]*)\]\s*([a-zA-Zµμ]*)\s*", value)
                    if not match:
                        raise ValueError(f"{key}: invalid time list")
                    list_unit = match[2].replace("µ", "u").replace("μ", "u").casefold()
                    if unit and list_unit and unit != list_unit:
                        raise ValueError(f"{key}: conflicting time units")
                    values, input_unit = match[1].split(","), list_unit or unit
                else:
                    values, input_unit = value if isinstance(value, list) else [value], unit
                try:
                    times = [quantity(item, TIME_UNITS, input_unit) for item in values]
                except (ValueError, DecimalException) as exc:
                    raise ValueError(f"{key}: {exc}") from exc
                if (not times or (name == "slice_time" and len(times) != 1)
                        or (name == "integration_time_range" and (len(times) != 2 or times[0] > times[1]))):
                    raise ValueError(f"{key}: expected slice times or an ordered pair of bounds")
                found = True
    if not found:
        raise ValueError("missing slice time(s) or integration time range")


def spectrum_data(path, root, sliced, layout):
    suffix = path.suffix.lower()
    if suffix in TEXT_FORMATS or suffix == ".npy":
        if suffix in TEXT_FORMATS:
            metadata, delimiter = read_header(path)
            matrix = np.loadtxt(path, delimiter=delimiter, encoding="utf-8-sig", ndmin=2)
        else:
            metadata = {}
            matrix = np.load(path, allow_pickle=False)
            layout = "columns"  # NPY slices use the fit tools' (field, intensity) pairs.
        if matrix.ndim != 2 or min(matrix.shape) < 2:
            raise ValueError("expected nonempty numeric axes and intensities")
        if not sliced:
            return matrix[1:, 1:], (matrix[0], matrix[1:, 0]), metadata
        if layout == "rows" and matrix.shape[0] == 2:
            return matrix[1], (matrix[0],), metadata
        if layout == "columns" and matrix.shape[1] == 2:
            return matrix[:, 1], (matrix[:, 0],), metadata
        raise ValueError(f"invalid slice shape for {layout} layout: {matrix.shape}")

    if suffix == ".npz":
        with np.load(path, allow_pickle=False) as archive:
            field = archive["fields_T"] if "fields_T" in archive else archive["field"]
            signal = archive["signal"] if "signal" in archive else archive["intensity"]
            axes = (field,) if sliced else (archive["times_s"], field)
            metadata = (json.loads(archive["metadata_json"].item(), parse_float=Decimal)
                        if "metadata_json" in archive else {})
        if any(axis.ndim != 1 for axis in axes) or signal.shape != tuple(axis.size for axis in axes):
            raise ValueError("signal shape does not match the field/time axes")
        return signal, axes, metadata

    if suffix in {".pkl", ".pickle"} and not sliced:
        if __package__:
            from .check_support.data import DatasetLoader
        else:
            from check_support.data import DatasetLoader
        data = DatasetLoader(root).load({"path": str(path)})
        return data.signal, (data.times_s, data.fields_T), data.metadata

    raise ValueError(f"unsupported spectrum format {suffix or '(no extension)'}")


def catalog_source_name(value):
    if not filled_text(value):
        raise ValueError("source file is empty")
    name = value.strip().replace("\\", "/")
    path = PurePosixPath(name)
    if (path.parent not in (PurePosixPath("."), PurePosixPath("data/raw_spectra"))
            or PureWindowsPath(name).drive or path.suffix.lower() not in DATA_FORMATS):
        raise ValueError(f"expected an original source filename under data/raw_spectra: {value}")
    return path.name


def raw_source(records, root, *, catalog_only=False):
    raw_dir = (root / "data/raw_spectra").resolve()

    def resolve(value):
        if catalog_only:
            return raw_dir / catalog_source_name(value)
        if not filled_text(value):
            raise ValueError("source file is empty")
        path = Path(value.strip())
        path = (raw_dir / path if path.parent == Path(".") else root / path).resolve()
        if not path.is_relative_to(raw_dir) or path.suffix.lower() in AUXILIARY_FORMATS or not path.is_file():
            raise ValueError(f"source file must exist in data/raw_spectra: {value}")
        return path

    explicit = field_values(records, "source_file", "original_file", "raw_file")
    legacy = [value for value in field_values(records, "source") if isinstance(value, str)]
    if explicit or legacy:
        paths = {resolve(value) for value in explicit + legacy}
    else:
        lineage = field_values(records, "source")
        for history in field_values(records, "source_history"):
            if isinstance(history, list):
                lineage.extend(history)
        paths = set()
        for item in lineage:
            if isinstance(item, dict) and filled_text(item.get("path")):
                path = (root / Path(item["path"])).resolve()
                if path.is_relative_to(raw_dir) or (catalog_only and Path(item["path"]).parent == Path(".")):
                    paths.add(resolve(item["path"]))
    if len(paths) != 1:
        raise ValueError("expected one original source file in data/raw_spectra")
    return paths.pop()


def reference_frequency(source, records, catalog, *, catalog_only=False):
    ids = field_values(records, "experiment_id")
    if any(not filled_text(value) for value in ids) or len(set(ids)) > 1:
        raise ValueError("empty or conflicting experiment_id")
    stem = source.stem.casefold()
    aliases = {stem, stem.removeprefix("pbi"), source.name.casefold()}
    matches = []
    for name, entry in catalog.items():
        if catalog_only and isinstance(entry, dict) and "source_file" in entry:
            matched = catalog_source_name(entry["source_file"]).casefold() == source.name.casefold()
        else:
            matched = name.casefold() in aliases
        if matched:
            matches.append(name)
    if catalog_only and not matches:
        raise ValueError(f"source file {source.name!r} does not match an experiment in pars_PBIAn.json")
    if ids and (ids[0] not in catalog or (matches and ids[0] not in matches)):
        raise ValueError(f"experiment_id {ids[0]!r} does not match the source experiment")
    if len(matches) > 1 and not ids:
        raise ValueError(f"ambiguous source experiment for {source.name}; specify experiment_id")

    ref_records = []
    if not catalog_only:
        if source.suffix.lower() in TEXT_FORMATS:
            ref_records.extend(sections(read_header(source)[0]))
        sidecar = source.with_suffix(".json")
        if sidecar.is_file():
            ref_records.extend(sections(read_json(sidecar)))
    if ids or matches:
        ref_records.extend(sections(catalog[ids[0] if ids else matches[0]]))
    ref = frequency(ref_records, required=False)
    if ref is None:
        raise ValueError(f"no reference frequency for {source.name}; use the confirmed experiment_id from pars_PBIAn.json")
    return ref


def check_file(path, root, *, sliced, layout, catalog, catalog_only=False):
    signal, axes, metadata = spectrum_data(path, root, sliced, layout)
    if any(values.dtype.kind not in "iuf" or not values.size or not np.isfinite(values).all()
           for values in (*axes, signal)):
        raise ValueError("axes and intensities must be nonempty finite real numbers (no None, NaN or Inf)")
    if not np.any(signal != 0):
        raise ValueError("all signal intensities are zero")

    records = list(sections(metadata))
    sidecar = path.with_suffix(".json")
    if sidecar.is_file():
        records.extend(sections(read_json(sidecar)))
    if not any(processing_filled(value) for value in field_values(records, "processing", "methods", "method", "history")):
        raise ValueError("missing or empty processing description")
    temperatures = field_values(records, "temperature_k", "temperature")
    if not temperatures:
        raise ValueError("missing temperature_K")
    try:
        if any(quantity(value, {"k": 1}, "k") <= 0 for value in temperatures):
            raise ValueError("expected a positive value in kelvin")
    except (ValueError, DecimalException) as exc:
        raise ValueError(f"temperature: {exc}") from exc

    freq = frequency(records)
    source = raw_source(records, root, catalog_only=catalog_only)
    ref = reference_frequency(source, records, catalog, catalog_only=catalog_only)
    if freq != ref:
        raise ValueError(f"spectrometer frequency {freq} Hz differs from {source.name}: {ref} Hz")
    if sliced:
        check_slice_time(records)


def main(argv=None, *, sliced=False):
    target = Path("results/spectra") / ("slices" if sliced else "processed")
    parser = argparse.ArgumentParser(description=f"Validate every spectrum in {target.as_posix()}")
    parser.add_argument("--root", type=Path, default=Path.cwd(), help="project root (default: current directory)")
    parser.add_argument("--catalog-only", action="store_true",
                        help="Validate original source names and frequencies from pars_PBIAn.json without raw data files")
    if sliced:
        parser.add_argument("--layout", choices=("rows", "columns"), default="rows", help="text slice layout")
    args = parser.parse_args(argv)
    root = args.root.resolve()
    directory = root / target
    if not directory.is_dir():
        print(f"FAIL: {target.as_posix()}: directory does not exist")
        return 1

    files = sorted(path for path in directory.rglob("*") if path.is_file()
                   and path.suffix.lower() not in AUXILIARY_FORMATS and path.name not in {".gitkeep", ".DS_Store"})
    catalog = {}
    catalog_path = root / "data/raw_spectra/pars_PBIAn.json"
    if args.catalog_only and not files:
        print(f"FAIL: {target.as_posix()}: no saved spectra")
        return 1
    if files and (args.catalog_only or catalog_path.exists()):
        try:
            catalog = read_json(catalog_path)
            if not isinstance(catalog, dict):
                raise ValueError("expected a JSON object indexed by experiment_id")
        except (OSError, ValueError) as exc:
            print(f"FAIL: {catalog_path.relative_to(root).as_posix()}: {exc}")
            return 1

    failed = False
    for path in files:
        try:
            check_file(path, root, sliced=sliced, layout=getattr(args, "layout", "rows"), catalog=catalog,
                       catalog_only=args.catalog_only)
        except (OSError, ValueError, TypeError, KeyError, DecimalException, BadZipFile, pickle.UnpicklingError, EOFError) as exc:
            detail = str(exc).split("\n", 1)[0][:300]
            print(f"FAIL: {path.relative_to(root).as_posix()}: {detail}")
            failed = True
    if not failed:
        print(f"OK: {target.as_posix()}")
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
