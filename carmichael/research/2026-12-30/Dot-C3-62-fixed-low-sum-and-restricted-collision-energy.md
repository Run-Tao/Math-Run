# C3-62 — Fixed low-sum mass and restricted collision energy

**Status:** unconditional local bounds, independently reconstructed and reviewed by multiple AI mathematical reviewers. These prune restricted sectors of the C3-50/C3-58 collision problem; no global energy exponent or improved Carmichael exponent is claimed.

Write \(X=T^{35}\), with critical scales \(a\asymp T^4,\ B,C\asymp T^5,\ H\asymp T^6,\ K\asymp T^3\). In the low-cell chart, unit residues \(x,y\bmod a\) have \(h_0=x+y\bmod a\), \(P=xy\bmod a\). The remaining affine variables \(i,j,v\) have intervals of lengths \(O(R),O(R),O(V)\), where \(R\asymp T,\ V\asymp T^2\), and satisfy \(x^2i+y^2j+v=\text{offset}\pmod a\). Write \(n_C\) for the occupancy of low cell \(C=(x,y)\). As in C3-58, \(\sum_C n_C^2\ll_\varepsilon X^\varepsilon a^2\) at the critical scale.

## 1. Condition on a fixed \(h_0=q\)

For every modulus, including even composite \(a\),
\[
 N(q):=\sum_{x+y=q\bmod a} n_C
 \ll_\varepsilon X^\varepsilon\{a+R\min(a,R(q,a))\}.
\]
In particular a unit or small-gcd low sum \((q,a)\ll a^{1/2}\) costs only \(aX^\varepsilon\).

Anchor each occupied cell; all other points give nonzero differences \(I,J,N\) of sizes \(O(R),O(R),O(V)\), satisfying
\[
 (I+J)x^2-2Jqx+Jq^2+N=0\bmod a.
\]
The case \(I=J=0\) cannot give a nonzero difference. For \(A_0=I+J\ne0\), let \(g=(A_0,-2Jq,Jq^2+N,a)\), \(m=a/g\), \(\delta=(g,2q)\). Here \(g\ll R\), \(A_0=gi\ne0\), \(J\) is a multiple of \(g/\delta\), and \(N\) lies in one residue mod \(g\). Divide the polynomial by \(g\). A primitive quadratic modulo \(m\) has at most \(8^{\omega(m)}\sqrt{(\mathcal D,m)}\) roots, where \(\mathcal D\) is its discriminant. Indeed at odd prime powers use square completion if the leading term is a unit, simple Hensel lifting if only the linear coefficient is a unit, and no roots otherwise. At powers of 2 with odd leading coefficient, \(2Ax+B\) maps roots to square roots of \(\mathcal D\) modulo \(2^{e+2}\); the standard valuation count is at most \(8\sqrt{(\mathcal D,2^e)}\). The other 2-adic cases are simple lifting or no roots.

With \(N\) running in one residue class modulo \(g\), the discriminant of the reduced polynomial is affine in the resulting integer variable with coefficient \(-4i\). Expand the square-root gcd bound by divisors \(d\mid m\); each contributes at most
\[
 \sqrt d\{O((V/g)(4i,d)/d)+1\}.
\]
For nonzero \(|i|\ll R/g\), \(\sum_i (4i,d)\ll_\varepsilon X^\varepsilon R/g\), by divisor expansion and the factor 4. There are \(O(R\delta/g)\) choices of \(J\), and lifting roots back to modulus \(a\) costs \(g\). Summing for this \(g\) gives at most
\[
 \ll_\varepsilon X^\varepsilon R^2\delta(V/g^2+\sqrt a/g^{3/2}).
\]
Since \(\delta\le g\), summing divisor-many \(g\) bounds this part by \(X^\varepsilon R^2(V+\sqrt a)\).

