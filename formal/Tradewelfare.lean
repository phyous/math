import Std
namespace StudyTradewelfare

/- The piecewise constant functions after the two lists of intervals
   have been clipped, reversed and subdivided at all endpoints. -/
structure Piece where
  w : Rat
  r : Rat
  ir : Rat
  u : Rat
  iu : Rat

def mass : List Piece → Rat
  | [] => 0
  | x::xs => x.w + mass xs

def integral (f : Piece → Rat) : List Piece → Rat
  | [] => 0
  | x::xs => x.w*f x + integral f xs

theorem quadratic (f g : Piece → Rat) (a b : Rat) (l : List Piece)
    (hc : ∀ x ∈ l, 0 ≤ x.w ∧ 0 < f x ∧ f x * g x = 1) :
    0 ≤ a*a*integral f l - 2*a*b*mass l + b*b*integral g l := by
  induction l with
  | nil => simp [integral,mass] <;> grind
  | cons x xs ih =>
    obtain ⟨hw,hf,he⟩ := hc x (by simp)
    have ht := ih (by grind)
    have sq : 0 ≤ (a-b*g x)*(a-b*g x) := by
      by_cases h : 0 ≤ a-b*g x
      · exact Rat.mul_nonneg h h
      · have k : 0 ≤ b*g x-a := by grind
        have z := Rat.mul_nonneg k k
        grind
    have nn := Rat.mul_nonneg hw (Rat.mul_nonneg (show 0 ≤ f x by grind) sq)
    have ee : x.w * (f x * ((a-b*g x)*(a-b*g x))) =
      a*a*(x.w*f x)-2*a*b*x.w+b*b*(x.w*g x) := by grind
    rw [ee] at nn
    simp only [integral,mass]
    grind

theorem cauchy (f g : Piece → Rat) (K : Rat) (l : List Piece)
    (hc : ∀ x ∈ l, 0 ≤ x.w ∧ 0 < f x ∧ f x * g x = 1)
    (hk : 0 < K) (hi : integral g l ≤ K) :
    mass l * mass l ≤ K * integral f l := by
  have z := quadratic f g K (mass l) l hc
  have mm : 0 ≤ mass l * mass l := by
    by_cases h : 0 ≤ mass l
    · exact Rat.mul_nonneg h h
    · have k : 0 ≤ -mass l := by grind
      have y := Rat.mul_nonneg k k
      grind
  have t := Rat.mul_nonneg mm (show 0 ≤ K-integral g l by grind)
  apply Classical.byContradiction
  intro hn
  have bad := Rat.mul_pos hk
    (show 0 < mass l*mass l-K*integral f l by grind)
  grind

theorem paired_sum (K M : Rat) (l : List Piece)
    (hs : ∀ x ∈ l, 0 ≤ x.w ∧ x.r ≤ K*(M-x.u)) :
    integral Piece.r l ≤ K*(M*mass l - integral Piece.u l) := by
  induction l with
  | nil => simp [integral,mass] <;> grind
  | cons x xs ih =>
    obtain ⟨hw,hu⟩ := hs x (by simp)
    have ht := ih (by grind)
    have z := Rat.mul_nonneg hw (show 0 ≤ K*(M-x.u)-x.r by grind)
    simp only [integral,mass]
    grind

theorem finite_cap (K M D : Rat) (l : List Piece)
    (hk : 0 < K) (hd : 0 < D) (hl : 0 < mass l)
    (hr : ∀ x ∈ l, 0 ≤ x.w ∧ 0 < x.r ∧ x.r*x.ir=1)
    (hu : ∀ x ∈ l, 0 ≤ x.w ∧ 0 < x.u ∧ x.u*x.iu=1)
    (hs : ∀ x ∈ l, x.r ≤ K*(M-x.u))
    (hi : integral Piece.iu l ≤ K) (hj : integral Piece.ir l ≤ D) :
    mass l ≤ D*(K*M-mass l) := by
  have a := cauchy Piece.r Piece.ir D l hr hd hj
  have b := cauchy Piece.u Piece.iu K l hu hk hi
  have h := paired_sum K M l (by grind)
  have z := Rat.mul_nonneg (show 0 ≤ D by grind)
    (show 0 ≤ K*M*mass l-mass l*mass l-integral Piece.r l by grind)
  apply Classical.byContradiction
  intro hn
  have bad := Rat.mul_pos hl (show 0 < mass l-D*(K*M-mass l) by grind)
  grind

