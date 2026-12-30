import Std

/-! Three discrete steps of the periodic scheduling proof. The first
    two reduce modular activities to a list of allowed phase differences.
    The third verifies the count of witness edges on an ancestor chain. -/
namespace StudyTimetable

theorem gap (T r a b : Int) (hr : 0 ≤ r) (hu : r < T)
    (ha : 0 ≤ a) (hb : b < T) :
    (∃ k : Int, b ≤ r + k*T ∧ r + k*T ≤ a + T) ↔ (r ≤ a ∨ b ≤ r) := by
  constructor
  · rintro ⟨k,hlo,hhi⟩
    by_cases hk : k ≤ 0
    · have h := Int.mul_nonneg (show 0 ≤ -k by omega) (show 0 ≤ T by omega)
      grind
    · have h := Int.mul_nonneg (show 0 ≤ k-1 by omega) (show 0 ≤ T by omega)
      grind
  · intro h
    rcases h with left | right
    · exact ⟨1,by grind,by grind⟩
    · exact ⟨0,by grind,by grind⟩

def test (r a : Int) : List Int → Prop
  | [] => r ≤ a
  | b::l => (r ≤ a ∨ b ≤ r) ∧ test r b l

def asc (a : Int) : List Int → Prop
  | [] => True
  | b::l => a ≤ b ∧ asc b l

theorem choices (l : List Int) (r a : Int) (lo : a ≤ r)
    (ord : asc a l) : test r a l ↔ r ∈ a::l := by
  induction l generalizing a with
  | nil =>
    simp only [test,List.mem_singleton]
    omega
  | cons b l ih =>
    simp only [asc] at ord
    rcases ord with ⟨ab,hl⟩
    have head : ∀ x ∈ l, b ≤ x := by
      clear ih ab lo
      induction l generalizing b with
      | nil => simp
      | cons d rest hi =>
        simp only [asc] at hl
        have q := hi d hl.2
        simp only [List.mem_cons]
        grind
    have small : ∀ (v : List Int) (c : Int), asc c v → r ≤ c → test r c v := by
      intro v
      induction v with
      | nil => simp [test]
      | cons d rest hi =>
        intro c o w
        simp only [asc] at o
        exact ⟨Or.inl w,hi d o.2 (by omega)⟩
    simp only [test,List.mem_cons]
    by_cases hr : b ≤ r
    · have h := ih b hr hl
      simp only [List.mem_cons] at h
      grind
    · have q := small l b hl (by omega)
      have no : r ∉ l := fun m => hr (head r m)
      grind

-- h children of the chain below the root. Paths are charged in reverse
-- depth order, so the first one can have at most 2^r+1 edges.
def budget (r : Nat) : Nat → Nat
  | 0 => 0
  | h+1 => 2^r + 1 + budget (r+1) h

theorem total (h r : Nat) : budget r h + 2^r = 2^(r+h)+h := by
  induction h generalizing r with
  | zero => simp [budget]
  | succ h ih =>
    have step := ih (r+1)
    rw [show r+1+h=r+(h+1) by omega, Nat.pow_succ] at step
    rw [budget]
    omega

#print axioms gap
#print axioms choices
#print axioms total
end StudyTimetable
