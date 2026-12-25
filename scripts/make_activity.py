"""Draw assets/activity.svg: a themed contribution heatmap for the last year.

Replaces the third-party activity-graph service, which went offline.
Needs a GitHub token in GH_TOKEN or GITHUB_TOKEN (the Actions token works).
Run from the repo root:   python scripts/make_activity.py
"""
import json
import os
import urllib.request
from datetime import date
from pathlib import Path

USER = "NuLiVed"
OUT = Path(__file__).resolve().parent.parent / "assets" / "activity.svg"

INK, PAPER, PAPER3, DARK = "#0d1117", "#ebe6da", "#aaa393", "#1c1e24"
BLUE, BLUE_L, RED, GOLD = "#5d7f9e", "#8fb0cc", "#b3001b", "#c9a227"
INDEX = "#7fb2d9"   # pale prescript blue (matches the Activity header)
LEVELS = ["#1b2029", "#253a4e", "#3a6185", "#7fb2d9", "#d6e8f5"]  # empty → busiest
MONO = "Consolas,'SF Mono',Menlo,monospace"
SERIF = "Georgia,'Times New Roman',serif"
TYPE = "'Courier New',Courier,monospace"

QUERY = """query($login:String!){user(login:$login){contributionsCollection{contributionCalendar{
  totalContributions weeks{contributionDays{date contributionCount weekday}}}}}}"""


