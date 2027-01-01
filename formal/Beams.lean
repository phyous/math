import Std

namespace StudyBeams

def total : Nat → (Nat → Rat) → Rat
  | 0, _ => 0
  | n+1, f => total n f + f n

theorem add_totals (n : Nat) (f g : Nat → Rat) :
    total n (fun i => f i + g i) = total n f + total n g := by
  induction n with
  | zero => simp [total]; grind
  | succ n ih => simp only [total, ih]; grind

theorem scale_total (n : Nat) (a : Rat) (f : Nat → Rat) :
    total n (fun i => f i * a) = total n f * a := by
  induction n with
  | zero => simp [total]
  | succ n ih => simp only [total, ih]; grind

theorem swap_totals (n m : Nat) (f : Nat → Nat → Rat) :
    total n (fun i => total m (fun j => f i j)) =
    total m (fun j => total n (fun i => f i j)) := by
  induction n with
  | zero =>
    have h : total m (fun _ => 0) = 0 := by
      induction m with
      | zero => rfl
      | succ m ih => simp [total,ih]; grind
    simp [total,h]
  | succ n ih =>
    simp only [total, ih, add_totals]

theorem monotone_total (n : Nat) (f g : Nat → Rat)
    (le : ∀ i, i < n → f i ≤ g i) : total n f ≤ total n g := by
  induction n with
  | zero => simp [total]
  | succ n ih =>
    have a := ih (fun i h => le i (by omega))
    have b := le n (by omega)
    simp only [total]
    grind

/-- Weighted test against (21) in an arbitrary finite analogue of (22).
    K includes h, the row factor a and the quadrature normalizations. -/
theorem finite_adjoint (n : Nat) (v F : Nat → Rat) (K : Nat → Nat → Rat)
    (dual : ∀ j, j < n → F j + total n (fun i => F i * K i j) = 1) :
    total n (fun i => F i * (v i + total n (fun j => K i j * v j))) =
      total n v := by
  let A := fun i j => F i * K i j * v j
  let P (i : Nat) := F i * v i
  have h1 : (fun i => F i * (v i + total n (fun j => K i j * v j))) =
            (fun i => P i + total n (A i)) := by
    funext i
    have hs : A i = (fun j => (K i j * v j) * F i) := by
      funext j; dsimp [A]; grind
    rw [hs, scale_total]
    dsimp [P]
    grind
  rw [h1, add_totals, swap_totals, ← add_totals]
  have helper (m : Nat) (f g : Nat → Rat) (h : ∀ j, j < m → f j = g j) :
      total m f = total m g := by
    have l := monotone_total m f g (fun j hj => by rw [h j hj]; grind)
    have u := monotone_total m g f (fun j hj => by rw [h j hj]; grind)
    grind
  apply helper
  intro j hj
  dsimp only [P, A]
  rw [scale_total]
  have h := congrArg (fun r : Rat => r * v j) (dual j hj)
  grind

/-- The variance bound, before division by 1-theta. -/
theorem variance (V D t : Rat)
    (a : (1-t)*V ≤ D) (b : D^2 ≤ (1-D)*t*V)
    (u : 0 ≤ t) (w : 0 ≤ 1-D) (h : 0 ≤ 1-t) :
    (1-t)*V ≤ D ∧ D ≤ t := by
  refine ⟨a, ?_⟩
  have ha := Rat.mul_le_mul_of_nonneg_left a (Rat.mul_nonneg w u)
  have hb := Rat.mul_le_mul_of_nonneg_left b h
  by_cases hn : 0 < D
  · by_cases hy : t < D
    · have hc := Rat.mul_lt_mul_of_pos_right hy hn
      grind
    · grind
  · grind

/-- Eliminate the dipole term in the test for a first zero. -/
theorem dipole (x t y M b : Rat) (h : y=t*M) :
    (1+y/3)*(1+2*x)*b-2*M*x*(1+t*b/3) =
      (1+y/3)*M+(b-M)*(1+y/3+2*x) := by grind

/-- The endpoint comparison after integrating the negative part. -/
theorem no_zero (y : Rat) (lo : 0 ≤ y) (hi : y ≤ 19/20) :
    5/9*y*(1+y)*(1-y/3)^2 < 8*(1+y/3)*(1-y) := by
  let r := 19/20-y
  have r0 : 0 ≤ r := by dsimp [r]; grind
  have r1 : r ≤ 1 := by dsimp [r]; grind
  have a := Rat.mul_le_mul_of_nonneg_left r1 r0
  have b := Rat.mul_le_mul_of_nonneg_left a r0
  have c := Rat.mul_le_mul_of_nonneg_left b r0
  dsimp [r] at *
  grind


