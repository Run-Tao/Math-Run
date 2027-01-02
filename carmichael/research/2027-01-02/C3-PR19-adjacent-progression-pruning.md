# Adjacent progression-pruning transfer (Codex 37)

Independently reviewed restricted proof candidate on the adjacent live line using the same reviewed analytical determinant inputs as Codex 37, C3-487 and Notes 28--30. This extends the progression deletion to the local scale of the adjacent boxes; it is not a global exponent theorem or an estimate of the remaining noncollinear moment.

Use \(X=T^{21}, A=T^{3-\delta},B=C=T^3,M=T^{4+\delta/3}, 0\le\delta\le1/10\), and the genuine full equations of Codex 37 in fixed \((b,c)\) fibres. Let \(q=bc,s=b+c,Q=q+sa,D=q^2,E=s^2-q,R=(qm+s)/a\). Take \(\log_T\) units, so
\[
 \alpha=3-\delta,\ \beta=\gamma=3,\ \mu=4+\delta/3,\quad
 B_0=6,\ D_0=12,\ K=1+4\delta/3,\ J=7+4\delta/3 .
\]
The local exponent for a desired residual third moment is \(21-2B_0=9\).

## 1. Progression population

Take threshold \(h=1/3\), proposed horizontal width \(u_0=\alpha-h=8/3-\delta\). In a genuine progression through an actual anchor \(a_0\), write \(a=a_0+d x\), with \(d\ge1\) and \((d,q(q+s a_0))=1\); take the actual width \(u=\min(u_0,\alpha-\log_T d)\) if nonnegative. Bounded intervals are counted directly. For zero-origin multiple classes one also allows \(a_0=0\) and \((d,q)=1\). Then \(Q=Q_0+L x\) with \(Q_0=q+s a_0,\ L=sd\), the actual \(L T^u\ll Q_0\asymp T^{B_0}\), and all the primitive-unit conditions of Codex 37 apply. The basepoint \((-Q_0/L,-E/D)\) is in lowest terms. All fixed-coordinate and linear-\(k\) graph alternatives have the inherited bounds (here \(K<\gamma\) and \(M<q\) uniformly).

Use Codex 37 equations (3)--(5) with surface shape \(\theta=4/5\), curve shape \(p_*=2\), degree tail 80. For \(u=u_0\),
\[
 S(u)=\max(0,(133u+110J-85D_0)/218)
\]
has endpoint values \(157/327\) and \(3181/6540\), respectively, both \(<1/2\). The exact curve budget with \(\ell=i-r\) is
\[
 P(H)=\frac{(3\ell+4j)u+(\ell+j)J-\ell D_0
          -3[H+(j-r)B_0-jK]}{(\ell+2j)^2}.
\]
The individual height choices remain \(iu,\ jK+\mathbf 1_{f<j}B_0,\ fK+rD_0-i(B_0-u)\), and the averaged lattice height \(iu+r\gamma-j(\gamma-K)/2\). For the weaker \(f<j\) specialization use \(f=r\). Strict lattice hypotheses \(0<K<\gamma,\gamma+K<4\beta\), and \(0<u_0<\alpha\) hold throughout. The exact finite certificate checks all 331,721 partial-degree/multiplicity/specialization types \(i,j<80,\ j\ge2\), choosing a single affine height simultaneously at both endpoints \(0,1/10\). The minimum curve slack against \(W_*=1-S(u_0)\) is \(18763/54500>0\). The large-degree tail \(\max(u_0,K)/80\) lies below \(W_*\), as do \(S\) and the linear cases. All inequalities extend by convexity. When using any smaller actual width \(u\), the costs do not increase: substituting each height into \(P\) leaves slope numerator at least \(4j-3r>0\), and \(S\) and the degree tail are nondecreasing. Thus no padding of a progression beyond its actual width occurs.

