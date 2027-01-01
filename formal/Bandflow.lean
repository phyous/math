import Std
namespace StudyBandflow
set_option maxHeartbeats 1000000

-- Upper bound in (11) for ordinary and capped powers,
-- using sqrt(m*n) ≤ max(m,n) = u.  a,b are the cutoff values.
theorem differences {u a b l : Nat} (A : a ≤ u) (B : b ≤ u)
    (gap : a ≤ b + l) (s : Nat) :
    a^s * u ≤ b^s * u + s*l*u^s := by
  induction s with
  | zero => simp
  | succ s ih =>
    calc
      a^(s+1) * u = (a^s * u)*a := by rw [Nat.pow_succ]; grind
      _ ≤ (b^s*u + s*l*u^s)*a := Nat.mul_le_mul_right _ ih
      _ = b^s*u*a + s*l*u^s*a := by rw [Nat.add_mul]
      _ ≤ b^s*u*(b+l) + s*l*u^s*u := Nat.add_le_add
        (Nat.mul_le_mul_left _ gap) (Nat.mul_le_mul_left _ A)
      _ = b^s*u*b + s*l*u^s*u + b^s*u*l := by grind
      _ ≤ b^s*u*b + s*l*u^s*u + u^s*u*l :=
        Nat.add_le_add_left (Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _ (Nat.pow_le_pow_left B s))) _
      _ = b^(s+1)*u + (s+1)*l*u^(s+1) := by rw [Nat.pow_succ, Nat.pow_succ]; grind

theorem capped {m n l : Nat} (hm : 1 ≤ m)
    (hi : n ≤ m+l) (R s : Nat) :
    (min n R)^s * max n m ≤ (min m R)^s * max n m +
      s*l*(l+1)^s*m^s := by
  have hnl : max n m ≤ (l+1)*m := by
    have hin : l ≤ l*m := by
      simpa using Nat.mul_le_mul_left l hm
    rw [Nat.add_mul, Nat.one_mul]
    omega
  have h := differences (u := max n m) (a := min n R) (b := min m R)
    (l := l) (by omega) (by omega) (by omega) s
  refine Nat.le_trans h ?_
  rw [Nat.mul_assoc (s*l), ← Nat.mul_pow]
  exact Nat.add_le_add_left (Nat.mul_le_mul_left _ (Nat.pow_le_pow_left hnl s)) _

-- Reverse direction, still measured relative to the input m^s.
theorem reverse_capped {m n l : Nat} (hm : 1 ≤ m)
    (lo : m ≤ n+l) (hi : n ≤ m+l) (R s : Nat) :
    (min m R)^s * max n m ≤ (min n R)^s * max n m +
      s*l*(l+1)^s*m^s := by
  have hnl : max n m ≤ (l+1)*m := by
    have hin : l ≤ l*m := by
      simpa using Nat.mul_le_mul_left l hm
    rw [Nat.add_mul, Nat.one_mul]
    omega
  have h := differences (u := max n m) (a := min m R) (b := min n R)
    (l := l) (by omega) (by omega) (by omega) s
  refine Nat.le_trans h ?_
  rw [Nat.mul_assoc (s*l), ← Nat.mul_pow]
  exact Nat.add_le_add_left (Nat.mul_le_mul_left _ (Nat.pow_le_pow_left hnl s)) _

-- Dipole exponent of a physical spin configuration.  Sites start at 0.
def charge : List Int → Int
  | [] => 0
  | x::xs => x + charge xs

def moment : List Int → Int
  | [] => 0
  | _::xs => moment xs + charge xs

theorem charge_cat (xs ys : List Int) :
    charge (xs++ys) = charge xs + charge ys := by
  induction xs with
  | nil => simp [charge]
  | cons x l ih => simp [charge, ih]; omega

theorem moment_cat (xs ys : List Int) :
    moment (xs++ys) = moment xs + moment ys + (xs.length:Int)*charge ys := by
  induction xs with
  | nil => simp [moment]
  | cons x l ih => simp [moment, charge_cat, ih]; grind

theorem translated (xs : List Int) (x : Int) :
    moment (x::xs) - moment (xs++[x]) =
      charge (x::xs) - ((xs.length:Int)+1)*x := by
  rw [moment_cat]
  simp [charge,moment]
  grind

theorem interior (a b : List Int) (x y : Int) :
    moment (a++(x+1)::(y-1)::b) - moment (a++x::y::b) = -1 := by
  rw [moment_cat, moment_cat]
  simp [charge, moment]
  grind

theorem seam (a : List Int) (x y : Int) :
    moment ((y-1)::(a++[x+1])) - moment (y::(a++[x])) =
      ((a.length:Int)+2)-1 := by
  simp [moment, charge_cat, moment_cat, charge]
  grind

#print axioms differences
#print axioms capped
#print axioms reverse_capped
#print axioms charge_cat
#print axioms moment_cat
#print axioms translated
#print axioms interior
#print axioms seam
end StudyBandflow
