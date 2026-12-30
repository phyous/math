import Std

/- The furthest point below a half turn that generates a cycle.
   The sampling theorem using this arithmetic fact is in the paper. -/
namespace StudyAlias

def last (d : Nat) :=
  if d % 2 = 1 then d/2
  else if d % 4 = 0 then d/2 - 1
  else d/2 - 2

theorem geometry (d : Nat) (hd : 3 ≤ d) :
    1 ≤ last d ∧ 2 * last d < d ∧ d ≤ 6 * last d ∧
    (d = 6 * last d ↔ d = 6) := by
  unfold last
  split
  · omega
  · split <;> omega

private theorem smallGcd (j d : Nat) (hj : j % 2 = 1)
    (hd : d - (j+j) = 2 ∨ d - (j+j) = 4) : Nat.Coprime j d := by
  let g := j.gcd d
  have left : g ∣ j := Nat.gcd_dvd_left _ _
  have diff := Nat.dvd_sub (Nat.gcd_dvd_right j d) (Nat.dvd_add left left)
  have small : g ∣ 4 := by
    rcases hd with a|a
    · rw [a] at diff
      exact Nat.dvd_trans diff (by decide)
    · rw [a] at diff
      exact diff
  have up := Nat.le_of_dvd (by decide : 0 < 4) small
  have oddG : ¬ 2 ∣ g := by
    intro bad
    have := Nat.dvd_trans bad left
    omega
  apply Nat.coprime_iff_gcd_eq_one.mpr
  change g = 1
  have notThree : g ≠ 3 := by
    intro a
    rw [a] at small
    exact (by decide : ¬ 3 ∣ 4) small
  omega

theorem generates (d : Nat) (hd : 3 ≤ d) : Nat.Coprime (last d) d := by
  by_cases h : d % 2 = 1
  · let j := last d
    have eq : d - (j+j) = 1 := by simp [j,last,h]; omega
    have left := Nat.gcd_dvd_left j d
    have diff := Nat.dvd_sub (Nat.gcd_dvd_right j d) (Nat.dvd_add left left)
    rw [eq] at diff
    exact Nat.coprime_iff_gcd_eq_one.mpr (Nat.eq_one_of_dvd_one diff)
  · apply smallGcd
    · simp [last,h]; split <;> omega
    · simp [last,h]; split <;> omega

theorem maximal (j d : Nat) (hd : 3 ≤ d) (hj : 2*j < d)
    (h : Nat.Coprime j d) : j ≤ last d := by
  have cannot : ¬ (2 ∣ j ∧ 2 ∣ d) := by
    rintro ⟨hj',hd'⟩
    have z := Nat.dvd_gcd hj' hd'
    rw [Nat.coprime_iff_gcd_eq_one.mp h] at z
    exact (by decide : ¬ 2 ∣ 1) z
  unfold last
  split
  · omega
  · split <;> omega

theorem sharpBound (d n q R : Nat) (hd : 3 ≤ d) (hq : q > 0)
    (hn : n = d*q) (hr : last d * q ≤ R) :
    n ≤ 6*R ∧ (n = 6*R → d = 6) := by
  have b := (geometry d hd).2.2
  have u := Nat.mul_le_mul_right q b.1
  rw [Nat.mul_assoc] at u
  constructor
  · omega
  · intro eq
    apply b.2.mp
    apply Nat.eq_of_mul_eq_mul_right hq
    rw [Nat.mul_assoc]
    omega

open Lean.Grind

-- sin² θ + sin²(θ+ψ) = 1 - cos(2θ+ψ) cos ψ.
-- Here a,b denote sin and cos θ, and c,d denote sin and cos ψ.
theorem shifted {R : Type} [CommRing R] (a b c d : R)
    (hab : a^2+b^2 = 1) (hcd : c^2+d^2 = 1) :
    a^2 + (a*d + b*c)^2 =
      1 - ((b^2-a^2)*d - 2*a*b*c)*d := by
  grind

-- After clearing denominators in M chi² / 2 < 1/9 and M' μ²/8 ≥ 5/2.
theorem experiment :
    9 * 60000000000000 * 8 * 100 < 2 * 2500000000000000 * 96 ∧
    2 * 180000000 = 5 * 8 * 3000^2 := by decide

#print axioms shifted
#print axioms experiment

#print axioms geometry
#print axioms generates
#print axioms maximal
#print axioms sharpBound
end StudyAlias