For clarity the averaged lattice payment remains uniform even for the largest chosen block in a fibre. Use \(\Lambda=\{(w,t):qw\equiv t\bmod s\}\) with norm \(\max(|w|,T^K|t|)\) and let its shortest scale be \(T^{(\gamma+K)/2-\Delta}\). There are \(O_\epsilon(T^{B_0-2\Delta+\epsilon})\) such physical pairs (dyadic \(\Delta\) strata), by fixing \(b,w,t\) and using \(s\mid b^2w+t\ne0\). Zero-coordinate shortest vectors are excluded at the strict margins (\(w=0\) would require \(s\mid t\), \(t=0\) would require \(s\mid w\)); nonzero cancellation is excluded by \(|t|<b^2\). The reduced-basis leading-column argument of Codex 37 replaces the averaged height by \(H_s-j\Delta-o(1)\) simultaneously for all these actual progressions in each fibre. The resulting block cost increment is at most \(3j\Delta/(\ell+2j)^2\le\Delta/j\), paid by \(2\Delta\) in the physical-pair population; we never sum over all shifts or steps. Let \(U_{bc}\) be the maximum true progression population under the width rule, including multiple classes at \(a_0=0\). The pointwise good budgets and this averaged payment therefore give \(\sum_{b,c}U_{bc}\ll_\epsilon T^{7+\epsilon}\).

## 2. Stronger separated true triple reduction

Delete individual neighbours with \((a,s)\ge T^{1/3}\) by fixing each divisor \(d\mid s\) at least \(T^{1/3}\), and using the corresponding zero-origin multiple class of width \(A/d\le T^{u_0}\). Divisor-many classes per fibre and the bound for \(U_{bc}\) show this whole mass costs \(T^{7+o(1)}\).

Define a bad ordered pair through anchor \(a_i\) if
\[
 |a_j-a_i|/(|a_j-a_i|,s a_i)\le T^{\alpha-1/3}.
\]
Indeed put \(d=(|a_j-a_i|,s a_i)\). It divides \(s a_i\), which is a unit modulo \(q(q+s a_i)\) by the actual masks. The second label belongs to the progression through \(a_i\) of that step, at the permitted actual width. Divisor-many steps give at most \(U_{bc}T^{o(1)}\) bad partners for each true anchor. Every mutual gcd at least \(T^{1/3}\) is included in the same bad rule (up to harmless fixed-width paddings), since the gcd divides both \(a_i\) and the difference. We count both orientations explicitly.

Fibres for which a fixed positive fraction of ordered pairs are bad have size \(O(U_{bc}T^\epsilon)\); their entire single mass is \(O_\epsilon(T^{7+\epsilon})\) by the sum just proved. On remaining fibres impose the previous individual/mutual gcd restrictions if desired; the new smaller mutual cutoff is enforced through the bad-pair rule. Choose the bad-pair fraction sufficiently small, for example \(1/100\), and use the union bound on all six ordered edges of distinct triples. Remove bounded/subpower populations and collinear triples as in Note 31; the collinear contribution is \(O(n^2T^\epsilon)\) for a true fibre with \(n\) neighbours. A positive fraction remains. Hölder therefore leaves the same sufficient target \(T^{9+o(1)}\) on ordered distinct true noncollinear triples with **every** pair gcd less than \(T^{1/3}\), every individual \((a_i,s)<T^{1/3}\), and for all ordered edges the ratio above strictly larger than \(T^{\alpha-1/3}\) (fixed constants in widths can be absorbed by enlarging the bad rule). This is a stronger progression exclusion on this adjacent line, not an aggregate bound on all triples containing a bad edge. The elementary direct fixed-\(k\) divisor bound (stronger than the adjacent Note38 extension) permits simultaneous near-\(k\) edge deletion and may be combined by choosing the fixed fraction cutoff small enough.

The analytic determinant chain is inherited as in Codex 37, and the finite script tests only exponent/type inequalities. No closed endpoint or global exponent change is claimed.


Independent mathematical audit and separate exact Python rerun passed all 331,721 types and both endpoints. These checks are finite arithmetic and retain the inherited determinant estimates. No aggregate estimate of all bad triples or proof of the high-separation residual is claimed.
