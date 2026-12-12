# Created and owned by Shoukhin.
import unittest,json,copy,tempfile
from pathlib import Path
from core import run
E=json.loads(Path(__file__).with_name("example.json").read_text())
class Tests(unittest.TestCase):
    def test_panels(self):
        self.assertEqual(len(run(E)["panels"]),5)
    def test_datasource(self):
        r=run(E);self.assertTrue(all(p["datasource"]["uid"]=="demo-prometheus" for p in r["panels"]))
    def test_unique_ids(self):
        r=run(E);self.assertEqual(len({p["id"] for p in r["panels"]}),5)
    def test_traffic(self):
        self.assertIn("8 * rate(unlimitedbd_network_rx_bytes_total[5m])",run(E)["panels"][1]["targets"][0]["expr"])
    def test_no_overlap(self):
        ps=run(E)["panels"];self.assertEqual(len({(p["gridPos"]["x"],p["gridPos"]["y"]) for p in ps}),5)
    def test_refresh(self):
        self.assertRaises(ValueError,run,dict(E,refresh="1ms"))
    def test_uid(self):
        self.assertRaises(ValueError,run,dict(E,datasource_uid="../bad"))
    def test_deterministic(self):
        self.assertEqual(run(E),run(E))
