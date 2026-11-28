import unittest

from configure_frontend import read_api_endpoints, render_api_config


class FrontendConfigTests(unittest.TestCase):
    def test_reads_api_urls_from_environment(self):
        environment = {
            "PROFILE_API_URL": "https://api.example.com/profile",
            "PROJECTS_API_URL": "https://api.example.com/projects",
            "CONTACT_API_URL": "https://api.example.com/contact",
        }

        self.assertEqual(
            read_api_endpoints(environment),
            {
                "profile": "https://api.example.com/profile",
                "projects": "https://api.example.com/projects",
                "contact": "https://api.example.com/contact",
            },
        )

    def test_requires_all_api_urls(self):
        with self.assertRaisesRegex(ValueError, "PROJECTS_API_URL"):
            read_api_endpoints({"PROFILE_API_URL": "http://localhost/profile"})

    def test_rejects_non_http_api_urls(self):
        environment = {
            "PROFILE_API_URL": "javascript:alert(1)",
            "PROJECTS_API_URL": "https://api.example.com/projects",
            "CONTACT_API_URL": "https://api.example.com/contact",
        }

        with self.assertRaisesRegex(ValueError, "PROFILE_API_URL"):
            read_api_endpoints(environment)

    def test_renders_javascript_endpoint_configuration(self):
        config = render_api_config({"profile": "https://api.example.com/profile"})

        self.assertIn("window.PORTFOLIO_API_ENDPOINTS", config)
        self.assertIn("https://api.example.com/profile", config)


if __name__ == "__main__":
    unittest.main()
