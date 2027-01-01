import Std

namespace StudySplice
open Lean.Grind Lean.Grind.OrderedRing
set_option maxHeartbeats 2000000

variable {R : Type} [CommRing R] [LE R] [LT R]
  [Std.IsLinearOrder R] [Std.LawfulOrderLT R] [OrderedRing R]

def total {X : Type} (f : X → R) : List X → R
  | [] => 0
  | i :: l => f i + total f l

structure Atom (R : Type) where
  w : R
  x : R
  q : R

-- Weighted second moment q=w*x²/(1+e+x), x=s-e.
-- At the left gap endpoint, g is clearance to the gap midpoint.
theorem far (w x e g h q : R)
    (hw : 0 ≤ w) (he : 0 ≤ e) (hg : 0 < g) (hh : 0 < h)
    (hx : g ≤ x) (hd : h ≤ g)
    (eq : (1+e+x)*q = w*x*x) :
    g * (w*x + h*w) ≤ 2*(1+e+g)*q := by
  have a := mul_nonneg (show 0 ≤ x-g by grind) (show 0 ≤ 1+e by grind)
  have b := mul_nonneg (show 0 ≤ (1+e+g)*x-g*(1+e+x) by grind)
    (show 0 ≤ x+h by grind)
  have c := mul_nonneg (show 0 ≤ x-h by grind)
    (show 0 ≤ (1+e+g)*x from mul_nonneg (by grind) (by grind))
  have d := mul_nonneg hw (show 0 ≤ 2*(1+e+g)*x*x-g*(1+e+x)*(x+h) by grind)

-- Clear the strictly positive denominator.
  apply Classical.byContradiction
  intro impossible
  have neg := mul_pos (show 0 < 1+e+x by grind)
    (show 0 < g * (w*x+h*w)-2*(1+e+g)*q by grind)
  have moved := congrArg (fun z => 2*(1+e+g)*z) eq
  grind

theorem endpoint (l : List (Atom R)) (e g h : R)
    (he : 0 ≤ e) (hg : 0 < g) (hh : 0 < h) (hd : h ≤ g)
    (law : ∀ i ∈ l, 0 ≤ i.w ∧ 0 ≤ i.q ∧
      (1+e+i.x)*i.q = i.w*i.x*i.x)
    (budget : 2*(1+e+g)*total Atom.q l <
      g * (total (fun i => i.w*i.x) l + h * total Atom.w l)) :
    ∃ i ∈ l, 0 < i.w ∧ -h < i.x ∧ i.x < g := by
  apply Classical.byContradiction
  intro bad
  have bound : g*(total (fun i => i.w*i.x) l + h*total Atom.w l) ≤
      2*(1+e+g)*total Atom.q l := by
    clear budget
    induction l with
    | nil => simp only [total]; grind
    | cons i t ih =>
      have tail := ih (by intro j hj; exact law j (List.mem_cons_of_mem _ hj))
        (by rintro ⟨j,hj,p⟩; exact bad ⟨j, List.mem_cons_of_mem _ hj, p⟩)
      obtain ⟨hw,hq,eq⟩ := law i List.mem_cons_self
      have atom : g*(i.w*i.x+h*i.w) ≤ 2*(1+e+g)*i.q := by

-- Either the atom is beyond the midpoint, or its signed contribution is nonpositive.
        by_cases a : g ≤ i.x
        · exact far i.w i.x e g h i.q hw he hg hh a hd eq
        have pos := mul_nonneg (show 0 ≤ 2*(1+e+g) by grind) hq
        by_cases b : 0 < i.w
        · have x : i.x ≤ -h := by
            apply Classical.byContradiction
            intro badx
            exact bad ⟨i, List.mem_cons_self, b, by grind, by grind⟩
          have v := mul_nonneg (mul_nonneg (show 0 ≤ g by grind) hw) (show 0 ≤ -h-i.x by grind)
          grind
        grind
      simp only [total]
      grind
  grind

#print axioms far
#print axioms endpoint
end StudySplice
