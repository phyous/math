import Std

namespace StudyNoisy
open Lean.Grind Lean.Grind.OrderedRing
set_option maxHeartbeats 2000000

variable {R : Type} [CommRing R]

-- Pointwise ij entry of the projected cutoff stress in (13).
-- x,y are the two components of P(chi v), w,h of the gradient correction.
theorem stressEntry (c a d x y w h b e : R)
    (hx : x+w = c*a) (hy : y+h = c*d) :
    x*y+(b+w)*y+x*(e+h)+w*h+b*h+w*e+(c-c^2)*a*d
    = c*(a*d+b*d+a*e) := by
  have vx : x=c*a-w := by grind
  have vy : y=c*d-h := by grind
  rw [vx, vy]
  grind

-- Product rule, one derivative direction, after projecting out grad(chi p).
-- u,d,t are v, its derivative, its second derivative.
-- c,j,k are the cutoff and its derivatives. f,g are stress and its derivative.
theorem derivativeTerms (u d t c j k f g p : R) :
    (c*t+2*j*d+k*u) - 2*(j*d+k*u) + k*u - (j*f+c*g) + f*j+p*j
      = c*(t-g)+j*p := by grind

-- Deficit in the normalized bound from (20) minus the sawtooth law (21),
-- after multiplying by (1-S)(B-S), at 2 nu = R = d = 1.
theorem cycleDeficit (s b p : R) :
    b-s - (1-s)*(b-p*s) = s*(b-1+p*(1-s)) := by grind

variable [LE R] [LT R] [Std.IsLinearOrder R] [Std.LawfulOrderLT R] [OrderedRing R]

-- g,b are expected good and bad occupation times at the energy stop.
-- D is 2 nu R². No independence between windows is assumed.
theorem meanBound (g b t D s e p d : R)
    (hp : 0 ≤ p) (hD : 0 ≤ D) (ht : t=g+b)
    (he : D*b ≤ e+s*t) (hg : p*g ≤ d) :
    p*(D-s)*t ≤ p*e+D*d := by
  rw [ht] at he ⊢
  have i : 0 ≤ p*(e+s*(g+b)-D*b) := mul_nonneg hp (by grind)
  have j : 0 ≤ D*(d-p*g) := mul_nonneg hD (by grind)
  grind

-- If dissipation spent during b units of bad time is bounded by K*t,
-- at least fraction (D-K)/D is good. A grid can miss two end intervals.
theorem goodGrid (g b t D K d m : R)
    (hD : 0 ≤ D) (ht : g+b=t)
    (h : D*b ≤ K*t) (miss : g ≤ m+2*d) :
    (D-K)*t ≤ D*m+2*D*d := by
  rw [← ht] at h ⊢
  have i : 0 ≤ D*(m+2*d-g) := mul_nonneg hD (by grind)
  grind

-- Adaptive trial tree. Missing probability at a node means death.
-- No fixed horizon or Markov assumption is needed.
inductive TrialTree (A : Type)
  | live
  | branch (good : Bool) (a b : A) (left right : TrialTree A)

variable (p z : R)

def admissible : TrialTree R → Prop
  | .live => True
  | .branch active a b l r =>
     0 ≤ a ∧ 0 ≤ b ∧ a+b ≤ (if active then 1-p else 1)
       ∧ admissible l ∧ admissible r

def tilted : TrialTree R → R
  | .live => 1
  | .branch active a b l r =>
    (if active then z else 1)*(a*tilted l+b*tilted r)

-- z=1/(1-p) in the probability argument. At each live leaf the
-- weight is the product of reach probability and z^(#good starts).
theorem adaptiveSurvival (hz : 0 ≤ z) (hdisc : z*(1-p) ≤ 1)
    (t : TrialTree R) (ht : admissible p t) : tilted z t ≤ 1 := by
  induction t with
  | live => simp [tilted]
  | branch active a b l r hl hr =>
    simp only [admissible] at ht
    obtain ⟨ha,hb,hab,hL,hR⟩ := ht
    have la := hl hL
    have rb := hr hR
    have ea : 0 ≤ a*(1-tilted z l) := mul_nonneg ha (by grind)
    have eb : 0 ≤ b*(1-tilted z r) := mul_nonneg hb (by grind)
    cases active with
    | false =>
      simp [tilted] at hab ⊢
      grind
    | true =>
      simp [tilted] at hab ⊢
      have bound : 0 ≤ z*(1-p-(a*tilted z l+b*tilted z r)) :=
        mul_nonneg hz (by grind)
      grind

#print axioms stressEntry
#print axioms derivativeTerms
#print axioms cycleDeficit
#print axioms meanBound
#print axioms goodGrid
#print axioms adaptiveSurvival
end StudyNoisy
