"""Run python check_profile.py before publishing new profile links."""

import json
import re
from pathlib import Path
from urllib.request import Request, urlopen


def check_github_link(path):
    """Check public access without using account credentials."""
    match = re.fullmatch(r"([\w.-]+/[\w.-]+)(?:/pull/(\d+))?", path)
    if not match:
        raise ValueError(f"Expected a repository or pull request link: {path}")
    repo, number = match.groups()
    endpoint = f"repos/{repo}" + (f"/pulls/{number}" if number else "")
    request = Request(
        f"https://api.github.com/{endpoint}",
        headers={"Accept": "application/vnd.github+json", "User-Agent": "profile-link-check"},
    )
    with urlopen(request, timeout=15) as response:
        data = json.load(response)
    if number:
        if data["user"]["login"] != "GilboyJohn":
            raise ValueError(f"Unexpected pull request author: {path}")
    elif data["private"]:
        raise ValueError(f"Repository is not public: {repo}")


def main():
    readme = Path(__file__).with_name("README.md").read_text(encoding="utf-8")
    links = re.findall(r"\[([^\]]*)\]\(([^)]+)\)", readme)
    if not links:
        raise ValueError("No profile links found")
    for label, url in links:
        if not label.strip() or not url.startswith("https://"):
            raise ValueError("Use descriptive link text and HTTPS")
        if url.startswith("https://github.com/"):
            check_github_link(url.removeprefix("https://github.com/"))
    print(f"Checked {len(links)} link labels and all linked GitHub projects and pull requests.")


if __name__ == "__main__":
    main()
