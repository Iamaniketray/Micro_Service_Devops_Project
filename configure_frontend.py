import json
import os
from pathlib import Path
from urllib.parse import urlsplit

from dotenv import load_dotenv


PROJECT_ROOT = Path(__file__).resolve().parent
API_ENV_VARS = {
    "profile": "PROFILE_API_URL",
    "projects": "PROJECTS_API_URL",
    "contact": "CONTACT_API_URL",
}


def read_api_endpoints(environment=None):
    source = os.environ if environment is None else environment
    endpoints = {}

    for service, variable in API_ENV_VARS.items():
        value = source.get(variable, "").strip()
        if not value:
            raise ValueError(f"Set {variable} in the environment or .env file.")
        parsed_url = urlsplit(value)
        if parsed_url.scheme not in {"http", "https"} or not parsed_url.netloc:
            raise ValueError(f"{variable} must be an absolute HTTP or HTTPS URL.")
        endpoints[service] = value

    return endpoints


def render_api_config(endpoints):
    return (
        "window.PORTFOLIO_API_ENDPOINTS = "
        + json.dumps(endpoints, indent=4)
        + ";\n"
    )


def main():
    load_dotenv(PROJECT_ROOT / ".env")
    endpoints = read_api_endpoints()
    output_path = PROJECT_ROOT / "api-config.js"
    output_path.write_text(render_api_config(endpoints), encoding="utf-8")
    print(f"Generated frontend API configuration at {output_path}.")


if __name__ == "__main__":
    main()
