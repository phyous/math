import Std

/-! Sharp lower witnesses on the squared radial axis.
Use R/324 for the first three, R/20000 for the last. Index 6 is empty for both.
Each statement works for the whole corresponding range of R. -/
namespace StudyPowder

set_option maxRecDepth 8192
set_option maxHeartbeats 3000000

def atom (a x : Nat) : Nat := if a == x then 1 else 0

def sq (a x : Nat) : Nat :=
  atom a x + atom (2*a) x + atom (4*a) x + 2 * atom (5*a) x

def tri (a x : Nat) : Nat :=
  atom a x + atom (3*a) x + atom (4*a) x

def sameUntil (a b : Nat → Nat) (stop : Nat) : Bool :=
  ((List.range stop).all fun x => a x == b x) && (a stop != b stop)

def middleSq (x : Nat) := sq 162 x + sq 243 x
def middleTri (x : Nat) := tri 162 x + tri 243 x + tri 324 x
def topSq (x : Nat) := sq 144 x + 2 * sq 160 x + sq 216 x + 2 * sq 240 x + sq 324 x
def topTri (x : Nat) := tri 144 x + 2 * tri 160 x + tri 216 x + 2 * tri 240 x +
  tri 288 x + 2 * tri 320 x + tri 324 x

theorem narrow : sameUntil (sq 324) (tri 324) 648 = true := by decide +kernel
theorem middle : sameUntil middleSq middleTri 729 = true := by decide +kernel
theorem wide : sameUntil topSq topTri 800 = true := by decide +kernel

theorem distinguish (a b : Nat → Nat) (stop : Nat) (h : sameUntil a b stop = true) :
    (∀ n, n < stop → a n = b n) ∧ a stop ≠ b stop := by
  simp [sameUntil,List.all_eq_true] at h
  exact h

-- A detector with arbitrary integer response below and at the fourth cutoff.
def readSq (f : Nat → Int) (n : Nat) : Int :=
  f n + f (2*n) + f (4*n) + 2*f (5*n)

def readTri (f : Nat → Int) (n : Nat) : Int :=
  f n + f (3*n) + f (4*n)

def dose (p : Nat → Int) :=
  4*p 8100 + p 8748 + 8*p 9000 + 2*p 9720 + 16*p 10000 +
  4*p 12150 + p 13122 + 8*p 13500 + 2*p 14580 + 16*p 15000 +
  4*p 18225 + p 19683

def bonus (p : Nat → Int) :=
  4*p 16200 + p 17496 + 8*p 18000 + 2*p 19440 + 16*p 20000

theorem fourth (f : Nat → Int) (h : ∀ j, 50000 < j → f j = 0) :
    dose (readSq f) - (dose (readTri f) + bonus (readTri f)) = 32 * f 50000 := by
  simp only [dose, bonus, readSq, readTri, Nat.reduceMul]
  simp (disch := decide) only [h]
  omega

-- For a missing index t above the shorter scan, the first observation at 9t/10
-- involves no sixth-ring term. A second observation, when needed, is at 81t/100.
theorem descent (u r t : Int) (hr : 81*r < 200*u) (lo : 9*r < 20*t)
    (hi : 2*t ≤ r) : 2*r < 5*t ∧ 81*t < 100*u := by omega

theorem inverseSamples (high inner first second : Int)
    (one : first = high - 2*inner) (two : second = inner) :
    high = first + 2*second := by omega

#print axioms narrow
#print axioms middle
#print axioms wide
#print axioms distinguish
#print axioms fourth
#print axioms descent
#print axioms inverseSamples
end StudyPowder
