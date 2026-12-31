import Std
/-! The screen in studies/cell/grid.csv lists the outer box counts
of the six surviving four-size choices and the maximum discarded count.
The 5-size lower witness in bounds.csv uses 2^20 slabs and 2^30 vertical ticks.
The domain area is (π-1)/3. The supplied geometric enclosures and elementary
bounds 3.14 < π < 22/7 are inputs, not reconstructed by this file. -/
namespace Cells
def boxCounts : List Nat := [2618088,2637754,2615576,2617942,2646376,2618900,2607692]
def lowerFive : Rat := 739115557087777 / 2^50
def maxFour : Rat := 2646376 / 2048^2

theorem certificate :
    (boxCounts.all fun x => x ≤ 2646376) = true ∧
    maxFour < (9/10)*((314/100-1)/3) ∧
    (9/10)*((22/7-1)/3) < lowerFive := by decide +kernel

theorem threshold (pi area4 area5 : Rat) (l : 314/100 ≤ pi) (h : pi ≤ 22/7)
    (u : area4 ≤ maxFour) (v : lowerFive ≤ area5) :
    area4 < (9/10)*((pi-1)/3) ∧ (9/10)*((pi-1)/3) < area5 := by
  have a := certificate.2.1
  have b := certificate.2.2
  grind
theorem subsets : 51*50*49*48/24 = (249900:Nat) ∧
    51*50*49*48*47/120 = (2349060:Nat) := by decide +kernel
#print axioms certificate
#print axioms threshold
#print axioms subsets
end Cells
