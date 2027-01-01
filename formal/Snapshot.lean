import Std
namespace StudySnapshot

/-- Divide a return by its input y before taking the comparison.
    c and d are the bounded remainders in the two Taylor series. -/
theorem derivative_cancellation (r b c d y : Rat) :
    r*(r-2*b*y+d*y^2) - (r-b*y+c*y^2)^2 =
    y^2*(r*(d-2*c)-(b-c*y)^2) := by
  grind

/-- The inverse-displacement increment in denominator-free form.
    t is the accumulated linear derivative at the input. -/
theorem increment (r b c y s t : Rat) (h : s=r*y-b*y^2+c*y^3) :
    t*r*y-t*s = t*y^2*(b-c*y) := by
  have hh := congrArg (fun u : Rat => t*u) h
  grind

def product : List Rat → Rat
  | [] => 1
  | x::xs => x*product xs

/-- Exact finite version of telescoping the derivative ratios in (8).
    Each step has multiplier ratio (next / current)^2 times error. -/
inductive Chain : Rat → Rat → List Rat → List Rat → Prop
  | empty (x : Rat) : Chain x x [] []
  | step {x y z m e : Rat} {ms es : List Rat} :
      0 < y → m*x^2 = e*y^2 → Chain y z ms es →
      Chain x z (m::ms) (e::es)

theorem telescope {x z : Rat} {ms es : List Rat} (h : Chain x z ms es) :
    product ms * x^2 = product es * z^2 := by
  induction h with
  | empty x =>
    simp [product]
  | @step x y z m e ms es hy hstep htail ih =>
    have h1 := congrArg (fun v : Rat => v*product ms) hstep
    have h2 := congrArg (fun v : Rat => e*v) ih
    simp only [product]
    grind

/-- Angles changing by a major radius have quadratic chart error
    bounded by the minor radius under uniform pinching. -/
theorem pinched (p q : Rat) (h : q^2 ≤ p) (n : Nat) :
    (q^n)^2 ≤ p^n := by
  have sq (x : Rat) : 0 ≤ x^2 := by
    by_cases hx : 0 ≤ x
    · have hm := Rat.mul_nonneg hx hx
      grind
    · have hn : 0 ≤ -x := by grind
      have hm := Rat.mul_nonneg hn hn
      grind
  induction n with
  | zero => simp; decide
  | succ n ih =>
    have hq := sq q
    have hn := sq (q^n)
    have h1 := Rat.mul_nonneg (show 0 ≤ p-q^2 by grind) hn
    have h2 := Rat.mul_nonneg (show 0 ≤ p by grind)
      (show 0 ≤ p^n-(q^n)^2 by grind)
    simp only [Rat.pow_succ]
    grind

/-- In (22) let z = exp(-x/H), a = 1+H(1-z).
    Cross multiply 1/a - 1/(1+H) = J H a/(1+H). -/
theorem integrated_gap (H z a : Rat) (ha : a=1+H*(1-z)) :
    (1+H)*a-a^2=z*H*a := by
  have h := congrArg (fun t : Rat => t*a) ha
  grind

/-- If two orientations have reciprocal ratio at most R, reporting
    the larger observation is admissible for either orientation. -/
theorem common_report (a b r : Rat) (ha : 0 < a) (hb : 0 < b)
    (h : 1 ≤ r) (hab : a ≤ r*b) (hba : b ≤ r*a) :
    ∃ c : Rat, a ≤ c ∧ c ≤ r*a ∧ b ≤ c ∧ c ≤ r*b := by
  have x := Rat.mul_nonneg (show 0 ≤ r-1 by grind) (show 0 ≤ a by grind)
  have y := Rat.mul_nonneg (show 0 ≤ r-1 by grind) (show 0 ≤ b by grind)
  by_cases he : a ≤ b
  · exact ⟨b,by grind⟩
  · exact ⟨a,by grind⟩



#print axioms derivative_cancellation
#print axioms increment
#print axioms telescope
#print axioms pinched
#print axioms integrated_gap
#print axioms common_report
end StudySnapshot
