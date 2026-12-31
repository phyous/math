import Std

namespace StudyDissipation

-- Entries of M = diag(d)-H and the two hit probabilities at each end.
structure Cell where
  m : Rat
  ai : Rat
  bi : Rat
  aj : Rat
  bj : Rat

def total (f : Cell → Rat) : List Cell → Rat
  | [] => 0
  | x :: xs => f x + total f xs

def skew (e : Cell) := e.m*(e.ai*e.bj-e.bi*e.aj)
def energy (e : Cell) := e.m*(e.ai-e.bi)*(e.aj-e.bj)
def backward (e : Cell) := e.m*e.ai*(e.aj-e.bj)
def forward (e : Cell) := e.m*(e.ai-e.bi)*e.bj

theorem expansion (l : List Cell) :
    total skew l = total energy l - total backward l + total forward l := by
  induction l with
  | nil => simp only [total]; grind
  | cons e l ih =>
    simp only [total]
    have he : skew e = energy e - backward e + forward e := by
      dsimp [skew, energy, backward, forward]
      grind
    grind

theorem harmonic_identity (l : List Cell)
    (left : total backward l = 0) (right : total forward l = 0) :
    total skew l = total energy l := by
  rw [expansion, left, right]
  grind

open Lean.Grind
variable {R : Type} [CommRing R]

theorem reverse_pair (f g ai aj bi bj : R) :
    (1-ai*bj)*(f-g)+(1-aj*bi)*(g-f) =
    -f*(ai*bj-bi*aj) - g*(aj*bi-bj*ai) := by
  grind

theorem dirichlet_edge (f u v : R) :
    f*(u-v)^2 = f*u^2+f*v^2-2*f*u*v := by
  grind

theorem final_budget (all ss entropy vis : Rat)
    (h : all ≤ entropy + vis)
    (q : ss ≤ entropy - vis) :
    all + ss ≤ 2*entropy := by
  grind

#print axioms expansion
#print axioms harmonic_identity
#print axioms reverse_pair
#print axioms dirichlet_edge
#print axioms final_budget
end StudyDissipation
