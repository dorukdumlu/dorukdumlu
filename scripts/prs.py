"""Rewrite the contributions table in README.md from the GitHub API.

  GITHUB_TOKEN=... python scripts/prs.py

Pull requests to repositories I do not own: merged ones, and open ones updated in the last 60 days, one row per
project, projects with more stars first.
"""

import datetime
import html
import json
import os
import re
import urllib.parse
import urllib.request

USER = "dorukdumlu"
# my own accounts and work organisations: not contributions to someone else's project
SKIP_OWNERS = {"dorukdumlu", "slideai-dev", "ipsos-voiceai", "onurural", "freyavoiceai"}
README = os.path.join(os.path.dirname(__file__), "..", "README.md")


def get(path: str, params: dict | None = None) -> dict:
    url = "https://api.github.com" + path + ("?" + urllib.parse.urlencode(params) if params else "")
    headers = {"Accept": "application/vnd.github+json", "User-Agent": USER}
    if os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers)) as resp:
        return json.load(resp)


def search(query: str) -> list[dict]:
    # leave my own accounts out in the query itself: they have hundreds of PRs and a page holds only 100
    query += "".join(f" -user:{owner}" for owner in sorted(SKIP_OWNERS))
    out = []
    for it in get("/search/issues", {"q": query, "per_page": 100})["items"]:
        out.append({"repo": it["repository_url"].split("/repos/", 1)[1], "number": it["number"],
                    "title": it["title"], "url": it["html_url"],
                    "merged": (it.get("pull_request") or {}).get("merged_at"), "updated": it["updated_at"]})
    return out


def stars(n: int) -> str:
    return f"{n / 1000:.1f}k".replace(".0k", "k") if n >= 1000 else str(n)


def table(prs: list[dict]) -> list[str]:
    repos: dict[str, list[dict]] = {}
    for pr in prs:
        repos.setdefault(pr["repo"], []).append(pr)
    info = {r: get(f"/repos/{r}") for r in repos}
    rows = ["<table>"]
    for repo in sorted(repos, key=lambda r: -info[r]["stargazers_count"]):
        owner = repo.split("/")[0]
        merged = sorted((p for p in repos[repo] if p["merged"]), key=lambda p: p["merged"], reverse=True)
        open_ = sorted((p for p in repos[repo] if not p["merged"]), key=lambda p: p["updated"], reverse=True)
        items = merged + open_
        lines = []
        for p in items:
            state = "merged" if p["merged"] else "open"
            lines.append(f'<code>{state}</code> <a href="{p["url"]}">#{p["number"]}</a> {html.escape(p["title"])}')
        rows += [
            "<tr>",
            f'<td valign="top" width="230"><img src="https://github.com/{owner}.png?size=40" width="20" height="20" '
            f'align="top"> <a href="https://github.com/{repo}"><b>{repo}</b></a><br>'
            f'<sub>{stars(info[repo]["stargazers_count"])} '
            f'{"star" if info[repo]["stargazers_count"] == 1 else "stars"}</sub></td>',
            "<td>" + "<br>\n".join(lines) + "</td>",
            "</tr>",
        ]
    rows.append("</table>")
    return rows


def replace(text: str, name: str, lines: list[str]) -> str:
    pattern = re.compile(rf"(<!-- {name}:start -->\n).*?(<!-- {name}:end -->)", re.S)
    return pattern.sub(lambda m: m.group(1) + "\n".join(lines) + "\n" + m.group(2), text)


def main() -> None:
    since = (datetime.date.today() - datetime.timedelta(days=60)).isoformat()
    prs = search(f"is:pr author:{USER} is:merged") + search(f"is:pr author:{USER} is:open updated:>={since}")
    with open(README, encoding="utf-8") as fh:
        text = fh.read()
    text = replace(text, "prs", table(prs))
    with open(README, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
