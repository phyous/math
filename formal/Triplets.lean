import Std

namespace StudyTriplets
open Lean.Grind Lean.Grind.OrderedRing
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.IsLinearOrder R]
    [Std.LawfulOrderLT R] [OrderedRing R]

/- A finite spectrum with selected triples. Each step adds a singleton
   of weight x or a triple at weight y+d with certified floor y ≤ a.
   The two output coordinates track excess weight and excess cube sum. -/
inductive Uses (a : R) : R → R → Prop where
 | empty : Uses a 0 0
 | single {s c x : R} : Uses a s c → 0 ≤ x → Uses a (s+x) (c+x^3)
 | triple {s c y d : R} : Uses a s c → 0 ≤ y → y ≤ a → 0 ≤ d →
     Uses a (s+3*d) (c+3*((y+d)^3-y^3))

theorem nonneg {a s c : R} (h : Uses a s c) : 0 ≤ s := by
  induction h <;> grind

theorem singleCharge {w k x : R} (x0 : 0 ≤ x) (xw : x ≤ w)
    (ks : 9*w^2 ≤ k) : 9*x^3 ≤ k*x := by
  have t := mul_nonneg (show 0 ≤ w-x by grind) (show 0 ≤ w+x by grind)
  have u := mul_nonneg (show 0 ≤ k-9*x^2 by grind) x0
  grind


theorem tripleCharge {a w k d y : R} (y0 : 0 ≤ y) (ya : y ≤ a)
    (d0 : 0 ≤ d) (dw : 3*d ≤ w)
    (kt : 27*a^2+9*a*w+w^2 ≤ k) :
    9*(3*((y+d)^3-y^3)) ≤ k*(3*d) := by
  have t := mul_nonneg (show 0 ≤ a-y by grind) (show 0 ≤ a+y by grind)
  have u := mul_nonneg (show 0 ≤ w-3*d by grind) (show 0 ≤ w+3*d by grind)
  have v := mul_nonneg (show 0 ≤ a-y by grind) d0
  have f := mul_nonneg (show 0 ≤ a by grind) (show 0 ≤ w-3*d by grind)
  have g := mul_nonneg (show 0 ≤ k-27*y^2-27*y*d-9*d^2 by grind) d0
  grind

/- k can be the larger of the two right slopes, scaled by nine. -/
theorem charge {a w k s c : R} (h : Uses a s c)
    (ks : 9*w^2 ≤ k) (kt : 27*a^2+9*a*w+w^2 ≤ k)
    (bound : s ≤ w) : 9*c ≤ k*s := by
  induction h with
  | empty => grind
  | single prev x0 ih =>
    have s0 := nonneg prev
    have a1 := ih (by grind)
    have a2 := singleCharge x0 (by grind) ks
    grind
  | triple prev y0 ya d0 ih =>
    have s0 := nonneg prev
    have a1 := ih (by grind)
    have a2 := tripleCharge y0 ya d0 (by grind) kt
    grind


theorem cubeCap {a w k s c : R} (h : Uses a s c)
    (ks : 9*w^2 ≤ k) (kt : 27*a^2+9*a*w+w^2 ≤ k)
    (bound : s ≤ w) : 9*c ≤ k*w := by
  have f := charge h ks kt bound
  have sw := nonneg h
  have ww := mul_nonneg (show 0 ≤ w by grind) (show 0 ≤ w by grind)
  have t := mul_nonneg (show 0 ≤ k by grind) (show 0 ≤ w-s by grind)
  grind

theorem dominant {a w s c : R} (h : Uses a s c) (a0 : 0 ≤ a)
    (small : 3*a ≤ w) (bound : s ≤ w) : c ≤ w^3 := by
  have p := mul_nonneg (show 0 ≤ w-3*a by grind)
    (show 0 ≤ w+3*a by grind)
  have q := mul_nonneg (show 0 ≤ w-3*a by grind) (show 0 ≤ w by grind)
  have ww := mul_nonneg (show 0 ≤ w by grind) (show 0 ≤ w by grind)
  have u := cubeCap h (k:=9*w^2) (by grind) (by grind) bound
  grind

#print axioms cubeCap
#print axioms dominant

/- General budget lemma for §10. The two hypotheses on f are monotone
   increments and the chord bound on every interval, cleared of division.
   The proof uses neither the exponent three nor a known spin of the
   lowest excitation. Amounts record mass and the sum of increments. -/
inductive Groups (f : R → R) (a : R) : R → R → Prop where
 | empty : Groups f a 0 0
 | single {s c x : R} : Groups f a s c → 0 ≤ x → Groups f a (s+x) (c+f x)
 | triple {s c y d : R} : Groups f a s c → 0 ≤ y → y ≤ a → 0 ≤ d →
     Groups f a (s+3*d) (c+3*(f (y+d)-f y))

theorem weightPos {f : R → R} {a s c : R} (h : Groups f a s c) : 0 ≤ s := by
  induction h <;> grind

theorem convexBudget {f : R → R} {a s c u k : R}
    (h : Groups f a s c) (f0 : f 0 = 0)
    (inc : ∀ x y d, 0 ≤ x → x ≤ y → 0 ≤ d → f (x+d)-f x ≤ f (y+d)-f y)
    (chord : ∀ x d w, 0 ≤ x → 0 ≤ d → d ≤ w →
       w * (f (x+d)-f x) ≤ d * (f (x+w)-f x))
    (cap1 : f (3*u) ≤ k) (cap3 : 3*(f (a+u)-f a) ≤ k)
    (mass : s ≤ 3*u) : 3*u*c ≤ k*s := by
  induction h with
  | empty => grind
  | @single s c x prev x0 ih =>
    have s0 := weightPos prev
    have h1 := ih (by grind (ematch := 0))
    have h2 := chord 0 x (3*u) (by grind (ematch := 0)) x0 (by grind (ematch := 0))
    have hh : 0 + x = x := by grind (ematch := 0)
    have hv : 0 + 3*u = 3*u := by grind (ematch := 0)
    rw [hh, hv, f0] at h2
    have h3 := mul_nonneg x0 (show 0 ≤ k - f (3*u) by grind (ematch := 0))
    clear inc chord
    grind
  | @triple s c y d prev y0 ya d0 ih =>
    have s0 := weightPos prev
    have h1 := ih (by grind (ematch := 0))
    have h2 := inc _ _ _ y0 ya d0
    have h3 := chord a d u (by grind (ematch := 0)) d0 (by grind (ematch := 0))
    clear inc chord
    have h4 := mul_nonneg (show 0 ≤ u by grind)
       (show 0 ≤ (f (a+d) - f a) - (f (y+d) - f y) by grind)
    have h5 := mul_nonneg d0 (show 0 ≤ k-3*(f (a+u)-f a) by grind)
    grind

#print axioms weightPos
#print axioms convexBudget

#print axioms nonneg
#print axioms singleCharge
#print axioms tripleCharge
#print axioms charge

end StudyTriplets
