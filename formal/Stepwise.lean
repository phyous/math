import Std

namespace StudyStepwise

/- All works have been rescaled by the smallest common grid unit. -/
def removed : List Nat → Nat → Nat
  | [], _ => 0
  | _ :: _, 0 => 0
  | x :: xs, n + 1 => x + removed xs (n + 1 - x)

theorem prefixBounds (xs : List Nat) (n : Nat) :
    removed xs n ≤ xs.sum ∧ min n xs.sum ≤ removed xs n := by
  induction xs generalizing n with
  | nil => simp [removed]
  | cons x xs ih =>
    cases n with
    | zero => simp [removed]
    | succ n =>
      have h := ih (n+1-x)
      simp only [removed, List.sum_cons]
      omega

theorem lastJob (xs : List Nat) (n c : Nat) (h : ∀ x ∈ xs, x ≤ c) :
    removed xs n ≤ n+c := by
  induction xs generalizing n with
  | nil => simp [removed]
  | cons x xs ih =>
    cases n with
    | zero => simp [removed]
    | succ n =>
      have hx := h x (.head _)
      have h' := ih (n+1-x) (fun z hz => h z (.tail _ hz))
      simp only [removed]
      by_cases hx' : x ≤ n+1
      · omega
      · have hd : n+1-x = 0 := by omega
        rw [hd]
        have h0 : removed xs 0 = 0 := by cases xs <;> simp [removed]
        omega

structure Interval where
  jobs : List Nat
  excess : Nat

structure State where
  raw : Nat
  added : Nat
  cut : Nat
  openBill : Nat

def step (s : State) (i : Interval) : State :=
  let debt := s.openBill + i.excess
  let r := removed i.jobs debt
  ⟨s.raw+i.jobs.sum, s.added+i.excess, s.cut+r, debt-r⟩

/- The raw prefix bound and the grid divisibility consequence are the two
   hypotheses on each new interval. -/
def admissible (cap q : Nat) : State → List Interval → Prop
  | _, [] => True
  | s, i :: rest =>
    s.raw + i.jobs.sum ≤ cap + (s.added + i.excess) ∧
    (0 < s.openBill+i.excess → ∀ x ∈ i.jobs, x ≤ q * (s.openBill+i.excess)) ∧
    admissible cap q (step s i) rest

def good (cap q : Nat) (s : State) : Prop :=
  s.cut ≤ s.raw ∧ s.raw ≤ cap+s.cut ∧ s.added ≤ s.cut+s.openBill ∧
  s.cut + (q+1)*s.openBill ≤ (q+1)*s.added

theorem oneStep (cap q : Nat) (s : State) (i : Interval) (hs : good cap q s)
    (hcap : s.raw + i.jobs.sum ≤ cap + (s.added+i.excess))
    (hgrid : 0 < s.openBill+i.excess → ∀ x ∈ i.jobs, x ≤ q*(s.openBill+i.excess)) :
    good cap q (step s i) := by
  let d := s.openBill+i.excess
  let r := removed i.jobs d
  change 0 < d → ∀ x ∈ i.jobs, x ≤ q*d at hgrid
  obtain ⟨hb, he⟩ := prefixBounds i.jobs d
  change r ≤ i.jobs.sum at hb
  change min d i.jobs.sum ≤ r at he
  have pay : r ≤ (q+1)*d := by
    by_cases hd : 0 < d
    · have h := lastJob i.jobs d (q*d) (hgrid hd)
      rw [Nat.add_mul, Nat.one_mul]
      change r ≤ d+q*d at h
      omega
    · have h0 : d = 0 := by omega
      unfold r
      rw [h0]
      cases i.jobs <;> simp [removed]
  have bill : r+(q+1)*(d-r) ≤ (q+1)*d := by
    by_cases hr : r ≤ d
    · have e : (q+1)*d = (q+1)*r+(q+1)*(d-r) :=
        calc
          _ = (q+1)*(r+(d-r)) := by rw [Nat.add_sub_of_le hr]
          _ = _ := Nat.mul_add _ _ _
      have hq : r ≤ (q+1)*r := by rw [Nat.add_mul, Nat.one_mul]; omega
      omega
    · have hz : d-r=0 := by omega
      rw [hz, Nat.mul_zero, Nat.add_zero]
      exact pay
  unfold good at hs
  unfold good
  change s.cut + r ≤ s.raw+i.jobs.sum ∧ s.raw+i.jobs.sum ≤ cap+(s.cut+r) ∧
    s.added+i.excess ≤ s.cut+r+(d-r) ∧
    s.cut+r+(q+1)*(d-r) ≤ (q+1)*(s.added+i.excess)
  have hd : d = s.openBill+i.excess := rfl
  rw [Nat.mul_add (q+1) s.added]
  have mul : (q+1)*d = (q+1)*s.openBill + (q+1)*i.excess := Nat.mul_add _ _ _
  rw [mul] at bill
  omega

theorem allSteps (cap q : Nat) (s : State) (is : List Interval)
    (hs : good cap q s) (ha : admissible cap q s is) :
    good cap q (is.foldl step s) := by
  induction is generalizing s with
  | nil => exact hs
  | cons i is ih =>
    simp only [admissible] at ha
    exact ih (step s i) (oneStep cap q s i hs ha.1 ha.2.1) ha.2.2

def initial (v : Nat) : State := ⟨v,0,0,0⟩

theorem retainedAndRemoved (cap q v : Nat) (is : List Interval)
    (hv : v ≤ cap) (ha : admissible cap q (initial v) is) :
    let s := is.foldl step (initial v)
    s.raw-s.cut ≤ cap ∧ s.cut ≤ (q+1)*s.added := by
  have ho : good cap q (initial v) := by simp [initial, good, hv]
  have hs := allSteps cap q (initial v) is ho ha
  unfold good at hs
  dsimp only
  omega

#print axioms prefixBounds
#print axioms lastJob
#print axioms oneStep
#print axioms allSteps
#print axioms retainedAndRemoved

end StudyStepwise
