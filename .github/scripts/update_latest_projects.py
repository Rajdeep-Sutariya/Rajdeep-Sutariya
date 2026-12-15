"""Rewrite the 'Latest projects' block in README.md with the most recently pushed public repos."""

import json
import os
import re
import urllib.request

USER = os.environ.get("GH_USER", "Rajdeep-Sutariya")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
COUNT = int(os.environ.get("LATEST_COUNT", "4"))
README = os.environ.get("README_PATH", "README.md")
SKIP = {USER.lower()}  # the profile repo itself

START = "<!-- LATEST-PROJECTS:START -->"
END = "<!-- LATEST-PROJECTS:END -->"


def fetch_repos():
    url = f"https://api.github.com/users/{USER}/repos?per_page=100&sort=pushed&type=owner"
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json"})
    if TOKEN:
        req.add_header("Authorization", f"Bearer {TOKEN}")
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def build_block(repos):
    picked = [
        r for r in repos
        if not r["fork"] and not r["archived"] and not r["private"]
        and r["name"].lower() not in SKIP
    ][:COUNT]
    lines = [START, "### Latest projects", ""]
    for r in picked:
        desc = (r.get("description") or "").strip() or "No description yet."
        lines.append(f"- [{r['name']}]({r['html_url']}) — {desc} _(updated {r['pushed_at'][:10]})_")
    lines.append(END)
    return "\n".join(lines)


def main():
    with open(README, encoding="utf-8") as f:
        text = f.read()
    if START not in text or END not in text:
        raise SystemExit("Markers not found in README.md")
    new_block = build_block(fetch_repos())
    pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.DOTALL)
    updated = pattern.sub(lambda _: new_block, text)
    if updated != text:
        with open(README, "w", encoding="utf-8") as f:
            f.write(updated)
        print("README updated.")
    else:
        print("No change.")


if __name__ == "__main__":
    main()
