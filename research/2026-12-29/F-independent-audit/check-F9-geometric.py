from fractions import Fraction as F
from itertools import combinations
from math import prod
def A(xs,t):
    return sum((-1)**j*sum(max(F(0),t-sum(q)) for q in combinations(xs,j)) for j in range(len(xs)+1))
def run():
    groups=tests=0
    for b1,b2 in ((1,2),(2,3),(2,5)):
        b=[b1,b2]
        for j in range(3,9):
            b.append(sum(b)+(j%3))
            if j%2:continue
            S=sum(b)
            # Integer slopes ±1 and disjoint translated two-box tents.
            vals=[A(b,F(t)) for t in range(S+1)]
            area=sum((abs(vals[i])+abs(vals[i+1]))/2 for i in range(S))
            assert area==2**(j-2)*b1*b2
            assert all(vals[i]==vals[S-i] for i in range(S+1))
            assert sum((vals[i]+vals[i+1])/2 for i in range(S))==0
            for Z2 in range(2*S,4*S+1,3):
                z=F(Z2,2);t=(2*S-z)/2
                assert A([*b,S,z],(2*S+z)/2)==-2*A(b,t)
                tests+=1
            groups+=1
    print("PASS",groups,"superincreasing even orders: full L1 area, reflection, zero signed mass;")
    print("PASS",tests,"exact extraction comparisons against all-subsets centered difference")
run()
