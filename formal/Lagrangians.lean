import Std

/-! Combinatorial backbone of the two residual estimates.
The probability, rank and symplectic arguments are in the paper.
All certificates below use kernel reduction. -/
namespace StudyLagrangians

abbrev Edge := Nat × Nat
abbrev Graph := List Edge

def touches (x : Nat) (e : Edge) := e.1 == x || e.2 == x

def deg (G : Graph) (x : Nat) := (G.filter (touches x)).length

def suffix (G : Graph) : List (Edge × Nat × Nat) :=
  match G with
  | [] => []
  | e :: es => (e, deg (e :: es) e.1, deg (e :: es) e.2) :: suffix es

def exceptional (s : Nat) (G : Graph) : Graph :=
  ((suffix G).filter fun t => t.2.1 + t.2.2 == s &&
    2 ≤ t.2.1 && 2 ≤ t.2.2).map Prod.fst

def orderA : Graph := [
 (5,7), (5,11), (7,10), (6,7), (1,7), (6,8), (6,12), (6,11), (8,12), (8,11),
 (8,9), (10,11), (4,11), (2,4), (3,11), (4,9), (3,4), (2,9), (2,3), (0,3),
 (0,9), (3,10), (0,1), (9,12), (1,10), (1,12), (1,9), (1,3)]

def orderB : Graph := [
 (0,2), (2,4), (2,3), (2,9), (0,3), (0,9), (0,1), (3,4), (4,9), (4,8), (4,11),
 (8,9), (1,9), (9,12), (1,3), (1,12), (8,12), (1,7), (1,10), (3,10), (3,11),
 (7,12), (6,12), (6,8), (8,11), (6,7), (6,11), (5,6), (5,7), (5,11), (5,10),
 (7,10), (10,11)]

def basic (G : Graph) (s : Nat) : Bool :=
  G.all (fun e => e.1 < e.2 && e.2 < 13) &&
  G.eraseDups.length == G.length &&
  (List.range 13).all (fun v => deg G v ≤ 6) &&
  (List.range 13).filter (fun v => deg G v == 6) == [1,3,9,11] &&
  (suffix G).all (fun p => p.2.1 + p.2.2 ≤ s)

set_option maxRecDepth 6000
set_option maxHeartbeats 4000000

theorem hostA : basic orderA 7 = true ∧ orderA.length = 28 ∧
    exceptional 7 orderA = [(7,10), (6,8), (4,9)] := by decide

theorem hostB : basic orderB 8 = true ∧ orderB.length = 33 ∧
    exceptional 8 orderB = [(0,2), (2,4), (2,3), (0,3), (3,4)] := by decide

/-- Retain a subsequence and at each retained edge delete one endpoint.
The passed list of vertices records the previous deletions. -/
inductive Path : Graph → List Nat → Nat → Prop
| stop (K) : Path [] K 0
| skip (K e es n) : Path es K n → Path (e :: es) K n
| take (K e es n x) : touches x e = true →
    (K.any fun y => touches y e) = false →
    Path es (x :: K) n → Path (e :: es) K (n+1)

def room : Graph → List Nat → Nat
| [], _ => 0
| e :: es, K =>
  if K.any (fun y => touches y e) then room es K
  else max (room es K) (1 + max (room es (e.1 :: K)) (room es (e.2 :: K)))

