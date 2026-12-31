import Std

namespace StudyLensmap

/- z is the complex phase change when flipping the next binary choice.
   A and B are the two local diffraction integrands. The tensor product
   expansion works over any commutative ring. -/
def packet {R : Type} [Lean.Grind.CommRing R] : List R → R → R → R
| [], a, b => a - b
| z :: zs, a, b => packet zs a b + z * packet zs b a

def factors {R : Type} [Lean.Grind.CommRing R] : List R → R
| [] => 1
| z :: zs => (1-z) * factors zs

theorem switchFormula {R : Type} [Lean.Grind.CommRing R] (zs : List R) (a b : R) :
    packet zs a b = (a-b) * factors zs := by
  induction zs generalizing a b with
  | nil => simp [packet, factors]; grind
  | cons z zs ih =>
    rw [packet, factors, ih, ih b a]
    grind

theorem vanishes {R : Type} [Lean.Grind.CommRing R] (zs : List R) (a b : R)
    (h : (1 : R) ∈ zs) : packet zs a b = 0 := by
  have h0 : factors zs = (0 : R) := by
    induction zs with
    | nil => simp at h
    | cons z zs ih =>
      rw [factors]
      rcases List.mem_cons.mp h with rfl | h'
      · grind
      · rw [ih h']; grind
  rw [switchFormula, h0]
  grind

/- Scalar upper bounds on derivatives for the explicit C² example. -/
def cut (a b : Rat) := 24*b^2 / (b^2-a^2)^2 + (15/2) / (b^2-a^2)
theorem margins :
    (17:Rat) * cut (1/8) (1/4) / 65536 < 1/4 ∧
    (1+4*(5/2)+2*cut 1 2) / 256 < 1/4 ∧
    (56:Rat)/32768 < 1/512 ∧
    (1:Rat)/256 + 8/32768 < 1 := by decide +kernel

/- The last differing sublevel and the first nonzero exterior
   coefficient both force the two distinct tilts to coincide.
   The identities work before cancellation in a domain. -/
theorem commonSecant {R : Type} [Lean.Grind.CommRing R] (u v a b p q : R)
    (hp : v - u = p * (b - a)) (hq : v - u = q * (b - a)) :
    (p-q)*(b-a) = 0 := by grind

theorem exterior {R : Type} [Lean.Grind.CommRing R] (n c d p q : R)
    (hp : d = n*p*c) (hq : d = n*q*c) : n*c*(p-q) = 0 := by grind

/- The j-th quadratic has the same trace as the starting one and
   a flat direction, so both children inherit the parent gradient. -/
theorem flatDirection {R : Type} [Lean.Grind.CommRing R] (x y b : R)
    (h : x^2+y^2 = 1) :
    2*b*(1-x^2) + 2*b*(1-y^2) = 2*b ∧
    2*b*(1-x^2)*x - 2*b*x*y*y = 0 ∧
    2*b*(1-y^2)*y - 2*b*x*y*x = 0 := by grind

theorem transitionBounds :
    (20:Rat)/256+64/256^2 < 1/8 ∧
    (2048:Rat)/16384 = 1/8 := by decide +kernel

#print axioms commonSecant
#print axioms exterior
#print axioms flatDirection
#print axioms transitionBounds
#print axioms switchFormula
#print axioms vanishes
#print axioms margins
end StudyLensmap
