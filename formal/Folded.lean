import Std
namespace StudyFolded
set_option maxHeartbeats 12000000
set_option maxRecDepth 10000

/- Four by four symmetric matrix at A = 2, B = 3, C = 4.
   Each vector lists coefficients in the order a,b,c,d,e,t. -/
abbrev Lin := List Int

def entries : List (List Lin) :=
  let a : Lin := [1,0,0,0,0,1]
  let b : Lin := [0,1,0,0,0,1]
  let c : Lin := [0,0,1,0,0,1]
  let d : Lin := [0,0,0,1,0,1]
  let e : Lin := [0,0,0,0,1,1]
  let t : Lin := [0,0,0,0,0,1]
  [[a,t,d,c],[t,[2,0,0,0,0,1],[0,0,4,0,0,1],e],
    [d,[0,0,4,0,0,1],b,t],[c,e,t,[0,3,0,0,0,1]]]

abbrev Pair := Nat × Nat
def axes : List Pair := [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
def grid : List Pair :=
  (List.range 6).flatMap fun i =>
    ((List.range 6).filter (fun j => i ≤ j)).map (fun j => (i,j))

def prodCoeff (v w : Lin) (h : Pair) : Int :=
  v[h.1]! * w[h.2]! + (if h.1 == h.2 then 0 else v[h.2]! * w[h.1]!)

def row (r : Pair) : Lin :=
  let (i,j) := axes[r.1]!
  let (k,l) := axes[r.2]!
  (grid.erase (5,5)).map fun h =>
    prodCoeff entries[i]![k]! entries[j]![l]! h -
      prodCoeff entries[i]![l]! entries[j]![k]! h

def square : List Lin := (grid.erase (2,3)).map row

def inverse : List (List Int) := [
  [3, 3, 0, 0, 1, 0, 0, 3, 3, 2, 4, 1, 2, 0, 1, 2, 0, 0, 2, 0],
  [0, 1, 0, 0, 2, 0, 0, 3, 3, 0, 2, 1, 3, 0, 4, 3, 0, 0, 1, 0],
  [0, 2, 0, 0, 1, 0, 0, 3, 3, 0, 3, 0, 1, 0, 0, 1, 0, 0, 4, 0],
  [0, 2, 0, 2, 4, 0, 0, 2, 2, 2, 3, 1, 0, 0, 1, 0, 0, 0, 4, 0],
  [0, 2, 1, 0, 4, 0, 0, 0, 0, 4, 2, 2, 2, 0, 2, 2, 0, 0, 1, 0],
  [0, 3, 0, 0, 1, 0, 0, 3, 3, 2, 4, 1, 2, 0, 1, 2, 0, 0, 2, 0],
  [0, 3, 0, 0, 1, 0, 0, 3, 3, 3, 4, 4, 2, 0, 4, 2, 0, 0, 2, 2],
  [0, 3, 0, 0, 1, 0, 0, 2, 2, 0, 2, 0, 1, 0, 0, 1, 0, 0, 4, 0],
  [0, 2, 0, 0, 4, 0, 0, 4, 4, 3, 3, 4, 0, 2, 4, 0, 0, 0, 4, 0],
  [0, 3, 0, 0, 1, 0, 0, 0, 0, 4, 3, 2, 4, 0, 2, 4, 4, 0, 4, 0],
  [0, 4, 0, 0, 3, 0, 0, 4, 4, 4, 2, 2, 1, 0, 2, 1, 0, 0, 1, 0],
  [0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  [0, 3, 0, 0, 1, 0, 0, 2, 3, 0, 3, 0, 1, 0, 0, 1, 0, 0, 4, 0],
  [0, 4, 0, 0, 3, 0, 0, 1, 1, 0, 1, 0, 2, 0, 0, 3, 0, 0, 3, 0],
  [0, 4, 0, 0, 3, 0, 0, 2, 2, 4, 3, 2, 2, 0, 2, 2, 0, 0, 4, 0],
  [0, 1, 0, 0, 2, 0, 4, 4, 4, 0, 2, 1, 3, 0, 4, 3, 0, 0, 1, 0],
  [0, 0, 0, 0, 0, 1, 0, 3, 3, 3, 0, 2, 3, 0, 2, 3, 0, 0, 0, 0],
  [0, 1, 0, 0, 2, 0, 0, 3, 3, 3, 3, 4, 4, 0, 4, 4, 0, 0, 4, 0],
  [0, 1, 0, 0, 2, 0, 0, 3, 3, 0, 2, 1, 4, 0, 4, 4, 0, 4, 1, 0],
  [0, 4, 0, 0, 3, 0, 0, 4, 4, 3, 2, 4, 3, 0, 4, 3, 0, 0, 1, 0]]

def check (cols : List Lin) (inv : List Lin) : Bool :=
  cols.length == 20 && inv.length == 20 &&
  (List.range 20).all (fun i =>
    (List.range 20).all (fun j =>
      (List.zipWith (· * ·) inv[i]! cols[j]!).sum % 5 ==
        (if i == j then 1 else 0)))

theorem localRank : check ((List.range 20).map (fun j => square.map (fun r => r[j]!))) inverse = true := by
  decide +kernel

#print axioms localRank

/- If the full sum of the doubled errors is zero, each rejected
   partner costs at most 2E, and each accepted one adds at most 2D. -/
theorem contraction (d k E D keep drop extra : Int)
    (hk : 2*d ≤ 3*k) (he : 0 ≤ E)
    (hz : keep + drop = 0)
    (hu : -2*(d-k)*E ≤ drop) (hl : drop ≤ 2*(d-k)*E)
    (hv : -2*k*D ≤ extra) (hw : extra ≤ 2*k*D) :
    -(k*E + 2*k*D) ≤ keep + extra ∧ keep + extra ≤ k*E + 2*k*D := by
  have h : 2*(d-k)*E ≤ k*E := Int.mul_le_mul_of_nonneg_right (by omega) he
  rw [Int.neg_mul, Int.neg_mul] at hu
  rw [Int.neg_mul, Int.neg_mul] at hv
  omega

#print axioms contraction
/- Two partners per start cancel their middle pair of even errors.
   With 7/8 retained, the true error term in the doubled sum costs
   at most (10/7)kE, before dividing by 2k. -/
theorem pairedBound (L k E keep drop : Int)
    (hk : 7*L ≤ 4*k) (he : 0 ≤ E)
    (ht : keep + drop ≤ 2*L*E)
    (hr : -(2*(2*L-k)*E) ≤ drop) :
    7*keep ≤ 10*(k*E) := by
  have h : 7*L*E ≤ 4*k*E := Int.mul_le_mul_of_nonneg_right hk he
  rw [Int.mul_assoc, Int.mul_assoc 4] at h
  rw [Int.mul_assoc] at ht
  rw [Int.mul_assoc, Int.sub_mul, Int.mul_assoc] at hr
  omega

#print axioms pairedBound
end StudyFolded
