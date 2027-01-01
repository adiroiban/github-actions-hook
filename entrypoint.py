
from curses import raw
import os
import json
import urllib.error
import urllib.request


GITHUB_TOKEN = os.environ.get("GITHUB_TOKEN")
event_path = os.environ.get("GITHUB_EVENT_PATH", "")
API_URL = os.environ.get("GITHUB_API_URL", "https://github.com").rstrip("/")

def github_api(
    endpoint: str, method: str = "GET", data: dict = None
):
    url = f"{API_URL}/{endpoint.lstrip('/')}"

    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "twisted-gh-hooks",
        "Authorization": f"Bearer {GITHUB_TOKEN}",
        "Content-Type": "application/json",
    }

    body = json.dumps(data).encode("utf-8") if data is not None else None

    print(f"Requesting URL: {url}")
    req = urllib.request.Request(url, data=body, headers=headers, method=method)

    raw = b''
    try:
        with urllib.request.urlopen(req) as response:
            raw = response.read().decode("utf-8")

    except urllib.error.HTTPError as e:
        error_body = e.read().decode("utf-8")
        raise RuntimeError(f"GitHub API Error {e.code}: {error_body}") from e

    return json.loads(raw) if raw else None

if not event_path:
  raise RuntimeError("GITHUB_EVENT_PATH is not set")

with open(event_path, "r", encoding="utf-8") as stream:
    event_data = json.load(stream)

gh_api_data = github_api("repos/twisted/twisted")
print(f"GH API:{gh_api_data}")
print(f"Event Data: {event_data}")


