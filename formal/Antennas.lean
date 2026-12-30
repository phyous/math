import Std
/-! The four concrete 20-receiver layouts in the census.
The positive witness can be checked without trusting the enumeration code.
No claim here about optimality, uniqueness, or device performance. -/
namespace Antennas
set_option maxRecDepth 4096
set_option maxHeartbeats 8000000

def layouts : List (List Nat) :=
  [[0,1,2,3,4,10,12,14,21,29,36,43,48,51,56,61,66,67,71,72],
   [0,1,2,3,6,7,12,13,19,26,33,40,47,54,61,62,69,70,71,72],
   [0,1,2,3,10,12,13,15,41,43,45,47,49,51,63,64,67,68,71,72],
   [0,1,2,4,5,8,13,16,20,27,34,41,48,55,61,62,65,70,71,72]]

def ok (a : List Nat) : Bool :=
  a.length == 20 && decide a.Nodup && a.all (· ≤ 72) &&
  a.all fun r => r == 0 || r == 72 ||
    (List.range 72).all fun d =>
      a.any fun x => x != r && x+d+1 != r && a.contains (x+d+1)

theorem census : layouts.all ok = true := by decide +kernel

theorem robust (a : List Nat) (ha : a ∈ layouts) (r gap : Nat)
    (hr : r ∈ a) (h0 : r ≠ 0) (h72 : r ≠ 72)
    (g : 1 ≤ gap) (bound : gap ≤ 72) :
    ∃ x ∈ a, x + gap ∈ a ∧ x ≠ r ∧ x + gap ≠ r := by
  have h := List.all_eq_true.mp census a ha
  simp only [ok, Bool.and_eq_true, List.all_eq_true] at h
  have h' := h.2 r hr
  simp [h0,h72] at h'
  obtain ⟨x,hx,hx1,hx2⟩ := h' (gap-1) (by omega)
  have eq : x+(gap-1)+1=x+gap := by omega
  exact ⟨x,hx,eq ▸ hx2,hx1.1,eq ▸ hx1.2⟩
#print axioms census
#print axioms robust
end Antennas
