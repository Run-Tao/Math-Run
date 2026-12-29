"""Interval certificate for the first sign change of the q=3 residue-2 model
profile. This is a statement about a specified integral, not about Goldbach.
Uses 2^19 equal mesh cells, no derivative-based quadrature tolerance.
"""
import json
from flint import arb as A,ctx
from ball_certificates import trans
ctx.prec=90
M=2**19;pi=A.pi();base=5*pi/12
cs=[A('2.9228'),A('2.9229')];f=[c*c/(2*pi) for c in cs];tot=[A(0),A(0)]
wp=A(1)
for k in range(M):
    nxt=A(k+1)/M;wn=trans(2*nxt-1)
    w=wp.union(wn) # bump on [0,1] is decreasing
    t=A(2*k+1,1)/(2*M);sq=t*t
    for j in (0,1):tot[j]+=w*(base+f[j]*sq).cos()
    wp=wn
val=[s/M for s in tot]
assert val[0]>0 and val[1]<0 and cs[1]**2/(2*pi)+base<pi
out={'cells':M,'precision_bits':ctx.prec,'C':[str(c) for c in cs],'I_enclosures':[{'lower':str(y.lower()),'upper':str(y.upper())} for y in val],
   'model_N_threshold_endpoints':[str((c/A('1.5').sqrt())**25) for c in cs]}
print(json.dumps(out,indent=2))
