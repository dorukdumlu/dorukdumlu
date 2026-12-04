"""Rewrite the PR lists in README.md from the GitHub search API.

  GITHUB_TOKEN=... python scripts/prs.py

Lists pull requests to repositories I do not own: merged ones, and open ones updated in the last 60 days.
"""

import datetime
import json
import os
import re
import urllib.parse
import urllib.request

USER = "dorukdumlu"
# my own accounts and work organisations: not contributions to someone else's project
SKIP_OWNERS = {"dorukdumlu", "slideai-dev", "ipsos-voiceai", "onurural", "freyavoiceai"}
README = os.path.join(os.path.dirname(__file__), "..", "README.md")


def search(query: str) -> list[dict]:
    # leave my own accounts out in the query itself: they have hundreds of PRs and a page holds only 100
    query += "".join(f" -user:{owner}" for owner in sorted(SKIP_OWNERS))
    url = "https://api.github.com/search/issues?" + urllib.parse.urlencode({"q": query, "per_page": 100})
    headers = {"Accept": "application/vnd.github+json", "User-Agent": USER}
    if os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers)) as resp:
        items = json.load(resp)["items"]
    out = []
    for it in items:
        repo = it["repository_url"].split("/repos/", 1)[1]
        if repo.split("/")[0] in SKIP_OWNERS:
            continue
        out.append({"repo": repo, "number": it["number"], "title": it["title"], "url": it["html_url"],
                    "merged": (it.get("pull_request") or {}).get("merged_at"), "updated": it["updated_at"]})
    return out


def line(pr: dict, date: str) -> str:
    title = pr["title"].replace("|", "\\|")
    return f"- {date[:10]} · [{pr['repo']}#{pr['number']}]({pr['url']}) · {title}"


def replace(text: str, name: str, lines: list[str]) -> str:
    body = "\n".join(lines) if lines else "- none"
    pattern = re.compile(rf"(<!-- {name}:start -->\n).*?(\n<!-- {name}:end -->)", re.S)
    return pattern.sub(lambda m: m.group(1) + body + m.group(2), text)


def main() -> None:
    merged = search(f"is:pr author:{USER} is:merged")
    merged.sort(key=lambda p: p["merged"], reverse=True)
    since = (datetime.date.today() - datetime.timedelta(days=60)).isoformat()
    open_ = search(f"is:pr author:{USER} is:open updated:>={since}")
    open_.sort(key=lambda p: p["updated"], reverse=True)
    with open(README, encoding="utf-8") as fh:
        text = fh.read()
    text = replace(text, "merged", [line(p, p["merged"]) for p in merged])
    text = replace(text, "open", [line(p, p["updated"]) for p in open_])
    with open(README, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
