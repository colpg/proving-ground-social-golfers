namespace Golfers

/-- Entry i is the group number of the same player i in every round.
    Seven counts of five exhaust the 35 entries, leaving no other labels. -/
def isRound (row : List Nat) : Bool :=
  row.length == 35 && [1, 2, 3, 4, 5, 6, 7].all (fun g => row.count g == 5)

/-- Two players have the same pair of group labels exactly when they play
    together in both rounds. Group numbers may be reused in different rounds. -/
def compatible (a b : List Nat) : Bool := decide (a.zip b).Nodup

def noRematches : List (List Nat) → Bool
  | [] => true
  | a :: rest => rest.all (compatible a) && noRematches rest

def valid (weeks : Nat) (rows : List (List Nat)) : Bool :=
  rows.length == weeks && rows.all isRound && noRematches rows

def Possible (weeks : Nat) : Prop :=
  ∃ rows : List (List Nat), valid weeks rows = true

end Golfers
