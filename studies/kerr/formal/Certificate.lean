import Std
/-!
B9 finite certificate. No mathlib or oracle. This file concerns only the
algebraic part of the problem. It assumes the function class in the note.
-/
namespace B9

-- Coefficient of x^n in (1-x)^(3/2), specified by the binomial recurrence.
def radical : Nat → Rat
  | 0 => 1
  | n+1 => radical n * ((2 : Rat) * n - 3) / (2 * (n+1 : Rat))

def P : List Rat :=
  [-45115/48, -162765/32, -887113/256, -83933/192,
    569857/4096, 134193/4096, -15/1024]
def Q : List Rat :=
  [45115/48, 34535/16, 82303/128, 37851/512, 18573/2048]

def coefficient (n : Nat) : Rat :=
  P[n]?.getD 0 + ((List.range (n+1)).map fun j =>
    Q[j]?.getD 0 * radical (n-j)).sum

set_option maxRecDepth 8000
set_option maxHeartbeats 4000000

theorem series :
    (List.range 17).map coefficient =
    [0, -69405/16, -1461117/256, -705875/1536, 1783217/4096, 304479/2048,
     2693335/49152, 1882187/65536, 9331969/524288, 37778015/3145728,
     4497015/524288, 107157425/16777216, 494399533/100663296, 520057741/134217728,
     1675911495/536870912, 16488031825/6442450944, 73172046935/34359738368] := by
  decide +kernel

-- Differences of two proposed solutions with equal coefficients of x^0
-- through x^11. The hypotheses are the coefficient equations with denominators
-- cleared. Each q_j multiplies x^j (1-x)^(3/2).
theorem unique (p0 p1 p2 p3 p4 p5 p6 q0 q1 q2 q3 q4 : Rat)
    (h0 : 1*p0 + 1*q0 = 0)
    (h1 : 2*p1 - 3*q0 + 2*q1 = 0)
    (h2 : 8*p2 + 3*q0 - 12*q1 + 8*q2 = 0)
    (h3 : 16*p3 + 1*q0 + 6*q1 - 24*q2 + 16*q3 = 0)
    (h4 : 128*p4 + 3*q0 + 8*q1 + 48*q2 - 192*q3 + 128*q4 = 0)
    (h5 : 256*p5 + 3*q0 + 6*q1 + 16*q2 + 96*q3 - 384*q4 = 0)
    (h6 : 1024*p6 + 7*q0 + 12*q1 + 24*q2 + 64*q3 + 384*q4 = 0)
    (h7 : 9*q0 + 14*q1 + 24*q2 + 48*q3 + 128*q4 = 0)
    (h8 : 99*q0 + 144*q1 + 224*q2 + 384*q3 + 768*q4 = 0)
    (h9 : 143*q0 + 198*q1 + 288*q2 + 448*q3 + 768*q4 = 0)
    (h10 : 429*q0 + 572*q1 + 792*q2 + 1152*q3 + 1792*q4 = 0)
    (h11 : 663*q0 + 858*q1 + 1144*q2 + 1584*q3 + 2304*q4 = 0)
    : p0 = 0 ∧ p1 = 0 ∧ p2 = 0 ∧ p3 = 0 ∧ p4 = 0 ∧ p5 = 0 ∧ p6 = 0 ∧ q0 = 0 ∧ q1 = 0 ∧ q2 = 0 ∧ q3 = 0 ∧ q4 = 0 := by
  grind

#print axioms series
#print axioms unique

-- Projected radial recurrence. These are the polynomial identities after
-- clearing denominators. They do not assume the Coulomb representation.
-- For k >= 6 the two coefficient ratios coincide. For k >= 5 the two
-- linear corrections agree up to exactly the change in the matching factor.
theorem branchStep (k t : Rat) :
    ((k+1-2)*(t-2+k-1)) * ((k-5)*(k-5-1-2*(-3))) =
    ((k-5+1-(-3))*(t-(-3)+(k-5)-1)) * (k*(k-1-2*2)) := by
  grind

theorem linearShift (k t : Rat) :
    (8*t*((6 : Rat) - 3*(2-k)) - 8*t*(6 + 2*(-3-(k-5)))) =
    (-10*t)*(4*(2-k)) := by
  grind

theorem resonances (t b z : Rat) :
    -(2*b)^2 * (t-2)*(t-1)*t*b*2*z +
    (2*b)^3 * (t-2)*(t-1)*t*z = 0 := by
  grind

#print axioms branchStep
#print axioms linearShift
#print axioms resonances
end B9
