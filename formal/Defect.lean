import Std

namespace StudyDefect
open Lean.Grind Lean.Grind.OrderedRing
set_option maxHeartbeats 2500000

variable {R : Type} [CommRing R]

-- Polarized divergence identity, first component. Fields a and b
-- have wave vectors p and q. Formally remove the common factor i.
-- Thus eigenvalues below are also divided by i.
theorem difference (p r s q t u a b c d e f x y : R)
    (ha : p*a+r*b+s*c=0) (hb : q*d+t*e+u*f=0)
    (h1 : s*a-p*c=x*b) (h2 : p*b-r*a=x*c)
    (k1 : u*d-q*f=y*e) (k2 : q*e-t*d=y*f) :
    (p+q)*(a*d+b*e+c*f)
      - (a*((p+q)*d+(r+t)*e+(s+u)*f)
       + d*((p+q)*a+(r+t)*b+(s+u)*c)) = (y-x)*(b*f-c*e) := by
  have m : d*(p*a+r*b+s*c)=0 := by rw [ha]; grind
  have n : a*(q*d+t*e+u*f)=0 := by rw [hb]; grind
  have j : e*(s*a-p*c)=e*(x*b) := by rw [h1]
  have l : f*(p*b-r*a)=f*(x*c) := by rw [h2]
  have i : b*(q*e-t*d)=b*(y*f) := by rw [k2]
  have o : c*(u*d-q*f)=c*(y*e) := by rw [k1]
  grind

-- Opposite signed wave coefficients 1+i0 at k and P+iQ at k+q.
-- Entries checked on an unnormalized transverse pair (u,v),(r,s).
theorem conjugatePairs (u v r s P Q : R) :
    ((P*u-Q*v)*r+(P*v+Q*u)*s) + ((P*r-Q*s)*u+(P*s+Q*r)*v)
      = 2*P*(u*r+v*s) ∧
    ((P*v+Q*u)*r-(P*u-Q*v)*s) + ((P*s+Q*r)*u-(P*r-Q*s)*v)
      = 2*Q*(u*r+v*s) := by grind

-- Projection of the tensor I−nnᵀ at frequency q along a test w
-- orthogonal to q. d = n·q, e = w·n.
theorem projectedStress (q r s a b c x y z d e : R)
    (hd : a*q+b*r+c*s=d) (he : a*x+b*y+c*z=e)
    (h : q*x+r*y+s*z=0) :
    x*(q-a*d)+y*(r-b*d)+z*(s-c*d) = -d*e := by
  rw [← he, ← hd]
  grind

-- The two directions (3, ±4)/5 have weights 2 ± 25d/24
-- when creating the off-diagonal d. Work with 24 times the weights.
theorem frameChannels (d : R) :
    12*((48+25*d)-(48-25*d))=25*24*d ∧
    (48+25*d)+(48-25*d)=96 := by grind

variable [LE R] [LT R] [Std.IsLinearOrder R] [Std.LawfulOrderLT R] [OrderedRing R]

-- Each coordinate loses at most 2*4*16/25 to the two pair planes.
theorem framePositive (d : R) (lo : -1 ≤ d) (hi : d ≤ 1) :
    0 < 48+25*d ∧ 0 < 48-25*d ∧ 0 < 25*(d+7)-2*4*16 := by grind

-- If successive costs satisfy R' ≤ C√R, a cost above 4C²
-- is at least halved. The ball of radius 4C² is invariant.
theorem recurrence (c x y : R) (h : y^2 ≤ c^2*x) :
    (4*c^2 ≤ x → 2*y ≤ x) ∧ (x ≤ 4*c^2 → y ≤ 4*c^2) := by
  have a : 0 ≤ c^2 := sq_nonneg
  constructor
  · intro hx
    have b : 0 ≤ x := by grind
    have d : 0 ≤ x*(x-4*c^2) := mul_nonneg b (by grind)
    apply Classical.byContradiction
    intro hi
    have p : 0 < (2*y-x)*(2*y+x) := mul_pos (by grind) (by grind)
    grind
  · intro hx
    have d : 0 ≤ c^2*(4*c^2-x) := mul_nonneg a (by grind)
    apply Classical.byContradiction
    intro hi
    have p : 0 < (y-4*c^2)*(y+4*c^2) := mul_pos (by grind) (by grind)
    have k : 0 ≤ (c^2)^2 := sq_nonneg
    grind

#print axioms difference
#print axioms conjugatePairs
#print axioms projectedStress
#print axioms frameChannels
#print axioms framePositive
#print axioms recurrence
end StudyDefect
