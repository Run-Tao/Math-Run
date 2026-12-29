"""D12 integer/Rational certificate for the calibrated physical semiprime envelope."""
from fractions import Fraction as F
M=2**16; Q=10**18
# Eight equally spaced knots on [0,1/4]. Piecewise-linear witness, flat after last knot.
v=[0,107,200,279,346,402,456,509,563]; step=M//32; D=step*1000
E=sum(F(32*(b-a)**2,1000**2) for a,b in zip(v,v[1:]))
tot=0
for i in range(M//2):
 j=i//step
 H=(v[j]*step+(v[j+1]-v[j])*(i%step)) if j<8 else v[-1]*step
 # ∫ cell (1-h(x)^2/x)_+/(1-x) ≤ [1-(H/D)^2/((i+1)/M)]_+/(M-i-1)
 num=max(0,(i+1)*D**2-M*H**2)
 den=(i+1)*D**2*(M-i-1)
 tot+=(Q*num+den-1)//den
U=E+4*F(tot,Q)
print('E',E,'prime credit',F(v[-1]**2,1000**2),'residual upper',F(tot,Q),'U',U,'decimal',float(U))
assert U<F(186,100)
