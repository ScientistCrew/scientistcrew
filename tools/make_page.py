"""Build docs/index.html (the GitHub Pages site) and the example page images from examples/demo/output/.

Run after copying a finished demo run's paper to examples/demo/output/:  python tools/make_page.py
"""
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
OUT = ROOT / "examples" / "demo-output"
URL = "https://thanh-huy-nguyen.github.io/scientistcrew/"


def page_images(n=2):
    import pymupdf
    doc = pymupdf.open(str(OUT / "paper.pdf"))
    names = []
    for i in range(min(n, len(doc))):
        pix = doc[i].get_pixmap(dpi=110)
        name = f"example_p{i + 1}.png"
        pix.save(str(DOCS / "assets" / name))
        names.append(name)
    return names, len(doc)


def stats():
    st = json.loads((OUT / "run_summary.json").read_text())
    return st


TEAM = [
    ("Discovery", "A scout maps the repository; an experimentalist records the setup from the code; a results analyst "
     "writes a recipe per number; a statistician adds a paired test per comparison.",
     "setup facts quote their source; verdicts match p-values"),
    ("Literature", "A searcher maps the field right after the scout; readers card each paper from its abstract, in "
     "parallel; a librarian adds the official entries.", "only papers a search returned; nothing typed"),
    ("Story", "A cartographer builds the claim ledger; three architects pitch storylines and a panel picks one; an "
     "outliner plans the paper; a terminologist fixes the names.", "every claim has evidence, scope and strength"),
    ("Visuals", "A figure planner specs each figure; a plot maker and a diagram artist draw them from code; a critic "
     "sends weak ones back; a table setter builds tables from recipes.", "figures pass lint at print size"),
    ("Writing", "Writers draft sections in parallel, with contests for the abstract and introduction; an editor makes "
     "one paper; line editors polish each section.", "every number recomputes at each edit"),
    ("Checking", "A claim auditor checks every claim sentence; a citation auditor checks every citing sentence against "
     "the cited paper; a typesetter fixes layout.", "flagged sentences must change"),
    ("Review", "Reviewers for your venue score the paper; an area chair ranks the changes; a reviser makes them.",
     "kept only if the score holds, else rolled back"),
    ("Venue study", "Reads the target venue's recent papers on the same topic and writes a playbook for framing, "
     "Figure 1, contributions and emphasis.", "every quote occurs in the exemplar's PDF"),
    ("Finish", "A compliance agent meets the venue's requirements, proofreaders polish each section, and a layout "
     "inspector reads every rendered page and routes each flaw to its owner.", "pages inspected; nothing rewritten"),
]


def examples():
    """Render the first pages of the three example papers and describe each from its run summary."""
    import pymupdf
    specs = [("demo", "Label noise", "A small digits study: does filtering noisy labels recover accuracy?"),
             ("denoise", "Denoising", "A vision study of self-supervised denoising on GPU runs."),
             ("petseg", "Pet segmentation", "A vision study of pet segmentation with a lighter model.")]
    out = []
    for key, name, what in specs:
        d = ROOT / "examples" / f"{key}-output"
        st = json.loads((d / "run_summary.json").read_text())
        doc = pymupdf.open(str(d / "paper.pdf"))
        pages = []
        for i in range(min(3, len(doc))):
            fn = f"ex_{key}_{i + 1}.png"
            doc[i].get_pixmap(dpi=100).save(str(DOCS / "assets" / fn))
            pages.append(f"assets/{fn}")
        shutil.copy2(d / "paper.pdf", DOCS / "assets" / f"example_{key}.pdf")
        out.append({"name": name, "pdf": f"assets/example_{key}.pdf", "pages": pages,
                    "blurb": f"{what} {len(doc)} pages, {st['tagged']} tagged numbers that recompute, {st['citations']} "
                             f"fetched citations, {st['sessions']} agent sessions."})
    return out


CREW = [("Discovery", 0, "#A08CCB", "flask"), ("Literature", 0, "#A08CCB", "book"), ("Venue study", 0, "#A08CCB", "stack"),
        ("Story", 1, "#7C5FB0", "map"), ("Visuals", 1, "#7C5FB0", "palette"), ("Writing", 2, "#5A3592", "pen"),
        ("Checking", 2, "#5A3592", "shield"), ("Review", 3, "#3B1D6B", "clip"), ("Finish", 3, "#3B1D6B", "rosette")]


def build():
    (DOCS / "assets").mkdir(parents=True, exist_ok=True)
    for f in ("banner.png", "pipeline.png", "social_preview.png", "fig1.png", "fig2.png"):
        if (ROOT / "assets" / f).exists():
            shutil.copy2(ROOT / "assets" / f, DOCS / "assets" / f)
    s = stats()
    info = {n: (d, c) for n, d, c in TEAM}
    team = [{"name": n, "ph": ph, "c": c, "p": p, "desc": info[n][0], "chk": info[n][1]} for n, ph, c, p in CREW]
    html = (ROOT / "tools" / "page_template.html").read_text()
    html = (html.replace("{{URL}}", URL).replace("{{TAGGED}}", str(s["tagged"]))
            .replace("{{TEAM}}", json.dumps(team)).replace("{{EXAMPLES}}", json.dumps(examples())))
    (DOCS / "index.html").write_text(html)
    print("wrote docs/index.html")


if __name__ == "__main__":
    build()
