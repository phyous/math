import Std
/-!
Standalone verification of four prospective B9 coefficients and ten leading
precession corrections. The coefficient class, normalization, and physical
identification of the two generating functions are assumptions.
-/
namespace Additional
set_option maxRecDepth 16000
set_option maxHeartbeats 10000000

-- For n≥17 the degree-six polynomial cannot contribute. Each term here
-- is one summand of [x^n] (1-x)^(3/2) Q(x).
def s : Nat → Rat
 | 0 => 1
 | n+1 => s n * (2*(n:Rat)-3)/(2*((n:Rat)+1))
def tail (n : Nat) : Rat :=
  (45115/48)*s n + (34535/16)*s (n-1) + (82303/128)*s (n-2)
    + (37851/512)*s (n-3) + (18573/2048)*s (n-4)

theorem b9Extension : [tail 17,tail 18,tail 19,tail 20] =
    [123335169889/68719476736,210202021567/137438953472,
     1446987050925/1099511627776,1255836864975/1099511627776] := by
  decide +kernel

-- Direct convolution of the formal log of B and B^N, B = 1 - 4z/3 + z^2/2.
-- The coefficients h_n of B'/B obey h_0=-4/3, h_1=-7/9,
-- h_{n+2}=4h_{n+1}/3-h_n/2. Iterate lists to avoid branching recursion.
def row (N : Nat) : List Rat :=
  Nat.rec [1] (fun i xs =>
    (List.range (2*i+3)).map fun j =>
      xs[j]?.getD 0 - (if j>0 then (4:Rat)/3 * xs[j-1]?.getD 0 else 0)
                     + (if j>1 then (1:Rat)/2 * xs[j-2]?.getD 0 else 0)) N
def deriv (k : Nat) : Rat :=
  (Nat.rec (motive := fun _ => Rat × Rat) ((-4/3 : Rat),(-7/9 : Rat)) (fun _ z =>
     (z.2, 4/3*z.2 - z.1/2)) k).1
def corrections (N k : Nat) : Rat :=
  let terms := row N
  let logs := (List.range k).map fun r => deriv r / ((r:Rat)+1)
  let factor : Rat := if N == 7 then -1560060/7 else -4680180/7
  factor * ((List.range k).map fun j =>
     terms[j]?.getD 0 * logs[k-1-j]?.getD 0).sum

theorem angular : ([19,20,21,22,23,24,25] : List Nat).map (corrections 7) =
  [1415879746037/84833493174144,31902379453963/9501351235504128,
   117396186233749/149646281959190016,6270509217695/30180762748071936,
   6457311600101/105363198522286848,383290461365887/19310200747357298688,
   5547953629666733/796545780828488570880] := by decide +kernel

theorem energy : ([21,22,23] : List Nat).map (corrections 8) =
  [393807779245/28213854064704,377382794278093/149646281959190016,
   1366940755301777/2581398363796027776] := by decide +kernel

#print axioms b9Extension
#print axioms angular
#print axioms energy
end Additional
