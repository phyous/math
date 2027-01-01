import Std

namespace StudyGreen
open Lean.Grind Lean.Grind.OrderedRing

variable {R : Type} [CommRing R] [LE R] [LT R] [Std.IsLinearOrder R]
  [Std.LawfulOrderLT R] [OrderedRing R]

/- Algebraic part of the completed Bochner identity (3).
   t2 is the corrected Hessian norm, j = <∇b, ∇z>.
   k denotes the squared curvature parameter. -/
omit [LE R] [LT R] [Std.IsLinearOrder R] [Std.LawfulOrderLT R] [OrderedRing R] in
theorem bochner (c m B dB k z t2 j Q : R) :
    let e := 1-z
    let lap := m*c*z-B*e
    let hess := t2+2*c*z*lap-c*j-m*c*c*z*z
    hess + (m*c+B)*j + (m*(k-c*c)*z-dB*e)*z + Q-m*k*z =
      t2 + Q + (m*c+B-c)*j - (m*k+2*c*B+dB)*z*e := by
  dsimp
  grind

/- At a putative high-gradient maximum the trace term has
   strictly positive square, even for zero curvature parameter. -/
theorem traceObstruction (e z P B t n Q : R)
    (he : e < 0) (hz : 0 < z) (hp : 0 ≤ P) (hb : 0 < B)
    (ht : (B*e)^2 ≤ n*t) (hn : 0 < n) (hq : 0 ≤ Q) :
    0 < t + Q - P*z*e := by
  have neg := mul_pos hb (show 0 < -e by grind)
  have h2 := mul_pos neg neg
  have ht' : 0 < t := by
    by_cases h : t ≤ 0
    · have := mul_nonneg (show 0 ≤ n by grind) (show 0 ≤ -t by grind)
      grind
    · grind
  have := mul_nonneg (mul_nonneg hp (show 0 ≤ z by grind)) (show 0 ≤ -e by grind)
  grind

/- Numerators for the two differentiated ratios in (4) and (7). -/
theorem tailChange (f g df dg B w d : R)
    (h : df = -B*f-w*d) (hg : dg = -B*g)
    (hw : 0 ≤ w) (hd : 0 ≤ d) (h0 : 0 ≤ g) :
    df*g-f*dg = -(w*d*g) ∧ df*g-f*dg ≤ 0 := by
  have := mul_nonneg (mul_nonneg hw hd) h0
  grind

theorem excessChange (e g de dg B loss : R)
    (h : de = loss-B*e) (hg : dg = -B*g)
    (hd : 0 ≤ loss) (h0 : 0 ≤ g) :
    de*g-e*dg = loss*g ∧ 0 ≤ de*g-e*dg := by
  have := mul_nonneg hd h0
  grind

/- After layer integration A = F*/H + λV*. -/
theorem fromOneReading (v m a c d : R)
    (h : (1-d)*a-c ≤ v) (model : a=m+c) :
    m-v ≤ d*(m+c) := by
  rw [model] at h
  grind

/- Transfer from the two terms of (12) to the full singular weight. -/
theorem absorb (i x y j a b c d : R)
    (ha : 0 ≤ a) (h : i ≤ a*(x+y)+b*j)
    (h' : x+y ≤ c*i+d*j) :
    (1-a*c)*i ≤ (a*d+b)*j := by
  have := mul_nonneg ha (show 0 ≤ c*i+d*j-(x+y) by grind)
  grind

/- Apply the product rule to exp(-∫ B)e with D=B. Here j=<∇e,∇b>. -/
omit [LE R] [LT R] [Std.IsLinearOrder R] [Std.LawfulOrderLT R] [OrderedRing R] in
theorem cancelDrift (e z j B dB P L gap : R) :
    (2*B*j+2*P*z*e-2*gap) - 2*B*j + ((B*B-dB)*z-B*L)*e =
    (2*P*z+(B*B-dB)*z-B*L)*e-2*gap := by grind

#print axioms bochner
#print axioms traceObstruction
#print axioms tailChange
#print axioms excessChange
#print axioms fromOneReading
#print axioms absorb
#print axioms cancelDrift

end StudyGreen
