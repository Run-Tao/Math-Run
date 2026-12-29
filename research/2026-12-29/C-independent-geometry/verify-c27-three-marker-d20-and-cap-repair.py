#!/usr/bin/env python3
"""Verified with Python 3, fractions only; not an analytic proof or a primality computation."""
from fractions import Fraction as F
t=F(7,32); k=F(1,100000); eta=F(1,1000)
rows=[(F('.19'),F('.24'),(2,0,1)),(F('.24'),F('.295'),(2,1,0)),(F('.295'),F('.35'),(0,0,1)),(F('.35'),F('.3801'),(0,1,0))]
def run(marks,lo,hi,alpha,gap):
 globalmin=1
 for start,end,group in rows:
  a,b,c=[sum((w+k for w,i in zip(marks,group) if i==j),F(0)) for j in range(3)]
  c+=eta
  margins=(start-a,1-2*end-b-2*c,2-t-end-a-5*b-2*c,2-(1+2*t)*end-a-(5-2*t)*b-(2+2*t)*c)
  assert min(margins)>F('.0069')
  globalmin=min(globalmin,min(margins))
 assert sum(marks)+3*k+eta < (1-F('.19'))*F(2,3)
 assert F(19,100)*2>F(1,3)
 remlo=1-sum(marks)-3*k; remhi=1-sum(marks)+3*k
 assert F('.5')<sum(marks)-3*k
 assert all(w+k<v-k for w,v in zip(marks,marks[1:])) and marks[2]-k>F('.2') and marks[2]+k<F('.24')
 assert lo>=alpha and hi<remlo-hi and remhi-lo<F('.25') and remhi<F('.5')
 assert F('.61')*(hi-lo)/F('.25')**2>gap
 print('marks',tuple(map(str,marks)),'margins min',globalmin,'gain/H lower',F('.61')*(hi-lo)/F('.25')**2)
run(list(map(F,('.105','.183','.223'))),F('.2401'),F('.2444'),F('.24'),F('.04'))
run(list(map(F,('.105','.180','.220'))),F('.2460'),F('.2473'),F('.2458'),F('.012'))
assert F('.52')*F('.04')*2/(F('.2')*F('.26'))<=F('.8')
assert F(7,9)*F(66,107)<F('.5') and F(66,107)/3<F('.24')
assert F('0.05')*F('.4')+F('.1')<F('.25')
print('fiber, pure WF and Maynard support checks passed')
