import Std
namespace StudyPairing

/-- The increment argument in Lemma 2 over rational scales. -/
theorem additive_rat (h : Rat → Rat) (ha : ∀ x y, h (x+y) = h x + h y) :
    ∀ x, h x = x*h 1 := by
  have h0 : h 0 = 0 := by
    have he := ha 0 0
    grind
  have hn : ∀ n : Nat, ∀ x : Rat, h (n*x) = n*h x := by
    intro n x
    induction n with
    | zero => simp [h0]
    | succ n ih =>
      rw [Rat.natCast_add, Rat.add_mul, ha, ih]
      simp
      grind
  have hi : ∀ n : Int, h n = n*h 1 := by
    intro n
    cases n with
    | ofNat n =>
      simpa [Rat.intCast_natCast] using hn n 1
    | negSucc n =>
      have hh := ha (-(↑(n+1) : Rat)) (↑(n+1) : Rat)
      have hm := hn (n+1) 1
      simp [Int.negSucc_eq] at hh hm ⊢
      grind
  intro x
  have hp : (0 : Rat) < x.den := Rat.natCast_pos.mpr x.den_pos
  have hv := Rat.num_divInt_den x
  rw [Rat.divInt_eq_div, Rat.intCast_natCast] at hv
  have hx : (↑x.den : Rat) * x = x.num := by
    rw [Rat.mul_comm]
    have htmp := Rat.div_mul_cancel (a := (↑x.num : Rat)) (Rat.ne_of_gt hp)
    rw [hv] at htmp
    exact htmp
  have h1 := hn x.den x
  rw [hx, hi] at h1
  have h2 := congrArg (fun t : Rat => t*h 1) hx
  have h3 : (h x - x*h 1)*(↑x.den : Rat) = 0 := by grind
  have h4 := congrArg (fun t : Rat => t*(↑x.den : Rat)⁻¹) h3
  simp only [Rat.mul_assoc, Rat.mul_inv_cancel _ (Rat.ne_of_gt hp), Rat.mul_one,
    Rat.zero_mul] at h4
  grind

theorem rigid_increments (f g : Rat → Rat)
    (he : ∀ x y z, f (x+z) - f x = g (y+z) - g y) :
    ∃ a, ∀ x, f x = a*x + f 0 ∧ g x = a*x + g 0 := by
  let h := fun x : Rat => f x - f 0
  have ha : ∀ x y, h (x+y) = h x + h y := by
    intro x y
    have h1 := he x 0 y
    have h2 := he 0 0 y
    simp only [h, Rat.zero_add] at *
    grind
  refine ⟨h 1, ?_⟩
  intro x
  have h1 := additive_rat h ha x
  have h2 := he 0 0 x
  simp only [h, Rat.zero_add] at *
  grind

/-- At a coordinate of maximum positive utility displacement, market
    clearing bounds the change of the neighbor's quantile level. -/
theorem quantile_squeeze (c c0 p p0 t t0 e : Rat)
    (hu : t0 ≤ 1) (hl : 0 ≤ t0) (hc : c - c0 ≤ e)
    (he : 0 ≤ e) (hp : p0 ≤ p)
    (hb : p0 = c0*(1-t0)) (hf : p ≤ c*(1-t)+e) :
    c*(t-t0) ≤ 2*e := by
  have h1 := Rat.mul_nonneg (show 0 ≤ e-c+c0 by grind) (show 0 ≤ 1-t0 by grind)
  have h2 := Rat.mul_nonneg he hl
  grind

/-- Finite telescoping in (19)–(21). Let A be oscillation, V the
    weighted variation, E the signed integral, b=1-q, d the rectangle
    discrepancy. The hypotheses are one step of the analytic estimates. -/
theorem alternating_sum (b d : Rat) (A V E : Nat → Rat)
    (hb : 0 ≤ b) (hd : 0 ≤ d)
    (ha : ∀ i, A (i+1) ≤ (1-b)*A i)
    (hv : ∀ i, V (i+1) ≤ (1-b)*V i + 8*A i)
    (he : ∀ i, b*(E i-E (i+1)) ≤ d*(b*A i+V i)) (n : Nat) :
    b^3*(E 0-E n) ≤ d*((b*b+8)*(A 0-A n)+b*(V 0-V n)) := by
  induction n with
  | zero => grind
  | succ n ih =>
    have hh := Rat.mul_nonneg hb hb
    have h1 := Rat.mul_le_mul_of_nonneg_left (ha n)
      (Rat.mul_nonneg hd (show 0 ≤ b*b+8 by grind))
    have h2 := Rat.mul_le_mul_of_nonneg_left (hv n) (Rat.mul_nonneg hd hb)
    have h3 := Rat.mul_le_mul_of_nonneg_left (he n) hh
    grind

/-- Clearing on nested utility cuts in the total variation bound.
    A,B are old-law increases for the two sets; a,b the increases at a
    specified type. z is its additional perturbation at the given edge. -/
theorem nested_cuts (A B a b z d : Rat) (h1 : 0 ≤ a) (h2 : a ≤ A) (h3 : A ≤ d)
    (h4 : 0 ≤ b) (h5 : b ≤ B) (h6 : B ≤ d)
    (h7 : -d ≤ z) (h8 : z ≤ d) :
    -2*d ≤ a-b+z ∧ a-b+z ≤ 2*d := by
  grind

#print axioms additive_rat
#print axioms rigid_increments
#print axioms quantile_squeeze
#print axioms alternating_sum
#print axioms nested_cuts
end StudyPairing
