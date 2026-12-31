import Std
/-! Ideal Walsh columns. The rows are all sign assignments on a list
of coordinates. The Boolean mask picks which signs to multiply.
The ideal response reduces to columns of this form, up to sign and scale.
The analytic perturbation estimates in the paper are separate inputs. -/
namespace Echo
def sign (b : Bool) : Int := if b then -1 else 1
def dot : List Bool → List Bool → Int
| [], [] => 1
| a::xs, b::ys =>
    -- Both choices of the next row sign, +1 and -1
    dot xs ys + sign a * sign b * dot xs ys
| _, _ => 0

theorem orthogonal (x y : List Bool) :
    dot x y = if x = y then 2^x.length else 0 := by
  induction x generalizing y with
  | nil => cases y <;> simp [dot]
  | cons a xs ih =>
    cases y with
    | nil => simp [dot]
    | cons b ys =>
      cases a <;> cases b <;> simp [dot,sign,ih,Int.pow_succ] <;> split <;> grind

theorem ten (x y : List Bool) (h : x.length = 10) :
    dot x y = if x = y then 1024 else 0 := by
  rw [orthogonal,h]
  rfl

def relative (b : Rat) :=
  (45/100000*b+1/1000*b^2+16/1000*(2*b)^3/(1-2*b))/(39/100000)
theorem margin : relative (143/10000) < 181/10000 ∧
    (1+181/10000 : Rat)/(1-181/10000) < 1037/1000 := by decide +kernel
#print axioms orthogonal
#print axioms ten
#print axioms margin
end Echo
