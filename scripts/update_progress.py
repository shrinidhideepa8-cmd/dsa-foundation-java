#!/usr/bin/env python3
"""Rebuild the progress section of README.md from the solution files.

A problem counts as solved when its Java file contains the line
    * Status: DONE
Use REVISIT for problems you solved but want to come back to.

Run locally with:  python scripts/update_progress.py
(The GitHub Action also runs it on every push.)
"""
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
START = "<!-- PROGRESS:START -->"
END = "<!-- PROGRESS:END -->"
STATUS_RE = re.compile(r"^\s*\*\s*Status:\s*(\w+)", re.MULTILINE)
ICON = {"DONE": "✅", "REVISIT": "🔁", "TODO": "⬜"}


def status_of(path: Path) -> str:
    if not path.exists():
        return "TODO"
    m = STATUS_RE.search(path.read_text(encoding="utf-8"))
    s = m.group(1).upper() if m else "TODO"
    return s if s in ICON else "TODO"


def bar(done: int, total: int, width: int = 20) -> str:
    filled = round(width * done / total) if total else 0
    return "█" * filled + "░" * (width - filled)


def main() -> None:
    data = json.loads((ROOT / "problems.json").read_text(encoding="utf-8"))
    modules = data["modules"]
    total = sum(len(m["problems"]) for m in modules)

    rows_summary, sections = [], []
    solved_all = revisit_all = 0
    for m in modules:
        n = len(m["problems"])
        done = revisit = 0
        lines = [
            "| # | Problem | Level | Practice | Solution | Status |",
            "|---:|---|---|---|---|:---:|",
        ]
        for p in m["problems"]:
            s = status_of(ROOT / p["file"])
            if s in ("DONE", "REVISIT"):
                done += 1
            if s == "REVISIT":
                revisit += 1
            practice = f"[LeetCode]({p['link']})" if p["link"] else "Custom"
            lines.append(
                f"| {p['number']} | {p['title']} | {p['difficulty']} | {practice} "
                f"| [Java]({p['file']}) | {ICON[s]} |"
            )
        solved_all += done
        revisit_all += revisit
        pct = round(100 * done / n)
        gate = "🟢 ready to move on" if done >= 8 else ""
        rows_summary.append(
            f"| {m['id']} | {m['name']} | `{bar(done, n, 10)}` | {done}/{n} | {pct}% {gate} |"
        )
        sections.append(
            f"<details{' open' if 0 < done < n else ''}>\n"
            f"<summary><b>{m['id']}. {m['name']}</b> — {done}/{n}</summary>\n\n"
            + "\n".join(lines)
            + "\n\n</details>"
        )

    pct_all = round(100 * solved_all / total)
    color = "brightgreen" if pct_all >= 75 else "yellow" if pct_all >= 25 else "orange"
    badge = (
        f"![Progress](https://img.shields.io/badge/solved-{solved_all}%2F{total}-{color}"
        f"?style=for-the-badge)"
    )
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

    block = "\n".join(
        [
            START,
            badge,
            "",
            "```",
            f"Overall  {bar(solved_all, total, 30)}  {solved_all}/{total}  ({pct_all}%)",
            "```",
            f"✅ solved · 🔁 solved, revisit later ({revisit_all}) · ⬜ not yet — _last updated {stamp}_",
            "",
            "| # | Module | Progress | Solved | % |",
            "|---:|---|---|:---:|---|",
            *rows_summary,
            "",
            "## Problems",
            "",
            "\n\n".join(sections),
            END,
        ]
    )

    text = README.read_text(encoding="utf-8")
    new = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda _: block, text, flags=re.S)
    if new != text:
        README.write_text(new, encoding="utf-8")
    print(f"Solved {solved_all}/{total} ({pct_all}%)")


if __name__ == "__main__":
    main()
