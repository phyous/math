import Std

namespace StudyDelay
open Lean.Grind
set_option maxHeartbeats 1800000

variable {R : Type} [CommRing R]

-- The rows (a,b,c), (d,e,f), (g,h,i) encode three symmetric
-- inverse magnifications via their (11,12,22) entries.
-- Symmetry after multiplication by [[u,v],[w,x]] on the left
-- imposes r1=r2=r3=0. The determinant has inverse t.
theorem scalarRelabeling (u v w x a b c d e f g h i t : R)
    (r1 : a*w+b*(x-u)-c*v=0)
    (r2 : d*w+e*(x-u)-f*v=0)
    (r3 : g*w+h*(x-u)-i*v=0)
    (hinv : t*(a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g))=1) :
    w=0 ∧ v=0 ∧ x=u := by
  let D := a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)
  let p := a*w+b*(x-u)-c*v
  let q := d*w+e*(x-u)-f*v
  let r := g*w+h*(x-u)-i*v
  have h1 : D*w=(e*i-f*h)*p+(c*h-b*i)*q+(b*f-c*e)*r := by
    unfold D p q r
    grind
  have h2 : D*(x-u)=(f*g-d*i)*p+(a*i-c*g)*q+(c*d-a*f)*r := by
    unfold D p q r
    grind
  have h3 : D*(-v)=(d*h-e*g)*p+(b*g-a*h)*q+(a*e-b*d)*r := by
    unfold D p q r
    grind
  have hp : p = 0 := r1
  have hq : q = 0 := r2
  have hr : r = 0 := r3
  have hd : t*D=1 := hinv
  rw [hp,hq,hr] at h1 h2 h3
  have hw : t*(D*w)=0 := by rw [h1]; grind
  have hx : t*(D*(x-u))=0 := by rw [h2]; grind
  have hv : t*(D*(-v))=0 := by rw [h3]; grind
  grind

-- Differences of twice the Fermat potential in one coordinate.
-- Subtract the potential step only once when adding both coordinates.
theorem fermatDifference (u v y a L p q c : R) :
    (u-(L*y+a))^2-(v-(L*y+a))^2
      -(L*(p-q)+(1-L)*(u^2-v^2)-2*a*(u-v)+2*c) =
    L*((u-y)^2-(v-y)^2-(p-q))-2*c := by grind

-- D1 and D2 before division by s². A and B are signal and monopole.
theorem stencil (g₁ g₂ g₃ g₄ s C A B e₁ e₂ : R)
    (d₁ : g₁-2*g₂+g₃ = s^2*C*(6*A+25*B)+e₁)
    (d₂ : g₂-2*g₃+g₄ = s^2*C*(6*A+55*B)+e₂) :
    11*g₁-27*g₂+21*g₃-5*g₄=36*s^2*C*A+11*e₁-5*e₂ := by grind

-- Removing the common luminosity when the three measured coordinates
-- have additive errors. A=reference delay, d=patched potential step.
theorem calibration (L d C A x y z u v w : R)
    (hx : x=C*L+u) (hy : y=C*(1-L)+v) (hz : z=C*d+w) :
    x+y=C+u+v ∧ (x*A-z)-(x+y)*(L*A-d)=u*A-w-(u+v)*(L*A-d) := by grind

-- Translate a compact weight through one energy band with coefficients
-- (1,-3,3,-1). The quadratic depth vanishes but its primitive contributes.
theorem depthDifference (a b c u v h : R) :
    let L := fun z : R => a+b*z+c*z^2
    L (u+v)-3*L (u+v+h)+3*L (u+v+2*h)-L (u+v+3*h)=0 := by
  dsimp
  grind

theorem projectedStep (a b c d v h : R) :
    let S := fun z : R => d-6*a*z-3*b*z^2-2*c*z^3
    S v-3*S (v+h)+3*S (v+2*h)-S (v+3*h)=12*c*h^3 := by
  dsimp
  grind

#print axioms scalarRelabeling
#print axioms fermatDifference
#print axioms stencil
#print axioms calibration
#print axioms depthDifference
#print axioms projectedStep

end StudyDelay
