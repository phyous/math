import Std

namespace StudyMesh
open Lean.Grind Lean.Grind.OrderedRing
set_option maxHeartbeats 2500000
variable {R : Type} [CommRing R]

-- Project a Fourier convolution vector onto the plane orthogonal to k,
-- clearing the squared frequency.
theorem projected (x y z a b c : R) :
    let q := x*x+y*y+z*z
    let p := x*a+y*b+z*c
    x*(q*a-x*p)+y*(q*b-y*p)+z*(q*c-z*p)=0 := by
  dsimp
  grind

-- Convolution of two retained vectors less the low-low interaction.
theorem shellTensor (u v h k : R) :
    u*v-(u-h)*(v-k) = u*k+h*v-h*k := by grind

variable [LE R] [LT R] [Std.IsLinearOrder R] [Std.LawfulOrderLT R] [OrderedRing R]

-- No discarded frequency can come from two lower-half modes.
theorem support (x y z a b c n : R)
    (hx : 4*(x^2+y^2+z^2) ≤ n^2) (ha : 4*(a^2+b^2+c^2) ≤ n^2) :
    (x+a)^2+(y+b)^2+(z+c)^2 ≤ n^2 := by
  have i : 0 ≤ (x-a)^2 := sq_nonneg
  have j : 0 ≤ (y-b)^2 := sq_nonneg
  have k : 0 ≤ (z-c)^2 := sq_nonneg
  grind

-- Any barrier in (10) implies a positive discriminant.
theorem discriminant (e g a c r : R) (hc : 0 < c)
    (h : e+c*(g+2*a*r+r^2)<r) :
    4*c*(e+c*g)<(1-2*c*a)^2 := by
  have u : 0 ≤ (1-2*c*a-2*c*r)^2 := sq_nonneg
  have t : 0 < c*(r-(e+c*(g+2*a*r+r^2))) := mul_pos hc (by grind)
  grind

-- At the optimal radius a first crossing contradicts strict discriminant.
theorem barrier (e g a c r : R)
    (hr : 2*c*r = 1-2*c*a)
    (h : 4*c*(e+c*g)<(1-2*c*a)^2)
    (hc : 0 ≤ c) (crossing : r ≤ e+c*(g+2*a*r+r^2)) :
    False := by
  have i : 0 ≤ c*(e+c*(g+2*a*r+r^2)-r) := mul_nonneg hc (by grind)
  have j : 4*(c*(e+c*(g+2*a*r+r^2)-r)) =
      4*c*(e+c*g) -(1-2*c*a)^2+((1-2*c*a)-2*c*r)^2 := by grind
  have k : (1-2*c*a)-2*c*r=0 := by grind
  rw [k] at j
  grind

-- The quotient derivative in the terminal-time obstruction.
theorem quotient (u v b z : R)
    (h : b ≤ u*v) (hz : z = -2*u^2+2*b) :
    2*z ≤ v^2 := by
  have p : 0 ≤ (2*u-v)^2 := sq_nonneg
  grind

-- Absorbing the tensor's contribution to an energy derivative.
theorem dissipate (e d p f k : R)
    (h : e+2*d^2 ≤ k+2*p) (hp : p ≤ f*d) :
    e+d^2 ≤ k+f^2 := by
  have m : 0 ≤ (f-d)^2 := sq_nonneg
  grind

-- The last interval where the true gradient is at least twice the grid one.
theorem hiddenGradient (u v w : R)
    (h : 2*v ≤ u) (ht : u ≤ w+v) (hu : 0 ≤ u) :
    u^2 ≤ 4*w^2 := by
  have t : 0 ≤ (2*w-u)*(2*w+u) := mul_nonneg (by grind) (by grind)
  grind

-- Absorb start-of-step sensitivity in the Taylor residual.
theorem defect (x y r d k b : R)
    (hx : 0 ≤ x) (hk : 0 ≤ k)
    (h : x ≤ y + d*x + r) (hd : 2*d ≤ 1)
    (hb : b ≤ k*(x + r)) :
    b ≤ k*(2*y+3*r) := by
  have u : 0 ≤ (1-2*d)*x := mul_nonneg (by grind) hx
  have v : 0 ≤ k*(2*y+2*r-x) := mul_nonneg hk (by grind)
  grind

-- Telescoping energy estimates between an arbitrary number of time levels.
-- D and F accumulate the unweighted dissipation and weighted residual.
theorem levels (E D F W L Rhs : Nat → R)
    (h0 : W 0*E 0 + D 0 ≤ F 0)
    (hw : ∀ i, 1 ≤ W i) (he : ∀ i, 0 ≤ E i)
    (hd : ∀ i, D i ≤ D (i+1))
    (hg : ∀ i, W (i+1)*L i ≤ W i)
    (hf : ∀ i, F (i+1) = F i + W (i+1)*Rhs i)
    (h : ∀ i, E (i+1)+D (i+1)-D i ≤ L i*E i+Rhs i)
    (n : Nat) :
    W n*E n + D n ≤ F n := by
  induction n with
  | zero => exact h0
  | succ i ih =>
    have a : 0 ≤ (W i-W (i+1)*L i)*E i := mul_nonneg (by have := hg i; grind) (he i)
    have b : 0 ≤ (W (i+1)-1)*(D (i+1)-D i) :=
      mul_nonneg (by have := hw (i+1); grind) (by have := hd i; grind)
    have c : 0 ≤ W (i+1)*(L i*E i+Rhs i-(E (i+1)+D (i+1)-D i)) :=
      mul_nonneg (by have := hw (i+1); grind) (by have := h i; grind)
    rw [hf]
    grind

#print axioms projected
#print axioms shellTensor
#print axioms support
#print axioms discriminant
#print axioms barrier
#print axioms quotient
#print axioms dissipate
#print axioms hiddenGradient
#print axioms defect
#print axioms levels
end StudyMesh
