import Std
/-! Finite arithmetic in the cutoff argument. These are the volume
balancing and dyadic summation steps after exponentiation. The volume,
multiplier and spectral estimates themselves are analytic inputs. -/
namespace Geodesic
open Lean.Grind
-- Put z = exp(2T), q = exp(2u), a = exp(2(T-u)), b = exp(-2(T+u)).
-- The two products reduce to V/q and delta/q without any V left in the ratios.
theorem balance {R : Type} [CommRing R] (V d z q a b : R)
    (volume : d*z=V) (early : a*q=z) (late : b*q*z=1) :
    d*a*q = V ∧ V*b*q = d := by
  constructor
  · rw [← volume]; grind
  · rw [← volume]
    calc
      d*z*b*q = d*(b*q*z) := by grind
      _ = d := by rw [late]; grind

-- The b³ mass estimate times b⁻² costs b in the dyadic grouping.
def shellSum : Nat → Rat
  | 0 => 0
  | n+1 => shellSum n + (1/2:Rat)^n

theorem geometric (n : Nat) : shellSum n + 2*(1/2:Rat)^n = 2 := by
  induction n with
  | zero => decide +kernel
  | succ n h => rw [shellSum, Rat.pow_succ]; grind

theorem bounded (n : Nat) : shellSum n ≤ 2 := by
  have h := geometric n
  have hpos : (0:Rat) ≤ (1/2:Rat)^n := Rat.pow_nonneg (by decide +kernel)
  grind

#print axioms balance
#print axioms geometric
#print axioms bounded
end Geodesic
