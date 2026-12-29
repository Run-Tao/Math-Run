# D14a. A moving-shift prime remainder for two disjoint Rosser sieves

This is the analytic input to D14. All exponents are fixed; the estimate is pointwise for a moving positive even shift \(a=N\), not averaged over shifts. It is not a general level-of-distribution theorem for arbitrary weights on moduli up to \(N^{.548}\).

Put \(L=\log N\). Use one of the rows
\[
 (U,h,H)=(.210,.548,.549),\quad(.230,.542,.5425),\quad(.237,.532,.5323).
\]
Let \(\delta=10^{-6},\epsilon=\delta/100,\nu=\delta/1000\) and \(0<\eta<\nu/4\) fixed. On primes \(w=N^\eta\le p<z=N^U,\ p\nmid N\), use the ordinary dimension-one Rosser weights \(\lambda_b^\pm\) of level \(N^h\). On smaller primes \(p<w,\ p\nmid N\), take any 1-bounded coefficients \(\lambda_s(e)\) supported on their squarefree products \(e\le N^\nu\). Write \(\pi_I(q,N)\) for the number of primes in \(I\) congruent to \(N\bmod q\), and \(\pi_I=\pi_I(1,N)\). If \(N/L^{10}\ll x\le N,\ I\subset[x,2x]\), then for each fixed \(A>0\),
\[
 \sum_{e,d}\lambda_s(e)\lambda_b^\pm(d)
   \{\pi_I(ed,N)-\pi_I/\phi(ed)\}\ll_{A,\eta}N L^{-A}.\tag{A}
\]

