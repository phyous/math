import Std
namespace StudyBelt

/-- A local integral lower bound for a cubic in Bernstein form.
    Only its nonnegative scalar weights matter. -/
theorem bernstein_lower (x y a b c d m : Rat)
    (hx : 0 ≤ x) (hy : 0 ≤ y) (hs : x+y=1)
    (ha : m ≤ a) (hb : m ≤ b) (hc : m ≤ c) (hd : m ≤ d) :
    m ≤ a*x*x*x + 3*b*x*x*y + 3*c*x*y*y + d*y*y*y := by
  have h1 := Rat.mul_nonneg (show 0 ≤ a-m by grind) (Rat.mul_nonneg (Rat.mul_nonneg hx hx) hx)
  have h2 := Rat.mul_nonneg (show 0 ≤ b-m by grind) (Rat.mul_nonneg (Rat.mul_nonneg hx hx) hy)
  have h3 := Rat.mul_nonneg (show 0 ≤ c-m by grind) (Rat.mul_nonneg (Rat.mul_nonneg hx hy) hy)
  have h4 := Rat.mul_nonneg (show 0 ≤ d-m by grind) (Rat.mul_nonneg (Rat.mul_nonneg hy hy) hy)
  have h5 : m*(x+y)*(x+y)*(x+y)=m := by rw [hs]; grind
  grind

/-- On a radial strip, the part above the shell occupies length r ≤ l.
    An envelope m ≤ 0 controls any such selection. -/
structure Piece where
  l : Rat
  r : Rat
  m : Rat
  z : Rat
  nonpos : m ≤ 0
  length : r ≤ l
  bound : m*r ≤ z

def observed : List Piece → Rat
  | [] => 0
  | p :: xs => p.z + observed xs

def floorSum : List Piece → Rat
  | [] => 0
  | p :: xs => p.m*p.l + floorSum xs

theorem strip_envelope (xs : List Piece) (tail certified : Rat)
    (h : certified ≤ tail + floorSum xs) :
    certified ≤ tail + observed xs := by
  suffices floorSum xs ≤ observed xs by grind
  clear h
  induction xs with
  | nil => simp [floorSum,observed]
  | cons p xs ih =>
    have q := Rat.mul_nonneg (show 0 ≤ -p.m by have := p.nonpos; grind)
      (show 0 ≤ p.l-p.r by have := p.length; grind)
    have := p.bound
    simp only [floorSum,observed]
    grind

/-- Nonnegative mass on any finite set of radii. -/
structure Atom (c : Rat) where
  amount : Rat
  sensitivity : Rat
  sign : 0 ≤ amount
  lower : c ≤ sensitivity

def mass {c : Rat} : List (Atom c) → Rat
  | [] => 0
  | p :: xs => p.amount + mass xs

def mean {c : Rat} : List (Atom c) → Rat
  | [] => 0
  | p :: xs => p.amount*p.sensitivity + mean xs

theorem coverage_reduction (c observation critical : Rat)
    (xs : List (Atom c))
    (h : observation+critical < c*mass xs) :
    critical < mean xs-observation := by
  suffices c*mass xs ≤ mean xs by grind
  clear h
  induction xs with
  | nil => simp [mass, mean] <;> grind
  | cons p xs ih =>
    have h := Rat.mul_nonneg p.sign (show 0 ≤ p.sensitivity-c by have := p.lower; grind)
    simp only [mass,mean]
    grind

/-- For any unit direction w and a feasible mixture z, the mixed
    squared response cannot exceed the squared length of z. -/
def normW : List (Rat × Rat) → Rat
  | [] => 0
  | (w,_) :: xs => w*w + normW xs

def normZ : List (Rat × Rat) → Rat
  | [] => 0
  | (_,z) :: xs => z*z + normZ xs

def product : List (Rat × Rat) → Rat
  | [] => 0
  | (w,z) :: xs => w*z + product xs

theorem primal_ceiling (xs : List (Rat × Rat)) (h : normW xs = 1) :
    product xs * product xs ≤ normZ xs := by
  have main (s : Rat) : 0 ≤ normZ xs - 2*s*product xs + s*s*normW xs := by
    clear h
    induction xs with
    | nil => simp [normZ,normW,product] <;> grind
    | cons p xs ih =>
      rcases p with ⟨w,z⟩
      have hp : 0 ≤ (z-s*w)*(z-s*w) := by
        by_cases hz : 0 ≤ z-s*w
        · exact Rat.mul_nonneg hz hz
        · have hy : 0 ≤ s*w-z := by grind
          have := Rat.mul_nonneg hy hy
          grind
      simp only [normZ,normW,product]
      grind
  have r := main (product xs)
  rw [h] at r
  grind

#print axioms bernstein_lower
#print axioms strip_envelope
#print axioms coverage_reduction
#print axioms primal_ceiling
end StudyBelt
