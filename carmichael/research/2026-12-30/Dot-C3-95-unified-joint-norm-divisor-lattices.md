# C3-95 — Unified joint norm-divisor pruning by two lattices

**Scope and review.** Unconditional restricted-sector estimate for actual normalized triples, independently reconstructed and cross-audited by AI reviewers. It strengthens C3-87, C3-91 and C3-93; no generic energy or new global exponent is claimed.

Use pairwise coprime \(a<b<c\), \(h=ak-m>0\), \(s=b+c\), \(q=bc\), \(Q=q+as\), \(t=1+a^2k\), \(p_0=am+1=t-ah\), \(hQ=ts+a\). Then \(hbc=p_0s+a\), \(U_b=hb-p_0\), \(U_c=hc-p_0\) are positive, \(P=U_bU_c=p_0^2+ah\), \(sU_b=hb^2+a\), \(sU_c=hc^2+a\).
Since \((h,p_0)=1\) (a common divisor divides \(a\) and \(t=1+a^2k\)), and \((a,p_0)=1\), we have \((P,h)=(P,p_0)=(P,a)=1\).
Let
\[
g=(U_b,U_c),\qquad G=(2mb+1,2mc+1).
\]
Both divide the gap \(c-b\): \(g\) is coprime to \(h\), and \(G\) is odd and coprime to \(m\).
Both are coprime to \(b,c\) (for \(g\), any prime dividing \(g,b\) would force it to divide \(p_0\) and \(P\); for \(G\) this is immediate). Hence \((g,s)\le2,(G,s)=1\).
Modulo \(G\), \(c\equiv b\), \(2mb\equiv-1\), \(2p_0b\equiv-a+2b\); \(hbc=p_0s+a\) then yields \(hb^2\equiv2b\), so \(hb\equiv2\pmod G\).

## Fixed linear family and witnesses

Fix a finite family of primitive integer linear forms
\(L_i(b,c)=\lambda_i b+\mu_i c\), pairwise nonproportional and with \(\lambda_i+\mu_i\ne0\) (the gap form is handled separately). Coefficients and number of forms are fixed as \(X\to\infty\).
Their values are nonzero for sufficiently large coprime \(b,c\): if both coefficients are nonzero, a zero would force the primitive pair \(b,c\) to be fixed by the coefficients; a zero coefficient is harmless.

Choose positive witnesses \(g_0\mid g\), \(G_0\mid G\), \(r_i\mid(P,|L_i|)\), let \(R=\prod_i r_i\), \(W=g_0G_0R\). An omitted witness is 1. Dyadic scale notation below denotes products of lower dyadic scales, comparable to the actual products with constants depending on the fixed family.

For \(i\ne j\), \((r_i,r_j)\mid|\lambda_i\mu_j-\lambda_j\mu_i|\) by eliminating the two linear equations against the coprime pair \(b,c\). Also \((g,r_i),(G,r_i)\mid|\lambda_i+\mu_i|\) by \(c\equiv b\) modulo gap witnesses and unit \(b\) there. All these overlap constants are fixed.

## 1. First primitive lattice

For fixed witnesses impose \(L_i\equiv0\bmod r_i\) and \(c-b\equiv0\bmod\ell\), where \(\ell=\operatorname{lcm}(g_0,G_0)\).
Each congruence itself has index \(r_i\) or \(\ell\) in \(\mathbf Z^2\) by primitive coefficients. Their intersection index is a multiple of \(\operatorname{lcm}(\ell,r_1,\ldots)\), hence at least \(c_{\mathcal L}\ell R\) by the fixed bounded overlaps. Here the elementary inequality \(\operatorname{lcm}(z_j)\ge\prod_j z_j/\prod_{i<j}(z_i,z_j)\) follows prime by prime.

The number of ambient primitive pairs \((b,c)\) in the centered \(B\times C\) box is \(O_{\mathcal L}(1+BC/(\ell R))\): rank one contains at most two signs of an ambient primitive vector, and rank two is bounded by the usual successive-minima count and Minkowski's second theorem, after scaling the rectangle.

