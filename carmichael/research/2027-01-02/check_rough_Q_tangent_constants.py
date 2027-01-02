from fractions import Fraction as F
th=F(43,50);u=F(11,100);a=b=g=F(1,7);mu=F(4,21)
K=mu-a;D0=2*a+2*b;J=D0+K-b-g
cx=(th*th+th+F(1,3))/2;cf=cx+th/2+F(1,6)
r=max(0,(cx*u+(th/2+F(1,3))*J-(th/2+F(1,6))*D0)/cf)
cost=a+b+g-u+r
assert cx==F(14497,15000) and cf==F(23447,15000)
assert r==F(623807,49238700)
assert F(1,3)-cost==F(687,328258)>0
for d in range(1,10000):
    n=4*d; N=(n+1)*(n+2)//2; rank_cap=N-(n-d+1)*(n-d+2)//2
    assert 2*rank_cap<=N
print('Exact selected branch:',cost,'=',float(cost)); print('Margin:',F(1,3)-cost); print('Rank-deficit finite check: 9999 degrees PASS; proof algebraic in d.')
