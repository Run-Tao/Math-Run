# Single-row square-factor projection with both axes controlled

Jan 2. This is an exact necessary positive enlargement of single actual full Korselt rows, unlike the previous squared pair-energy projection. The double-nonzero weighted mean remains OPEN. Zero and axes below the cap target for every squared-factor choice.

## 1. Exact single full equation modulo the square of either companion factor

Use variable label \(a\asymp A\), physical positive pairwise coprime labels \(a,b,c\), \(q=bc,s=b+c\), \(m\asymp M,k\asymp K\). Korselt normalized equation is \(kabc=m(ab+bc+ca)+a+b+c\), equivalently
\[
m(q+a s)=a k q-s-a.
\]
Reduce modulo \(c^2\). Its coefficient \(q+a s=ab+c(a+b)\) is a unit. Expanding its inverse to the first c-digit gives
\[
m\equiv c k-\bar a-\bar b+
c(\bar a^2+\bar b^2+\overline{ab})\pmod{c^2}.
\]
Inverses in terms without c are modulo c²; those inside c factors may be reduced modulo c. In detail multiply the numerator \(a k b c-a-b-c\) by \((ab)^{-1}(1-c(\bar a+\bar b))\): its first part is \(ck-\bar a-\bar b-c\overline{ab}\), and correction \(c(\bar a+\bar b)^2\) gives the displayed sign. In the c² convention define
\[
\phi(a)=\bar a-c(\bar a^2+\overline{ab})
       =(1-c\bar b)\overline{a+c}\pmod{c^2}.
\]
Since \(\overline{s}=\bar b-c\bar b^2\pmod{c^2}\), the single true row gives
\[
m-c k+\phi(a)+\bar s\equiv0\pmod{c^2}.
\tag{1}
\]
Its weak congruence modulo b gives \(m+\bar a+\bar c\equiv0\pmod b\), with s≡c. The two congruences combine into the product modulus \(P=b c^2\): choose \(\lambda\equiv0\pmod b,\lambda\equiv1\pmod{c^2}\), \(V=c\lambda\), and \(\Psi(a)\equiv\bar a\pmod b,\Psi(a)\equiv\phi(a)\pmod{c^2}\). Then
\[
m-V k+\Psi(a)+\bar s\equiv0\pmod P.
\tag{2}
\]
Here all a,b,c,s inverse units needed follow from physical pairwise coprimality; no prime hypothesis. Conversely (2) is exactly the combination of (1) and weak b congruence, not an assertion of the full original equality. It is permissible to count this weaker positive system. Note \(\nu=0\) low projection will recover the usual weak congruence \(m\equiv-\bar a-\bar s\pmod q\).

All statements can be permuted symmetrically. For scale choices denote the squared physical factor \(p\) (not necessarily prime), its companion \(q_0\), and the remaining variable \(r\); replace c,b,a respectively by p,q0,r. Their dyadic lengths will be denoted \(P_s,Q_0,R\) to avoid confusing squared factor with total modulus \(\mathcal P=q_0 p^2\). Write \(q=q_0 p,s=q_0+p\). The necessary condition (2) in that notation uses exactly the same formulas and physical pairwise gcd mask.

## 2. Exact finite Fourier and short natural coordinates

Use nonnegative bounded separated dyadic weights \(W_R,W_{Q_0},W_{P_s}\) on physical factors and compact smooth nonnegative weights \(W_M(m)=w(m/M), W_K(k)=v(k/K)\) covering their actual ranges. They may be chosen to have nonnegative Fourier transforms by the reflected convolution construction; this is not needed for absolute bounds, but ensures a positive relaxation. One can bound genuine prime labels by dropping primality positively in the original count. Retain physical pairwise coprimality throughout; in particular never evaluate the q0-local inverse of r on nonunits.

