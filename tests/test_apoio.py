import json, os, re, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from apoio_nd.core import analyze, chart_svg, demo_data, level
from apoio_nd.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")

class TestSupport(unittest.TestCase):
    def test_demo_coverage(self):
        s = analyze(demo_data())
        self.assertEqual(s["count"], 5)
        self.assertEqual(s["covered"], 5)
        self.assertEqual(s["gaps"], 0)
        # weighted: (70*9+80*8+60*7+60*6+80*5)/35 = 70
        self.assertEqual(s["score"], 70)
        self.assertEqual(s["level"], "partial")
        health = [i for i in s["items"] if i["area"] == "health"][0]
        self.assertEqual(health["best"], "Carla")
        self.assertIn("confirm_backup", s["tips"])  # health/practical single-person
    def test_gap_detected(self):
        data = {"needs": [{"area": "health", "urgency": 10}],
                "supports": [{"name": "Ana", "availability": 9, "areas": ["social"]}]}
        s = analyze(data)
        self.assertEqual(s["score"], 0)
        self.assertEqual(s["gaps"], 1)
        self.assertIn("fill_gap", s["tips"])
    def test_levels(self):
        self.assertEqual(level(90), "strong")
        self.assertEqual(level(50), "partial")
        self.assertEqual(level(10), "fragile")
    def test_errors(self):
        with self.assertRaises(ValueError):
            analyze({"needs": [], "supports": demo_data()["supports"]})
        with self.assertRaises(ValueError):
            analyze({"needs": [{"area": "moon", "urgency": 5}],
                     "supports": demo_data()["supports"]})
        with self.assertRaises(ValueError):
            analyze({"needs": demo_data()["needs"],
                     "supports": [{"name": "X", "availability": 99, "areas": []}]})
    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(), chart_svg())
        self.assertIn("health", chart_svg())
    def test_trilingual_page(self):
        for needle in ["en:{", "pt:{", "es:{", "localStorage", "ara1178-lang",
                       'data-lang="en"', 'data-lang="pt"', 'data-lang="es"', "thermo"]:
            self.assertIn(needle, PAGE)
        for key in ["title", "subtitle", "hero", "items", "analyze", "limits", "strong"]:
            self.assertEqual(len(re.findall(r'(?<![A-Za-z])' + key + r':"', PAGE)), 3, key)
    def test_readmes(self):
        for f in ["README.md", "README.pt-BR.md", "README.es.md"]:
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                txt = fh.read()
            for link in ["README.pt-BR.md", "README.es.md", "assets/demo.gif", "127.0.0.1:11780"]:
                self.assertIn(link, txt, f)
    def test_example_file(self):
        with open(os.path.join(ROOT, "exemplo/rede.json"), encoding="utf-8") as fh:
            self.assertEqual(analyze(json.load(fh))["count"], 5)

if __name__ == "__main__":
    unittest.main()
