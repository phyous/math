import Std

namespace StudyWorkload

/- Untouched matches are indexed by their row. The left and right lists
   contain those usable at the two ends of a three-edge augmentation.
   B v y means that row v can take the slot currently occupied by y. -/
def paths (B : Nat → Nat → Bool) (xs ys : List Nat) : List (Nat × Nat) :=
  xs.flatMap fun v => (ys.filter (B v)).map fun y => (v,y)

def legal (B : Nat → Nat → Bool) (xs ys : List Nat) : List (Nat × Nat) :=
  (paths B xs ys).filter fun p => p.1 != p.2

theorem membership (B : Nat → Nat → Bool) (xs ys : List Nat) (v y : Nat) :
    (v,y) ∈ legal B xs ys ↔ v ∈ xs ∧ y ∈ ys ∧ B v y = true ∧ v ≠ y := by
  simp [legal, paths, List.mem_flatMap, List.mem_map]
  grind

theorem distinctPaths (B : Nat → Nat → Bool) (xs ys : List Nat)
    (hx : xs.Nodup) (hy : ys.Nodup) : (legal B xs ys).Nodup := by
  have hp : (paths B xs ys).Nodup := by
    induction xs with
    | nil => simp [paths]
    | cons x xs ih =>
      have hn := List.nodup_cons.mp hx
      simp only [paths, List.flatMap_cons]
      apply List.pairwise_append.mpr
      refine ⟨List.pairwise_map.mpr ?_, ih hn.2, ?_⟩
      · exact List.Pairwise.imp (fun h h' => h (congrArg Prod.snd h'))
          (List.Pairwise.filter _ hy)
      · intro a ha b hb heq
        obtain ⟨y,_,rfl⟩ := List.mem_map.mp ha
        obtain ⟨z,hz,hb⟩ := List.mem_flatMap.mp hb
        obtain ⟨k,_,rfl⟩ := List.mem_map.mp hb
        have hxz : x = z := congrArg Prod.fst heq
        exact hn.1 (hxz.symm ▸ hz)
  exact List.Pairwise.filter _ hp

theorem oneDiagonal (v : Nat) (ys : List Nat) (hy : ys.Nodup) :
    ys.length ≤ (ys.filter (fun y => v != y)).length + 1 := by
  induction ys with
  | nil => simp
  | cons y ys ih =>
    have hn := List.nodup_cons.mp hy
    have h := ih hn.2
    by_cases hv : v = y
    · subst v
      have hall : ys.filter (fun z => y != z) = ys := by
        apply List.filter_eq_self.mpr
        intro z hz
        have : y ≠ z := by grind
        simp [this]
      simp [hall]
    · simp [hv]
      omega

theorem diagonalLoss (B : Nat → Nat → Bool) (xs ys : List Nat)
    (hy : ys.Nodup) :
    (paths B xs ys).length ≤ (legal B xs ys).length + xs.length := by
  induction xs with
  | nil => simp [legal, paths]
  | cons v xs ih =>
    have h := oneDiagonal v (ys.filter (B v)) (List.Pairwise.filter _ hy)
    simp only [legal, paths, List.flatMap_cons, List.filter_append, List.filter_map,
      List.length_append, List.length_map, List.length_cons, Function.comp_def] at ih ⊢
    omega

/- Formula (14), with kappa = p/q and the density assumption written
   without division. The final size assumption absorbs the diagonal. -/
theorem pathCount (B : Nat → Nat → Bool) (xs ys : List Nat)
    (hy : ys.Nodup) (p q n : Nat)
    (hx : xs.length ≤ n)
    (hL : p*n ≤ 4*q*xs.length) (hR : p*n ≤ 4*q*ys.length)
    (hcut : p*xs.length*ys.length ≤ 2*q*(paths B xs ys).length)
    (hsize : 64*q^3 ≤ p^3*n) :
    p^3*n^2 ≤ 64*q^3*(legal B xs ys).length := by
  have h1 := Nat.mul_le_mul_left p (Nat.mul_le_mul hL hR)
  have h2 := Nat.mul_le_mul_left (16*q^2) hcut
  have h3 := Nat.mul_le_mul_left (32*q^3) (diagonalLoss B xs ys hy)
  have h4 := Nat.mul_le_mul hsize hx
  have h5 := Nat.mul_le_mul_right n hsize
  grind

