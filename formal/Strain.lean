import Std

namespace StudyStrain
open Lean.Grind Lean.Grind.OrderedRing
set_option maxHeartbeats 2500000
variable {R : Type} [CommRing R]

-- Projection of E n off n, in units of 1/sqrt(6), with q=n_3².
theorem projected (q : R) :
    1+3*q-(1-3*q)^2=9*q*(1-q) := by grind

-- Twice moving the time derivative to a heat kernel with decay d*k.
theorem heatSquare (d k : R) :
    d^2*k^2+2*k*(-d*k)+k^2 = k^2*(1-d)^2 := by grind

-- Radial stress coefficient under law II.
theorem radial (z b : R) :
    1-4*z+5*b*z^2=(1-2*z)^2+(5*b-4)*z^2 := by grind

variable [LE R] [LT R] [Std.IsLinearOrder R] [Std.LawfulOrderLT R] [OrderedRing R]

-- Law II: d-1 at beta=1/3 and 3/8, times 9 and 3 respectively.
-- At positive z the two projected diffusivities cannot both equal one.
theorem anisotropy (z b : R) :
    let r := 3*(-4*z+3*b*z^2)+4*z*(-4+6*b*z)
    let s := (-4*z+3*b*z^2)+(-2*z+3*b*z^2)*3
    4*z^2 ≤ 137*(r^2+s^2) := by
  let r := 3*(-4*z+3*b*z^2)+4*z*(-4+6*b*z)
  let s := (-4*z+3*b*z^2)+(-2*z+3*b*z^2)*3
  have identity : 137*(r^2+s^2) = 4*z^2+(11*r+4*s)^2 := by
    dsimp [r,s]
    grind
  have pos : 0 ≤ (11*r+4*s)^2 := sq_nonneg
  change 4*z^2 ≤ 137*(r^2+s^2)
  rw [identity]
  grind

-- If small-Wi weights have ratio 16/9 and the crossing scales
-- multiplied by their weights agree, the scales have ratio 9/16.
theorem crossing (a b c d : R) (ha : 0<a) (hb : 9*b=16*a)
    (same : a*c=b*d) : 16*d=9*c := by
  have i : (9*b)*d = (16*a)*d := by rw [hb]
  have zero : a*(16*d-9*c)=0 := by grind
  by_cases pos : 0 < 16*d-9*c
  · have u := mul_pos ha pos
    grind
  by_cases neg : 0 < 9*c-16*d
  · have u := mul_pos ha neg
    grind
  grind

-- Discrete error budget for the integrated clock in (20).
theorem clock (Q H B : Nat → R) (c : R)
    (base : Q 0-c*H 0 ≤ B 0)
    (step : ∀ n, Q (n+1)-Q n-c*(H (n+1)-H n) ≤ B (n+1)-B n)
    (n : Nat) : Q n-c*H n ≤ B n := by
  induction n with
  | zero => exact base
  | succ n ih =>
    have i := step n
    grind

-- Escape under (18). E is the accumulated absolute error, H the
-- accumulated pulse weight. H diverges even after rescaling by any
-- positive floor. The response F is nonnegative, with a positive
-- floor whenever the center strain a stays below a fixed cutoff.
theorem escape (a E H F : Nat → R) (B : R)
    (debt : ∀ n, 0 ≤ E n ∧ E n ≤ B)
    (up : ∀ n, H n ≤ H (n+1))
    (unbounded : ∀ c : R, 0<c → ∀ t, ∃ n, t<c*(H n-H 0))
    (pos : ∀ n, 0 ≤ F n)
    (floor : ∀ t : R, ∃ c, 0<c ∧ ∀ n, a n ≤ t → c ≤ F n)
    (step : ∀ n, a n+E n+(H (n+1)-H n)*F n ≤ a (n+1)+E (n+1))
    (M : R) : ∃ N : Nat, ∀ k : Nat, M < a (N+k) := by
  have hit : ∃ n, M+B < a n := by
    classical
    apply Classical.byContradiction
    intro miss
    obtain ⟨c, hc, cut⟩ := floor (M+B)
    have bound (n : Nat) : a 0 + c*(H n-H 0) ≤ a n+E n := by
      induction n with
      | zero =>
        have h := (debt 0).1
        grind
      | succ n ih =>
        have cap : a n ≤ M+B := by grind
        have u : 0 ≤ (H (n+1)-H n)*(F n-c) :=
          mul_nonneg (by have := up n; grind) (by have := cut n cap; grind)
        have s := step n
        grind
    obtain ⟨n,h⟩ := unbounded c hc (M+2*B-a 0)
    have i := bound n
    have j := (debt n).2
    grind
  obtain ⟨N,hN⟩ := hit
  have later (k : Nat) : M+B < a (N+k)+E (N+k) := by
    induction k with
    | zero =>
      have h := (debt N).1
      grind
    | succ k ih =>
      have g := step (N+k)
      have j : 0 ≤ (H (N+k+1)-H (N+k))*F (N+k) :=
        mul_nonneg (by have := up (N+k); grind) (pos _)
      rw [← Nat.add_assoc]
      grind
  exact ⟨N,fun k => by have := later k; have h := (debt (N+k)).2; grind⟩

-- Geometric memory d_{i+1} = d_i/2 + e_i.  Two inequalities
-- absorb its square and show how the clamp in (23) propagates.
theorem buffer (d e u : R) (h : 2*u=d+2*e) :
    2*u^2 ≤ d^2+4*e^2 := by
  have p : 0 ≤ (d-2*e)^2 := sq_nonneg
  have i : 4*u^2+(d-2*e)^2=2*d^2+8*e^2 := by
    have z : 4*u^2=(d+2*e)^2 := by rw [← h]; grind
    rw [z]
    grind
  grind

theorem overlap (d e u c r : R) (h : 2*u=d+2*e)
    (hd : 0≤d) (he : 0≤e) (hc : 2*c*r≤1) :
    c*r*d≤u := by
  have i : 0 ≤ (1-2*c*r)*d := mul_nonneg (by grind) hd
  grind

-- P is a weight growing at most 3/2 per step. W and Z are
-- partial square sums of d and e respectively, starting at zero.
-- This proves a summability transfer without an absolute sum of e.
theorem transfer (D A P W Z : Nat → R)
    (start : W 0=0) (start' : Z 0=0)
    (hp : ∀ n, 0≤P n) (rate : ∀ n, 2*P (n+1)≤3*P n)
    (buf : ∀ n, 2*D (n+1)=D n+2*A n)
    (dw : ∀ n, W (n+1)=W n+P n*(D n)^2)
    (dz : ∀ n, Z (n+1)=Z n+P n*(A n)^2)
    (n : Nat) :
    W n + 4*P n*(D n)^2 ≤ 4*P 0*(D 0)^2 + 12*Z n := by
  induction n with
  | zero => rw [start,start']; grind
  | succ n ih =>
    have i : 0 ≤ P n*((D n)^2+4*(A n)^2-2*(D (n+1))^2) :=
      mul_nonneg (hp n) (by have := buffer _ _ _ (buf n); grind)
    have j : 0 ≤ (3*P n-2*P (n+1))*(D (n+1))^2 :=
      mul_nonneg (by have := rate n; grind) sq_nonneg
    rw [dw n,dz n]
    grind


#print axioms buffer
#print axioms overlap
#print axioms transfer
#print axioms projected
#print axioms heatSquare
#print axioms radial
#print axioms anisotropy
#print axioms crossing
#print axioms clock
#print axioms escape

end StudyStrain
