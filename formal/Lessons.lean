import Std

namespace StudyLessons

/- Finite parts of the observation construction, in integer units of log odds.
   Coarse and fine changes can be chosen by flipping prefixes. -/

theorem crossing (xs : List Int) (target gap : Int) (hg : 0 ≤ gap)
    (bound : ∀ x ∈ xs, x ≤ gap)
    (lo : 0 ≤ target) (hi : target ≤ xs.sum) :
    ∃ u v : List Int, xs = u ++ v ∧ target ≤ u.sum ∧ u.sum ≤ target + gap := by
  induction xs generalizing target with
  | nil =>
    refine ⟨[], [], rfl, ?_, ?_⟩
    all_goals simp at * <;> omega
  | cons x xs ih =>
    simp only [List.sum_cons] at hi
    by_cases small : target ≤ x
    · have hx := bound x (by simp)
      exact ⟨[x],xs,rfl,by simp; omega,by simp; omega⟩
    · obtain ⟨u,v,hu,hlo,hhi⟩ := ih (target - x)
        (fun y hy => bound y (by simp [hy])) (by omega) (by omega)
      exact ⟨x :: u,v,by simp [hu],by simp; omega,by simp; omega⟩

theorem fill (coarse fine : List Int) (target middle width gap : Int)
    (hw : 0 ≤ width) (hg : 0 ≤ gap)
    (h₁ : ∀ x ∈ coarse, x ≤ width) (h₂ : ∀ x ∈ fine, x ≤ gap)
    (hleft : width ≤ middle) (hright : middle ≤ fine.sum)
    (lo : middle ≤ target) (hi : target ≤ coarse.sum + middle) :
    ∃ a b c d : List Int,
      coarse = a ++ b ∧ fine = c ++ d ∧
      target ≤ a.sum + c.sum ∧ a.sum + c.sum ≤ target + gap := by
  obtain ⟨a,b,ha,hl,hu⟩ :=
    crossing coarse (target - middle) width hw h₁ (by omega) (by omega)
  obtain ⟨c,d,hc,hl',hu'⟩ :=
    crossing fine (target - a.sum) gap hg h₂ (by omega) (by omega)
  exact ⟨a,b,c,d,ha,hc,by omega,by omega⟩

/- Four patterns, close copies, and the resulting two distinct attainable values.
   The arguments come from #10 in the paper. -/
theorem fourPatterns (x y a b δ : Int) :
    (x + y) + (x + y + a + b + δ) - (x + y + a) - (x + y + b) = δ := by
  omega

theorem pairCopies (u v w z v' z' δ gap : Int)
    (_hd : 0 < δ) (hl : 8 * δ ≤ u + z - v - w) (hr : u + z - v - w ≤ gap)
    (hv : v - δ ≤ v' ∧ v' ≤ v + δ)
    (hz : z - δ ≤ z' ∧ z' ≤ z + δ) :
    6 * δ ≤ (u + z') - (w + v') ∧ (u + z') - (w + v') ≤ 2 * gap := by
  omega

/- For a preselected correction observation in each copy, opposite-sign
   evidence is available up to tolerance. The accumulated drift is linear
   in tolerance even if the absolute range is large. -/
theorem boundedChoice (x y M drift tol : Int) (_hm : 0 ≤ M)
    (hd : 0 ≤ drift) (ht : 0 ≤ tol)
    (hx : -M - drift ≤ x ∧ x ≤ M + drift)
    (hy : -M ≤ y ∧ y ≤ M)
    (hneg : x > 0 → y ≤ tol) (hpos : x ≤ 0 → -tol ≤ y) :
    -M - (drift + tol) ≤ x + y ∧ x + y ≤ M + (drift + tol) := by
  omega

inductive Chosen : List (Int × Int) → Int → Prop
  | base : Chosen [] 0
  | left {u v x xs} : Chosen xs x → Chosen ((u,v) :: xs) (x+u)
  | right {u v x xs} : Chosen xs x → Chosen ((u,v) :: xs) (x+v)

