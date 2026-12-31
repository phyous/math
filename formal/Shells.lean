import Std

/-! Nonvanishing of the exact local factors in the square-class argument.
    The geometric reduction and the finite coefficient table are external. -/
namespace StudyShells
set_option maxHeartbeats 1000000

def U (b d : Int) : Nat → Int
  | 0 => 0
  | 1 => 1
  | n+2 => b * U b d (n+1) - d * U b d n

private theorem recU (b d : Int) (n : Nat) :
    U b d (n+2) = b * U b d (n+1) - d * U b d n := by rw [U]

theorem doubleStep (b d : Int) (n : Nat) :
    U b d (2*n+1) = U b d (n+1)^2 - d * U b d n ^ 2 ∧
    U b d (2*n+2) = U b d (n+1) * (b * U b d (n+1) - 2*d*U b d n) := by
  induction n with
  | zero => simp [U]
  | succ n ih =>
    rw [show 2*(n+1) = 2*n+2 by omega]
    rw [recU b d (2*n+2), recU b d (2*n+1), recU b d n]
    rw [ih.2, ih.1]
    constructor <;> grind

theorem parity (b d : Int) (hb : b%2 = 0) (hd : d%2 = 1) (n : Nat) :
    U b d (2*n+1)%2 = 1 ∧ b ∣ U b d (2*n) := by
  induction n with
  | zero => simp [U]
  | succ n ih =>
    rw [show 2*(n+1) = 2*n+2 by omega]
    constructor
    · rw [recU b d (2*n+1), Int.sub_emod, Int.mul_emod, hb,
          Int.mul_emod d, hd, ih.1]
      simp
    · rw [recU b d (2*n)]
      exact Int.dvd_sub (Int.dvd_mul_right _ _) (Int.dvd_mul_of_dvd_right ih.2)

theorem ramified (b d : Int) (hb : b%2 = 0) (hd : d%2 = 1) (nz : b ≠ 0)
    (m : Nat) (hm : m > 0) : U b d m ≠ 0 := by
  induction m using Nat.strongRecOn with
  | ind m smaller =>
    by_cases odd : m%2 = 1
    · have t := (parity b d hb hd (m/2)).1
      rw [show 2*(m/2)+1 = m by omega] at t
      omega
    · let n := m/2-1
      have eq : m = 2*n+2 := by unfold n; omega
      have ok := smaller (n+1) (by omega) (by omega)
      rw [eq, (doubleStep b d n).2]
      apply Int.mul_ne_zero ok
      intro broken
      let k := n/2
      obtain ⟨hodd, witness, heven⟩ := parity b d hb hd k
      by_cases hn : n%2 = 0
      · rw [show n = 2*k by unfold k; omega, heven] at broken
        have z : b * (U b d (2*k+1) - 2*d*witness) = 0 := by grind
        have := (Int.mul_eq_zero.mp z).resolve_left nz
        have even : U b d (2*k+1) = 2*(d*witness) := by grind
        omega
      · rw [show n = 2*k+1 by unfold k; omega] at broken
        obtain ⟨v,hv⟩ := (parity b d hb hd (k+1)).2
        rw [show 2*(k+1) = 2*k+1+1 by omega] at hv
        rw [hv] at broken
        have z : (b/2) * (b*v) = d * U b d (2*k+1) := by
          have e : b = 2*(b/2) := by omega
          have t : 2*((b/2) * (b*v)) = 2*(d * U b d (2*k+1)) := by grind
          omega
        have lhs : ((b/2) * (b*v))%2 = 0 := by
          rw [Int.mul_emod, Int.mul_emod b, hb]; simp
        rw [z, Int.mul_emod, hd, hodd] at lhs
        contradiction

theorem coprime (b d r : Int) (hb : b%2 = 0) (hd : d%2 = 1) (hr : r%2 = 1)
    (m : Nat) : U b d (m+1) - r * U b d m ≠ 0 := by
  let k := m/2
  have h1 := (parity b d hb hd k).1
  have hev (t : Nat) : U b d (2*t)%2 = 0 := by
    obtain ⟨u,hu⟩ := (parity b d hb hd t).2
    rw [hu, Int.mul_emod, hb]; simp
  intro h
  have z := Int.sub_eq_zero.mp h
  by_cases even : m%2 = 0
  · rw [show m = 2*k by unfold k; omega] at z
    rw [z, Int.mul_emod, hev] at h1; simp at h1
  · rw [show m = 2*k+1 by unfold k; omega] at z
    have h2 := hev (k+1)
    rw [show 2*(k+1) = 2*k+1+1 by omega, z, Int.mul_emod, hr, h1] at h2
    contradiction

#print axioms doubleStep
#print axioms parity
#print axioms ramified
#print axioms coprime
end StudyShells
