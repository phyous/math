import Std

namespace StudyForecast

/- Within one class h is a list of threshold times in integer ticks.
   Copy k (indexed from 0) has floor(tail/r) slots for its upper tail. -/
def tailCount (r m k : Nat) : List Nat → Nat
  | [] => 0
  | a :: xs => (if k*m < r*a then 1 else 0) + tailCount r m k xs

def raw (r m : Nat) (h : List Nat) : Nat → Nat
  | 0 => 0
  | k+1 => raw r m h k + tailCount r m k h

def neighbors (r m : Nat) (h : List Nat) : Nat → Nat
  | 0 => 0
  | k+1 => neighbors r m h k + tailCount r m k h / r

def hits (m t : Nat) : Nat → Nat
  | 0 => 0
  | k+1 => hits m t k + (if k*m < t then 1 else 0)

theorem reach (m t k : Nat) : min t (k*m) ≤ m * hits m t k := by
  induction k with
  | zero => simp [hits]
  | succ k ih =>
    rw [hits, Nat.succ_mul, Nat.mul_add]
    split <;> simp only [Nat.mul_one, Nat.mul_zero] <;> omega

theorem rowSum (r m a : Nat) (h : List Nat) (k : Nat) :
    raw r m (a::h) k = hits m (r*a) k + raw r m h k := by
  induction k with
  | zero => simp [raw, hits]
  | succ k ih =>
    simp only [raw, hits, tailCount, ih]
    omega

theorem beforeRounding (r m : Nat) (h : List Nat) (hh : ∀ a ∈ h, a ≤ m) :
    r*h.sum ≤ m*raw r m h r := by
  induction h with
  | nil => simp
  | cons a h ih =>
    have hm := Nat.mul_le_mul_left r (hh a (.head h))
    have ha := reach m (r*a) r
    rw [Nat.min_eq_left hm] at ha
    have hr := ih (fun x hx => hh x (.tail _ hx))
    rw [List.sum_cons, Nat.mul_add, rowSum, Nat.mul_add]
    omega

theorem roundingCost (r m : Nat) (h : List Nat) (k : Nat) (hr : r > 0) :
    raw r m h k ≤ r*neighbors r m h k + k*(r-1) := by
  induction k with
  | zero => simp [raw, neighbors]
  | succ k ih =>
    have hd := Nat.mod_add_div (tailCount r m k h) r
    have hm := Nat.mod_lt (tailCount r m k h) hr
    rw [raw, neighbors, Nat.mul_add, Nat.succ_mul]
    omega

/- Formula (19), in the slightly stronger form with r-1 replacing r. -/
theorem releasedHall (r m : Nat) (h : List Nat) (hr : r > 0)
    (hh : ∀ a ∈ h, a ≤ m) :
    h.sum ≤ m * (neighbors r m h r + (r-1)) := by
  have h1 := beforeRounding r m h hh
  have h2 := Nat.mul_le_mul_left m (roundingCost r m h r hr)
  rw [← Nat.mul_add, Nat.mul_left_comm] at h2
  exact Nat.le_of_mul_le_mul_left (Nat.le_trans h1 h2) hr

/- The low digit of a vanishing signed difference with no carry. -/
theorem noCarry (T a b : Int) (lo : -T < a) (hi : a < T)
    (hz : a + T*b = 0) : a = 0 ∧ b = 0 := by
  have hp : 0 < T := by omega
  by_cases hb : b = 0
  · simp [hb] at hz
    exact ⟨hz, hb⟩
  by_cases hb' : 1 ≤ b
  · have hm := Int.mul_le_mul_of_nonneg_left hb' (show 0 ≤ T by omega)
    rw [Int.mul_one] at hm
    omega
  · have hm := Int.mul_le_mul_of_nonneg_left (show b ≤ -1 by omega)
      (show 0 ≤ T by omega)
    simp at hm
    omega

/- In the first anchor bin let A,C count the cubic types, B,D the
   quadratic types, E,G the keys T,T+1. The activation parameter t
   shifts the total number of A items from a to a+t. -/
theorem keyDecision (T N a t A B C D E G : Int)
    (hb : 0 ≤ B) (hd : 0 ≤ D)
    (ha : A ≤ a+t) (hc : C ≤ N-a-t)
    (h0 : -T < A-B+G-a-1 ∧ A-B+G-a-1 < T)
    (h1 : -T < E+G-1 ∧ E+G-1 < T)
    (h2 : B+D < T)
    (fill : A*(T^3+1) + C*T^3 + B*(T^2-1) + D*T^2 +
      E*T + G*(T+1) = N*T^3+a+T+1) :
    A = a+t ∧ C = N-a-t ∧ B = 0 ∧ D = 0 ∧ E = t ∧ G = 1-t := by
  have h : (A-B+G-a-1)+T*((E+G-1)+T*((B+D)+T*(A+C-N))) = 0 := by
    grind
  obtain ⟨e0, h⟩ := noCarry _ _ _ h0.1 h0.2 h
  obtain ⟨e1, h⟩ := noCarry _ _ _ h1.1 h1.2 h
  obtain ⟨e2, e3⟩ := noCarry _ _ _ (by omega) h2 h
  omega

#print axioms reach
#print axioms rowSum
#print axioms beforeRounding
#print axioms roundingCost
#print axioms releasedHall
#print axioms noCarry
#print axioms keyDecision
end StudyForecast
