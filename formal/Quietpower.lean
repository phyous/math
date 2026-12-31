import Std
namespace StudyQuietpower

open Lean.Grind

-- Hot and cold occupations p and q, with q(1-p) = w p(1-q)
-- and w the Boltzmann ratio exp(-2x).
theorem local_fano {R : Type} [CommRing R]
    (p q w : R) (balance : q*(1-p) = w*p*(1-q)) :
    (1-w)*(p*(1-p) + q*(1-q)) =
      (p-q)*((1+w)-(1-w)*(p-q)) := by
  grind

structure Bin where
  x : Rat
  j : Rat
  cost : Rat

def total (f : Bin → Rat) : List Bin → Rat
  | [] => 0
  | b :: l => f b + total f l

-- A supporting line is used on both signs of current, without
-- treating a signed current as a probability distribution.
theorem signed_tangent (l : List Bin) (a b : Rat)
    (bound : ∀ u ∈ l, (a+b*u.x)*u.j ≤ u.cost) :
    a*total Bin.j l + b*total (fun u => u.x*u.j) l ≤
      total Bin.cost l := by
  induction l with
  | nil => simp only [total]; grind
  | cons u l ih =>
    have h := bound u (by simp)
    have g := ih (fun w hw => bound w (by simp [hw]))
    simp only [total]
    grind

-- Threshold certificate at fixed current. The selected binary filter
-- has noise n0, current i0. The competitor has n,i before shot noise s.
theorem cutoff_dual (i i0 n n0 s c : Rat)
    (h : n0-c*i0 ≤ n-c*i) (j : i=i0) (shot : 0 ≤ s) :
    n0 ≤ n+s := by
  grind

-- Comparisons at the point where the integrated noise and current
-- first coincide. l and h are the two positive integrated losses.
theorem tail_bracket (l h p q A B : Rat)
    (balance : B*l=A*h)
    (hh : A*(2*q) ≤ A*h*(1+q))
    (hl : B*l*(1+p) ≤ B*(p^2/2))
    (hp : A*h*(1+q) ≤ A*h*(1+p))
    (ll : B*(p^2/2) ≤ B*l*(1+p)^2)
    (lh : A*h*(1+p)^2 ≤ A*(2*q)*(1+p)^2) :
    4*A*q ≤ B*p^2 ∧ B*p^2 ≤ 4*A*q*(1+p)^2 := by
  rw [balance] at hl ll
  grind

#print axioms local_fano
#print axioms signed_tangent
#print axioms cutoff_dual
#print axioms tail_bracket
end StudyQuietpower
