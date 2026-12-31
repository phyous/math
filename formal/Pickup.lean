import Std
namespace StudyPickup

/- Component colors in a given spanning two-forest. -/
def sep (a b : Bool) : Int := if a = b then 0 else 1

theorem twoForest (u i v : Bool) :
    sep u i + sep i v - sep u v =
      2 * (if u = v ∧ u ≠ i then 1 else 0 : Int) := by
  cases u <;> cases i <;> cases v <;> decide

/- With numerical eigenvalues eliminated, the leaf argument reduces
   exactly to this weighted estimate. -/
theorem leaves (tree weighted iso hit trace degree : Rat)
    (ht : 0 < tree) (hd : 0 < degree)
    (min : 2*tree ≤ weighted) (sum : weighted ≤ degree*iso)
    (cuts : iso ≤ hit) (identity : tree*trace=hit) :
    2 ≤ degree*trace := by
  subst hit
  have p := Rat.mul_le_mul_of_nonneg_left cuts (show 0 ≤ degree by grind)
  by_cases h : degree*trace < 2
  · have v := Rat.mul_lt_mul_of_pos_left h ht
    grind
  · grind

/- If both quadratic roots had nonpositive real parts, each would be
   in the strip controlled by their negative sum. This excludes a
   positive real part of the forward eigenvalue. -/
theorem growing (x y r l : Rat)
    (hl : 0 ≤ l) (strip : 0 ≤ r+l*x)
    (eigen : 0 < x*(r+l*x)-l*(y*y)) : 0 < x := by
  have yy : 0 ≤ y*y := by
    by_cases h : 0 ≤ y
    · exact Rat.mul_nonneg h h
    · have p := Rat.mul_nonneg (show 0 ≤ -y by grind) (show 0 ≤ -y by grind)
      grind
  have P := Rat.mul_nonneg hl yy
  by_cases h : x ≤ 0
  · have Q := Rat.mul_nonneg (show 0 ≤ -x by grind) strip
    grind
  · grind

theorem remote (n k : Int) (lo : 2 ≤ k) (hi : k ≤ n-2) :
    n-k*(n-k) ≤ 4-n := by
  have p := Int.mul_nonneg (show 0 ≤ k-2 by omega) (show 0 ≤ n-k-2 by omega)
  grind

#print axioms twoForest
#print axioms leaves
#print axioms growing
#print axioms remote
end StudyPickup
