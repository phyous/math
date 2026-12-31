import Std

/-! The descending probe response is a positive weighted sum of
truncated lengths. Equal responses at every probe determine the
ordered state vector. The weights (stationary data) are shared. -/
namespace StudyRainflow

def ordered : List Nat → Prop
  | [] => True
  | h::t => (∀ z ∈ t, z ≤ h) ∧ ordered t

def down (y : Nat) : List Nat → List Nat → Nat
  | w::ws, h::hs => w*(h-y) + down y ws hs
  | _, _ => 0

theorem emptyResponse (ws hs : List Nat) (y : Nat)
    (below : ∀ z ∈ hs, z ≤ y) : down y ws hs = 0 := by
  induction ws generalizing hs with
  | nil => simp [down]
  | cons w ws ih =>
    cases hs with
    | nil => rfl
    | cons h hs =>
      have a := below h (by simp)
      have z := ih hs (fun k hk => below k (by simp [hk]))
      simp [down, z, Nat.sub_eq_zero_of_le a]

theorem top (w h g : Nat) (ws hs gs : List Nat) (pos : 0 < w)
    (ord : ordered (g::gs))
    (obs : ∀ y, down y (w::ws) (h::hs) = down y (w::ws) (g::gs)) :
    h ≤ g := by
  apply Classical.byContradiction
  intro bad
  have nz := Nat.mul_pos pos (show 0 < h-g by omega)
  have z := emptyResponse (w::ws) (g::gs) g (by
    intro k hk
    rcases List.mem_cons.mp hk with a | b
    · exact Nat.le_of_eq a
    · exact ord.1 k b)
  rw [← obs g] at z
  simp only [down] at z
  omega

theorem identify (ws hs gs : List Nat)
    (pos : ∀ w ∈ ws, 0 < w) (p : ordered hs) (q : ordered gs)
    (l : hs.length = ws.length) (m : gs.length = ws.length)
    (obs : ∀ y, down y ws hs = down y ws gs) :
    hs = gs := by
  induction ws generalizing hs gs with
  | nil => simp_all
  | cons w ws ih =>
    cases hs with
    | nil => simp at l
    | cons h hs =>
      cases gs with
      | nil => simp at m
      | cons g gs =>
        have a := pos w (by simp)
        have first := top w h g ws hs gs a q obs
        have second := top w g h ws gs hs a p (fun y => (obs y).symm)
        have : h = g := by omega
        subst g
        have tail := ih hs gs (fun v hv => pos v (by simp [hv])) p.2 q.2
          (by simpa using l) (by simpa using m) (by
            intro y
            have z := obs y
            simp only [down] at z
            omega)
        rw [tail]

theorem chord (a b x : Int) :
    (a+b)*x - a*b - x*x = (x-a)*(b-x) := by grind

#print axioms emptyResponse
#print axioms top
#print axioms identify
#print axioms chord
end StudyRainflow
