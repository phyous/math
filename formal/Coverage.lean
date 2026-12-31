import Std
namespace StudyCoverage

/- n vertices, M blocks, B pure blocks and b completed replacements.
   P and S are the prefix and total sums of the reduced prices.
   x is the next reduced price. -/
theorem dichotomy (n M B b k a P S x : Int)
    (hb : 0 ≤ b) (h0 : 0 ≤ x) (base : n-B ≤ 2*a)
    (margin : n+3*S ≤ 5*(a-M))
    (small : P ≤ b*x) (big : P+(B-b)*x ≤ S)
    (stop : k-M-b ≤ P+x) :
    n < 2*(a+b+1) ∨ n ≤ 5*(a+b-k) := by
  by_cases h : n < 2*(a+b+1)
  · exact Or.inl h
  · have p := Int.mul_nonneg (show 0 ≤ B-2*b-2 by omega) h0
    have q := Int.mul_nonneg hb h0
    right
    grind

/- Proportional number of completed replacements, from the average
   cost of the cheapest unaffordable prefix. -/
theorem purchased (n M B b k c : Int) (hn : 0 < n) (hm : 0 ≤ M)
    (hb : 0 ≤ B) (hdense : n ≤ 3*k)
    (cap : 2*c+3*M ≤ n) (cost : 0 ≤ c)
    (mean : (k-M)*B < (b+1)*c) :
    2*k*B < (b+1)*n := by
  by_cases h : 2*k*B < (b+1)*n
  · exact h
  · have a := Int.mul_nonneg (show 0 ≤ 2*k*B-(b+1)*n by omega) cost
    have j := Int.mul_nonneg (show 0 ≤ n-3*M-2*c by omega)
      (Int.mul_nonneg (show 0 ≤ k by omega) hb)
    have u := Int.mul_nonneg (show 0 ≤ 3*k-n by omega) (Int.mul_nonneg hm hb)
    have p := Int.mul_pos (show 0 < (b+1)*c-(k-M)*B by omega) hn
    grind

theorem stability (n k a b B L delta : Int) (hn : 0 < n)
    (spare : 0 ≤ L) (hk : n ≤ 3*k) (hi : 2*k ≤ n)
    (count : 2*a = n-B+L) (unmatched : delta ≤ B+L)
    (pay : 2*k*B < (b+1)*n) :
    n*n+(4*k-n)*delta < 2*n*(a+b+1) := by
  have p := Int.mul_nonneg (show 0 ≤ 4*k-n by omega) (show 0 ≤ B+L-delta by omega)
  have q := Int.mul_nonneg (show 0 ≤ 2*n-4*k by omega) spare
  have u := congrArg (fun z : Int => n*z) count
  grind

#print axioms dichotomy
#print axioms purchased
#print axioms stability
end StudyCoverage
