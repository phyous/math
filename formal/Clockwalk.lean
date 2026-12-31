import Std

/-! Exact jitter certificate and moment identities for the quantum path. -/
namespace StudyClockwalk
open Lean.Grind
set_option maxHeartbeats 16000000
set_option maxRecDepth 8000

def fact : Nat → Nat
  | 0 => 1
  | n+1 => (n+1)*fact n

def choose (n j : Nat) : Nat := fact n / (fact j * fact (n-j))
def d := 18
def ids := List.range 19
def b := 2*(10^9)^2
def den := b^d * fact d

-- Integrals of y^(2r) times the test polynomial, using arcsine moments.
def moments (f : List Nat) (r : Nat) : Nat :=
  (ids.map fun j => f[j]! * choose (2*(r+j)) (r+j)).sum

-- The ith even coefficient after applying the Taylor polynomial, scaled by den.
def coeff (a : Nat) (f : List Nat) (i : Nat) : Nat :=
  ((List.range (19-i)).map fun r =>
    let k := i+r
    a^k * b^(d-k) * (fact d / fact k) * choose (2*k) (2*i) * moments f r).sum

def low : List Nat := [
  10000000000000000000000000000000000000000000000000000000000,
  1887060077997526666880387959953397708707199517539645063193,
  163395571409390616873143637754017376605811633790337673552,
  8944800230820468739886182900831159059123005882099581554,
  354105628364244246377349847493877175479092795090362817,
  10917569218023266501312948813739696278054489889933475,
  274741374556989537740341014920113373899037645077223,
  5828452275437654268511935229780103833330412966077,
  106719379728678317260374036511018523073367684789,
  1717024241396788560188424300703475421270217228,
  24618548070680620750843830190539974720429988,
  318102575621743479944324552989146510427384,
  3733962617544076149792860434298140248485,
  39792100009260554539378411265409792243,
  373968425668365221669395311806234914,
  2824560746370098394485384996925296,
  14246556860373793625927474942991,
  35133534745708875327805560282,
  21419071884839584700935303]
def high : List Nat := [
  10000000000000000000000000000000000000000000000000000000000,
  1887060089458333131200765285787701722278075514987441138931,
  163395573292229951789235060067194548595637553657172803987,
  8944800379928525442608055904560859180482483390210004932,
  354105636027418422606760281754363669868990758087992614,
  10917569507320866547988128027070603716762875838119399,
  274741383149818831366295303943434977411689900275660,
  5828452485230354178337295749857284783028593824618,
  106719384068654889627049625393035233491688018478,
  1717024319183033251450766145663198838103685894,
  24618549299344028800279900162056683523715976,
  318102592953231479890194167814224247305570,
  3733962837885086141609292734141329858942,
  39792102531085429883791463516869319977,
  373968450826883467009002312539810230,
  2824560944921644540659144867602113,
  14246557889490108062659164666225,
  35133537315954314647588224730,
  21419073443637317234538381]

def below (v : Nat) : Bool :=
  let a := v*v
  let top := (16*a)^(d+1)*(d+2)
  let bot := (d+1)*(b*(d+2)-16*a)
  16*a < b*(d+2) && low.length == 19 && (ids.all fun i =>
    low[i]! > 0 && coeff a low i * bot + (if i == 0 then top * moments low 0 else 0)
      < 2*den*low[i]!*bot)

def above (v : Nat) : Bool :=
  high.length == 19 && (ids.all fun i =>
    high[i]! > 0 && 2*den*high[i]! < coeff (v*v) high i)

theorem lowerEndpoint : below 484846237 = true := by decide +kernel
theorem upperEndpoint : above 484846238 = true := by decide +kernel

-- Four sign values stand for two eigenvalue pairs. No division is needed.
theorem phase {R : Type} [CommRing R] (a b c d : R) :
    (a+b)*(c+d)+(a-b)*(c-d)=2*(a*c+b*d) := by grind

-- Error for a rounded total within a block. k is the block size, A
-- is its target covariance coefficient and v is the added variance.
theorem rounding {R : Type} [CommRing R] (k A v : R) :
    (k-k*k*A+v)-k = -A*(k*(k-1))+(v-k*A) := by grind

def live (k : Nat) : List (Nat × Nat) :=
  (List.range k).flatMap fun i => ((List.range k).filter (fun j =>
    i < j && i != 0 && i != 1 && j != 0 && j != 1)).map (i, ·)

theorem coverage :
    (live 8).length = 15 ∧ (live 9).length = 21 ∧
    (15:Rat)*21/(28*36) = 5/16 ∧ (5:Rat)/16/97 > 101/(100*322) := by
  decide +kernel

#print axioms lowerEndpoint
#print axioms upperEndpoint
#print axioms phase
#print axioms rounding
#print axioms coverage
end StudyClockwalk
