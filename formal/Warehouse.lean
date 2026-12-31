import Std

namespace StudyWarehouse

/- The helper tracks the cost of adding two copies of each extra
support element. All quantities are rational. -/
def doubled : List Rat → Rat
  | [] => 0
  | c :: cs => 2 * c + doubled cs

theorem augmentation (cs : List Rat) (cap : Rat) (h : ∀ c ∈ cs, c ≤ cap) :
    doubled cs ≤ 2 * (cs.length : Rat) * cap := by
  induction cs with
  | nil => simp [doubled]
  | cons c cs ih =>
    have H := h c (by simp)
    have J := ih (by intro x hx; exact h x (by simp [hx]))
    simp only [doubled, List.length_cons]
    grind

theorem budget (opt base B L cap eps d : Rat) (extra : List Rat)
    (hop : 0 ≤ opt) (hcap : 0 ≤ cap) (hd : 0 ≤ d) (hL : 0 < L)
    (hy : base ≤ opt) (hb : B ≤ 2*opt) (hp : cap*L ≤ 2*B)
    (hs : (extra.length : Rat) ≤ d) (ha : ∀ c ∈ extra, c ≤ cap)
    (he : 8*d ≤ eps*L) :
    base + doubled extra ≤ (1+eps)*opt := by
  have J := augmentation extra cap ha
  have K := Rat.mul_le_mul_of_nonneg_right hs hcap
  have M := Rat.mul_le_mul_of_nonneg_right he hop
  have N := Rat.mul_le_mul_of_nonneg_left (show cap*L ≤ 4*opt by grind) hd
  have P := Rat.mul_le_mul_of_nonneg_right (show doubled extra ≤ 2*d*cap by grind)
    (show 0 ≤ L by grind)
  by_cases H : doubled extra ≤ eps*opt
  · grind
  have R := Rat.mul_lt_mul_of_pos_right (show eps*opt < doubled extra by grind) hL
  grind

theorem aisle_gap (n r D : Int) (hn : 1 ≤ n) (hr : 1 ≤ r) (hD : D = 8*(n+r)) :
    (4*r+1)*(n+r*(D+1)) < 4*r*(r+1)*D := by
  have J := Int.mul_pos (show 0 < 20*r-1 by omega) (show 0 < n+r by omega)
  subst D
  grind


/- A support is represented by its directed incidence relation, using both
   directions for an undirected edge. Only connectivity is needed here. -/
inductive Walk {V : Type} (E : V → V → Prop) (s : V) : V → Prop where
  | start : Walk E s s
  | step {x y : V} : Walk E s x → E x y → Walk E s y

theorem liftWalk {V : Type} {P Q : V → V → Prop} {s x : V}
    (sub : ∀ u v, P u v → Q u v) (w : Walk P s x) : Walk Q s x := by
  induction w with
  | start => exact .start
  | step _ e ih => exact .step ih (sub _ _ e)

-- Each indexed route is a complete substitution (the unchanged base
-- is also included). Every endpoint of their union reaches the depot.
theorem commonDepot {V I : Type} (s : V) (E : I → V → V → Prop)
    (connected : ∀ i u v, E i u v → Walk (E i) s u)
    (U : V → V → Prop) (support : ∀ u v, U u v ↔ ∃ i, E i u v)
    (x y : V) (edge : U x y) : Walk U s x := by
  obtain ⟨i, hi⟩ := (support x y).mp edge
  exact liftWalk (fun u v h => (support u v).mpr ⟨i, h⟩) (connected i x y hi)

-- At the shelf's single charge node the supported alternatives carry
-- (probability, credited quantity) pairs for one product.
def mass : List (Rat × Rat) → Rat
  | [] => 0
  | (p,_) :: t => p + mass t

def credit : List (Rat × Rat) → Rat
  | [] => 0
  | (p,x) :: t => p*x + credit t

theorem supportBound (xs : List (Rat × Rat)) (stock : Rat)
    (valid : ∀ a ∈ xs, 0 ≤ a.1 ∧ a.2 ≤ stock) :
    credit xs ≤ mass xs * stock := by
  induction xs with
  | nil => simp [credit, mass]
  | cons a xs ih =>
    obtain ⟨p,x⟩ := a
    have h := valid (p,x) (by simp)
    have e : p*x ≤ p*stock := Rat.mul_le_mul_of_nonneg_left h.2 h.1
    have r := ih (by intro b hb; exact valid b (by simp [hb]))
    simp only [credit, mass]
    grind

theorem singleCharge (xs : List (Rat × Rat)) (stock : Rat)
    (unit : mass xs = 1)
    (valid : ∀ a ∈ xs, 0 ≤ a.1 ∧ a.2 ≤ stock) : credit xs ≤ stock := by
  have h := supportBound xs stock valid
  simpa [unit] using h

#print axioms liftWalk
#print axioms commonDepot
#print axioms supportBound
#print axioms singleCharge

#print axioms augmentation
#print axioms budget
#print axioms aisle_gap
end StudyWarehouse
