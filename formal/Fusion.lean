import Std
namespace StudyFusion

structure Triple where
  x : Rat
  y : Rat
  z : Rat

def K (a : Triple) : Triple :=
  ⟨a.y + a.z, a.x + a.z, a.x + a.y⟩

def L (a : Triple) : Triple :=
  ⟨a.y - a.z, a.z - a.x, a.x - a.y⟩

/-- The alternating directions lie in the negative eigenspace. -/
theorem alternating (a : Triple) :
    K (L a) = ⟨-(L a).x, -(L a).y, -(L a).z⟩ := by
  simp [K,L]
  grind

theorem square_alternating (a : Triple) :
    L (L a) = ⟨-2*a.x+a.y+a.z, a.x-2*a.y+a.z, a.x+a.y-2*a.z⟩ := by
  simp [L]
  grind

def det (a b c d e f g h i : Rat) : Rat :=
  a*e*i + b*f*g + c*d*h - a*f*h - b*d*i - c*e*g

/-- Characteristic polynomial of -L. -/
theorem characteristic (t : Rat) :
    det t 1 (-1) (-1) t 1 1 (-1) t = t*(t^2+3) := by
  unfold det
  grind

/-- The factorization excluding zero amplitudes in (6). -/
theorem hollow (x y z : Rat) : det 0 z y z 0 x y x 0 = 2*x*y*z := by
  unfold det
  grind

/-- For a two-row Gram matrix with lengths a,b, normalized overlap t
    and ordered eigenvalues u,v, the determinant and the lower bound
    on v force the needed upper bound on u. -/
theorem two_row (a b t u v : Rat)
    (hu : 0 ≤ u)
    (hd : u*v = a*a*b*b*(1-t*t)) (hv : a*b*(1+t) ≤ v)
    (ha : 0 < a) (hb : 0 < b) (ht : 0 ≤ t) :
    u ≤ a*b*(1-t) := by
  have h1 := Rat.mul_nonneg hu (show 0 ≤ v-a*b*(1+t) by grind)
  have h2 : 0 < a*b*(1+t) := Rat.mul_pos (Rat.mul_pos ha hb) (by grind)
  apply Classical.byContradiction
  intro neg
  have h3 := Rat.mul_pos (show 0 < u-a*b*(1-t) by grind) h2
  grind

def sum : List Rat → Rat
  | [] => 0
  | x::xs => x + sum xs

def squares : List Rat → Rat
  | [] => 0
  | x::xs => x*x + squares xs

theorem center (xs : List Rat) (a b : Rat) :
    0 ≤ a*a*squares xs - 2*a*b*sum xs + b*b*xs.length := by
  induction xs with
  | nil => simp [squares, sum] <;> grind
  | cons x xs ih =>
    have h : 0 ≤ (a*x-b)*(a*x-b) := by
      by_cases he : b ≤ a*x
      · exact Rat.mul_nonneg (by grind) (by grind)
      · have hv := Rat.mul_nonneg (show 0 ≤ b-a*x by grind) (show 0 ≤ b-a*x by grind)
        grind
    simp only [squares, sum, List.length_cons]
    grind

/-- The dimension-dependent frame bound in Section 6, on a rational
    list representing the eigenvalues of the mean projector matrix. -/
theorem frame (xs : List Rat) : sum xs * sum xs ≤ xs.length * squares xs := by
  cases xs with
  | nil => simp [squares, sum]
  | cons x xs =>
    have h := center (x::xs) ((x::xs).length : Rat) (sum (x::xs))
    have hn : 0 < ((x::xs).length : Rat) := Rat.natCast_pos.mpr (by simp)
    apply Classical.byContradiction
    intro he
    have h2 := Rat.mul_pos hn
      (show 0 < sum (x::xs)*sum (x::xs) - (x::xs).length*squares (x::xs) by grind)
    grind

theorem tensor_change (a b : Rat) (ha : a ≤ 1) (hb : b ≤ 1) :
    2-2*a*b ≤ (2-2*a) + (2-2*b) := by
  have h := Rat.mul_nonneg (show 0 ≤ 1-a by grind) (show 0 ≤ 1-b by grind)
  grind

#print axioms alternating
#print axioms square_alternating
#print axioms characteristic
#print axioms hollow
#print axioms two_row
#print axioms center
#print axioms frame
#print axioms tensor_change
end StudyFusion
