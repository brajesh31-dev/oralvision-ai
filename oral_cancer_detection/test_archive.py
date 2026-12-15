import unittest

from src.frontend.app import app


class ArchiveBoundaryTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_archive_is_read_only(self):
        self.assertFalse(app.debug)
        with self.client.get("/") as response:
            self.assertEqual(response.status_code, 200)
            self.assertIn(b"Archived OralVision interface", response.data)
            self.assertNotIn(b'type="file"', response.data)
        with self.client.get("/static/styles.css") as asset:
            self.assertEqual(asset.status_code, 200)

    def test_prediction_is_retired(self):
        with self.client.post("/predict") as response:
            self.assertEqual(response.status_code, 410)
            self.assertEqual(set(response.json), {"error"})


if __name__ == "__main__":
    unittest.main()
