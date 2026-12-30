import Std

/-! Deletion theorem for any alphabet of maps satisfying the local
    redundancy law. Chronological sequences compose from right to left.
    The final scalar lemma verifies the implication for a rank-one
    linear perturbation, component by component. -/
namespace StudyAveraging
variable {A V : Type}

inductive Deletes : Nat → List A → List A → Prop where
  | empty (f) : Deletes f [] []
  | keep {f l z} (a : A) : Deletes f l z → Deletes f (a::l) (a::z)
  | skipIt {f l z} (a : A) : Deletes f l z → Deletes (f+1) (a::l) z

theorem extra {f} {l z : List A} (h : Deletes f l z) : Deletes (f+1) l z := by
  induction h with
  | empty => exact .empty _
  | keep a _ ih => exact .keep a ih
  | skipIt a _ ih => exact .skipIt a ih

theorem intact (l : List A) (f : Nat) : Deletes f l l := by
  induction l with
  | nil => exact .empty _
  | cons a l ih => exact .keep a ih

variable (op : A → V → V)

def run : List A → V → V
  | [] => id
  | a::l => run l ∘ op a

def robust (p t : V → V) (f : Nat) (l : List A) : Prop :=
  ∀ z, Deletes f l z → run op z ∘ p = t

def rule : Prop :=
  ∀ (a : A) (z : List A) (p : V → V), op a ∘ p ≠ p →
    run op z ∘ (op a ∘ p) = run op z ∘ p → run op z ∘ op a = run op z

-- E and R are computed by testing which intact prefixes change.
noncomputable def pieces (p : V → V) : List A → List A × List A
  | [] => ([],[])
  | a::l =>
    let tail := pieces (op a ∘ p) l
    @ite _ (op a ∘ p = p) (Classical.propDecidable _)
      (tail.1,a::tail.2) (a::tail.1,tail.2)

theorem sizes (p : V → V) (l : List A) :
    (pieces op p l).1.length + (pieces op p l).2.length = l.length := by
  induction l generalizing p with
  | nil => rfl
  | cons a l ih =>
    have h := ih (op a ∘ p)
    simp only [pieces,List.length_cons]
    split <;> simp only [List.length_cons] <;> omega

theorem first (p : V → V) (l : List A) :
    run op (pieces op p l).1 ∘ p = run op l ∘ p := by
  induction l generalizing p with
  | nil => rfl
  | cons a l ih =>
    have h := ih (op a ∘ p)
    simp only [pieces,run]
    split
    · rename_i he
      change run op (pieces op (op a ∘ p) l).1 ∘ p = run op l ∘ (op a ∘ p)
      rw [he] at h ⊢
      exact h
    · exact h

-- Every realization of the remainder with f omissions agrees as a map
-- with some realization of the original having at most f omissions.
theorem residual (hr : rule op) (p t : V → V) (l : List A) (f : Nat)
    (h : robust op p t (f+1) l) (z : List A) (hz : Deletes f (pieces op p l).2 z) :
    ∃ y, Deletes f l y ∧ run op z = run op y := by
  induction l generalizing p f z with
  | nil => exact ⟨z,hz,rfl⟩
  | cons a l ih =>
    have rest : robust op (op a ∘ p) t (f+1) l := fun y hy => h (a::y) (.keep a hy)
    simp only [pieces] at hz
    split at hz
    · rename_i he
      cases hz with
      | keep _ sub =>
        obtain ⟨y,hy,eq⟩ := ih (op a ∘ p) f rest _ sub
        exact ⟨a::y,.keep a hy,by simp only [run,eq]⟩
      | @skipIt b _ _ _ sub =>
        have fewer : robust op (op a ∘ p) t (b+1) l := by
          rw [he]
          exact fun y hy => h y (.skipIt a hy)
        obtain ⟨y,hy,eq⟩ := ih (op a ∘ p) b fewer _ sub
        exact ⟨y,.skipIt a hy,eq⟩
    · rename_i he
      obtain ⟨y,hy,eq⟩ := ih (op a ∘ p) f rest z hz
      have right := hr a y p he ((rest y (extra hy)).trans (h y (.skipIt a hy)).symm)
      exact ⟨a::y,.keep a hy,eq.trans right.symm⟩

theorem lower (hr : rule op) (t : V → V) (m : Nat)
    (base : ∀ l, run op l = t → m ≤ l.length) (f : Nat)
    (l : List A) (h : robust op id t f l) : (f+1)*m ≤ l.length := by
  induction f generalizing l with
  | zero => simpa using base l (h l (intact l 0))
  | succ f ih =>
    have h1 : run op (pieces op id l).1 = t :=
      (first op id l).trans (h l (intact l _))
    have h2 : robust op id t f (pieces op id l).2 := by
      intro z hz
      obtain ⟨y,hy,e⟩ := residual op hr id t l f h z hz
      rw [e]
      exact h y (extra hy)
    have b := base _ h1
    have c := ih _ h2
    have d := sizes op id l
    rw [Nat.succ_mul]
    omega

theorem rankOne (x d y : Rat) (hx : x ≠ 0) (same : x*d=0) : y*d=0 := by
  grind

-- A suffix of linear maps applied to a rank-one change has the form
-- change(x) times a fixed output vector. Taking the empty suffix also
-- covers the original change.
theorem linearRule {I : Type} (step : A → (I → Rat) → I → Rat)
    (change : A → (I → Rat) → Rat)
    (response : ∀ (a : A) (z : List A), ∃ d : I → Rat,
      ∀ (x : I → Rat) (i : I), run step z (step a x) i - run step z x i = change a x * d i) :
    rule step := by
  intro a z p active same
  obtain ⟨d,hd⟩ := response a z
  obtain ⟨b,hb⟩ := response a []
  have witness : ∃ v, change a (p v) ≠ 0 := by
    by_cases h : ∃ v, change a (p v) ≠ 0
    · exact h
    · exfalso
      apply active
      funext v i
      have zero : change a (p v) = 0 := by
        by_cases nz : change a (p v) = 0
        · exact nz
        · exact False.elim (h ⟨v,nz⟩)
      have q := hb (p v) i
      simp only [run,id_eq,zero] at q
      simp only [Function.comp_apply]
      grind
  obtain ⟨v,hv⟩ := witness
  funext x i
  have sameAt := congrFun (congrFun same v) i
  simp only [Function.comp_apply] at sameAt ⊢
  have q := hd (p v) i
  have r := hd x i
  have vanish := rankOne _ (d i) (change a x) hv (by grind)
  grind

#print axioms linearRule
#print axioms extra
#print axioms intact
#print axioms sizes
#print axioms first
#print axioms residual
#print axioms lower
#print axioms rankOne
end StudyAveraging
