import Std
namespace StudyFormation

/- Inflating a sector packet by the work from d-1 other sectors forces
a majority site. Dropping d-1 satellite copies and undoing the inflation
leaves exactly the required central multiplicity. -/
theorem sector (d N x L leftover C : Int)
    (hd : 2 ≤ d) (hn : 0 < N) (hx : 0 < x) (hL : 0 ≤ L)
    (majority : x+(d-1)*N ≤ C)
    (total : C+d*L = d*N) (separate : leftover+L = N) :
    d*N < 2*C ∧ d*leftover = C ∧ x ≤ leftover := by
  have p := Int.mul_nonneg (show 0 ≤ d-2 by omega) (show 0 ≤ N by omega)
  have q := Int.mul_nonneg (show 0 ≤ d-1 by omega) hL
  have r := congrArg (fun t : Int => d*t) separate
  grind

/- A partial orbit transfer of u robots per site to a fixed slot.
   All original packets have the same size and distinct sources.
   No split packet needs to switch destination. -/
theorem partialMove (count source u assigned present limit score : Int)
    (hc : 1 ≤ count) (hs : u ≤ source) (hu : 1 ≤ u)
    (hb : 0 ≤ assigned)
    (cap : assigned + present + count*source = limit) :
    0 ≤ source-u ∧ present+count*u ≤ limit ∧
    assigned+(present+count*u)+count*(source-u) = limit ∧
    score < score+count*u := by
  have p := Int.mul_pos hc hu
  have q := Int.mul_nonneg (show 0 ≤ count by omega) (show 0 ≤ source-u by omega)
  grind

/- In a constant support phase, if everybody in each orbit shares
one label, the number of orbits bounds the number of labels. -/
theorem orbitCount (labels : List Nat) (m : Nat)
    (represented : ∀ i < m, i ∈ labels) :
    m ≤ labels.length := by
  have sub : (List.range m) ⊆ labels := by
    intro i h
    exact represented i (List.mem_range.mp h)
  have p := List.Nodup.length_le_of_subset (List.nodup_range) sub
  simpa using p

/- For the (12,2,2) target the only small packets that can
supply satellites are individual twos and pairs of ones. -/
theorem eightPackets (ones twos rest : Nat)
    (slots : 8 ≤ ones+twos+rest)
    (volume : ones+2*twos+3*rest ≤ 16) :
    2 ≤ twos + ones/2 := by omega

theorem sevenWitness : 1+1+1+3+3+3+4 = 16 ∧ (3:Nat)/2 < 2 := by decide

/- A proper rotation matching displacements in two nonparallel
directions cannot translate their common center.
   (u,v) and (x,y) are physical directions, s,t the two signed
   differences in displacement lengths along those directions. -/
open Lean.Grind Lean.Grind.OrderedRing
theorem direction {R : Type} [CommRing R] [LE R] [LT R]
    [Std.IsLinearOrder R] [Std.LawfulOrderLT R] [OrderedRing R]
    (u v x y s t : R)
    (one : s*u = t*x) (two : s*v = t*y)
    (indep : u*y ≠ v*x) :
    s = 0 := by
  have p := congrArg (fun z : R => z*y) one
  have q := congrArg (fun z : R => z*x) two
  have d : s*(u*y-v*x) = 0 := by grind
  have ne : u*y-v*x ≠ 0 := by grind
  by_cases z : s = 0
  · exact z
  · rcases (show 0 < s ∨ s < 0 by grind) with i|i <;>
    rcases (show 0 < u*y-v*x ∨ 0 < -(u*y-v*x) by grind) with j|j
    · have := mul_pos i j
      grind
    · have := mul_pos i j
      grind
    · have := mul_pos (show 0 < -s by grind) j
      grind
    · have := mul_pos (show 0 < -s by grind) j
      grind

#print axioms sector
#print axioms partialMove
#print axioms orbitCount
#print axioms eightPackets
#print axioms sevenWitness
#print axioms direction

end StudyFormation
