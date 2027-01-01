import Std

namespace StudyRichcircles

/-- Square completion for the spectral filter with parameter r=6/(wh). -/
theorem complete_square (s x r : Int) :
    (s^3+r)*(s*(1-s*x)^2+r*x^2) =
    s*r+((s^3+r)*x-s^2)^2 := by grind

/-- The sharp scalar estimate for (16), after clearing denominators.
    Use p/q = whs³/6. -/
theorem spectral (p q : Int) (hp : 0 ≤ p) (hq : 0 ≤ q) :
    27*p*q^2 ≤ 4*(p+q)^3 := by
  have sq (x : Int) : 0 ≤ x*x := by
    by_cases h : 0 ≤ x
    · exact Int.mul_nonneg h h
    · have h' := Int.mul_nonneg (show 0 ≤ -x by omega) (show 0 ≤ -x by omega)
      grind
  have h := Int.mul_nonneg (sq (2*p-q)) (show 0 ≤ p+4*q by omega)
  have e : 4*(p+q)^3-27*p*q^2=(2*p-q)*(2*p-q)*(p+4*q) := by grind
  omega

def pos (a : Int) := max a 0
def mag (a : Int) := max a (-a)

/-- Translate a boundary to zero. Reversing all signs handles the lower hinge. -/
theorem incident (a x : Int) :
    pos (a+x) + pos (a-x) - 2*pos a = pos (mag x-mag a) := by
  simp only [pos, mag]
  omega

/-- The loss of the unshifted projection occurs between a,b only. -/
theorem location (a b u d : Int) (hs : a+b=u+d)
    (h : pos a+pos b > pos u+pos d) :
    min a b ≤ 0 ∧ 0 ≤ max a b ∧
    pos a+pos b-(pos u+pos d) ≤ max a b-max u d := by
  simp only [pos] at *
  omega

/-- A centered list of displacements can only increase expected outer cost. -/
theorem average (a : Int) (xs : List Int) (h : xs.sum=0) :
    (xs.length : Int)*pos a ≤ (xs.map (fun x => pos (a+x))).sum := by
  have hn (l : List Int) :
      (l.length : Int)*a+l.sum ≤ (l.map (fun x => pos (a+x))).sum ∧
      0 ≤ (l.map (fun x => pos (a+x))).sum := by
    induction l with
    | nil => simp
    | cons x l ih =>
      simp only [List.sum_cons, List.length_cons, List.map_cons, Int.natCast_add,
        Int.natCast_one, Int.add_mul, Int.one_mul]
      have hz : 0 ≤ pos (a+x) := by unfold pos; omega
      have ha : a+x ≤ pos (a+x) := by unfold pos; omega
      omega
  have := hn xs
  by_cases ha : 0 ≤ a
  · rw [show pos a = a by unfold pos; omega]
    omega
  · rw [show pos a = 0 by unfold pos; omega, Int.mul_zero]
    exact this.2


/-- For a block of n observations split by a shifted alternating partition,
    the number of directed split pairs cannot exceed n²/2. -/
theorem periodic (n k : Int) : 4*k*(n-k) ≤ n^2 := by
  have s : 0 ≤ (n-2*k)*(n-2*k) := by
    by_cases h : 0 ≤ n-2*k
    · exact Int.mul_nonneg h h
    · have m := Int.mul_nonneg (show 0 ≤ 2*k-n by omega) (show 0 ≤ 2*k-n by omega)
      grind
  grind

/-- Cleared surplus in the third ordered radial draw. Substitute
    a=p/q, b=r/q and c=(p+r)q/(q²+pr) in the formula in §7. -/
def surplus (p r q : Int) : Int :=
  let u := (p+r)*q
  let d := q^2+p*r
  3*u*d^2*q^3+u^3*q^3-d^3*(3*(p+r)*q^2-p^3-r^3)