def Matching (f : Nat → Option Nat) : Prop :=
  ∀ i j s, f i = some s → f j = some s → i = j

def augment (f : Nat → Option Nat) (u v y w z s i : Nat) : Option Nat :=
  if i = u then some w else
  if i = v then some z else
  if i = y then some s else f i

theorem augmentation (f : Nat → Option Nat) (u v y w z s : Nat)
    (hf : Matching f) (hu : f u = none) (hv : f v = some w)
    (hy : f y = some z) (hs : ∀ i, f i ≠ some s) (hvy : v ≠ y) :
    let g := augment f u v y w z s
    Matching g ∧
    (∀ i, (g i).isSome ↔ i = u ∨ (f i).isSome) ∧
    (∀ t, (∃ i, g i = some t) ↔ t = s ∨ (∃ i, f i = some t)) := by
  dsimp only
  unfold Matching at hf
  refine ⟨?_, ?_, ?_⟩
  · intro i j t
    simp only [augment]
    grind
  · intro i
    simp only [augment]
    grind
  · intro t
    constructor
    · rintro ⟨i, hi⟩
      simp only [augment] at hi
      split at hi
      · exact .inr ⟨v, hv.trans hi⟩
      · split at hi
        · exact .inr ⟨y, hy.trans hi⟩
        · split at hi
          · exact .inl (Option.some.inj hi).symm
          · exact .inr ⟨i, hi⟩
    · rintro (rfl | ⟨i, hi⟩)
      · exact ⟨y, by simp only [augment]; grind⟩
      · by_cases h : i = v
        · exact ⟨u, by simp only [augment]; grind⟩
        · by_cases h' : i = y
          · exact ⟨v, by simp only [augment]; grind⟩
          · exact ⟨i, by simp only [augment]; grind⟩

/- Each counted pair uses three allowed reserve edges and extends the
   assignment by exactly the requested row and slot. -/
theorem admissiblePaths (f : Nat → Option Nat) (u s : Nat)
    (hf : Matching f) (hu : f u = none) (hs : ∀ i, f i ≠ some s)
    (reserve : Nat → Nat → Bool) (mate : Nat → Nat) (xs ys : List Nat)
    (left : ∀ v ∈ xs, f v = some (mate v) ∧ reserve u (mate v))
    (right : ∀ y ∈ ys, f y = some (mate y) ∧ reserve y s)
    (v y : Nat) (h : (v,y) ∈ legal (fun a b => reserve a (mate b)) xs ys) :
    let g := augment f u v y (mate v) (mate y) s
    Matching g ∧
    (∀ i, (g i).isSome ↔ i = u ∨ (f i).isSome) ∧
    (∀ t, (∃ i, g i = some t) ↔ t = s ∨ (∃ i, f i = some t)) ∧
    (∀ i t, g i = some t → g i ≠ f i → reserve i t) := by
  obtain ⟨hv,hy,hmid,hvy⟩ := (membership _ xs ys v y).mp h
  obtain ⟨hvf,hL⟩ := left v hv
  obtain ⟨hyf,hR⟩ := right y hy
  obtain ⟨hg,hrows,hslots⟩ := augmentation f u v y _ _ s hf hu hvf hyf hs hvy
  exact ⟨hg,hrows,hslots,by
    intro i t
    simp only [augment]
    grind⟩


#print axioms membership
#print axioms distinctPaths
#print axioms oneDiagonal
#print axioms diagonalLoss
#print axioms pathCount
#print axioms augmentation
#print axioms admissiblePaths
end StudyWorkload
