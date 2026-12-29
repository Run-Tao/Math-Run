# C10. Short ramps, true sign reversals, and a half-endpoint prime detector

For \(P\) squarefree and \(v\ge0\) write \(F_v(P)=\sum_{d\mid P}\mu(d)(v-\log d)_+\), \(L=\log N\), \(S=\mathfrak S(N)\asymp\kappa(N)\). Parts I, II and the unrestricted Chen version of III are unconditional for each sufficiently large prescribed even \(N\). The C8 cell version uses precisely C8's hypotheses. Part IV concerns a **geometric model**, not a modified series of genuine primes.

## I. Negative cross variation is genuinely present at natural mass

Fix intervals \(I_1=(a,b],I_2=(c,d]\) with \(0<a<b<c<d<1/8\). Define \(\Delta_1 F=F_{bL}-F_{aL}\), \(\Delta_2 F=F_{dL}-F_{cL}\); these are at **fixed** thresholds based on \(\log N\), not variable thresholds based on \(\log P\). For \(N/L^4\le p,P=N-p\le N-N/L^4\), \(p\) prime, \(P\) squarefree and coprime to \(N\):
\[
 \sum_{\substack{p,\ \Omega(P)\ge3\\\Delta_1F(P)\Delta_2F(P)<0}}
   (\log p)\,|\Delta_1F(P)\Delta_2F(P)| \gg_{I_1,I_2} NSL.
\]

**Proof.** On this whole interval [B42, formula (1)](../42-short-ramp-quadratic/B42/B42-unconditional-true-short-ramp-covariance-zh.md) gives weighted covariance of \(F_{sL},F_{tL}\) with main \(S|I|L\min(s,t)\). Its mixed increment across disjoint time intervals is zero; the aggregate signed increment product is \(o(NSL)\). Replacing the von Mangoldt weight by true primes loses \(O(N^{1/2+o(1)})\), since \(|F_{tL}|\le L\tau(P)\) and proper prime powers are sparse. On the [C7 genuine rough Chen roots](./C7-fixed-Chen-anchor-prime-stars.md), no divisor \(1<d\le N^{1/8-o(1)}\) exists: the two increments are exactly \((b-a)L,(d-c)L\). The \(\gg SN/L^2\) roots supply positive weighted mass \(\gg NSL\). For every squarefree prime-or-semiprime \(P\) on the whole interval, \(F_v(P)\) is nondecreasing up to \(\tfrac12\log P>dL\) for sufficiently large \(N\) (the exact spline is in part III), so these cannot supply any negative mass. Balancing the positive mass up to \(o(NSL)\) proves the assertion. This statement concerns signs of two increments, **not** the sign of \(\mu(P)\).

## II. Qualitative joint laws can be implanted in the genuine prime sequence

