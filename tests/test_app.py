import unittest

from app import create_app


class PredictionApiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.client = create_app().test_client()

    def test_dashboard_is_served(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Predict a score", response.data)

    def test_model_summary_contains_metrics_and_training_data(self):
        response = self.client.get("/api/model")
        summary = response.get_json()

        self.assertEqual(response.status_code, 200)
        self.assertEqual(summary["sample_count"], 6)
        self.assertEqual(len(summary["data"]), 6)
        self.assertIn("mae", summary)
        self.assertIn("r2", summary)

    def test_prediction_returns_estimate_and_extrapolation_indicator(self):
        response = self.client.post("/api/predict", json={"hours": 7})
        result = response.get_json()

        self.assertEqual(response.status_code, 200)
        self.assertEqual(result["hours"], 7.0)
        self.assertIsInstance(result["predicted_marks"], float)
        self.assertTrue(result["is_extrapolation"])

    def test_prediction_rejects_invalid_hours(self):
        for value in (-1, 25, "seven", True, 10**1000):
            with self.subTest(value=value):
                response = self.client.post("/api/predict", json={"hours": value})
                self.assertEqual(response.status_code, 400)
                self.assertIn("error", response.get_json())

    def test_prediction_requires_json_and_hours(self):
        no_json = self.client.post("/api/predict", data="hours=7")
        missing_hours = self.client.post("/api/predict", json={})

        self.assertEqual(no_json.status_code, 415)
        self.assertEqual(missing_hours.status_code, 400)

    def test_prediction_rejects_non_finite_numbers(self):
        response = self.client.post("/api/predict", json={"hours": float("inf")})

        self.assertEqual(response.status_code, 400)


if __name__ == "__main__":
    unittest.main()