/-- The uniform solution and the polar atoms have total mass one. -/
theorem mixture (a eta beta : Rat)
    (law : 2*a + eta*(2*a-beta)^2 = 1) :
    1 - 2*a = eta*(2*a-beta)^2 := by
  grind

/-- Supporting-line error for the active part of the cost. -/
theorem linearization (a eta beta x : Rat) :
    eta*(2*a-beta)^2 - eta*(2*(a-x)-beta)^2 =
      4*eta*(2*a-beta)*x-4*eta*x^2 := by
  grind

/-- Polynomial form of (24), cleared of powers of p. -/
theorem parabola (y b eta p : Rat) (law : 4*eta*b^2=1+2*b) :
    p^2-4*eta*y^2+2*b*p^2 = -4*eta*(y+b*p)*(y-b*p) := by
  have h := congrArg (fun r : Rat => r * p^2) law
  grind

theorem coercive (u s : Rat) (u0 : 0 ≤ u) (s0 : -1 ≤ s) :
    2*u/3 ≤ u+s*u/3 ∧ 0 ≤ u+2*s*u/3 := by
  have h := Rat.mul_le_mul_of_nonneg_right s0 u0
  grind

/-- Product-rule identity for the modified oscillator energy, equation (26). -/
theorem corrected_derivative (h dh a b E Z : Rat) :
    -h*(a+2*b)-dh*Z/4-h*(2*E-4*a-5*b)/4+h*(E-h*Z/4)/2 =
       -(3*h/4)*b-(dh/4+h^2/8)*Z := by
  grind

/-- The sign of the correction at the equator. -/
theorem jump (j v d : Rat) (err : -j/2 < d)
    (phase : j/2 ≤ v) : 0 < d+v := by grind

#print axioms add_totals
#print axioms scale_total
#print axioms swap_totals
#print axioms monotone_total
#print axioms finite_adjoint
#print axioms variance
#print axioms dipole
#print axioms no_zero
#print axioms mixture
#print axioms linearization
#print axioms parabola
#print axioms coercive
#print axioms corrected_derivative
#print axioms jump


open Lean.Grind Lean.Grind.OrderedRing

-- x is twice the potential at the equator. The sharp aperture test
-- follows from its three linear bounds.
theorem threshold (b c : Rat) :
    (∃ x : Rat, 2*c-1 ≤ x ∧ x ≤ b ∧ c^2-b*(1-c^2) ≤ x) ↔
    (2*c-1 ≤ b ∧ c^2 ≤ b*(2-c^2)) := by
  constructor
  · rintro ⟨x,_,_,_⟩
    grind
  · intro h
    exact ⟨b,by grind,by grind,by grind⟩

theorem exterior_law (c b k : Rat) (matchVal : k*(1-c)^2 = c^2-b) :
    (1-k)*(1-c)+(c+k*(1-c))=1 ∧
    (1-k)*(1-c)*(1+c)+2*(c+k*(1-c))*c-1=b := by grind

theorem interior_mismatch (x c b : Rat)
    (hx : x^2 ≤ c^2) (h : b*(2-c^2) ≥ c^2) (hb : 0 ≤ b) (h1 : b ≤ 1) :
    -b*(1-x^2) ≤ b-x^2 ∧ b-x^2 ≤ b*(1-x^2) := by
  have h2 := mul_le_mul_of_nonneg_right hx (show 0 ≤ 1+b by grind)
  have h3 := mul_le_mul_of_nonneg_right h1 (show 0 ≤ x^2 from sq_nonneg)
  grind

theorem exterior_mismatch (x c b k : Rat) (hd : c < 1)
    (hx : c ≤ x) (hx' : x ≤ 1) (hb : 0 ≤ b) (hk : 0 ≤ k)
    (edge : k*(1-c)^2 ≤ b*(1-c^2)) :
    k*(1-x)^2 ≤ b*(1-x^2) := by
  have h : k*(1-c) ≤ b*(1+c) := by
    apply Classical.byContradiction
    intro hh
    have m := mul_pos (show 0 < k*(1-c)-b*(1+c) by grind) (show 0 < 1-c by grind)
    grind
  have m := mul_le_mul_of_nonneg_left hx hk
  have n := mul_le_mul_of_nonneg_left hx hb
  have f := mul_le_mul_of_nonneg_right
    (show k*(1-x) ≤ b*(1+x) by grind) (show 0 ≤ 1-x by grind)
  grind

#print axioms threshold
#print axioms exterior_law
#print axioms interior_mismatch
#print axioms exterior_mismatch

end StudyBeams