**Primary inputs.** J. D. Lichtman, [Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier](https://arxiv.org/pdf/2309.08522), Prop. 5.2 (four displayed hypotheses, explicitly uniform in the residue), Prop. 3.2, Lemmas 3.3–3.4, 4.1–4.3, and the reduction in the proof of Thm 1.7, §3. We do **not** assert that the original Rosser weight is triply well-factorable; nor appeal to a fixed-\(a\) remainder at \(a=N\). The explicit spectral exponent used below is \(t=7/32\).

### 1. Separate the modulus coefficients

The coefficient of a strictly decreasing tuple \(p_1>\dots>p_k\) is zero or \((-1)^k\), depending on the ordinary Rosser prefix inequalities \(p_1\cdots p_{j-1}p_j^3<N^h\) at the required parity of \(j\) (odd for upper, even for lower). Consequently, every retained tuple satisfies
\[
  p_1\cdots p_{j-1}p_j^2<N^h\quad(1\le j\le k).
\]
At a parity without a cut this follows from the preceding cut and decreasing order; at the first prime of the lower sieve use \(2U<h\). Also \(k=O_\eta(1)\).

Partition the large primes into multiplicative bins of ratio \(1+L^{-J}\), clipping the first and last bins at \(w,z\); \(J>A+8\). Use the upper endpoints of the bins as frozen prime sizes. Discard tuples meeting repeated bins or straddling a prefix inequality. Their **total** (not per-box) contribution to the absolute error in (A) is \(O_\eta(N L^{2-J}+N^{h+\nu+o(1)})\): with other primes fixed, a pivot prime lies within multiplicative factor \(1+O_\eta(L^{-J})\) of another prime or a determined prefix boundary, so its reciprocal sum is \(O_\eta(L^{-J}+N^{-\eta})\) even over integers. The other primes have bounded reciprocal sum per coordinate, since all are in \([N^\eta,N^U]\). Sum \(1/e\le O(L)\), use \(\pi_I(ed,N)\le 2N/(ed)+1,\ 1/\phi(ed)\ll \log L/(ed)\). For the integer-error term use uniqueness of the small/large decomposition and decreasing order, and \(ed\le N^{h+\nu+o(1)}\) for contributing tuples. One may include all ambiguous bins touching the support: the inferred product bound changes only by \(1+O_\eta(L^{-J})\). There are \(L^{O_{\eta,J}(1)}\) interior bin tuples; on each the modulus coefficient is exactly constant sign times the product of the independent prime indicators.

Let \(D_*=x^{H-2\delta}, T=x^{2H-1}\). Every surviving tuple of upper endpoints satisfies the preceding square-prefix condition with \(D_*\) in place of \(N^h\), since \(h<H-2\delta\) and \(N/x\le O(L^{10})\). All bin tuples of length \(\le2\), and any whose frozen total product is \(<T\), may be jointly removed first and bounded by ordinary prime Bombieri–Vinogradov with arbitrary log saving: \(ed\le N^{\max(2U,2H-1)+2\nu}<N^{.48}\); for each modulus its coefficient is at most one by uniqueness. Other tuples have a nonempty prefix of frozen product \(b\) just reaching \(T\). Then
\[
 T\le b\le x^B,\qquad B=\max(U,4H-2)+.00015.
\]
Indeed if its length is one use \(p_1\le N^U\); otherwise the last factor is bounded by the previous product (at least the first factor), which was less than \(T\). All inequalities below are for frozen upper endpoints, so choices of grouping never depend on the values of primes inside their bins.

### 2. The two valid packings for a Type II source

Let \(x^{2\delta}\le Y\le x^{1/3+\epsilon}\) be the short HB source length; \(A_0=Yx^{-\delta}\), so \(x^\delta\le A_0\le x^{1/3+\epsilon-\delta}\). In both cases the empty product is 1.

(i) If \(A_0\le D_*/x^B\), pin the prefix \(b\) in group 2. Put the remaining factors successively into groups 1 and 3 of capacities \(A_0, D_*/(A_0 b)\), both at least one. If the next \(p\) fits neither, the product of the current occupancies times \(p^2\) exceeds \(D_*/b\), contradicting the square-prefix condition. Write \(d_1\le A_0,\ d_2=b,\ d_3\le D_*/(A_0 b)\) for the frozen grouped sizes. The three monomials below at scale \(A_0\) satisfy
\[
 A_0^2b d_3^2\le D_*^2/b\le x^{1-4\delta},\qquad
 N^t A_0 d_1 b^5 d_3^2\le x^{(1+\epsilon)t}D_*^2 b^3,
\quad
 (A_0d_3/b)^{2t} A_0d_1 b^5d_3^2\le D_*^{2+2t} b^{3-4t}.
\]

(ii) If \(A_0>D_*/x^B\), the previous two-capacity scheme need not have both capacities \(\ge1\). Instead put **all** the big factors into groups 1 and 2 of capacities \(A_0,D_*/A_0\) by the same square-prefix argument; leave group 3 empty. Both capacities exceed one. Write \(v=\log_x A_0>H-2\delta-B\). For the same three monomials the exponents are at most
\[
 H+v,\qquad (1+\epsilon)t+5H-3v,\qquad (5-2t)H-(3-4t)v.
\]
In the last estimate combine all powers of group 2 first; its exponent \(5-2t\) is positive. Replacing \(v\) by its lower bound in the last two gives \((1+\epsilon)t+2H+3B+6\delta\), \((2+2t)H+(3-4t)B+6\delta\).

Finally include the small modulus \(e\le N^\nu\le x^{2\nu}\) in group 3; restore \(Y=A_0 x^\delta\), and partition the actual groups into dyadic sizes \(Q_1,Q_2,Q_3\). Every group coefficient is 1-bounded, because distinct large prime bins and the disjoint small-prime support uniquely determine all its factors from its product. Every group is coprime to \(N\). Finite factors such as the ratio between actual and frozen sizes are harmless in these inequalities: each big group lies in its multiplicative window of relative width \(1+O_\eta(L^{-J})\); in (i) one may also use monotonicity after combining the powers of \(Q_2\). Relative to the bounds at \(A_0\) the second monomial costs at most \(x^{\delta+4\nu+o(1)}\), the third costs at most \(x^{(1+2t)\delta+(4+4t)\nu+o(1)}\), and the first costs at most \(x^{2\delta+4\nu+o(1)}\). For the three rows \((1+\epsilon)t+2H+3B<1.996,\ (2+2t)H+(3-4t)B<1.82\), and \(H+1/3+\epsilon<.89\). We obtain, including the first size restriction, precisely
\[
 Q_1<Yx^{-\epsilon},\quad Y^2Q_2Q_3^2<x^{1-8\epsilon},\quad
 N^tYQ_1Q_2^5Q_3^2<x^{2-15\epsilon},\quad
 (YQ_3/Q_2)^{2t}YQ_1Q_2^5Q_3^2<x^{2-15\epsilon}.
\]
An empty group uses the delta mass at 1, in the singleton integer dyadic bin \((1/2,1]\); Prop. 5.2 requires 1-bounded sequences and the displayed upper bounds, not growing support of each modulus factor. This is also how its author dyadically decomposes sequences supported on \(1\le q_i\le Q_i\) in the proof of Prop. 3.1, (5.20).

### 3. From the convolution input back to primes

For clarity, apply §3 of Lichtman to the **source**, not as a black box for our modulus weight. Work on each interval inside \([x,2x]\). On primes here the restriction to \(P^-(n)>x^{1/(\log\log x)^3}\) is automatic. Expand rough \(\Lambda(n)\) by the three-fold Heath–Brown identity of Lemma 3.3 and dyadically group its up to six source coordinates, retaining their individual roughness. If one length lies in the Type II range above, use it for \(Y\): its coefficient is rough 1, rough \(\mu\), or rough log, the same Siegel–Walfisz source used in §3. The remaining convolution is divisor bounded. For the extension from the bounded unrestricted-rectangle statement of Prop. 5.2 to the interval cut \(mn\in I\) and divisor-bounded coefficients, use exactly Lemmas 4.1–4.3 as in the proof of Prop. 3.1, between the two equations (5.18) and (5.20): trim at a fixed log power, normalize and separate the interval first. The coefficient per modulus for a frozen grouping is bounded by 1, so these preliminary absolute-error bounds still apply. Endpoints at 1 of individual HB variables are just constants and are grouped with the other short variables. The sequence chosen as \(Y\) is never of length one.

If no length lies in this range, the Möbius variables \(\ll x^{1/3}\) all have length \(<x^{2\delta}\), and at most two of the other variables exceed \(x^{1/3+\epsilon}\). If only one does, its length is \(\gg x^{1-10\delta}\), so Lemma 3.4 applies exactly as in §3 (partial summation for log). If two do, the remaining product \(M\ll x^{8\delta}\), and all moduli \(ed\le x^{.55}<(x/M)^{2/3-3\epsilon}\), so the residue-uniform, absolute-modulus Prop. 3.2 applies. There cannot be zero long variables. In each use the actual residue \(N\) satisfies \(0<N<x^{1+\epsilon}\) eventually. For interior boxes, log-power many HB decompositions, bins and dyadic groups are harmless: first fix \(\eta,J\), then require the arbitrary savings exponent large enough in the analytical inputs. This order is consistent: \(J\) is chosen only from the **target** exponent, not from the larger savings subsequently requested.

Prime powers in rough \(\Lambda\) can be dropped: for \(p^j\ne N,\ j\ge2\) the total number of contributing divisors is \(\tau(|N-p^j|)=N^{o(1)}\); for equality the generic bound is \(O(N^{h+\nu+o(1)})\). The associated averaged terms use \(\sum_{ed}1/\phi(ed)\ll L^{O(1)}\). In the main comparison \(1_{(p,ed)=1}\) against 1 costs at most \(O(L^{O(1)})\) after summing \(1/\phi(ed)\) times the number of primes dividing \(ed\). Partial summation of the von Mangoldt estimates gives (A).
