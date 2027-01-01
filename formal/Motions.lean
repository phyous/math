import Std
namespace StudyMotions

/-- Dimension-step bounds using a single mesh scale δ. -/
structure Budget where
  err : Rat
  value : Rat

def propagate (M r : Rat) (x : Budget) : Budget :=
  ⟨x.err + 6*r, x.value + 2*M*(x.err + 3*r) + 2*r⟩

def start (r : Rat) : Budget := ⟨r,0⟩

def afterSteps (M r : Rat) : Nat → Budget
  | 0 => start r
  | j+1 => propagate M r (afterSteps M r j)

theorem dimension_budget (M r : Rat) (j : Nat) :
    (afterSteps M r j).err = (1+6*(j:Rat))*r ∧
    (afterSteps M r j).value = (2*M*(3*(j:Rat)^2+(j:Rat))+2*(j:Rat))*r := by
  induction j with
  | zero => simp [afterSteps,start]; grind
  | succ j ih =>
    simp only [afterSteps,propagate,ih.1,ih.2,Rat.natCast_add]
    grind

/-- The local residual must retain the exact additive value, not
    only its spatial derivative. -/
theorem add_back (h v₁ v₂ x₁ x₂ c₁ c₂ k : Rat)
    (res : k = h - (v₁*(x₂-c₂)-v₂*(x₁-c₁))) :
    k + (v₁*(x₂-c₂)-v₂*(x₁-c₁)) = h := by
  grind

/-- One new cell. h is the old value and k the residual at a boundary maximizer of |k|,
    H is the chosen extension at an arbitrary point. -/
theorem cell (M r h k h₁ H a b e l : Rat)
    (hm : 0 ≤ M) (hr : 0 < r)
    (hh : -l ≤ h ∧ h ≤ l)
    (ha : -(M*(e+2*r)) ≤ a ∧ a ≤ M*(e+2*r))
    (hb : -(M*(e+3*r)) ≤ b ∧ b ≤ M*(e+3*r))
    (hk : k = h - a)
    (bound : (-k-r ≤ H ∧ H ≤ k+r) ∨ (k-r ≤ H ∧ H ≤ -k+r))
    (hout : -(r) ≤ h₁-(H+b) ∧ h₁-(H+b) ≤ r) :
    -(propagate M r ⟨e,l⟩).value ≤ h₁ ∧ h₁ ≤ (propagate M r ⟨e,l⟩).value := by
  have hmr := Rat.mul_nonneg hm (show 0 ≤ r by grind)
  simp only [propagate]
  grind

/-- At a loop with radii x and y and N turns in the second plane,
    compatibility of the velocity form with a zero primitive. -/
theorem loop_form (a b c d x y dx dy n : Rat)
    (u : a^2+b^2=1) (v : c^2+d^2=1)
    (zero : x*dx+n*y*dy=0) :
    (dx*a)*(x*a)-(dx*b)*(-x*b) +
    (dy*c)*(n*y*c)-(dy*d)*(-n*y*d) = 0 := by
  have h : (x*dx)*(a^2+b^2)+(n*y*dy)*(c^2+d^2)=0 := by rw [u,v]; grind
  grind



#print axioms dimension_budget
#print axioms add_back
#print axioms cell
#print axioms loop_form
end StudyMotions
