import Std
namespace StudyLotterygap

theorem capacity (x y price : Rat) (hp : 0 ≤ price) (hs : x+y ≤ 1) :
    price*x + price*y ≤ price := by
  have h := Rat.mul_nonneg hp (show 0 ≤ 1-x-y by grind)
  grind

/-- Twice the one-buyer payment under a bundle discount, in the two
    equivalent forms from the area calculation and the scan. -/
theorem discount (a b c : Rat) :
    2*a*(1-a)*(c-a)+2*b*(1-b)*(c-b)
      +c*(2*(1-c+b)*(1-c+a)-(a+b-c)*(a+b-c)) =
    2*c-4*c*c+c*c*c
      +4*c*a-(2+3*c)*a*a+2*a*a*a
      +4*c*b-(2+3*c)*b*b+2*b*b*b := by
  grind

theorem edge (a b p q u v : Rat)
    (hp : 27*p = 8*a + 12*u + 6*v + b)
    (hq : 27*q = a + 6*u + 12*v + 8*b) :
    6*u = 18*p - 9*q - 5*a + 2*b := by
  grind

/-- V is the vertex sum, E the sum of edge coefficients, S the sum of
    the six sampled edge values, g the centroid value and b its coefficient. -/
theorem center (V E S g b : Rat)
    (he : 2*E = 3*S-2*V) (hg : 27*g = V+3*E+6*b) :
    12*b = 54*g+4*V-9*S := by
  grind

structure Entry where
  f : Rat
  g : Rat

def better (x y : Rat) : Rat := if x ≥ y then x else y

def scan : List Entry → Rat → Rat → Rat
  | [], _, best => best
  | x::xs, run, best =>
    let r := better run x.f
    scan xs r (better best (r+x.g))

def allPairs : List Entry → Rat → Prop
  | [], _ => True
  | x::xs, u => (∀ y ∈ x::xs, x.f+y.g ≤ u) ∧ allPairs xs u

theorem scan_exact (l : List Entry) (run best u : Rat) :
    scan l run best ≤ u ↔
      best ≤ u ∧ (∀ y ∈ l, run+y.g ≤ u) ∧ allPairs l u := by
  induction l generalizing run best with
  | nil => simp [scan,allPairs]
  | cons x xs ih =>
    simp only [scan,ih,allPairs,List.forall_mem_cons]
    unfold better
    split <;> grind

theorem numeric_gap :
    (279416584397 : Rat) / 318504960000 + (6976 : Rat) / 100000000
      < (87734522167395187149 : Rat) / 100000000000000000000 := by
  decide +kernel

#print axioms capacity
#print axioms discount
#print axioms edge
#print axioms center
#print axioms scan_exact
#print axioms numeric_gap
end StudyLotterygap
