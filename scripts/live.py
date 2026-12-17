"""Redraws the F1 cards from live numbers. Runs daily in .github/workflows/cards.yml.

Needs GITHUB_TOKEN. Standard library only. If a source is down, the last good numbers in
data/live.json are used, so the cards never go blank.
"""

import json
import os
import sys
import urllib.request
from datetime import date

from kit import BG, CARD, COPPER, GOLD, INK, LINE, LINE2, MUTED, RED, ROOT, packet, svg, t

GITHUB_USER, LEETCODE_USER = "NANDAVELAN", "nandy_13"
STORE = ROOT / "data" / "live.json"
LAP = 28         # seconds for one lap of the contribution grid
GRID_START = .1  # share of the lap spent on the start lights


def post(url, query, variables, headers):
    req = urllib.request.Request(url, json.dumps({"query": query, "variables": variables}).encode(),
                                 {"Content-Type": "application/json", "User-Agent": "profile-cards", **headers})
    with urllib.request.urlopen(req, timeout=30) as res:
        return json.load(res)["data"]


def fetch_github():
    q = "query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{contributionCount date}}}}}}"
    cal = post("https://api.github.com/graphql", q, {"u": GITHUB_USER}, {"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}"}
               )["user"]["contributionsCollection"]["contributionCalendar"]
    return {"total": cal["totalContributions"],
            "weeks": [[[d["date"], d["contributionCount"]] for d in w["contributionDays"]] for w in cal["weeks"]]}


def fetch_leetcode():
    q = "query($u:String!){matchedUser(username:$u){submitStatsGlobal{acSubmissionNum{difficulty count}} languageProblemCount{languageName problemsSolved}}}"
    user = post("https://leetcode.com/graphql", q, {"u": LEETCODE_USER}, {"Referer": "https://leetcode.com"})["matchedUser"]
    langs = {}
    for row in user["languageProblemCount"]:
        name = row["languageName"]
        name = "SQL" if "SQL" in name or name == "Oracle" else "Python" if name.startswith("Python") else name
        langs[name] = langs.get(name, 0) + row["problemsSolved"]
    return {"solved": {r["difficulty"]: r["count"] for r in user["submitStatsGlobal"]["acSubmissionNum"]},
            "languages": sorted(langs.items(), key=lambda kv: -kv[1])[:3]}


def load():
    data = json.loads(STORE.read_text()) if STORE.exists() else {}
    for key, fetch in (("github", fetch_github), ("leetcode", fetch_leetcode)):
        try:
            data[key] = fetch()
        except Exception as exc:  # any outage: keep the last good numbers
            print(f"{key}: using the last good numbers ({type(exc).__name__}: {exc})", file=sys.stderr)
            if key not in data:
                raise
    STORE.parent.mkdir(exist_ok=True)
    STORE.write_text(json.dumps(data, separators=(",", ":")) + "\n", newline="\n")
    return data


def streak(counts):
    best = run = 0
    for c in counts:
        run = run + 1 if c else 0
        best = max(best, run)
    return best


def level(count, top):
    """0 to 4, like GitHub's own shading. `top` caps outliers so one busy day doesn't dim the rest."""
    return 0 if not count else min(4, 1 + int(3 * count / top))


SHADES = ["#141b26", "#4a3328", "#85583f", "#c07f5d", COPPER]


def car():
    """Open-wheel race car from above, pointing right, centred on 0,0."""
    wheels = "".join(f'<rect x="{x}" y="{y}" width="8" height="4.6" rx="1.4" fill="#aab4c3"/>' for x in (-14, 7) for y in (-8.6, 4))
    return (f'{wheels}<rect x="-19" y="-6.5" width="4" height="13" rx="1" fill="{RED}"/><rect x="17" y="-7.5" width="3.6" height="15" rx="1" fill="{RED}"/>'
            f'<path d="M-15-2.4-9-4.8H2L9-2 19-1.2V1.2L9 2 2 4.8H-9L-15 2.4Z" fill="{RED}"/><ellipse cx="-1" rx="4" ry="2.3" fill="{BG}"/><circle cx="-1.6" r="1.7" fill="{GOLD}"/>')


