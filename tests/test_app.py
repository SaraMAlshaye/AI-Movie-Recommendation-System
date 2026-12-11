import unittest

from app import app, recommend_movies


class RecommendationTests(unittest.TestCase):
    def setUp(self):
        app.config.update(TESTING=True)
        self.client = app.test_client()

    def test_happy_mood_returns_recommendations(self):
        results = recommend_movies("Happy")
        self.assertTrue(results)
        self.assertLessEqual(len(results), 5)
        self.assertTrue(all(item["title"] for item in results))

    def test_unknown_terms_return_no_unrelated_movies(self):
        self.assertEqual(recommend_movies("mood-that-does-not-exist"), [])

    def test_limit_is_respected(self):
        self.assertLessEqual(len(recommend_movies("Happy", limit=2)), 2)

    def test_home_page_loads(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)

    def test_recommendation_page_loads(self):
        response = self.client.get("/recommend")
        self.assertEqual(response.status_code, 200)

    def test_missing_mood_shows_validation_message(self):
        response = self.client.post("/recommend", data={"description": "funny movie"})
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Please choose a mood", response.data)


if __name__ == "__main__":
    unittest.main()
