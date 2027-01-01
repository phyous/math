import Std

namespace StudyChords
open Lean.Grind Lean.Grind.OrderedRing
set_option maxHeartbeats 1200000

-- When a projection difference is integral, its square controls
-- each of its signed first powers. This is the discrete step in §2.
theorem projectionGap (m n : Int) :
    m-n ≤ (m-n)^2 ∧ n-m ≤ (m-n)^2 := by
  have h : ∀ k : Int, k ≤ k^2 := by
    intro k
    by_cases t : k ≤ 0
    · have v : 0 ≤ (-k)*(-k) := Int.mul_nonneg (by omega) (by omega)
      grind
    · have v : 0 ≤ k*(k-1) := Int.mul_nonneg (by omega) (by omega)
      grind
  have a := h (m-n)
  have b := h (n-m)
  grind

variable {R : Type} [CommRing R]

-- Coefficient of the extreme frequency of the insertion weight,
-- with common phase and imaginary factor removed.
theorem extremeCoefficient (a b : R) :
    a*a*b-b*b*a = a*b*(a-b) := by grind

-- For weights w and 1-w on masses separated by one.
theorem twoStateSkew (w : R) :
    (1-w)*(-w)^3+w*(1-w)^3 = w*(1-w)*(1-2*w) := by grind

-- Cubic endpoint cancellation in the Dyson expansion.
theorem endpointFactor (a b : R) :
    (a+b)^3-a^3-b^3=3*(a+b)*a*b := by grind

-- p and q are the channel moments of h λ³ and h² λ².
-- The combination removes an arbitrary common nuisance term Q.
theorem cancelMatter (p q u v M Q t L e f : R) :
    v*(-p*M*L*t+q*Q+e)-q*(-u*M*L*t+v*Q+f)
     = (q*u-p*v)*M*L*t + v*e-q*f := by grind

-- Summing with sum of squares one gives the localized kernel in §4.
theorem localKernel (x y : R) :
    2*x*y-x^2-y^2 = -(x-y)^2 := by grind

variable [LE R] [LT R] [Std.IsLinearOrder R] [Std.LawfulOrderLT R] [OrderedRing R]

-- Each factor frequency is in [0,1] after shifting by the lowest
-- mass. For a strict interior insertion only one assignment attains L.
theorem extremeAssignment (a b x y z : R)
    (ha : 0 < a) (hb : 0 < b) (hx : 0 ≤ x) (hy : 0 ≤ y) (hz : z ≤ 1)
    (peak : (a+b)*z-a*x-b*y=a+b) : x=0 ∧ y=0 ∧ z=1 := by
  have ex := mul_nonneg (show 0 ≤ a by grind) hx
  have ey := mul_nonneg (show 0 ≤ b by grind) hy
  have ez := mul_nonneg (show 0 ≤ a+b by grind) (show 0 ≤ 1-z by grind)
  by_cases i : 0 < x
  · have j := mul_pos ha i
    grind
  by_cases i : 0 < y
  · have j := mul_pos hb i
    grind
  by_cases i : 0 < 1-z
  · have j := mul_pos (show 0 < a+b by grind) i
    grind
  grind

-- If the ordered supports separate the ratios p/q and u/v by
-- an intermediate r, the normalizing determinant is strictly positive.
theorem orderedChannels (p q u v r : R)
    (hq : 0 < q) (hv : 0 < v) (hp : p < r*q) (hu : r*v < u) :
    0 < q*u-p*v := by
  have a := mul_pos hv (show 0 < r*q-p by grind)
  have b := mul_pos hq (show 0 < u-r*v by grind)
  grind

#print axioms projectionGap
#print axioms extremeCoefficient
#print axioms twoStateSkew
#print axioms endpointFactor
#print axioms cancelMatter
#print axioms localKernel
#print axioms extremeAssignment
#print axioms orderedChannels
end StudyChords
