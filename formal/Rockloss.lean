import Std
namespace StudyRockloss

/- For s/(d²-s²), the numerator of the difference at v and u.
It has a fixed sign in each pole-free positive interval. -/
theorem monotonePart {R : Type} [Lean.Grind.CommRing R] (d u v : R) :
    v*(d^2-u^2)-u*(d^2-v^2)=(v-u)*(d^2+u*v) := by grind

/- Multiplying by a real modulus-scale factor keeps the target phase. -/
theorem phaseRatio {R : Type} [Lean.Grind.CommRing R] (a b c h : R) :
    (h*b)*(c*a)=(h*a)*(c*b) := by grind

/- The Markov interpolation obstruction for a linear denominator.
The divided difference of q(x)^2 / (x+t) at three distinct nodes
is q(-t)^2 divided by the product of the node offsets. -/
theorem obstruction {R : Type} [Lean.Grind.CommRing R] (a b x y z t : R) :
    (z-y)*(a*x+b)^2*(y+t)*(z+t) -
    (z-x)*(a*y+b)^2*(x+t)*(z+t) +
    (y-x)*(a*z+b)^2*(x+t)*(y+t) =
    (y-x)*(z-x)*(z-y)*(b-a*t)^2 := by grind

/- Mean-square scale is irrelevant. Check the threshold from the
rational bounds for the five- and six-link designs. -/
theorem memoryThreshold :
    (20156671676:Nat)*1000 < 100000000000000 ∧
    (104678879045:Nat)*1000 > 100000000000000 := by decide +kernel

#print axioms monotonePart
#print axioms phaseRatio
#print axioms obstruction
#print axioms memoryThreshold
end StudyRockloss
