# C3-66 — Restricted rational-ratio pruning

**Status:** unconditional local counting bound, independently reconstructed and cross-reviewed by AI mathematical reviewers. This is a near-rational-ratio sector, not a general saving for all triples.

Let \(a,b,c\) be positive pairwise coprime integers, \(h,k>0\), \(s=b+c,\ t=1+a^2k,\ Q=bc+as\), and \(hQ=ts+a\). In a dyadic box with \(a\asymp A,\ b\asymp B,\ c\asymp C,\ h\asymp H,\ k\asymp K\), consider the sector where there exist coprime positive integers \(\lambda,\mu\) such that
\[
U=\lambda+\mu\le L<\min_{\rm box}(b+c),\qquad
|V|=|\lambda b-\mu c|\le D,\quad D\ge1 .
\]
The strict cutoff on \(L\) excludes \(V=0\): by coprimality that equality would imply \((\lambda,\mu)=(c,b)\), so \(U=s\).

We prove
\[
N_{\rm sector}\ll_\varepsilon X^\varepsilon L D\min(AK L,AH).
\]

First fix \(a,k,\lambda,\mu,V\). Since \(b=(\mu s+V)/U,\ c=(\lambda s-V)/U\), set
\[
P(s)=U^2Q=\lambda\mu s^2+[V(\lambda-\mu)+aU^2]s-V^2>0.
\]
The original divisibility gives \(P(s)\mid U^2(ts+a)\). By polynomial subtraction,
\[
t^2[P(s)-P(-a/t)]
=(ts+a)\{\lambda\mu(ts-a)+t[V(\lambda-\mu)+aU^2]\}.
\]
Thus \(P(s)\mid U^2 R_*\), where
\[
R_*=t^2P(-a/t)
=-\bigl(tV+a(\lambda-\mu)/2\bigr)^2-a^2U^2(t-1/4)<0.
\]
The nonzero integer \(U^2R_*\) has polynomial size. There are divisor-many possible \(P(s)\), at most two \(s\)'s per value, then unique \(b,c,h,m=ak-h\). Summing over the fixed data gives \(N_{\rm sector}\ll_\varepsilon X^\varepsilon AK L^2D\).

Alternatively fix \(a,h,U,V\). Multiplying \(hQ=ts+a\) by \(U^2\) and reducing modulo \(s\) gives \(s\mid hV^2+aU^2\), a positive integer. Thus \(s\) has divisor-many choices. The congruence \(Ub\equiv V\bmod s\) has at most \((U,s)\le(U,V)\) solutions with \(0<b<s\) when consistent. Then \(c=s-b\) and \(\lambda=(V+Uc)/s\) are determined; so are \(t,k,m\). By divisor expansion,
\[
\sum_{1\le U\le L,\ 0<|V|\le D}(U,V)
\ll LD\log(2L),
\]
and therefore \(N_{\rm sector}\ll_\varepsilon X^\varepsilon AH LD\). Both arguments count witnesses, which only enlarges the actual sector count.

At the critical box \((A,K,H)=(T^4,T^3,T^6)\) the two bounds give
\[
N_{\rm sector}\ll_\varepsilon T^\varepsilon\min(T^7 L^2D,T^{10}LD).
\]
Each gives a strict power saving if respectively \(L^2D\le T^{5-\eta}\) or \(LD\le T^{2-\eta}\), with \(\eta>0\). The same strict margins hold in a sufficiently small fixed exponent neighborhood. Ordinary Dirichlet approximation only guarantees a scale \(LD\asymp C\asymp T^5\) in general, which is insufficient here. No improved global exponent follows.
