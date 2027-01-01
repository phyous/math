import Std

namespace StudyHorizon
open Lean.Grind Lean.Grind.OrderedRing
set_option maxHeartbeats 1600000

/-- A partition cell with s increment d, transverse increment u,
    angular action a, and constant proper speed r per unit s. -/
structure Cell where
  d : Rat
  u : Rat
  a : Rat
  r : Rat
  pos : 0 < d
  ang : 0 ≤ a
  clock : d*r^2 = 2*u-a

def total (f : Cell → Rat) : List Cell → Rat
| [] => 0
| c :: cs => f c + total f cs

def elapsed (c : Cell) := c.d*c.r

def defect (m : Rat) (c : Cell) := c.d*(c.r-m)^2

theorem identity (m : Rat) (cs : List Cell) :
    total (defect m) cs =
      2*total Cell.u cs - total Cell.a cs -
      2*m*total elapsed cs + m^2*total Cell.d cs := by
  induction cs with
  | nil => simp [total] <;> grind
  | cons c cs ih =>
    have hc := c.clock
    simp only [total, ih, defect, elapsed] at *
    grind

theorem nonnegative (m : Rat) (cs : List Cell) :
    0 ≤ total (defect m) cs := by
  induction cs with
  | nil => simp [total]
  | cons c cs ih =>
    have h := c.pos
    have hs : 0 ≤ (c.r-m)^2 := sq_nonneg
    have hd : 0 ≤ c.d*(c.r-m)^2 := mul_nonneg (by grind) hs
    rw [total]
    unfold defect at *
    grind

theorem constant_speed (m : Rat) (cs : List Cell) :
    total (defect m) cs = 0 ↔ ∀ c ∈ cs, c.r = m := by
  induction cs with
  | nil => simp [total]
  | cons c cs ih =>
    have hp := c.pos
    have hs : 0 ≤ (c.r-m)^2 := sq_nonneg
    have hd : 0 ≤ c.d*(c.r-m)^2 := mul_nonneg (by grind) hs
    have hn := nonnegative m cs
    rw [total]
    have ht : defect m c = 0 ↔ c.r = m := by
      unfold defect
      grind
    have hd' : 0 ≤ defect m c := hd
    simp only [List.forall_mem_cons]
    grind

theorem duration (cs : List Cell) (m : Rat)
    (mean : total elapsed cs = m * total Cell.d cs) :
    (total elapsed cs)^2 ≤
      total Cell.d cs * (2*total Cell.u cs - total Cell.a cs) := by
  have id := identity m cs
  have nn := nonnegative m cs
  have width : 0 ≤ total Cell.d cs := by
    clear id nn mean
    induction cs with
    | nil => simp [total]
    | cons c cs ih =>
      have := c.pos
      rw [total]
      grind
  have gap := mul_nonneg width nn
  have eq : total Cell.d cs * total (defect m) cs =
      total Cell.d cs * (2*total Cell.u cs - total Cell.a cs) -
      (total elapsed cs)^2 := by grind
  rw [eq] at gap
  grind

theorem optimum (cs : List Cell) (m : Rat)
    (mean : total elapsed cs = m * total Cell.d cs)
    (width : 0 < total Cell.d cs) :
    (total elapsed cs)^2 =
      total Cell.d cs * (2*total Cell.u cs - total Cell.a cs) ↔
    ∀ c ∈ cs, c.r = m := by
  rw [← constant_speed]
  have id := identity m cs
  have eq : total Cell.d cs * total (defect m) cs =
      total Cell.d cs * (2*total Cell.u cs - total Cell.a cs) -
      (total elapsed cs)^2 := by grind
  grind

theorem arbitrarily_long (u target : Rat) (hu : 0 < u) (ht : 0 < target) :
    ∃ width rate : Rat, 0 < width ∧ 0 < rate ∧ width * rate = target ∧
      width * rate^2 = 2*u := by
  refine ⟨target^2/(2*u), 2*u/target, ?_⟩
  have h : 0 < 2*u := by grind
  have ht2 : 0 < target^2 := by have := mul_pos ht ht; grind
  have hu' : 2*u ≠ 0 := by grind
  have ht' : target ≠ 0 := by grind
  have e₁ := Rat.div_mul_cancel (a := target^2) hu'
  have e₂ := Rat.div_mul_cancel (a := 2*u) ht'
  have hp : 0 < target^2/(2*u) := by
    apply Classical.byContradiction
    intro hneg
    have := mul_nonpos_of_nonpos_of_nonneg (show target^2/(2*u) ≤ 0 by grind) (show 0 ≤ 2*u by grind)
    grind
  have hr : 0 < 2*u/target := by
    apply Classical.byContradiction
    intro hneg
    have := mul_nonpos_of_nonpos_of_nonneg (show 2*u/target ≤ 0 by grind) (show 0 ≤ target by grind)
    grind
  refine ⟨hp,hr,?_,?_⟩ <;> grind

#print axioms identity
#print axioms nonnegative
#print axioms constant_speed
#print axioms duration
#print axioms optimum
#print axioms arbitrarily_long
end StudyHorizon
