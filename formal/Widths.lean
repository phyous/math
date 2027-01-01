import Std
namespace StudyWidths

/-- Edges in decreasing order of weight. sq is squared weight.
    dist is geometric length times the squared maximum score. -/
structure Edge where
  sq : Rat
  dist : Rat

def length : List Edge → Rat
  | [] => 0
  | e :: es => e.dist + length es

def chain (gap factor bound : Rat) : List Edge → Prop
  | [] => True
  | e :: es => 0 ≤ e.sq ∧ gap*e.sq ≤ bound ∧ e.dist ≤ factor*e.sq ∧
               chain gap factor e.sq es

theorem geometric_tail (xs : List Edge) (g f x : Rat)
    (hg : 1 ≤ g) (hf : 0 ≤ f) (hx : 0 ≤ x) (hc : chain g f x xs) :
    (g-1)*length xs ≤ f*x := by
  induction xs generalizing x with
  | nil =>
    have h := Rat.mul_nonneg hf hx
    simp only [length]
    grind
  | cons e es ih =>
    simp only [chain] at hc
    obtain ⟨hpos,hgap,he,hrest⟩ := hc
    have hi := ih e.sq hpos hrest
    have ha := Rat.mul_nonneg (show 0 ≤ g-1 by grind)
      (show 0 ≤ f*e.sq-e.dist by grind)
    have hb := Rat.mul_nonneg hf (show 0 ≤ x-g*e.sq by grind)
    simp only [length]
    grind

/-- A cycle would give d ≤ length xs by the ordinary triangle inequality. -/
theorem no_cycle (xs : List Edge) (g f x d : Rat)
    (hf : 0 ≤ f) (hg : f < g-1) (hx : 0 < x)
    (hd : x ≤ d) (hc : chain g f x xs) : length xs < d := by
  have h := geometric_tail xs g f x (by grind) hf (by grind) hc
  apply Classical.byContradiction
  intro hn
  have h1 := Rat.mul_pos (show 0 < g-1-f by grind) hx
  have h2 := Rat.mul_nonneg (show 0 ≤ g-1 by grind)
    (show 0 ≤ length xs - x by grind)
  grind

theorem separation_constants (p : Rat) (hp : 1 ≤ p) :
    (4*p)^2 < (8*p)^2-1 := by
  have h := Rat.mul_nonneg (show 0 ≤ p-1 by grind)
    (show 0 ≤ p+1 by grind)
  grind

/-- For r < s, the squared dilation on the exit section decreases.
    The energy equation cannot hold twice on the increasing branch. -/
theorem section_uniqueness (r s dr ds c e u : Rat)
    (ht : r < s) (hd : ds ≤ dr)
    (hr : 0 < 2*e*r + u) (hs : 0 < 2*e*s + u)
    (he : dr+c = 2*e*r^2+2*r*u) :
    ds+c ≠ 2*e*s^2+2*s*u := by
  have h := Rat.mul_pos (show 0 < s-r by grind)
    (show 0 < (2*e*r+u)+(2*e*s+u) by grind)
  grind

/-- Time-rescaled transversality, multiplied by r^3. -/
theorem section_transverse (r a k u d : Rat)
    (ha : 0 ≤ a) (hr : a < r) (hk : 0 < k) (hu : 0 ≤ u) :
    0 < (r-a)*r^2*k+a*d^2*u := by
  have h1 := Rat.mul_pos (show 0 < r-a by grind)
    (Rat.mul_pos (show 0 < r by grind) (show 0 < r by grind))
  have h2 := Rat.mul_pos h1 hk
  have h3 : 0 ≤ d*d := by
    by_cases hz : 0 ≤ d
    · exact Rat.mul_nonneg hz hz
    · have h := Rat.mul_nonneg (show 0 ≤ -d by grind) (show 0 ≤ -d by grind)
      grind
  have h4 := Rat.mul_nonneg (Rat.mul_nonneg ha h3) hu
  grind

/-- The oscillator virial identity at and through a binary. -/
theorem binary_virial (z2 p2 e v2 k : Rat)
    (h : p2-8*k+4*z2*(v2-2*e)=0) :
    p2-4*z2*(v2-2*e)+8*z2*v2 = 8*(k+2*e*z2) := by
  grind

/-- Complex square root map. The transpose pushes the physical
    momentum to a cotangent vector of norm scaled by twice |z|. -/
theorem root_metric (a b p q : Rat) :
    (2*a*p+2*b*q)^2+(-2*b*p+2*a*q)^2=4*(a^2+b^2)*(p^2+q^2) := by
  grind

/-- The weighted spherical momentum term in root coordinates. -/
theorem sphere_metric (a b p q : Rat) :
    a*(2*a*p+2*b*q)+b*(-2*b*p+2*a*q)=
      2*((a^2-b^2)*p+2*a*b*q) := by
  grind



#print axioms geometric_tail
#print axioms no_cycle
#print axioms separation_constants
#print axioms section_uniqueness
#print axioms section_transverse
#print axioms binary_virial
#print axioms root_metric
#print axioms sphere_metric
end StudyWidths
