"""Бутстрэп остатков для сохранённого фита среза ВР ЭПР.

Без аргументов запускается MCP по stdio. Режим --run читает из stdin JSON
с аргументами инструмента и печатает таблицу. --selftest запускает пять
локальных подборов D на синтетическом срезе.

Данные и фит используют форматы штатного фиттера (CSV, NPY, NPZ).
Фит также может быть JSON с fields_T и intensity. В intensity хранится
фит в масштабе эксперимента. В NPZ параметры можно хранить как JSON-строку
в поле parameters; для обычного NPZ укажи отдельный снимок или словарь.
Интервалы процентильные, 95%, условные при выбранной модели и границах.
Ресэмплируются центрированные остатки на исходной сетке поля.
"""
import json
import re
import subprocess
import sys
from asyncio import to_thread
from contextlib import redirect_stdout
from functools import wraps
from itertools import count
from pathlib import Path
from typing import Any

MARS_ENV_PATH = '/mnt/c/Users/kurga/OneDrive/Документы/YSDA/AI4Science/.mars_env'

# MaRS, S=1, сетка ориентаций 8. К расчётному спектру добавлен шум.
TEST_FIELDS = [
    0.299, 0.3025, 0.306, 0.3095, 0.313, 0.3165, 0.32, 0.3235, 0.327,
    0.3305, 0.334, 0.3375, 0.341, 0.3445, 0.348, 0.3515, 0.355, 0.3585,
    0.362, 0.3655, 0.369, 0.3725, 0.376, 0.3795, 0.383, 0.3865, 0.39,
]
TEST_EXPERIMENT = [
    -0.05969142, -0.14551876, -0.33685458, -0.44713296, -0.51747294,
    -0.68571055, -0.68651994, -0.76268833, -0.91038965, -1.00000751,
    -0.97938170, -0.70769841, -0.30561309, -0.03436732, 0.28893980,
    0.61579065, 0.79460165, 0.76214484, 0.60606502, 0.54854041,
    0.50081938, 0.52573548, 0.45798910, 0.47652519, 0.36520267,
    0.12855273, 0.16141228,
]
TEST_MODEL = [
    -0.08833181, -0.18982279, -0.32734857, -0.46018172, -0.54770452,
    -0.59421115, -0.65820889, -0.78493907, -0.93540837, -1.0,
    -0.89787012, -0.64898673, -0.33154320, -0.00061790, 0.32171068,
    0.60152780, 0.77173154, 0.78206197, 0.67165109, 0.54655154,
    0.48465907, 0.47666610, 0.46113508, 0.39384063, 0.28228934,
    0.16684507, 0.08040310,
]
TEST_PARAMETERS = {
    "g_iso": 2.012, "D": {"value": 1.2e9, "bounds": [8e8, 1.6e9]}, "E": 1.2e8,
    "ham_strain": 0.0, "gauss": 0.0018, "lorentz": 0.0,
    "pop_x": 0.75, "pop_y": 0.20, "pop_z": 0.05, "basis": "xyz",
    "freq": 9.7e9, "temperature": 80.0, "mesh": 8, "harmonic": 0,
    "normalization": "nnls",
}

def project_root():
    module_path = Path(__file__).resolve()
    for root in (Path.cwd(), *module_path.parents, module_path.parents[2] / "my_project"):
        if (root / "src/fit_utils/normalization.py").is_file():
            return root
    raise FileNotFoundError("Запусти модуль из корня проекта с src/fit_utils.")

def existing_file(name):
    path = Path(name)
    if not path.is_file():
        raise FileNotFoundError(path)
    return path

def make_config(metadata, vary, normalization):
    from src.fit_utils.fit_parameters import ALIASES, DEFAULT_PARAMETERS, POP_NAMES, FitConfig

    selected = [ALIASES.get(key, key) for key in vary]
    settings = metadata.get("settings", metadata)
    raw = metadata.get("parameters", metadata)
    if "simulation" in metadata:
        sim = metadata["simulation"]
        settings = sim["settings"]
        raw = {**sim["hamiltonian"], **sim["populations"], **settings, "basis": sim["population_basis"]}
    raw = {**dict(zip(POP_NAMES, raw.get("pop", ()))), **raw}
    specs = {}
    for key, value in raw.items():
        name = ALIASES.get(key, key)
        if name in DEFAULT_PARAMETERS:
            specs[name] = dict(value) if isinstance(value, dict) else {"value": value}
    required = {"D", "E", "g_iso", "freq", "temperature", *POP_NAMES, *selected}
    missing = required - specs.keys()
    if missing or not selected or "basis" in selected:
        raise ValueError(f"Нужны параметры фита и числовые ключи vary. Отсутствуют: {sorted(missing)}.")
    for name in ("ham_strain", "gauss", "lorentz"):
        specs.setdefault(name, {"value": 0.0})
    for variable in metadata.get("variables", ()):
        key = variable["path"].rsplit(".", 1)[-1]
        name = ALIASES.get(key, key)
        if name in specs:
            specs[name].setdefault("bounds", variable["bounds"])
    for name in DEFAULT_PARAMETERS:
        spec = specs.setdefault(name, {})
        spec["vary"] = name in selected
        if spec["vary"] and "bounds" not in spec and (limits := DEFAULT_PARAMETERS[name]["bounds"]):
            lo, hi = limits
            value = spec["value"]
            if name in ("D", "E") and value < 0:
                lo, hi = -hi, -lo
            spec["bounds"] = [min(lo, value), max(hi, value + (hi-lo)/2) if value >= hi else hi]
    mode = metadata.get("fit_normalization", metadata.get("normalization", normalization))
    config = FitConfig(specs, {key: settings[key] for key in ("mesh", "harmonic") if key in settings},
                       normalization=mode)
    saved_values = {name: spec["value"] for name, spec in specs.items() if "value" in spec}
    return config, selected, config.check_point({**config.values(), **saved_values})

