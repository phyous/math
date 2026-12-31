import Std
namespace StudyTraffic

def speed (a b : Nat) := min 2 (if a = 0 then b else a)

def update (a b c : Nat) := a + speed b c - speed a b

theorem travels (a b c d : Nat)
    (h₁ : update a b c = 0)
    (h₂ : update b c d = 0) :
    c = 0 ∧ d = 0 ∧ (a = 0 ∨ b = 0) := by
  unfold update speed at *
  split at h₁ <;> split at h₁ <;> split at h₂ <;> omega

theorem birth (a b c : Nat) :
    (a = 0 ∧ 0 < update a b c) ↔ (a = 0 ∧ b = 0 ∧ 0 < c) := by
  unfold update speed
  by_cases ha : a = 0 <;> by_cases hb : b = 0 <;> simp [ha,hb] <;> omega

theorem death (a b c : Nat) :
    (0 < a ∧ update a b c = 0) ↔ (0 < a ∧ a ≤ 2 ∧ b = 0 ∧ c = 0) := by
  unfold update speed
  by_cases ha : a = 0 <;> by_cases hb : b = 0 <;> simp [ha,hb] <;> omega

theorem support_step (a b c : Nat)
    (h : 0 < c) :
    (b = 0 → 0 < update a b c) ∧ (b > 0 → 0 < update b c 0) := by
  unfold update speed
  by_cases ha : a = 0 <;> by_cases hb : b = 0 <;> simp [ha,hb,Nat.ne_of_gt h] <;> omega

theorem queue (g h : Nat) (hg : 0 < g) (hh : 0 < h) :
    update g h 0 = (g - 2) + min 2 h ∧
    update g 0 h = (g - 2) + min 2 h ∧
    2 - min 2 (update g h 0) ≤ 2 - min 2 h := by
  unfold update speed
  simp [Nat.ne_of_gt hg,Nat.ne_of_gt hh] <;> omega

-- x is the initial gap, a and b are accumulated speed deficits.
theorem running_max (x a b g : Int) (tel : g = x+a-b) :
    a + (2-min 2 g) = max a (2-x+b) := by omega

open Lean.Grind
variable {R : Type} [CommRing R]

def eqCurve (r c : R) :=
  let a := r^2*(1-r)^2
  16*a^2+8*a*c^2-36*a*c^3+(1+27*a)*c^4-c^5

theorem crossing (r : R) :
    eqCurve r (2*r) = 16*r^4*(2*r-1)^2*(7*r^2-12*r+4) := by
  dsimp [eqCurve]
  grind

#print axioms travels
#print axioms birth
#print axioms death
#print axioms support_step
#print axioms queue
#print axioms running_max
#print axioms crossing
end StudyTraffic