def fetch():
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if not token:
        raise SystemExit("Set GH_TOKEN (for example: GH_TOKEN=$(gh auth token) python scripts/make_activity.py)")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": USER}}).encode(),
        headers={"Authorization": f"bearer {token}", "Content-Type": "application/json", "User-Agent": "profile-activity"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.load(r)
    return data["data"]["user"]["contributionsCollection"]["contributionCalendar"]


def streaks(days):
    longest = cur = 0
    for d in days:
        cur = cur + 1 if d["contributionCount"] else 0
        longest = max(longest, cur)
    # current streak: count back from today; a zero today doesn't break it yet
    current, seq = 0, list(reversed(days))
    if seq and seq[0]["contributionCount"] == 0:
        seq = seq[1:]
    for d in seq:
        if not d["contributionCount"]:
            break
        current += 1
    return longest, current


def level(count, peak):
    if count == 0:
        return 0
    return min(4, 1 + int(3 * count / max(peak, 1)))


def stat(x, value, label):
    w = 200
    pts = f"{x},34 {x + w - 14},34 {x + w},48 {x + w},92 {x + 8},92 {x},84"
    return (f'<polygon points="{pts}" fill="{PAPER}"/>'
            f'<polygon points="{x},34 {x + w - 14},34 {x + w - 9},39 {x},39" fill="{INDEX}"/>'
            f'<path d="M{x + 4} 40L{x + w / 2} 52L{x + w - 4} 40" fill="none" stroke="{PAPER3}" stroke-opacity=".45"/>'
            f'<circle cx="{x + w / 2}" cy="52" r="3" fill="{RED}" opacity=".8"/>'
            f'<text x="{x + 16}" y="74" font-family="{TYPE}" font-size="26" font-weight="700" fill="{DARK}">{value}</text>'
            f'<text x="{x + w - 14}" y="74" text-anchor="end" font-family="{MONO}" font-size="11" font-weight="700" fill="{BLUE}" letter-spacing="1.5">{label}</text>')


def draw(cal):
    weeks = cal["weeks"]
    days = [d for w in weeks for d in w["contributionDays"]]
    peak = max((d["contributionCount"] for d in days), default=0)
    longest, current = streaks(days)
    busiest = max(days, key=lambda d: d["contributionCount"]) if days else None

    W, cell, gap = 1000, 13, 3
    gx, gy = 1000 - 40 - len(weeks) * (cell + gap) + gap, 136
    H = gy + 7 * (cell + gap) + 52
    cells, months, last_month = [], [], None
    for wi, wk in enumerate(weeks):
        for d in wk["contributionDays"]:
            x, y = gx + wi * (cell + gap), gy + d["weekday"] * (cell + gap)
            lv = level(d["contributionCount"], peak)
            fill = RED if busiest and d["date"] == busiest["date"] and peak else LEVELS[lv]
            cells.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="{fill}"><title>{d["date"]}: {d["contributionCount"]}</title></rect>')
        m = wk["contributionDays"][0]["date"][5:7]
        if m != last_month:
            if last_month is not None or wk["contributionDays"][0]["date"][8:] <= "07":
                name = date(2000, int(m), 1).strftime("%b").upper()
                months.append(f'<text x="{gx + wi * (cell + gap)}" y="{gy - 10}" font-family="{MONO}" font-size="10" fill="{BLUE_L}" letter-spacing="1">{name}</text>')
            last_month = m
    days_lbl = "".join(f'<text x="{gx - 10}" y="{gy + i * (cell + gap) + 10}" text-anchor="end" font-family="{MONO}" font-size="9" fill="{BLUE_L}" fill-opacity=".7">{n}</text>'
                       for i, n in [(1, "MON"), (3, "WED"), (5, "FRI")])
    legend_x = W - 40 - 5 * (cell + gap) - 30
    legend = (f'<text x="{legend_x - 8}" y="{H - 22}" text-anchor="end" font-family="{MONO}" font-size="10" fill="{BLUE_L}">LESS</text>'
              + "".join(f'<rect x="{legend_x + i * (cell + gap)}" y="{H - 32}" width="{cell}" height="{cell}" fill="{c}"/>' for i, c in enumerate(LEVELS))
              + f'<text x="{legend_x + 5 * (cell + gap) + 4}" y="{H - 22}" font-family="{MONO}" font-size="10" fill="{BLUE_L}">MORE</text>'
              + f'<rect x="{legend_x - 150}" y="{H - 32}" width="{cell}" height="{cell}" fill="{RED}"/>'
              + f'<text x="{legend_x - 132}" y="{H - 22}" font-family="{MONO}" font-size="10" fill="{BLUE_L}">BUSIEST DAY</text>')
    ticks = "".join(f'<path d="M{x} 112V{116 if x % 100 else 120}"/>' for x in range(40, 961, 20))
    body = f'''<rect width="{W}" height="{H}" fill="{INK}"/><rect width="{W}" height="{H}" fill="url(#grid)"/>
<path d="M12 30V8H34M{W - 34} 8H{W - 12}V30M{W - 12} {H - 30}V{H - 8}H{W - 34}M34 {H - 8}H12V{H - 30}" fill="none" stroke="{GOLD}" stroke-width="2"/>
{stat(40, f"{cal['totalContributions']:,}", "IN THE LAST YEAR")}
{stat(262, f"{longest}d", "LONGEST STREAK")}
{stat(484, f"{current}d", "CURRENT STREAK")}
<g transform="rotate(-4 840 64)">
<rect x="748" y="36" width="190" height="56" fill="{PAPER3}" transform="rotate(5 840 64)"/>
<rect x="740" y="34" width="190" height="56" fill="{PAPER}"/><rect x="740" y="34" width="190" height="5" fill="{INDEX}"/>
<text x="754" y="56" font-family="{TYPE}" font-size="10" font-weight="700" fill="{BLUE}" letter-spacing="1">PRESCRIPT</text>
<g fill="{DARK}" fill-opacity=".75"><rect x="754" y="63" width="64" height="5"/><rect x="822" y="63" width="38" height="5"/>
<rect x="754" y="73" width="30" height="5"/><rect x="788" y="73" width="72" height="5"/></g>
<circle cx="902" cy="68" r="13" fill="{RED}"/><circle cx="902" cy="68" r="9" fill="none" stroke="#7d0013" stroke-width="1.2"/>
<polygon points="902,63 907,68 902,73 897,68" fill="{PAPER}"/></g>
<g stroke="{BLUE_L}" stroke-opacity=".3">{ticks}</g>
{"".join(months)}{days_lbl}{"".join(cells)}{legend}
<text x="40" y="{H - 22}" font-family="{MONO}" font-size="10" fill="{BLUE_L}" fill-opacity=".6">UPDATED {date.today().isoformat()}</text>'''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" '
            f'aria-label="{cal["totalContributions"]} contributions in the last year; longest streak {longest} days; current streak {current} days">\n'
            f'<defs><pattern id="grid" width="20" height="20" patternUnits="userSpaceOnUse"><path d="M20 0H0V20" fill="none" stroke="{BLUE_L}" stroke-opacity=".06"/></pattern></defs>\n'
            f'{body}\n</svg>\n')


if __name__ == "__main__":
    OUT.write_text(draw(fetch()), encoding="utf-8", newline="\n")
    print("wrote", OUT)
