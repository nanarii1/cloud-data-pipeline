import unittest,tempfile,json
from pathlib import Path
from pipeline import transform,aggregate,run
ROOT=Path(__file__).parents[1]
class PipelineTests(unittest.TestCase):
    def test_quality(self):
        good,bad=transform(ROOT/"data/orders.csv")
        self.assertEqual((len(good),len(bad)),(8,3))
        self.assertEqual(len({r["order_id"] for r in good}),8)
    def test_reconciliation(self):
        good,_=transform(ROOT/"data/orders.csv")
        self.assertEqual(sum(x["revenue_cents"] for x in aggregate(good)),sum(x["amount_cents"] for x in good))
    def test_artifacts(self):
        with tempfile.TemporaryDirectory() as d:
            run(ROOT/"data/orders.csv",d)
            self.assertEqual(len((Path(d)/"orders.ndjson").read_text().splitlines()),8)
            self.assertEqual(json.loads((Path(d)/"quality.json").read_text())["accepted"],8)