Let \(0<a_i<b_i<\gamma\) for \(1\le i\le k\) be fixed, disjoint ordered exponent bands, with \(B=\sum_i b_i\) and **strict budget \(B+2\gamma<1/2\)**. Consider \(p,P=N-p\in[N/3,2N/3]\). Unconditionally \(\gg_{\mathbf a,\mathbf b,\gamma}SN/L^2\) actual primes \(p\) have squarefree complement
\[
 P=r_1\cdots r_k v,\qquad N^{a_i}<r_i\le N^{b_i}\ {\rm prime},\qquad
 P^-(v)>N^\gamma.
\]
Each such complement has exactly those \(k\) small primes. On it the **entire** short path is known:
\[
 \frac{F_{\theta L}(P)}{L}=
 \sum_{A\subset[k]}(-1)^{|A|}\left(\theta-\sum_{i\in A}\frac{\log r_i}{L}\right)_+
 \qquad(0\le\theta\le\gamma).
\]
In contrast to [B37's marked ramp moments](../37-localized-factor-geometry/B37/B37-polynomial-factor-localized-moments-GRH-zh.md), this version excludes **all other polynomial-scale** marks through \(N^\gamma\), at the expense of the linear-sieve budget; it does not resolve the residual parity.

**Proof of the counting assertion.** Take \(A=\prod r_i\) over the indicated distinct bands, excluding primes dividing \(N\); tuples are already uniquely ordered. For each \(A\) start with central primes \(p\equiv N\bmod A\) and sieve the quotient \((N-p)/A\) by \(\ell\le z=N^\gamma,\ \ell\nmid N\). The count for squarefree sieve variable \(e\) has usual progression main \(X_A g_A(e)\), \(X_A=(\operatorname{Li}(2N/3)-\operatorname{Li}(N/3))/\varphi(A)\), \(g_A(e)=\varphi(A)/\varphi(Ae)\), multiplicative in squarefree \(e\). At \(\ell\mid A\) this factor is \(1/\ell\), otherwise \(1/(\ell-1)\). All these moduli are reduced for the class \(N\); primes dividing \(N\) are automatically absent from the quotient except for a possible \(p\mid N\), negligible \(O(\log N)\). They can also be discarded before summing since any such central \(p\) determines a single \(P\) with \(O_k(1)\) possible marker tuples (all \(r_i\ge N^{\min a_i}\)).

Choose \(D=N^\nu\) with \(2\gamma<\nu<1/2-B\). Apply the standard dimension-one lower linear sieve, \(s=\nu/\gamma>2\), so \(f(s)>0\) (see e.g. [Bordignon–Johnston–Starichkova, §2, Theorem 6](https://arxiv.org/pdf/2207.09452), or the classical Rosser–Iwaniec version). The uniform dimension bound follows by domination by \(\prod_{w\le\ell<z,\ell>2}(1-1/(\ell-1))^{-1}\le(\log z/\log w)(1+O(1/\log w))\) for large \(w\); finite small primes can be pre-sieved, uniformly because only finitely many for fixed error parameter. The product \(V_A(z)=\prod_{\ell\le z,\ell\nmid N}(1-g_A(\ell))\asymp S/L\) uniformly: the \(\ell\mid A\) adjustments are bounded convergent products, and primes dividing \(N\) above \(z\) give \(1+o(1)\). Thus the lower main per tuple is \(\gg X_A S/L\). It is **not** necessary that every single large modulus separately achieves this main.

On summation over tuples, the absolute remainder of the upper/lower sieve weights is \(O_A(N/L^A)\) for every fixed desired power (here the exponent symbol is independent of the marker product): each progression modulus \(q=Ae\le N^{B+\nu}\) occurs at most \(\tau(q)^{O_k(1)}\) times. Ordinary maximal Bombieri–Vinogradov applies with that divisor multiplicity: split at \(\tau(q)^C\le L^M\), use BV with an arbitrarily large log saving there, and in the tail use the elementary bound \(E(q)\ll N\tau(q)L/q\) and \(\sum_{q\le N}\tau(q)^K/q\ll_K L^{O_K(1)}\), taking \(M\) sufficiently large. Constant-modulus pre-sieving, if used, does not change the fixed power gap. The same argument holds with arbitrary weights \(0\le w_A\le1\), with the main weighted by \(\sum_Aw_A/\varphi(A)\). With all weights 1 this sum is bounded below by a positive constant by Mertens' theorem on each fixed band; primes dividing \(N\) there remove \(o(1)\) mass. After sifting, the decomposition into marker tuple and remaining quotient is unique. Any remaining nonsquarefree \(P\) must have \(j^2\mid P\) for an integer \(j>z\), at total cost \(O(N/z)\); repetitions of small marker primes were already excluded by sieving the quotient. This proves the assertion. The path identity is then the divisor expansion itself, not a prediction from a moment model.

**Explicit actual reversal with bounded rank.** Take the two exponent bands \((.009,.010],(.011,.012]\), \(\gamma=.21\), which have \(.022+.42<.5\). The quotient \(v>1\) has at most four prime factors since five would exceed \(N\); hence \(3\le\Omega(P)\le6\). For every such \(P\), the normalized path has slope \(+1\) on \((.003,.005)\), and \(-1\) on \((.013,.018)\): both singleton markers and no two-marker subset have crossed in the latter interval. Consequently at these two specified disjoint cuts there are actually \(\gg SN/L^2\) true prime anchors with opposite signs and uniformly bounded complementary rank; it is not just a weighted bound potentially furnished by extreme divisor counts. Counting each with its exact slope sizes already gives \(\gg NSL\) negative mixed mass. No conclusion about whether that bounded rank is odd or even.

## III. A quantitative detector on the true Chen support at half of \(\log P\)

Here the normalization **changes explicitly**: \(R_t(P)=F_{t\log P}(P)/\log P\). For squarefree \(P\) with \(1\le\Omega(P)\le2\) and \(0\le t\le1/2\),
\[
 R_t(P)=
 \begin{cases}
 t,&P\text{ prime},\\
 \min(t,\alpha),&P=rw,\ r<w\text{ primes},\quad\alpha=\log r/\log P .
 \end{cases}
\]
Let \(D_\delta(P)=(R_{1/2}(P)-R_{1/2-\delta}(P))/\delta\), \(0<\delta\le1/10\). It equals 1 on primes and lies in \([0,1]\) on semiprimes; it can be nonzero there **only** when \(\alpha>1/2-\delta\).

On (a) the unweighted rough Chen roots from C7 §1, put \(M_0=SN/L^2\); or (b) a fixed C8 cell \(g\) with the admissible count \(K_g\) and tame singular factor \(V_g=O(1)\) from [C9](./C9-dispersed-prime-dilations.md), put \(M_0=SN/L^6\). Let \(G\) be the number of genuine prime roots of the corresponding set \(\mathcal A\). Uniformly in \(0<\delta\le1/10\),
\[
 0\ \le\ \sum_{P\in\mathcal A}D_\delta(P)-G
 \ \ll\ M_0\!\left(\delta+\frac{\log L}{L}\right).
\]
In the cell case the implicit constant may depend on its stipulated fixed tame bound. The same averaged estimate holds across **all** C8 cells, because \(\mathbb E V_g=O(1)\). To see this, \(P\ge N/L^4\) so every semiprime contributor has \(N^{1/2-\delta}/L^2\le r\le\sqrt N\). For (b), [C9, (1)](./C9-dispersed-prime-dilations.md) bounds the number for each \(r\) by \(O(V_g M_0/r)\). For (a), sieve the variable \(w\le N/r\), with forms \(w,N-rw\) both prime: away from \(\ell=r\) the only possible root collision divides \(N\); one obtains \(O(M_0/r)\) by the same two-form bound, uniformly over the relevant \(r\). The harmonic sum over the displayed range is \(O(\delta+(\log L)/L)\), uniformly by the PNT/Mertens formula with \(O(1/\log N)\) remainder at these polynomial endpoints. This gives the claimed discrepancy.

Thus a lower bound of fixed positive normalized size for this secant, uniform as the small mesh \(\delta\downarrow0\), would imply prime roots of main order. Such a lower bound **on the true Chen support** is not provided by the short-ramp BV covariance. This detector is useful because spurious positives have an independently bounded mass, not because the definition alone solves Goldbach.

## IV. Exactly how a short-prefix geometric model can hide the prime atom

Use the ordered simplex measures of F7, with \(k=1\) the unit point \(x_1=1\), and \(k=2\) measure \(d\mu_2=d\alpha/[\alpha(1-\alpha)]\), \(0<\alpha<1/2\). Fix **one** \(T<1/2,\ T>0\). Delete the \(k=1\) unit atom and add probability measure \(\mu_2|_{(T,1/2)}/J_T\), where
\[
 J_T=\int_T^{1/2}\frac{d\alpha}{\alpha(1-\alpha)}=\log\frac{1-T}{T}.
\]
The entire observed process \(R_t,\ 0\le t\le T\), AND the entire multiset of factor exponents \(\le T\), are pointwise the same for the deleted and added configurations: a straight line \(R_t=t\) and an empty multiset. Every integrable joint test of these observables, of any order and not necessarily polynomial, is unchanged. This is a finite signed change even when the complete background simplex measure is not finite. It is not just covariance matching. \(1/J_T\) is the smallest possible \(L^\infty(\mu_2)\) **added density** when compensating solely by this two-factor sector, attained by that constant density. At \(T=1/4\) it is \(1/\log3\); as \(T\uparrow1/2\) it diverges like \(1/[4(1/2-T)]\). When \(T>1/3\) no \(k\ge3\) sector can simultaneously have all \(x_i>T\). The construction is for each fixed \(T\) and does **not** give one uniformly bounded replacement for all \(T\uparrow1/2\). Nor does it modify genuine primes or prove any signed arithmetical model. Part III explains the arithmetic significance of bounded density right at this endpoint.

[Finite checks](./verify_C10.js) and [receipt](./C10-receipt.json). Finite examples use realistic small integer marker primes to test the algebra; no finite search is presented as validation of an asymptotic theorem. No publication-priority claim.
