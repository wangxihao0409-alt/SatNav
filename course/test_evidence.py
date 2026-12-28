"""Regression checks for claim boundaries, ranking and offline review."""
import unittest
from unittest.mock import patch
from pathlib import Path
from tempfile import TemporaryDirectory
from course import semantic as s, patent_search as p, desk


class Evidence(unittest.TestCase):
    def test_separate_claims(self):
        page = '<div class="claim" num="001"><div>中点</div></div><div class="claim" num="2">重传</div>'
        rows=p.analyze(page)
        self.assertEqual([list(x["hits"]) for x in rows],[["中点"],["补查"]])

    def test_abstract_excluded(self):
        self.assertFalse(p.analyze("<p>adaptive sampling retransmission</p>"))

    def test_invalid_number(self):
        with self.assertRaises(ValueError):
            p.inspect(dict(number="../../file",lang="zh"))

    def test_retry_reuses_success(self):
        import json
        with TemporaryDirectory() as d,patch.object(p,"load",return_value=[]),patch.object(p,"discover") as discover,patch.object(p,"inspect") as inspect:
            root=Path(d)
            x=dict(number="CN123456B",lang="zh",title="test")
            old=dict(events=[dict(query="test",results=[x])],publications=[dict(x,claims=[dict(number=1,hits={})])])
            (root/"patent-audit.json").write_text(json.dumps(old))
            folder=p.run(root,retry=root)
            self.assertIn("复用",(folder/"review.md").read_text(encoding="utf8"))
            discover.assert_not_called()
            inspect.assert_not_called()

    def test_bad_cache(self):
        with TemporaryDirectory() as d:
            (Path(d)/"tokenizer.json").write_bytes(b"bad")
            with self.assertRaises(ValueError):
                s.model_file(Path(d),"tokenizer.json",False)

    def test_fusion_tie(self):
        rows=[dict(title=k,url=k) for k in "ab"]
        results=s.combine(rows,[dict(a=0.1),dict(a=0.8)])
        self.assertEqual(results[0]["url"],"a")
        self.assertEqual(results[0]["semantic"],2)
        with self.assertRaises(ValueError):
            s.metrics(results,{"a":1})

    def test_archived_metrics(self):
        ranked=desk.read(desk.PAPERS/"ranked.json")
        labels=desk.read(desk.ROOT/"benchmark.json")["labels"]
        self.assertEqual(s.metrics(ranked,{x["url"]:x["keep"] for x in labels}),desk.read(desk.PAPERS/"metrics.json"))

    def test_bad_link(self):
        with self.assertRaises(ValueError):
            desk.build([dict(url="javascript:alert()")],[],{})
