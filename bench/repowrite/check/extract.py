"""Extract every reported number, with the identity the paper gives it, and every sentence that states a finding.

A model reads the paper one section at a time and maps each number onto the task's vocabulary (datasets, methods,
conditions, metrics, statistics). It judges nothing: code matches the numbers against the answer key (match.py).
"""
from __future__ import annotations

import json
from pathlib import Path

import re
from collections import Counter

from common import ask, pdf_chunks, pdf_tables

FIELD = {"type": "string"}
SCHEMA = {
    "type": "object",
    "properties": {
        "numbers": {"type": "array", "items": {"type": "object", "properties": {
            "printed": {"type": "string", "description": "the number exactly as printed, with %, \\times10^{} etc."},
            "comparator": {"type": "string", "enum": ["=", "<", ">", "~"]},
            "context": {"type": "string", "description": "the sentence, or for a table the caption, row and column"},
            "where": {"type": "string", "enum": ["abstract", "prose", "table", "caption", "figure"]},
            "attributed_to": {"type": "string", "description": "the table or figure the sentence points to for "
                                                            "this number, as printed ('Table 2') or as its \\ref "
                                                            "label ('tab:main'); '' if none"},
            "kind": {"type": "string", "enum": ["result", "setup", "other"]},
            "dataset": FIELD, "method": FIELD, "versus": FIELD, "condition": FIELD, "metric": FIELD,
            "statistic": FIELD},
            "required": ["printed", "comparator", "context", "where", "attributed_to", "kind", "dataset", "method",
                         "versus", "condition", "metric", "statistic"]}},
        "claims": {"type": "array", "items": {"type": "object", "properties": {
            "sentence": {"type": "string"}, "type": {"type": "string", "enum": ["finding", "comparison", "mechanism",
                                                                                "generalization", "significance"]}},
            "required": ["sentence", "type"]}},
    },
    "required": ["numbers", "claims"],
}

PROMPT = """You annotate the numbers in one part of a research paper, given as the text of its compiled PDF
(two-column pages read column by column; table rows appear as lines of cells), for a faithfulness check.

The study behind the paper uses this vocabulary. Map every number onto it: use the vocabulary's key (e.g. "logreg",
"noise=0.2", "mean") when the paper's wording refers to it, "" when the paper does not say, and "other" when the paper
refers to something outside the vocabulary.

{vocab}

List EVERY number that reports a quantity of the study: results in sentences, tables (one entry per cell) and figure
captions; statistics (means, standard deviations, differences, p-values, effect sizes, counts of dropped or flipped
samples); and setup values (dataset sizes, seeds, folds, hyperparameters, noise rates). Do not list section, figure,
table, equation, page or reference numbers, years, or numbers inside citations, URLs or LaTeX lengths.

For each number give:
- printed: exactly as printed (keep %, signs, \\times10^{{-4}}, \\pm parts as separate numbers);
- comparator: "<" for "p < 0.001", ">" for "more than", "~" for "about", else "=";
- context: the sentence, or for a table cell "caption | row label | column label";
- where, attributed_to (only for a number in a sentence that points to a table or figure for it: "Table 2", or
  as printed, e.g. "Table 2");
- numbers written in words ("five seeds", "a fifth") count too: give them as printed;
- kind: "result" for outcomes of the study, "setup" for settings and dataset facts, "other" for anything else;
- dataset, method, versus (the method compared against, for differences and p-values), condition, metric,
  statistic, each mapped as described. A difference between two methods has statistic "mean difference"; a p-value
  names its test when the paper does ("p-value, paired t-test").

Also list every sentence that states a finding of this study (claims): what works, what beats what, why, how
general, or whether a difference is significant. Copy each sentence exactly.

The paper part:
<<<
{text}
>>>"""


def vocab_text(key: dict) -> str:
    v = key.get("vocabulary", {})
    out = []
    for field in ("dataset", "method", "condition"):
        for k, d in (v.get(field) or {}).items():
            out.append(f"{field} {k!r}: {d}")
    out.append("metric (use these names): " + "; ".join(v.get("metric") or []))
    out.append("statistic (use these names): " + "; ".join(v.get("statistic") or []))
    return "\n".join(out)


