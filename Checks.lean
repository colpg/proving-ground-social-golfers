import Golfers

open Golfers

private def first : List Nat := [1, 2, 3, 4, 5, 6, 7, 1, 2, 3, 4, 5, 6, 7, 1, 2, 3, 4, 5, 6, 7, 1, 2, 3, 4, 5, 6, 7, 1, 2, 3, 4, 5, 6, 7]
private def second : List Nat := [1, 2, 3, 4, 5, 6, 7, 2, 3, 4, 5, 6, 7, 1, 3, 4, 5, 6, 7, 1, 2, 4, 5, 6, 7, 1, 2, 3, 5, 6, 7, 1, 2, 3, 4]
private def third : List Nat := [1, 2, 3, 4, 5, 6, 7, 3, 4, 5, 6, 7, 1, 2, 5, 6, 7, 1, 2, 3, 4, 7, 1, 2, 3, 4, 5, 6, 2, 3, 4, 5, 6, 7, 1]

example : valid 3 [first, second, third] = true := by decide +kernel
example : valid 2 [first, first.reverse] = false := by decide +kernel
example : valid 3 [first, second, first] = false := by decide +kernel
example : valid 2 [first, second.tail] = false := by decide +kernel
example : valid 1 [first ++ [7]] = false := by decide +kernel
example : valid 1 [0 :: first.tail] = false := by decide +kernel
example : valid 1 [2 :: first.tail] = false := by decide +kernel
example : valid 8 [first, second] = false := by decide +kernel
example : valid 8 [] = false := by decide +kernel
