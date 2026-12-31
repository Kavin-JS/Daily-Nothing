"""Add each finished day's average PM2.5 and PM10 for Chennai to data/chennai.csv."""
import csv
import json
import re
import sys
import urllib.request
from collections import defaultdict
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CSV = ROOT / "data/chennai.csv"
README = ROOT / "README.md"
URL = ("https://air-quality-api.open-meteo.com/v1/air-quality?latitude=13.0827&longitude=80.2707"
       "&hourly=pm2_5,pm10&timezone=Asia%2FKolkata&past_days=92&forecast_days=1")
IST = timezone(timedelta(hours=5, minutes=30))
LIMIT = 60  # India's 24-hour PM2.5 standard, in µg/m³
DAYS = 90  # days shown in the chart


def daily_means(hourly, today):
    """Average the days before today that have all 24 hours of both readings."""
    days = defaultdict(list)
    for time, pm25, pm10 in zip(hourly["time"], hourly["pm2_5"], hourly["pm10"], strict=True):
        if time[:10] < today and pm25 is not None and pm10 is not None:
            days[time[:10]].append((pm25, pm10))
    return {day: tuple(f"{sum(v) / 24:.1f}" for v in zip(*hours))
            for day, hours in days.items() if len(hours) == 24}


def chart(rows, ink, grid, line):
    """Draw the last DAYS days of PM2.5, spaced by date so missing days show as gaps."""
    last = date.fromisoformat(max(rows))
    first = last - timedelta(days=DAYS - 1)
    points = [((date.fromisoformat(d) - first).days, float(rows[d][0])) for d in sorted(rows)]
    points = [p for p in points if p[0] >= 0]
    top = max(LIMIT * 1.25, max(v for _, v in points) * 1.1)

    def y(value):
        return 270 - value / top * 200

    width = 900 / DAYS
    bars = "".join(f'<rect x="{50 + i * width:.1f}" y="{y(v):.1f}" width="{width - 2:.1f}" '
                   f'height="{270 - y(v):.1f}" fill="{line}"/>' for i, v in points)
    label = f"Daily average PM2.5 in Chennai, {first:%d %b %Y} to {last:%d %b %Y}"
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 310" role="img" aria-label="{label}">'
            f'<g font-family="system-ui,sans-serif" font-size="15" fill="{ink}">'
            f'<text x="50" y="34" font-size="20" font-weight="600">Daily average PM2.5 in Chennai (µg/m³)</text>{bars}'
            f'<path d="M50 270H950" stroke="{grid}"/>'
            f'<path d="M50 {y(LIMIT):.1f}H950" stroke="{ink}" stroke-dasharray="6 5"/>'
            f'<text x="950" y="34" text-anchor="end">Dashed line: India\'s 24-hour limit, {LIMIT}</text>'
            f'<text x="50" y="294">{first:%d %b %Y}</text>'
            f'<text x="950" y="294" text-anchor="end">{last:%d %b %Y}</text></g></svg>\n')


def main():
    with urllib.request.urlopen(URL, timeout=30) as response:
        fetched = daily_means(json.load(response)["hourly"], datetime.now(IST).date().isoformat())
    if not fetched:
        sys.exit("Open-Meteo returned no complete days; nothing was changed.")

    rows = {}
    if CSV.exists():
        with CSV.open(newline="") as f:
            rows = {r["date"]: (r["pm2_5"], r["pm10"]) for r in csv.DictReader(f)}
    # Days already logged win, so later model revisions do not rewrite history.
    rows = fetched | rows

    with CSV.open("w", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(("date", "pm2_5", "pm10"))
        out.writerows((day, *rows[day]) for day in sorted(rows))
    (ROOT / "data/light.svg").write_text(chart(rows, "#1f2328", "#d1d9e0", "#0969da"))
    (ROOT / "data/dark.svg").write_text(chart(rows, "#f0f6fc", "#3d444d", "#4493f8"))

    day = max(rows)
    latest = f"**{date.fromisoformat(day):%d %B %Y}:** PM2.5 {rows[day][0]} µg/m³, PM10 {rows[day][1]} µg/m³"
    text, found = re.subn(r"(<!-- latest -->).*?(<!-- /latest -->)", rf"\g<1>{latest}\g<2>", README.read_text())
    if found != 1:
        sys.exit("README.md has lost its <!-- latest --> markers.")
    README.write_text(text)


def check():
    hours = [f"2026-01-0{d}T{h:02}:00" for d in (1, 2, 3) for h in range(24)]
    pm25 = [10.0] * 12 + [20.0] * 12 + [None] + [5.0] * 47
    means = daily_means({"time": hours, "pm2_5": pm25, "pm10": [30.0] * 72}, "2026-01-03")
    # Day 2 has a missing hour and day 3 is still today, so only day 1 counts.
    assert means == {"2026-01-01": ("15.0", "30.0")}, means
    svg = chart({"2026-01-01": ("15.0", "30.0"), "2026-01-03": ("99.0", "30.0")}, "a", "b", "c")
    assert svg.count("<rect") == 2


if __name__ == "__main__":
    check() if sys.argv[1:] == ["--check"] else main()
