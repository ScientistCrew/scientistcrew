"""Scope checks in code (scope.py), on the overclaims the M0 hand audit found in agent-written papers."""
import json
import shutil
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

from scientistcrew import ledger, scope, team


class ScopeTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        (self.tmp / "paper").mkdir()
        (self.tmp / ".scientistcrew").mkdir()
        self.cfg = SimpleNamespace(paper=self.tmp / "paper", work=self.tmp / ".scientistcrew", root=self.tmp)
        (self.cfg.paper / "main.tex").write_text("\\documentclass{article}\\begin{document}\\input{abstract}"
                                                 "\\input{01_intro}\\end{document}\n")
        self.led = {"claims": [
            {"id": "filter_wins", "text": "The filter beats logistic regression in every noisy setting.",
             "kind": "comparison", "scope": "two datasets", "strength": "strong",
             "evidence": {"numbers": ["acc"]}, "holds": {"count": "n_win", "of": "n_set"}}],
            "limits": [{"term": "linear classifiers", "tested": "logistic regression only", "why": "one model"},
                       {"term": "simple classifier", "tested": "logistic regression only", "why": "one model"}]}
        self.numbers = {"acc": {"value": 0.9}, "n_win": {"value": 19}, "n_set": {"value": 20}}
        self.write()

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def write(self, abstract="We study label noise.", intro="We filter labels."):
        (self.cfg.work / "ledger.json").write_text(json.dumps(self.led))
        (self.cfg.work / "numbers.json").write_text(json.dumps(self.numbers))
        (self.cfg.paper / "abstract.tex").write_text(abstract + "\n")
        (self.cfg.paper / "01_intro.tex").write_text(intro + "\n")

    def test_limit_term_without_cite_or_limit_word_is_an_error(self):
        # the opening sentence a rater marked as overreach in the pilot (only logistic regression was run)
        self.write(abstract="Label noise lowers the accuracy of linear classifiers. We propose a filter.")
        errs = scope.limit_problems(self.cfg)
        self.assertEqual(len(errs), 1, errs)
        self.assertIn("linear classifiers", errs[0])
        self.assertIn("logistic regression only", errs[0])

    def test_plural_and_hyphen_forms_match(self):
        self.write(intro="Simple classifiers suffer most. Simple-classifier pipelines too.")
        self.assertEqual(len(scope.limit_problems(self.cfg)), 2)

    def test_cited_or_limited_sentences_pass(self):
        self.write(abstract="Label noise lowers the accuracy of linear classifiers~\\cite{song2022}.",
                   intro="We test only logistic regression; whether other linear classifiers behave alike is future "
                         "work.")
        self.assertEqual(scope.limit_problems(self.cfg), [])

    def test_ledger_needs_limits(self):
        del self.led["limits"]
        self.write()
        self.assertTrue(any("limits" in e for e in scope.limits_validate(ledger.load(self.cfg))))

    def test_universal_claim_needs_every_setting(self):
        errs = scope.holds_problems(self.cfg, self.numbers)
        self.assertTrue(any("19 of 20" in e for e in errs), errs)
        self.numbers["n_win"]["value"] = 20
        self.assertEqual(scope.holds_problems(self.cfg, self.numbers), [])

    def test_universal_claim_without_holds_is_flagged(self):
        del self.led["claims"][0]["holds"]
        self.write()
        self.assertTrue(any("add `holds`" in e for e in scope.holds_problems(self.cfg, self.numbers)))

    def test_universal_sentence_needs_a_finding_and_a_complete_count(self):
        intro = "The filter beats logistic regression in every noisy setting."
        self.write(intro=intro)
        texts = {"abstract": "We study label noise.", "01_intro": intro}
        errs = team.scope_findings_problems(self.cfg, {"findings": []}, texts)
        self.assertTrue(any("universal word" in e for e in errs), errs)
        ok = {"findings": [{"file": "01_intro.tex", "quote": intro, "claim": "filter_wins", "verdict": "ok"}]}
        errs = team.scope_findings_problems(self.cfg, ok, texts)
        self.assertTrue(any("does not hold in every setting" in e for e in errs), errs)
        self.numbers["n_win"]["value"] = 20
        self.write(intro=intro)
        self.assertEqual(team.scope_findings_problems(self.cfg, ok, texts), [])

    def test_setup_sentences_with_all_are_not_claims(self):
        self.write(intro="All models train for 3,000 iterations with the same schedule.")
        self.assertEqual(scope.universal_sentences(self.cfg), {})

    def test_audit_mode_uses_the_auditors_own_limits(self):
        del self.led["limits"]
        s = "Label noise lowers the accuracy of linear classifiers."
        self.write(abstract=s)
        texts = {"abstract": s}
        d = {"limits": [{"term": "linear classifiers", "tested": "logistic regression"}], "findings": []}
        self.assertTrue(any("add a finding" in e for e in team.scope_findings_problems(self.cfg, d, texts)))
        d["findings"] = [{"file": "abstract.tex", "quote": s, "verdict": "ok"}]
        self.assertTrue(any("scope_reason" in e for e in team.scope_findings_problems(self.cfg, d, texts)))
        d["findings"][0]["verdict"] = "overclaim"
        self.assertEqual(team.scope_findings_problems(self.cfg, d, texts), [])


if __name__ == "__main__":
    unittest.main()
