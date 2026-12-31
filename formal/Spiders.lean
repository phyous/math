import Std
namespace StudySpiders

-- t = rW + s slots. The first slot has radius r, then t-1 slots
-- decrease by one in radius after every W copies.
def capacity (W r s : Int) := W*r^2 + s*(2*r+1)
def count (W r s u : Int) := r*W+s-u*W

theorem mass (W r s : Int) :
    (r+1)*(r*W+s)-capacity W r s = r*(W-s) := by
  unfold capacity
  grind

theorem margin (W r s u : Int) (hw : 1 ≤ W) (hs : 1 ≤ s)
    (hsu : s ≤ W) (hu : 1 ≤ u) (hr : 2*u ≤ r) :
    W < count W r s u ∧ capacity W r s - count W r s u*(r+2*u) ≤ W := by
  have aa := Int.mul_nonneg (show 0 ≤ r-u-1 by omega) (show 0 ≤ W by omega)
  have bb := Int.mul_nonneg (show 0 ≤ u-1 by omega) (show 0 ≤ W by omega)
  have cc := Int.mul_nonneg (show 0 ≤ u*W-s by grind) (show 0 ≤ r-2*u by omega)
  unfold capacity count
  constructor <;> grind

theorem slack (W r s u : Int) :
    2 + (r+2*u)*(r*W+s+count W r s u-1) - 2*capacity W r s =
    W*(u-1)*(3*r-2*u) + (W-1)*(r+2*u-2) + 2*(W-s)*(r-2*u+1) := by
  unfold capacity count
  grind

-- k positive tails, h of which need at least 2u places. An actual
-- shortage of supplementary single slots is k+h >= t+count-1.
theorem packing (W r s u k h : Int)
    (hw : 1 ≤ W) (hs : 1 ≤ s) (hsu : s ≤ W) (hu : 1 ≤ u) (hr : 2*u ≤ r)
    (hk : h ≤ k)
    (size : 1+(r+1)*k+(2*u-1)*h ≤ capacity W r s)
    (short : r*W+s+count W r s u-1 ≤ k+h) :
    W=1 ∧ u=1 ∧ k=r ∧ h=r := by
  have p := slack W r s u
  have x := Int.mul_nonneg (show 0 ≤ r-2*u+2 by omega) (show 0 ≤ k-h by omega)
  have y := Int.mul_nonneg (show 0 ≤ r+2*u by omega)
     (show 0 ≤ k+h-(r*W+s+count W r s u-1) by omega)
  have z := Int.mul_nonneg (show 0 ≤ 2*(W-s) by omega) (show 0 ≤ r-2*u+1 by omega)
  have e := Int.mul_nonneg (show 0 ≤ W-1 by omega) (show 0 ≤ r+2*u-3 by omega)
  have f := Int.mul_nonneg (show 0 ≤ W-1 by omega) (show 0 ≤ u-1 by omega)
  have g := Int.mul_nonneg (show 0 ≤ W*(u-1) by grind) (show 0 ≤ 3*r-2*u-1 by omega)
  have ww : W=1 := by grind
  have uu : u=1 := by grind
  have ss : s=1 := by omega
  have eq : k=h := by
    have := Int.mul_nonneg (show 0 ≤ r-2*u+1 by omega) (show 0 ≤ k-h by omega)
    grind
  have ke : k+h = r*W+s+count W r s u-1 := by
    have := Int.mul_nonneg (show 0 ≤ r+2*u-1 by omega)
      (show 0 ≤ k+h-(r*W+s+count W r s u-1) by omega)
    grind
  unfold count at ke
  grind

#print axioms mass
#print axioms margin
#print axioms slack
#print axioms packing
end StudySpiders
