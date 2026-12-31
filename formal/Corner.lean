import Std
namespace StudyCorner
set_option maxRecDepth 8000
set_option maxHeartbeats 6000000

-- Coefficients of P(X, X+Y) for a homogeneous binary form with
-- coefficients in ascending powers of X. Each row is a binomial expansion.
def lowerHalf : List Int → List Int
  | [a0, a1, a2, a3, a4] =>
    [1*a0,
     4*a0 + 1*a1,
     6*a0 + 3*a1 + 1*a2,
     4*a0 + 3*a1 + 2*a2 + 1*a3,
     1*a0 + 1*a1 + 1*a2 + 1*a3 + 1*a4]
  | [a0, a1, a2, a3, a4, a5] =>
    [1*a0,
     5*a0 + 1*a1,
     10*a0 + 4*a1 + 1*a2,
     10*a0 + 6*a1 + 3*a2 + 1*a3,
     5*a0 + 4*a1 + 3*a2 + 2*a3 + 1*a4,
     1*a0 + 1*a1 + 1*a2 + 1*a3 + 1*a4 + 1*a5]
  | [a0, a1, a2, a3, a4, a5, a6] =>
    [1*a0,
     6*a0 + 1*a1,
     15*a0 + 5*a1 + 1*a2,
     20*a0 + 10*a1 + 4*a2 + 1*a3,
     15*a0 + 10*a1 + 6*a2 + 3*a3 + 1*a4,
     6*a0 + 5*a1 + 4*a2 + 3*a3 + 2*a4 + 1*a5,
     1*a0 + 1*a1 + 1*a2 + 1*a3 + 1*a4 + 1*a5 + 1*a6]
  | [a0, a1, a2, a3, a4, a5, a6, a7] =>
    [1*a0,
     7*a0 + 1*a1,
     21*a0 + 6*a1 + 1*a2,
     35*a0 + 15*a1 + 5*a2 + 1*a3,
     35*a0 + 20*a1 + 10*a2 + 4*a3 + 1*a4,
     21*a0 + 15*a1 + 10*a2 + 6*a3 + 3*a4 + 1*a5,
     7*a0 + 6*a1 + 5*a2 + 4*a3 + 3*a4 + 2*a5 + 1*a6,
     1*a0 + 1*a1 + 1*a2 + 1*a3 + 1*a4 + 1*a5 + 1*a6 + 1*a7]
  | _ => [-1]

def passes : Nat → List Int → Bool
  | 0, a => a.all (0 ≤ ·)
  | k+1, a => a.all (0 ≤ ·) ||
    (passes k (lowerHalf a) && passes k (lowerHalf a.reverse))

def falling (n : Nat) : Nat → Nat
  | 0 => 1
  | k+1 => falling n k * (n-k)

def oddProduct : Nat → Nat
  | 0 => 1
  | k+1 => oddProduct k * (2*k+1)

def multiplicities (l : List Nat) : Nat :=
  ((List.range (l.sum+1)).map fun j =>
    let m := l.count j
    falling m m).prod

def moment (n : Nat) (l : List Nat) : Nat :=
  falling n l.length * (l.map oddProduct).prod / multiplicities l

-- Coefficients of the special squared coordinate raised to j.
def restricted (s j : Nat) (l : List Nat) : Nat :=
  if j == 0 then falling s l.length / multiplicities l
  else l.count j * falling s (l.length-1) / multiplicities l

abbrev Form := List (List Nat × Int)

def mean (n : Nat) (f : Form) : Int :=
  (f.map fun (l,c) => c * moment n l).sum

def row (k s : Nat) (f : Form) : List Int :=
  (List.range (k+1)).map fun j =>
    (f.map fun (l,c) => c * restricted s j l).sum

def form4 : Form :=
  [([7], 0),
   ([1, 6], 1),
   ([2, 5], -7),
   ([3, 4], 12),
   ([1, 1, 5], -15),
   ([1, 2, 4], 59),
   ([1, 3, 3], -218),
   ([2, 2, 3], 143),
   ([1, 1, 1, 4], 208),
   ([1, 1, 2, 3], -592),
   ([1, 2, 2, 2], 1851)]

theorem obstruction4 :
    mean 4 form4 = -12 ∧
    ((List.range 4).all fun i => passes 6 (row 7 i form4)) = true := by
  decide +kernel

#print axioms obstruction4

def form5 : Form :=
  [([6], 1),
   ([1, 5], -8),
   ([2, 4], 19),
   ([3, 3], -7),
   ([1, 1, 4], 55),
   ([1, 2, 3], -120),
   ([2, 2, 2], 583),
   ([1, 1, 1, 3], -95),
   ([1, 1, 2, 2], 56),
   ([1, 1, 1, 1, 2], 132)]

