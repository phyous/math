import Std

/-! Algebraic cores of the order formula and the unrestricted bound.
A record (g,h) is a gap and its conditional erasure probability.
Functions walk over one period, accumulating ∑g·L and ∑Z.
No analytic limits, radio model assumptions, or global optimization
claim are imported into the formal statements. -/
namespace StudyUpdates
open Lean.Grind

def walk (w : List (Rat × Rat)) (l : Rat) : Rat :=
  match w with
  | [] => l
  | (g,h) :: tail => walk tail (g + h*l)

def price (w : List (Rat × Rat)) (l : Rat) : Rat :=
  match w with
  | [] => 0
  | (g,h) :: tail => g*l + price tail (g + h*l)

def mass (w : List (Rat × Rat)) (z : Rat) : Rat :=
  match w with
  | [] => 0
  | (_,h) :: tail => z + mass tail (1+h*z)

def offset (w : List (Rat × Rat)) (c d : Rat) : Rat :=
  match w with
  | [] => 0
  | (g,_) :: tail => d*(g+c) + offset tail c d

-- The cyclic identity is the case walk w l = l.
theorem decompose (w : List (Rat × Rat)) (c d l z : Rat)
    (rel : ∀ u ∈ w, u.1 = c+d*(1-u.2)) (start : l = d+c*z) :
    price w l = offset w c d + c^2*mass w z + d*(l - walk w l) := by
  induction w generalizing l z with
  | nil =>
    simp only [price,offset,mass,walk]
    grind
  | cons u w ih =>
    rcases u with ⟨g,h⟩
    have gh : g = c+d*(1-h) := rel (g,h) (by simp)
    have nxt : g+h*l = d+c*(1+h*z) := by grind
    have step := ih (g+h*l) (1+h*z) (fun u hu => rel u (by simp [hu])) nxt
    simp only [price,offset,mass,walk]
    rw [step]
    grind

theorem centering (c x g h : Rat) :
  g*(c+x) = 2*c*g - c^2*(1-h) + (g-c*(1-h))*x +
    c*(x-(g-c*(1-h)+h*x)) := by grind

theorem residual (h x u : Rat) :
  2*(1+h)*u*x + 2*u^2 + (1+h)*(x^2-(u+h*x)^2)
  = (1-h)*(x+(u+h*x))^2 := by grind

theorem localBound (h x u : Rat) (hh : h ≤ 1) :
  0 ≤ 2*(1+h)*u*x + 2*u^2 + (1+h)*(x^2-(u+h*x)^2) := by
  rw [residual]
  have sq : 0 ≤ (x + (u + h*x))^2 := by
    let z := x + (u + h*x)
    by_cases hz : 0 ≤ z
    · have hz2 := Rat.mul_nonneg hz hz
      grind
    · have hn : 0 ≤ -z := by grind
      have hz2 := Rat.mul_nonneg hn hn
      grind
  exact Rat.mul_nonneg (by grind) sq

theorem degeneracy : 3*(1-(5:Rat)/8)=2*(1-(7:Rat)/16) := by decide +kernel

-- Cleared two-attempt period moment and age for the alternating 1,2 schedule.
theorem alternating (x y : Rat)
    (h1 : 10*y = 10 + x) (h2 : 50*x = 100 + 41*y) :
    153*(x + 2*y + 2) = 6*196 := by grind

#print axioms decompose
#print axioms centering
#print axioms residual
#print axioms localBound
#print axioms degeneracy
#print axioms alternating
end StudyUpdates
