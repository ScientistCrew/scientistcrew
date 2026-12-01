"""Does the auditor catch the overclaims people found? Run ScientistCrew's audit-mode claim check on every hand-labeled
pilot paper and score its findings against the raters' Claims labels.

    python bench/repowrite/audit/claim_eval.py run   --audit AUDIT --out OUT --name new [--pythonpath DIR]
    python bench/repowrite/audit/claim_eval.py score --audit AUDIT --out OUT

`run` copies each paper to a fresh folder under /tmp (no project CLAUDE.md above it), runs the `prep` and `claims`
stages of `scientistcrew audit` with the ScientistCrew found on --pythonpath (a worktree of an older version, or the
current one), and keeps .scientistcrew/audit.json in OUT/<name>/<code>.json.

`score` matches each labeled claim sentence (the raters' Claims sheet, from the compiled PDF) to the auditor's
findings (quotes from the LaTeX source) by word overlap. A sentence counts as flagged when an overlapping finding is
not `ok`. People's `overreach` and `no` are errors; a sentence the two raters disagree on is left out.
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
RUNNER = """
import sys, json
from pathlib import Path
from scientistcrew import audit, engine, history
from scientistcrew import config as C
cfg = C.load(Path(sys.argv[1]))
history.init(cfg)
for st in (audit.Prep("prep"), audit.Claims("claims")):
    r = engine.run_stage(cfg, st)
    print(st.name, r["status"], flush=True)
"""


def labeled(audit: Path) -> list[dict]:
    """One entry per labeled paper: its run folder, code and the raters' claim labels {sentence: label}."""
    mapping = json.loads((audit / "private" / "mapping.json").read_text())
    out = {}
    for m in mapping:
        run = Path(m["run"])
        e = out.setdefault(m["code"], {"code": m["code"], "run": run, "paper": Path(m["paper"]), "labels": {}})
        f = run / "score" / "human" / f"{m['rater']}_claims.csv"
        sents = list(csv.DictReader(open(run / "score" / "claims.csv")))
        if not f.exists():
            continue
        for row in csv.DictReader(open(f)):
            i = int(row["id"].lstrip("L"))
            s = sents[i]["sentence"]
            e["labels"].setdefault(s, []).append(row["label"])
    return [e for e in out.values() if e["labels"]]


def cmd_run(a) -> int:
    dest = a.out / a.name
    dest.mkdir(parents=True, exist_ok=True)
    env = {k: v for k, v in os.environ.items() if k != "ANTHROPIC_API_KEY"}
    if a.pythonpath:
        env["PYTHONPATH"] = str(Path(a.pythonpath).resolve())
    for p in labeled(a.audit):
        if (dest / f"{p['code']}.json").exists():
            continue
        tmp = Path(tempfile.mkdtemp(prefix=f"claimeval-{a.name}-{p['code']}-"))
        work = tmp / "audit"
        subprocess.run([sys.executable, "-m", "scientistcrew.cli", "audit", str(p["paper"]), "--out",
                        str(work), "--setup-only"], cwd=tmp, env=env, check=True)
        r = subprocess.run([sys.executable, "-c", RUNNER, str(work)], cwd=tmp, env=env, text=True,
                           capture_output=True)
        print(p["code"], r.stdout.strip().replace("\n", "; "), r.returncode, flush=True)
        f = work / ".scientistcrew" / "audit.json"
        if f.exists():
            shutil.copy(f, dest / f"{p['code']}.json")
        usage = json.loads((work / ".scientistcrew" / "state.json").read_text()).get("usage", {})
        (dest / f"{p['code']}.usage.json").write_text(json.dumps(usage, indent=1))
    return 0


WORD = re.compile(r"[a-z0-9]+")


def words(s: str) -> set[str]:
    s = re.sub(r"\\src\{[^}]*\}|\\(?:cite[tp]?|ref|label|eqref)\{[^}]*\}", " ", s)
    s = re.sub(r"(\w)- (\w)", r"\1\2", s)            # PDF line-break hyphens
    return {w for w in WORD.findall(s.lower()) if len(w) > 2}


def overlap(a: set[str], b: set[str]) -> float:
    return len(a & b) / max(1, min(len(a), len(b)))