def resample(fields, experimental, fitted, metadata, vary, n_bootstrap, budget, seed, normalization="maxabs"):
    import numpy as np
    from src.fit_utils.cobyla_fit import run_cobyla

    config, selected, values = make_config(metadata, vary, normalization)
    residuals = np.asarray(experimental) - fitted
    residuals -= residuals.mean()
    rng = np.random.default_rng(seed)
    samples = {name: [] for name in selected}
    for index in range(n_bootstrap):
        synthetic = fitted + rng.choice(residuals, size=len(residuals), replace=True)
        result = run_cobyla(fields, synthetic, values, freq=values["freq"], temperature=values["temperature"],
                           config=config, budget=budget, seed=seed + index, backend="mars")
        for name in selected:
            samples[name].append(result["params"][name])
    intervals = {name: np.percentile(estimates, [2.5, 97.5]).tolist() for name, estimates in samples.items()}
    return {"confidence": 0.95, "n_bootstrap": n_bootstrap, "budget_per_fit": budget, "seed": seed,
            "normalization": config.normalization, "intervals": intervals, "values": values}

def table(report):
    lines = ["Параметр : значение фита : доверительный интервал"]
    for name, value in report["values"].items():
        interval = report["intervals"].get(name)
        text = "—" if interval is None else f"[{interval[0]:.9g}, {interval[1]:.9g}]"
        value = f"{value:.12g}" if isinstance(value, float) else value
        lines.append(f"{name} : {value} : {text}")
    return "\n".join(lines)

def save_copy(source, payload, report, archive=False):
    import numpy as np

    extension = ".npz" if archive else ".json"
    for index in count(1):
        number = "" if index == 1 else f"_{index}"
        path = source.with_name(f"{source.stem}_bootstrap{number}{extension}")
        try:
            handle = path.open("xb")
        except FileExistsError:
            continue
        with handle:
            if archive:
                np.savez_compressed(handle, **{**payload, "bootstrap": json.dumps(report, ensure_ascii=False)})
            else:
                handle.write((json.dumps({**payload, "bootstrap": report}, ensure_ascii=False, indent=2) + "\n")
                             .encode("utf-8"))
        return str(path)

def bootstrap_files(data_file, fit_file, vary, parameters_file=None, parameters=None,
                    n_bootstrap=100, budget=60, seed=42):
    import numpy as np
    from src.fit_utils.tpe_search import load_spectrum

    data_path, fit_path = existing_file(data_file), existing_file(fit_file)
    if parameters_file is not None and parameters is not None:
        raise ValueError("Укажи файл параметров или передай словарь parameters.")
    path = existing_file(parameters_file) if parameters_file is not None else None
    payload = {}
    if fit_path.suffix == ".npz":
        with np.load(fit_path, allow_pickle=False) as fit_archive:
            payload = dict(fit_archive)
    elif fit_path.suffix == ".json":
        payload = json.loads(fit_path.read_text(encoding="utf-8-sig"))
    if "fields_T" in payload:
        fit_fields, fitted = payload["fields_T"], payload["intensity"]
    else:
        fit_fields, fitted = load_spectrum(fit_path)
    metadata = json.loads(path.read_text(encoding="utf-8-sig")) if path is not None else parameters
    copy_fit = path is None and parameters is None
    if copy_fit:
        metadata = payload
        if fit_path.suffix == ".npz":
            raw = payload.get("parameters")
            metadata = json.loads(raw.item()) if raw is not None else None
    if not isinstance(metadata, dict) or not metadata or not vary:
        raise ValueError("Нужны параметры фита и непустой словарь vary; если их нет в фите, передай параметры отдельно.")
    fields, experimental = load_spectrum(data_path)
    fitted = np.interp(fields, fit_fields, fitted, left=np.nan, right=np.nan)
    normalization = str(np.asarray(payload.get("normalization", "maxabs")).item())
    report = resample(fields, experimental, fitted, metadata, vary, n_bootstrap, budget, seed, normalization)
    source = path if path is not None else fit_path
    output = save_copy(source, payload if copy_fit else metadata, report, copy_fit and fit_path.suffix == ".npz")
    return {"output": output, "table": table(report)}

