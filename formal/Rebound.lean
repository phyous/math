import Std
namespace StudyRebound

structure Pair where
  a : Rat
  b : Rat

def mul (x y : Pair) : Pair :=
  ⟨x.a*y.a-x.b*y.b, x.a*y.b+x.b*y.a⟩

def lengthSq (x : Pair) : Rat := x.a*x.a + x.b*x.b

def power (z : Pair) : Nat → Pair
  | 0 => ⟨1, 0⟩
  | n+1 => mul z (power z n)

theorem complex_length (x y : Pair) :
    lengthSq (mul x y) = lengthSq x * lengthSq y := by
  simp [lengthSq, mul]
  grind

theorem planar_radius (z : Pair) (k : Nat) :
    lengthSq (power z k) = (lengthSq z)^k := by
  induction k with
  | zero => simp [power, lengthSq] <;> grind
  | succ k ih =>
    rw [power, complex_length, ih, Rat.pow_succ]
    grind

/-- Squared norm of the transpose of the planar differential,
    in terms of the real and imaginary parts of z^(k-1). -/
theorem planar_metric (z p : Pair) (k : Nat) :
    let u := power z k
    (((k+1 : Nat) : Rat)*(u.a*p.a+u.b*p.b))^2 +
    (((k+1 : Nat) : Rat)*(u.a*p.b-u.b*p.a))^2 =
    ((k+1 : Nat) : Rat)^2 * (lengthSq z)^k * lengthSq p := by
  dsimp
  rw [← planar_radius]
  simp only [lengthSq]
  grind

theorem space_radius (a b c d : Rat) :
    (2*(a*c+b*d))^2 + (2*(b*c-a*d))^2 + (a^2+b^2-c^2-d^2)^2 =
    (a^2+b^2+c^2+d^2)^2 := by
  grind

structure Four where
  u : Rat
  v : Rat
  w : Rat
  r : Rat

def pull (a b c d x y z : Rat) : Four :=
  ⟨2*(c*x-d*y+a*z), 2*(d*x+c*y+b*z),
   2*(a*x+b*y-c*z), 2*(b*x-a*y-d*z)⟩

theorem zero_vertical (a b c d x y z : Rat) :
    let t := pull a b c d x y z
    (-b)*t.u + a*t.v - d*t.w + c*t.r = 0 := by
  simp [pull]
  grind

theorem space_metric (a b c d x y z : Rat) :
    let t := pull a b c d x y z
    t.u^2 + t.v^2 + t.w^2 + t.r^2 =
    4*(a^2+b^2+c^2+d^2)*(x^2+y^2+z^2) := by
  simp [pull]
  grind

/-- Endpoint coefficient at degree n (degree in h^2). The input
    symbols are already identified with the output through the principal
    diffeomorphism. Higher corrections act on each earlier coefficient. -/
def coefficient {A : Type} (zero : A) (add : A → A → A)
    (corr : Nat → A → A) : List A → Nat → A
  | [], _ => zero
  | x :: _, 0 => x
  | x :: xs, n+1 => add (corr (n+1) x) (coefficient zero add corr xs n)

/-- Finite elimination in (20)-(21) for every order, with arbitrary
    endpoint correction maps and any additive coefficient space. -/
theorem prescribe_endpoint {A : Type} (zero : A) (add solve : A → A → A)
    (cancel : ∀ x y, add x (solve x y) = y)
    (corr : Nat → A → A) (m : Nat) (target : Nat → A) :
    ∃ xs, xs.length = m ∧
       ∀ j, j < m → coefficient zero add corr xs j = target j := by
  induction m generalizing target with
  | zero =>
    exact ⟨[], rfl, fun j hj => by omega⟩
  | succ m ih =>
    obtain ⟨xs, hx, hxs⟩ := ih (fun j => solve (corr (j+1) (target 0)) (target (j+1)))
    refine ⟨target 0 :: xs, by simp [hx], ?_⟩
    intro j hj
    cases j with
    | zero => rfl
    | succ j =>
      rw [coefficient, hxs j (by omega), cancel]

#print axioms complex_length
#print axioms planar_radius
#print axioms planar_metric
#print axioms space_radius
#print axioms zero_vertical
#print axioms space_metric
#print axioms prescribe_endpoint
end StudyRebound
