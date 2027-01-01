import Std

namespace StudyThreeprice

/- Integer arithmetic for the geometric certificate. One unit denotes
10^(-18) in the coefficient table. We check all supporting determinants,
the displacement, the rectangle and the actual linear combinations.
The full word-RAM proof uses the separate competition development. -/
def one : Int := 1000000000000000000
def H : Int := 1354967698684000000
def U : Int := 753702989935500000
def V : Int := 935180020936000000
def W : Int := 1497476446767500100
def F : Int := 312006854872000000
def I : Int := 181477031000500000
def P : Int := 100742231642305000
def L : Int := 177311666244484000
def J : Int := 360002458088266000
def g : Int := 869080599110697000
def h : Int := 1495670057800279000
def V' : Int := 773178401331872000
def W' : Int := 1320407374793367000

theorem displacement :
    2*g ≥ one+2*L ∧ 2*h ≥ one+2*L ∧ 0 < L ∧
    0 < V*V-g*g ∧ 0 < W*W-h*h ∧
    (V*V+W*W-U*U-2*g*h)^2 ≤ 4*(V*V-g*g)*(W*W-h*h) ∧
    V*V-2*g*L+L*L ≤ V'*V' ∧ W*W-2*h*L+L*L ≤ W'*W' := by
  decide +kernel

def plane (x y k : Int) : Prop :=
  x*x < one*one ∧ (k-2*x*y)^2 ≤ 4*(one*one-x*x)*(one*one-y*y)

instance (x y k : Int) : Decidable (plane x y k) := by unfold plane; infer_instance

theorem supportingPlanes :
    one ≤ H ∧ H^2 < 2*one^2 ∧
    plane 996717068125965000 734811408396029000 (H*one) ∧
    plane 996443599663720000 737052615965845000 (H*one) ∧
    plane 721811395262080000 748968405790669000 (2*one^2-H^2) ∧
    plane 998270000000000000 719480000000000000 (H*one) ∧
    plane 730000000000000000 730000000000000000 (2*one^2-H^2) := by
  decide +kernel

theorem rectangles :
    0 < P ∧ P < F ∧ 0 < I ∧ 0 < L ∧
    (P*I+I*L+P*L)^2 ≤ 4*P*I*L*J ∧
    ((1614:Nat)*1876+1876*10000+1614*10000)^2 ≤ 4*1614*1876*10000*11880 := by
  decide +kernel

/-- Rational observations may be cleared to common denominator n.
Distances have numerator r,s,t,x,y,z. The price numerator is in the
correspondingly finer unit, one over n times 10^(-18). -/
theorem recombine (n r s t x y z cost : Int) (hn : 0 ≤ n)
    (hr : 0 ≤ r) (hs : 0 ≤ s) (_ht : 0 ≤ t)
    (triangle : x ≤ s+t)
    (half :
      996717068125965000*r + 734811408396029000*s +
      996443599663720000*r + 737052615965845000*t +
      721811395262080000*s + 748968405790669000*t ≤ 2*one*n)
    (rect : P*x+I*y+L*z ≤ J*n)
    (shift : cost ≤ U*s+V'*t+W'*r+F*x+I*y+L*z) :
    cost ≤ 1684940679224999700*n := by
  unfold one at half
  unfold P I L J at rect
  unfold U V' W' F I L at shift
  omega

theorem shortTip (n r t z cost : Int) (hn : 0 ≤ n) (hr : 0 ≤ r) (_ht : 0 ≤ t)
    (edge : 99827*r+71948*t ≤ 100000*z)
    (rect : 1876*r+1614*t+10000*z ≤ 11880*n)
    (quote : cost ≤ 1678953477768000100*r+1247186875808000000*t) :
    cost ≤ 1684940679224999700*n := by omega

theorem longTip (n s t x cost : Int) (hn : 0 ≤ n)
    (edge : 73*(s+t) ≤ 100*x) (unit : x ≤ n)
    (quote : cost ≤ V*(s+t)+F*x) :
    cost ≤ 1684940679224999700*n := by
  unfold V F at quote
  omega

theorem ledger :
    (185419362790:Nat)*1000000 + 1493534114978000100 = 1678953477768000100 ∧
    (1684940679224999700:Nat) + 200 < 1684940679225000000 ∧
    (1684940679225000000:Nat) + 129639958132000000 + 100 = 1814580637357000100 ∧
    (1870360042009000000:Nat) + 110 + 376826833937000000 + 1000000 ≤
      1814580637357000100 + 247186875806000000 + 185419362789999999 ∧
    (2247186875946000000:Nat) + 110 + 376826833937000000 + 2000000 ≤
      1814580637357000100 + 2*247186875806000000 + 129639958131000000 + 185419362789999999 ∧
    ((1814580637357000100:Nat)+9000000)*5000000000 < 999999999996000000*9072903187 ∧
    (9072903187:Nat)*1000000 < 1814633*5000000000 ∧
    (9072903187:Nat)*500000000000000000 < 907689273500071267*5000000000 := by
  decide +kernel

#print axioms displacement
#print axioms supportingPlanes
#print axioms rectangles
#print axioms recombine
#print axioms shortTip
#print axioms longTip
#print axioms ledger
end StudyThreeprice
