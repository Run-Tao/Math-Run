#!/usr/bin/env python3
"""Finite local-spectrum and rough-projection verification; no asymptotic claim."""
from fractions import Fraction
import itertools,math,json
import numpy as np
from multiscale_experiment import prime_mu,sing

def exact_bits(pr, X):
    P=list(pr); k=len(P); states=list(itertools.product([0,1],repeat=k))
    def marg(i):
        out=Fraction(1)
        for p,b in zip(P,i):out*=Fraction(1 if b else p-1,p)
        return out
    def local(p,i,j):
        if X%p==0:return Fraction((1 if i else p-1),p) if i==j else Fraction(0)
        if i and j:return Fraction(0)
        return Fraction(1 if i or j else p-2,p)
    J=[]
    for a in states:
        row=[]
        for b in states:
            z=Fraction(1)
            for p,i,j in zip(P,a,b):z*=local(p,i,j)
            row.append(z)
        J.append(row)
    M=[marg(a) for a in states]
    assert sum(M)==1
    assert all(sum(row)==p for row,p in zip(J,M))
    assert all(sum(J[i][j] for i in range(len(states)))==M[j] for j in range(len(states)))
    # Test tensor eigenfunction on unnormalized z_p=p*I−1, exact rational.
    eig_checks=0
    for s in states:
        vals=[math.prod((p*b-1) for p,b,sel in zip(P,a,s) if sel) for a in states]
        ev=Fraction(1)
        for p,sel in zip(P,s):
            if sel and X%p:ev*=Fraction(-1,p-1)
        for i in range(len(states)):
            assert sum(J[i][j]*vals[j] for j in range(len(states)))==M[i]*vals[i]*ev
            eig_checks+=1
    u=M[0]; eqQ=J[0][0]/u**2
    truncG=Fraction(1)
    for p in P:
        truncG*=Fraction(p,p-1) if X%p==0 else Fraction(p*(p-2),(p-1)**2)
    assert eqQ==truncG
    return dict(N=X,primes=P,states=len(states),exact_tensor_eigen_checks=eig_checks,expected_QQ=str(eqQ))

def finite_Q(X,B,prime,mu,lam):
    pp=np.flatnonzero(prime[:X+1]);small=pp[pp<=B]
    rough=np.ones(X+1,dtype=bool)
    for p in small:rough[p::p]=False
    u=float(np.prod(1-1/small)); Q=rough.astype(float)/u
    q=Q[2:X-1]; a=lam[2:X-1]
    V=np.where(prime[2:X-1] & (np.arange(2,X-1)>B),a,0)
    corr=lambda x,y:float(np.dot(x,y[::-1]))
    ip=lambda x,y:float(np.dot(x,y))
    e=lambda x:(x+x[::-1])/2
    o=lambda x:(x-x[::-1])/2
    R=a-q;qnorm=ip(q,q);mixed=corr(q,a);qq=corr(q,q)
    qordinary=ip(q,a); scale=sing(X,prime)*X
    projection_constant=float(np.sum(V)/np.sum(rough[2:X-1]))
    proj=rough[2:X-1].astype(float)*projection_constant
    assert abs(ip(V-proj,proj))<1e-7*max(1,ip(proj,proj))
    assert abs(ip(o(R),o(R))-(ip(o(a),o(a))+.5*(qnorm-qq)-qordinary+mixed))<1e-7*max(1,ip(o(R),o(R)))
    Lp=np.maximum(R,0);Lm=np.maximum(-R,0)
    # Sample nontrivial local test: P_cutoff_B (exactly bit-dependent).
    T=np.zeros(X+1)
    for d in range(2,B+1):
        if mu[d]:T[d::d]-=int(mu[d])*math.log(d)
    h=T[2:X-1]
    return q,dict(N=X,B=B,u=u,inv_u=1/u,Q_Q_over_G=qq/scale,Q_Lambda_over_G=mixed/scale,
      Q_ordinary_energy=qnorm,ordinary_Q_Lambda=qordinary,rough_count=int(np.sum(rough[2:X-1])),
      exact_V_local_projection_constant=projection_constant,V_Q_residual_norm=ip(V-q,V-q),
      V_exact_projection_residual_norm=ip(V-proj,V-proj),projection_optimal_norm_gain=ip(V,V)-ip(V-proj,V-proj),
      odd_energy_baseline=ip(o(a),o(a)),odd_energy_after_Q=ip(o(R),o(R)),
      predicted_odd_change=-X/(2*u)+scale/2,observed_odd_change=ip(o(R),o(R))-ip(o(a),o(a)),
      negative_negative_over_G=corr(Lm,Lm)/scale,negative_positive_over_G=corr(Lm,Lp)/scale,
      positive_positive_over_G=corr(Lp,Lp)/scale,true_prime_corr_over_G=corr(V,V)/scale,
      tested_local_h_correlation_with_residual=corr(V-q,h)/scale,tested_local_h_ordinary_with_residual=ip(V-q,h)/scale)

if __name__=="__main__":
    Xs=[10000,65536,262144,1000000];pr,mu,lam=prime_mu(max(Xs))
    data=[]
    for X in Xs:
        B=max(5,int(math.exp(math.log(X)/math.log(math.log(X))**2)))
        q1,r1=finite_Q(X,B,pr,mu,lam);q2,r2=finite_Q(X,2*B,pr,mu,lam)
        D=q2-q1; cr=lambda a,b:float(np.dot(a,b[::-1])); scale=sing(X,pr)*X
        data.append(dict(N=X,primary=r1,larger_proxy=r2,nested_reflection_DD_over_G=cr(D,D)/scale,
                          nested_reflection_DQ1_over_G=cr(D,q1)/scale,nested_D_norm=float(np.dot(D,D)),
                          nested_expected_norm=X*(1/r2['u']-1/r1['u'])))
    print(json.dumps({"exact_local_checks":[exact_bits([2,3,5,7,11],N) for N in [30,36,100,1000000]],"finite":data},indent=2))

