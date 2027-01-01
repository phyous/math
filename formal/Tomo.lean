import Std
namespace StudyTomo

/- A row carries a signed coefficient. For the Gram row indexed by A,
   its h predicates test membership of each element of A in a column.
   Integer coefficients suffice for a basis of a rational kernel. -/
variable {α : Type}
abbrev RowList (α : Type) := List (α × Int)
abbrev PredList (α : Type) := List (α → Bool)

def only (p : α → Bool) (rows : RowList α) : RowList α :=
  rows.filter (fun row => p row.1)

def total : RowList α → Int
  | [] => 0
  | (_,n)::rs => n + total rs

def slice : PredList α → RowList α → Int
  | [], rows => total rows
  | p::ps, rows => slice ps (only p rows)

def entry (x : α) : PredList α → Int
  | [] => 1
  | p::ps => (if p x then 4 else 1) * entry x ps

def gram (ps : PredList α) : RowList α → Int
  | [] => 0
  | (x,n)::rs => entry x ps * n + gram ps rs

theorem gram_empty (rows : RowList α) :
    gram [] rows = total rows := by
  induction rows with
  | nil => rfl
  | cons r rs ih => simp [gram, entry, total, ih]

theorem gram_split (p : α → Bool) (ps : PredList α) (rows : RowList α) :
    gram (p::ps) rows = gram ps rows + 3*gram ps (only p rows) := by
  induction rows with
  | nil => rfl
  | cons r rs ih =>
    obtain ⟨x,n⟩ := r
    unfold only at *
    cases h : p x <;> simp [gram, entry, h] <;> grind

/- All proper incidence sums vanish. The surviving sum has factor 3^h
   although the Gram entries are powers of four. -/
theorem incidence (ps : PredList α) (rows : RowList α)
    (hc : ∀ qs : PredList α, qs.Sublist ps → qs.length < ps.length → slice qs rows = 0) :
    gram ps rows = 3^ps.length * slice ps rows := by
  induction ps generalizing rows with
  | nil => simp [gram_empty, slice]
  | cons p ps ih =>
    have full : slice ps rows = 0 :=
      hc ps ((List.Sublist.refl ps).cons p) (by simp)
    have drop := ih rows (by
      intro qs hq hlt
      exact hc qs (hq.cons p) (by simp; omega))
    have keep := ih (only p rows) (by
      intro qs hq hlt
      exact hc (p::qs) (hq.cons_cons p) (by simpa using hlt))
    rw [gram_split, drop, keep, full, List.length_cons, Int.pow_succ]
    simp only [slice]
    grind

#print axioms gram_empty
#print axioms gram_split
#print axioms incidence

/- A full prefix tree. At each node the estimated mass of the selected
   projection is compared with the estimate for the true compressed support. -/
inductive Tree where
  | leaf (mass : Rat)
  | node (l r : Tree) (kept estimate competitor error : Rat)

def kept : Tree → Rat
  | .leaf x => x
  | .node _ _ a _ _ _ => a

def initial : Tree → Rat
  | .leaf x => x
  | .node l r _ _ _ _ => initial l + initial r

def errors : Tree → Rat
  | .leaf _ => 0
  | .node l r _ _ _ e => e + errors l + errors r

def valid : Tree → Prop
  | .leaf _ => True
  | .node l r a b c e =>
      valid l ∧ valid r ∧ b ≤ a+e ∧ c ≤ b ∧ kept l + kept r ≤ c+e

theorem support_loss (t : Tree) (hv : valid t) :
    initial t - kept t ≤ 2*errors t := by
  induction t with
  | leaf x => simp [initial, kept, errors] <;> grind
  | node l r a b c e ihl ihr =>
    simp only [valid] at hv
    have left := ihl hv.1
    have right := ihr hv.2.1
    simp only [initial,kept,errors]
    grind

/- Explicit matching rule in (10), using codes 1,2,3 for X,Y,Z.
   A nonidentity choice contributes the numerator 9 if matched. -/
def contribution (axis p : Nat) : Nat := if p = axis then 9 else 0

def matching : List Nat → Nat
  | [] => 1
  | a::xs =>
    matching xs + contribution a 1 * matching xs +
    contribution a 2 * matching xs + contribution a 3 * matching xs

theorem pauli_weight (xs : List Nat)
    (hv : ∀ a ∈ xs, a = 1 ∨ a = 2 ∨ a = 3) :
    matching xs = 10^xs.length := by
  induction xs with
  | nil => rfl
  | cons a xs ih =>
    have h := hv a (by simp)
    have rest := ih (by grind)
    rcases h with rfl | rfl | rfl <;>
      simp [matching, contribution, rest, Nat.pow_succ] <;> omega

#print axioms support_loss
#print axioms pauli_weight
end StudyTomo
