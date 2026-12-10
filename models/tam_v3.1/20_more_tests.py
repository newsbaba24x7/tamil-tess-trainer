#!/usr/bin/env python3
"""Summarise the tests of tam_v3.1 on tam_v3's other test sets, run with Tesseract 5.5.4
(197 whole pages, scanning resolution on test pages and old books, RANLP 2025, the Tamil OCR Benchmark, rendered lines,
camera photos, handwriting, speed per page), into results/more_tests_554.json.

The input is the folder of JSON reports that `tamtrain lines` and `tamtrain scans` wrote for these models
(maintainers only: the reports hold the OCR text of every line and page and are not published). Only
totals are written out. Scoring is tam_v3's: the same functions as tools/make_benchmark_page.py, and the
resolution tables use only the pages read at every level, with CER and WER pooled over those pages.

    python3 models/tam_v3.1/20_more_tests.py --reports work-v31-554/report \\
        --pages scans/wikisource --old-pages benchmarks/resolution/old-books-source
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))
from make_benchmark_page import RES_LEVELS, levenshtein, page_set_measures, prepare  # noqa: E402
import unicodedata  # noqa: E402

MODELS = {  # label in the reports -> label on the page
    "Stock tam (best)": "stock_best",
    "tam_v3": "tam_v3",
    "tam_v3.1 (best)": "v31_best",
    "tam_v3.1 (integer)": "v31_int",
    "tam_v3.1 (fast)": "v31_fast",
}


def r2(x: float) -> float:
    return round(float(x), 2)


def lines_summary(rep: dict, groups: tuple[str, ...] = ()) -> dict:
    out = {"lines": rep["lines"], "psm": rep["psm"], "raw": rep.get("raw", False), "crashed": len(rep.get("crashed", [])),
           "models": {}}
    for src, key in MODELS.items():
        g = rep["models"][src]["groups"]
        out["models"][key] = {"cer": r2(g["all"]["cer"]), "wer": r2(g["all"]["wer"])}
        for name in groups:
            out["models"][key][name] = {"lines": g[name]["lines"], "cer": r2(g[name]["cer"]), "wer": r2(g[name]["wer"])}
    return out


def pages_summary(rep: dict) -> dict:
    ids = sorted(set(rep["per_page"]) - set(rep.get("excluded", [])))
    stock = "Stock tam (best)"
    out = {"pages": len(ids), "psm": rep["psm"], "excluded": len(rep.get("excluded", [])), "crashed": len(rep.get("crashed", [])),
           "models": {}}
    for src, key in MODELS.items():
        x = rep["models"][src]
        cer = {i: rep["per_page"][i][src]["cer"] for i in ids}
        base = {i: rep["per_page"][i][stock]["cer"] for i in ids}
        out["models"][key] = {"cer": r2(x["cer"]), "tamil_cer": r2(x["tamil_cer"]), "wer": r2(x["wer"]),
                              # as on the tam_v3 page: better or worse by more than 0.5 CER points
                              "pages_better_than_stock": sum(cer[i] - base[i] < -0.5 for i in ids),
                              "pages_worse_than_stock": sum(cer[i] - base[i] > 0.5 for i in ids)}
    return out


def ranlp_spaces(ocr: dict) -> dict:
    """Where the RANLP 2025 errors come from: CER with every space removed, and spaces added or lost per line."""
    norm = lambda s: " ".join(unicodedata.normalize("NFC", s).split())  # noqa: E731
    out = {}
    for src, key in MODELS.items():
        e = n = extra = lost = 0
        for k, t in ocr["truth"].items():
            a, b = norm(t), norm(ocr["models"][src].get(k, ""))
            e += levenshtein(a.replace(" ", ""), b.replace(" ", "")); n += len(a.replace(" ", ""))
            extra += max(0, b.count(" ") - a.count(" ")); lost += max(0, a.count(" ") - b.count(" "))
        out[key] = {"cer_without_spaces": r2(100 * e / n), "spaces_added": extra, "spaces_lost": lost}
    return out


def resolution(reports: Path, source: dict, prefix: str, gt_dir: Path) -> dict:
    levels = {"as scanned": source}
    for d in RES_LEVELS:
        levels[f"{int(d)} DPI"] = json.loads((reports / f"{prefix}-{d}.json").read_text(encoding="utf-8"))
    skip = set(source.get("excluded", [])) | {p for r in levels.values() for p in r.get("crashed", [])}
    ids = sorted(set.intersection(*(set(r["per_page"]) for r in levels.values())) - skip)
    truth = {i: prepare((gt_dir / f"{i}.gt.txt").read_text(encoding="utf-8")) for i in ids}
    meas = page_set_measures(levels, ids, truth, list(MODELS))
    return {"pages": len(ids), "levels": list(levels),
            "models": {key: {lv: {"cer": r2(meas[lv][src]["cer"]), "wer": r2(meas[lv][src]["wer"])} for lv in levels}
                       for src, key in MODELS.items()}}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--reports", type=Path, required=True)
    ap.add_argument("--pages", type=Path, required=True, help="the 197 real test pages (.gt.txt)")
    ap.add_argument("--old-pages", type=Path, required=True, help="the old-book pages of the resolution test (.gt.txt)")
    ap.add_argument("--out", type=Path, default=Path(__file__).resolve().parent / "results" / "more_tests_554.json")
    a = ap.parse_args()
    load = lambda n: json.loads((a.reports / f"{n}.json").read_text(encoding="utf-8"))  # noqa: E731
    scans, old = load("scans"), load("old-books-source")
    speed = load("speed")
    out = {
        "tesseract": speed["tesseract"].replace("tesseract ", ""),
        "measured": "23 November 2026",
        "models": {v: k for k, v in MODELS.items()},
        "real_lines_psm13": lines_summary(load("real-test-lines-psm13")),
        "pages": pages_summary(scans),
        "resolution_real": resolution(a.reports, scans, "real-pages", a.pages),
        "resolution_old": resolution(a.reports, old, "old-books", a.old_pages),
        "ranlp2025": lines_summary(load("ranlp2025-raw-psm3")),
        "ranlp2025_spaces": ranlp_spaces(load("ranlp2025-raw-psm3.ocr")),
        "tamil_ocr_benchmark": lines_summary(load("tamil-ocr-benchmark")),
        "rendered_psm7": lines_summary(load("rendered-heldout"), ("held-out font",)),
        "rendered_psm13": lines_summary(load("rendered-heldout-psm13"), ("held-out font",)),
        "photos": lines_summary(load("appen-photo-lines-psm13"), ("book-contents-or-covers", "papers", "trade-documents",
                                                                  "notes", "whiteboard-blackboard")),
        "hw_lines": lines_summary(load("iiit-hw-test-lines")),
        "hw_words": lines_summary(load("iiit-hw-test-words")),
        "speed": {"pages": len(speed["pages"]), "runs": speed["runs"],
                  "models": {key: speed["models"][src] for src, key in MODELS.items()}},
    }
    a.out.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {a.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
