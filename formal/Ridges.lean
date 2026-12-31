import Std

namespace StudyRidges
set_option maxRecDepth 10000
set_option maxHeartbeats 9000000

/- The KMO-type matched triples have i+j=2h with −2r≤i,j<2r and
   −r≤h<r. For nonnegative h, j is automatic precisely in this interval. -/
theorem rightInterval (r h i : Int) (_hr : 0 ≤ r) (hh : 0 ≤ h) (_hn : h < r) :
    (-2*r ≤ i ∧ i < 2*r ∧ -2*r ≤ 2*h-i ∧ 2*h-i < 2*r) ↔
    2*h-2*r+1 ≤ i ∧ i < 2*r := by omega

theorem leftInterval (r h i : Int) (_hr : 0 ≤ r) (hh : 0 ≤ h) (_hn : h < r) :
    (-2*r ≤ i ∧ i < 2*r ∧ -2*r ≤ -2*(h+1)-i ∧ -2*(h+1)-i < 2*r) ↔
    -2*r ≤ i ∧ i < 2*r-2*h-1 := by omega

def matched (r : Int) : Nat → Int
  | 0 => 0
  | j+1 => matched r j + 2*(4*r-2*j-1)

theorem sumMatched (r : Int) (n : Nat) :
    matched r n = 8*r*n-2*n*n := by
  induction n with
  | zero => simp [matched]
  | succ j ih =>
    rw [matched, ih, Int.natCast_add, Int.natCast_one]
    grind

theorem gain (r : Nat) :
    2 * 32 * (matched r r - (r : Int)*(2*r-1)) =
    2 * (128*r*r + 32*r : Int) := by
  rw [sumMatched]
  grind

/- Enclosures for exp(−t²/2). The paper supplies the remainder proof.
   The finite comparisons at the most delicate sign tests are checked here. -/
def series (x : Rat) : Nat → Rat × Rat
  | 0 => (1,1)
  | j+1 =>
    let p := series x j
    let t := p.2*x/(j+1 : Rat)
    (p.1+t,t)

def hLo (t : Rat) : Rat :=
  let x := t*t/2
  let s := series x 32
  t/(s.1+s.2*x/(33-x))

def hHi (t : Rat) : Rat := t/(series (t*t/2) 32).1

theorem periodicSwitch :
    hHi (518/550) - hLo (981/1000) + hHi (3979/1000) < -39/100000 ∧
    hLo (524/550) - hHi (978/1000) + hLo (3982/1000) > 33/100000 := by
  decide +kernel

def Dmin : Rat := (283/100)*(31/32)
def Dmax : Rat := (283/100)*(33/32)
def edge : Rat := 995/1000
def a : Rat := 11/10

theorem outerSigns :
    (978/1000)*hLo edge - hHi ((Dmin-a*edge)/2) > 6/1000 ∧
    hLo edge - (1022/1000)*hHi ((Dmax-2*edge)/a) > 2/1000 ∧
    (978/1000)*hLo ((Dmax-2*(8/100))/a) - hHi (8/100) > 1/100 ∧
    hLo (33/100) - (979/1000)*hHi ((Dmin-2*(33/100))/a) > 3/1000 := by
  decide +kernel

#print axioms rightInterval
#print axioms leftInterval
#print axioms sumMatched
#print axioms gain
#print axioms periodicSwitch
#print axioms outerSigns
end StudyRidges
