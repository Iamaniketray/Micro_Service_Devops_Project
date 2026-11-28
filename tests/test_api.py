import unittest
from unittest.mock import patch

from fastapi.testclient import TestClient

from backend.services.contact.main import app as contact_app
from backend.services.health.main import app as health_app
from backend.services.profile.main import app as profile_app
from backend.services.projects.main import app as projects_app


class ApiTests(unittest.TestCase):
    def request(self, app, method, path, **kwargs):
        with patch("backend.common.initialize_database"):
            with TestClient(app) as client:
                return client.request(method, path, **kwargs)

    def test_profile_endpoint_returns_profile(self):
        with patch("backend.services.profile.main.get_connection") as get_connection:
            get_connection.return_value.__enter__.return_value.execute.return_value.fetchone.return_value = (
                "Aniket Kumar",
                "Engineer",
                "Begusarai, India",
                "Portfolio summary",
            )
            response = self.request(profile_app, "GET", "/api/profile")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["name"], "Aniket Kumar")

    def test_projects_endpoint_returns_projects(self):
        project = (
            "sample-project",
            "WEB DEVELOPMENT",
            "Sample project",
            "Project description",
            ["Python", "FastAPI"],
            "https://example.com/project",
        )
        with patch("backend.services.projects.main.get_connection") as get_connection:
            get_connection.return_value.__enter__.return_value.execute.return_value.fetchall.return_value = [
                project
            ]
            response = self.request(projects_app, "GET", "/api/projects")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()[0]["slug"], "sample-project")
        self.assertEqual(response.json()[0]["technologies"], ["Python", "FastAPI"])

    def test_contact_endpoint_saves_valid_message(self):
        with patch("backend.services.contact.main.get_connection") as get_connection:
            get_connection.return_value.__enter__.return_value.execute.return_value.fetchone.return_value = (
                42,
            )
            response = self.request(
                contact_app,
                "POST",
                "/api/contact",
                json={
                    "name": "  Ada Lovelace ",
                    "email": "ada@example.com",
                    "subject": "Hello",
                    "message": "A message",
                },
            )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.json(), {"id": 42, "saved": True})

    def test_contact_endpoint_rejects_invalid_email(self):
        response = self.request(
            contact_app,
            "POST",
            "/api/contact",
            json={
                "name": "Ada Lovelace",
                "email": "not-an-email",
                "subject": "Hello",
                "message": "A message",
            },
        )

        self.assertEqual(response.status_code, 422)

    def test_health_endpoint_reports_database_connection(self):
        with patch("backend.services.health.main.get_connection") as get_connection:
            response = self.request(health_app, "GET", "/health")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.json(),
            {"status": "ok", "database": "connected"},
        )


if __name__ == "__main__":
    unittest.main()
