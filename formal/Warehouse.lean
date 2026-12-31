import Std

namespace StudyWarehouse

/- The helper tracks the cost of adding two copies of each extra
support element. All quantities are rational. -/
def doubled : List Rat → Rat
  | [] => 0
  | c :: cs => 2 * c + doubled cs

theorem augmentation (cs : List Rat) (cap : Rat) (h : ∀ c ∈ cs, c ≤ cap) :
    doubled cs ≤ 2 * (cs.length : Rat) * cap := by
  induction cs with
  | nil => simp [doubled]
  | cons c cs ih =>
    have H := h c (by simp)
    have J := ih (by intro x hx; exact h x (by simp [hx]))
    simp only [doubled, List.length_cons]
    grind

theorem budget (opt base B L cap eps d : Rat) (extra : List Rat)
    (hop : 0 ≤ opt) (hcap : 0 ≤ cap) (hd : 0 ≤ d) (hL : 0 < L)
    (hy : base ≤ opt) (hb : B ≤ 2*opt) (hp : cap*L ≤ 2*B)
    (hs : (extra.length : Rat) ≤ d) (ha : ∀ c ∈ extra, c ≤ cap)
    (he : 8*d ≤ eps*L) :
    base + doubled extra ≤ (1+eps)*opt := by
  have J := augmentation extra cap ha
  have K := Rat.mul_le_mul_of_nonneg_right hs hcap
  have M := Rat.mul_le_mul_of_nonneg_right he hop
  have N := Rat.mul_le_mul_of_nonneg_left (show cap*L ≤ 4*opt by grind) hd
  have P := Rat.mul_le_mul_of_nonneg_right (show doubled extra ≤ 2*d*cap by grind)
    (show 0 ≤ L by grind)
  by_cases H : doubled extra ≤ eps*opt
  · grind
  have R := Rat.mul_lt_mul_of_pos_right (show eps*opt < doubled extra by grind) hL
  grind

theorem aisle_gap (n r D : Int) (hn : 1 ≤ n) (hr : 1 ≤ r) (hD : D = 8*(n+r)) :
    (4*r+1)*(n+r*(D+1)) < 4*r*(r+1)*D := by
  have J := Int.mul_pos (show 0 < 20*r-1 by omega) (show 0 < n+r by omega)
  subst D
  grind

#print axioms augmentation
#print axioms budget
#print axioms aisle_gap
end StudyWarehouse
