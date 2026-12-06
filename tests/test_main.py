import sys
import unittest
from pathlib import Path

APP_FOLDER = Path(__file__).resolve().parents[1] / "app"
sys.path.insert(0,str(APP_FOLDER))

from main import DisasterReport,validate_report, analyze_report


class TestDisasterReport(unittest.TestCase):


    def make_report(self, description =" flood in downtown",
                    location=" Boca Raton", category= "Flood",
                    urgency= "Medium"):
        
        return DisasterReport(
            description= description,
            location= location,
            category = category,
            urgency= urgency,
            suggested_urgency=""

        )
    def test_valid_report(self):
        report = self.make_report()
        self.assertTrue(validate_report(report))

    def test_missing_description(self):
        report = self.make_report(description="   ")
        self.assertFalse(validate_report(report))

    def test_invalid_urgency(self):
        report = self.make_report(urgency= "Extreme")
        self.assertFalse(validate_report(report))

    def test_critical_urgency_suggestion(self):
        report = self.make_report(description="People injured in flood")
        self.assertEqual(analyze_report(report), "Critical")

    def test_high_urgency_suggestion(self):
        report = self.make_report(description=" A building is damaged")
        self.assertEqual(analyze_report(report), "High")

    def test_medium_urgency_suggestion(self):
        report = self.make_report(description="Flood blocking the road")
        self.assertEqual(analyze_report(report),"Medium")

    def test_low_urgency_suggestion(self):
        report= self.make_report(description=" Minor debris in a park")
        self.assertEqual(analyze_report(report), "Low")

if __name__ == "__main__":
    unittest.main() 