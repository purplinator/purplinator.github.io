"""Counts from the summer research list for the applicant guides.

Reads undergrad/reu/programs.yml and prints the counts a guide may quote, with
the date they were computed. Guides quote these numbers, never hand counts.

    uv run python scripts/advice_counts.py > undergrad/_notes/advice/counts.md
"""
import collections
import datetime
from pathlib import Path

import yaml

DATA = Path(__file__).resolve().parent.parent / "undergrad/reu/programs.yml"
MONTHS = ["January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December"]


def main():
    items = yaml.safe_load(DATA.read_text())
    shown = [it for it in items if it.get("last_verified")]
    live = [it for it in shown if it.get("status") != "cancelled"]
    print(f"# Counts from programs.yml ({datetime.date.today():%Y-%m-%d})\n")
    print(f"- Programs on the list: {len(shown)} (cancelled this season: {len(shown) - len(live)})")
    kinds = collections.Counter(it.get("kind") for it in shown)
    print("- By kind: " + ", ".join(f"{k} {n}" for k, n in kinds.most_common()))
    for key, label in [("noncitizens", "Open without U.S. citizenship or permanent residency"),
                       ("community_college", "Open to community college students")]:
        c = collections.Counter(it.get(key) for it in shown)
        print(f"- {label}: page says yes {c[True]}, says no {c[False]}, does not say {c[None]}")
    print(f"- Apply through NSF ETAP: {sum(1 for it in shown if it.get('applies_via') == 'etap')}")
    print(f"- Pages that state a year-in-school limit: {sum(1 for it in shown if it.get('year_limits'))}")
    for label, field in [("posted deadline", "deadline"), ("posted or expected deadline", None)]:
        m = collections.Counter()
        for it in live:
            d = it.get("deadline") if field else (it.get("deadline") or it.get("expected_deadline"))
            if d:
                m[d.month if hasattr(d, "month") else int(str(d)[5:7])] += 1
        total = sum(m.values())
        order = [8, 9, 10, 11, 12, 1, 2, 3, 4, 5, 6, 7]
        print(f"- By month of {label} ({total} programs): " +
              ", ".join(f"{MONTHS[k - 1]} {m[k]}" for k in order if m[k]))
    none = sum(1 for it in live if not it.get("deadline") and not it.get("expected_deadline"))
    print(f"- No posted or expected deadline: {none}")


if __name__ == "__main__":
    main()
