# C23. A true short-ramp drop at finite rough rank; exact cofactor sign and a quartic trichotomy

**Status.** Unconditional consequences of [F18](../F-independent-audit/F18-pointwise-richert-buchstab-ranks-three-to-five.md) (input at a10595695a400cff314545310c980f7fe5f9b20c) and, for the balancing statement only, [B42](../42-short-ramp-quadratic/B42/B42-unconditional-true-short-ramp-covariance-zh.md). These are fixed-target arithmetic statements and finite identities. They do not give a genuine odd lower bound by themselves. In particular the times in the sign projector are short but its *conditioning marks* are not below the BV level.

Let \(L=\log N,\ S=\mathfrak S(N),\ \gamma=.037,\ \eta=\gamma/256\). For squarefree \(P=N-p\) define \(F_t(P)=\sum_{d\mid P}\mu(d)(t-\log d)_+\), zero when \(t\le0\). Trim to \(N/L^4\le p,P\le N-N/L^4\). By F18, for each sufficiently large even N there are at least \(NS/(2000L^2)\) distinct such primes p with P unit, \(P^->N^\gamma,\ 3\le\Omega(P)\le5\), and distinct prime factors \(r,q\) satisfying
\[
 N^{.270}<r\le N^{.272},\qquad rq>N^{.530},\qquad h=P/(rq)>1 .
\]
Indeed the deletion costs at most \(2N/L^4+2=o(NS/L^2)\), while F18 first gave \(NS/(1000L^2)\) before this trim. Call these primes the certificate set \(\mathcal E\), assigning one eligible pair per prime (e.g. lexicographic) whenever its location is needed.

## 1. An actual negative unmarked increment localized to ranks 3–5

At each \(p\in\mathcal E\), \(F_{\gamma L}(P)=\gamma L,\ F_{\eta L}(P)=\eta L\), and
\[
 F_{(\log P)/2}(P)\le0 .
\]
For ranks three and five this follows from complement symmetry: the alternating difference of an affine function vanishes for rank \(\ge2\), and replacing a subset by its complement multiplies the midpoint ramp by \((-1)^{\Omega(P)}\). For rank four the explicit identity in §3 gives the inequality. Since \(F_t\) is \(2^{\Omega(P)}\)-Lipschitz, \(\log P=L+O(\log L)\), and \(32\cdot2\eta=\gamma/4\), we obtain for large N that
\[
    F_{(.5-2\eta)L}(P)-F_{\gamma L}(P)\le-\gamma L/2 .
\]
The raw short-increment product
\[
   H(P)=F_{\eta L}(P)\{F_{(.5-2\eta)L}(P)-F_{\gamma L}(P)\}
\]
therefore obeys the genuine, **unmarked** fixed-target estimate
\[
 \sum_{p\in\mathcal E}(\log p)\,H(P)\ \le\
           -(\eta\gamma/8000)NSL . \tag{1}
\]
Although \(\mathcal E\) was certified using marks, the displayed observable H of P itself does not need those marks. This is a nonvanishing negative contribution from **finite, polynomially rough, low ranks** in every N, without a parity assumption. Compare C10, where a low-rank Chen positive term forced some negative contribution among unspecified higher ranks.

In contrast the full squarefree unit prime sample on the same central interval satisfies \(\sum_p(\log p)H(N-p)=o(NSL)\). Apply B42 to each pair: both smaller thresholds in the \(\min\) kernel are \(\eta L\), and the largest sum of thresholds is \((.5-\eta)L<.5L\). Removing proper first prime powers costs \(N^{1/2+o(1)}\), since \(|F_t(P)|\le L\tau(P)\) at all these times. Thus the complementary sample has positive-part mass \(\gg NSL\) for exactly this observable. This is not a sign assertion about \(\mu(P)\).

## 2. Exact three-rank projectors using short unmarked ramps at marked-dependent times

Write \(A=\log r,\ B=\log q,\ T=\log h\). We have \(A>.270L,\ B>.258L,\ \gamma L<T<.470L\) and \(T<\min(2A,2B,A+B)\). For every \(0\le t\le T\) put
\[
  K(t)=F_t(P)+F_{t-A}(P)+F_{t-B}(P).
\]
Then **\(K(t)=F_t(h)\) exactly.** Separate subsets containing r and q to write \(F_t(P)=(1-\mathcal T_A)(1-\mathcal T_B)F_t(h)\) where \(\mathcal T_a f(t)=f(t-a)\). Expanding the three terms in K cancels all first translates; double or mixed translates vanish since their arguments are nonpositive. No analytic truncation or equidistribution is involved.

