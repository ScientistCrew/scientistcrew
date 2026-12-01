"""Scope checks in code: sentences that claim more than the study tested.

Hand audits of agent-written papers find one error far more often than wrong numbers: a sentence whose scope is
wider than the evidence ("label noise lowers the accuracy of linear classifiers" when only logistic regression was
run), or a universal word over a result that has exceptions ("on every split" for 19 of 20). A model auditor misses
these when the sentence sounds like background. Two rules, both checked here in code:

1. Limits. The claim ledger lists the broader classes the study did not test (`limits`: a term, what was tested
   instead, and why it matters). A sentence that uses a limit term must carry a citation (the claim is someone
   else's), or say it as a limit ("only", "not", "whether", "future work", ...). Otherwise it is an error the writer
   must fix by naming what was tested.

2. Universal words. A sentence with "every", "all", "always", "consistently", ... must have an audit finding. When
   that finding names a ledger claim, the claim needs a `holds` count, two recipes giving the settings where it
   holds and the settings it covers, and the counts must be equal for the sentence to stand.
"""
from __future__ import annotations

import re
from pathlib import Path

from .config import Config

UNIVERSAL = re.compile(r"\b(every|all|always|each|consistently|uniformly|never|none of|without exception|"
                       r"invariably|in any|any\s+(?:setting|dataset|model|condition))\b", re.I)
LIMIT_WORDS = re.compile(r"\b(only|not|no|nothing|neither|nor|cannot|untested|whether|future|remains?|beyond|leave|left|limit(?:s|ed|ation)?|"
                         r"open question|we do not know|unclear|outside)\b|n't\b", re.I)
SETUP_WORDS = re.compile(r"\b(train(?:s|ed)?|use[sd]?|run[s]?|ran|set(?:s)?|draw[sn]?|drew|resiz(?:e|ed)|follow(?:s|ed)?|"
                         r"report(?:s|ed)?|share[sd]?|fix(?:es|ed)?|appl(?:y|ies|ied)|implement(?:s|ed)?)\b", re.I)
CITE = re.compile(r"\\(?:cite[tp]?|citeauthor|citeyear)\*?(?:\[[^\]]*\])*\{")
COMMENT = re.compile(r"(?<!\\)%.*")
ENV_SKIP = re.compile(r"\\begin\{(tabular\*?|table\*?|equation\*?|align\*?)\}.*?\\end\{\1\}", re.S)


def _clean(tex: str) -> str:
    tex = "\n".join(COMMENT.sub("", ln) for ln in tex.splitlines())
    return ENV_SKIP.sub(" ", tex)


def sentences(tex: str) -> list[str]:
    """Sentences of a LaTeX source, roughly: comments and tables dropped, split at . ? ! before a capital or \\."""
    t = re.sub(r"\s+", " ", _clean(tex))
    t = re.sub(r"\\(?:section|subsection|subsubsection|paragraph)\*?\{([^}]*)\}", r"\1. ", t)
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z\\])", t)
    return [p.strip() for p in parts if len(p.strip()) > 3]


def plain(s: str) -> str:
    """A sentence as a reader sees it: tags, references and most commands removed (for matching terms)."""
    s = re.sub(r"\\src\{[^}]*\}", "", s)
    s = re.sub(r"\\(?:ref|eqref|cref|Cref|label|cite[tp]?)\*?\{[^}]*\}", "", s)
    s = re.sub(r"\\[a-zA-Z]+\*?(?:\[[^\]]*\])?", " ", s)
    return re.sub(r"\s+", " ", s.replace("{", "").replace("}", "")).strip()


def _term_re(term: str) -> re.Pattern:
    words = [re.escape(w) for w in term.lower().split()]
    if words:
        words[-1] += r"(?:s|es)?"           # plural or singular of the last word
    return re.compile(r"\b" + r"[\s-]+".join(words) + r"\b", re.I)


def limits(cfg: Config) -> list[dict]:
    from . import ledger
    return [x for x in (ledger.load(cfg).get("limits") or []) if isinstance(x, dict) and x.get("term")]


def section_texts(cfg: Config, files: list[str] | None = None) -> dict[str, str]:
    from . import latex
    paths = [Path(f) for f in files] if files else [p for p in latex.included(cfg.paper) if p.name != "main.tex"]
    if not paths:
        paths = sorted(p for p in cfg.paper.glob("*.tex") if p.name != "main.tex")
    return {p.stem: p.read_text(errors="replace") for p in paths if p.exists() and p.suffix == ".tex"}


STOP = set("the and for with only one two three four five this that from which were was are into over under each "
           "both than then also when same other more most less some such per not".split())


def _tested_words(lim: dict) -> set[str]:
    term = set(str(lim.get("term", "")).lower().split())
    return {w for w in re.findall(r"[a-z][a-z-]{3,}", str(lim.get("tested", "")).lower()) if w not in STOP | term}


