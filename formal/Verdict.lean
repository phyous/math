import Std

namespace StudyVerdict

/- D is the total number of results involving each contender.
   Each support of size L pins down d losses and e victories across a cut.
   y bounds how many of them may coincide. All arithmetic is doubled. -/
theorem countOverlap (D n s k L d e y : Int)
    (size : d + e - y ≤ L)
    (cut : 2*k*(D-d) + 2 ≤ n*k*(k-1) + 2*e) :
    2*(D+1-y) + (k-1)*(2*s-n*k) + 2*(k-1)*(D-s-d) ≤ 2*L := by
  grind

/- Once the target is at or above average, any coalition leaving two
   other rivals outside can be replaced by a stronger individual.
   Keep both error terms to identify when replacement can tie. -/
theorem replaceByOne (m n s k L d e y z : Int)
    (hn : 1 ≤ n) (hk : 1 ≤ k) (space : k ≤ m - 3)
    (avg : n*(m-1) ≤ 2*s) (capacity : d ≤ n*(m-1)-s)
    (size : d + e - y ≤ L) (shared : y ≤ z + (k-1)*n)
    (cut : 2*k*(n*(m-1)-d) + 2 ≤ n*k*(k-1) + 2*e) :
    n*(m-1) + 1 - z ≤ L := by
  have a := countOverlap (n*(m-1)) n s k L d e y size cut
  have b := Int.mul_nonneg (show 0 ≤ n by omega) (show 0 ≤ m-3-k by omega)
  have c := Int.mul_nonneg (show 0 ≤ k-1 by omega)
    (show 0 ≤ 2*s - n*(k+2) by grind)
  have f := Int.mul_nonneg (show 0 ≤ k-1 by omega)
    (show 0 ≤ n*(m-1)-s-d by omega)
  grind

/- A strict improvement over every one-rival explanation requires the
   complementary coalition. Its saving, in doubled units, is explicit. -/
theorem complement (m n s x : Int) :
    2*(n*(m-1) + 1 - (n*(m-1)-s-x)) + (m-3)*(2*s-n*(m-2)) =
    2*(n*(m-1)+1-n+x) + (m-2)*(2*s-n*(m-1)) := by
  grind

/- A lowest possible size support that omits even one loss unit must
   have a cut at one of the two endpoints, regardless of the target score. -/
theorem omittedLoss (m n k L d e : Int) (hn : 1 ≤ n)
    (klo : 2 ≤ k) (khi : k ≤ m-2)
    (small : 2*L ≤ n*(m-1)+2) (omits : d < L) (size : e ≤ L)
    (cut : 2*k*(n*(m-1)-d) + 2 ≤ n*k*(k-1) + 2*e) :
    False := by
  have p := Int.mul_pos (show 0 < k-1 by omega) (show 0 < m-1-k by omega)
  have q := Int.mul_pos (show 0 < n by omega) p
  have w := Int.mul_nonneg (show 0 ≤ k by omega)
    (show 0 ≤ n*(m-1)-2*d by omega)
  grind

#print axioms countOverlap
#print axioms replaceByOne
#print axioms complement
#print axioms omittedLoss
end StudyVerdict