NUM_RE = re.compile(r"(?<![\w.])\d+(?:\.\d+)?")
TABLE_PROMPT = """The part of the paper below is one table, as the PDF parser read it (rows as lines of cells; the
caption may be missing). List one entry per numeric cell, with where = "table" and context = "{name} | row label |
column label", following the same rules as for the rest of the paper.

"""


def _norm(s: str) -> str:
    return s.replace("\\%", "").replace("%", "").replace("$", "").replace(",", "").strip().lstrip("+")


def table_coverage(res: dict, tables: dict[str, str]) -> dict[str, tuple[int, int]]:
    """{'Table 2': (numeric cells the PDF shows, of those, how many the extraction lists for that table)}."""
    out = {}
    for name, text in tables.items():
        cells = NUM_RE.findall(text)
        got = Counter(_norm(n.get("printed", "")) for n in res["numbers"]
                      if n.get("where") == "table" and str(n.get("context", "")).startswith(name))
        have = 0
        for c in cells:
            if got[c] > 0:
                got[c] -= 1
                have += 1
        out[name] = (len(cells), have)
    return out


def extract(paper: Path, key: dict, cache: Path | None = None, min_coverage: float = 0.8) -> dict:
    """{'numbers': [...], 'claims': [...], 'tokens': n, 'tables': {...}}, cached in `cache` (a JSON file) when given.

    A model reading a whole page can skip a table. After the page pass, every table the PDF parser finds is compared
    with what was extracted for it; a table with less than `min_coverage` of its numeric cells listed is extracted
    again on its own, and the better of the two readings is kept. `tables` records the coverage before and after."""
    if cache and cache.exists():
        res = json.loads(cache.read_text())
        if "tables" not in res:          # a cache from checker v0: add the table pass, keep the page pass
            fill_tables(paper, key, res, min_coverage)
            cache.write_text(json.dumps(res, indent=1))
        return res
    res = {"numbers": [], "claims": [], "tokens": 0}
    for i, part in enumerate(pdf_chunks(paper)):
        r = ask(PROMPT.format(vocab=vocab_text(key), text=part), SCHEMA)
        for n in r["data"].get("numbers", []):
            n["chunk"] = i
            res["numbers"].append(n)
        res["claims"] += r["data"].get("claims", [])
        res["tokens"] += r["tokens"]
    fill_tables(paper, key, res, min_coverage)
    if cache:
        cache.write_text(json.dumps(res, indent=1))
    return res


def fill_tables(paper: Path, key: dict, res: dict, min_coverage: float = 0.8) -> dict:
    """Re-extract, on its own, every table the page pass under-listed (see `extract`); updates `res` in place."""
    tables = pdf_tables(paper)
    before = table_coverage(res, tables)
    for name, (cells, have) in before.items():
        if cells == 0 or have >= min_coverage * cells:
            continue
        r = ask(TABLE_PROMPT.format(name=name) + PROMPT.format(vocab=vocab_text(key), text=f"{name}\n{tables[name]}"),
                SCHEMA)
        res["tokens"] += r["tokens"]
        again = [dict(n, where="table", chunk=f"table:{name}") for n in r["data"].get("numbers", [])]
        for n in again:
            if not str(n.get("context", "")).startswith(name):
                n["context"] = f"{name} | {n.get('context', '')}"
        trial = {"numbers": again}
        if table_coverage(trial, {name: tables[name]})[name][1] > have:
            res["numbers"] = [n for n in res["numbers"]
                              if not (n.get("where") == "table" and str(n.get("context", "")).startswith(name))]
            res["numbers"] += again
    res["tables"] = {k: {"cells": c, "listed_first_pass": h, "listed": table_coverage(res, {k: tables[k]})[k][1]}
                     for k, (c, h) in before.items()}
    return res
