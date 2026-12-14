"""Direct check by player pairs, independent of the Lean round-pair test."""
import argparse
from itertools import combinations

PLAYERS = range(35)
LABELS = "1234567"


def affine():
    return ["".join(str(1 + (y + t*x) % 7) for x in range(5) for y in range(7))
            for t in range(7)]


def check(rows, weeks=8):
    if len(rows) != weeks:
        raise ValueError(f"expected {weeks} rounds")
    seen = {}
    for t, row in enumerate(rows, 1):
        if len(row) != 35 or any(row.count(g) != 5 for g in LABELS):
            raise ValueError(f"round {t}: each label 1..7 must occur exactly five times")
        for i, j in combinations(PLAYERS, 2):
            if row[i] == row[j]:
                if (i, j) in seen:
                    raise ValueError(f"players {i+1} and {j+1} meet in rounds {seen[i,j]} and {t}")
                seen[i, j] = t
    return len(seen)


def test():
    rows = affine()
    if check(rows, 7) != 490:
        raise AssertionError("wrong pair count")
    for bad in (rows, rows + [rows[0]], rows + [rows[0].translate(str.maketrans(LABELS, LABELS[::-1]))],
                rows + ["1"*35], rows + [rows[0][:-1]], rows + [rows[0][:-1]+"8"]):
        try:
            check(bad)
        except ValueError:
            continue
        raise AssertionError("bad table accepted")
    print("Seven rounds cover 490 pairs; all negative controls rejected.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--test", action="store_true")
    parser.add_argument("rows", nargs="*", help="8 strings of 35 group labels in fixed player order")
    args = parser.parse_args()
    if args.test:
        if args.rows:
            parser.error("use --test alone")
        test()
    elif not args.rows:
        print("Known seven rounds only:", *affine(), sep="\n")
    else:
        try:
            total = check(args.rows)
        except ValueError as exc:
            parser.error(str(exc))
        print(total, "distinct pairs; Lean witness:")
        print("[" + ",\n ".join("[" + ", ".join(row) + "]" for row in args.rows) + "]")
