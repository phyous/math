import Std
namespace StudyPartners

/-- One real component of the residual vectors from the bin registers. -/
def size : List Rat → Rat
  | [] => 0
  | _ :: ys => 1 + size ys

def total : List Rat → Rat
  | [] => 0
  | y :: ys => y + total ys

def energy : List Rat → Rat
  | [] => 0
  | y :: ys => y*y + energy ys

def fromPoint (x : Rat) : List Rat → Rat
  | [] => 0
  | y :: ys => (x-y)^2 + fromPoint x ys

def scatter : List Rat → Rat
  | [] => 0
  | y :: ys => fromPoint y ys + scatter ys

theorem from_point_formula (x : Rat) (ys : List Rat) :
    fromPoint x ys = size ys*x*x - 2*x*total ys + energy ys := by
  induction ys with
  | nil => simp only [fromPoint, size, total, energy]; grind
  | cons y ys ih =>
    simp only [fromPoint, size, total, energy]
    grind

theorem bell_deficiency (ys : List Rat) :
    scatter ys = size ys * energy ys - total ys * total ys := by
  induction ys with
  | nil => simp only [scatter, size, total, energy]; grind
  | cons y ys ih =>
    simp only [scatter, size, total, energy, from_point_formula]
    grind

/-- Three independent entries of the skew part of a 3 by 3 matrix.
    The two factors on the right each come from a single local coordinate. -/
theorem skew_factorization (a b c t x y z u v w : Rat)
    (ht : a*t=b) :
    a*(x*v-y*u) + b*(x*w-z*u) + c*(y*w-z*v) =
       (a*x-c*z)*(v+t*w) - (a*u-c*w)*(y+t*z) := by
  rw [← ht]
  grind

/-- The symmetric residual, after subtracting the rank-one phase. -/
theorem symmetric_residual (a b c d e f t : Rat)
    (ht : (a-b)*t=c-d) :
    (a-(a-b)=b) ∧ (c-(a-b)*t=d) ∧ (e=f-(-(e-f))) := by
  grind

/-- Fourth-order local bracket after factoring out the common
    position, momentum and mass scales of the two jets. -/
theorem bracket_cancellation (a b c d s : Rat) :
    (3*a+s*b)*(2*c+s*d)-(3*c+s*d)*(2*a+s*b)=s*(a*d-c*b) := by
  grind

/-- Here x,y are the two mass-weighted tidal coefficients
    and p,q are inverse signed distances on the collinear orbit. -/
theorem collinear_slope (x y p q v : Rat) :
    (x+y)*(3*v*q*y)-y*(3*v*p*x+3*v*q*y)=3*x*y*(q-p)*v := by
  grind

theorem collinear_root (x y p q v : Rat)
    (h : (x+y)*(3*v*q*y)-y*(3*v*p*x+3*v*q*y)=0)
    (hn : 3*x*y*(q-p) ≠ 0) : v = 0 := by
  rw [collinear_slope] at h
  grind

/-- The accepted noise proportion is at most twice the lower
    overlap floor. Multiplication by the acceptance probability
    avoids formalizing conditional probabilities. -/
theorem postselection (f floor noise : Rat)
    (hp : 0 ≤ floor) (hf : floor ≤ f)
    (hn : 0 ≤ noise) (hc : noise ≤ 2*floor*floor) :
    noise ≤ 2*floor*(f+noise) := by
  have ha := Rat.mul_nonneg hp (show 0 ≤ f+noise-floor by grind)
  grind



#print axioms from_point_formula
#print axioms bell_deficiency
#print axioms skew_factorization
#print axioms symmetric_residual
#print axioms bracket_cancellation
#print axioms collinear_slope
#print axioms collinear_root
#print axioms postselection
end StudyPartners