For fixed companion factors q0,p, let \(\mathcal M(n)=\sum_m W_M(m)e_{\mathcal P}(n m)\), \(\mathcal K(\nu)=\sum_k W_K(k)e_p(-\nu k)\), where \(\nu\equiv n\bar q_0\pmod p\). Since V/\(\mathcal P=\bar q_0/p\pmod1\), finite character orthogonality gives the exact positive projected count (summed over all actual factor weights)
\[
\mathcal N=\sum_{\substack{q_0,p\\(q_0,p)=1}}W_{Q_0}(q_0)W_{P_s}(p)
\frac1{\mathcal P}\sum_{n\bmod\mathcal P}\mathcal M(n)\mathcal K(\nu)
\sum_{\substack{r\sim R\\(r,q_0p)=1}} W_R(r)e_{\mathcal P}(n[\Psi(r)+\bar s]).
\tag{3}
\]
This is a single count, with no diagonal subtraction as in the pair square. Assume \(M\ll q,K\ll p\) by strict power margins.

Choose centered representatives n,ν and set \(j=(n-q_0\nu)/p\) integral. Smooth ordinary Poisson gives \(\mathcal M(n)=M\sum_\ell\widehat w(M(\ell-n/\mathcal P))\), \(\mathcal K(\nu)=K\sum_\ell\widehat v(K(\ell+\nu/p))\) with Fourier convention \(\widehat w(\xi)=\int w(x)e(-\xi x)\,dx\). By rapid decay and polynomial population one may restrict \(|n|\ll X^\epsilon\mathcal P/M,\ |\nu|\ll X^\epsilon p/K\) and hence \(|j|\ll X^\epsilon(q/M+q_0/K)\) with arbitrarily small fixed loss and negligible tails. At cap \(M\asymp A K\) with A the smallest label scale. If \(p\gtrsim M/K\), as for all three physical p choices there with constant comparable factors, the \(q_0/K\) term is \(O(q/M)\). In other boxes retain the literal sum. The joint Fourier weights are, up to negligible aliases,
\[
\widehat w(-M j/q-M\nu/p^2)\widehat v(K\nu/p).
\]
Changing signs of both frequencies if desired is harmless for even weights; do not assume separability. The perturbation \(M\nu/p^2\ll X^\epsilon M/(pK)\) may be Taylor-expanded only if that ratio is small with a quantified error (it need not be small for the smallest p choice).

The exact phase for a given \(r,q_0,p\) is
\[
e_q(j[\bar r+\bar s])\,
e_{p^2}(\nu[\bar r+\bar q_0])\,
e_p(-\nu[\bar r^2+\bar q_0^2+\overline{r q_0}]).
\tag{4}
\]
To verify, CRT as in the reviewed pair projection expresses \(n=q_0\nu+p j\) with the j part reduced modulo q; the projection \(\Psi\) modulo p is \(\bar r\), while modulo q0 it is also \(\bar r\). The s contribution behaves identically under this CRT split; modulo p² \(\bar s=\overline{q_0}-p\overline{q_0^2}\). This gives (4). An alternative exact reciprocal form is
\[
e_r(-j\overline{p q_0})\,
e_{p^2}(\nu\bar r+(\nu-j)\overline{q_0})\,
e_p(-\nu[\bar r^2+\overline{r q_0}]+(j-\nu)\bar q_0^2)
\,
e\left(\frac{j}{r p q_0}+\frac{j}{q_0 p^2}\right).
\tag{5}
\]
Indeed \(e_q(j\bar r)=e_r(-j\bar q)e(j/(rq))\), while \(e_q(j\bar s)=e_{q_0}(j\overline{p^2})e_p(j\overline{q_0^2})\) by CRT. Reciprocating the q0 factor gives \(e_{p^2}(-j\overline{q_0})e(j/(q_0 p^2))\). The other pieces equal (4). All inverses here are in the indicated units. The real phase in (5) is tiny at cap but kept exactly unless given an explicit error bound.

The double zero term of (3) is \(O(R Q_0 P_s MK/(Q_0 P_s^2))=O(R M K/P_s)\), using the total number of physical factor labels and the trivial m,k mass. The exact prefactor on the short double harmonic is \(MK/(q_0 p^2)\), with its actual varying q0,p kept in outer weights.

## 3. Actual ν=0 axis, all composite factors, a direct Dirichlet divisor bound