theorem obstruction5 :
    mean 5 form5 = -15 ∧
    ((List.range 5).all fun i => passes 7 (row 6 i form5)) = true := by
  decide +kernel

#print axioms obstruction5

def form28 : Form :=
  [([5], 0),
   ([1, 4], 640),
   ([2, 3], -640),
   ([1, 1, 3], -622),
   ([1, 2, 2], 744),
   ([1, 1, 1, 2], -122),
   ([1, 1, 1, 1, 1], 273)]

theorem obstruction28 :
    mean 28 form28 = -1512 ∧
    ((List.range 28).all fun i => passes 10 (row 5 i form28)) = true := by
  decide +kernel

#print axioms obstruction28

def form53 : Form :=
  [([4], 479),
   ([1, 3], -138),
   ([2, 2], 222),
   ([1, 1, 2], -7),
   ([1, 1, 1, 1], 6)]

theorem obstruction53 :
    mean 53 form53 = -4929 ∧
    ((List.range 53).all fun i => passes 13 (row 4 i form53)) = true := by
  decide +kernel

#print axioms obstruction53

-- A node stores s, numerator and denominator of x, and its positive
-- multiplier after clearing all local and common denominators.
abbrev Node := Nat × Nat × Nat × Nat

def term (l : List Nat) (k : Nat) (z : Node) : Nat :=
  let (s, a, b, w) := z
  w * ((List.range (k+1)).map fun j =>
    a^j * b^(k-j) * restricted s j l).sum

def passesMoment (n k d : Nat) (nodes : List Node) (l : List Nat) : Bool :=
  (l.sum == k) && (nodes.map (term l k)).sum == d * moment n l

def nodes3 : List Node :=
  [(0, 1, 1, 3386041746650657740800),
   (1, 2, 1, 17203628921254997760),
   (1, 3, 1, 4070081854127402190),
   (1, 19, 1, 8981220020850),
   (2, 1, 7, 135712995679415),
   (2, 1, 1, 18625563114485846748),
   (2, 5, 1, 54981015440620500),
   (2, 6, 1, 3760392576085992),
   (2, 22, 1, 196379200600),
   (2, 23, 1, 676261674585)]

theorem attain3 :
    (nodes3.all fun z => 0 < z.2.2.2) = true ∧
    ([[8],
      [1, 7],
      [2, 6],
      [3, 5],
      [4, 4],
      [1, 1, 6],
      [1, 2, 5],
      [1, 3, 4],
      [2, 2, 4],
      [2, 3, 3]].all
      (passesMoment 3 8 46076927512936320 nodes3)) = true := by
  decide +kernel

#print axioms attain3

def nodes4 : List Node :=
  [(0, 1, 1, 157428792162),
   (1, 1, 1, 14457107700),
   (1, 7, 1, 11303028),
   (2, 1, 4, 8617742),
   (2, 1, 3, 16027389),
   (2, 6, 1, 7423920),
   (2, 7, 1, 3697687),
   (3, 3, 1, 53108748),
   (3, 4, 1, 22760892)]

theorem attain4 :
    (nodes4.all fun z => 0 < z.2.2.2) = true ∧
    ([[6],
      [1, 5],
      [2, 4],
      [3, 3],
      [1, 1, 4],
      [1, 2, 3],
      [2, 2, 2],
      [1, 1, 1, 3],
      [1, 1, 2, 2]].all
      (passesMoment 4 6 60695712 nodes4)) = true := by
  decide +kernel

#print axioms attain4

def nodes27 : List Node :=
  [(0, 1, 1, 74301905704815),
   (1, 1, 1, 164976879281760),
   (7, 1, 2, 496921503780),
   (12, 7, 2, 24688480635),
   (13, 4, 1, 97501224240),
   (24, 8, 1, 9216632880),
   (26, 9, 1, 4895466156)]

theorem attain27 :
    (nodes27.all fun z => 0 < z.2.2.2) = true ∧
    ([[5],
      [1, 4],
      [2, 3],
      [1, 1, 3],
      [1, 2, 2],
      [1, 1, 1, 2],
      [1, 1, 1, 1, 1]].all
      (passesMoment 27 5 64002466444 nodes27)) = true := by
  decide +kernel

#print axioms attain27

def nodes52 : List Node :=
  [(14, 2, 1, 19011822408540),
   (15, 2, 1, 343640597028664),
   (49, 10, 1, 1387054181565),
   (51, 21, 2, 14059690203),
   (51, 11, 1, 343662712835)]

theorem attain52 :
    (nodes52.all fun z => 0 < z.2.2.2) = true ∧
    ([[4],
      [1, 3],
      [2, 2],
      [1, 1, 2],
      [1, 1, 1, 1]].all
      (passesMoment 52 4 6036012554073 nodes52)) = true := by
  decide +kernel

#print axioms attain52

end StudyCorner
