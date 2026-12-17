"""Draws the activity graph from GitHub's own contribution calendar. Run daily by .github/workflows/activity.yml."""
import datetime as dt, json, os, pathlib, urllib.request
from build import SANS, THEMES

OUT, DAYS = pathlib.Path(__file__).parent, 31
QUERY = """{user(login:"digmen"){contributionsCollection{contributionCalendar{totalContributions
weeks{contributionDays{date contributionCount}}}}}}"""
MONTHS = {"en": "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(),
          "ru": "янв фев мар апр мая июн июл авг сен окт ноя дек".split()}
TEXT = {"en": ("Activity, last 31 days", "{} in the last year", lambda d: f"{MONTHS['en'][d.month - 1]} {d.day}"),
        "ru": ("Активность за 31 день", "за год: {}", lambda d: f"{d.day} {MONTHS['ru'][d.month - 1]}")}

def fetch():
    req = urllib.request.Request("https://api.github.com/graphql", json.dumps({"query": QUERY}).encode(),
                                 {"Authorization": "Bearer " + os.environ["GITHUB_TOKEN"], "User-Agent": "profile-activity"})
    cal = json.load(urllib.request.urlopen(req, timeout=30))["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    days = [(dt.date.fromisoformat(d["date"]), d["contributionCount"]) for w in cal["weeks"] for d in w["contributionDays"]]
    return cal["totalContributions"], days[-DAYS:]

def nice(top):
    """Axis step that gives two to four round gridlines."""
    return next(s for e in range(6) for s in (10 ** e, 2 * 10 ** e, 5 * 10 ** e) if s * 4 >= top)

def graph(total, days, lang, t, W):
    title, year, label = TEXT[lang]
    H, L, R, T, B = 220, 48, W - 24, 66, 180
    step = nice(max(1, max(n for _, n in days)))
    top = step * -(-max(1, max(n for _, n in days)) // step)
    X = lambda i: L + (R - L) * i / (len(days) - 1)
    Y = lambda n: B - (B - T) * n / top
    line = " ".join(f"{X(i):.1f},{Y(n):.1f}" for i, (_, n) in enumerate(days))
    grid = "".join(f'<path d="M{L} {Y(v):.1f}H{R}" stroke="{t["line"]}"/><text class="m" x="{L - 10}" y="{Y(v) + 4:.1f}" text-anchor="end">{v}</text>' for v in range(0, top + 1, step))
    ticks = [0, 10, 20, 30] if W > 600 else [0, 15, 30]
    dates = "".join(f'<text class="m" x="{X(i):.1f}" y="202" text-anchor="{"start" if i == 0 else "end" if i == 30 else "middle"}">{label(days[i][0])}</text>' for i in ticks)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{title}. {year.format(total)}">
<style>text{{font-family:{SANS};font-size:12px}}.m{{fill:{t["mute"]}}}.l{{stroke-dasharray:1;animation:d 2.6s ease-out}}.a{{animation:a 3.4s}}.p{{animation:p 2.4s 2.6s infinite}}
@keyframes d{{from{{stroke-dashoffset:1}}to{{stroke-dashoffset:0}}}}@keyframes a{{0%,55%{{opacity:0}}100%{{opacity:1}}}}@keyframes p{{0%{{r:4px;opacity:.6}}100%{{r:14px;opacity:0}}}}
@media(prefers-reduced-motion:reduce){{.l,.a,.p{{animation:none}}}}</style>
<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop stop-color="{t["accent"]}" stop-opacity=".28"/><stop offset="1" stop-color="{t["accent"]}" stop-opacity="0"/></linearGradient></defs>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="12" fill="{t["bg"]}" stroke="{t["line"]}"/>
<text x="22" y="36" style="font-size:16px" font-weight="700" fill="{t["ink"]}">{title}</text><text class="m" x="{R}" y="36" text-anchor="end">{year.format(total)}</text>
{grid}{dates}<polygon class="a" points="{L},{B} {line} {R},{B}" fill="url(#g)"/>
<polyline class="l" pathLength="1" points="{line}" fill="none" stroke="{t["accent"]}" stroke-width="2" stroke-linejoin="round"/>
<circle class="p" cx="{R}" cy="{Y(days[-1][1]):.1f}" r="4" fill="{t["accent"]}" opacity="0"/><circle class="a" cx="{R}" cy="{Y(days[-1][1]):.1f}" r="4" fill="{t["accent"]}" stroke="{t["bg"]}" stroke-width="2"/></svg>'''

total, days = fetch()
assert len(days) == DAYS
for lang in TEXT:
    for name, t in THEMES.items():
        (OUT / f"activity-{lang}-{name}.svg").write_text(graph(total, days, lang, t, 840), encoding="utf-8")
        (OUT / f"activity-small-{lang}-{name}.svg").write_text(graph(total, days, lang, t, 412), encoding="utf-8")
print(total, [n for _, n in days])
