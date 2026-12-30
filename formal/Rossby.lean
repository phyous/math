import Std
/-! Exact polynomial steps in §2. All identities hold without dividing by
a denominator. Analytic tail counts and inequalities are separate arguments. -/
namespace Rossby
open Lean.Grind
variable {R : Type} [CommRing R]

def den (p q A B H : R) := p*A + q*B - (p+q)*H
def num (p q A B H : R) := (p*B+q*A)*H - (p+q)*A*B

theorem clear (p q A B H F : R) :
    p*(B+F)*(H+F) + q*(A+F)*(H+F) - (p+q)*(A+F)*(B+F) =
    num p q A B H - den p q A B H * F := by
  unfold den num
  grind

theorem eliminate (p q A B H : R) :
    (p+q)*num p q A B H + (p*B + q*A)*den p q A B H = p*q*(A-B)^2 ∧
    num p q A B H + den p q A B H * H = -(p+q)*(A-H)*(B-H) := by
  unfold den num
  grind

def D (p q u v : R) := den p q (p^2 + u^2) (q^2 + v^2) ((p+q)^2 + (u-v)^2)
def N (p q u v : R) := num p q (p^2 + u^2) (q^2 + v^2) ((p+q)^2 + (u-v)^2)
def quintic (n : R) :=
  632478*n^5 + 4600765*n^4 + 11678756*n^3 + 12908722*n^2 + 6075174*n + 591925

theorem family (n : R) :
    D (42*n+11) (22*n+85) (51*n+48) (99*n+80) = 201760 ∧
    N (42*n+11) (22*n+85) (51*n+48) (99*n+80) = 800 * quintic n := by
  unfold D N den num quintic
  grind

theorem setting : 5 * quintic (184 : Int) = 1261 * 550119668618845 := by decide +kernel
#print axioms clear
#print axioms eliminate
#print axioms family
#print axioms setting
end Rossby
