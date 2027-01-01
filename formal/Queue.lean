import Std
namespace StudyQueue

/- A connected component of slots protected by saturation. -/
theorem component (B width prior incoming : Int)
    (hb : 2 ≤ B) (span : B ≤ width)
    (cap : prior ≤ B-1) (count : incoming ≤ width) :
    B*(prior+incoming) ≤ (2*B-1)*width := by
  have p := Int.mul_nonneg (show 0 ≤ B-1 by omega) (show 0 ≤ width-B by omega)
  have q := Int.mul_nonneg (show 0 ≤ B by omega) (show 0 ≤ width-incoming by omega)
  have t := Int.mul_nonneg (show 0 ≤ B by omega) (show 0 ≤ B-1-prior by omega)
  grind

theorem clipped (span prior incoming : Int) (p : prior ≤ span)
    (q : incoming ≤ span) : prior+incoming ≤ 2*span := by omega

open Lean.Grind Lean.Grind.OrderedRing
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.IsLinearOrder R]
  [Std.LawfulOrderLT R] [OrderedRing R]

/- P,Q are the comparator's rewards from the prefix and suffix arrivals.
   A,F are the policy's two transmission totals. W is the pending value. -/
theorem frontier (B r V P Q A F W : R)
    (b : r ≤ B) (p : 1 ≤ r)
    (pre : P ≤ B*A+W) (alternate : P ≤ A+W+(B-1)*V)
    (post : W+Q ≤ r*F) :
    P+Q ≤ r*(A+F)+(B-r)*V := by
  by_cases h : A ≤ V
  · have u := mul_nonneg (show 0 ≤ B-r by grind) (show 0 ≤ V-A by grind)
    grind
  · have u := mul_nonneg (show 0 ≤ r-1 by grind) (show 0 ≤ A-V by grind)
    grind

theorem forcedLoss (B r V e opt gain : R)
    (hr : 0 ≤ r) (upper : gain ≤ V+(B-1)*e)
    (lower : B*V-(2*B-1)*e ≤ opt) :
    (B-r)*V-(2*B-1+r*(B-1))*e ≤ opt-r*gain := by
  have p := mul_nonneg hr (show 0 ≤ V+(B-1)*e-gain by grind)
  grind

/- Continuation Lemma 3. For each competing carry p, d initial
   withdrawals from the k earliest unseen marks suffice, and no
   smaller number permits the canonical k-mark first batch. -/
