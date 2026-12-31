"""Preserve original legal forecasts while allowing dated probability revisions."""
import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "website/dist/omnicorp/observatory"


class JudicialForecasts(unittest.TestCase):
    def setUp(self):
        data = json.loads((ROOT / "website/content/observatory.json").read_text())
        self.questions = {q["forecast_id"]: q for q in data["questions"]}
        self.export = {q["forecast_id"]: q for q in json.loads(
            (OUT / "forecast-records.json").read_text()
        )}

    def test_paired_registration_and_public_records(self):
        page = (OUT / "index.html").read_text()
        for number, initial in enumerate((40, 70, 20, 45, 3, 10, 25, 60), 28):
            with self.subTest(number=number):
                q = self.questions[number]
                self.assertEqual(q["probability_history"][0]["prob"], initial / 100)
                self.assertEqual(q["window_start"], "2027-01-01")
                self.assertEqual(q["deadline"], "2030-12-31" if number % 2 else "2028-12-31")
                self.assertIn(f'id="{q["id"]}"', page)
                for key in ("criteria", "deadline", "window_start", "probability_history", "prob"):
                    self.assertEqual(self.export[number][key], q[key])
        self.assertNotIn("multiplier: None", page)

    def test_nested_probabilities(self):
        for short, long in ((28, 29), (30, 31), (32, 33), (34, 35)):
            self.assertEqual(self.questions[short]["criteria"], self.questions[long]["criteria"])
            self.assertLessEqual(self.questions[short]["prob"], self.questions[long]["prob"])
        for agents, award in ((34, 28), (35, 29)):
            self.assertLessEqual(self.questions[agents]["prob"], self.questions[award]["prob"])
