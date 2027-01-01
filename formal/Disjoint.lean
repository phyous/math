import Std

namespace StudyDisjoint

/-- At a one-base site we count only units after the first. -/
structure TypeOfSite where
  rate : Nat
  oneBase : Bool

def localValue (a : TypeOfSite) (m : Nat) :=
  if a.oneBase then a.rate * (m - 1) else a.rate * m

/-- A relaxation of permitted directed edges. -/
def edge (a b : TypeOfSite) :=
  b.rate ≤ if a.oneBase then a.rate else 2 * a.rate

theorem localMove (a b : TypeOfSite) (m n : Nat) (h : edge a b) :
    localValue a m + localValue b (n+1) ≤
      localValue a (m+2) + localValue b n := by
  have he : localValue b (n+1) ≤ localValue b n + b.rate := by
    unfold localValue
    split
    · cases n <;> simp [Nat.mul_add]
    · simp [Nat.mul_add]
  have ha : localValue a m + b.rate ≤ localValue a (m+2) := by
    unfold edge at h
    unfold localValue
    split <;> rename_i e
    · simp [e] at h
      cases m <;> simp [Nat.mul_add] <;> omega
    · simp [e] at h
      rw [Nat.mul_add, Nat.mul_comm a.rate 2]
      omega
  omega

abbrev Board := List (TypeOfSite × Nat)

def total (xs : Board) : Nat :=
  (xs.map (fun p => localValue p.1 p.2)).sum

theorem reorder (xs ys : Board) (h : xs.Perm ys) :
    total xs = total ys := by
  induction h with
  | nil => rfl
  | cons x _ ih => simp [total] at ih ⊢; omega
  | swap x y xs => simp [total]; omega
  | trans _ _ i j => exact i.trans j

inductive Play : Board → Board → Prop where
  | stay (xs : Board) : Play xs xs
  | step {xs ys rest zs : Board} {a b : TypeOfSite} {m n : Nat}
      (h : edge a b)
      (before : xs.Perm ((a,m+2)::(b,n)::rest))
      (after : ys.Perm ((a,m)::(b,n+1)::rest))
      (more : Play ys zs) : Play xs zs

theorem monotonePlay (xs ys : Board) (p : Play xs ys) : total ys ≤ total xs := by
  induction p with
  | stay => exact Nat.le_refl _
  | @step xs ys rest zs a b m n h bef aft _ ih =>
    apply Nat.le_trans ih
    rw [reorder _ _ bef, reorder _ _ aft]
    have hm := localMove a b m n h
    simp [total]
    omega

theorem twoStars (t d extra : Nat) (other rem : Board)
    (init : total other = 0)
    (play : Play ((⟨1,false⟩, 2*(t+d))::other)
                 ((⟨8,false⟩, t+extra)::rem)) : 3*t ≤ d := by
  have h := monotonePlay _ _ play
  simp [total, localValue] at h init
  omega

theorem oneStar (t d extra : Nat) (other rem : Board)
    (init : total other = 0)
    (play : Play ((⟨1,false⟩, 2*t+d)::other)
                 ((⟨4,false⟩, t+extra)::rem)) : 2*t ≤ d := by
  have h := monotonePlay _ _ play
  simp [total, localValue] at h init
  omega

theorem reservedPairs (P t q : Nat) (stock : 2*t+q ≤ 2*P+1) :
    t+q/2 ≤ P := by omega

theorem sharedResidual (d t q h P : Nat)
    (degree : 2*t ≤ d) (paid : h < t) (free : d ≤ h+q)
    (mass : t+q/2 ≤ P) : 2*(t-h) ≤ P-h := by omega

theorem sparseBoundary (d f g q t b : Nat) (degree : 3*t ≤ d)
    (disjoint : f+g ≤ q) (seen : f ≤ d) (gates : g ≤ d)
    (arrivals : b+d ≤ 2*t+g) :
    2*b ≤ t+q/2+(d-f) := by omega

theorem denseBoundary (d q f t L : Nat) (degree : 2*t ≤ d)
    (seen : f ≤ d) (even : f ≤ q) (direct : L ≤ t) :
    2*(t-L) ≤ (t+q/2-2*L)+(d-f) := by omega

theorem gateSaving (d g q t a r U : Nat)
    (degree : 2*t ≤ d) (even : g ≤ q) (neigh : g ≤ d) (seats : r+a ≤ t+1)
    (short : U+d+1 ≤ r+g+a) : U ≤ q/2 := by omega

theorem flexiblePayments (t U L j unpaid : Nat)
    (direct : L ≤ U) (openReq : j+L ≤ t)
    (remainingEven : unpaid ≤ U-L) :
    (t-j-L)+unpaid ≤ (t+U-2*L)-j := by omega

#print axioms localMove
#print axioms reorder
#print axioms monotonePlay
#print axioms twoStars
#print axioms oneStar
#print axioms reservedPairs
#print axioms sharedResidual
#print axioms sparseBoundary
#print axioms denseBoundary
#print axioms gateSaving
#print axioms flexiblePayments

end StudyDisjoint
