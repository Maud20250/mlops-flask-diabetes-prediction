
import unittest
from app import app


class FlaskAppTests(unittest.TestCase):

    def setUp(self):
        self.client = app.test_client()

    def test_home_page(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)

    def test_home_message(self):
        response = self.client.get("/")
        self.assertIn(b"Welcome to the Diabetes Prediction API!", response.data)

    def test_prediction_success(self):
        response = self.client.post(
            "/predict",
            json={"features": [0.05, 0.05, 0.05, 0.05, 0.05,
                               0.05, 0.05, 0.05, 0.05, 0.05]}
        )
        self.assertEqual(response.status_code, 200)

    def test_prediction_missing_features(self):
        response = self.client.post("/predict", json={})
        self.assertEqual(response.status_code, 400)


if __name__ == "__main__":
    unittest.main()
