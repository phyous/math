import Std
namespace StudyCrossing

/-- Four unnormalized readings, with T33 = -a-b. -/
def hidden (a b d e f : Rat) : Prop :=
    2*(d+e+f)=0 ∧ 2*(-d+e-f)=0 ∧ 2*(-d-e+f)=0 ∧
    24*(a-b)+14*d+70*e+10*f=0

theorem kernel_line (a b d e f : Rat) (h : hidden a b d e f) :
    a=b ∧ d=0 ∧ e=0 ∧ f=0 := by
  simp only [hidden] at h
  grind

/-- Any hidden tensor with a unit kernel vector vanishes. -/
theorem universal (a b d e f x y z : Rat) (h : hidden a b d e f)
    (h1 : a*x+d*y+e*z=0) (h2 : d*x+b*y+f*z=0)
    (h3 : e*x+f*y-(a+b)*z=0) (h4 : x^2+y^2+z^2=1) :
    a=0 ∧ b=0 ∧ d=0 ∧ e=0 ∧ f=0 := by
  obtain ⟨h0,hd,he,hf⟩ := kernel_line a b d e f h
  subst b d e f
  have hx : a*x=0 := by grind
  have hy : a*y=0 := by grind
  have hz : a*z=0 := by grind
  have ha : a=0 := by
    have hx2 := congrArg (fun v : Rat => v*x) hx
    have hy2 := congrArg (fun v : Rat => v*y) hy
    have hz2 := congrArg (fun v : Rat => v*z) hz
    have hs := congrArg (fun v : Rat => v*a) h4
    grind
  grind

/-- The first-order flux on a single electric/magnetic column
    for the conormal (1,0,0,-1). -/
theorem bianchi_flux (a b c d e f : Rat) :
    a^2+b^2+c^2+d^2+e^2+f^2-2*(a*e-b*d)
    = (a-e)^2+(b+d)^2+c^2+f^2 := by
  grind

/-- The extra wave flux, for a single component of the derivative tensor. -/
theorem wave_flux (t x y z : Rat) :
    t^2+x^2+y^2+z^2+2*t*z = (t+z)^2+x^2+y^2 := by
  grind

/-- Schur form of the constraint symmetrizer multiplied by c. -/
theorem cap_square (c b d r u v : Rat) :
    c^2*r^2+2*c*r*(b*u+d*v)+(c+b^2)*u^2+2*b*d*u*v+(c+d^2)*v^2
    = (c*r+b*u+d*v)^2+c*(u^2+v^2) := by
  grind

/-- Exact couplings between normal constraint component and
    tangential components in the scaled product c*S*A. -/
theorem cap_symmetry (c u v x y : Rat) :
    (-c^2*x-c*(u*x+v*y)*u = -(c+u^2)*c*x-u*v*c*y) ∧
    (-c^2*y-c*(u*x+v*y)*v = -u*v*c*x-(c+v^2)*c*y) ∧
    (-c*u*y-((c+u^2)*x+u*v*y)*v =
       -c*v*x-(u*v*x+(c+v^2)*y)*u) := by
  grind

/-- With e absences, a undropped bad and b trimmed entries, at least
    q correct reports remain. -/
theorem trim (m q r s e a b : Nat)
    (hm : q+r+2*s ≤ m) (he : e ≤ r) (ha : a ≤ s) (hb : b ≤ s) :
    q ≤ m-e-a-b := by
  omega

/-- Below threshold, after erasing up to r entries and agreeing on
    fewer than q, discrepancies can be assigned to two error budgets. -/
theorem collide (m q r s : Nat) (hq : 0 < q)
    (hm : m < q+r+2*s) :
    ∃ c a b : Nat, c < q ∧ a ≤ s ∧ b ≤ s ∧ m-r = c+a+b := by
  let c := min (q-1) (m-r)
  let a := min s (m-r-c)
  exact ⟨c,a,m-r-c-a,by unfold a c; omega⟩



#print axioms kernel_line
#print axioms universal
#print axioms bianchi_flux
#print axioms wave_flux
#print axioms cap_square
#print axioms cap_symmetry
#print axioms trim
#print axioms collide
end StudyCrossing