If \(A_0=0\) and \(J\ne0\), the linear congruence has \(d_J=(2Jq,a)\) roots per consistent \(N\). Those \(N\) occupy one class mod \(d_J\), giving \(O(V+d_J)\). Sum over \(J\) to obtain \(O(RV+R\min(a,2R(q,a)))\). The anchors themselves number at most \(a\). Inserting the critical scales proves the displayed bound.

## 2. Low-product proximity

Let \(a=\beta a_{\rm good}\), where \(a_{\rm good}\) is odd squarefree and coprime to \(\beta\); place the factor at 2 and all complete repeated-prime powers into \(\beta\). With fixed low sum \(q\), the number of low cells \(C'\) whose products differ from \(P\) by circular distance at most \(D_0\) modulo \(a\) is at most
\[
 J_0=(2\lfloor D_0\rfloor+1)\beta\,2^{\omega(a_{\rm good})}.
\]
Indeed for each possible product \(P'\), the monic equation \(z^2-qz+P'=0\) has at most two roots per good prime, and the bad component contributes at most \(\beta\) residues. The neighbor relation is symmetric. For any nonnegative weights \(w_{C,D}\) on candidate labels \(D\) with \(\sum_Dw_{C,D}\le n_C\),
\[
 \sum_{C\sim C'}\sum_D w_{C,D}w_{C',D}
 \le \sum_{C\sim C'}n_Cn_{C'}\le J_0\sum_C n_C^2.
\]
The final inequality is \(2uv\le u^2+v^2\). This applies to the grouped carry collisions of the retained chart, and does not require carry independence.

On \(\beta\le T^\eta\), \(D_0=T^{1-\delta}\) with \(0<\eta<\delta<1\), the total over \(a\asymp T^4\) is \(\ll_\varepsilon T^{13-\delta+\eta+\varepsilon}\), strictly below the target baseline \(T^{13}\). The excluded **actual tuples** on large \(\beta\) are power-sparse: the powerful odd/repeated part \(m\) has square divisor \(d^2\) with \(d\ge m^{1/3}\); the number of such \(a\asymp A\) is \(\ll A/T^{\eta/3}\) (up to harmless constant loss at 2). The raw fixed-\(a\) count is \(\ll_\varepsilon KCX^\varepsilon\). This deletion is for the actual count, not an unproved estimate on discarded relaxed energy.

## 3. Exact and near-exact reciprocal collisions

Here \(s=b+c,\ q_*=bc\), and the ratio \(U=s/q_*\). If \(U=P_1/Q_1\) in lowest terms, then
\[
 (P_1 b-Q_1)(P_1 c-Q_1)=Q_1^2.
\]
There are divisor-many integral possibilities for \(b,c\) with the same exact ratio. For fixed \(a,b,c\) the low congruence fixes \(h\bmod a^2\), since \(bc+as\) is a unit mod \(a\); the \(h\)-interval at the wing has length \(H\ll a^2\). Thus exact ratio collision energy is \(\ll_\varepsilon X^\varepsilon W\) for retained candidate mass \(W\).

For two candidates with the same low sum \(h_0\), cross-determinant \(D_{\rm det}=s_2q_1-s_1q_2\) is divisible by \(a\). For \(D_{\rm det}=aj\), fixing the first candidate and \(j\) gives
\[
 (s_1 b_2-q_1)(s_1 c_2-q_1)=q_1^2-s_1D_{\rm det}.
\]
For \(|j|\le T^{1-\delta}\), the right side is nonzero because \(q_1^2\asymp T^{20}\), \(s_1D_{\rm det}\ll T^{10-\delta}\). Divisor-many completion and the same \(h\)-uniqueness give restricted energy \(\ll_\varepsilon X^\varepsilon(1+T^{1-\delta})W\). Since \(W\ll_\varepsilon T^{12+\varepsilon}\), this is power-saving against \(T^{13}\).

These are precise same-sum/near-product or near-reciprocal sectors. Generic collisions between separated low cells remain uncontrolled. Neither this bound nor the fixed-sum first moment alone proves the required generic energy saving. All displayed inequalities retain their strict margins in a sufficiently small logarithmic neighborhood of the wing.
