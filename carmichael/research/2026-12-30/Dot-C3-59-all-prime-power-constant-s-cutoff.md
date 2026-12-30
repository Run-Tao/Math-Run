# C3-59 — Optional all-prime-power constant-s argument

**Status (2026-12-30):** independently cross-reviewed alternative to the exceptional cutoffs in the original \(12/35\) argument, with exact rational margin checks rerun. The frozen manuscript's original squarefree-product proof remains valid; this note does not change the main exponent or assert a new global result.

Use the conventions of C3-38 and the main manuscript, including \(z_0=12/35,\ \eta=1/1000,\ F=\gamma+\mu\), \(A=X^\alpha,B=X^\beta,C=X^\gamma,M=X^\mu\). On the old live regions \(F\ge z_0\), since the raw \(MC\) bound settles all other boxes. The original proof treats constant-s lattice lines and planes using \(s_*=\prod_{p\parallel s,p\nmid a}p\) after removing two exceptional sets. Here is a different explicit treatment using all prime powers coprime to \(a\).

## 1. Discard only large prime-power support of a in s

Put \(s_a=\prod_{p\mid a}p^{v_p(s)}\) and \(\mathcal D=X^{F-z_0+2\eta}\ge1\). For each discarded pair \(a,s\) with \(s_a>\mathcal D\), choose \(d=s_a\); then \(d\mid s,\ \operatorname{rad}(d)\mid a\). Since \(a,s\) are positive in constant dyadic dilates, their number for each \(d\) is \(O(AC/(d\operatorname{rad}(d)))\). This uses the bound for positive multiples below the upper endpoint; it needs no additive one. For any fixed \(\epsilon>0\),
\[
\sum_{d>\mathcal D}\frac1{d\operatorname{rad}(d)}
\le \mathcal D^{-1+\epsilon}\sum_{d\ge1}\frac1{d^\epsilon\operatorname{rad}(d)}
\ll_\epsilon \mathcal D^{-1+\epsilon},
\]
because the Euler product of the last sum has local factors \(1+p^{-1-\epsilon}/(1-p^{-\epsilon})\). For each pair \(a,s\), there are \(O(K)\) choices of \(k\) and a divisor-many count of \(h\mid ts+a\). Absorb the small power and divisor factors by the \(X^\varepsilon\) convention. The removed cost is therefore \(\preccurlyeq MC/\mathcal D=X^{z_0-2\eta}\).

For retained points put \(s_{\rm free}=s/s_a\). It has \((s_{\rm free},a)=1\) and
\(s_{\rm free}\gg C/\mathcal D=X^{z_0-\mu-2\eta}\).
There is no restriction on the exponents of primes dividing \(s_{\rm free}\).

## 2. Constant-s lattice lines modulo prime powers

Use exactly the original affine-lattice setup and primitive shortest direction in carries \((u,0,v)\) with \(u\ne0\), so the actual physical parameterization is \(b=b_*+auj,h=h_*+avj\). Put \(P(j)=(h_*+avj)(b_*+auj)^2+a\), an integer polynomial of degree at most three. Every actual point satisfies \(s\mid P(j)\).

For \(p\mid s_{\rm free}\), the two direction entries cannot both be divisible by \(p\), since \(p\nmid a\) would allow dividing the homogeneous lattice direction by \(p\) while remaining in the lattice, contradicting primitivity. If \(u\) is a unit mod \(p\), evaluate at the root of \(b_*+auj\): the value is the unit \(a\), so \(P\) is not the zero polynomial mod \(p\). Otherwise \(v\) is a unit, and \(b_*\) is a unit as the anchor is actual and \((b_*,s)=1\); \(P\) is nonconstant linear mod \(p\). This covers even the small primes.

**Prime-power root lemma.** If an integral polynomial of degree \(\le3\) is nonzero mod \(p\), its roots mod \(p^e\) occupy at most three residue classes mod \(p^{\lceil e/3\rceil}\). Otherwise select four integer roots in distinct such classes and use Lagrange interpolation at these four roots. Every denominator product has \(p\)-valuation at most \(3(\lceil e/3\rceil-1)<e\). Since each evaluated value is a multiple of \(p^e\), all coefficients of the interpolating polynomial are divisible by \(p\) in the local ring, contradiction. This uses no separability or prime-power root-lifting assumption and covers degree smaller than three as well.

CRT over every prime power of \(s_{\rm free}\) thus places the actual integer line parameters in at most \(3^{\omega(s)}\) classes of modulus at least \(s_{\rm free}^{1/3}\). The parameter interval has length \(O(B/A)\) because \(u\ne0\). The strict margin
\[
z_0-\mu-3(\beta-\alpha)-2\eta>0
\]
holds throughout the original four old live regions, as checked below, so each class permits at most one actual parameter. Both other line cases (changing sum, and vertical constant \(b,s\)) are unchanged. This provides the divisor-many line cap without a separate square-divisor deletion.

## 3. Constant-s planes modulo prime powers

The determinant basis change in the original proof is defined separately for each prime \(p\mid s_{\rm free}\). Physical determinant \(\pm a^4\) is a unit, so the two affine direction forms on a saturated constant-s plane give a nonzero cubic term modulo \(p\). The triangular basis matrix over \(\mathbb Z\) has determinant coprime to \(p\). For \(p^e\parallel s_{\rm free}\), each column \(P_0^r\gamma\) is divisible by \(p^{er}\) at every actual point because \(s\mid P_0\). The unit determinant transfers this to the untransformed determinant, with total order at least \(54e\). Combine over all primes, obtaining full \(s_{\rm free}^{54}\) divisibility; the leading monomial may vary across primes. The original archimedean bound is \(O(L^{440})\), \(L=X^\lambda,\ \lambda=(F-3\alpha)/4\). The strict new comparison
\[
54(z_0-\mu-2\eta)-440\lambda>0
\]
is certified on the five-vertex dense polytope.

## 4. Exact certificate supplement

Append the following to the already existing exact rational certificate [c3_v3_certificate.py](../../paper/c3_v3_certificate.py) in a separate working copy (the original file remains unmodified).

~~~python
out=[]
for O in (U,V):
    for f,cond in ((E,minus(F,E)),(R,minus(E,F))):
        poly=verts(base+[(scale(-1,O),-z),(scale(-1,f),-z),(cond,0)])
        val=min(z-dot(m,x)-3*dot(widths[0],x) for x in poly)
        out.append(val)
        print(val,val-2*old_pad)
        assert val>2*old_pad
assert out==[Q(3,140),Q(6,385),Q(2,35),Q(2,35)]
before=min(54*(z-dot(m,x))-440*dot(l,x) for x in vertices)
after=before-108*old_pad
print(before,after)
assert before==Q(954,245) and after==Q(46377,12250)>0
~~~

Independently executed by the coordinating reviewer and checked by a second agent. Exact pre-pad line margins \(3/140,6/385,2/35,2/35\), after the \(2\eta\) padding \(17/875,523/38500,193/3500,193/3500\). Dense plane pre-pad margin \(954/245\), after padding \(46377/12250\). All positive. The certificate verifies these finite inequalities, not the analytic proof by machine.

The established \(12/35\) proof does not require this alternative. It is a useful simplification and confirms how one could explicitly handle all prime powers rather than first deleting large square divisors. No improvement below \(12/35\) follows from it alone.