theorem efficiency (p X Y K M F L D : Rat) (hp : 0 < p) (hd : 0 ≤ D)
    (he : p*F = p*(X+K*M)+Y) (hx : L ≤ X) (hy : L ≤ Y)
    (hz : L ≤ D*(K*M-L)) :
    (p+(2*p+1)*D)*L ≤ p*D*F := by
  have a := Rat.mul_nonneg hd (Rat.mul_nonneg (show 0 ≤ p by grind)
    (show 0 ≤ X-L by grind))
  have b := Rat.mul_nonneg hd (show 0 ≤ Y-L by grind)
  have c := Rat.mul_nonneg (show 0 ≤ p by grind) (show 0 ≤ D*(K*M-L)-L by grind)
  have t : D*(p*F) = D*(p*(X+K*M)+Y) := by rw [he]
  grind

/- The incentive-derived upper bound on total receipts excludes even
   one extra sale at the high cost. All payments multiplied by q. -/
theorem no_extra_sales (p q M H U B A R d : Rat)
    (hp : 0 < p) (hq : 0 < q) (hs : p+q = 1)
    (hm : M=B+U+R) (hh : p*H=p*M+q*U)
    (hb : 0 < B) (hu : 0 ≤ U) (hr : 0 ≤ R) (ha : 2*A ≤ B)
    (hpay : 2*(1+d)*M ≤ 2*p*H+q*(B+2*U+2*A)+p*d*B) :
    d < 1 := by
  apply Classical.byContradiction
  intro hd
  have eq : q*M = M-p*M := by grind
  have eq' : q*B = B-p*B := by grind
  have e1 : q*B+q*U+q*R = q*M := by grind
  have e2 : q*B+q*R = M-p*H := by grind
  have cut := Rat.mul_nonneg (show 0 ≤ q by grind) (show 0 ≤ B+2*R-2*A by grind)
  have g := Rat.mul_pos hq hb
  have a := Rat.mul_nonneg (show 0 ≤ p by grind) hu
  have e3 : p*U+q*U = U := by grind
  have b := Rat.mul_nonneg (show 0 ≤ d-1 by grind)
    (show 0 ≤ 2*M-p*B by grind)
  grind

/- Enumerate the low special reports in decreasing order of value.
   A true entry marks an allocation of their desired item. -/
def caps (z B : Rat) : Rat → List Bool → Prop
  | _, [] => True
  | a, t::xs => (t = true → (a+1)*z ≤ B) ∧ caps z B (a+1) xs

def collected (z : Rat) : List Bool → Rat
  | [] => 0
  | t::xs => (if t then z else 0) + collected z xs

theorem harmonic_cap (z B : Rat) (xs : List Bool) (a : Rat)
    (hc : caps z B a xs) :
    collected z xs ≤ 0 ∨ a*z+collected z xs ≤ B := by
  induction xs generalizing a with
  | nil => simp [collected]
  | cons t xs ih =>
    simp only [caps] at hc
    have tail := ih (a+1) hc.2
    have nonpos (u : Rat) (h : u ≤ 0) (l : List Bool) : collected u l ≤ 0 := by
      induction l with
      | nil => simp [collected]
      | cons s l ih =>
        cases s <;> simp only [collected] <;> grind
    by_cases hu : z ≤ 0
    · exact Or.inl (nonpos z hu (t::xs))
    cases t <;> simp only [collected] <;> grind

/- Pass from the cap on special payments to the required graph revenue.
   Here T denotes graph payments in the units of the manuscript. -/
theorem graph_revenue (p q M H U B R T z : Rat) (xs : List Bool)
    (hq : 0 < q) (hs : p+q=1)
    (hm : M=B+U+R) (hh : p*H=p*M+q*U)
    (hc : caps z B 1 xs) (hi : z ≤ B)
    (hpay : M ≤ p*H+q*(z+collected z xs+T)) :
    R ≤ T := by
  have hl := harmonic_cap z B xs 1 hc
  have e1 : q*B+q*U+q*R = q*M := by grind
  have e2 : q*B+q*R = M-p*H := by grind
  have cut := Rat.mul_nonneg (show 0 ≤ q by grind)
    (show 0 ≤ B-z-collected z xs by grind)
  apply Classical.byContradiction
  intro hn
  have deficit := Rat.mul_pos hq (show 0 < R-T by grind)
  grind

#print axioms quadratic
#print axioms cauchy
#print axioms paired_sum
#print axioms finite_cap
#print axioms efficiency
#print axioms no_extra_sales
#print axioms harmonic_cap
#print axioms graph_revenue
end StudyTradewelfare
