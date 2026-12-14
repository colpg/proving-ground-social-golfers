"""One representative of every two-round start, up to player and group relabelling."""
from golfers import check


def parts(n, low=2):
    if n == 0:
        yield ()
    for k in range(low, n+1):
        for rest in parts(n-k, k):
            yield (k,) + rest


def starter(lengths):
    # A player belongs to one group in each round: take the edges of K(7,7)
    # except the indicated cycles. Lengths count vertices on ONE side.
    omitted = set()
    offset = 0
    for k in lengths:
        for i in range(k):
            omitted.add((offset+i, offset+i))
            omitted.add((offset+i, offset+(i+1) % k))
        offset += k
    edges = [(a, b) for a in range(7) for b in range(7) if (a, b) not in omitted]
    rows = ["".join(str(e[j]+1) for e in edges) for j in (0, 1)]
    check(rows, 2)
    return rows


if __name__ == "__main__":
    cases = list(parts(7))
    if cases != [(2, 2, 3), (2, 5), (3, 4), (7,)]:
        raise RuntimeError("incomplete list of opening types")
    for lengths in cases:
        print("Unused edge cycle lengths:", *[2*k for k in lengths])
        print(*starter(lengths), sep="\n")
