import Std

/- Exact optical phase certificates. X = xn/xd, Y = yn/yd.
   The phase q at order n solves q*(X-q) = n^2*Y on [0,X/2].
   Only natural-number comparisons are needed for the four designs.
   The exclusion of other labels and the large-bandwidth proof are separate. -/
namespace StudyTalbot
open Lean.Grind

def strip (xn xd yn yd n j : Nat) : Bool :=
  let a := 100*j - 1
  let c := 100*j + 1
  let y := 10000 * n^2 * yn * xd
  decide (0 < j ∧ 2*c*xd < 100*xn ∧
          a*(100*xn - a*xd)*yd ≤ y ∧ y ≤ c*(100*xn - c*xd)*yd)

def active (xn xd yn yd n j : Nat) (upper : Bool) : Bool :=
  let p := if upper then 100*j+1 else 100*j-1
  decide (p*(100*xn-p*xd)*yd = 10000*n^2*yn*xd)

def design (xn xd yn yd i : Nat) (labels : List Nat) : Bool :=
  let b := labels.length
  decide (0 < xd ∧ 0 < yd ∧ 0 < yn ∧ 4*b^2*yn*xd^2 < xn^2*yd) &&
  (List.range b).all (fun k => strip xn xd yn yd (k+1) labels[k]!) &&
  active xn xd yn yd i labels[i-1]! false &&
  active xn xd yn yd b labels[b-1]! true

theorem nine : design 15837849 32500 4694764207 1625000 3
    [6,25,61,129] = true := by decide +kernel

theorem eleven : design 9411491199 3004900 12596573885161 150245000 4
    [27,111,263,512,969] = true := by decide +kernel

theorem thirteen : design 541238023809 26524100 3735875300995019 1326205000 5
    [139,568,1329,2520,4400,8564] = true := by decide +kernel

theorem fifteen : design 19925659 500 995260773 25000 4
    [1,4,9,16,25,36,49] = true := by decide +kernel

variable {R : Type} [CommRing R]

-- Cleared ratio inversion, with r = g_n/g_i, h = 1-sqrt(1-i²/G).
theorem inversion (a b r : R) :
    (2*(b*r-a))*(2*(b*r^2-a)-2*(b*r-a)) =
      4*b*r*(r-1)*(b*r-a) := by grind

-- Central sixth difference of an even polynomial of degree at most four.
theorem quartic (a b h : R) :
    2*(a*(3*h)^2 + b*(3*h)^4) - 12*(a*(2*h)^2 + b*(2*h)^4) +
      30*(a*h^2 + b*h^4) = 0 := by grind

#print axioms nine
#print axioms eleven
#print axioms thirteen
#print axioms fifteen
#print axioms inversion
#print axioms quartic
end StudyTalbot
