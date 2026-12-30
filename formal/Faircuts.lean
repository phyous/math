import Std

/-! Local counting and utility steps of the two-valued cut theorem.
  m = ceiling of the high price, b = number of cheap items,
  t = target cheap items with a high-item majority, s = inner gap sum
  in the shortest high-item block. -/
namespace StudyFaircuts

theorem rounded (b m : Nat) (h : m ≤ b) :
    let t := (b-m+1)/2
    b ≤ m+2*t ∧ m+2*t ≤ b+1 := by
  dsimp
  omega

theorem circular (s b t m : Nat) (excess : t < s)
    (shortest : 2*s < b) (target : b ≤ m + 2*t) :
    2 + 2*(s-t) ≤ 2*((m+1)/2) ∧
    (m < 2 + 2*(s-t) → m%2 = 1 ∧ b = 2*s+1 ∧ m = 2*(s-t)+1) := by
  omega

theorem seam (a b g s : Nat) (ha : s ≤ a) (hb : s ≤ b)
    (sum : a+b+g = 2*s+1) :
    g ≤ 1 ∧ (a=s ∨ b=s) ∧ (g=1 → a=s ∧ b=s) := by
  omega

-- The seam identity at arbitrary block length, before the parity step.
-- A rotation is written as a block of internal gaps, another such block,
-- and the single gap cut by the seam.
theorem split (a b : List Nat) (g s : Nat)
    (ha : s ≤ a.sum) (hb : s ≤ b.sum)
    (sum : (a ++ b ++ [g]).sum = 2*s+1) :
    g ≤ 1 ∧ (a.sum=s ∨ b.sum=s) ∧ (g=1 → a.sum=s ∧ b.sum=s) := by
  apply seam _ _ _ _ ha hb
  simpa [Nat.add_assoc] using sum

-- If the circular majority arc needs no deletion, the value gap after
-- replacing the integer upper price by the actual price stays within one.
theorem gap (price m b t : Rat) (lo : m-1 < price) (hi : price ≤ m)
    (hl : b ≤ m+2*t) (hu : m+2*t ≤ b+1) :
    -1 < price + 2*t - b ∧ price + 2*t - b ≤ 1 := by
  grind

-- In the lower construction there are m cheap items in total.
-- A majority of d high items and x cheap items cannot include a cheap
-- item, since removing one of them would still leave strict envy.
theorem majority (price m d x : Rat) (lo : m-1 < price)
    (pos : 0 ≤ price) (more : 1 ≤ d) (cheap : 1 ≤ x) :
    1 < d*price + 2*x - m := by
  have z := Rat.mul_le_mul_of_nonneg_right more pos
  grind

#print axioms rounded
#print axioms circular
#print axioms seam
#print axioms split
#print axioms gap
#print axioms majority
end StudyFaircuts
