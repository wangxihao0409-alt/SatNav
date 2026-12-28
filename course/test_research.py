"""Offline regression suite. No account, network or model key needed."""
import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import requests
from course import research as a
from course.agent import run


class ResearchTests(unittest.TestCase):
    def test_abstract_order(self):
        data={"results":[{"id":"https://openalex.org/W1","title":"Drone",
                          "abstract_inverted_index":{"number":[1],"winding":[0]}}]}
        self.assertIn("绕向",next(a.parse("OpenAlex",data))["matches"])

    def test_two_sources_one_work(self):
        d={}
        a.merge(d,a.item("GPS","https://doi.org/10.1/ABC",""),"OpenAlex")
        a.merge(d,a.item("GPS","https://doi.org/10.1/abc","space time prism"),"Crossref")
        self.assertEqual(len(d),1)
        self.assertEqual(len(next(iter(d.values()))["sources"]),2)
        self.assertEqual(a.counts(d.values())["缺测"],1)

    def test_failed_request(self):
        with patch.object(a.requests,"get",side_effect=requests.Timeout()),patch.object(a.time,"sleep"):
            result=a.fetch(("Crossref","UAV",5))
        self.assertEqual(result["status"],"failed")
        self.assertEqual(len(result["errors"]),2)

    def test_no_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp,contextlib.redirect_stdout(io.StringIO()):
            first=run("UAV",False,tmp)
            old=(first/"audit.json").read_bytes()
            second=run("UAV",False,tmp)
            self.assertNotEqual(first,second)
            self.assertEqual((first/"audit.json").read_bytes(),old)
            self.assertTrue((second/"source"/"research.py").exists())

    def test_feedback(self):
        def mock(job):
            return dict(query=job[1],source=job[0],status="ok",errors=[],
                        hits=[a.item("Drone winding number","https://doi.org/10.1/t","adaptive sampling")])
        with tempfile.TemporaryDirectory() as tmp,patch.object(a,"fetch",side_effect=mock),contextlib.redirect_stdout(io.StringIO()):
            p=a.run("UAV",True,tmp,lambda g,h,plan:plan)
            plan=json.loads((p/"plan-2.json").read_text(encoding="utf8"))
            self.assertIn("missing data",plan["plan"][0])

    def test_missed_titles(self):
        a1=a.item("UAV trajectory analysis considering missing data","test1","")
        a2=a.item("Telemetry system using retransmission","test2","")
        self.assertIn("缺测",a1["matches"])
        self.assertIn("补查",a2["matches"])
        self.assertTrue(a2["domain"])

    def test_false_match(self):
        cutting=a.item("Cutting trajectory based on winding number","test1","")
        flight=a.item("UAV trajectory","test2","")
        self.assertFalse(cutting["domain"])
        self.assertEqual(a.rank([cutting,flight],"trajectory")[0],flight)

    def test_empty_search(self):
        with self.assertRaises(ValueError):
            run("  ",False,Path("."))

    def test_no_false_negative_claim(self):
        rnd=dict(round=1,counts=a.counts([]),events=[
            dict(source="A",query="UAV",status="failed",errors=["Timeout"],added=0)],reason="test")
        self.assertIn("所有在线请求均失败",a.markdown("goal",[],[],[rnd]))