Sum over dyadic witness choices. Constant terms contribute \(O(W)\); each reciprocal \(r_i\) sum is \(O(1)\); also
\[
\sum_{g_0,G_0}\frac1{\operatorname{lcm}(g_0,G_0)}
=\sum_{g_0,G_0}\frac{(g_0,G_0)}{g_0G_0}\ll\log(2\min(g_0\text{ scale},G_0\text{ scale})).
\]
Indeed expand the gcd as \(\sum_{d\mid g_0,G_0}\varphi(d)\) and use the count of positive multiples of \(d\) in each dyadic interval. Thus the number of possible \((b,c,\text{witnesses})\) is \(O_{\mathcal L,\varepsilon}(X^\varepsilon(W+BC))\). No coprimality of \(g_0,G_0\) is assumed.

## 2. Edge splitting, CRT, actual affine-line count

Split every \(r_i\) prime by prime into \(r_{ib}r_{ic}=r_i\) with \(r_{ib}\mid U_b,r_{ic}\mid U_c\). The internal split gcd divides \((g,r_i)\), hence is bounded by \(|\lambda_i+\mu_i|\). Cross-form and \(g_0\) overlaps are bounded by the fixed constants above.
Set \(d_b=\operatorname{lcm}(g_0,r_{ib}:i)\), \(d_c=\operatorname{lcm}(g_0,r_{ic}:i)\). These divide \(U_b,U_c\), and \(\operatorname{lcm}(d_b,d_c)\gg_{\mathcal L}g_0 R\).
Their gcd divides the actual \(g\mid c-b\), so \(c^2-b^2=s(c-b)\) makes the coefficient congruences compatible:
\[
a+b^2h\equiv0\bmod s d_b,\qquad a+c^2h\equiv0\bmod s d_c.
\]
The generalized CRT gives \(a+B_*h\equiv0\bmod L\), where \(L=s\operatorname{lcm}(d_b,d_c)\gg_{\mathcal L}s g_0R\).
Also \(h\equiv 2b^{-1}\bmod G_0\).
Together these give an **affine coset** with homogeneous basis \((L,0),(-B_*G_0,G_0)\), and index exactly \(LG_0\), regardless of shared \(g_0,G_0\) factors.

**Actual affine lemma (not a homogeneous rank-one count).** Fix \(b,c,\text{witnesses},\text{splits}\). More generally, for any coset of an integer rank-two lattice of index \(I\) in the \((a,h)\) plane, the number of actual solutions in the \(A\times H\) dyadic box is
\[
O_\varepsilon(X^\varepsilon(1+AH/I))
\]
provided \(A\ll bc\), \(H\ll a^2s\) with fixed strict margins. Proof: if differences of actual points span rank two, the second minimum of the scaled homogeneous lattice is \(O(1)\), and a count of differences from one anchor by the usual successive-minima bound and Minkowski II gives \(O(1+AH/I)\). If differences are collinear and there are at least two points, choose the primitive integer direction \((u,v)\), \(|u|\ll A\), and put \(J=uh-va\), constant along the line. For \(u\ne0\), the original equation gives \(a\mid hq-s\), hence \(a\mid qJ-us\). The latter integer is nonzero because otherwise \(q\mid u\) by \((q,s)=1\), contradicting \(0<|u|\ll A\ll q\). Its height is polynomial in \(X\); there are divisor-many \(a\), and each has unique \(h\) on the line. If \(u=0\), then \(a\) is fixed and \(hQ\equiv a+s\bmod a^2s\) fixes a unique residue class because \((Q,a^2s)=1\); the \(h\)-interval is shorter than that modulus. A singleton is trivial. The lemma thus counts *actual* tuples, not arbitrary points on a translated rank-one lattice line.

These two strict scale margins hold at the critical wing and nearby.
Applying the lemma to the CRT coset gives \(O_{\mathcal L,\varepsilon}(X^\varepsilon(1+AH/(sW)))\). Divisor-many splits are absorbed (the family is fixed). The exact equation recovers \(k,m\) uniquely.

