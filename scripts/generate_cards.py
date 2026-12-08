#!/usr/bin/env python3
"""Generate the SVG cards shown on the GitHub profile README.

Replaces the shared github-readme-stats / streak-stats services, which are
often rate limited (HTTP 503) and make cards disappear. Runs in GitHub Actions
on a schedule and writes static SVGs into assets/.

Needs a token in GITHUB_TOKEN (or GH_TOKEN). Standard library only.
"""
import datetime as dt
import html
import json
import os
import pathlib
import sys
import textwrap
import urllib.request

USER = os.environ.get("PROFILE_USER", "Rivanfirdausa123")
PINNED = [
    "bao-verdin-imx8mp-workspace",
    "bao-demos",
    "instrument-cluster",
    "climate-panel",
    "techcalc",
    "tetrisgame",
    "catflap",
]
OUT = pathlib.Path(__file__).resolve().parent.parent / "assets"

# Tokyo Night palette
BG = "#1a1b27"
TITLE = "#70a5fd"
TEXT = "#38bdae"
ICON = "#bf91f3"
MUTED = "#a9b1d6"
RING = "#e0af68"
FONT = "'Segoe UI', Ubuntu, 'Helvetica Neue', Sans-Serif"


def gql(query, variables=None):
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if not token:
        sys.exit("GITHUB_TOKEN is not set")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": query, "variables": variables or {}}).encode(),
        headers={"Authorization": f"bearer {token}", "User-Agent": "profile-cards"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        body = json.load(r)
    if body.get("errors"):
        sys.exit(f"GraphQL error: {body['errors']}")
    return body["data"]


def esc(s):
    return html.escape(s or "", quote=True)


def fmt(n):
    return f"{n / 1000:.1f}k" if n >= 1000 else str(n)


REPO_ICON = (
    '<path fill-rule="evenodd" d="M2 2.5A2.5 2.5 0 014.5 0h8.75a.75.75 0 01.75.75v12.5a.75.75 0 01-.75.75h-2.5a.75.75 0 110-1.5h1.75v-2h-8a1 1 0 00-.714 1.7.75.75 0 01-1.072 1.05A2.495 2.495 0 012 11.5v-9zm10.5-1V9h-8c-.356 0-.694.074-1 .208V2.5a1 1 0 011-1h8zM5 12.25v3.25a.25.25 0 00.4.2l1.45-1.087a.25.25 0 01.3 0L8.6 15.7a.25.25 0 00.4-.2v-3.25a.25.25 0 00-.25-.25h-3.5a.25.25 0 00-.25.25z"/>'
)
STAR_ICON = '<path fill-rule="evenodd" d="M8 .25a.75.75 0 01.673.418l1.882 3.815 4.21.612a.75.75 0 01.416 1.279l-3.046 2.97.719 4.192a.75.75 0 01-1.088.791L8 12.347l-3.766 1.98a.75.75 0 01-1.088-.79l.72-4.194L.818 6.374a.75.75 0 01.416-1.28l4.21-.611L7.327.668A.75.75 0 018 .25z"/>'
FORK_ICON = '<path fill-rule="evenodd" d="M5 3.25a.75.75 0 11-1.5 0 .75.75 0 011.5 0zm0 2.122a2.25 2.25 0 10-1.5 0v.878A2.25 2.25 0 005.75 8.5h1.5v2.128a2.251 2.251 0 101.5 0V8.5h1.5a2.25 2.25 0 002.25-2.25v-.878a2.25 2.25 0 10-1.5 0v.878a.75.75 0 01-.75.75h-4.5A.75.75 0 015 6.25v-.878zm3.75 7.378a.75.75 0 11-1.5 0 .75.75 0 011.5 0zm3-8.75a.75.75 0 100-1.5.75.75 0 000 1.5z"/>'


def pin_card(repo):
    lines = textwrap.wrap(repo["description"] or "No description provided.", 58)[:3]
    if len(lines) == 3 and len(repo["description"] or "") > sum(len(l) + 1 for l in lines):
        lines[-1] = lines[-1][:55].rstrip() + "..."
    h = 120 + max(0, len(lines) - 2) * 20
    desc = "".join(
        f'<tspan x="25" dy="{0 if i == 0 else "1.2em"}">{esc(l)}</tspan>'
        for i, l in enumerate(lines)
    )
    lang = repo.get("primaryLanguage") or {}
    foot_y = h - 25
    x = 25
    foot = ""
    if lang:
        foot += (
            f'<g transform="translate({x},{foot_y})"><circle cx="6" cy="-4" r="6" fill="{lang.get("color") or MUTED}"/>'
            f'<text x="17" y="0" class="small">{esc(lang["name"])}</text></g>'
        )
        x += 30 + len(lang["name"]) * 7
    for icon, n in ((STAR_ICON, repo["stargazerCount"]), (FORK_ICON, repo["forkCount"])):
        if n:
            foot += (
                f'<g transform="translate({x},{foot_y - 12})"><svg viewBox="0 0 16 16" width="16" height="16" fill="{MUTED}">{icon}</svg>'
                f'<text x="22" y="12.5" class="small">{fmt(n)}</text></g>'
            )
            x += 60
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="400" height="{h}" viewBox="0 0 400 {h}" role="img" aria-labelledby="t">
<title id="t">{esc(repo["name"])}</title>
<style>
.header {{ font: 600 18px {FONT}; fill: {TITLE}; }}
.desc {{ font: 400 13px {FONT}; fill: {TEXT}; }}
.small {{ font: 400 12px {FONT}; fill: {TEXT}; }}
</style>
<rect x="0.5" y="0.5" rx="10" width="399" height="{h - 1}" fill="{BG}"/>
<g transform="translate(25,22)"><svg viewBox="0 0 16 16" width="16" height="16" fill="{ICON}">{REPO_ICON}</svg></g>
<text x="50" y="36" class="header">{esc(repo["name"])}</text>
<text x="25" y="65" class="desc">{desc}</text>
{foot}
</svg>
"""


def stats_card(d):
    c = d["contributionsCollection"]
    stars = sum(r["stargazerCount"] for r in d["repositories"]["nodes"])
    rows = [
        (STAR_ICON, "Total stars", stars),
        (
            '<path fill-rule="evenodd" d="M1.643 3.143L.427 1.927A.25.25 0 000 2.104V5.75c0 .138.112.25.25.25h3.646a.25.25 0 00.177-.427L2.715 4.215a6.5 6.5 0 11-1.18 4.458.75.75 0 10-1.493.154 8.001 8.001 0 101.6-5.684zM7.75 4a.75.75 0 01.75.75v2.992l2.028.812a.75.75 0 01-.557 1.392l-2.5-1A.75.75 0 017 8.25v-3.5A.75.75 0 017.75 4z"/>',
            f"Commits ({dt.date.today().year})",
            c["totalCommitContributions"] + c["restrictedContributionsCount"],
        ),
        (
            '<path fill-rule="evenodd" d="M7.177 3.073L9.573.677A.25.25 0 0110 .854v4.792a.25.25 0 01-.427.177L7.177 3.427a.25.25 0 010-.354zM3.75 2.5a.75.75 0 100 1.5.75.75 0 000-1.5zm-2.25.75a2.25 2.25 0 113 2.122v5.256a2.251 2.251 0 11-1.5 0V5.372A2.25 2.25 0 011.5 3.25zM11 2.5h-1V4h1a1 1 0 011 1v5.628a2.251 2.251 0 101.5 0V5A2.5 2.5 0 0011 2.5zm1 10.25a.75.75 0 111.5 0 .75.75 0 01-1.5 0zM3.75 12a.75.75 0 100 1.5.75.75 0 000-1.5z"/>',
            "Pull requests",
            d["pullRequests"]["totalCount"],
        ),
        (
            '<path fill-rule="evenodd" d="M8 1.5a6.5 6.5 0 100 13 6.5 6.5 0 000-13zM0 8a8 8 0 1116 0A8 8 0 010 8zm9 3a1 1 0 11-2 0 1 1 0 012 0zm-.25-6.25a.75.75 0 00-1.5 0v3.5a.75.75 0 001.5 0v-3.5z"/>',
            "Issues",
            d["issues"]["totalCount"],
        ),
        (REPO_ICON, "Public repositories", d["repositories"]["totalCount"]),
    ]
    body = "".join(
        f'<g transform="translate(25,{55 + i * 25})"><svg viewBox="0 0 16 16" width="16" height="16" fill="{ICON}">{icon}</svg>'
        f'<text x="25" y="12.5" class="stat">{esc(label)}:</text><text x="200" y="12.5" class="stat bold">{fmt(n)}</text></g>'
        for i, (icon, label, n) in enumerate(rows)
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="400" height="195" viewBox="0 0 400 195" role="img" aria-labelledby="t">
<title id="t">GitHub Stats</title>
<style>
.header {{ font: 600 18px {FONT}; fill: {TITLE}; }}
.stat {{ font: 600 14px {FONT}; fill: {MUTED}; }}
.bold {{ font-weight: 700; fill: {TEXT}; }}
</style>
<rect x="0.5" y="0.5" rx="10" width="399" height="194" fill="{BG}"/>
<text x="25" y="35" class="header">GitHub Stats</text>
{body}
</svg>
"""


def langs_card(d, top=6):
    totals = {}
    for r in d["repositories"]["nodes"]:
        if r["isFork"]:
            continue
        for e in r["languages"]["edges"]:
            name = e["node"]["name"]
            t = totals.setdefault(name, [0, e["node"]["color"] or MUTED])
            t[0] += e["size"]
    langs = sorted(totals.items(), key=lambda kv: -kv[1][0])[:top]
    total = sum(v[0] for _, v in langs) or 1
    bar, x = "", 0.0
    for name, (size, color) in langs:
        w = 350 * size / total
        bar += f'<rect x="{x:.2f}" y="0" width="{w:.2f}" height="8" fill="{color}"/>'
        x += w
    items = ""
    for i, (name, (size, color)) in enumerate(langs):
        cx, cy = 25 + (i % 2) * 175, 90 + (i // 2) * 25
        items += (
            f'<g transform="translate({cx},{cy})"><circle cx="5" cy="-4" r="5" fill="{color}"/>'
            f'<text x="15" y="0" class="lang">{esc(name)} {100 * size / total:.1f}%</text></g>'
        )
    h = 95 + ((len(langs) + 1) // 2) * 25
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="400" height="{max(h, 195)}" viewBox="0 0 400 {max(h, 195)}" role="img" aria-labelledby="t">
<title id="t">Most Used Languages</title>
<style>
.header {{ font: 600 18px {FONT}; fill: {TITLE}; }}
.lang {{ font: 400 13px {FONT}; fill: {TEXT}; }}
</style>
<rect x="0.5" y="0.5" rx="10" width="399" height="{max(h, 195) - 1}" fill="{BG}"/>
<text x="25" y="35" class="header">Most Used Languages</text>
<clipPath id="bar"><rect x="25" y="55" width="350" height="8" rx="4"/></clipPath>
<g clip-path="url(#bar)" transform="translate(25,55)">{bar}</g>
{items}
</svg>
"""


def streak_card():
    created = gql("query($u:String!){user(login:$u){createdAt}}", {"u": USER})["user"]["createdAt"]
    start_year = int(created[:4])
    today = dt.datetime.now(dt.timezone.utc).date()
    days = []
    q = """query($u:String!,$f:DateTime!,$t:DateTime!){user(login:$u){contributionsCollection(from:$f,to:$t){
      contributionCalendar{weeks{contributionDays{date contributionCount}}}}}}"""
    for y in range(start_year, today.year + 1):
        cal = gql(q, {"u": USER, "f": f"{y}-01-01T00:00:00Z", "t": f"{y}-12-31T23:59:59Z"})
        for w in cal["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]:
            for day in w["contributionDays"]:
                dd = dt.date.fromisoformat(day["date"])
                if dd <= today:
                    days.append((dd, day["contributionCount"]))
    days.sort()
    total = sum(n for _, n in days)
    longest = run = 0
    for _, n in days:
        run = run + 1 if n else 0
        longest = max(longest, run)
    # current streak: today may still be empty without breaking it
    cur = 0
    for i, (_, n) in enumerate(reversed(days)):
        if n:
            cur += 1
        elif i > 0:
            break
    first = dt.date.fromisoformat(created[:10]).strftime("%b %d, %Y")

    def col(x, value, label, sub, color):
        return (
            f'<text x="{x}" y="80" text-anchor="middle" class="num" fill="{color}">{fmt(value)}</text>'
            f'<text x="{x}" y="112" text-anchor="middle" class="label">{label}</text>'
            f'<text x="{x}" y="135" text-anchor="middle" class="sub">{sub}</text>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="495" height="195" viewBox="0 0 495 195" role="img" aria-labelledby="t">
<title id="t">Contribution streak</title>
<style>
.num {{ font: 700 28px {FONT}; }}
.label {{ font: 600 14px {FONT}; fill: {MUTED}; }}
.sub {{ font: 400 12px {FONT}; fill: {TEXT}; }}
</style>
<rect x="0.5" y="0.5" rx="10" width="494" height="194" fill="{BG}"/>
<line x1="165" y1="30" x2="165" y2="165" stroke="#2f334d"/>
<line x1="330" y1="30" x2="330" y2="165" stroke="#2f334d"/>
{col(82, total, "Total Contributions", f"{first} - Present", TITLE)}
<circle cx="247.5" cy="70" r="38" fill="none" stroke="{RING}" stroke-width="5"/>
{col(247.5, cur, "Current Streak", "days", RING)}
{col(412, longest, "Longest Streak", "days", ICON)}
</svg>
"""


def main():
    OUT.mkdir(exist_ok=True)
    repo_fields = "name description stargazerCount forkCount primaryLanguage{name color}"
    pins = " ".join(
        f'r{i}: repository(owner:$u,name:"{n}"){{{repo_fields}}}' for i, n in enumerate(PINNED)
    )
    data = gql(
        f"""query($u:String!){{ {pins}
        user(login:$u){{
          contributionsCollection{{totalCommitContributions restrictedContributionsCount}}
          pullRequests{{totalCount}} issues{{totalCount}}
          repositories(ownerAffiliations:OWNER, privacy:PUBLIC, first:100){{
            totalCount
            nodes{{stargazerCount isFork languages(first:10, orderBy:{{field:SIZE,direction:DESC}}){{edges{{size node{{name color}}}}}}}}
          }}
        }} }}""",
        {"u": USER},
    )
    for i, name in enumerate(PINNED):
        repo = data[f"r{i}"]
        if repo is None:
            print(f"skip {name}: not found", file=sys.stderr)
            continue
        (OUT / f"pin-{name}.svg").write_text(pin_card(repo))
    (OUT / "stats.svg").write_text(stats_card(data["user"]))
    (OUT / "top-langs.svg").write_text(langs_card(data["user"]))
    (OUT / "streak.svg").write_text(streak_card())
    print("cards written to", OUT)


if __name__ == "__main__":
    main()
