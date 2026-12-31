import Std
namespace StudyInduced

theorem geometry {R : Type} [Lean.Grind.CommRing R] (u v : R) :
    4*v^2-(1+v^2-u^2)^2 =
      (u+v-1)*(u+v+1)*(1-(u-v)^2) := by grind

theorem boundary {R : Type} [Lean.Grind.CommRing R] (u v : R)
    (h : u+v=1) :
    3-u^2-v^2=2*(1+u*v) ∧ 1-(u-v)^2=4*u*v := by grind

/- Symmetry lets the signed difference appear on just one axis. -/
theorem pair {R : Type} [Lean.Grind.CommRing R] (a b c d : R) :
    (a-b)*(c+d)+(c-d)*(a+b)=2*(a*c-b*d) := by grind

theorem deficit {R : Type} [Lean.Grind.CommRing R] (a b p q k : R) :
    (a-p)+(b-q)+(p+q-k)=a+b-k := by grind

/- Area-weighted second moment of the triangular deficit, after
the inner polynomial integration. -/
theorem coefficient :
    ((1:Rat)-3/2+3/3-1/4)/3=1/12 := by decide +kernel

theorem optical {R : Type} [Lean.Grind.CommRing R] (i x y : R) :
    (1+i*x)*(1+i*y)-(1-i*x)*(1-i*y) = 2*i*(x+y) := by grind

theorem swap {R : Type} [Lean.Grind.CommRing R] (x y a b : R) :
    2*a*b+(x-y)*((1-2*x)*b-a*(1-2*y)) =
      2*b*a+(y-x)*((1-2*y)*a-b*(1-2*x)) := by grind

#print axioms optical
#print axioms swap
#print axioms geometry
#print axioms boundary
#print axioms pair
#print axioms deficit
#print axioms coefficient
end StudyInduced