For \(0<e\le\gamma L\), every proper divisor of h has log \(\le T-\gamma L\), whereas the top divisor does not contribute throughout \([T-e,T]\). The slope increment on that interval is
\[
 (K(T)-K(T-e))/e=\sum_{d\mid h,d<h}\mu(d)=-\mu(h)=-\mu(P). \tag{2}
\]
This includes prime h. Furthermore \(K(T)=\Lambda(h)\) by the elementary divisor identity \(\mu*\log=\Lambda\), since h is squarefree \(>1\). Consequently the following are **exact indicators on the certified set**, using only times \(<.470 L\):
\[
 \begin{aligned}
  1_{\Omega(P)=3}&=K(T)/T,\\
  1_{\Omega(P)=4}&=\tfrac12\big[1-(K(T)-K(T-e))/e\big],\\
  1_{\Omega(P)=5}&=1-1_{\Omega(P)=3}-1_{\Omega(P)=4}.
 \end{aligned} \tag{3}
\]
There is also a nonnegative unevenly weighted quartic test:
\[
  2F_{T/2}(P)-K(T)=
   \begin{cases}2\log P^-(h),&\Omega(P)=4,\\0,&\Omega(P)=3\ \text{or }5.\end{cases} \tag{4}
\]
Indeed \(T/2<.235L<\min(A,B)\), so the first ramp equals \(F_{T/2}(h)\). At ranks \(1,2,3\) of h this is respectively \(T/2,\log P^-(h),0\). The nonzero value has margin at least \(2\gamma L\).

For example, let \(W=\sum_{\mathcal E}\log p\), \(D=\sum_{\mathcal E}(\log p)(K(T)-K(T-e))/e\) for fixed \(e=\eta L\). The true odd weight on this sample is **exactly** \((W+D)/2\). A one-sided mean estimate \(D\ge-(1-\delta)W\) for any fixed \(\delta>0\) would force real odd polynomially rough mass at ranks 3 or 5. Neither (1) nor the zero full B42 mixed covariance implies that inequality: D uses a two-factor marked event of total exponent \(>.530\), h-dependent time positions, and the F18 sector selection. It would be incorrect to insert (2) into an unmarked moment at fixed thresholds.

## 3. Precise remaining alternative if genuine odd mass does not occur

For ordered log coordinates \(a\le b\le c\le d\) of a squarefree quartic P and \(t=(a+b+c+d)/2\),
\[
       F_t(P)=-2\min\big(a,(t-d)_+\big). \tag{5}
\]
If \(d\ge t\), subsets containing d do not activate; the other three sum to at most t and their affine differences cancel. If \(d<t\), all singles and no triples activate. In the three pairs of complementary doubletons the pairs \(a+b,a+c\) are \(\le t\), and \(a+d,b+c\) are complementary. This gives \(F_t=d-a-t+|t-a-d|=-2\min(a,t-d)\), as claimed. The formula remains valid on the boundaries.

Fix \(0<\delta<.02\). On every large even N, at least one of the following holds, with absolute constants in the positive-fraction and count claims:

* \(\gg NS/L^2\) genuine primes from \(\mathcal E\) have rough, odd complement of rank 3 or 5.
* \(\gg NS/L^2\) distinct genuine primes from \(\mathcal E\) have quartic complement and \(-F_{(\log P)/2}(P)\ge\delta L\). In particular these give an explicitly favorable true quartic weighted mass \(\gg\delta NS\).
* \(\gg NS/L^2\) primes from \(\mathcal E\) have \(P=rqvw\) squarefree with **one specified near-half-or-larger prime factor** \(q>N^{.5-\delta}\), \(N^{.270}<r\le N^{.272}\), and \(v,w>N^{.037},\ vw<N^{.230+\delta}\).

In fact partition the certificate set into odd, rank four with selected \(q\le N^{.5-\delta}\), and rank four with larger selected q. In the middle class \(\log r\le.272L\) and each residual factor has log \(<.470L\); hence \(d\le(.5-\delta)L\). Because \(t\ge L/2-2\log L\) and each factor exceeds \(N^\gamma\), (5) gives the claimed \(\delta L\) margin for sufficiently large N. In the last class the displayed bound on the product \(vw\) follows by division. Pigeonhole is used only among actual distinct primes. This trichotomy does **not** say which of its alternatives holds, or exclude the last one.

**Verification.** The accompanying Std-only Lean 4 file formalizes the exact ordered integer-grid kernel (5), the two-shift inversion, and single-term terminal endpoint slopes. It does not purport to formalize F18, B42, real logarithms or their analytic estimates. A separate finite grid checker exercises rank indicators (2)–(4) and negative increments on small seeded configurations; the arithmetic proof is the argument above plus the stated inputs.
