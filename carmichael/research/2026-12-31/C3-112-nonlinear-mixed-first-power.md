# C3-112: Nonlinear mixed witnesses at every fixed threshold above the first power

**Status (31 December 2026):** local result derived and independently AI-reviewed. This is a restricted critical-wing deletion, not a new bound for all Carmichael numbers and not a proof of the \(1/3\) endpoint. The source PRs #7–9 are not merged by this note.

## 1. Notation, assumptions and statement

Use the actual complete-equation solutions and primitive unit conditions of [Codex-10](https://github.com/Run-Tao/Math-Run/blob/946cc260c51ae12668a9b6e50d81cde94d8c8241/carmichael/research/codex/C3-Codex-10-nonlinear-mixed-threshold.md) at the critical scale \(X=T^{35}\):
\[
 a\asymp T^4,\quad b,c\asymp T^5,\quad h\asymp T^6,\quad k\asymp T^3,\quad m\asymp T^7.
\]
Write \(s=b+c,\ h=ak-m,\ t=1+a^2k,\ p_0=am+1=t-ah,\ Q=bc+as,\ hQ=ts+a,\ U=hb-p_0,\ V=hc-p_0,\ P=UV=p_0^2+ah,\ g=(U,V)\). In particular \(UQ=tb^2+ab+a^2\), with the symmetric identity for \(V,c\).

Take fixed finite lists of primitive pairs as in Codex-10:
\[
 D_i=(c-b,\lambda_i mb+\mu_i),\quad \lambda_i>0,\qquad
 R_D=\prod_j(P,v_ja+w_jh),\quad v_jw_j\ne0.
\]
Let \(F(B,C)\) be a nonzero integral bounded-degree polynomial of polynomial height, fixed independently of the actual tuple in the box; assume squarefree over \(\mathbb Q[B,C]\) and \(F(B,B)\not\equiv0\). A nonzero constant is allowed. For every fixed \(\eta>0\), there is \(c_\eta>0\) such that
\[
 \#\{(a,b,c,h,k): (P,F(b,c))\,g\,\prod_iD_i\, R_D\ge T^{1+\eta}\}
 \ll_\varepsilon T^{12-c_\eta+\varepsilon}.
\]
The constants may depend on the fixed families, degree, height exponent and box constants. The saving is qualitative, uniform on a sufficiently small open neighborhood of the critical scale, not uniform as \(\eta\to0\).

The improvement over the nonlinear threshold \(p_*+\delta\) in Codex-10 is obtained by combining the fixed-modulus DFT method of [Antigravity R4 Track B](https://github.com/Run-Tao/Math-Run/blob/2ef27839f1644de206d72cc9631b27a220706295/carmichael/research/antigravity_r4/Antigravity-R4-TrackB-OrderGram.md) with two extensions. We use only its fixed-modulus estimate and prove the requisite extensions below. We do not use the erroneous unrestricted roughness-factorization corollary.

## 2. Arbitrary fixed residue graphs

Fix \(a\), \(1\le d\ll T\), \((a,d)=1\), an arbitrary set \(\mathcal R\subseteq(\mathbb Z/d)^2\), and a function \(\psi:\mathcal R\to\mathbb Z/d\). Both are independent of the variable \(k\). Among actual tuples with \((b,c)\bmod d\in\mathcal R\) and \(h\equiv\psi(b,c)\bmod d\), one has
\[
 N(a,d;\mathcal R,\psi)\ll_\varepsilon T^\varepsilon\left(\frac{T^8|\mathcal R|}{d^3}+\frac{T^7|\mathcal R|}{d}\right). \tag{2}
\]
Indeed \(h\equiv f=(s+a)/Q\bmod a^2\) and actual \(h,k\) are unique for fixed \(a,b,c\). Apply the interval Fejér majorant modulo \(a^2d\), CRT and double Poisson as in R4 Track B (1.8), with smooth \(b,c\) interval majorants of scale \(C\asymp T^5\) and \(h\)-length \(H\asymp T^6\). The zero frequency contributes \(|\mathcal R|(C/d)^2H/(a^2d)\). At nonzero frequencies \(|\ell|\ll a^2d/H<a\), sum the contributions for each \((b_2,c_2)\in\mathcal R\) separately instead of assuming \(c_2=\kappa b_2\). The phase \(e_d(\ell_2\psi(b_2,c_2))\) is a unit. The two column vectors now depend respectively on \(b_2,c_2\), but the same stationary Hensel conditions and Gaussian estimates apply, with \(H_*=a^2d/C\), \(H_*/a\ll1\), \(H_*/|\ell|\gg H/C\). Their squared norms are \(\ll_\varepsilon T^\varepsilon H_*\). The inverse-residue Fourier matrix has norm \(\sqrt{a(a,\ell)}\). Multiplying by the Poisson prefactor \(C^2/(a^2d^2)\) bounds the nonzero term by \(T^\varepsilon C\sqrt{a(a,\ell)}|\mathcal R|/d\). Fejér averaging of \(\sqrt{(a,\ell)}\) is \(T^\varepsilon\) by summing divisors of \(a\); this proves (2). No cardinality hypothesis other than \(|\mathcal R|\) was used.

### Nonlinear U and V edge witnesses

Let \(A_U=(U,F(b,c))\). For each fixed \(a\), put
\[
 R_a(B)=tB^2+aB+a^2,\ 
 K(B)=\operatorname{Res}_C(F,\partial_CF)\ \ (\deg_CF>0),\
 J(a,k)=\operatorname{Res}_B(R_a,K).
\]
If \(F\) is independent of \(C\), instead put \(K=F\). Squarefreeness ensures \(K\not\equiv0\) over \(\mathbb Q(B)\); all heights are polynomial. For each fixed \(a\), at most boundedly many \(k\) give \(J=0\): a root of \(K\) common to \(R_a\) is nonzero and determines \(k\). A nonzero constant \(K\) causes no zero resultant. The exceptional pairs cost \(T^{5+\varepsilon}\) per \(a\). For the rest apply the per-\(a\) version of C3-104 §2 (fix \(k\) and divisors of its nonzero polynomial-height test) to remove \((P,J)>T^\tau\) at cost \(O_\varepsilon(T^{8-\tau/4+\varepsilon}+T^{3+\varepsilon})\) per \(a\).

For \(d\mid A_U\), \(d\mid R_a(b)\), so the resultant identity gives \((K(b),d)\mid(P,J)\). Also \(b\) is a unit mod \(d\) and \(h\equiv-ab^{-2}\bmod d\). If \(F\) is independent of \(C\), then \(d\le T^\tau\), so no medium divisor exists. Otherwise take \(\mathcal R\) in (2) to consist of \(b\) units and residues \(c\) satisfying \(F(b,c)=0\) and \((K(b),d)\le T^\tau\); this graph is independent of \(k\).

For \(p^e\Vert d\), set \(r=\min(v_p(K(b)),e)\). The integral resultant identity gives \(\min(v_p(F_C'(b,c)),e)\le r\) at roots. If \(r=0\), there are at most \(\deg_CF\) simple roots. If \(r\ge1\) and \(e\le r+1\), the trivial \(p^e\) bound is at most \(p^{2r}\). Otherwise partition into classes modulo \(p^{r+1}\). Within any occupied class, Taylor expansion about a root forces two roots to differ by a multiple of \(p^{e-r}\), so there are at most \(p^r\) lifts per class. The bound \(p^{3r}\) follows. This also covers specialization to the zero polynomial by \(r=e\). CRT therefore gives \(|\mathcal R|\ll_\varepsilon dT^{3\tau+\varepsilon}\).

For a fixed \(\sigma>0\), summing (2) over \(d\asymp T^\alpha\), \(\sigma\le\alpha\le1-\sigma\), costs per \(a\)
\[
 T^\varepsilon\bigl(T^{8-\alpha+3\tau}+T^{7+\alpha+3\tau}\bigr),
\]
a strict saving for \(\tau<\sigma/6\). The preprocessing is charged once. Dyadic summation and exchange of \(b,c\) prove medium-divisor deletion for both \(A_U,A_V\).

## 3. General gap witnesses, including common factors with \(a\)

For \(d\mid D_i\), write \(\lambda=\lambda_i,\mu=\mu_i\). Both \(b,\lambda\) are units mod \(d\), \(c\equiv b\bmod d\), and the complete equation implies
\[
 h\equiv2b^{-1}+a(1-2\mu/\lambda)b^{-2}\pmod d. \tag{3}
\]
There is no assumption that \((a,d)\) is bounded; this includes \((\lambda,\mu)=(1,2)\).

First, for \(e\mid a\) and \(\kappa\) a unit mod \(e\), the additional condition \(c\equiv\kappa b\bmod e\) costs per \(a,e\) at most \(T^\varepsilon(T^8/e+T^7)\). Use Fejér modulo \(a^2\) with the same Hensel stationary estimates. In inverse coordinates \(x,y\bmod a\) the restriction is \(y=\kappa^{-1}x\bmod e\). The Fourier matrix splits into paired disjoint blocks \(x=x_0+eu,y=y_0+ev\) with central Fourier kernel \(e_{a/e}(-\ell e uv)\). Diagonal unit phases do not change the norm; the block norm is \(\sqrt{(a/e)(\ell e,a/e)}\le\sqrt{a(\ell,a)}\). Cauchy over disjoint blocks preserves the norm. The main term is \(T^8/e\); the averaged nonzero term is \(T^{7+\varepsilon}\). Thus all \(d\) with \(e=(a,d)\ge T^\zeta\) may be removed once per \(a\), summing only divisor-many \(e\mid a\).

If \(e<T^\zeta\), at each shared prime remove the entire prime-power factor from the side with the smaller valuation, obtaining \(a_0\mid a,d_0\mid d\), \((a_0,d_0)=1\), \(a/a_0,d/d_0\le e\), and \((a_0,a/a_0)=1\). Actual tuples satisfy (3) modulo \(d_0\) and the original \(f_a\) congruence modulo \(a_0^2\). Setting \(v=a/a_0\), the exact expansion modulo \(a_0^2\) is
\[
 f_a\equiv b^{-1}+c^{-1}-a_0v(b^{-2}+c^{-2}+b^{-1}c^{-1}).
\]
The mixed central coefficient \(v\) is a unit modulo \(a_0\); the Hensel shifts change separate linear terms only, giving the same Fourier norm. Thus (2)'s proof applies with \(a_0,d_0\) and the graph \(c=b\bmod d_0\), even though the physical parameters are unchanged. The main term \(T^{16}/(a_0^2d_0^2)\ll T^8e^4/d^2\), and the error is \(\ll_\varepsilon C\sqrt{a_0}\,T^\varepsilon\ll T^{7+\varepsilon}\). Here \(H<a_0^2\), \(a_0d_0/C\ll1\), and the Hensel Fourier range is \(<a_0\). No counting over extra choices of \(a_0,d_0\) is required: choose the splitting deterministically for each \(a,d\).

Summing for \(d\asymp T^\alpha\), \(\sigma\le\alpha\le1-\sigma\), gives \(T^\varepsilon(T^{8-\alpha+4\zeta}+T^{7+\alpha})\) per \(a\), strictly saving for \(\zeta<\sigma/10\). For \(g\), medium divisors follow directly from R4's fixed graph method, since \(c=b,\ h=-ab^{-2}\bmod d\) and \((a,d)=1\). Alternatively the same residue graph argument applies.

## 4. Completing the mixed threshold

Reduce \(\eta\) if needed to at most \(1/10\). Start with Codex-10 §2's preliminary deletions with small \(\tau>0\): put \(A_U,A_V,D=\operatorname{lcm}_iD_i,W=\operatorname{lcm}(g,D),r=\operatorname{lcm}(A_U,A_V,W)\). On retained tuples, \(L=(P,F)g\prod_iD_iR_D\ll rT^{5\tau}\) and \(r\le L\). Thus \(L\ge T^{1+\eta}\) forces \(r\ge T^{1+\eta-6\tau}\) for large \(T\). Codex-10 removes \(L\ge T^{1.254}\), so \(r<T^{1.254}\). Codex-09 and Codex-06 remove \(A_U,A_V,g\prod_iD_i\ge T^{1+\eta/4}\). All these are fixed power savings, not numerical determinant margins propagated to the whole sector.

Assign each primary power in \(r\) to an attaining entry among \(A_U,A_V,g,D_i\). This gives pairwise coprime assigned factors \(W_U,W_V,W_g,W_i\), each \(\le T^{1+\eta/4}\). There are only a fixed number \(n\) of types, and any assigned factor possessing a divisor in \([T^\sigma,T^{1-\sigma}]\) is deleted by §§2–3, by a union over types, independently of the assignment.

Otherwise each assigned factor is \(<T^\sigma\) or has a prime \(>T^{1-\sigma}\): if all its prime factors are \(\le T^{1-\sigma}\), multiplying factors one at a time shows that a first crossing of \(T^\sigma\) produces a medium divisor (take \(\sigma<1/3\)). More precisely the product of the prime factors \(<T^\sigma\) is \(<T^\sigma\), since a first crossing is \(<T^{2\sigma}\le T^{1-\sigma}\). At most one prime \(>T^{1-\sigma}\) can occur across the mutually coprime assigned factors, because \(r<T^{1.254}<T^{2-2\sigma}\). If zero, \(r<T^{n\sigma}\); if one, the entire containing factor is \(\le T^{1+\eta/4}\), so \(r<T^{1+\eta/4+(n-1)\sigma}\). Both contradict \(r\ge T^{1+\eta-6\tau}\) when \(\sigma,\tau\) are sufficiently small in terms of \(\eta,n\). This proves the theorem.

## 5. Limitations

The graph method removes only medium factors of the specified fixed witnesses, followed by the mixed-product argument. It does not control tuples with small mixed products, arbitrary prime moduli of size \(T\), or the generic pair/collision energy. Thus the global candidate \(12/35\) is unchanged. Analytic proof reviewed independently; no claim of complete Lean formalization.