At ν=0, n=pj spans j modulo q in the exact finite expansion, \(\mathcal K(0)=O(K)\). Orthogonality in j gives the original weak single row count \(m+\bar r+\bar s\equiv0\pmod q\), multiplied by \(\mathcal K(0)/p=O(K/p)\). We prove a uniform elementary weak bound at fixed q0,p.

Let \(Y\) be any integer representing \(\bar s\pmod q\), a unit. The weak relation is
\[
r(m+Y)\equiv-1\pmod q.
\]
For integer \(D=\max(1,\lceil\sqrt{q/M}\rceil)\), in the regime \(M\ll q\) we have \(D<q\) for sufficiently large q. Elementary Dirichlet approximation (partition D equal bins and use D+1 residues of \(hY/q\), h=0,...,D) gives an integer \(1\le\ell\le D\) and \(\beta\equiv\ell Y\pmod q\) with \(|\beta|\le q/D\), up to an immaterial fixed rounding constant. Multiplying the weak equation by the actual integer \(\ell\),
\[
r(\ell m+\beta)=q z-\ell
\]
for some integer z. No cancellation of a possibly nonunit \(\ell\) is used; this is a necessary condition on weak rows. Its right side is NONZERO since \(0<\ell<q\), regardless of sign of z. Because \(|m|\ll M,\ r\ll R\),
\[
|z|\ll 1+R(DM/q+1/D)\ll 1+R\sqrt{M/q}.
\]
For each z the nonzero integer \(qz-\ell\) has polynomial height. Divisor-many positive r are possible, and m is then uniquely determined by r,z and \(\ell,\beta\). Thus the actual weak single-row count at fixed q0,p is
\[
\ll_\epsilon X^\epsilon(1+R\sqrt{M/q}).
\tag{6}
\]
This is uniform all composite q, any actual q0,p coprime. It does not assert an arithmetic density. Weighted weak sum is bounded by the same up to fixed constants. Therefore the entire ν=0 axis summed over physical companion factors is
\[
\ll_\epsilon X^\epsilon Q_0 K(1+R\sqrt{M/(Q_0 P_s)}).
\tag{7}
\]

## 4. Actual j=0 axis, all composite p, true bilinear inverse-residue weights

At j=0, n=q0ν (centered reps), (4) reduces to
\[
e_{p^2}(\nu[\bar r+\bar q_0])
e_p(-\nu[\bar r^2+\bar q_0^2+\bar r\bar q_0]).
\]
The exact Fourier D weight has principal \(M\widehat w(-M\nu/p^2)\) and V weight \(K\widehat v(K\nu/p)\); aliases are negligible with polynomial population and smooth decay. Treat (3) prefactor \(1/q_0\) by incorporating \(Q_0/q_0=O(1)\) into the actual q0 weight, and similarly fixed dyadic p scales. Both original weights and inverse mod p² terms are retained as arbitrary bounded complex coefficient weights in the following rigorous finite-field/ring bilinear step. The separate phase factors in r,q0 are unit modulus. Keep gcd(r,q0)=1 by Möbius expansion over positive d with d|r,d|q0; since r,q0 are p-units, only (d,p)=1 occur. In the resulting r=d x,q0=d y sums, the inverse-in-low-residue cross term is \(e_p(-\nu\bar r\bar q_0)\); aggregate actual coefficients by the inverse residues modulo p. There is no need to assume no repetitions: each class has \(O(1+R/(d p))\) and \(O(1+Q_0/(d p))\) representatives, and total counts \(O(R/d)\), \(O(Q_0/d)\) (dyadic lengths of positive multiples; d beyond the largest support contributes nothing). Consequently the two l² norms are at most
\[
\left[(R/d)(1+R/(d p))\right]^{1/2},\qquad
\left[(Q_0/d)(1+Q_0/(d p))\right]^{1/2}
\]
up to fixed constants, by summing squared multiplicities. For arbitrary arrays A(x),B(y) on \(\mathbb Z/p\mathbb Z\),
\[
\left|\sum_{x,y}A(x)B(y)e_p(-\nu x y)\right|
 \le \sqrt{p\gcd(\nu,p)}\,\|A\|_2\|B\|_2.
\]
This follows directly by Parseval: the map \(x\mapsto\nu x\) has preimages of size \(\gcd(\nu,p)\). It is valid for any composite p and coefficients supported on units as well. Thus after summing d harmonically,
\[
\left|\sum_{\substack{r,q_0\\ \text{physical units}}}W_R W_{Q_0}\frac{Q_0}{q_0}
e_{p^2}(\nu[\bar r+\overline{q_0}])
e_p(-\nu[\bar r^2+\overline{q_0^2}+\overline{r q_0}])\right|
\ll_\epsilon X^\epsilon
\sqrt{p\,\gcd(\nu,p)\,R Q_0(1+R/p)(1+Q_0/p)}.
\tag{8}
\]
This explicitly preserves the cross gcd mask via Möbius, not by dropping it in a signed term. At ν nonzero, sum the gcd factor over an actual short two-sided integer interval:
\[
\sum_{0<|\nu|\le N}\sqrt{(\nu,p)}
\le\sum_{d\mid p}\sqrt d\cdot 2\lfloor N/d\rfloor
\ll N\tau(p),
\]
using no +1 at the omitted zero. Smooth tails obey the corresponding bound with normalized length \(p/K\), e.g. by dyadic summation. With prefactor MK/(q0 p²), summing over the \(O(P_s)\) choices of squared factor and all ν nonzero now yields
\[
|\text{j=0,\ ν\ne0 axis}|
\ll_\epsilon X^\epsilon\frac{M}{Q_0}
\sqrt{P_s\,R Q_0(1+R/P_s)(1+Q_0/P_s)} .
\tag{9}
\]
This uses ordinary Fourier orthogonality on a composite ring, and no prime-only claim. The ν=0,j=0 overlap is already counted in the ν=0 axis, or by the direct double-zero bound.