theorem carryCuts (B h b p n c m k p0 d : Int)
    (hc : c = min B h) (hm : m = min (B-1) h) (_b0 : 0 ≤ b)
    (n0 : 0 ≤ n) (fit : b ≤ m) (future : b+n ≤ h)
    (_p0' : 0 ≤ p) (hp : p ≤ m) (hk : k = min n (c-b))
    (start : p0 = min m (c-k)) (hd : d = max (p+k-c) 0) :
    b ≤ p0 ∧ p0 ≤ m ∧ 0 ≤ d ∧ d ≤ k ∧ p+k-d ≤ c ∧
    (k < n → p-d ≤ b) ∧ p+n-d ≤ h ∧
    (p ≤ p0 ↔ d = 0) ∧ (p0 < p → d = p-p0) ∧
    (∀ a : Int, 0 ≤ a → p+k-a ≤ c → d ≤ a) := by
  have minimal (a : Int) (ha : 0 ≤ a) (hr : p+k-a ≤ c) : d ≤ a := by omega
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, minimal⟩ <;> omega

/- The marginal comparison above the free carry p0. g(i) is H(p0+i)
   and c(i) the sum of the i smallest values in the top k. -/
theorem oneThreshold (g c : Nat → R) (D u : R) (m : Nat)
    (hc : c 0 = 0) (hg : g 0 = D)
    (gain : ∀ i : Nat, i < m → g (i+1) - g i ≤ u)
    (cost : ∀ i : Nat, i < m → u ≤ c (i+1) - c i)
    (j : Nat) (hj : j ≤ m) : g j ≤ D + c j := by
  induction j with
  | zero => grind
  | succ i ih =>
      have a := gain i hj
      have b := cost i hj
      have t := ih (by omega)
      grind

/- Backlog-aware version (9). u is any bound on extra marginals
   with 0 ≤ u ≤ min(A,V), z can be the positive part of B-b-r. -/
theorem backlog (B b r z V u A P W Q F : R)
    (lo : 1 ≤ r) (u0 : 0 ≤ u)
    (su : u ≤ A) (sv : u ≤ V)
    (z0 : 0 ≤ z) (slack : B-b-r ≤ z)
    (pre : P ≤ A+W+(B-1-b)*u)
    (post : W+Q ≤ r*F) :
    P+Q ≤ r*(A+F)+z*V := by
  have h := mul_nonneg z0 (show 0 ≤ V-u by grind)
  have i := mul_nonneg (show 0 ≤ r-1 by grind) (show 0 ≤ A-u by grind)
  have j := mul_nonneg (show 0 ≤ z-(B-b-r) by grind) u0
  grind

/- The two incompatible immediate transmissions in Section 8. -/
theorem probes (e M d H : R) (pos : 0 < e)
    (pm : M = 2-3*e) (pd : d = 1-6*e) :
    2*(e+M) < 2+M ∧ 2*(e+1+H) < 1+M+2*H-d := by
  grind

theorem normalizedLoss (e M d H K O L eta : R)
    (pm : M = 2-3*e) (pd : d = 1-6*e)
    (opt : O = 1+M+H+2*K) (reward : L ≤ e+1+H-d+2*K)
    (err : eta = e+M) :
    3-10*e ≤ O-L ∧ eta = 2-2*e := by
  grind

/- The randomized branch in Proposition 4. F is the expected fallback
   reward. The two postconditions follow by bounding max W Q each way. -/
theorem mixture (B b r s V u A P W Q F : R)
    (br : 2 ≤ B) (s0 : 0 ≤ s) (s1 : s ≤ 1)
    (b0 : 0 ≤ b) (bb : b ≤ B-1) (rs : r = 1+s*(B-1))
    (u0 : 0 ≤ u) (su : u ≤ A) (sv : u ≤ V)
    (w0 : 0 ≤ W) (q0 : 0 ≤ Q) (wv : W ≤ b*V)
    (pre : P ≤ A+W+(B-1-b)*u)
    (post1 : Q+s*W ≤ r*F) (post2 : W+s*Q ≤ r*F) :
    P+Q ≤ r*(A+F)+(B-r)*V ∧ W+Q ≤ B*F := by
  have h := mul_nonneg s0 (show 0 ≤ B-1 by grind)
  have z := mul_nonneg (show 0 ≤ 1-s by grind) (show 0 ≤ B-1-b by grind)
  subst r
  constructor
  · have a := mul_nonneg z (show 0 ≤ V-u by grind)
    have d := mul_nonneg (mul_nonneg s0 b0) u0
    have e := mul_nonneg (show 0 ≤ 1-s by grind) (show 0 ≤ b*V-W by grind)
    have f := mul_nonneg (show 0 ≤ (1+s*(B-1))-1 by grind) (show 0 ≤ A-u by grind)
    grind
  · have d := mul_nonneg (show 0 ≤ B-2 by grind) (show 0 ≤ 1-s by grind)
    have e := mul_nonneg d (show 0 ≤ W+Q by grind)
    have a := mul_nonneg (show 0 ≤ B by grind) (show 0 ≤ 2*(1+s*(B-1))*F-(1+s)*(W+Q) by grind)
    by_cases contra : W+Q ≤ B*F
    · exact contra
    · have j := mul_nonneg (show 0 ≤ (1+s*(B-1))-1 by grind) (show 0 ≤ W+Q-B*F by grind)
      grind

/- §8 uses the missed value N only, even when timed packets move. -/
theorem missed (r A F P Q W N : R)
    (rr : 1 ≤ r) (a0 : 0 ≤ A)
    (pre : P ≤ A+W+N) (post : W+Q ≤ r*F) :
    P+Q ≤ r*(A+F)+N := by
  have h := mul_nonneg (show 0 ≤ r-1 by grind) a0
  grind

theorem jump (B O e L eta : R) (hb : 2 ≤ B)
    (opt : O = 2*B-1) (reward : L ≤ B+(B-1)*e)
    (err : eta = (B-1)*e) :
    (2*B-1)*L ≤ B*O+(2*B-1)*eta := by
  subst O
  have t := mul_nonneg (show 0 ≤ 2*B-1 by grind)
    (show 0 ≤ B+eta-L by grind)
  grind

#print axioms missed
#print axioms jump
#print axioms mixture
#print axioms component
#print axioms clipped
#print axioms frontier
#print axioms forcedLoss
#print axioms carryCuts
#print axioms oneThreshold
#print axioms backlog
#print axioms probes
#print axioms normalizedLoss
end StudyQueue
