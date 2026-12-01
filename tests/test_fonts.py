"""Under a Unicode engine (tectonic), a venue style that loads Times loses bold and italic unless fontspec maps it."""
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

from scientistcrew import stages


class FontTest(unittest.TestCase):
    def test_times_style_gets_tex_gyre_once(self):
        d = Path(tempfile.mkdtemp())
        (d / "cvpr.sty").write_text("% \\usepackage{times}\n\\RequirePackage{times}\n")
        cfg = SimpleNamespace(paper=d)
        tex = "\\documentclass{article}\n\\usepackage{cvpr}\n\\begin{document}\nx\n\\end{document}\n"
        out = stages.unicode_fonts(cfg, tex)
        self.assertIn("\\setmainfont{texgyretermes}", out)
        self.assertLess(out.index("fontspec"), out.index("\\begin{document}"))
        self.assertEqual(stages.unicode_fonts(cfg, out), out)

    def test_other_styles_are_left_alone(self):
        d = Path(tempfile.mkdtemp())
        (d / "venue.sty").write_text("% \\RequirePackage{times}\n\\RequirePackage{lmodern}\n")
        tex = "\\documentclass{article}\n\\begin{document}\nx\n\\end{document}\n"
        self.assertEqual(stages.unicode_fonts(SimpleNamespace(paper=d), tex), tex)


if __name__ == "__main__":
    unittest.main()


class TitleTest(unittest.TestCase):
    def test_long_scoped_title_is_flagged(self):
        from scientistcrew import story
        d = Path(tempfile.mkdtemp())
        main = d / "main.tex"
        main.write_text("\\title{Noise2Noise on 100\\src{a} Scenes Beats a Basic Masked-Pixel Blind-Spot Model on "
                        "13,600\\src{b} Scenes under Gaussian Noise at $\\sigma = 25$\\src{c}}\n")
        errs = story.title_problems(SimpleNamespace(paper=d))
        self.assertEqual(len(errs), 2, errs)
        main.write_text("\\title{A Second Shot Beats More Scenes for Noise2Noise}\n")
        self.assertEqual(story.title_problems(SimpleNamespace(paper=d)), [])
