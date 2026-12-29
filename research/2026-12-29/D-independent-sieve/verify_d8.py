"""Integer upper certificate for c6+ on F4's ratio cube. All arrays int64."""
import sys,numpy as np
M,B,R,G=map(int,sys.argv[1:5]);K=2**28
def ceil(x,d): return -((-x)//d)
H={}
for v in range(B):
 for h in range(B):
  c=B-2*h; vmax=v+1 if c>=0 else v
  key=ceil((B*B+c*vmax)*R,B*B)
  H[key]=H.get(key,0)+1
gi=np.arange(G,4*G+3,dtype=np.int64)[None,:]
si=np.arange(0,4*G+2,dtype=np.int64)[:,None]
den=gi*(gi+si)
P=np.concatenate([np.zeros((len(si),1),dtype=np.int64),np.cumsum(ceil(K*G,den),axis=1,dtype=np.int64)],axis=1)
del den
assert P.max()<K and G<=2048 and M<=1024 and B<=512 and R<=2048
j=np.arange(M,dtype=np.int64)[:,None];k=np.arange(M,dtype=np.int64)[None,:];tot=0
assert 6*K*M*M*B*B < 2**63
for l in range(M):
 sl=G+(G*l*(j*k+k*M+M*M))//M**3
 bu=ceil(G*(j+1)*(k+1)*(l+1),M**3)
 low=(G*k*l//M**2+G*l//M-G, G-ceil(G*(M-k)*(l+1),M**2), G+(G*(M-k-1)*l)//M**2)
 high=(ceil(G*((k+1)*(l+1)+(l+1)*M),M**2)-G, G-(G*(M-k-1)*l)//M**2,G+ceil(G*(M-k)*(l+1),M**2))
 acc=np.zeros((M,M),dtype=np.int64)
 for h,freq in H.items():
  rad=ceil(bu*h,R)
  for a,b in zip(low,high):
   lo=np.maximum(G,a-rad);hi=np.maximum(lo,b+rad)
   acc+=(P[sl,hi-G]-P[sl,lo-G])*freq
 tot+=2*int(acc.sum(dtype=np.int64))
denom=K*M**3*B**2
if (M,B,R,G)==(100,56,64,512): assert 4*tot*100000 < 52648*denom
if (M,B,R,G)==(240,120,128,768): assert 8*tot < denom
print('M B R G K',M,B,R,G,K,'numerator',tot,'denominator',denom,'upper', tot/denom,'fourfold',4*tot/denom)
