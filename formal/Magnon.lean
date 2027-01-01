import Std
namespace StudyMagnon
open Lean.Grind Lean.Grind.OrderedRing
set_option maxHeartbeats 1000000

variable {R : Type} [CommRing R] [LE R] [LT R]
  [Std.IsLinearOrder R] [Std.LawfulOrderLT R] [OrderedRing R]

def total {X : Type} (f : X → R) : List X → R
  | [] => 0
  | i :: l => f i + total f l

-- B tested against u,v gives a,b; C against u,v gives c,d.
-- z ≥ 0 is a common lower bound for opposite signed overlap magnitudes.
structure Site (R : Type) where
  a : R
  b : R
  c : R
  d : R
  z : R
  w : R

theorem opposing (l : List (Site R))
    (law : ∀ i ∈ l, 0 ≤ i.a ∧ 0 ≤ i.b ∧ 0 ≤ i.c ∧ 0 ≤ i.d ∧
        0 ≤ i.z ∧ 0 ≤ i.w ∧ (i.z = 0 ∨ (i.z ≤ i.a-i.b ∧ i.z ≤ i.d-i.c))) :
    total (fun i => i.w*i.z*i.z) l ≤ total (fun i => i.w*i.a*i.d) l := by
  induction l with
  | nil => simp [total]
  | cons i l ih =>
    have tail := ih (by intro j hj; exact law j (List.mem_cons_of_mem _ hj))
    obtain ⟨ha,hb,hc,hd,hz,hw,h⟩ := law i List.mem_cons_self
    have left := mul_nonneg (show 0 ≤ i.a-i.z by grind) hd
    have right := mul_nonneg hz (show 0 ≤ i.d-i.z by grind)
    have one := mul_nonneg hw (show 0 ≤ i.a*i.d-i.z*i.z by grind)
    simp only [total]
    grind

structure Mode (R : Type) where
  w : R
  y : R

-- y = cos(nx); this proves (19) for every finite Fejer sum.
theorem doubling (l : List (Mode R)) (hw : ∀ i ∈ l, 0 ≤ i.w) :
    total Mode.w l - total (fun i => i.w*(2*i.y*i.y-1)) l ≤
      4 * (total Mode.w l - total (fun i => i.w*i.y) l) := by
  induction l with
  | nil => simp only [total]; grind
  | cons i l ih =>
    have tail := ih (by intro j hj; exact hw j (List.mem_cons_of_mem _ hj))
    have sq : 0 ≤ (i.y-1)*(i.y-1) := by
      by_cases hn : 0 ≤ i.y-1
      · exact mul_nonneg hn hn
      have hp : 0 ≤ 1-i.y := by grind
      have pos := mul_nonneg hp hp
      grind
    have wt := mul_nonneg (hw i List.mem_cons_self) sq
    simp only [total]
    grind

theorem curvature (m : Nat) (first : 2 ≤ m) (limit : 2^m ≤ 4) :
    m = 2 := by
  have pos : ∀ a : Nat, 0 < 2^a := by
    intro a
    induction a with
    | zero => simp
    | succ a ih => rw [Nat.pow_succ]; omega
  by_cases h : m = 2
  · exact h
  have : m = (m-3)+3 := by omega
  rw [this, Nat.pow_add] at limit
  have := pos (m-3)
  omega

#print axioms opposing
#print axioms doubling
#print axioms curvature
end StudyMagnon
