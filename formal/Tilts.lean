import Std

namespace StudyTilts
open Lean.Grind Lean.Grind.OrderedRing
set_option maxHeartbeats 1000000

variable {R : Type} [CommRing R]

-- Integration by parts on a single horizontal-then-vertical step,
-- with A and a the successive horizontal prices, B the vertical one.
theorem step (u w v z A a B : R) :
    (u-w)*A+(v-z)*B =
    u*A-w*a + ((v-z)*B-w*(A-a)) := by grind

-- Lagrange's identity for the pointwise minimum in both lines of (6).
theorem pointwiseSquare (c r u s d : R) (unit : s*s+d*d=1) :
    (c*c+(r*u)*(r*u)) - (c*s+r*u*d)^2 =
    (c*d-r*u*s)^2 := by
  have h : (c*c+(r*u)*(r*u))*(s*s+d*d) = (c*c+(r*u)*(r*u)) := by rw [unit]; grind
  grind

variable [LE R] [LT R] [Std.IsLinearOrder R] [Std.LawfulOrderLT R] [OrderedRing R]

theorem pointwise (c r u s d price : R) (unit : s*s+d*d=1)
    (hp : 0 ≤ price) (square : price*price=c*c+(r*u)*(r*u)) :
    c*s ≤ price-u*(r*d) := by
  have h := pointwiseSquare c r u s d unit
  have hs : 0 ≤ (c*d-r*u*s)^2 := sq_nonneg
  apply Classical.byContradiction
  intro hn
  have a : 0 < c*s+r*u*d-price := by grind
  have b : 0 < c*s+r*u*d+price := by grind
  rw [←square] at h
  have id : (c*s+r*u*d-price)*(c*s+r*u*d+price) = -((c*d-r*u*s)^2) := by grind
  have z := mul_pos a b
  rw [id] at z
  grind

-- A strict estimate on one endpoint ray propagates by subadditivity
-- of the comparison functional at the chosen nonnegative combination.
theorem cone (a b l₀ l₁ m₀ m₁ value mass : R)
    (ha : 0 < a) (hb : 0 ≤ b) (h₀ : m₀ < l₀) (h₁ : m₁ ≤ l₁)
    (linear : value=a*l₀+b*l₁) (triangle : mass ≤ a*m₀+b*m₁) :
    mass < value := by
  have := mul_pos ha (show 0 < l₀-m₀ by grind)
  have := mul_nonneg hb (show 0 ≤ l₁-m₁ by grind)
  grind

-- Only the selected circuit is interpolated on each tilt interval.
theorem segment (l r v w cap : R) (hw : 0 ≤ w) (ht : w ≤ 1)
    (hl : l ≤ cap) (hr : r ≤ cap) (convex : v ≤ (1-w)*l+w*r) :
    v ≤ cap := by
  have := mul_nonneg hw (show 0 ≤ cap-r by grind)
  have := mul_nonneg (show 0 ≤ 1-w by grind) (show 0 ≤ cap-l by grind)
  grind

-- If f concave nonincreasing and nonnegative arguments then x f(x)
-- satisfies the weighted chord comparison.
theorem productChord (x y w f g v : R)
    (hx : 0 ≤ x) (xy : x ≤ y) (dec : g ≤ f)
    (hw : 0 ≤ w) (ht : w ≤ 1) (chord : (1-w)*f+w*g ≤ v) :
    (1-w)*x*f + w*y*g ≤ ((1-w)*x+w*y)*v := by
  have nw : 0 ≤ 1-w := by grind
  have loc : 0 ≤ (1-w)*x+w*y := by
    have := mul_nonneg nw hx
    have := mul_nonneg hw (show 0 ≤ y by grind)
    grind
  have := mul_nonneg loc (show 0 ≤ v-((1-w)*f+w*g) by grind)
  have := mul_nonneg (mul_nonneg hw nw)
    (mul_nonneg (show 0 ≤ y-x by grind) (show 0 ≤ f-g by grind))
  grind

