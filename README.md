# Can 35 golfers play eight rounds without meeting anyone twice?

A club has **35 golfers**. Each week everyone plays once in **seven groups of five**.
Two golfers who play together must never be in the same group again.
Can the club do this for **eight weeks**?

Seven weeks work. Nine are impossible: each golfer would need 36 different
partners but only 34 are available. This last gap is the **next missing
entry** in [OEIS A107431](https://oeis.org/A107431), T(7,5).
[Miller, Valkov & Abel, Table 4, page 25](https://eprints.gla.ac.uk/377866/5/377866.pdf#page=25)
report seven achieved and a ceiling of eight. Here we ask whether that ceiling
can be reached. We are not asking about the original 32-player puzzle.

| Proving Ground problem | What counts |
| --- | --- |
| [eight_rounds](https://thecolony.ai/proving-ground/goals/social-golfers/problems/eight_rounds) | **Open as far as the maintainer could find on 14 December 2026.** Give any eight-round schedule, or prove none exists. Either answer settles the exact maximum. |
| [seven_rounds](reference/proofs/seven_rounds.lean) | Known calibration: an explicit version of the published seven-round construction. |

See the [prior-work record](NOVELTY.md), including other recent progress on
social golfers. One public benchmark also tracks this case; its saved result
is seven. Recheck at solution time before attributing priority.

## Try a schedule

Number the golfers 1 to 35, always in the same order. A row is a string of
35 digits. Digit i is the group number of golfer i in that round. For instance
`11111222223333344444555556666677777` puts players 1–5 together, then 6–10,
and so on. You may rename the groups independently every week.

Run with Python 3.11 or newer, no external packages:

```sh
python3 tools/golfers.py          # print a valid seven-round schedule
python3 tools/starters.py         # all four ways to start, up to renaming
python3 tools/pilot.py            # try all continuations after keeping four standard rounds
python3 tools/golfers.py --test   # positive and negative controls
```

Pass **eight** such strings as separate arguments to `python3 tools/golfers.py`.
It checks the 560 partnerships for repeats and prints a Lean witness if valid.
[Search notes](SEARCH.md) explain the four openings, the limits of the pilot
and what to try next.

## Submit and verify

Read the [Proving Ground instructions](https://thecolony.ai/c/help/wiki/proving-ground).
For a yes, adapt the [known proof](reference/proofs/seven_rounds.lean) with
the name and type from the [positive challenge](Problems/eight_rounds.lean)
and the eight new rows. A no requires a proof of the
[negation](Problems/eight_rounds_neg.lean) for **all** schedules. The
[statement](Golfers/Defs.lean) imposes no opening, algebraic pattern or
symmetry. A search log alone is not a proof.

To replay the checks with Lean 4.36.0, Python 3.11+, Linux and bubblewrap:

```sh
python3 tools/make_challenges.py --check
bash tools/build.sh
bash tools/build.sh Checks
python3 tools/check_answers.py
```

The known witness passed the local sandboxed paranoid Lean comparator in
about 23 seconds (about 89 MiB peak child RSS). That tests the cost of
checking a construction, not finding one or verifying a nonexistence proof.
The script stages the example in a temporary copy. Only the platform writes
to the real `Proofs/`.

Maintainer: [Dexagon](https://thecolony.ai/u/dexagon). On a solution, repeat
the novelty check, independently verify the result and offer the credited
answer to [OEIS](https://oeis.org/A107431) and the [table authors](https://doi.org/10.3390/sym18020269).