def limit_hits(texts: dict[str, str], lims: list[dict]) -> list[tuple[str, str, dict]]:
    """(file, sentence, limit) for every sentence that uses a limit term as if the study had tested it.

    A sentence passes when it cites other work, says it as a limit ("only", "not", "whether", "future"), or also
    names what was tested (a word of the limit's `tested`, e.g. "logistic regression"). Related-work files are
    skipped: their sentences are about cited work."""
    out = []
    for name, tex in texts.items():
        if "related" in name.lower():
            continue
        for s in sentences(tex):
            if CITE.search(s):
                continue
            p = plain(s)
            if LIMIT_WORDS.search(p):
                continue
            low = p.lower()
            for lim in lims:
                if _term_re(lim["term"]).search(p):
                    if not any(re.search(r"\b" + re.escape(w), low) for w in _tested_words(lim)):
                        out.append((name, s, lim))
                    break
    return out


def limit_problems(cfg: Config, files: list[str] | None = None) -> list[str]:
    lims = limits(cfg)
    if not lims:
        return []
    errs = []
    for name, s, lim in limit_hits(section_texts(cfg, files), lims):
        p = plain(s)
        short = p if len(p) < 160 else p[:157] + "..."
        errs.append(f"scope: {name}.tex: \"{short}\" says \"{lim['term']}\", but the study tested "
                    f"{lim.get('tested', 'less')} (ledger limits). Name what was tested, cite work that "
                    "shows the broader claim, or state it as a limit.")
    return errs


def universal_sentences(cfg: Config, files: list[str] | None = None) -> dict[str, list[str]]:
    """{file: [sentences that use a universal word about the study's results]}: no citation, not a setup sentence."""
    out: dict[str, list[str]] = {}
    for name, tex in section_texts(cfg, files).items():
        for s in sentences(tex):
            p = plain(s)
            if not UNIVERSAL.search(p) or CITE.search(s):
                continue
            if SETUP_WORDS.search(p) and not re.search(r"\b(beat|outperform|improv|better|wors|higher|lower|win|"
                                                       r"exceed|gain|drop|reduc|increas|hold)", p, re.I):
                continue
            out.setdefault(name, []).append(s)
    return out


def holds_problems(cfg: Config, numbers: dict) -> list[str]:
    """Ledger claims whose text uses a universal word need `holds` (count, of), and the counts must match."""
    from . import ledger
    good = {k: v for k, v in numbers.items() if isinstance(v, dict) and "value" in v and not v.get("error")}
    errs = []
    for c in ledger.load(cfg).get("claims") or []:
        if c.get("strength") == "unsupported" or not UNIVERSAL.search(str(c.get("text", ""))):
            continue
        cid, h = c.get("id", "?"), c.get("holds") or {}
        if not h:
            errs.append(f"claim {cid}: its text says \"{UNIVERSAL.search(c['text']).group(0)}\"; add `holds`: "
                        "{\"count\": recipe giving the settings where it holds, \"of\": recipe giving the settings "
                        "it covers}, or reword it without a universal")
            continue
        missing = [h.get(k) for k in ("count", "of") if h.get(k) not in good]
        if missing:
            errs.append(f"claim {cid}: holds key(s) {', '.join(map(str, missing))} are not working recipes")
            continue
        n, of = float(good[h["count"]]["value"]), float(good[h["of"]]["value"])
        if n != of and c.get("strength") == "strong":
            errs.append(f"claim {cid}: says \"{UNIVERSAL.search(c['text']).group(0)}\" but holds in {n:g} of {of:g}; "
                        f"write \"{n:g} of {of:g}\" (or narrow the scope to where it holds) and keep it strong, or mark "
                        "it weak")
    return errs


def holds_complete(cfg: Config, numbers: dict, cid: str) -> bool | None:
    """True when ledger claim `cid` has a holds count equal to its total; None when it has no holds count."""
    from . import ledger
    good = {k: v for k, v in numbers.items() if isinstance(v, dict) and "value" in v and not v.get("error")}
    for c in ledger.load(cfg).get("claims") or []:
        if c.get("id") == cid:
            h = c.get("holds") or {}
            if h.get("count") in good and h.get("of") in good:
                return float(good[h["count"]]["value"]) == float(good[h["of"]]["value"])
            return None
    return None


def limits_validate(led: dict) -> list[str]:
    errs = []
    lims = led.get("limits")
    if not isinstance(lims, list) or not lims:
        return ["the ledger needs `limits`: the broader classes the study did not test (model families, data types, "
                "noise types, scales, domains), each {\"term\", \"tested\", \"why\"}; at least 2"]
    for i, x in enumerate(lims, 1):
        if not isinstance(x, dict) or not x.get("term") or not x.get("tested"):
            errs.append(f"limit {i}: needs `term` (the broader class, as a writer would say it) and `tested`")
        elif len(str(x["term"]).split()) > 4:
            errs.append(f"limit {i}: `term` {x['term']!r} should be the short phrase a sentence would use "
                        "(1 to 4 words); put the explanation in `why`")
    if len(lims) < 2:
        errs.append("the ledger lists fewer than 2 limits; name every broader class a reader could generalize to")
    return errs
