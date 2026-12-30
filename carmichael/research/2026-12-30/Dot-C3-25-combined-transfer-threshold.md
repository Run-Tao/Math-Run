# Dot-C3-25 — A stronger global conditional exponent curve

2026-12-30. Independently audited refinement of the conditional transfer in C3-18/C3-24. The signed-mean or collision hypothesis is still unproved, and the best current unconditional proof candidate remains \(58/169\).

Let \(\eta\in[0,1/2]\). If the uniform signed-mean hypothesis of C3-18 is established at \(P\asymp A\), or the collision hypothesis of C3-24 is established with \(\nu=2\eta\), both methods furnish the box upper-bound exponent
\(J=F-\eta\alpha\).
In the signed-mean case, the adaptive-scale refinement below also applies.

Define the old volume and bounds as in C3-18:
\[
V_0=\alpha+\beta+\gamma+3\mu\le1,\quad
B_1=\beta+\mu,\quad B_2=\alpha-\beta+2\mu,\quad
U=2\alpha+2\mu/3,\quad V=\alpha+(\beta+\gamma)/3+2\mu/3,\quad F=\gamma+\mu.
\]
The remaining boxes at a target exponent \(z\ge1/3\) satisfy \(B_1,B_2\ge z\), and either \(U\ge z\) or \(V\ge z\). Ordered nonnegative logarithms are assumed. The other original branches are already covered at \(1/3\).

## 1. The original optimized square sieve applies to this whole domain

In C3-14 write \(E=\alpha/2-3\beta/2+5\mu/2\) (logarithm of \(KH^{3/2}\)), and
\[
R=(E+2F)/3=\alpha/6-\beta/2+2\gamma/3+3\mu/2.
\]
Here \(R\) denotes an exponent, not a number of probes.

For the whole old-live domain at \(z\ge1/3\), \(B_1+B_2\ge2/3\) implies \(\beta+\gamma\le1/3\); hence \(\beta\le1/6\). Also \(\mu-\gamma=2B_1+B_2-V_0\ge0\), so \(\mu\ge\gamma\ge\beta\). By C3-17 the U and V branches have respectively \(\alpha\ge1/12\) and \(\alpha\ge2/21\). In particular \(\beta\le2\alpha\), and
\[
F-E=-\alpha/2+3\beta/2+\gamma-3\mu/2
\le\beta-\alpha/2\le3\alpha/2.
\]
For \(F\ge E\), the optimizing probe scale in C3-14, \(P=X^{(F-E)/3}\) up to a polylogarithmic lower bound, therefore fits below \(A^{1/2}\), up to constants. Also \(H\ge A\), \(K\ge1\); the residual costs \(KC\) and \(AKP^2\) are absorbed in the original square-sieve formula. Thus \(R\) is a usable bound for every such box with \(F\ge E\). In the other case, \(F\le E\), the direct divisor count \(MC X^\varepsilon\) from C3-17 already gives exponent \(F\le R\). Consequently \(R\) is valid across the full old-live domain, **without** extending the more delicate lattice argument towards \(1/3\).

## 2. Two additional exact dual identities

Direct expansion yields
\[
\begin{aligned}
30J&=(46-8\eta)V_0-(58-14\eta)B_1-(21+12\eta)U-(24-12\eta)R,\\
5J&=(24+8\eta)V_0-(26+7\eta)B_1-(21+12\eta)V-(18+6\eta)R.
\end{aligned}
\tag{1}
\]
All displayed subtracted coefficients are nonnegative in the parameter interval. Thus if \(B_1,U,R,J\ge z\), the U-branch satisfies
\[
z\le U_{\rm new}(\eta)=\frac{46-8\eta}{133-14\eta};
\]
if \(B_1,V,R,J\ge z\), the V-branch satisfies
\[
z\le V_{\rm new}(\eta)=\frac{24+8\eta}{70+25\eta}.
\]
Combining with the two original dual bounds from C3-18 gives the new conditional exponent
\[
\min\left\{\frac{58}{169},
 \max\left(\min(U_{\rm old},U_{\rm new}),\min(V_{\rm old},V_{\rm new})\right)\right\}
\]
with \(U_{\rm old}=16/(46+5\eta)\), \(V_{\rm old}=(9+3\eta)/(26+11\eta)\).

Exact comparisons give the order of the branches. The U pair crosses at \(\eta=3/20\), the V pair at \(\eta=2/13\). On \([1/9,3/20]\), \(U_{\rm new}\ge V_{\rm new}\) (the cross-multiplied numerator is \(28-138\eta-88\eta^2>0\)). The original U and V curves cross at \(1/5\), and \(U_{\rm new}(1/9)=58/169\). Hence
\[
\boxed{
\tau_{\rm combined}(\eta)=
\begin{cases}
58/169,&0\le\eta\le1/9,\\
(46-8\eta)/(133-14\eta),&1/9\le\eta\le3/20,\\
16/(46+5\eta),&3/20\le\eta\le1/5,\\
(9+3\eta)/(26+11\eta),&1/5\le\eta\le1/2.
\end{cases}}
\tag{2}
\]
The branches agree at the cutoffs. Thus a uniform signed saving \(\eta>1/9\) (or energy saving \(\nu>2/9\)) suffices to improve \(58/169\), replacing the earlier stronger thresholds \(18/145\) and \(36/145\), respectively. The endpoint \(\eta=1/2\) remains \(1/3\).

For the signed-mean version, the weaker box-adaptive scale can be used: first remove boxes controlled by the old bounds, \(R\), or the preexisting global bound; on the remaining ones the appropriate dual inequality implies \(F-\eta\alpha\le z\). If \(F>z\) choose \(P\asymp\max((\log X)^3,(MC/X^z)^{1/\eta})\le O(A)\) with harmless constant factors, and assume the signed estimate at this chosen scale. If \(F\le z\), use the raw divisor count. For \(\eta=0\) use the existing \(58/169\) bound. The same conclusions follow.

This is a rigorously derived conditional curve; no required joint-correlation or cross-discriminant energy saving has been proved here.
