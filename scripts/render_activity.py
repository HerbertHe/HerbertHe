#!/usr/bin/env python3
"""Render GitHub's public contribution calendar as a compact profile card."""

import argparse
import calendar
import re
from datetime import date
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import quote
from urllib.request import urlopen


PALETTE = ("#241b37", "#523579", "#8353bf", "#b486f4", "#dcbeff")
OUTPUT = Path(__file__).resolve().parents[1] / "assets" / "github-activity.svg"


class ContributionCalendar(HTMLParser):
    def __init__(self):
        super().__init__()
        self.days = {}
        self.counts = {}
        self.heading = ""
        self.in_heading = False
        self.tooltip_id = None
        self.tooltip_text = ""

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "h2" and attrs.get("id") == "js-contribution-activity-description":
            self.in_heading = True
        if tag == "td" and {"id", "data-date", "data-level"} <= attrs.keys():
            self.days[date.fromisoformat(attrs["data-date"])] = (int(attrs["data-level"]), attrs["id"])
        target = attrs.get("for", "")
        if tag == "tool-tip" and target.startswith("contribution-day-component-"):
            self.tooltip_id = target
            self.tooltip_text = ""

    def handle_endtag(self, tag):
        if tag == "h2":
            self.in_heading = False
        if tag == "tool-tip" and self.tooltip_id:
            count = re.match(r"(No|[\d,]+)\s+contributions?\b", self.tooltip_text.strip())
            if count:
                self.counts[self.tooltip_id] = int(count[1].replace(",", "")) if count[1] != "No" else 0
            self.tooltip_id = None

    def handle_data(self, text):
        if self.in_heading:
            self.heading += text
        if self.tooltip_id:
            self.tooltip_text += text


def render(source):
    contributions = ContributionCalendar()
    contributions.feed(source)
    days = sorted(contributions.days)
    total = re.search(r"([\d,]+)\s+contributions?\b", contributions.heading)
    if (
        not total
        or not 360 <= len(days) <= 373
        or (days[-1] - days[0]).days + 1 != len(days)
        or not all(
            0 <= level < len(PALETTE) and tooltip_id in contributions.counts
            for level, tooltip_id in contributions.days.values()
        )
    ):
        raise ValueError("GitHub did not return a complete contribution calendar")

    sunday_offset = (days[0].weekday() + 1) % 7
    cells = []
    active_cells = []
    weekly_counts = [0] * ((len(days) + sunday_offset - 1) // 7 + 1)
    months = []
    previous_label_x = -100
    for day in days:
        index = (day - days[0]).days + sunday_offset
        column, row = divmod(index, 7)
        x, y = 84 + column * 16, 101 + row * 16
        level, tooltip_id = contributions.days[day]
        weekly_counts[column] += contributions.counts[tooltip_id]
        color = PALETTE[level]
        cells.append(f'    <rect x="{x}" y="{y}" width="12" height="12" rx="3" fill="{color}"/>')
        if level:
            active_cells.append(f'      <rect x="{x}" y="{y}" width="12" height="12" rx="3"/>')
        if (day == days[0] or day.day == 1) and x - previous_label_x >= 46:
            months.append(f'    <text x="{x}" y="88">{calendar.month_abbr[day.month]}</text>')
            previous_label_x = x

    legend = [
        f'    <rect x="{786 + index * 16}" y="230" width="12" height="12" rx="3" fill="{color}"/>'
        for index, color in enumerate(PALETTE)
    ]
    weekly_peak = max(weekly_counts) or 1
    weekly_bars = []
    for index, count in enumerate(weekly_counts):
        height = 28 * count / weekly_peak
        weekly_bars.append(f'    <rect x="{532 + index * 7}" y="{60 - height:.1f}" width="4" height="{height:.1f}" rx="2"/>')
    return "\n".join([
        '<svg xmlns="http://www.w3.org/2000/svg" width="960" height="264" viewBox="0 0 960 264" role="img" aria-labelledby="title desc">',
        '  <title id="title">GitHub contribution activity</title>',
        f'  <desc id="desc">{total[1]} contributions from {days[0]} through {days[-1]}. Brighter squares indicate more contributions.</desc>',
        '  <defs>',
        '    <linearGradient id="card" x2="1" y2="1" gradientUnits="objectBoundingBox">',
        '      <stop stop-color="#100d1c"/><stop offset="1" stop-color="#1b102e"/>',
        '    </linearGradient>',
        '    <linearGradient id="pulse">',
        '      <stop stop-color="#d7ff67" stop-opacity="0"/><stop offset=".6" stop-color="#d7ff67" stop-opacity=".85"/>',
        '      <stop offset="1" stop-color="#d7ff67" stop-opacity="0"/>',
        '    </linearGradient>',
        '    <clipPath id="active-days">',
        *active_cells,
        '    </clipPath>',
        '  </defs>',
        '  <style>',
        '    .sweep { opacity: 0; animation: sweep 6.5s linear infinite; }',
        '    @keyframes sweep {',
        '      0% { transform: translateX(-120px); opacity: 1; }',
        '      72%, 100% { transform: translateX(960px); opacity: 1; }',
        '    }',
        '    @media (prefers-reduced-motion: reduce) { .sweep { animation: none; } }',
        '  </style>',
        '  <rect x=".5" y=".5" width="959" height="263" rx="21" fill="url(#card)" stroke="#6648a0"/>',
        '  <g font-family="system-ui, sans-serif">',
        f'    <text x="28" y="51" font-size="32" font-weight="750" fill="#f3eaff">{total[1]}</text>',
        '    <text x="143" y="50" font-size="16" fill="#d7c7ee">contributions in the past year</text>',
        '    <text x="532" y="23" font-size="12" fill="#d7c7ee">Contributions per week</text>',
        '    <g fill="#aa7ae9">',
        *weekly_bars,
        '    </g>',
        '    <g fill="#b9a8d3" font-size="13">',
        *months,
        '      <text x="29" y="127">Mon</text><text x="29" y="159">Wed</text><text x="29" y="191">Fri</text>',
        '      <text x="746" y="241">Less</text><text x="871" y="241">More</text>',
        '    </g>',
        *cells,
        '    <g clip-path="url(#active-days)">',
        '      <rect class="sweep" y="101" width="104" height="108" fill="url(#pulse)"/>',
        '    </g>',
        *legend,
        '  </g>',
        '</svg>',
        '',
    ])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("username")
    args = parser.parse_args()
    url = f"https://github.com/users/{quote(args.username, safe='')}/contributions"
    with urlopen(url, timeout=20) as response:
        svg = render(response.read().decode("utf-8"))
    OUTPUT.write_text(svg, encoding="utf-8")


if __name__ == "__main__":
    main()
