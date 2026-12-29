#!/usr/bin/env python3
"""Draws the graphics of the README. Run it after a change: python3 docs/assets/generate.py"""

from html import escape
from pathlib import Path
from typing import List, Tuple

HERE = Path(__file__).resolve().parent
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
BLUE, TEAL, GREEN, AMBER = "#2563eb", "#0d9488", "#16a34a", "#d97706"

# Every panel brings its own background, so it reads well on a light and on a dark page.
STYLE = """
.bg{fill:#ffffff}.edge{stroke:#d0d7de}.ink{fill:#1f2328}.soft{fill:#59636e}.rail{stroke:#d0d7de}.grid{stroke:#1f2328;opacity:.05}
@media (prefers-color-scheme: dark){.bg{fill:#0d1117}.edge{stroke:#3d444d}.ink{fill:#f0f6fc}.soft{fill:#9198a1}.rail{stroke:#3d444d}.grid{stroke:#f0f6fc;opacity:.05}}
.run{stroke-dasharray:6 14;animation:run 1.4s linear infinite}
@keyframes run{to{stroke-dashoffset:-20}}
@media (prefers-reduced-motion: reduce){*{animation:none!important}}
"""


def svg(name: str, width: int, height: int, title: str, body: str) -> None:
    text = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img">\n'
        f"<title>{escape(title)}</title>\n<style>{STYLE}</style>\n{body}\n</svg>\n"
    )
    (HERE / name).write_text(text, encoding="utf-8")


def text(x: float, y: float, words: str, size: int, css: str = "ink", weight: int = 400, anchor: str = "middle", font: str = SANS, extra: str = "") -> str:
    return (
        f'<text x="{x:g}" y="{y:g}" class="{css}" font-family="{font}" font-size="{size}" font-weight="{weight}" '
        f'text-anchor="{anchor}" {extra}>{escape(words)}</text>'
    )


def panel(width: int, height: int) -> str:
    return f'<rect class="bg edge" x="1" y="1" width="{width - 2}" height="{height - 2}" rx="16" stroke-width="1.5"/>'


def gradient(name: str = "g") -> str:
    return (
        f'<linearGradient id="{name}" x1="0" x2="1"><stop offset="0" stop-color="{BLUE}"/>'
        f'<stop offset=".55" stop-color="{TEAL}"/><stop offset="1" stop-color="{GREEN}"/></linearGradient>'
    )


def header() -> None:
    grid = "".join(f'<path class="grid" d="M{x} 1V279"/>' for x in range(40, 1200, 40))
    grid += "".join(f'<path class="grid" d="M1 {y}H1199"/>' for y in range(40, 280, 40))
    steps = [("FIND", BLUE), ("RUN", TEAL), ("BACK UP", GREEN), ("ALERT", AMBER)]
    places = [270, 490, 710, 930]
    row = f'<path class="rail" d="M{places[0]} 218H{places[-1]}" stroke-width="2"/>'
    row += f'<path class="run" d="M{places[0]} 218H{places[-1]}" stroke="url(#g)" stroke-width="2"/>'
    for (label, colour), x in zip(steps, places):
        row += f'<circle class="bg" cx="{x}" cy="218" r="8" stroke="{colour}" stroke-width="3"/>'
        row += text(x, 248, label, 13, "soft", 600, font=MONO, extra='letter-spacing="1"')
    title = (
        f'<text x="600" y="118" font-family="{SANS}" font-size="78" font-weight="800" letter-spacing="-3" '
        'text-anchor="middle" fill="url(#g)">Server Control Panel</text>'
    )
    svg("header.svg", 1200, 280, "Server Control Panel: your Docker Compose server, from the browser",
        f"<defs>{gradient()}</defs>{panel(1200, 280)}{grid}{title}"
        + text(600, 166, "Your Docker Compose server, from the browser.", 24, "soft") + row)


