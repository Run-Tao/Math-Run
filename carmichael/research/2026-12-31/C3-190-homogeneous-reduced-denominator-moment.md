# Reduced-denominator moment and the exact homogeneous dual sector

Internal proof appendix (independently AI-audited; external human review pending), 31 December 2026. This is a deterministic bound for the exact homogeneous part of the signed mixed near-Korselt return. It does not estimate the generic nonzero-residual part.

## 1. An elementary reduced-denominator moment

Let \(1\le A\le B\le C\) have polynomial height in \(X\), and let \(a,b,c\) range over positive integer dyadic intervals \(a\asymp A,b\asymp B,c\asymp C\). No coprimality conditions are imposed. Set
\[
 P=abc,\qquad Q=ab+bc+ca,\qquad S=a+b+c,\qquad f=P/Q=p/q
\]
in lowest terms, with \(q>0\). Then for every fixed exponent \(s\ge 1/2\),
\[
 \sum_{a,b,c}q^{-s}\ll_\varepsilon X^\varepsilon A\sqrt{BC}.
 \tag{1}
\]
In particular, the number of such triples with \(q\le D\) is \(\ll_\varepsilon X^\varepsilon A\sqrt{BCD}\).

Proof. Write \(g=\gcd(a,b,c)\) and \(a'=a/g,b'=b/g,c'=c/g\). Define
\[
 x=\gcd(a',b'),\qquad y=\gcd(b',c'),\qquad z=\gcd(c',a'),\qquad v=xyz.
\]
Because \(a',b',c'\) have common gcd one, \(x,y,z\) are pairwise coprime. Thus
\[
 a'=xz\alpha,\quad b'=xy\beta,\quad c'=yz\gamma
\]
with positive integers \(\alpha,\beta,\gamma\). The residual integers \(\alpha,\beta,\gamma\) are pairwise coprime: for example any prime dividing both \(\alpha\) and \(\beta\) would divide both \(a'/x\) and \(b'/x\), whose gcd is one. Moreover
\(\gcd(\alpha,y)=\gcd(\beta,z)=\gcd(\gamma,x)=1\), because a common prime would divide all three primitive integers. Put
\[
 P'=a'b'c'=v^2\alpha\beta\gamma,\quad
 Q'=a'b'+b'c'+c'a'=vR,\quad
 R=x\alpha\beta+y\beta\gamma+z\gamma\alpha.
\]
At every prime dividing \(\alpha\), the residue of \(R\) is \(y\beta\gamma\), which is a unit by the preceding gcd properties. The other residual integers are analogous. Hence
\[
 \gcd(R,\alpha\beta\gamma)=1,\qquad
 \gcd(P',Q')=v\gcd(v,R)\le v^2.
\]
Since \(f=gP'/Q'\),
\[
 q=Q'/\gcd(gP',Q')\ge Q'/(g v^2)\gg BC/(g^3v^2). \tag{2}
\]
For fixed \(g,v\), the number of ordered factorizations \(xyz=v\) is \(\ll X^\varepsilon\). For each factorization the positive coordinate bounds \(\alpha\ll A/(gxz)\), \(\beta\ll B/(gxy)\), \(\gamma\ll C/(gyz)\) give at most
\[
 \ll ABC/(g^3v^2)
\]
triples. Bounds below one cause no problem, as there are then no positive integers unless the enlarged fixed dyadic constant permits one, which is still bounded by that enlarged bound.

It suffices to prove (1) for \(s=1/2\), since \(q\ge1\). With fixed dyadic constants absorbed, put \(V_0=\sqrt{BC}/g^{3/2}\). Combining the multiplicity and (2), the contribution for this \(g\) is
\[
 \ll X^\varepsilon\frac{ABC}{g^3}
  \sum_{v\ge1}\frac{1}{v^2}\min(1,v/V_0).
\]
If \(V_0\ge1\), split at \(V_0\). The first portion is at most
\(V_0^{-1}\sum_{v\le V_0}1/v\ll V_0^{-1}(1+\log X)\),
and the second is \(O(V_0^{-1})\). If \(V_0<1\), the sum is \(O(1)\le O(V_0^{-1})\) directly. Thus the \(g\)-contribution is
\[
 \ll X^\varepsilon A\sqrt{BC}/g^{3/2},
\]
with the logarithm absorbed by changing epsilon. Summing over \(g\) proves (1). All divisor estimates apply since \(v\) and the dyadic parameters have polynomial height.

## 2. Exact homogeneous weighted count

Let \(k\asymp K\ge1\) be positive integers and \(n'\asymp kA\). Define
\[
 M_{\rm hom}=\sum_{k\asymp K}\frac1k
 \#\{(a,b,c,n'): kP=n'Q,\ a\asymp A,b\asymp B,c\asymp C\}.
\]
Then
\[
 M_{\rm hom}\ll_\varepsilon X^\varepsilon A\sqrt{BC}. \tag{3}
\]
Indeed, for each fixed triple there is at most one \(n'\) for each \(k\), and it exists only if \(q\mid k\). If \(q\) exceeds the enlarged upper endpoint of the \(k\)-interval there is no contribution. Otherwise
\[
 \sum_{k\asymp K,\,q\mid k}1/k\ll (K/q+1)/K\ll 1/q.
\]
Apply (1). This argument is independent of the size of \(K\), except for the stated dyadic structure and polynomial height.

## 3. Transfer to the signed mixed B-process

Use the notation and joint stationary expansion of the independently reviewed near-Korselt return note: \(a_d\asymp A,b_d\asymp B,c_d\asymp C\), \(B\asymp C\), \(k\asymp K\), \(j\asymp J_0\le J\), \(N\asymp J_0K\), \(H=A\sqrt N\), and stationary label \(w=n'/k\asymp A\). For readability rename \(a_d,b_d,c_d\) as \(a,b,c\) and use \(P,Q,S\) above. The carrier defect is exactly
\[
 \Delta'=(1+1/(kbc\phi_0))\Delta_0-S/(kwP),\qquad
 \Delta_0=1/w-1/a-1/b-1/c,
\]
with \(\phi_0\) bounded away from zero on the stationary support. On the homogeneous sector \(kP=n'Q\), one has \(w=f\) and \(\Delta_0=0\). Consequently
\[
 |\Delta'|=S/(kwP)\asymp 1/(k A^2 B),\quad
 H^2|\Delta'|\asymp J_0/B. \tag{4}
\]
The exact correction has not been discarded: it is responsible for (4).

For any retained stationary phase coefficient on an endpoint block of relative width \(b_0\in[1/J,1]\), the prior expansion gives the radial integration bound
\[
 \ll_D b_0^2 H(1+b_0H^2|\Delta'|)^{-D}
\]
for arbitrary fixed \(D\), after factoring the stationary amplitude; the ordinary blocks use \(b_0=1\). For \(D>2\) and \(Y\ge0\), the dyadic sum over endpoint widths obeys
\[
 \sum_{b_0}b_0^2(1+b_0Y)^{-D}\ll_D(1+Y)^{-2}.
\]
For \(Y\le1\) this is the geometric sum of \(b_0^2\). For \(Y>1\), split at \(b_0=Y^{-1}\); the smaller widths give \(O(Y^{-2})\), and the larger give the same bound by a geometric sum of \(Y^{-D}b_0^{2-D}\). A truncated dyadic range is no larger than this bound.

The prefactors of the jointly stationary signed transfer multiply, including \(H\), to \(N/J\asymp J_0K/J\). Thus (3)-(4) bound the homogeneous contribution on the \(J_0\)-dyadic block, including all its endpoint blocks, by
\[
 \ll X^\varepsilon\frac{J_0}{J}K A\sqrt{BC}(1+J_0/B)^{-2}.
\]
Summing over dyadic \(J_0\le J\), splitting at \(B\), gives
\[
 \ll X^\varepsilon K A\sqrt{BC}\min(1,B/J). \tag{5}
\]
As in the original jointly stationary lemma, choose its fixed expansion and integration orders before making the adjacent-ray parameter small; its polynomially negligible remainders are unaffected by restricting to this sector.

At the adjacent endpoint scales
\[
 X=T^{21},\quad A=T^{3-\delta},\quad B\asymp C=T^3,\quad
 K=T^{1+4\delta/3},\quad J=T^{3+\delta/2},
\]
formula (5) is \(\ll X^\varepsilon T^{7-\delta/6}\), a strict saving for epsilon sufficiently small compared to delta. The balanced case gives the endpoint scale \(T^7\).

## 4. Small denominator forcing and scope

On a near-Korselt shell with
\[
 |kP-S-n'Q|\le C_1 W kQ/N,
\]
division by \(Q\) yields \(|k p/q-n'|\ll B^{-1}+Wk/N\). A nonzero difference of this form has absolute value at least \(1/q\). Thus for a sufficiently small fixed dyadic constant \(c_0>0\), any triple in the shell with
\[
 q<c_0\min(B,N/(Wk))
\]
must have \(kp/q=n'\), and belongs to the homogeneous sector. If the shell width has been enlarged by the reciprocal of an endpoint relative width \(b_0\), substitute \(W/b_0\) for \(W\) in this conclusion.

This removes the exact homogeneous sector and this explicitly small-denominator part of the near shell. The moment (1) does not control how the generally large reduced denominator's numerator is distributed modulo that denominator in the short \(k\)-window. In particular (1)-(5) do not estimate the generic nonzero-residual near-Korselt count and do not prove the global endpoint.

Independent audit: the arithmetic lane checked the gcd decomposition, weighted moment including the threshold below one, exact divisibility weight, endpoint suppression, and adjacent exponent, and gave full PASS.