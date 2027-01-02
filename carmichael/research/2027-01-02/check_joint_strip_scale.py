from fractions import Fraction as F
a=F(119,840);b=g=F(1,7);mu=F(481,2520);u=F(11,100);rs=F(1948421,147716100);h=u-2*rs;K=mu-a;D0=2*a+2*b;J=D0+K-b-g
budget=F(1,3)-mu
assert h==F(12351929,147716100)
assert budget==F(359,2520)
assert budget/2-h==F(-2440117,196954800)
assert budget-h==F(17383507,295432200)
eta=b-D0+J+2*h
assert eta==F(301948,4103225)
assert budget-eta-h==F(-4356749,295432200)
print("Live exact affine-strip budgets PASS"); print("H",h,"both errors",budget/2-h,"R-only error",budget-eta-h)