theorem driftBound (xs : List (Int × Int)) (M tol : Int)
    (hm : 0 ≤ M) (ht : 0 ≤ tol)
    (options : ∀ p ∈ xs,
      (-M ≤ p.1 ∧ p.1 ≤ M) ∧ (-M ≤ p.2 ∧ p.2 ≤ M) ∧ p.1 ≤ tol ∧ -tol ≤ p.2) :
    ∃ x, Chosen xs x ∧
      -M - xs.length * tol ≤ x ∧ x ≤ M + xs.length * tol := by
  induction xs with
  | nil =>
    refine ⟨0,.base,?_⟩
    simp
    omega
  | cons p xs ih =>
    obtain ⟨x,hx,bd⟩ := ih (fun q h => options q (List.mem_cons_of_mem p h))
    obtain ⟨hl,hr,hle,hge⟩ := options p (by simp)
    have hd : 0 ≤ (xs.length : Int) * tol := Int.mul_nonneg (by omega) ht
    simp only [List.length_cons, Int.natCast_add, Int.natCast_one, Int.add_mul, Int.one_mul]
    by_cases h : x > 0
    · exact ⟨_,.left hx,boundedChoice _ _ _ _ _ hm hd ht bd hl
        (fun _ => hle) (by omega)⟩
    · exact ⟨_,.right hx,boundedChoice _ _ _ _ _ hm hd ht bd hr
        (by omega) (fun _ => hge)⟩


/- For the second network we pin only two branches of every majority.
   A full ternary tree would have 3^k leaves. -/
def Leaf : Nat → Type
  | 0 => Unit
  | k+1 => Fin 3 × Leaf k

def pins : (k : Nat) → List (Leaf k)
  | 0 => [()]
  | k+1 => ((pins k).map (fun j => ((0 : Fin 3),j))) ++
           ((pins k).map (fun j => ((1 : Fin 3),j)))

def majority (x y z : Bool) := (x && y) || (y && z) || (z && x)

def tally : (k : Nat) → (Leaf k → Bool) → Bool
  | 0, f => f ()
  | k+1, f => majority (tally k (fun j => f ((0 : Fin 3),j)))
      (tally k (fun j => f ((1 : Fin 3),j)))
      (tally k (fun j => f ((2 : Fin 3),j)))

theorem pinCount (k : Nat) : (pins k).length = 2^k := by
  induction k with
  | zero => rfl
  | succ k ih =>
    change (((pins k).map (fun j => ((0 : Fin 3),j))) ++
           ((pins k).map (fun j => ((1 : Fin 3),j)))).length = _
    rw [List.length_append,List.length_map,List.length_map,ih,Nat.pow_succ]
    omega

theorem forcedRoot (k : Nat) (f : Leaf k → Bool) (b : Bool)
    (fixed : ∀ x ∈ pins k, f x = b) : tally k f = b := by
  induction k with
  | zero => exact fixed () (List.Mem.head [])
  | succ k ih =>
    have h₀ : tally k (fun j => f ((0 : Fin 3), j)) = b := by
      apply ih
      intro j hj
      apply fixed
      exact List.mem_append_left _ (List.mem_map.mpr ⟨j,hj,rfl⟩)
    have h₁ : tally k (fun j => f ((1 : Fin 3), j)) = b := by
      apply ih
      intro j hj
      apply fixed
      exact List.mem_append_right _ (List.mem_map.mpr ⟨j,hj,rfl⟩)
    simp only [tally,h₀,h₁]
    cases b <;> simp [majority]



#print axioms crossing
#print axioms fill
#print axioms fourPatterns
#print axioms pairCopies
#print axioms boundedChoice
#print axioms driftBound
#print axioms pinCount
#print axioms forcedRoot
end StudyLessons
