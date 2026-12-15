import Golfers.Statements

-- Known RTD(5,7) calibration, not a resolution of the eight-round problem.
-- Players p = 7*x + y have x < 5 and y < 7.
-- Round t assigns group 1 + (y + t*x) mod 7.
-- Each group has one player for each x, hence exactly five players.
-- A repeated partnership would give (t-u)*(x-x') = 0 mod 7.
-- Primality forces x=x' and then y=y', contradicting distinct players.
-- The standard construction is also documented by the goal maintainer.
-- Here the formula replaces a hand-transcribed table; Lean checks the instance.
theorem Golfers.seven_rounds : Golfers.seven_rounds.Statement := by
  refine ⟨(List.range 7).map (fun t =>
    (List.range 35).map (fun p => 1 + ((p % 7 + t * (p / 7)) % 7))), ?_⟩
  decide +kernel