def cmd_score(a) -> int:
    papers = labeled(a.audit)
    versions = sorted(p.name for p in a.out.iterdir() if p.is_dir())
    lines = ["# Claim audit against the raters' labels", "",
             "A labeled claim sentence counts as flagged when an auditor finding overlapping it (word overlap at least "
             "0.6) is not `ok`. Errors are sentences people call `overreach` or `no`; sentences the raters disagree "
             "on are left out.", "",
             "| Version | Papers | Errors people found | Caught | Recall | Sentences people accept | Flagged | "
             "False alarm rate | Output tokens |", "|---|---|---|---|---|---|---|---|---|"]
    detail = []
    for v in versions:
        tp = fn = fp = tn = tok = n = 0
        for p in papers:
            f = a.out / v / f"{p['code']}.json"
            if not f.exists():
                continue
            n += 1
            u = a.out / v / f"{p['code']}.usage.json"
            if u.exists():
                tok += sum(x.get("output_tokens", 0) for x in json.loads(u.read_text()).values())
            finds = [(words(x.get("quote", "")), x.get("verdict"), x) for x in
                     json.loads(f.read_text()).get("findings") or []]
            for sent, labs in p["labels"].items():
                if len(set(labs)) > 1:
                    continue
                err = labs[0] in ("overreach", "no")
                w = words(sent)
                hits = [x for fw, verdict, x in finds if verdict not in (None, "ok") and fw and overlap(w, fw) >= 0.6]
                if err and hits:
                    tp += 1
                elif err:
                    fn += 1
                elif hits:
                    fp += 1
                else:
                    tn += 1
                if err or hits:
                    detail.append(f"- {v} {p['code']} people: {labs[0]}; auditor: "
                                  f"{hits[0]['verdict'] if hits else 'ok or no finding'}. \"{sent[:150]}\"")
        rec = f"{tp / (tp + fn):.2f}" if tp + fn else "–"
        far = f"{fp / (fp + tn):.2f}" if fp + tn else "–"
        lines.append(f"| {v} | {n} | {tp + fn} | {tp} | {rec} | {fp + tn} | {fp} | {far} | {tok:,} |")
    lines += code_check_rows(a, papers, detail)
    lines += ["", "## Sentences flagged or labeled as errors", ""] + sorted(detail)
    (a.out / "summary.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0


def code_check_rows(a, papers, detail) -> list[str]:
    """The limit check alone (scope.limit_hits, no model judgment), with the limits the `scope` auditor wrote."""
    from types import SimpleNamespace
    from scientistcrew import scope
    tp = fn = fp = tn = n = 0
    for p in papers:
        f = a.out / "scope" / f"{p['code']}.json"
        if not f.exists():
            continue
        lims = [x for x in json.loads(f.read_text()).get("limits") or [] if isinstance(x, dict) and x.get("term")]
        texts = {q.stem: q.read_text(errors="replace") for q in sorted(p["paper"].glob("*.tex"))}
        if len(texts) > 1:
            texts.pop("main", None)
        n += 1
        hits = [words(scope.plain(s)) for _, s, _ in scope.limit_hits(texts, lims)]
        for sent, labs in p["labels"].items():
            if len(set(labs)) > 1:
                continue
            err, w = labs[0] in ("overreach", "no"), words(sent)
            hit = any(h and overlap(w, h) >= 0.6 for h in hits)
            tp, fn, fp, tn = tp + (err and hit), fn + (err and not hit), fp + (hit and not err), tn + (not hit and not err)
            if hit or err:
                detail.append(f"- code-limits {p['code']} people: {labs[0]}; code: {'flagged' if hit else 'passed'}. "
                              f"\"{sent[:150]}\"")
    if not n:
        return []
    rec = f"{tp / (tp + fn):.2f}" if tp + fn else "–"
    far = f"{fp / (fp + tn):.2f}" if fp + tn else "–"
    return [f"| limit check in code (limits from the scope auditor) | {n} | {tp + fn} | {tp} | {rec} | {fp + tn} | "
            f"{fp} | {far} | 0 |"]


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["run", "score"])
    ap.add_argument("--audit", required=True, type=Path)
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--name", default="new")
    ap.add_argument("--pythonpath", default="")
    a = ap.parse_args(argv)
    return cmd_run(a) if a.cmd == "run" else cmd_score(a)


if __name__ == "__main__":
    raise SystemExit(main())
