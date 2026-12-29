"""Integer lower check for negative 6-layer, using D8 tents.""" 
import sys,numpy as np
M,B,R,G=map(int,sys.argv[1:5]);K=2**28
def ceil(x,d):return -((-x)//d)
E=4; assert B%E==0
H={}
for v in range(B):
 for h in range(B):
  c=B-2*(h+1); vmin=v if c>=0 else v+1
  key=(v*E//B,((B*B+c*vmin)*R)//(B*B))
  H[key]=H.get(key,0)+1
gi=np.arange(G+1,5*G+4,dtype=np.int64)[None,:]
si=np.arange(0,5*G+3,dtype=np.int64)[:,None]
P=np.concatenate([np.zeros((len(si),1),dtype=np.int64),np.cumsum((K*G)//(gi*(gi+si)),axis=1,dtype=np.int64)],axis=1)
assert P.max()<K and 2*K*M*M*B*B<2**63
j=np.arange(M,dtype=np.int64)[:,None];k=np.arange(M,dtype=np.int64)[None,:];tot=0
for l in range(M):
 sl=G+ceil(G*(l+1)*(2*(j+1)*(k+1)+(k+1)*M+M*M),M**3)
 blo=G*j*k*l//M**3; bu=ceil(G*(j+1)*(k+1)*(l+1),M**3)
 cut=G+ceil(G*(M-k)*(l+1),M**2)+2*bu
 tl=G+G*l*(M+k)//M**2;tu=G+ceil(G*(l+1)*(M+k+1),M**2)
 acc=np.zeros((M,M),dtype=np.int64)
 for (vbin,h),freq in H.items():
  bvup=ceil(bu*(vbin+1),E)
  sl=G+ceil(G*(l+1)*(M+(k+1)),M**2)+bu+bvup
  cut=G+ceil(G*(M-k)*(l+1),M**2)+bu+bvup
  rad=blo*h//R
  lo=np.maximum(cut,tu-rad);hi=np.maximum(lo,tl+rad)
  acc+=(P[sl,hi-G]-P[sl,lo-G])*freq
 tot+=2*int(acc.sum(dtype=np.int64))
denom=K*M**3*B**2
print('lower M B R G K',M,B,R,G,K,'numerator',tot,'denominator',denom,'lower',tot/denom)
