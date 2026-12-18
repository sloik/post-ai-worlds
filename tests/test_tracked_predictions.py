"""Other people's predictions must stay attributed and visibly separate from our forecasts."""
import json
from pathlib import Path
import re
import unittest

SITE = Path(__file__).resolve().parents[1] / "website"


class TrackedPredictions(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((SITE / "content/observatory.json").read_text())
        html = (SITE / "dist/omnicorp/observatory/index.html").read_text()
        match = re.search(r'<section class="section tracked-section" id="tracked">.*?</section>', html, re.S)
        self.assertIsNotNone(match, "tracked section missing from the built Observatory")
        self.section = match[0]

    def test_section_is_labelled_as_not_our_forecasts(self):
        self.assertIn("NOT OUR FORECASTS", self.section)
        self.assertIn("not our forecasts", self.section)
        self.assertNotIn("forecast-card", self.section)
        self.assertNotIn("CHANCE OF YES", self.section)

    def test_every_entry_is_attributed_and_sourced(self):
        question_ids = {q["id"] for q in self.data["questions"]}
        for group in self.data["tracked_predictions"]:
            self.assertIn(group["source_url"], self.section)
            self.assertIn(group["ledger_url"], self.section)
            for item in group["items"]:
                with self.subTest(item=item["id"]):
                    self.assertTrue(item["author"].strip())
                    self.assertTrue(item["url"].startswith("https://"))
                    self.assertIn(item["class"], "ABCD")
                    self.assertNotIn("prob", item)
                    row = re.search(r'<tr id="%s">.*?</tr>' % item["id"].lower(), self.section, re.S)
                    self.assertIsNotNone(row)
                    self.assertIn(item["author"], row[0])
                    self.assertFalse("question" in item and "related" in item)
                    if "question" in item:
                        # Our-odds links only for questions actually derived from this claim.
                        question = next(q for q in self.data["questions"] if q["id"] == item["question"])
                        self.assertIn("origin", question)
                        self.assertIn('href="#%s"' % item["question"], row[0])
                        self.assertNotIn("Related", row[0])
                    if "related" in item:
                        self.assertIn(item["related"], question_ids)
                        self.assertIn("not our odds", row[0])

    def test_tracked_claims_never_enter_the_forecast_export(self):
        records = json.loads((SITE / "dist/omnicorp/observatory/forecast-records.json").read_text())
        tracked = {item["id"] for g in self.data["tracked_predictions"] for item in g["items"]}
        self.assertFalse(tracked & {r["id"] for r in records})
        self.assertEqual(len(records), len(self.data["questions"]))


if __name__ == "__main__":
    unittest.main()
