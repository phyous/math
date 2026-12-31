import Std
namespace StudyCrescent

/- The squared Fourier numerator, including the removable value at zero. -/
theorem cauchyGap {R : Type} [Lean.Grind.CommRing R] (s c z : R) :
    (1+z^2)*(s^2+c^2)-(s-z*c)^2=(c+z*s)^2 := by grind

/- Reduction of the Bessel series coefficient and derivative. -/
theorem besselFactor {R : Type} [Lean.Grind.CommRing R] (j : R) :
    -2 - 2*j^2 + 5*j = -(2*j-1)*(j-2) := by grind

theorem alternatingRatio (n : Nat) :
    let j := n+17
    49*(2*j+1)*(j-1)*(2*j-1)*(j-2) <
      4*(j+1)^2*(2*j-1)*(j-2)*(2*j-3)*(j-3) := by
  dsimp
  grind

theorem farTail : 36*((1:Rat)+49/8)/343 < 3/4 := by decide +kernel

def horner (p : Int) : Nat → Nat → Int × Int
  | _, 0 => (0, 1)
  | j, n+1 =>
    let (u,d) := horner p (j+1) n
    let b := d * 4 * ((j: Int)+1)^2 * 10^24
    let i : Int := j
    let c := (-1:Int)^(j+1) * (2*i-1) * (i-2) * (2*i-3)
    (c*b + p^2*u,b)

set_option maxRecDepth 8192 in
theorem bracket :
    0 < (horner 5374480904552 3 22).1 ∧ (horner 5374480904553 3 23).1 < 0 :=
  by decide +kernel

#print axioms bracket
#print axioms cauchyGap
#print axioms besselFactor
#print axioms alternatingRatio
#print axioms farTail
end StudyCrescent
