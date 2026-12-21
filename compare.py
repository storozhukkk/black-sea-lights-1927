"""Compare reported clock labels within a single early-morning window."""

import argparse
import csv
from itertools import combinations
from pathlib import Path
import re

DATA = Path(__file__).resolve().parent / "data" / "mentions.csv"


def minute(clock):
    """Convert a reported HH:MM label to minutes without a time zone correction."""
    if not re.fullmatch(r"(?:[01][0-9]|2[0-3]):[0-5][0-9]", clock):
        raise ValueError(f"Invalid HH:MM value {clock!r}")
    hour, minutes = map(int, clock.split(":"))
    return hour * 60 + minutes


def read_mentions(path=DATA):
    with Path(path).open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        fields = {"mention_id", "source_id", "locator", "source_family", "place",
                  "clock_hm", "clock_basis", "uncertainty_min", "status", "reading_note"}
        if set(reader.fieldnames or []) != fields or len(reader.fieldnames) != len(fields):
            raise ValueError("Unexpected columns in mentions table")
        rows = list(reader)
    seen = set()
    for index, row in enumerate(rows, start=2):
        if None in row or any(not (s or "").strip() for s in row.values()):
            raise ValueError(f"Missing or extra field in row {index}")
        key = row["mention_id"]
        if key in seen:
            raise ValueError(f"Duplicate mention ID {key}")
        seen.add(key)
        minute(row["clock_hm"])
    return rows


def compare(rows, tolerance):
    """Count all qualifying unordered pairs. Each mention may occur more than once."""
    if tolerance < 0:
        raise ValueError("Tolerance must be nonnegative")
    matches = []
    for a, b in combinations(rows, 2):
        if a["place"] == b["place"]:
            continue
        gap = abs(minute(a["clock_hm"]) - minute(b["clock_hm"]))
        if gap <= tolerance:
            shared = (a["source_id"] == b["source_id"] or
                      a["source_family"] == b["source_family"])
            matches.append((a["mention_id"], b["mention_id"], gap,
                            "shared source" if shared else "independence unverified"))
    return matches


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--minutes", nargs="+", type=int, default=[0, 1, 5, 10],
                        help="Maximum absolute difference between two labels")
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    if min(args.minutes) < 0:
        parser.error("Tolerance must be nonnegative")
    rows = read_mentions()
    print(f"{len(rows)} mentions | {len({r['place'] for r in rows})} places | "
          f"{len({r['source_family'] for r in rows})} source family")
    print("Unverified clock labels only. A pair does not establish a shared event.")
    for limit in args.minutes:
        matches = compare(rows, limit)
        shared = sum(m[3] == "shared source" for m in matches)
        print(f"Gap <= {limit:2} min | {len(matches)} pairs | {shared} shared source")
        if args.details:
            for left, right, gap, relation in matches:
                print(f"  {left}  {right}  {gap:2} min  {relation}")


if __name__ == "__main__":
    main()
