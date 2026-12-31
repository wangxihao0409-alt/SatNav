import unittest
from datetime import date
from unittest.mock import patch
from course import annual, survey


class RecentPapers(unittest.TestCase):
    def test_date_window_and_missing_metadata(self):
        rows=[dict(id=f"2601.{i:05}",v1=d,title="Test") for i,d in enumerate(
            ("2025-12-31","2026-01-01","2026-12-31","2027-01-01",None,"2026-02-30"))]
        self.assertEqual(annual.select([{},*rows,rows[1]],date(2026,12,31)),rows[1:3])

    def test_leap_day(self):
        self.assertEqual(annual.since(date(2028,2,29)),date(2027,3,1))

    def test_recent_revision_is_not_a_new_paper(self):
        xml="""<feed xmlns="http://www.w3.org/2005/Atom"><entry>
        <title>Test</title><updated>2026-11-12T00:00:00Z</updated>
        <id>http://arxiv.org/abs/2512.12345v2</id>
        <published>2025-12-30T00:00:00Z</published></entry></feed>"""
        self.assertEqual(annual.parse(xml,date(2026,12,31)),[])
        updated=xml.replace("2025-12-30","2026-01-04").replace("2512.","2601.")
        self.assertEqual(annual.parse(updated,date(2026,12,31))[0]["id"],"2601.12345")

    def test_api_filter(self):
        with patch.object(annual.requests,"get") as request:
            request.return_value.content=b"<feed/>"
            hits,status=annual.fetch(date(2026,12,31),500,"memory")
            self.assertIn("submittedDate:[202601010000 TO 202612312359]",status["query"])
            self.assertEqual(request.call_args.kwargs["params"]["max_results"],30)
            self.assertEqual(hits,[])

    def test_evidence_before_model(self):
        with patch.object(annual.llm_agent,"infer") as model:
            self.assertEqual(annual.classify(None,None,dict(title="Aerial navigation",note="")),"待复核")
            self.assertEqual(annual.classify(None,None,dict(title="A spatial memory",note="")),"空间与方向")
            model.assert_not_called()

    def test_bibliography(self):
        records=annual.papers()
        self.assertEqual(len(records),11)
        self.assertEqual(annual.select(records,annual.CUTOFF),records)
        review=survey.generate()
        for r in records:
            self.assertIn(r["v1"],review)
            self.assertIn(r["title"],review)
        self.assertNotIn("patents.google",review)
        self.assertEqual((survey.ROOT/"相关进展综述.md").read_text(encoding="utf8"),review)
        self.assertEqual((survey.ROOT/"README.md").read_bytes(),(survey.ROOT/"report.md").read_bytes())
