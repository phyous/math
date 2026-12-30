import Std

namespace StudyOrigami

/-! A block of adjacent selected faces has b.size crease vertices.
    Parity is the minimum possible number of valleys, either zero or one.
    All same-parity counts up to b.size occur, hence the width below. -/
structure Block where
  size : Nat
  parity : Nat
  pos : 0 < size
  bit : parity ≤ 1

def width (b : Block) := b.size - b.parity - (b.size - b.parity) % 2
def axes : List Block → Nat
  | [] => 0
  | b::bs => b.size - 1 + axes bs
def vertices : List Block → Nat
  | [] => 0
  | b::bs => b.size + vertices bs
def spanWidth : List Block → Nat
  | [] => 0
  | b::bs => width b + spanWidth bs

theorem block (b : Block) :
    2*(b.size - 1) ≤ b.size + width b := by
  have := b.pos
  have := b.bit
  unfold width
  omega

theorem tightBlock (b : Block) (bound : width b ≤ 2)
    (tight : 2*(b.size - 1) = b.size + width b) :
    b.parity = 1 ∧ (b.size = 2 ∨ b.size = 4) := by
  have := b.pos
  have := b.bit
  unfold width at *
  omega

theorem sumBound (bs : List Block) :
    2*axes bs ≤ vertices bs + spanWidth bs := by
  induction bs with
  | nil => decide
  | cons b bs ih =>
    have := block b
    simp only [axes,vertices,spanWidth]
    omega

theorem equality (bs : List Block) (bound : spanWidth bs ≤ 2)
    (tight : 2*axes bs = vertices bs + spanWidth bs) :
    ∀ b ∈ bs, b.parity = 1 ∧ (b.size = 2 ∨ b.size = 4) := by
  induction bs with
  | nil => simp
  | cons b bs ih =>
    have hb := block b
    have hs := sumBound bs
    simp only [axes,vertices,spanWidth] at bound tight
    intro c hc
    rcases List.mem_cons.mp hc with eq | mem
    · subst c
      exact tightBlock b (by omega) (by omega)
    · exact ih (by omega) (by omega) c mem

theorem extreme (n : Nat) (bs : List Block) (count : vertices bs = 2*n)
    (bound : spanWidth bs ≤ 2) :
    axes bs ≤ n+1 ∧ (axes bs = n+1 → spanWidth bs = 2 ∧
       ∀ b ∈ bs, b.parity = 1 ∧ (b.size = 2 ∨ b.size = 4)) := by
  have := sumBound bs
  constructor
  · omega
  intro h
  exact ⟨by omega, equality bs bound (by omega)⟩

#print axioms block
#print axioms tightBlock
#print axioms sumBound
#print axioms equality
#print axioms extreme
end StudyOrigami
