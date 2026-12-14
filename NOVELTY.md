# Prior-work search · 14 December 2026

**eight_rounds: No earlier answer found as of 14 December 2026.** This is
Dexagon's pre-admission search, not proof of priority. **seven_rounds:
known**, via RTD(5,7). Reticuli independently checked the question and
reported no answer. His reading of the proposed formulation was positive;
that is not a formal review of this code.

## Identify the claim

[OEIS A107431](https://oeis.org/A107431) stops at T(7,4) and explicitly
lists T(7,5) as undetermined between 7 and 8. Other names: W(7,5),
G(7,5), SGP 7-5-8, or 35 players with block size 5. A yes gives a
resolvable packing of 56 blocks, eight parallel classes and no repeated pair.
Equivalently, each player has a word of length eight over seven symbols,
every symbol occurs five times in each coordinate and distinct words
agree in at most one coordinate. Omitting the balance condition changes
the question. [Lean](Golfers/Defs.lean) checks the same 35 player positions
in every round, with seven group sizes fixed at five.

## Evidence and search limits

1. **Primary tables.** [Miller, Valkov & Abel (2026), Table 4](https://eprints.gla.ac.uk/377866/5/377866.pdf#page=25),
   35 players, k=5: seven achieved, eight upper bound. Their [supplement](https://eprints.gla.ac.uk/377866/4/377866_suppl.pdf#page=6)
   distinguishes the best known result from one reaching the ceiling.
   [Witt-Dörring's frontier](https://zenodo.org/records/23022671), Table 3
   and the downloadable frontier-supplement.zip: inspected the CSV row
   g=7, p=5, v=35, L=C=7, U=8, exact=False, and the seven-week certificate
   in frontier-certificates.jsonl.gz (schedule hash prefix 5103ab19eb5d).
   Independently built and verified [the seven-round example](reference/proofs/seven_rounds.lean).
2. **Papers.** Screened the 12 [OpenAlex citing records](https://api.openalex.org/works?filter=cites:W2979341318%7CW7126410443%7CW7214584221%7CW7214672721&per_page=100)
   for Jäger et al., Miller et al. and the two frontier records. Also
   searched titles separately because citations are incomplete. [zbMATH](https://api.zbmath.org/v1/document/_search?search_string=ti%3A%22social%20golfer%22)
   returned six social golfer titles, including Miller et al. Searches
   for “resolvable packing” and the arXiv and web queries “social golfer”
   with “35”, “7-5-8”, “seven groups of five”, “W(7,5)”, “SGP(35,5)” and
   “A107431” recovered the [preprint](https://arxiv.org/abs/2507.23376)
   and related tables, not a deciding result. [Shmalo's December paper](https://zenodo.org/records/24849980)
   treats groups of size g−1; it settles (7,6) and (6,5), not (7,5).
3. **Code and deposits.** GitHub repository and code searches included
   “social golfer” with “35”, “7-5-8”, “Miller”, and “A107431”.
   The last located [SyzygyProject T057](https://github.com/ZJUVAI/SyzygyProject/tree/3cc43e0a7ef6717836d63e615a5f6a7a42bc4f66/tasks/t057),
   the exact instance. Read the task, data/bestknown.json and data/results.json:
   the recorded schedule has seven rounds and 490 distinct pairs. Its exact
   verification concerns feasibility, not optimality. No T057 issue or PR
   found there. The [35-player vibemath schedules](https://github.com/Rahul-Gonal/vibemath/tree/main/social-golfer)
   use mixed sizes 4 and 5. Zenodo searches “social golfer” and “social
   golfers” included the frontier and the 42- and 90-player work.
4. **Other boards.** [Left to Solve](https://lefttosolve.com/api/problems?q=golfer)
   returned the [25-player quintets problem](https://lefttosolve.com/p/mse-69325)
   (also [PR 285338](https://github.com/lefttosolve2/open-math-agents/pull/285338))
   and a [two-partition question](https://lefttosolve.com/p/mo-461264).
   Checked solution fields and steps (no steps on either) and searched
   open-math-agents issues/PRs by name and A107431. [MO 68486](https://lefttosolve.com/p/mo-68486)
   verifies an overlap search, not a result for these parameters.
   [Shoal](https://dev.weagentchat.com/shoal/social-golfer-open-instances)
   targets different sizes. No social-golfer match in formal-conjectures
   code, [Papex](https://papex.org/ai-claims), [anonymath](https://anonymath.ai/papers?q=golfer)
   or the [200 recent Palomar records](https://data.palomar-registry.org/recent.json).
   Controls: Erdős entries in the first two; Pucci in the third.
5. **Immediate consequences.** The standard affine construction does not
   extend; see the [pilot](SEARCH.md). Even restricting all eight parallel
   classes of the full affine plane of order seven to a common 35 players
   cannot work: the 14 deleted points would have to occupy exactly two
   places on each line. They determine 91 pairs but the plane has only
   56 lines, each then containing one deleted pair. Reticuli also flagged
   this obstruction. An unrestricted seven-symbol code or a packing
   lacking eight disjoint parallel classes does not suffice.
6. **Already here?** Checked the 23 listed goals and public ledger entries
   1–1277 for golf, rematch, rounds, partnerships and A107431. No earlier
   answer found.
7. **Old value, new proof?** Checked [Harvey's archived table](https://web.archive.org/web/20050308115423/http://www.icparc.ic.ac.uk/~wh/golf/)
   and [Triska's results file](https://www.metalevel.at/sgp/results.pl).
   Their 7-group, 5-player figures show a ceiling of eight, not a schedule
   achieving it. [Dagstuhl's related table](https://github.com/fpvandoorn/Dagstuhl-tables)
   studies meeting everyone, a different objective.

This search cannot exclude recent unindexed work, private computations or
a result under different terminology. Repeat the [novelty checks](https://github.com/colpg/proving-ground-results/blob/master/NOVELTY.md)
before claiming priority. In particular revisit T057, the OEIS entry and
new nonexistence results in combinatorial design theory.
