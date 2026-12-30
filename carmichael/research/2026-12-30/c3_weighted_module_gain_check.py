from math import comb
from fractions import Fraction as F
def H(n2):
    # n2 twice the weighted bound, weights doubled to (2,2,2,5).
    if n2<0: return 0
    return sum(comb((n2-5*j)//2+3,3) for j in range(n2//5+1))
cases=[
    (200,38715994,258845870,10933840,26395360,4668761,31064121,F(3051561400,6429416877)),
    (1000,24122586829,159017809350,6700013200,16633216800,2805608250,19438825050,F(190975769290,394050605161))
]
for D,V,S,J,I,B,E,threshold in cases:
    ii=H(2*D-7)
    bb=sum(H(2*(D-3*r))-H(2*(D-3*r)-1) for r in range(1,D//3+1))
    assert (ii,bb,ii+bb)==(I,B,E)
    found=F(4*V-3*J)/(V-2*E+F(271,250)*S)
    assert found==threshold
    assert found<min(F(33625,63853), F(3438625,6926007), F(3820475,4482457), F(3375,5962), F(1,2))
    print(D,'index',ii,'filtration',bb,'gain',E,'threshold',found)
print('PASS exact weighted counts and threshold comparisons')

