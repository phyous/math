import Std

namespace StudyStarts

/- A successful query reads 0^d 1 after the interleaved target. -/
def delimiter (w : Nat → Bool) (s d : Nat) : Prop :=
  (∀ i, s ≤ i → i < s + d → w i = false) ∧ w (s+d) = true

private theorem before (w : Nat → Bool) (s t d : Nat) (h : s < t)
    (hs : delimiter w s d) (ht : delimiter w t d) : s + d < t := by
  by_cases b : s+d < t
  · exact b
  · have a := ht.1 (s+d) (by omega) (by omega)
    have c := hs.2
    rw [a] at c
    contradiction

theorem uniquePooled (w : Nat → Bool) (s t d : Nat) (hs : s ≤ d) (ht : t ≤ d)
    (ds : delimiter w (s+2*d) d) (dt : delimiter w (t+2*d) d) : s = t := by
  by_cases a : s < t
  · have r := before w _ _ _ (by omega) ds dt
    omega
  · by_cases b : t < s
    · have r := before w _ _ _ (by omega) dt ds
      omega
    · omega

/- A column ending in F produces a further G at every step. -/
def after (f g : Nat) : Nat → Nat
  | 0 => f+g
  | s+1 => after f g s + f

private theorem growth (f g s : Nat) : after f g s = f+g+s*f := by
  induction s with
  | zero => simp [after]
  | succ s ih => rw [after, ih, Nat.succ_mul]; omega

/- u positive leaves, v negative leaves, z neutral leaves.
   Return a natural-number identity valid even when u > v. -/
theorem mixedTrace (u v z s : Nat) :
    after (2*v+z) (2*u+z) s + s*u =
    after (u+v+z) (u+v+z) s + s*v := by
  rw [growth, growth]
  grind

theorem cancellation (u v z : Nat) (eq : u = v) :
    ∀ s, after (2*v+z) (2*u+z) s = after (u+v+z) (u+v+z) s := by
  intro s
  have h := mixedTrace u v z s
  rw [eq] at *
  omega

open Lean.Grind Lean.Grind.OrderedRing
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.IsLinearOrder R]
    [Std.LawfulOrderLT R] [OrderedRing R]

/- Posterior p, prior l, probability r of a pair giving all null replies.
   Bounds need no division and hold when r is zero as well. -/
theorem posterior (p l r : R) (hp : 0 ≤ p) (hl : 0 ≤ l)
    (hr : 0 ≤ r) (hr' : r ≤ 1) (bayes : p*(1-l+l*r) = l*r) (hlone : l < 1) :
    l*r ≤ p ∧ p ≤ l ∧ l*r*(1-l) ≤ p*(1-p) := by
  have a := mul_nonneg hp (mul_nonneg hl (show 0 ≤ 1-r by grind))
  have b : l*r ≤ p := by grind
  have c : p ≤ l := by
    by_cases g : p ≤ l
    · exact g
    · have d := mul_pos (show 0 < p-l by grind)
        (show 0 < 1-l+l*r by have e := mul_nonneg hl hr; grind)
      have e := mul_nonneg (mul_nonneg hl (show 0 ≤ 1-l by grind))
        (show 0 ≤ 1-r by grind)
      grind
  have f := mul_nonneg (show 0 ≤ p-l*r by grind) (show 0 ≤ 1-l by grind)
  have g := mul_nonneg hp (show 0 ≤ l-p by grind)
  grind

omit [LE R] [LT R] [Std.IsLinearOrder R] [Std.LawfulOrderLT R] [OrderedRing R] in
theorem characteristic (p x y : R) (circle : x*x+y*y = 1) :
    (1-p+p*x)*(1-p+p*x)+(p*y)*(p*y) = 1-2*p*(1-p)*(1-x) := by
  have a : p*p*(x*x+y*y) = p*p := by rw [circle]; grind
  grind

/- Pointwise contribution to the total variation bound with
   joint masses x,y, prior masses a,b, and h >= |x-y|. -/
theorem localVariation (x y a b h : R) (hb : 0 ≤ b) (hab : b ≤ a) (hy : 0 ≤ y)
    (upper : x-y ≤ h) (lower : y-x ≤ h) :
    x*b-y*a ≤ h*b+y*(a-b) ∧ y*a-x*b ≤ h*b+y*(a-b) := by
  have u := mul_nonneg (show 0 ≤ h-(x-y) by grind) hb
  have v := mul_nonneg (show 0 ≤ h-(y-x) by grind) hb
  have w := mul_nonneg hy (show 0 ≤ a-b by grind)
  grind

#print axioms uniquePooled
#print axioms mixedTrace
#print axioms cancellation
#print axioms posterior
#print axioms characteristic
#print axioms localVariation
end StudyStarts
