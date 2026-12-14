"""Enumerate legal continuations of a specified subset of the seven affine rounds."""
from itertools import combinations
from golfers import PLAYERS, affine, check

FULL = (1 << 35) - 1


def bits(n):
    while n:
        b = n & -n
        yield b.bit_length() - 1
        n -= b


def next_rounds(rows):
    # Adjacent if the two players have never been in the same group.
    adj = [sum(1 << j for j in PLAYERS if j != i and all(r[i] != r[j] for r in rows))
           for i in PLAYERS]

    def cliques(pool, group, need):
        if not need:
            yield group
        while need and pool.bit_count() >= need:
            bit = pool & -pool
            pool -= bit
            yield from cliques(pool & adj[bit.bit_length()-1], group | bit, need-1)

    starts = [[] for _ in PLAYERS]
    for g in cliques(FULL, 0, 5):
        starts[(g & -g).bit_length()-1].append(g)

    def partition(left, groups):
        if not left:
            yield groups
            return
        for g in starts[(left & -left).bit_length()-1]:
            if g & left == g:
                yield from partition(left ^ g, groups + (g,))

    return partition(FULL, ())


def row_for(groups):
    return "".join(str(j+1) for i in PLAYERS for j, g in enumerate(groups) if g >> i & 1)


def pairs(groups):
    return sum(1 << (35*i+j) for g in groups for i, j in combinations(bits(g), 2))


def search(rows):
    if len(rows) != 4:
        raise ValueError("this pilot takes four fixed rounds")
    check(rows, len(rows))
    rounds = list(next_rounds(rows))
    for g in rounds:
        check(rows + [row_for(g)], 5)
    masks = [pairs(g) for g in rounds]
    if len(set(masks)) != len(masks):
        raise RuntimeError("group relabelling duplicate")
    # Edge if the two candidate rounds do not reuse any partnership.
    adj = [sum(1 << j for j in range(i) if not m & masks[j]) for i, m in enumerate(masks)]
    counts = [0] * (9-len(rows))

    def visit(pool, chosen):
        counts[len(chosen)] += 1
        if len(chosen) == 3:
            check(rows + [row_for(rounds[j]) for j in chosen], 7)
        if len(rows) + len(chosen) == 8:
            answer = rows + [row_for(rounds[j]) for j in chosen]
            check(answer)
            raise SystemExit("Unexpected solution: " + " ".join(answer))
        for j in bits(pool):
            visit(pool & adj[j], chosen + (j,))

    visit((1 << len(rounds))-1, ())
    return tuple(counts[1:])


if __name__ == "__main__":
    from collections import Counter
    base = affine()
    cases = Counter()
    for kept in combinations(range(7), 4):
        counts = search([base[j] for j in kept])
        if not counts[2]:
            raise RuntimeError("lost the known seven-round completion")
        cases[counts] += 1
    for counts, n in sorted(cases.items()):
        print(n, "starters; numbers of 1-, 2-, 3-, 4-round extensions:", counts)
    if cases != {(108, 171, 64, 0): 14, (185, 171, 64, 0): 21}:
        raise RuntimeError("pilot counts changed")
