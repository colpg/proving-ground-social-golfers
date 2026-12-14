# A short route into the search

## The seven-round control

Number players by (x,y) with x = 0,…,4 and y = 0,…,6. In round t = 0,…,6
give (x,y) group 1 + ((y + tx) mod 7). Each group has one player for
each x. Players with equal x never meet. With different x, equality
of group labels determines a unique t since 7 is prime. This is the
RTD(5,7) construction in [Table 4](https://doi.org/10.3390/sym18020269).

Adding a round as-is cannot work. Each new group would have to be drawn
from a single x class, and a class of seven cannot be partitioned into fives.

## Four possible two-round starts

Give each group in week one a vertex on the left, and each group in week two
a vertex on the right. Join the groups for each player. No edge can occur
twice, and each vertex has five neighbours. Of the 49 possible edges, the
14 **unused** ones therefore form a simple bipartite graph of degree two.
Its cycles have even lengths at least four; the only possibilities are:

* 14
* 10 + 4
* 8 + 6
* 6 + 4 + 4

Up to independently renaming groups on each side, the cycles determine
the graph. Take one player for every non-cycle edge and rename players
accordingly. [starters.py](tools/starters.py) prints all four representatives.
These are different ways to begin a general search; no single one is forced.

## What the pilot excludes

[pilot.py](tools/pilot.py) fixes any four of the seven control rounds.
It joins players who haven't met. A group is a five-clique. To partition
players into groups, choose a clique containing the least remaining player,
then recurse. This gives every possible next round once, ignoring group names.

Join two such rounds if their sets of partnerships are disjoint. Count cliques
of up to four rounds, ignoring week order. Cross-check candidate rounds and
all seven-week completions with the direct player-pair verifier.

| Number of four-round starts | Add 1 | Add 2 | Add 3 | Add 4 |
| ---: | ---: | ---: | ---: | ---: |
| 14 | 108 | 171 | 64 | 0 |
| 21 | 185 | 171 | 64 | 0 |

Each entry counts continuations **per start**, not isomorphism classes.
All 35 choices have at least the expected seven-round solution. None can
reach eight. This took about two seconds locally. It is an experiment,
not a Lean impossibility proof. The larger exploratory counts with only
three fixed rounds were stopped before completion; we draw no conclusion
from them.

## What remains

Try replacing at least four rounds, or start with a representative above.
In a complete solution each player meets 32 people. The graph joining
players who **never** meet must therefore be a union of cycles of length
at least three on 35 vertices. Unlike the opening graph, this one need not
be bipartite. For a fixed choice of these cycles, groups may use only the
other pairs and must cover each of those exactly once.

The Lean checker looks instead at pairs of rounds: the 35 pairs of group
labels must be distinct. A repeated pair of labels occurs exactly when two
different players meet in both rounds. Equal row lengths are checked before
pairing entries, so no player is lost to truncation.
