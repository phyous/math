import Std
namespace StudyRandombases

/- A row lists (probability, scalar). The scalar is a coordinate of a
   centered correction, or a real coordinate of B_j acting on a fixed
   vector. Coordinates within one label can be arbitrarily dependent. -/
abbrev Row := List (Rat × Rat)

def integral : Row → (Rat → Rat) → Rat
  | [], _ => 0
  | (p,x)::xs, f => p*f x + integral xs f

def mass (r : Row) := integral r (fun _ => 1)
def first (r : Row) := integral r (fun x => x)
def second (r : Row) := integral r (fun x => x*x)

def centered (r : Row) : Prop := mass r = 1 ∧ first r = 0

def variance : List Row → Rat
  | [] => 0
  | row::rest => second row + variance rest

/- A polynomial of degree at most two, averaged over the independent
   remaining labels. The chosen coordinate has already gone into u. -/
def average (a b : Rat) : List Row → Rat → Rat
  | [], u => a*u*u + b*u
  | r::rs, u => integral r (fun x => average a b rs (u+x))

theorem affine_square (r : Row) (a b u c : Rat) :
    integral r (fun x => a*(u+x)*(u+x)+b*(u+x)+c) =
    (a*u*u+b*u+c)*mass r + (2*a*u+b)*first r + a*second r := by
  induction r with
  | nil => simp [integral, mass, first, second] <;> grind
  | cons y ys ih =>
    obtain ⟨p,x⟩ := y
    simp only [mass, first, second, integral] at *
    grind

theorem product_variance (rows : List Row) (a b u : Rat)
    (hc : ∀ r ∈ rows, centered r) :
    average a b rows u = a*u*u+b*u+a*variance rows := by
  induction rows generalizing u with
  | nil => simp [average, variance] <;> grind
  | cons r rs ih =>
    obtain ⟨hm,hz⟩ := hc r (by simp)
    have tail : ∀ s ∈ rs, centered s := by grind
    have eq : (fun x => average a b rs (u+x)) =
        (fun x => a*(u+x)*(u+x)+b*(u+x)+a*variance rs) := by
      funext x
      exact ih (u+x) tail
    simp only [average, eq, affine_square, variance, hm, hz]
    grind

/- The D_0 + (D_ja-D_0) part is fixed. All other rows in the additive
   replacement are the centered conditional means D_kb-D_0. -/
theorem restore_removed (rows : List Row) (d0 selected : Rat)
    (hc : ∀ r ∈ rows, centered r) :
    average 0 1 rows (d0+(selected-d0)) = selected := by
  rw [product_variance rows 0 1 _ hc]
  grind

/- One scalar coordinate in the quadratic form of the matrix-square
   construction. u comes from the fixed test vector, x from the selected
   label, d from that label's unconditional second moment. -/
theorem square_parent_marginal (rows : List Row) (u x d : Rat)
    (hc : ∀ r ∈ rows, centered r) :
    average 1 0 rows (u+x) + u*u - (variance rows+d) =
    2*u*u + 2*u*x + x*x-d := by
  rw [product_variance rows 1 0 _ hc]
  grind

theorem square_parent_total (rows : List Row) (u : Rat)
    (hc : ∀ r ∈ rows, centered r) :
    average 1 0 rows u + u*u - variance rows = 2*u*u := by
  rw [product_variance rows 1 0 _ hc]
  grind

/- The key spectral inequality for the invariant interval in Lemma 5. -/
theorem root_bound (r u : Rat) (hr : 0 ≤ r) (he : r*r = 1+u) :
    (r-1)*(r-1) ≤ u*u := by
  have sq : 0 ≤ (r-1)*(r-1) := by
    by_cases h : 0 ≤ r-1
    · exact Rat.mul_nonneg h h
    · have h' : 0 ≤ 1-r := by grind
      have t := Rat.mul_nonneg h' h'
      grind
  have g := Rat.mul_nonneg (Rat.mul_nonneg hr (show 0 ≤ r+2 by grind)) sq
  have eq : u*u-(r-1)*(r-1)=r*(r+2)*((r-1)*(r-1)) := by grind
  grind

/- Regression coefficients after summing a k/m fraction h.  a is the
   relative variance and b = a^{-1} z is the rescaled regression slope. -/
theorem regression (z h a b : Rat) (ha : a = 1+h*(z-1)) (hb : a*b=z) :
    z - 2*b*h*z + b*b*h*a = b*(1-h) := by
  grind

#print axioms affine_square
#print axioms product_variance
#print axioms restore_removed
#print axioms square_parent_marginal
#print axioms square_parent_total
#print axioms root_bound
#print axioms regression
end StudyRandombases