-- The denominator 8 in the rectangular error budget (10).
theorem chordError (w h : R) (hh : 0 ≤ h) :
    4*w*(1-w)*h ≤ h := by
  have := mul_nonneg (show 0 ≤ (2*w-1)^2 from sq_nonneg) hh
  grind

theorem lowerChord (l r v w cost target : R) (hw : 0 ≤ w) (ht : w ≤ 1)
    (hl : target+cost < l) (hr : target+cost < r)
    (chord : (1-w)*l+w*r ≤ v+cost) : target < v := by
  by_cases h : w=0
  · subst w
    grind
  have := mul_pos (show 0 < w by grind) (show 0 < r-target-cost by grind)
  have := mul_nonneg (show 0 ≤ 1-w by grind) (show 0 ≤ l-target-cost by grind)
  grind

theorem box (a b c d left right v x y ex ey : R)
    (hx : 0 ≤ x) (tx : x ≤ 1) (hy : 0 ≤ y) (ty : y ≤ 1)
    (ha : ex+ey < a) (hb : ex+ey < b) (hc : ex+ey < c) (hd : ex+ey < d)
    (hl : (1-y)*a+y*b ≤ left+ey) (hr : (1-y)*c+y*d ≤ right+ey)
    (h : (1-x)*left+x*right ≤ v+ex) : 0 < v := by
  have l := lowerChord a b left y ey ex hy ty ha hb hl
  have r := lowerChord c d right y ey ex hy ty hc hd hr
  exact lowerChord left right v x ex 0 hx tx (by grind) (by grind) h

-- For the conditioned split in (13), (14), take a and b the
-- two components of the price vector, and u and w the scaled steps.
theorem twoSpeed (a b u w price : R) (hp : 0 ≤ price)
    (square : price*price=(a*a+b*b)*(u*u+w*w)) :
    a*u+b*w ≤ price := by
  have id : (a*u+b*w-price)*(a*u+b*w+price) = -((a*w-b*u)^2) := by
    have h : (a*u+b*w-price)*(a*u+b*w+price)
        = (a*u+b*w)^2-price*price := by grind
    rw [h, square]
    grind
  apply Classical.byContradiction
  intro h
  have h1 : 0 < a*u+b*w-price := by grind
  have h2 : 0 < a*u+b*w+price := by grind
  have p := mul_pos h1 h2
  rw [id] at p
  have : 0 ≤ (a*w-b*u)^2 := sq_nonneg
  grind

-- Clearing 4κ in the potential estimate. Here the fall off the
-- constrained maximum dominates κ times squared distance.
theorem childPotential (f peak k y delta : R) (hk : 0 ≤ k)
    (loss : f ≤ peak-k*y^2) :
    4*k*(f+y*delta) ≤ 4*k*peak+delta^2 := by
  have := mul_nonneg hk (show 0 ≤ peak-k*y^2-f by grind)
  have : 0 ≤ (2*k*y-delta)^2 := sq_nonneg
  grind

-- Weighted relative motions are normalized to unit total.
def exitSum (w : Nat → R) : Nat → R
| 0 => 0
| n+1 => exitSum w n + (w n - w (n+1))

omit [LE R] [LT R] [Std.IsLinearOrder R] [Std.LawfulOrderLT R] [OrderedRing R] in
theorem exitTotal (n : Nat) (w : Nat → R) :
    exitSum w n = w 0-w n := by
  induction n with
  | zero => rw [exitSum]; grind
  | succ n ih =>
    rw [exitSum,ih]
    grind

#print axioms twoSpeed
#print axioms childPotential
#print axioms exitTotal
#print axioms step
#print axioms pointwiseSquare
#print axioms pointwise
#print axioms cone
#print axioms segment
#print axioms productChord
#print axioms chordError
#print axioms lowerChord
#print axioms box
end StudyTilts
