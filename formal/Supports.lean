import Std

/-! Projection maximization with a per-contact load bound.
   Forces are scaled so that each cap is 1 and total load is k.
   Each pair is (projection, load); q separates the k largest projections. -/
namespace StudySupports

abbrev Entry := Rat × Rat
def effort : List Entry → Rat
  | [] => 0
  | (_,a)::xs => a + effort xs
def torque : List Entry → Rat
  | [] => 0
  | (p,a)::xs => p*a + torque xs
def unitTorque : List Entry → Rat
  | [] => 0
  | (p,_)::xs => p + unitTorque xs

theorem front (h : List Entry) (q : Rat)
    (ok : ∀ e ∈ h, q ≤ e.1 ∧ e.2 ≤ 1) :
    torque h ≤ unitTorque h + q*(effort h-h.length) := by
  induction h with
  | nil =>
    simp [effort,torque,unitTorque]
    grind
  | cons e l ih =>
    rcases e with ⟨p,x⟩
    have a : q ≤ p ∧ x ≤ 1 := ok (p,x) (by simp)
    have z := Rat.mul_nonneg (show 0 ≤ p-q by grind) (show 0 ≤ 1-x by grind)
    have t := ih (fun e he => ok e (by simp [he]))
    simp only [effort,torque,unitTorque,List.length_cons]
    grind

theorem back (l : List Entry) (q : Rat)
    (ok : ∀ e ∈ l, e.1 ≤ q ∧ 0 ≤ e.2) :
    torque l ≤ q*effort l := by
  induction l with
  | nil => simp [effort,torque]
  | cons e l ih =>
    rcases e with ⟨p,x⟩
    have a : p ≤ q ∧ 0 ≤ x := ok (p,x) (by simp)
    have z := Rat.mul_le_mul_of_nonneg_right a.1 a.2
    have t := ih (fun e he => ok e (by simp [he]))
    simp only [effort,torque]
    grind

theorem cap (h l : List Entry) (q : Rat)
    (a : ∀ e ∈ h, q ≤ e.1 ∧ e.2 ≤ 1)
    (b : ∀ e ∈ l, e.1 ≤ q ∧ 0 ≤ e.2)
    (total : effort h + effort l = h.length) :
    torque h + torque l ≤ unitTorque h := by
  have t := front h q a
  have s := back l q b
  have r : effort h - h.length = -effort l := by grind
  rw [r] at t
  grind

-- A cap of one half and a network of eight perfectly positioned supports.
-- The squared normalized distance formula for the extremal normal reduces to this rational identity.
-- a and b are the cosine squares of pi/8 and 3pi/8.
theorem octagon {F : Type} [Lean.Grind.CommRing F] (a b : F)
    (sum : a+b=1) (diff : 2*(a-b)^2=1) : 8*a*b=1 := by
  have sq : (a+b)^2 = 1 := by rw [sum];grind
  grind

#print axioms front
#print axioms back
#print axioms cap
#print axioms octagon
end StudySupports