def selftest():
    import numpy as np
    import torch

    torch.set_num_threads(1)
    report = resample(np.array(TEST_FIELDS), np.array(TEST_EXPERIMENT), np.array(TEST_MODEL),
                      TEST_PARAMETERS, {"D": None}, n_bootstrap=5, budget=30, seed=12)
    low, high = report["intervals"]["D"]
    if not 0 < low < high < np.inf:
        raise SystemExit("selftest: бутстрэп не получил ненулевой интервал для D.")
    print(table(report))

def serve():
    from mcp.server.fastmcp import Context, FastMCP
    from mcp.shared.exceptions import McpError
    from pydantic import BaseModel

    mcp = FastMCP("slice-bootstrap")

    class MarsLocation(BaseModel):
        directory: str

    async def request_mars_path(ctx):
        """Временное решение: получить новый путь от пользователя и обновить поле в модуле."""
        global MARS_ENV_PATH
        message = f"Среда MaRS не найдена по адресу {MARS_ENV_PATH}. Укажи полный WSL-путь к каталогу среды."
        try:
            reply = await ctx.elicit(message, schema=MarsLocation)
        except McpError as exc:
            raise RuntimeError(f"{message} Для этого клиента укажи путь вручную в MARS_ENV_PATH.") from exc
        if reply.action != "accept" or reply.data is None:
            raise RuntimeError("Смена пути MaRS отменена пользователем.")
        directory = Path(reply.data.directory.strip())
        if not directory.is_absolute() or not (directory / "bin/python").is_file():
            raise ValueError(f"Укажи полный WSL-путь к каталогу с bin/python. Получено: {directory}")
        project = project_root()
        copies = {Path(__file__).resolve(), project / "src/fit_utils/slice-bootstrap_mcp.py",
                  project.parent / "AI4Science/src/slice-bootstrap_mcp.py"}
        replacement = f"MARS_ENV_PATH = {str(directory)!r}".encode()
        for path in copies:
            if path.is_file():
                content = path.read_bytes()
                path.write_bytes(re.sub(rb"(?m)^MARS_ENV_PATH = [^\r\n]+", lambda _: replacement, content))
        MARS_ENV_PATH = str(directory)

    def with_mars_path(tool):
        @wraps(tool)
        async def call(ctx, **arguments):
            if not (Path(MARS_ENV_PATH) / "bin/python").is_file():
                await request_mars_path(ctx)
            return await to_thread(tool, ctx, **arguments)
        return call

    @mcp.tool()
    @with_mars_path
    def bootstrap_slice_fit(ctx: Context, data_file: str, fit_file: str, vary: dict[str, Any],
                            parameters_file: str | None = None, parameters: dict[str, Any] | None = None,
                            n_bootstrap: int = 100, budget: int = 60, seed: int = 42) -> dict[str, str]:
        """Оценить неопределённость параметров сохранённого фита среза ВР ЭПР.

        Вызывай для готового 1D-фита, когда нужны доверительные интервалы
        для D, E, g_iso, ширины линии или населённостей. Инструмент пересэмплирует
        центрированные остатки и повторяет локальный фит с помощью COBYLA в MaRS.

        data_file — путь к экспериментальному срезу. fit_file — путь к рассчитанному
        спектру в масштабе эксперимента. В vary задай имена оцениваемых параметров
        ключами словаря. Значения словаря игнорируются.
        Параметры по умолчанию читаются из fit_file. Их можно передать отдельно
        через parameters_file (JSON) или parameters (словарь).
        n_bootstrap задаёт число повторов, budget — бюджет вычислений целевой
        функции на повтор, seed — начальное значение генератора случайных чисел.

        Возвращает output (путь к новой копии фита или файла параметров) и table
        (таблицу исходных значений и 95%-ных процентильных интервалов). Для
        параметров, не выбранных в vary, в колонке интервала стоит прочерк.
        """
        request = dict(data_file=data_file, fit_file=fit_file, vary=vary, parameters_file=parameters_file,
                       parameters=parameters, n_bootstrap=n_bootstrap, budget=budget, seed=seed)
        command = [str(Path(MARS_ENV_PATH) / "bin/python"), "-B", __file__, "--worker"]
        result = subprocess.run(command, input=json.dumps(request, ensure_ascii=False), encoding="utf-8",
                                cwd=project_root(), capture_output=True)
        if result.returncode:
            raise RuntimeError(result.stderr.strip())
        return json.loads(result.stdout)

    mcp.run()

if __name__ == "__main__":
    args = sys.argv[1:]
    sys.path.insert(0, str(project_root()))
    if not args:
        serve()
    elif args == ["--selftest"]:
        selftest()
    elif args in (["--run"], ["--worker"]):
        with redirect_stdout(sys.stderr):
            report = bootstrap_files(**json.load(sys.stdin))
        print(json.dumps(report, ensure_ascii=False) if args == ["--worker"]
              else f"{report['table']}\nФайл: {report['output']}")
    else:
        raise SystemExit("Использование: slice-bootstrap_mcp.py [--selftest | --run < request.json]")
