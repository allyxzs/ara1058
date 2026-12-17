import json, os, sys, threading, unittest, urllib.request
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
ROOT = os.path.join(os.path.dirname(__file__), "..")
from guardiao_reciclagem.core import analyze, demo, grafico_svg, score_batch
from guardiao_reciclagem.server import make_server
from guardiao_reciclagem.web import I18N, page_html

BASE = {"name": "X", "material": "plastic", "kg": 100, "contamination_pct": 0,
        "moisture_pct": 0, "sharps": False, "hazardous": False,
        "storage_days": 0, "temperature_c": 20}


class Core(unittest.TestCase):
    def test_clean_batch_released_low(self):
        r = score_batch(BASE)
        self.assertEqual((r["score"], r["level"], r["actions"]), (0.0, "low", ["release"]))

    def test_hazardous_and_sharps_actions(self):
        r = score_batch({**BASE, "material": "electronics", "sharps": True, "hazardous": True})
        self.assertIn("specialized_channel", r["actions"])
        self.assertIn("isolate_sharps", r["actions"])
        self.assertEqual(r["score"], 37.5)  # (12+18)*1.25

    def test_threshold_actions(self):
        r = score_batch({**BASE, "contamination_pct": 20, "moisture_pct": 30,
                         "storage_days": 25, "temperature_c": 35})
        for a in ("resort", "dry_before_baling", "expedite_dispatch", "ventilate_shade"):
            self.assertIn(a, r["actions"])

    def test_organic_sensitivity_and_cap(self):
        r = score_batch({**BASE, "material": "organic", "contamination_pct": 100,
                         "moisture_pct": 100, "sharps": True, "hazardous": True,
                         "storage_days": 90, "temperature_c": 50})
        self.assertEqual(r["score"], 100.0); self.assertEqual(r["level"], "critical")

    def test_invalid_inputs(self):
        for bad in ({**BASE, "material": "plasma"}, {**BASE, "contamination_pct": 101},
                    {**BASE, "kg": 0}, {**BASE, "name": " "}):
            with self.assertRaises(ValueError):
                score_batch(bad)
        with self.assertRaises(ValueError):
            analyze([])

    def test_demo_deterministic_sorted(self):
        d = demo()
        self.assertEqual(d, demo())
        scores = [b["score"] for b in d["batches"]]
        self.assertEqual(scores, sorted(scores, reverse=True))
        self.assertEqual(sum(d["by_level"].values()), 6)
        self.assertTrue(d["corrective_queue"])

    def test_grafico_deterministic(self):
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertIn("#ff8a3d", grafico_svg())


class I18n(unittest.TestCase):
    def test_same_keys_all_languages(self):
        self.assertEqual(set(I18N), {"en", "pt", "es"})
        self.assertEqual(set(I18N["en"]), set(I18N["pt"]))
        self.assertEqual(set(I18N["en"]), set(I18N["es"]))
        for lang in I18N.values():
            self.assertTrue(all(v.strip() for v in lang.values()))

    def test_page_selector_default_and_storage(self):
        h = page_html()
        for s in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"',
                  'localStorage.getItem("ara1058-lang")||"en"',
                  'localStorage.setItem("ara1058-lang",lang)', "#ff8a3d"):
            self.assertIn(s, h)
        for lang in ("en", "pt", "es"):
            self.assertIn(I18N[lang]["disclaimer"], h)

    def test_readmes_exist_linked_with_disclaimer(self):
        files = {"README.md": "specialized channel", "README.pt-BR.md": "canal especializado",
                 "README.es.md": "canal especializado"}
        for name, phrase in files.items():
            with open(os.path.join(ROOT, name), encoding="utf-8") as f:
                text = f.read()
            for other in files:
                self.assertIn(other, text)
            self.assertIn("assets/demo.gif", text)
            self.assertIn(phrase, text)


class Api(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.srv = make_server(0)
        cls.port = cls.srv.server_address[1]
        threading.Thread(target=cls.srv.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.srv.shutdown()

    def get(self, path):
        with urllib.request.urlopen(f"http://127.0.0.1:{self.port}{path}") as r:
            return r.status, r.read().decode()

    def test_health_and_demo(self):
        _, body = self.get("/api/health")
        self.assertEqual(json.loads(body), {"ok": True, "agente": "ara1058", "porta": 10580})
        _, body = self.get("/api/demo")
        self.assertEqual(json.loads(body)["agent"], "ara1058")

    def test_post_analyze_and_page(self):
        req = urllib.request.Request(f"http://127.0.0.1:{self.port}/api/analyze",
            data=json.dumps({"batches": [BASE]}).encode(),
            headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req) as r:
            self.assertEqual(json.loads(r.read())["batches"][0]["level"], "low")
        _, html = self.get("/")
        self.assertIn("ARA 1058", html)


if __name__ == "__main__":
    unittest.main()