theorem factor (p r q : Int) : surplus p r q =
    (p+r)*(2*q^2+p*r)*((p-r)^2*(q^4+p*r*q^2+p^2*r^2)+p*r*(q^2-p*r)^2) := by
  unfold surplus
  grind

theorem ordered_draw (p r q : Int) (hp : 0 ≤ p) (hr : 0 ≤ r) :
    0 ≤ surplus p r q := by
  have sq (x : Int) : 0 ≤ x^2 := by
    by_cases h : 0 ≤ x
    · have a := Int.mul_nonneg h h
      grind
    · have a := Int.mul_nonneg (show 0 ≤ -x by omega) (show 0 ≤ -x by omega)
      grind
  rw [factor]
  have pr := Int.mul_nonneg hp hr
  have q2 := sq q
  have q4 : 0 ≤ q^4 := by
    have a := sq (q^2)
    grind
  have a := Int.mul_nonneg (sq p) (sq r)
  have b := Int.mul_nonneg pr q2
  have c := Int.mul_nonneg (sq (p-r))
    (show 0 ≤ q^4+p*r*q^2+p^2*r^2 by omega)
  have d := Int.mul_nonneg pr (sq (q^2-p*r))
  exact Int.mul_nonneg (Int.mul_nonneg (show 0 ≤ p+r by omega)
    (show 0 ≤ 2*q^2+p*r by omega)) (by omega)

/-- The two powers in the determinant step are adjacent.
    At x=p/q, (pq)^(1-t) L_t = S_t(x). -/
def L (p q : Int) : Nat → Int
  | 0 => 0
  | t+1 => p^(2*t)+q^2*L p q t

theorem adjacent (p q : Int) (t : Nat) :
    L p q (t+1)-p^2*L p q t = q^(2*t) ∧
    L p q (t+1)-q^2*L p q t = p^(2*t) := by
  induction t with
  | zero => simp [L]
  | succ k ih =>
    rw [L]
    rw [show 2*(k+1)=2*k+2 by omega, Int.pow_add, Int.pow_add]
    grind


/-- Cost of the smaller class in the first regime of (26). -/
theorem unbalanced (y e : Int) (hy : 0 ≤ y) (he : 0 ≤ e) :
    1000000*y*(y-5*e) ≤ 396*(51*y-100*e)^2 := by
  have a := Int.mul_nonneg hy hy
  have b := Int.mul_nonneg hy he
  have c := Int.mul_nonneg he he
  grind

/-- Cost of the two complementary cuts in the second regime, with t=n/d. -/
theorem paired (n d : Int) (hn : 0 ≤ n) (hd : 0 ≤ d) :
    100000000*n*d ≤ 396*(112*d+565*n)^2 := by
  have a : 0 ≤ (112*d-565*n)*(112*d-565*n) := by
    by_cases h : 0 ≤ 112*d-565*n
    · exact Int.mul_nonneg h h
    · have sq := Int.mul_nonneg (show 0 ≤ 565*n-112*d by omega)
        (show 0 ≤ 565*n-112*d by omega)
      grind
  have b := Int.mul_nonneg hn hd
  grind

/-- Upper clipping alone would not ensure the ratio constraint.
    Use actual values in one interval, with U and all lengths scaled
    by a common denominator D, assuming D ≤ U. -/
theorem actual_bin (D U lo x y e : Int) (hD : 0 < D) (hU : D ≤ U)
    (hu : 100*x ≤ 100*lo+U)
    (hy : 100*y ≤ 100*lo+U) (he : 0 ≤ e)
    (h : 51*e+20*U ≤ 100*x) :
    10*y ≤ 11*lo ∧ D+51*e < 100*lo := by omega

#print axioms complete_square
#print axioms spectral
#print axioms incident
#print axioms location
#print axioms average
#print axioms periodic
#print axioms factor
#print axioms ordered_draw
#print axioms adjacent
#print axioms unbalanced
#print axioms paired
#print axioms actual_bin

end StudyRichcircles