def lights(x, y):
    """Five start lights: on one by one, then out, and the car goes."""
    out = f'<rect x="{x-13}" y="{y-11}" width="{5*20+6}" height="22" rx="11" fill="{CARD}" stroke="{LINE2}"/>'
    for i in range(5):
        on, off = GRID_START * (i + 1) / 7, GRID_START
        out += (f'<circle cx="{x+i*20}" cy="{y}" r="6" fill="#2a1216"><animate attributeName="fill" calcMode="discrete" values="#2a1216;#ff3b4e;#2a1216" '
                f'keyTimes="0;{on:.4f};{off:.4f}" dur="{LAP}s" repeatCount="indefinite"/></circle>')
    return out


def race(name, w, weeks, pitch, total, best_streak):
    cell, r = pitch - 3, pitch / 2
    x0, y0 = (w - len(weeks) * pitch + 3) / 2, 66
    xs, ys = x0 + cell / 2, y0 + cell / 2
    left, right = x0 - 4, x0 + len(weeks) * pitch + 1  # turns happen just outside the grid
    active = sorted(c for wk in weeks for _, c in wk if c)
    top = active[int(len(active) * .9)] if active else 1

    path, length, row_start = f"M-30 {ys}", 0.0, []
    pos = -30.0
    for row in range(7):
        y, east = ys + row * pitch, row % 2 == 0
        end = (w + 30) if row == 6 else (right if east else left)
        row_start.append((length, pos))
        path += f"H{end:.1f}"
        length += abs(end - pos)
        pos = end
        if row < 6:
            path += f"a{r} {r} 0 0 {1 if east else 0} 0 {pitch}"
            length += 3.14159 * r

    cells = ""
    for i, wk in enumerate(weeks):
        for day, count in wk:
            row = (date.fromisoformat(day).weekday() + 1) % 7
            x, y, lv = x0 + i * pitch, y0 + row * pitch, level(count, top)
            anim = ""
            if lv:
                start, from_x = row_start[row]
                at = GRID_START + (1 - GRID_START) * (start + abs(xs + i * pitch - from_x)) / length
                anim = (f'<animate attributeName="fill" calcMode="discrete" values="{SHADES[lv]};{SHADES[0]};{SHADES[lv]}" keyTimes="0;{at:.4f};.995" dur="{LAP}s" repeatCount="indefinite"/>')
            cells += f'<rect x="{x:.1f}" y="{y:.1f}" width="{cell}" height="{cell}" rx="3" fill="{SHADES[lv]}">{anim}</rect>'

    head = t(x0, 40, "The season so far", 26, INK, "s") + lights(w - x0 - 87, 33)
    foot = t(x0, y0 + 7 * pitch + 22, f"{total} contributions in the last year" if w > 500 else f"{total} contributions", 12.5, MUTED)
    foot += t(w - x0, y0 + 7 * pitch + 22, f"longest streak {best_streak} days" if w > 500 else f"best streak {best_streak} days", 12.5, MUTED, anchor="end")
    body = (f'{head}{cells}<g class="mv">{car()}<animateMotion dur="{LAP}s" repeatCount="indefinite" rotate="auto" calcMode="linear" '
            f'keyPoints="0;0;1" keyTimes="0;{GRID_START};1" path="{path}"/></g>{foot}')
    svg(name, w, round(y0 + 7 * pitch + 42), body,
        f"A small race car laps the GitHub contribution grid and clears each day it drives over. {total} contributions in the last year, longest streak {best_streak} days.", gap=10)


