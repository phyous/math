import Std
namespace StudyCoronagraph

/- Quadratic support for the planet throughput. If F(F-d)=(ab)^2,
the difference between F and d y^2 + 2ab yz is a square divided by F. -/
theorem support {R : Type} [Lean.Grind.CommRing R] (y z d f g : R)
    (norm : y^2+z^2=1) (root : f*(f-d)=g^2) :
    f*(f-d*y^2-2*g*y*z)=(f*z-g*y)^2 := by grind

/- Weighted residual of a monic quadratic. m1,m2,m3 are moments,
A and B solve the normal equations. -/
def residual {R : Type} [Lean.Grind.CommRing R] (m1 m2 m3 m4 a b : R) :=
    m4+2*a*m3+(2*b+a^2)*m2+2*a*b*m1+b^2

theorem projection {R : Type} [Lean.Grind.CommRing R]
    (m1 m2 m3 m4 a b x y : R)
    (h : m2+a*m1+b=0) (k : m3+a*m2+b*m1=0) :
    residual m1 m2 m3 m4 (a+x) (b+y) - residual m1 m2 m3 m4 a b
     = x^2*m2+2*x*y*m1+y^2 := by
  unfold residual
  grind

theorem projection2 {R : Type} [Lean.Grind.CommRing R] (m2 m3 m4 c x : R)
    (h : m3+c*m2=0) :
    m4+2*(c+x)*m3+(c+x)^2*m2-(m4+2*c*m3+c^2*m2)=x^2*m2 := by
  grind

theorem quartic {R : Type} [Lean.Grind.CommRing R] (t T : R) :
    t*(t-1)*(t-T)^2 = t^4-(2*T+1)*t^3+(T^2+2*T)*t^2-T^2*t := by grind

#print axioms support
#print axioms projection
#print axioms projection2
#print axioms quartic
end StudyCoronagraph
