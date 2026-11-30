"""Run: python -m unittest discover -s tools -p 'test_*.py' from standard/."""
import copy, unittest
from validate import root,load,validate
class ValidationTests(unittest.TestCase):
    def setUp(self): self.b=load(root/"examples/FO-06.json")
    def test_valid(self): self.assertEqual(validate(self.b),[])
    def test_duplicate(self):
        self.b["records"]["business"].append(copy.deepcopy(self.b["records"]["business"][0]))
        self.assertIn("duplicate ID",validate(self.b))
    def test_orphan(self):
        self.b["records"]["business"][0]["refs"]=["NONEXISTENT"]
        self.assertTrue(any("unresolved NONEXISTENT" in e for e in validate(self.b)))
    def test_decision_gap(self):
        self.b["records"]["decision"][0]["rules"].pop()
        self.assertTrue(any("decision gap/overlap" in e for e in validate(self.b)))
    def test_decision_overlap(self):
        self.b["records"]["decision"][0]["rules"].append(copy.deepcopy(self.b["records"]["decision"][0]["rules"][0]))
        self.assertTrue(any("decision gap/overlap" in e for e in validate(self.b)))
    def test_unreachable(self):
        u=next(x for x in self.b["records"]["journey"] if x["kind"]=="UC")
        u["transitions"]=[t for t in u["transitions"] if t["to"]!="SG-FO-06-03"]
        self.assertTrue(any("unreachable" in e for e in validate(self.b)))
    def test_blocked_approval(self):
        self.b["records"]["operation"][-5]["status"]="aprovado"
        self.b["records"]["operation"][-5]["openQuestions"]=["QST-FO-06-001"]
        self.assertTrue(any("blocking QST" in e for e in validate(self.b)))