def trace(x, y, w, h, weeks):
    """Weekly contributions drawn like a speed trace."""
    totals = [sum(c for _, c in wk) for wk in weeks]
    top = max(max(totals), 1)
    pts = [(round(x + i * w / (len(totals) - 1), 1), round(y + h - h * v / top, 1)) for i, v in enumerate(totals)]
    line = "M" + " ".join(f"{a} {b}" for a, b in pts)
    grid = "".join(f"M{x} {y+h*k/3:.1f}H{x+w}" for k in range(4))
    months, last = "", None
    for i, wk in enumerate(weeks):
        d = date.fromisoformat(wk[0][0])
        if d.month != last and (d.month - 1) % 3 == 0 and i < len(weeks) - 2:
            months += t(pts[i][0], y + h + 20, d.strftime("%b"), 11.5, MUTED)
        last = d.month
    peak = totals.index(top)
    px, py = pts[peak]
    near_end = px > x + w - 90
    return (f'<defs><linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop stop-color="{COPPER}" stop-opacity=".28"/><stop offset="1" stop-color="{COPPER}" stop-opacity="0"/></linearGradient></defs>'
            f'<path d="{grid}" stroke="{LINE}"/><path d="{line} V{y+h}H{x}Z" fill="url(#fade)"/><path id="trace" d="{line}" fill="none" stroke="{COPPER}" stroke-width="2.2" stroke-linejoin="round"/>'
            f'{packet("trace", INK, 9, 0, 3.5)}{months}<circle cx="{px}" cy="{py}" r="4" fill="{GOLD}"/>'
            + t(px + (-10 if near_end else 10), py + 4, f"{top} in a week", 12, GOLD, anchor="end" if near_end else "start", extra=f'stroke="{BG}" stroke-width="6" paint-order="stroke"'))


def tyre(x, y, colour, count, name, dur):
    ticks = f'<circle r="27" fill="none" stroke="{colour}" stroke-width="5" stroke-dasharray="62 22.8"/>'
    return (f'<g transform="translate({x} {y})"><circle r="38" fill="#141a22" stroke="#56647a" stroke-width="1.5"/><g>{ticks}<animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="{dur}s" repeatCount="indefinite"/></g>'
            f'<circle r="20" fill="{BG}"/>' + t(0, 9, str(count), 27, INK, "s", "middle") + t(0, 59, name, 12.5, colour, anchor="middle") + "</g>")


def telemetry(gh, lc):
    solved, langs = lc["solved"], ", ".join(f"{n} {c}" for n, c in lc["languages"])
    compounds = [(RED, solved["Easy"], "Easy", 9), (GOLD, solved["Medium"], "Medium", 6), (INK, solved["Hard"], "Hard", 4)]
    alt = (f"Weekly GitHub contributions as a speed trace, and LeetCode problems solved shown as tyre compounds: {solved['Easy']} easy, "
           f"{solved['Medium']} medium, {solved['Hard']} hard. Languages: {langs}.")
    body = t(36, 46, "Pace, week by week", 26, INK, "s") + trace(36, 76, 440, 120, gh["weeks"])
    body += f'<path d="M510 28V222" stroke="{LINE}"/>' + t(544, 46, "LeetCode, by compound", 26, INK, "s")
    body += "".join(tyre(586 + i * 100, 112, *c) for i, c in enumerate(compounds))
    body += t(544, 216, f"{solved['All']} solved: {langs}", 12.5, MUTED)
    svg("telemetry.svg", 860, 242, body, alt)

    body = t(16, 40, "Pace, week by week", 26, INK, "s") + trace(16, 70, 368, 110, gh["weeks"])
    body += f'<path d="M16 224H384" stroke="{LINE}"/>' + t(16, 264, "LeetCode, by compound", 26, INK, "s")
    body += "".join(tyre(70 + i * 130, 328, *c) for i, c in enumerate(compounds))
    body += t(16, 420, f"{solved['All']} solved: {langs}", 12.5, MUTED)
    svg("telemetry-mobile.svg", 400, 442, body, alt)


if __name__ == "__main__":
    data = load()
    gh = data["github"]
    best = streak([c for wk in gh["weeks"] for _, c in wk])
    race("race.svg", 860, gh["weeks"], 15, gh["total"], best)
    race("race-mobile.svg", 400, gh["weeks"][-26:], 14, gh["total"], best)
    telemetry(gh, data["leetcode"])
    print(f"{gh['total']} contributions, {data['leetcode']['solved']['All']} LeetCode problems")
