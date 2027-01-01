"""Record the public numbers of the whole portfolio once a week.

Only public data: stars, forks, open issues and the download counters the
registries publish. The workflow token is enough; nothing here needs a
credential of the account.
"""
import json
import os
import pathlib
import time
import urllib.error
import urllib.request

OWNER = "Balanov"
REPOS = [
    "uncut", "shim", "verdict", "skein", "latch", "equal", "until", "mcp-attest",
    "asbuilt", "priemka", "held", "pact", "attest", "pact-store",
    "pact-conformance", "awesome-pact", "readiness-probe", "agent-roi",
    "agent-payments-pact", "merchant-pact",
]
PYPI = ["mcp-attest", "priemka"]
NPM = ["pact-agent-payments", "pact-store", "latch-protocol", "until-product-loop"]


def fetch(url, auth=False):
    headers = {"User-Agent": "balanov-metrics", "Accept": "application/vnd.github+json"}
    token = os.environ.get("GITHUB_TOKEN", "")
    if auth and token:
        headers["Authorization"] = "Bearer " + token
    request = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.loads(response.read().decode())


day = time.strftime("%Y-%m-%d", time.gmtime())
repos = {}
for name in REPOS:
    try:
        data = fetch("https://api.github.com/repos/%s/%s" % (OWNER, name), auth=True)
        repos[name] = {
            "stars": data["stargazers_count"],
            "forks": data["forks_count"],
            "issues": data["open_issues_count"],
            "watchers": data["subscribers_count"],
        }
    except Exception as error:  # noqa: BLE001
        repos[name] = {"error": str(error)[:120]}

def recent_downloads(name, attempts=4):
    """pypistats answers 429 to a burst, so wait and ask again before giving up."""
    url = "https://pypistats.org/api/packages/%s/recent" % name
    for attempt in range(attempts):
        try:
            return fetch(url)["data"]
        except urllib.error.HTTPError as error:
            if error.code not in (429, 500, 502, 503) or attempt == attempts - 1:
                return {"error": str(error)[:120]}
            time.sleep(6 * (attempt + 1))
        except Exception as error:  # noqa: BLE001
            return {"error": str(error)[:120]}


pypi = {}
for name in PYPI:
    pypi[name] = recent_downloads(name)

npm = {}
for name in NPM:
    try:
        npm[name] = fetch("https://api.npmjs.org/downloads/point/last-week/%s" % name)["downloads"]
    except urllib.error.HTTPError as error:
        # the downloads API answers 404 for a package nobody has downloaded yet
        npm[name] = 0 if error.code == 404 else {"error": str(error)[:120]}
    except Exception as error:  # noqa: BLE001
        npm[name] = {"error": str(error)[:120]}

record = {
    "date": day,
    "repos": repos,
    "pypi": pypi,
    "npm_last_week": npm,
    "totals": {
        "stars": sum(entry.get("stars", 0) for entry in repos.values()),
        "forks": sum(entry.get("forks", 0) for entry in repos.values()),
        "issues": sum(entry.get("issues", 0) for entry in repos.values()),
    },
}

pathlib.Path("metrics").mkdir(exist_ok=True)
pathlib.Path("metrics/%s.json" % day).write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
with open("metrics/history.jsonl", "a", encoding="utf-8") as handle:
    handle.write(json.dumps(record) + "\n")

print(json.dumps(record["totals"], indent=2))
