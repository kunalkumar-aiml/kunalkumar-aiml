"""Draw assets/activity.svg from the GitHub GraphQL API (run by activity.yml)."""
import json, os, urllib.request
from build_assets import svg, box, t, floor, BLUE, CYAN, VIOLET, MUTED

QUERY = """query($login:String!){user(login:$login){
 repositories(ownerAffiliations:OWNER,privacy:PUBLIC,isFork:false){totalCount}
 contributionsCollection{totalCommitContributions totalPullRequestContributions
  contributionCalendar{totalContributions weeks{contributionDays{contributionCount}}}}}}"""

def draw(user):
    c = user["contributionsCollection"]
    cal = c["contributionCalendar"]
    weeks = [sum(d["contributionCount"] for d in w["contributionDays"]) for w in cal["weeks"]][-52:]
    top = max(weeks + [1])
    b = t(32, 52, "Engineering activity", 30, w=700) + t(32, 82, "Last 12 months, one tower per week", 20, MUTED)
    stats = ((cal["totalContributions"], "contributions"), (c["totalCommitContributions"], "commits"),
             (c["totalPullRequestContributions"], "pull requests"), (user["repositories"]["totalCount"], "public repos"))
    for i, (value, label) in enumerate(stats):
        x = 32 + i * 200
        b += t(x, 140, f"{value:,}", 36, CYAN, 700) + t(x, 168, label, 20, MUTED)
    b += floor(300, 80, BLUE)
    for i, n in enumerate(weeks):
        h = 4 + 100 * n / top
        b += box(40 + i * 15, 330 - h, 14, h, CYAN if n == top and n else VIOLET if n > top / 2 else BLUE)
    svg("activity.svg", 370, f"{cal['totalContributions']} GitHub contributions in the last 12 months", b)

if __name__ == "__main__":
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": "kunalkumar-aiml"}}).encode(),
        headers={"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}"})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.load(r)
    if data.get("errors"):
        raise SystemExit(data["errors"])
    draw(data["data"]["user"])
