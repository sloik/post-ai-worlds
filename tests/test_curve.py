"""Both public pages must place dated milestones on the historical curve."""
import json
from pathlib import Path
import re
import unittest

SITE = Path(__file__).resolve().parents[1] / "website"


class CurveChronology(unittest.TestCase):
    def test_published_positions(self):
        data = json.loads((SITE / "content/observatory.json").read_text())
        dates = {event["id"]: event["date"] for event in data["events"]}
        for page in ("index.html", "observatory/index.html"):
            with self.subTest(page=page):
                html = (SITE / "dist/omnicorp" / page).read_text()
                today = float(re.search(r'class="here-beacon"><circle cx="([\d.]+)"', html)[1])
                pins = {key: float(x) for key, x in re.findall(
                    r'<g [^>]*data-curve-event="([^"]+)"[^>]*><circle cx="([\d.]+)"', html)}
                past = sorted((dates[m["event_id"]], pins[m["event_id"]])
                              for m in data["curve_milestones"])
                self.assertLessEqual(past[-1][0], data["reviewed_on"])
                xs = [x for _, x in past] + [today] + [
                    pins["future-" + m["question_id"]] for m in data["curve_accelerators"]]
                self.assertTrue(all(a < b for a, b in zip(xs, xs[1:])), xs)
