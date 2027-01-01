import Std

namespace StudyBallots
open Lean.Grind Lean.Grind.OrderedRing

/- A finite family has furnished a highest-score vector x. Any acceptable
   maximizer w has a vector in the family. A committee u realizes x.
   We do not need any relation between the ordering of entries and g. -/
theorem highest {V W C : Type} [LE C] [Std.IsPreorder C] (g : V → C) (counts : W → V)
    (family : V → Prop) (acceptable : W → Prop) (u w : W)
    (top : ∀ v, family v → g v ≤ g (counts u))
    (closed : ∀ c, acceptable c → family (counts c))
    (bad : ¬ acceptable u)
    (opt : ∀ c, g (counts c) ≤ g (counts w)) :
    ∃ c, (∀ z, g (counts z) ≤ g (counts c)) ∧ ¬ acceptable c := by
  by_cases hw : acceptable w
  · exact ⟨u, fun z => by have p := opt z; have q := top _ (closed w hw); grind, bad⟩
  · exact ⟨w, opt, hw⟩

/- Counts of votes before and after swapping j seats in the odd family. -/
theorem conserved (t R j a : Nat) (hj : j ≤ R) :
    t * (R-j) + (a+j*t) = t * R + a := by
  have he := congrArg (fun z => t*z) (Nat.sub_add_cancel hj)
  rw [Nat.mul_add, Nat.mul_comm t j] at he
  omega

theorem bipartite (d b x y : Nat)
    (hub : 5*(x+y) ≤ 12*b) (cap : b ≤ 11*d) (hd : 1 ≤ d) :
    x + y < 18*d + 9*d := by
  omega

variable {R : Type} [CommRing R] [LE R] [LT R] [Std.IsLinearOrder R]
    [Std.LawfulOrderLT R] [OrderedRing R]

/- Rescale a seat to price one. Voter budget b obeys R ≤ t*b.
   At most L is spent by d disjoint losing groups of size t. -/
theorem concentrated (r t b d l a : R) (h : r ≤ t*b)
    (hd : 0 < d) (hm : l < d*(r-a)) : d*a < d*t*b-l := by
  have h1 := mul_le_mul_of_nonneg_left h (show 0 ≤ d by grind)
  grind

/- 64 times the numerator of the balanced comparison for 9/8. -/
theorem envelope (s t : R) :
    128*t*s ≤ (s + 8*t)*(9*s + 8*t) := by
  have h : 0 ≤ (8*t-3*s)^2 := sq_nonneg
  grind

/- Unbalanced case. Clear denominators before using the residual bound.
   New coverage q = s-d+t+z, previous A-only count m = s-d.
   The strict conclusion gives F(q,v) > q+d-z. -/
theorem replace (m q d z v : R) (hm : 0 < m)
    (hq : m ≤ q) (hd : 0 ≤ d) (hz : 0 ≤ z) (hv : 0 ≤ v)
    (fail : 9*d*m < 8*z*m+8*v*(m-d)) :
    (d-z)*(9*q+8*v) < 8*v*q := by
  have hq0 : 0 < q := by grind
  have h1 := mul_lt_mul_of_pos_right fail hq0
  have h2 := mul_nonneg hz (show 0 ≤ m by grind)
  have h3 := mul_nonneg (show 0 ≤ z*m by exact h2) (show 0 ≤ q by grind)
  have h4 := mul_nonneg hd (show 0 ≤ q-m by grind)
  have h5 := mul_nonneg hv (show 0 ≤ d*(q-m)+z*m by grind)
  by_cases h6 : 8*v*q ≤ (d-z)*(9*q+8*v)
  · have h7 := mul_le_mul_of_nonneg_left h6 (show 0 ≤ m by grind)
    grind
  grind

/- Generic Pareto step when union exhaustion is unavailable. -/
theorem pareto (x y m p M : R) (hi : x ≤ M-p)
    (ho : y ≤ 2*m-M) (large : m < p) :
    x+y < p := by
  grind

#print axioms highest
#print axioms conserved
#print axioms bipartite
#print axioms concentrated
#print axioms envelope
#print axioms replace
#print axioms pareto
end StudyBallots