## 5. Cap scale ledger and open direct double-nonzero target

At benchmark \(X=Z^{99}\) the three sorted labels have sizes A=Z13,B=Z15,C=Z17, M=Z18,K=Z5. The required single row upper count in this box is Z33 (the direct cap tie is already known; a uniform neighborhood theorem requires the following literal scale bounds and new signed estimates). For all choices of squared factor p and other fixed companion q0, the table below gives exponents in Z for the zero, bound (7), and bound (9); r is the remaining variable. J=q/M, N=p/K harmonic lengths and normalization MK/(q0 p²) are also shown.

\[
\begin{array}{c|c|c|ccc|cc|c}
p&q_0&r&0&\nu=0&j=0,\nu\ne0&J&N& MK/(q_0p^2)\\
C&B&A&19&26&25.5&14&12&-26\\
B&C&A&21&28&24.5&14&10&-24\\
A&B&C&27&32&28.5&10&8&-18\\
A&C&B&25&31&26.5&12&8&-20\\
B&A&C&25&30&28.5&10&10&-20\\
C&A&B&21&27&27.5&12&12&-24
\end{array}
\]
For any of these choices raw population \(R Q_0 P_s J N\) and normalization have product Z45 at the cap; hence the signed double-nonzero gain needed for direct Z33 is Z12, not the Z24 in the earlier squared-pair projection. The exact conjugated carrier is (4) or (5), with all actual factor weights, coprimalities and joint short selectors. Both axes have strictly adequate cap bounds for all choices. For example p=B,q0=C,r=A has q0/p=Z2 and q0/r=Z4, potentially useful for high-digit/carry analysis; p=A both other physical factors exceed p, potentially useful for complete low bilinear trace. No independent high lift or free period is claimed.

In other boxes keep \(p/K,q/M+q_0/K,MK/(q_0p^2)\), the literal formulas (7),(9), and direct target \(X^{1/3+\epsilon}\) or the chosen dyadic localization. Adjacent uniform margins are not established by the above cap table alone. Generic double-nonzero signed weighted estimate, including simultaneous variation of the modulus r in (5), remains OPEN.

Independent mathematical AI review passed Sections 1–5, all six choices of squared and companion factors, and exact axis bounds. The generic double-nonzero signed sum and uniform neighboring-box transfer are not proved. No external peer review.