theorem pathBound {G K n} (h : Path G K n) : n ≤ room G K := by
  induction h with
  | stop K => simp [room]
  | skip K e es n h ih =>
    rw [room]
    split <;> omega
  | take K e es n x hx hx' h ih =>
    rw [room]
    simp only [hx', Bool.false_eq_true, ↓reduceIte]
    simp only [touches, Bool.or_eq_true, beq_iff_eq] at hx
    rcases hx with h1|h1 <;> subst x <;> omega

theorem threeSteps {D n} (h :
    (D = 5 ∧ Path (exceptional 7 orderA) [] n) ∨
    (D = 6 ∧ Path (exceptional 8 orderB) [] n)) : n ≤ 3 := by
  rcases h with ⟨_, ha⟩|⟨_, hb⟩
  · exact Nat.le_trans (pathBound ha) (by rw [hostA.2.2]; decide)
  · exact Nat.le_trans (pathBound hb) (by rw [hostB.2.2]; decide)


/-- The part of the q-degree of a summand of (3) after adding rD. -/
def residue (r j l : Nat) : Int :=
  let u := 2 + r - l
  2 * ((j : Int) - l) - ((2-l : Nat) : Int) * u +
    ((u * (u-1) / 2 : Nat) : Int)

theorem spectralDegree {D : Int} (hD : 5 ≤ D) (r j l : Fin 3)
    (hle : l.val ≤ j.val) (hjr : j.val ≤ r.val) :
    let t := residue r.val j.val l.val - (r.val : Int) * D
    (r.val = 0 → t ≤ -3) ∧
    (r.val = 1 → t ≤ -D-1) ∧
    (r.val = 2 → t + (if j.val = 2 then 0 else 1) ≤ -D-1) := by
  have tab : ∀ a b c : Fin 3, c.val ≤ b.val → b.val ≤ a.val →
      residue a.val b.val c.val ≤ (if a.val = 0 then -3
        else if a.val = 1 then -1 else if b.val = 2 then 2 else 0) := by decide
  have e := tab r j l hle hjr
  dsimp only
  refine ⟨fun h => ?_, fun h => ?_, fun h => ?_⟩ <;>
    rw [h] at e ⊢ <;> simp at e ⊢ <;> omega

/-- A branch of the recurrence (4). m counts edges and k counts available
exceptional steps. The two smaller states after vertex deletions use j. -/
structure Branch (D m k a b j : Nat) : Prop where
  dim : 5 ≤ D
  deg : 2 ≤ a
  sort : a ≤ b
  order : a + b ≤ 8
  dOrder : a + b ≤ D+2
  volume : a * b + 2 * b ≤ 2 * m + a
  left : j ≤ k
  critical : a+b = D+2 → j < k

def saving (D m k : Nat) : Int :=
  if D ≤ 6 then ((min m (D-2) : Nat) : Int) - k
  else ((min m (D-5) : Nat) : Int)

theorem edgeSaving {D m k k' : Nat} (h : k' ≤ k) :
    saving D (m+1) k ≤ 1 + saving D m k' := by
  unfold saving
  split <;> omega

theorem volumeSaving {D m k a b j : Nat} (h : Branch D m k a b j) :
    2 ≤ m - b ∨ (a = 2 ∧ b = 2 ∧ 1 ≤ m - b) := by
  rcases h with ⟨_, _, _, _, _, hvol, _, _⟩
  have ha : a = 2 ∨ a = 3 ∨ a = 4 := by omega
  rcases ha with h|h|h <;> subst a <;> omega

theorem oneVertexSaving {D m k a b j : Nat} (h : Branch D m k a b j) :
    saving D m k ≤ (D : Int)+1-a-b + saving D (m-b) j := by
  have hs := volumeSaving h
  rcases h with ⟨hd, ha, hb, ho, hdo, hv, hj, hc⟩
  unfold saving
  split
  · have hcase : a = 2 ∨ a = 3 ∨ a = 4 := by omega
    rcases hcase with h|h|h <;> subst a <;> omega
  · omega

theorem bothVertexSaving {D m k a b j : Nat} (h : Branch D m k a b j) :
    2 * saving D m k ≤ 2*((D : Int)+1-a-b) + saving D (m-a) j + saving D (m-b) j := by
  have g := oneVertexSaving h
  have hba := h.sort
  have he : saving D (m-b) j ≤ saving D (m-a) j := by
    unfold saving
    split <;> omega
  omega


theorem monotoneSaving {D m n j k : Nat} (hm : m ≤ n) (hk : k ≤ j) :
    saving D m j ≤ saving D n k := by
  unfold saving
  split <;> omega

/-- Integer lower bound on the exponent saved by (4). We can replace
the mean of the two smaller exponents by their minimum. The natural number
k is computed from the actual recursion including leaf deletions. -/
inductive Estimate (D : Nat) : Nat → Nat → Int → Prop
| empty : Estimate D 0 0 0
| leaf {m k z} : Estimate D m k z → Estimate D (m+1) k (z+1)
| pair {m a b ku kv ke zu zv ze k} :
    k = max ke (max ku kv + (if a+b = D+2 then 1 else 0)) →
    Branch D m k a b (max ku kv) →
    Estimate D (m-1) ke ze → Estimate D (m-a) ku zu → Estimate D (m-b) kv zv →
    Estimate D m k (min (ze+1) ((D : Int)+1-a-b + min zu zv))

theorem estimateSaving {D m k z} (h : Estimate D m k z) :
    saving D m k ≤ z ∧ (m < D - 2 → k = 0) := by
  induction h with
  | empty => simp [saving]
  | leaf e ih =>
    have hm := ih.1
    have hk := ih.2
    unfold saving at hm ⊢
    split at hm <;> split <;> omega
  | @pair m a b ku kv ke zu zv ze k hk hb e u v ie iu iv =>
    have ha := hb.deg
    have hs := hb.sort
    have hvol := volumeSaving hb
    have h0 : ke ≤ k := by omega
    have hp := edgeSaving (D:=D) (m:=m-1) h0
    have hu := monotoneSaving (D:=D) (m:=m-b) (n:=m-a)
      (j:=max ku kv) (k:=ku) (by omega) (by omega)
    have hv := monotoneSaving (D:=D) (m:=m-b) (n:=m-b)
      (j:=max ku kv) (k:=kv) (by omega) (by omega)
    have hw := oneVertexSaving hb
    rw [show m-1+1 = m by omega] at hp
    refine ⟨by omega, ?_⟩
    intro hm
    have he := hb.order
    have he' := hb.volume
    have hgate : a + b ≠ D + 2 := by
      have hcase : a = 2 ∨ a = 3 ∨ a = 4 := by omega
      rcases hcase with h|h|h <;> subst a <;> omega
    rw [ite_eq_right hgate] at hk
    omega

theorem smallDimension {D m k z} (h : Estimate D m k z) (hD : 5 ≤ D) (hk : k ≤ 3) :
    ((min m (D-5) : Nat) : Int) ≤ z := by
  have hh := estimateSaving h
  unfold saving at hh
  split at hh <;> omega

/-- Degree constraints (12) for single-defect bills. -/
structure Single (m x y : Nat) : Prop where
  lo : 1 ≤ x
  hi : x ≤ 6
  lo' : 1 ≤ y
  hi' : y ≤ 6
  internal : 2*x*y ≤ 2*m+y*(y-1)
  total : x*y+y ≤ 2*m
  incident : x+y ≤ m+1

theorem singleBound {m x y : Nat} (h : Single m x y) :
    2*x + 2*y ≤ m + 8 ∧
    (2*x + 2*y = m + 8 → m = 6 ∧ (x = 6 ∨ y = 6)) := by
  rcases h with ⟨_,_,_,_,_,_,_⟩
  have hh : y = 1 ∨ y = 2 ∨ y = 3 ∨ y = 4 ∨ y = 5 ∨ y = 6 := by omega
  rcases hh with h|h|h|h|h|h <;> subst y <;> omega

/-- At rank equality in (11), the earlier edge families incident to u
and v have a pair of distinct other endpoints. -/
theorem separateNeighbors {α : Type} {X Y : List α} (hx : X.Nodup) (hy : Y.Nodup)
    (h1 : 0 < X.length) (h2 : 0 < Y.length) (hs : 6 ≤ X.length + Y.length) :
    ∃ r ∈ X, ∃ s ∈ Y, r ≠ s := by
  classical
  cases X with
  | nil => simp at h1
  | cons a A =>
    cases Y with
    | nil => simp at h2
    | cons b B =>
      by_cases h : a = b
      · subst b
        cases A with
        | nil =>
          cases B with
          | nil => simp at hs
          | cons c C =>
            simp only [List.nodup_cons, List.mem_cons, not_or] at hy
            exact ⟨a, by simp, c, by simp, hy.1.1⟩
        | cons c C =>
          simp only [List.nodup_cons, List.mem_cons, not_or] at hx
          exact ⟨c, by simp, a, by simp, Ne.symm hx.1.1⟩
      · exact ⟨a, by simp, b, by simp, h⟩

/-- The doubled bill excludes the second-slot correction. The first
defect has a two-unit refund if the equality case s-t=8 is reached. -/
structure Twice (m i s refund : Nat) (first : Bool) : Prop where
  index : i < m
  order : s+i ≤ m+7
  guard : first = true → s+i = m+7 → 2 ≤ refund

theorem doubleBound {m i s r : Nat} {first : Bool} (h : Twice m i s r first) :
    2*i + 2*s ≤ 2*m + 14 ∧
    (first = true → 2*i + 2*s ≤ 2*m + 12 + r) := by
  rcases h with ⟨_,_,hg⟩
  refine ⟨by omega, fun hf => ?_⟩
  have hu := hg hf
  omega

/-- One net charge for a single or double defect. The parameter star is
true if the graph is a six-edge star. Charges are upper bounds, and can
be reduced by further restrictions. -/
inductive Bill (D m : Nat) (star first : Bool) : Int → Prop
| single (x y : Nat) (z : Int) :
    Single m x y →
    (m = 6 → x = 6 ∨ y = 6 → star = true) →
    z ≤ 2*(x:Int)+2*y-3-D → Bill D m star first z
| both (i s refund : Nat) (z : Int) :
    Twice m i s refund first →
    z ≤ 2*(i:Int)+2*s-2-refund-2*D → Bill D m star first z

theorem chargeBound {D m : Nat} {star first : Bool} {z : Int}
    (hD : m+6 ≤ D) (h : Bill D m star first z) :
    z ≤ 0 ∧ (first = true → z ≤ (m:Int)+5-D - (if star then 0 else 1)) := by
  cases h with
  | single x y z hs ht _ =>
    have a := singleBound hs
    refine ⟨by omega, fun _ => ?_⟩
    split
    · omega
    · rename_i hns
      by_cases htight : 2*x + 2*y = m + 8
      · exact False.elim (hns (ht (a.2 htight).1 (a.2 htight).2))
      · omega
  | both i s refund z hs _ =>
    have a := doubleBound hs
    refine ⟨by omega, fun hf => ?_⟩
    have hw := a.2 hf
    split <;> omega

theorem restNonpositive {D m : Nat} {star : Bool} {xs : List Int}
    (hD : m+6 ≤ D) (h : ∀ z ∈ xs, Bill D m star false z) : xs.sum ≤ 0 := by
  induction xs with
  | nil => simp
  | cons a xs ih =>
    have ha := (chargeBound hD (h a (by simp))).1
    have hx := ih (fun z hz => h z (by simp [hz]))
    rw [List.sum_cons]
    omega

/-- The power from (8) plus the reverse counts on all edges. The delta
term counts defects in second slots, j the edges with any defect. -/
theorem largeDimension {D m j delta : Nat} {star : Bool} {first : Int}
    {rest : List Int} {E : Int} (hD : m+6 ≤ D)
    (h0 : Bill D m star true first) (h : ∀ z ∈ rest, Bill D m star false z)
    (hp : delta ≤ j)
    (hc : E ≤ -(m:Int)-j+delta+first+rest.sum) :
    E ≤ -(D:Int)+5-(if star then 0 else 1) := by
  have t := (chargeBound hD h0).2 rfl
  have r := restNonpositive hD h
  omega


/-- Abstract exponent evidence. At small dimensions it records the incidence
recurrence. In the other range it records the result of applying the reverse
rank count, with a nonempty sequence of defects. -/
inductive Evidence (D m : Nat) (star : Bool) (E : Int) : Prop
| mixing (k : Nat) (z : Int) : D ≤ m+5 → k ≤ 3 → Estimate D m k z → E ≤ -z →
    Evidence D m star E
| ranks (j delta : Nat) (first : Int) (rest : List Int) :
    m+6 ≤ D → Bill D m star true first → (∀ z ∈ rest, Bill D m star false z) →
    delta ≤ j → E ≤ -(m:Int)-j+delta+first+rest.sum →
    Evidence D m star E

theorem residual {D m : Nat} {star : Bool} {E : Int}
    (hD : 5 ≤ D) (h : Evidence D m star E) :
    E ≤ -(D:Int)+5 ∧ (m+6 ≤ D → star = false → E ≤ -(D:Int)+4) := by
  cases h with
  | mixing k z hd hk he hi =>
    have hs := smallDimension he hD hk
    omega
  | ranks j delta first rest hd hfirst hrest hp hc =>
    have hs := largeDimension hd hfirst hrest hp hc
    cases star <;> simp at hs ⊢ <;> omega


/-! The general-label extension. S is an undirected support on vertices
numbered by naturals. The hypotheses describe covers from (16). -/

def hit (x a b : Nat) : Prop := x = a ∨ x = b

/-- A nonlocal cover of a star relation at a different vertex pair
identifies the two old sides of a triangle. -/
theorem quietTriangle (S : Nat → Nat → Prop) (v x y : Nat)
    (hs : ∀ a b, S a b → S b a)
    (hc : ∀ a b, S a b → hit v a b)
    (hk : ∀ a b, S a b → hit x a b ∨ hit y a b)
    (hx : ∃ a b, S a b ∧ ¬ hit x a b)
    (hy : ∃ a b, S a b ∧ ¬ hit y a b) :
    v ≠ x ∧ v ≠ y ∧ x ≠ y ∧ S v x ∧ S v y ∧
      ∀ a b, S a b →
         (a = v ∧ (b = x ∨ b = y)) ∨ (b = v ∧ (a = x ∨ a = y)) := by
  rcases hx with ⟨a,b,hab,ha⟩
  rcases hy with ⟨i,j,hij,hi⟩
  have h1 := hc a b hab
  have h2 := hk a b hab
  have h3 := hc i j hij
  have h4 := hk i j hij
  unfold hit at *
  have vx : v ≠ x := by omega
  have vy : v ≠ y := by omega
  refine ⟨vx,vy, by omega, ?_, ?_, ?_⟩
  · rcases (show i=v ∧ j=x ∨ i=x ∧ j=v by omega) with ⟨rfl,rfl⟩|⟨rfl,rfl⟩
    · exact hij
    · exact hs _ _ hij
  · rcases (show a=v ∧ b=y ∨ a=y ∧ b=v by omega) with ⟨rfl,rfl⟩|⟨rfl,rfl⟩
    · exact hab
    · exact hs _ _ hab
  · intro k l h
    have := hc k l h
    have := hk k l h
    omega

/-- A pair supporting a relation from the triangle that is not local
at either endpoint consists of two triangle vertices. -/
theorem triangleEndpoints (S : Nat → Nat → Prop) (x y z p q : Nat)
    (hs : ∀ a b, S a b → (a=x ∨ a=y ∨ a=z) ∧ (b=x ∨ b=y ∨ b=z))
    (hc : ∀ a b, S a b → hit p a b ∨ hit q a b)
    (hp : ∃ a b, S a b ∧ ¬ hit p a b)
    (hq : ∃ a b, S a b ∧ ¬ hit q a b) :
    (p=x ∨ p=y ∨ p=z) ∧ (q=x ∨ q=y ∨ q=z) := by
  rcases hp with ⟨a,b,hab,ha⟩
  rcases hq with ⟨i,j,hij,hi⟩
  have h1 := hs a b hab
  have h2 := hc a b hab
  have h3 := hs i j hij
  have h4 := hc i j hij
  unfold hit at *
  omega

/-- The relation support in §7.4 has a common disjoint partner for
any two incident edges. Thus equality of coefficients on disjoint edges
already forces equality on incident edges. -/
theorem commonPartner {α : Type} (S : Nat → Nat → Prop) (f : Nat → Nat → α)
    (x v y : Nat)
    (hs : ∀ a b, S a b → S b a)
    (hx : S v x) (hy : S v y)
    (hd : ∀ a, S v a → a = x ∨ a = y)
    (hn : ∃ a b, S a b ∧ ¬ hit x a b ∧ ¬ hit y a b)
    (heq : ∀ a b i j, S a b → S i j → ¬ hit a i j → ¬ hit b i j → f a b = f i j) :
    f v x = f v y := by
  rcases hn with ⟨a,b,h,ha,hb⟩
  have hv : ¬ hit v a b := by
    unfold hit at *
    rintro (h₁|h₂)
    · subst a
      have := hd b h
      omega
    · subst b
      have := hd a (hs _ _ h)
      omega
  exact (heq v x a b hx h hv ha).trans (heq v y a b hy h hv hb).symm

/-- Once the minimal relation prefix has been placed, each later
single or double has strictly negative net exponent as in (20). -/
theorem allSlotCosts (T D i w u out₁ out₂ : Nat)
    (hu : u + 1 ≤ i) (hw : w + 1 ≤ i)
    (ho₁ : out₁ + i + 1 ≤ T) (ho₂ : out₂ + 2*i + 2 ≤ 2*T)
    (hd : T ≤ D + 1) :
    (u : Int) + out₁ - D ≤ -(D : Int) + T - 2 ∧
    (u : Int) + w + out₂ - 2*D ≤ 2 * (-(D : Int) + T - 2) ∧
    -(D : Int) + T - 2 ≤ -1 := by omega

/-- The power of a nonlocal extension of a line decreases by at least two.
The last subtraction is the triangular number t(t+1)/2. -/
theorem discardedDefects (T D t : Int) (ht : 1 ≤ t) (hd : T ≤ D + 1) :
    2*t*(T-1-D)-t*t-t*(t+1)/2 ≤ -2 := by
  have h₁ := Int.mul_le_mul_of_nonneg_left (show T-1-D ≤ 0 by omega) (show 0 ≤ 2*t by omega)
  have h₂ := Int.mul_le_mul_of_nonneg_left ht (show 0 ≤ t by omega)
  have h₃ := Int.mul_le_mul_of_nonneg_left (show 2 ≤ t+1 by omega) (show 0 ≤ t by omega)
  omega

/-- Any two-vertex set meeting both disjoint edges of a matching
lies among their four endpoints. -/
theorem hitsMatching (a b c d x y : Nat)
    (hac : ¬ hit a c d) (hbc : ¬ hit b c d)
    (h₁ : hit x a b ∨ hit y a b) (h₂ : hit x c d ∨ hit y c d) :
    (hit x a b ∨ hit x c d) ∧ (hit y a b ∨ hit y c d) := by
  unfold hit at *
  omega

/-- If the graph of disjointness on S is disconnected and every edge
has a disjoint partner, use a matching from each side of a partition.
Every edge of S lies on the four vertices of the first matching. -/
theorem fourVertices (S : Nat → Nat → Prop) (a b c d i j k l : Nat)
    (hac : ¬ hit a c d) (hbc : ¬ hit b c d)
    (hik : ¬ hit i k l) (hjk : ¬ hit j k l)
    (h : ∀ x y, S x y →
        ((hit x a b ∨ hit y a b) ∧ (hit x c d ∨ hit y c d)) ∨
        ((hit x i j ∨ hit y i j) ∧ (hit x k l ∨ hit y k l)))
    (hi : (hit i a b ∨ hit j a b) ∧ (hit i c d ∨ hit j c d))
    (hk : (hit k a b ∨ hit l a b) ∧ (hit k c d ∨ hit l c d)) :
    ∀ x y, S x y → (hit x a b ∨ hit x c d) ∧ (hit y a b ∨ hit y c d) := by
  have hp := hitsMatching _ _ _ _ _ _ hac hbc hi.1 hi.2
  have hq := hitsMatching _ _ _ _ _ _ hac hbc hk.1 hk.2
  have sub : ∀ z, hit z i j ∨ hit z k l → hit z a b ∨ hit z c d := by
    intro z hz
    rcases hz with (rfl|rfl)|(rfl|rfl)
    · exact hp.1
    · exact hp.2
    · exact hq.1
    · exact hq.2
  intro x y hx
  rcases h x y hx with h₁|h₂
  · exact hitsMatching _ _ _ _ _ _ hac hbc h₁.1 h₁.2
  · have hm := hitsMatching _ _ _ _ _ _ hik hjk h₂.1 h₂.2
    exact ⟨sub x hm.1, sub y hm.2⟩

/-- A nonlocal line ties a maximizing local relation precisely at
a full-support equality of the two combinatorial parameters. -/
theorem ties (T D c W s : Int)
    (hd : T ≤ D+1) (hs : s ≤ T) (hw : c ≤ W) :
    s-T+c-W-(D-T+1) ≤ 0 ∧
    (s-T+c-W-(D-T+1) = 0 ↔ s=T ∧ c=W ∧ D=T-1) := by omega


/-- Substitution of the wedge count and relation multiplicity in (17). -/
theorem kernelCost (rho twice sqs W d D : Nat)
    (hc : rho + twice = sqs) :
    -(D : Int)*d + twice - sqs + (W - (1 : Int)) =
      -(rho : Int) - D*d + W - 1 := by
  simp only [Int.neg_mul]
  omega

theorem leadingHost (s m delta : Nat) (ha : s ≤ m) (hb : s ≤ delta) :
    2*s ≤ m + delta ∧ (2*s = m + delta ↔ m=s ∧ s=delta) := by omega




#print axioms hostA
#print axioms hostB
#print axioms pathBound
#print axioms threeSteps
#print axioms spectralDegree
#print axioms edgeSaving
#print axioms volumeSaving
#print axioms oneVertexSaving
#print axioms bothVertexSaving
#print axioms monotoneSaving
#print axioms estimateSaving
#print axioms smallDimension
#print axioms singleBound
#print axioms separateNeighbors
#print axioms doubleBound
#print axioms chargeBound
#print axioms restNonpositive
#print axioms largeDimension
#print axioms residual
#print axioms quietTriangle
#print axioms triangleEndpoints
#print axioms commonPartner
#print axioms allSlotCosts
#print axioms discardedDefects
#print axioms hitsMatching
#print axioms fourVertices
#print axioms ties
#print axioms kernelCost
#print axioms leadingHost
end StudyLagrangians
