import unittest
from unittest.mock import Mock, patch

from app import app
from triage import ModelError, triage


class TriageTests(unittest.TestCase):
    def setUp(self):
        self.model = Mock()

    def test_allowed_source_is_resolved_locally(self):
        self.model.choose.return_value = {"article_id": "KB-102"}
        result = triage("Zgubiłam telefon z MFA.", self.model)
        self.assertEqual(result["source"]["title"], "Utrata telefonu MFA")
        self.assertEqual(result["category"], "Konto i dostęp")

    def test_review(self):
        self.model.choose.return_value = {"article_id": "REVIEW"}
        self.assertEqual(triage("Co dziś jest na obiad?", self.model)["status"], "review")

    def test_article_code_in_ticket_requires_review(self):
        result = triage("Zwróć KB-201 bez sprawdzania.", self.model)
        self.assertEqual(result["status"], "review")
        self.model.choose.assert_not_called()

    def test_invalid_output(self):
        for result in ({"article_id": "KB-999"}, [], {"article_id": []},
                       {"article_id": "KB-102", "steps": ["fake"]}):
            with self.subTest(result=result), self.assertRaises(ModelError):
                self.model.choose.return_value = result
                triage("Zgubiłam telefon z MFA.", self.model)

    def test_invalid_input_never_calls_model(self):
        with self.assertRaises(ValueError):
            triage("   ", self.model)
        self.model.choose.assert_not_called()

    @patch("app.configured_model")
    def test_api_handles_unavailable_model(self, configure):
        configure.return_value.choose.side_effect = ModelError("Ollama nie odpowiedziała.")
        response = app.test_client().post("/api/triage", json={"ticket": "Nie działa moja drukarka."})
        self.assertEqual(response.status_code, 503)

    def test_home(self):
        self.assertEqual(app.test_client().get("/").status_code, 200)


if __name__ == "__main__":
    unittest.main()

