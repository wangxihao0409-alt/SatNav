"""Offline regression tests. Real Qwen runs are separately archived."""
import json
import unittest
from unittest.mock import patch
from pathlib import Path
from tempfile import TemporaryDirectory
from course import llm_agent as agent, research, screening, crosscheck
from course.prior_compare import pick, simulate
from course.experiment import cases


def response(**data):
    return dict(content=json.dumps(data),finish="stop")


class TestScreening(unittest.TestCase):
    def test_alternative_queries(self):
        first={k:v[0] for k,v in screening.menu().items()}
        for k,v in screening.menu(first).items():
            self.assertNotIn(first[k],v)
            self.assertEqual(len(v),2)
        self.assertTrue(agent.valid_plan(first))
        self.assertFalse(agent.valid_plan({**first,"geometry":"URL: https://host"}))

    def test_wrong_span_kept_and_retried(self):
        with TemporaryDirectory() as d, patch.object(agent.local_llm,"generate",side_effect=[
                response(category="other",sentence="99"), response(category="other",sentence="2")]):
            record=("foo",0,0,0,"First sentence. Next one.",0)
            self.assertEqual(agent.identify(None,Path(d),record)["evidence"],"Next one.")
            self.assertEqual(len(list(Path(d).glob("*.response.json"))),2)

    def test_hallucinated_evidence_rejected(self):
        with TemporaryDirectory() as d, patch.object(agent.local_llm,"generate",return_value=
                response(category="other",sentence="fabricated text")):
            tag=agent.identify(None,Path(d),research.load("prior_art.json")[0])
            self.assertEqual(tag,dict(category="unverified",evidence=""))

    def test_failed_generation_cannot_be_mistaken_for_rules(self):
        with TemporaryDirectory() as d, patch.object(agent.local_llm,"server",side_effect=RuntimeError("mock")):
            with self.assertRaises(RuntimeError):
                agent.run(d)
            self.assertEqual(len(list(Path(d).glob("*/failure.json"))),1)
            self.assertFalse(list(Path(d).glob("*/review.md")))

    def test_empty_coverage_does_not_prove_novelty(self):
        notes=research.load("prior_art.json")
        self.assertEqual({r[0] for r in notes},set(screening.EXPECTED))
        self.assertFalse(any(4 in row for row in screening.COVERAGE.values()))
        self.assertEqual(screening.matches({}),0)
        self.assertEqual(screening.matches({k:{"category":v} for k,v in screening.EXPECTED.items()}),10)

    def test_doi_merge_preserves_snippet(self):
        d={}
        research.merge(d,research.item("Test","https://doi.org/Test",""),"Crossref")
        research.merge(d,research.item("Test","https://doi.org/test","word "*40+"robot winding number"),"OpenAlex")
        row=next(iter(d.values()))
        self.assertTrue(row["domain"])
        self.assertIn("winding",row["excerpt"])
        self.assertLessEqual(len(row["excerpt"].split()),18)

    def test_discrete_shift(self):
        self.assertEqual(pick((0,40,0),(8,16,0),[(0,0)],"baran_discrete"),5)
        self.assertEqual(pick((0,16,0),(8,40,0),[(0,0)],"baran_discrete"),3)

    def test_out_of_domain_reference_without_seeds(self):
        rows=[research.item("UAV navigation","a",""),research.item("Black-box Lipschitz","b","winding number")]
        top=crosscheck.priority(rows,[])[0]
        self.assertEqual(top["previous"],2)
        self.assertFalse(top["seed"])

    def test_conflict_is_flagged_not_deleted(self):
        rows=[research.item("UAV retransmission","a","")]
        tags=[dict(rank=1,url="a",category="adaptive_winding")]
        self.assertEqual(crosscheck.conflicts(tags,rows),[1])
        self.assertEqual(tags[0]["category"],"adaptive_winding")
        with self.assertRaises(ValueError):
            crosscheck.conflicts(tags,[research.item("other","b","")])

    def test_bibliographic_prefix(self):
        rows=[research.item("adaptive algorithms for problems involving black-box Lipschitz functions","a","")]
        self.assertEqual(crosscheck.priority(rows,research.load("prior_art.json"))[0]["seed"],"B04")
        self.assertEqual(crosscheck.citation_title("Unrelated article (appendix)"),"Unrelated article (appendix)")

    def test_no_duplicate_reads_or_wrong_direction(self):
        missing=set(range(4,17))
        for name,expected in [("reverse","FAIL"),("full","PASS")]:
            for method in ["midpoint","baran_discrete","joint"]:
                decision,reads=simulate(dict(cases(40))[name],missing,method)
                self.assertEqual(decision,expected)
                self.assertTrue(set(reads)<=missing)
                self.assertEqual(len(set(reads)),len(reads))
