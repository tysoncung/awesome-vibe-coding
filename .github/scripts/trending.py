"""Write trending_issue.md with AI coding repos worth reviewing for the list.

Skips repos already listed, brand new repos, and repos whose stars look bought
(hundreds of stars but almost no forks).
"""
import json
import subprocess
from datetime import datetime, timedelta, timezone
from pathlib import Path

MIN_STARS = 500
MIN_AGE_DAYS = 30
MAX_AGE_DAYS = 180
MIN_FORK_RATIO = 0.02
MAX_RESULTS = 10
QUERIES = ["ai coding agent", "coding assistant llm", "claude code", "mcp server coding", "vibe coding"]


def search(query):
    result = subprocess.run(
        ["gh", "api", "-X", "GET", "search/repositories", "-f", f"q={query}",
         "-f", "sort=stars", "-f", "per_page=30"],
        capture_output=True, text=True, check=True,
    )
    return json.loads(result.stdout)["items"]


def main():
    now = datetime.now(timezone.utc)
    oldest = (now - timedelta(days=MAX_AGE_DAYS)).date()
    newest = (now - timedelta(days=MIN_AGE_DAYS)).date()
    active = (now - timedelta(days=30)).date()
    listed = Path("README.md").read_text(encoding="utf-8").lower()

    found = {}
    for query in QUERIES:
        full = f"{query} created:{oldest}..{newest} pushed:>{active} stars:>={MIN_STARS} archived:false"
        for repo in search(full):
            if repo["html_url"].lower() in listed:
                continue
            if repo["forks_count"] < repo["stargazers_count"] * MIN_FORK_RATIO:
                continue
            found[repo["full_name"]] = repo

    top = sorted(found.values(), key=lambda r: r["stargazers_count"], reverse=True)[:MAX_RESULTS]
    if not top:
        print("Nothing new to review")
        return
    lines = [f"Repos to review for the list, checked {now:%B %d, %Y}. Being here is not an endorsement.", ""]
    for repo in top:
        text = " ".join((repo["description"] or "No description.").split())[:200]
        lines.append(f"- [ ] [{repo['full_name']}]({repo['html_url']}) - {repo['stargazers_count']} stars, "
                     f"{repo['forks_count']} forks, created {repo['created_at'][:10]}. {text}")
    Path("trending_issue.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"{len(top)} repos to review")


if __name__ == "__main__":
    main()
