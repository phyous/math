import Std
namespace StudyIrrigation

/- The finite cost separation of Section 6.2 after clearing denominators.
   Distances and coefficients are nonnegative integer data, including
   rational data represented in common units. -/

theorem excessHeight (l e a : Nat)
    (distance : 4*a*a ≤ (l+e)*(l+e) - l*l ∨ a ≤ e) :
    2*a*a ≤ e*(l+2*a) := by
  rcases distance with h | h
  · by_cases le : e ≤ a
    · have h₁ := Nat.mul_le_mul_left e le
      have h₂ : 0 ≤ e*a := Nat.zero_le _
      grind
    · have h₁ := Nat.mul_le_mul_right a (Nat.le_of_lt (Nat.lt_of_not_ge le))
      have h₂ : 0 ≤ e*l := Nat.zero_le _
      grind
  · have h₁ := Nat.mul_le_mul_right a h
    have h₂ : 0 ≤ e*l := Nat.zero_le _
    grind

theorem slack512 (l e a old : Nat)
    (distance : 4*a*a ≤ (l+e)*(l+e) - l*l ∨ a ≤ e)
    (chord : l ≤ 3*old) (sizing : 16*a ≤ old) :
    (16*a)*(16*a) ≤ 512*e*old := by
  have h₁ := excessHeight l e a distance
  have h₂ := Nat.mul_le_mul_left e (show l+2*a ≤ 4*old by omega)
  grind

theorem ratioStep (M m m' H h h' : Nat)
    (prior : m*H ≤ M*h)
    (weights : 65536*m' ≤ m)
    (scale : h ≤ 2*h') :
    32768*m'*H ≤ M*h' := by
  have h₁ := Nat.mul_le_mul_right H weights
  have h₂ := Nat.mul_le_mul_left M scale
  grind

theorem ratioMany (m h : Nat → Nat)
    (weights : ∀ i, 65536*m (i+1) ≤ m i)
    (scale : ∀ i, h i ≤ 2*h (i+1)) (i n : Nat) :
    32768*m (i+n+1)*h i ≤ m i*h (i+n+1) := by
  induction n with
  | zero =>
    exact ratioStep _ _ _ _ _ _ (Nat.le_refl _) (weights i) (scale i)
  | succ n ih =>
    apply ratioStep _ (m (i+n+1)) _ _ (h (i+n+1)) _ _ (weights _) (scale _)
    grind

theorem expensiveDetour (M N H new e : Nat)
    (positive : 0 < H)
    (ratio : 32768*N*H ≤ M*new)
    (slack : new*new ≤ 512*e*H) :
    64*N*new ≤ M*e := by
  have h₁ := Nat.mul_le_mul_right new ratio
  have h₂ := Nat.mul_le_mul_left M slack
  have h₃ : 64*N*new*H ≤ M*e*H := by grind
  exact Nat.le_of_mul_le_mul_right h₃ positive


/- m represents the coefficient (terminal mass)^alpha, h the scale.
   The new scale is 16*a in these integer units. -/
theorem wrongSegment (m h : Nat → Nat)
    (positive : ∀ i, 0 < h i)
    (weights : ∀ i, 65536*m (i+1) ≤ m i)
    (scale : ∀ i, h i ≤ 2*h (i+1))
    (i n l e a : Nat)
    (hnew : h (i+n+1) = 16*a) (sizing : 16*a ≤ h i)
    (chord : l ≤ 3*h i)
    (distance : 4*a*a ≤ (l+e)*(l+e) - l*l ∨ a ≤ e) :
    64*m (i+n+1)*h (i+n+1) ≤ m i*e := by
  apply expensiveDetour _ _ _ _ _ (positive i) (ratioMany m h weights scale i n)
  rw [hnew]
  exact slack512 _ _ _ _ distance chord sizing

theorem displaced (M N H x gap : Nat)
    (weights : 65536*N ≤ M) (movement : H ≤ 16*x)
    (bound : M*x ≤ 4*gap) :
    1024*N*H ≤ gap := by
  have h₁ := Nat.mul_le_mul_right x weights
  have h₂ := Nat.mul_le_mul_left N movement
  grind

theorem firstWrongSplit (N H step old actual limit : Nat)
    (stepBound : step ≤ 2*H)
    (future : 128*limit ≤ 128*old+128*N*step+N*H)
    (eitherCost : 8*old+8*N*step+N*H ≤ 8*actual ∨ old+3*N*H ≤ actual) :
    16*limit+N*H ≤ 16*actual := by
  have h := Nat.mul_le_mul_left N stepBound
  grind



#print axioms excessHeight
#print axioms slack512
#print axioms ratioStep
#print axioms ratioMany
#print axioms expensiveDetour
#print axioms wrongSegment
#print axioms displaced
#print axioms firstWrongSplit
end StudyIrrigation