def divider() -> None:
    svg("divider.svg", 1200, 12, "",
        f'<defs>{gradient()}</defs><path class="rail" d="M0 6H1200" stroke-width="1.5"/>'
        '<path d="M480 6H720" stroke="url(#g)" stroke-width="3" stroke-linecap="round"/>')


def flow(name: str, title: str, colour: str, steps: List[Tuple[str, str]], back: Tuple[int, int, str] = (0, 0, "")) -> None:
    """Numbered steps on a line; `back` draws a way back from one step to an earlier one."""
    height = 210 if back[2] else 170
    top = 100 if back[2] else 58
    gap = 1000 / (len(steps) - 1)
    xs = [100 + i * gap for i in range(len(steps))]
    body = panel(1200, height)
    body += f'<path class="rail" d="M{xs[0]:g} {top}H{xs[-1]:g}" stroke-width="3"/>'
    body += f'<path class="run" d="M{xs[0]:g} {top}H{xs[-1]:g}" stroke="{colour}" stroke-width="3"/>'
    if back[2]:
        start, end = xs[back[0]], xs[back[1]]
        body += f'<path d="M{start:g} {top - 30}V46H{end:g}V{top - 32}" fill="none" stroke="{colour}" stroke-width="2" stroke-dasharray="4 5"/>'
        body += f'<path d="M{end - 6:g} {top - 38}L{end:g} {top - 28}L{end + 6:g} {top - 38}" fill="none" stroke="{colour}" stroke-width="2"/>'
        body += text((start + end) / 2, 36, back[2], 15, "soft", 500)
    for i, ((label, note), x) in enumerate(zip(steps, xs), 1):
        body += f'<circle class="bg" cx="{x:g}" cy="{top}" r="25" stroke="{colour}" stroke-width="3"/>'
        body += f'<text x="{x:g}" y="{top + 6}" text-anchor="middle" font-family="{MONO}" font-size="16" font-weight="700" fill="{colour}">{i:02}</text>'
        body += text(x, top + 56, label, 17, "ink", 650) + text(x, top + 79, note, 13, "soft")
    svg(name, 1200, height, title, body)


def card(name: str, colour: str, title: str, lines: List[str], tag: str) -> None:
    body = panel(380, 190) + f'<path d="M17 2H363" stroke="{colour}" stroke-width="4" stroke-linecap="round"/>'
    body += text(28, 56, title, 25, "ink", 700, "start")
    for i, line in enumerate(lines):
        body += text(28, 90 + i * 24, line, 16, "soft", anchor="start")
    width = 20 + len(tag) * 8.2
    body += f'<rect x="28" y="142" width="{width:g}" height="26" rx="13" fill="{colour}" opacity=".14"/>'
    body += f'<text x="{28 + width / 2:g}" y="160" text-anchor="middle" font-family="{MONO}" font-size="13" font-weight="600" fill="{colour}">{escape(tag)}</text>'
    svg(name, 380, 190, f"{title}: {' '.join(lines)}", body)


def main() -> None:
    header()
    divider()
    card("card-run.svg", BLUE, "Run", ["See every project live. Start,", "stop and read its logs."], "live status")
    card("card-backup.svg", GREEN, "Back up", ["Send database dumps to your", "own Google Drive."], "daily or weekly")
    card("card-alert.svg", AMBER, "Alert", ["Hear about a problem once,", "and again when it is over."], "telegram + email")
    flow("flow-setup.svg", "Install, workspace, scan results, Google Drive, done", BLUE, [
        ("Install", "one command"), ("Workspace", "pick a folder"), ("Scan results", "choose the projects"),
        ("Google Drive", "now or later"), ("Done", "open the dashboard")])
    flow("flow-backup.svg", "Check, dump, compress, upload, remove old copies. After a failure, a retry starts again from check.", GREEN, [
        ("Check", "Drive, service, disk"), ("Dump", "inside the container"), ("Compress", "gzip, optional"),
        ("Upload", "to your Drive"), ("Remove old copies", "keeps the newest")],
        (3, 0, "failed: see why, then retry"))


if __name__ == "__main__":
    main()
