"""Проверка отчёта reports/fits/fits_report.tex.

Сверяет структуру (окружения, скобки), наличие рисунков и чисел:
параметры фитов берутся из results/tables/*.csv, литературные значения —
из заметок источников notes/*.md. Результат — JSON, код 0 при отсутствии
расхождений.

Запуск из корня проекта:
    ../.mars_env/bin/python src/agent_utils/check_fits_report.py \
        --report reports/fits/fits_report.tex \
        --out results/tables/fits_report_check.json
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import re
import sys

LIT_NOTES = {
    # заметка: [(значение в заметке, соответствующее значение в отчёте), ...]
    "Rehmat 2020": [("46.5", "1303", True), ("46.8", "1312", True), ("47.1", "1320", True),
                    ("4.2", "118", True), ("4.4", "123", True),
                    ("39.9", "0.193", False), ("7.7", "0.193", False)],
    "Rehmat 2021": [("139", "139", False)],
    "Chen 2023": [("179.8", "179.8", False)],
    "Chen 2025": [("1166", "1166", False), ("1625", "1625", False), ("1992", "1992", False),
                  ("0.12", "0.12", False), ("0.78", "0.78", False), ("2.0036", "2.0036", False),
                  ("2.0086", "2.0086", False), ("0.051", "0.051", False), ("0.138", "0.138", False)],
    "Dance 2008": [("74.96", "2101", True), ("8.01", "224.5", True), ("0.107", "0.107", False)],
}
MHZ_PER_MT = 28.0247


def read(path: str) -> str:
    with open(path, encoding="utf-8") as f:
        return f.read()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--report", default="reports/fits/fits_report.tex")
    ap.add_argument("--out", default="results/tables/fits_report_check.json")
    args = ap.parse_args()

    tex = read(args.report)
    problems: list[str] = []

    begins = re.findall(r"\\begin\{([^}]+)\}", tex)
    ends = re.findall(r"\\end\{([^}]+)\}", tex)
    if sorted(begins) != sorted(ends):
        problems.append(f"окружения не сбалансированы: begin={len(begins)} end={len(ends)}")
    depth = 0
    for ch in tex:
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth < 0:
                problems.append("лишняя закрывающая скобка")
                break
    if depth != 0:
        problems.append(f"дисбаланс фигурных скобок: {depth}")

    svg_dirs = re.findall(r"\{\.\./\.\./(results/fits/[^}]*)/\}", tex)
    svg_names = re.findall(r"\\includesvg\[[^\]]*\]\{([^}]+)\}", tex)
    missing_svg = []
    for name in svg_names:
        found = any(os.path.exists(os.path.join(d, name + ".svg")) for d in svg_dirs)
        if not found:
            missing_svg.append(name)
    if missing_svg:
        problems.append("не найдены SVG: " + ", ".join(missing_svg))

    # числа из таблиц фитов
    checked = []
    for path, keys in (
        ("results/tables/1d-fit_results.csv", ["D_MHz", "E_MHz", "g", "lw_Gs"]),
        ("results/tables/2d-fit_results.csv", ["t_x", "t_y", "t_z", "T_1"]),
    ):
        if not os.path.exists(path):
            problems.append(f"нет файла {path}")
            continue
        for row in csv.DictReader(open(path, encoding="utf-8")):
            for key in keys:
                val = float(row[key])
                for fmt in (f"{val:.4f}", f"{val:.3f}", f"{val:.2f}", f"{val:.1f}"):
                    if fmt in tex:
                        checked.append({"file": path, "fit": row["fit_id"], "key": key, "value": fmt})
                        break
                else:
                    problems.append(f"{path}:{row['fit_id']}:{key}={val} нет в отчёте")

    # литературные числа: значение должно быть в заметке, пересчёт — в отчёте
    for note, pairs in LIT_NOTES.items():
        path = os.path.join("notes", note + ".md")
        if not os.path.exists(path):
            problems.append(f"нет заметки источника {path}")
            continue
        note_text = read(path)
        for src, dst, convert in pairs:
            if src not in note_text:
                problems.append(f"{note}: значения {src} нет в заметке")
            if dst not in tex:
                problems.append(f"{note}: значения {dst} нет в отчёте")
            # арифметика пересчёта мТ -> МГц
            if not convert:
                continue
            mt, mhz = float(src), float(dst)
            if abs(mt * MHZ_PER_MT - mhz) > 1.0:
                problems.append(
                    f"{note}: пересчёт {src} мТ -> {mt * MHZ_PER_MT:.1f} МГц не равен {dst}")

    result = {
        "report": args.report,
        "environments": {"begin": len(begins), "end": len(ends)},
        "brace_depth": depth,
        "svg": {"count": len(svg_names), "missing": missing_svg},
        "numbers_checked": len(checked),
        "literature_notes": sorted(LIT_NOTES),
        "problems": problems,
        "status": "passed" if not problems else "failed",
    }
    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
    print(json.dumps({k: result[k] for k in ("status", "environments", "brace_depth", "svg", "numbers_checked")}, ensure_ascii=False))
    for p in problems[:10]:
        print("PROBLEM:", p)
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main())
