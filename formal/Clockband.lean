import Std
namespace StudyClockband

def mask (s width t : Nat) : Prop := t < s ∧ s ≤ t + width

theorem shift_mask (s t width a : Nat) :
    mask (s+a) width (t+a) ↔ mask s width t := by
  unfold mask
  omega

def integrate : Nat → (Nat → Rat) → Rat
  | 0, _ => 0
  | n+1, f => integrate n f + f n

theorem linear (n : Nat) (f g : Nat → Rat) :
    integrate n (fun t => f t + g t) = integrate n f + integrate n g := by
  induction n with
  | zero => simp [integrate] <;> grind
  | succ n ih => rw [integrate, integrate, integrate, ih]; grind

def atom (width s : Nat) (u : Rat) (t : Nat) : Rat :=
  if t < s ∧ s ≤ t + width then u else 0

theorem single (n s width : Nat) (u : Rat) :
    integrate n (atom width s u) = ((min n s - min n (s-width) : Nat) : Rat)*u := by
  induction n with
  | zero => simp [integrate]
  | succ n ih =>
    rw [integrate, ih, atom]
    split
    · have h : min (n+1) s - min (n+1) (s-width) =
        (min n s - min n (s-width)) + 1 := by omega
      rw [h, Rat.natCast_add]
      grind
    · have h : min (n+1) s - min (n+1) (s-width) =
        min n s - min n (s-width) := by omega
      rw [h, Rat.add_zero]

def score (w : Nat) : List (Nat × Rat) → Nat → Rat
  | [], _ => 0
  | (s,u)::xs, t => atom w s u t + score w xs t

def weighted (w : Nat) : List (Nat × Rat) → Rat
  | [] => 0
  | (s,u)::xs => ((min s w : Nat) : Rat)*u + weighted w xs

/-- Discrete moving-window identity. The weight may be a signed overlap.
    The short lifetime boundary contributes min(s,w), not w. -/
theorem integrate_mask (n w : Nat) (xs : List (Nat × Rat))
    (bound : ∀ x ∈ xs, x.1 ≤ n) :
    integrate n (score w xs) = weighted w xs := by
  induction xs with
  | nil =>
    clear bound
    induction n with
    | zero => rfl
    | succ n ih => rw [integrate, ih, score, Rat.add_zero]
  | cons x xs ih =>
    rcases x with ⟨s,u⟩
    simp only [List.forall_mem_cons] at bound
    have h : min n s - min n (s-w) = min s w := by omega
    rw [show score w ((s,u)::xs) = (fun t => atom w s u t + score w xs t)
        from funext fun _ => rfl, linear, single, h, ih bound.2]
    rfl


def sq (a b : Rat) : List (Rat × Rat) → Rat
  | [] => 0
  | (x,y)::xs => (a*x-b*y)^2 + sq a b xs

theorem sq_nonneg (xs : List (Rat × Rat)) (a b : Rat) : 0 ≤ sq a b xs := by
  induction xs with
  | nil => exact Rat.le_refl
  | cons p xs ih =>
    rcases p with ⟨x,y⟩
    have h : 0 ≤ (a*x-b*y)^2 := by
      by_cases he : 0 ≤ a*x-b*y
      · have ht := Rat.mul_nonneg he he
        grind
      · have ht := Rat.mul_nonneg (show 0 ≤ b*y-a*x by grind) (show 0 ≤ b*y-a*x by grind)
        grind
    rw [sq]
    grind

theorem scaled_difference (xs : List (Rat × Rat)) (a b : Rat) :
    sq b a xs = b*(b-a)*sq 1 0 xs + a*(a-b)*sq 0 1 xs + a*b*sq 1 1 xs := by
  induction xs with
  | nil => simp [sq] <;> grind
  | cons p xs ih =>
    rcases p with ⟨x,y⟩
    rw [sq, sq, sq, sq, ih]
    grind

/-- The norm contraction in (5) for finite rational vectors of
    positive rational norms. -/
theorem contraction (xs : List (Rat × Rat)) (a b : Rat)
    (ha : 0 < a) (hb : 0 < b)
    (ax : sq 1 0 xs = a*a) (byy : sq 0 1 xs = b*b) :
    (a-b)^2 ≤ sq 1 1 xs := by
  have h := sq_nonneg xs b a
  rw [scaled_difference, ax, byy] at h
  apply Classical.byContradiction
  intro he
  have h2 := Rat.mul_pos (Rat.mul_pos ha hb)
      (show 0 < (a-b)^2-sq 1 1 xs by grind)
  grind

/-- Spectral enclosure from a positive test function with absolute
    residual e and positive lower bound m, after pairing against a
    nonnegative top eigenfunction of integral one. -/
theorem enclose (lam r e m v : Rat)
    (hm : 0 < m) (hv : m ≤ v)
    (lower : -e ≤ (lam-r)*v) (upper : (lam-r)*v ≤ e) :
    -e ≤ (lam-r)*m ∧ (lam-r)*m ≤ e := by
  by_cases hc : r ≤ lam
  · have h1 := Rat.mul_nonneg (show 0 ≤ lam-r by grind) (show 0 ≤ v-m by grind)
    have h2 := Rat.mul_nonneg (show 0 ≤ lam-r by grind) (show 0 ≤ m by grind)
    grind
  · have h1 := Rat.mul_nonneg (show 0 ≤ r-lam by grind) (show 0 ≤ v-m by grind)
    have h2 := Rat.mul_nonneg (show 0 ≤ r-lam by grind) (show 0 ≤ m by grind)
    grind

#print axioms shift_mask
#print axioms linear
#print axioms single
#print axioms integrate_mask
#print axioms sq_nonneg
#print axioms scaled_difference
#print axioms contraction
#print axioms enclose
end StudyClockband
