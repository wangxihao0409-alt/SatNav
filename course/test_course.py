import unittest
from course.experiment import original, cases
from course.orbit import certify
from course.agent import rank, tags, propose
from unittest.mock import patch,Mock


class Checks(unittest.TestCase):
    def setUp(self):
        self.paths=dict(cases(40))
        self.a=[(-14,0),(14,0)]

    def test_original_false_positive(self):
        self.assertEqual(original(self.paths["return"]),1)
        self.assertEqual(original(self.paths["full"],False),0)

    def test_five_classes(self):
        for name,state in zip(self.paths,["PASS","FAIL","FAIL","FAIL","REVIEW"]):
            p=self.paths[name]
            self.assertEqual(certify(p,self.a,original(p))[0],state,name)

    def test_direction(self):
        self.assertEqual(certify(self.paths["reverse"],self.a,1,-1)[0],"PASS")

    def test_missing_segment(self):
        self.assertEqual(certify(self.paths["gap"],self.a,1)[2],[3])

    def test_indistinguishable(self):
        # Same telemetry at t<=3 and t>=17. A hidden detour via (0,-32)
        # replaces the top arc and changes the winding while respecting speed.
        p=self.paths["full"]
        pivot=(10,0.,-32.)
        def segment(a,b):
            return [(i,*(x+(y-x)*(i-a[0])/(b[0]-a[0]) for x,y in zip(a[1:],b[1:])))
                    for i in range(a[0],b[0])]
        alt=p[:3]+segment(p[3],pivot)+segment(pivot,p[17])+p[17:]
        self.assertEqual(alt[:4]+alt[17:],self.paths["gap"])
        self.assertEqual(certify(alt,self.a,original(alt))[0],"FAIL")
        from course.recover import recover
        gap=self.paths["gap"]
        for log,expected in [(p,"PASS"),(alt,"FAIL")]:
            state,asked=recover(gap,self.a,1,log.__getitem__)
            self.assertEqual(state,expected)
            self.assertLess(len(asked),13)
        self.assertEqual(recover(gap,self.a,1,lambda t:None)[0],"REVIEW")
        self.assertEqual(recover(gap,self.a,1,p.__getitem__,0),("REVIEW",[]))

    def test_bad_times(self):
        with self.assertRaises(ValueError):
            certify([(0,0,0)]*3,self.a,1)

    def test_speed_violation(self):
        self.assertEqual(certify(self.paths["full"],self.a,1,speed=1)[0],"REVIEW")

    def test_tags(self):
        self.assertEqual(len(tags("orbit inspection uncertainty")),3)
        self.assertEqual(rank([("cats","","",""),("UAV orbit","","","")],"UAV")[0][0],"UAV orbit")

    @patch.dict("os.environ",PLANNER_URL="http://localhost",PLANNER_MODEL="test")
    @patch("course.agent.requests.post")
    def test_repair(self,post):
        post.return_value.json.side_effect=[{},{"choices":[{"message":{"content":'["orbit","robot","motion"]'}}]}]
        self.assertEqual(propose("test",[],[])[0],"orbit")
        self.assertEqual(post.call_count,2)