## 3. Unified dyadic bound and threshold

Multiplication, with \(s\asymp C\), yields
\[
\boxed{N\ll_{\mathcal L,\varepsilon}X^\varepsilon(W+BC)
          \left(1+\frac{AH}{CW}\right).}
\]
When \(W\ll BC\) and \(AH/C\ll BC\), this is \(O_{\mathcal L,\varepsilon}(X^\varepsilon(BC+ABH/W))\); the second inequality absorbs the cross term \(AH/C\), which must not be dropped indiscriminately in other boxes.

At \(X=T^{35}\), \(A=T^4,B=C=T^5,H=T^6\), suppose the actual product
\[
gG\prod_i(P,|L_i|)\ge T^{3+\delta}
\]
for fixed \(0<\delta<1\). Each component is at most \(O_{\mathcal L}(C)\). Multiply a subset of full components until their product first crosses \(T^{3+\delta}\), assigning 1 to omitted factors. The overshoot is at most \(O_{\mathcal L}(T^{8+\delta})\ll BC=T^{10}\); these components need not be coprime.
Applying the bound with these witnesses after logarithmically many dyadic choices gives \(O_{\mathcal L,\varepsilon}(T^{10+\varepsilon}+T^{12-\delta+\varepsilon})\), a strict saving for sufficiently small \(\varepsilon\). For larger \(\delta\) use a smaller already-covered threshold. Strict margins persist nearby. Choosing \(L_i=b,c,b+c\) yields the \(gG(P,bcs)\) deletion (since \(b,c,s\) are pairwise coprime). Omitting all forms gives the \(gG\) theorem; omitting \(G\) gives the \(gR\) theorem. Nothing bounds the remaining generic low-product sector here.

## 4. One growing-height form (separate corollary)

For a single primitive \(L=\lambda b+\mu c\) with \(\lambda+\mu\ne0\), \(\max(|\lambda|,|\mu|)\le L_0=T^\theta\), \(0\le\theta<1\), omit \(g_0,G_0\). Such a form is nonzero in the critical large tuple because its primitive coefficients are smaller than the coprime \(b,c\). Let \(r\mid(P,|L|)\), \(r\asymp R\).
The first lattice has exact index \(r\); summing over witnesses costs \(O(R+BC)=O(BC)\), as \(r\le|L|\ll L_0 C\ll BC\).
The internal split gcd is at most \(|\lambda+\mu|\le2L_0\), and coefficient compatibility holds as above. The second lattice has index at least \(sr/(2L_0)\), giving at most \(O_\varepsilon(X^\varepsilon(1+AH L_0/(sR)))\) actual solutions per such \(b,c,r\). Thus per form the bound is \(BC+ABH L_0/R\), with the wing margins.
Taking a union over \(O(L_0^2)\) primitive forms gives
\[
\boxed{N\ll_\varepsilon X^\varepsilon(BC L_0^2+ABH L_0^3/R).}
\]
This saves a fixed power for \(\theta<1\) and \(R\ge T^{3+3\theta+\delta}\), \(\delta>0\) (vacuous if the threshold exceeds \(O(L_0 C)\)). It does not justify a growing simultaneous family or inclusion of \(G\) with the same constants.

## Appendix: exact gap gcd

Since \((P,h)=1\) and \(U_c-U_b=h(c-b)\), using \((uv,(v-u)^2)=1\) for coprime \(u,v\) applied to \(U_b=gu,U_c=gv\) gives \((P,(c-b)^2)=g^2\) exactly. Likewise \((P,(U_b+U_c)^2)=g^2\), that is \((P,(h(s+2a)-2t)^2)=g^2\). The fact \((P,h)=1\) follows from \(P=p_0^2+ah\) and \((p_0,h)=1\).
These identities and the norm–linear divisor conditions constrain different aspects of actual tuples; no generic low-product energy estimate is established.
