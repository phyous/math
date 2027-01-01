import Std
namespace StudyMixing

open Lean.Grind Lean.Grind.OrderedRing

variable {R : Type} [CommRing R]
section

/- Conjugating the radial derivative by (sinh r)^(-ρ).
   c=coth r, c' = 1-c², τ=R^(-2). -/
theorem radial (g dg d2g c ρ τ : R) :
    let du := dg-ρ*c*g
    let d2u := d2g-2*ρ*c*dg+(ρ^2*c^2-ρ*(1-c^2))*g
    d2u+2*ρ*c*du+(ρ^2-τ)*g =
      d2g-(τ+ρ*(ρ-1)*(c^2-1))*g := by
  dsimp
  grind

/- Exact exponent identities in (23)-(29), multiplied by 4t.
   The normalized tilted height mean is b + (2a-1)ht. -/
theorem killedPower (y b h t a : R) :
    4*t*a*h*y - (y-b+h*t)^2 =
    4*t*(a*h*b-a*(1-a)*h^2*t) - (y-b-(2*a-1)*h*t)^2 := by
  grind

theorem reflected (y b h t : R) :
    (y+b+h*t)^2-(y-b+h*t)^2=4*b*(y+h*t) := by
  grind

theorem hitTilt (b h u a : R) :
    4*u*(a*(1-a)*h^2*u-a*h*b)-(b-h*u)^2 =
    -(b-(1-2*a)*h*u)^2 := by
  grind

/- Product of a local bin mass and its power weight in (34).
   a = η / (1+η), L = (1/2) log T, w = log bin mass. -/
theorem shellTilt (η a T S j L w : R) (h : a+a*η=η) :
    w+η*(S-j-L-a*(1-a)*T+a*j) =
      -η*L+η*S-a*T+(w+a*(1-a)*T-a*j) := by
  grind

theorem normalizedTilt (η a T S j L w : R) (h : a+a*η=η) :
    (1+η)*w+η*(S-j) =
      -η*L+η*S-a*T+(w+a*(1-a)*T-a*j) +
      η*(L+w+a*(1-a)*T-a*j) := by
  grind

end

variable [LE R] [LT R] [Std.IsLinearOrder R] [Std.LawfulOrderLT R] [OrderedRing R]

/- The two-sided estimates on the squared norm force (21).
   E = v R, U = R² after absorbing numerical constants. -/
theorem localGreen (E L U N : R) (hL : 0 < L)
    (lower : L^2*E ≤ N) (upper : N ≤ L*U) :
    L*E ≤ U := by
  by_cases h : L*E ≤ U
  · exact h
  · have hpos := mul_pos hL (show 0 < L*E-U by grind)
    grind

/- Sign of the barrier after the conjugation in §6.
   u is B exp(-2r), c = ρ(ρ-1) / sinh² r, g is the outer sinh factor. -/
theorem barrier (u c g dg : R) (hu : 0 ≤ u) (hg : 0 ≤ g)
    (hd : dg ≤ 0) (hc : c ≤ 4*u) :
    0 ≤ (4*u^2+4*u-c)*g-4*u*dg := by
  have h1 := mul_nonneg (show 0 ≤ 4*u-c by grind) hg
  have h2 := mul_nonneg (mul_nonneg hu hu) hg
  have h3 := mul_nonneg hu (show 0 ≤ -dg by grind)
  grind

#print axioms radial
#print axioms killedPower
#print axioms reflected
#print axioms hitTilt
#print axioms shellTilt
#print axioms normalizedTilt
#print axioms localGreen
#print axioms barrier

end StudyMixing
