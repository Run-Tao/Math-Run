# C24. Fixed linear short-time tracers in the large-factor branch; the single-marker analytical budget is below one half

**Status.** Genuine deterministic geometry on the [C23](C23-low-rank-drop-and-marked-short-parity.md)/[F18](../F-independent-audit/F18-pointwise-richert-buchstab-ranks-three-to-five.md) arithmetic sample, with a separate unconditioned-by-the-second-marker pointwise BV identity. The estimates with and without the selected large q are **not interchangeable**. No claim that the odd class is nonempty at every target.

Use C23's notation \(\gamma=.037,\ P=N-p=rqh,\ N^{.270}<r\le N^{.272},\ q>N^{.258},\ P^->N^\gamma\), and write all exponent coordinates in units \(L=\log N\). Set \(A=\log_N r,\ Q=\log_N q,\ T=\log_N h\);
\[
 A_t(P)=F_{tL}(P)/L,\qquad B_t(P)=L^{-2}\sum_{d\mid P}\mu(d)(tL-\log d)_+^2
       =2\int_0^t A_v(P)\,dv .
\]
Every occurrence of a decimal constant below means the displayed exact rational. Focus first on the **large-q branch \(Q>.490\)**. Then \(T<.240\), and every proper divisor of h has exponent \(<.203\) because every omitted factor exceeds \(\gamma\).

## 1. A fixed single-marker-level statistic with a robust pointwise gap

For \(\tau=.225,\sigma=.205\), put
\[
 \boxed{\mathcal H(P)=B_\tau(P)-.90 A_\tau(P)+.45 A_\sigma(P).}
 \tag{1}
\]
The statistic looks only at P, not at \(r,q,\log h\), and its divisor weights are supported on \(d\le N^{.225}\). On the large-q branch:
* if \(\Omega(P)=4,\ \mathcal H(P)\ge 2\gamma^2=.002738\);
* if \(\Omega(P)=3\) or 5, \(\mathcal H(P)\le0\).

**Proof.** All thresholds in (1) are below A and Q, so replace P by h in each term. Put \(x=(T-\tau)_+\le.015,\ y=(T-\sigma)_+\). For squarefree h of rank at least two, all proper divisor terms are in their affine regime at both thresholds. The full first alternating difference of an affine polynomial vanishes, and the only possible truncated top term has coefficient \(\mu(h)\). Therefore \(A_\tau(h)=\mu(h)x,\ A_\sigma(h)=\mu(h)y\). The full alternating difference of a quadratic at rank \(\ge3\) vanishes; at rank two with exponents \(a,b\) it is \(2ab\). The top term correction is \(-\mu(h)x^2\). Hence
\[
 \mathcal H(P)=2ab\,1_{\Omega(h)=2}+\mu(h)\big(.45y-.90x-x^2\big), \tag{2}
\]
with the first summand interpreted as zero at all other ranks. The bracket is nonnegative: for \(x=0\) this is immediate; when \(x>0\), it equals \(.009-.45x-x^2\ge.002025\). In particular (2) has the sign of \(\mu(h)=\mu(P)\), or is zero, at **every** rank \(\Omega(h)\ge2\) with these roughness and size constraints; its strict lower margin is asserted on rank two of h. At rank one, \(A_t(h)=\min(t,T)\), \(B_\tau(h)\le2\tau A_\tau(h)=.45 A_\tau(h)\), and \(A_\sigma(h)\le A_\tau(h)\), giving \(\mathcal H(P)\le0\). This proves the assertions.

With \(G=\sum_{\mathcal E,\,Q>.490}\log p\) for a fixed choice of witnesses from F18, the plateau below .002738 is thus an explicit parity test on this **finite-rank subset**. For example an average \(\sum(\log p)\mathcal H(P)\le(.002738-\delta)G\) for some fixed \(\delta>0\) would imply that a positive fraction of G is genuinely odd: \(|\mathcal H|\) is bounded absolutely on ranks \(\le5\). A nontrivial lower bound for G itself is separately required to obtain positive mass from this branch. No such average or G lower bound is being supplied.

## 2. The same tracer has zero first main term with a genuine single r-mark at each N

On the full squarefree unit central first-prime sample, **without** the F18 rank, polynomial roughness, q, or h restrictions,
\[
 \sum_{p\in I,\ p\ {\rm prime}}\!\log p\;\mu^2(P)1_{(P,N)=1}
       \sum_{\substack{r\mid P\ {\rm prime}\\N^{.270}<r\le N^{.272}}}\mathcal H(P)
       =o\big(N\mathfrak S(N)/L\big).\tag{3}
\]
This is unconditional at each even target. Indeed, let \(M_N(w)\) denote the same marked sum with \(F_w(P)\) substituted for \(\mathcal H\), \(0\le w\le\tau L\). In each divisor expansion the marked r is larger than \(e^w\), so it is coprime to every nonzero divisor summation variable. The aggregated squarefree weighted BV calculation of [B42 §§2,3,5](../42-short-ramp-quadratic/B42/B42-unconditional-true-short-ramp-covariance-zh.md), with just one divisor variable instead of two, gives uniformly in w
\[
 M_N(w)=|I| A_0(N)\sum_{\substack{N^{.270}<r\le N^{.272}\\r\nmid N}}a(r)\,
    T^a_N(e^w)+O_J(N L^{-J})
\]
for any fixed J. Specifically, truncate \(\mu^2(P)=\sum_{j^2\mid P}\mu(j)\) at \(j\le L^{C_J}\) using B42's divisor-moment tail, use the moduli \([rd,j^2]\le N^{.497}L^{2C_J}\), and restore the absolutely controlled j Euler tail after BV. All coefficients/repetitions have the same fixed divisor-power majorants as in B42; proper first prime powers have negligible \(N^{1/2+o(1)}\) cost. The Euler factor is \(A_0a(r)a(d)\) since \((r,d)=1\). Thus the w-independent constant for \(w\ge(\log L)^4\) is \(|I|S\sum_r a(r)\) up to arbitrary log-savings. Here \(A_0 H_N^a(0)=S\), \(a(r)=(r-1)/(r^2-r-1)\), \(\sum_r a(r)\ll1\), and \(T_N^a(e^w)\ll\log L\) even for \(0\le w<(\log L)^4\), all as in B42. The latter end range contributes \(O(N(\log L)^5/L^2)\) to the normalized integral. Finally the coefficient of the common leading term in \(L^{-2}2\int_0^{\tau L}M_N(w)dw-.90 M_N(\tau L)/L+.45 M_N(\sigma L)/L\) is \(2\tau-.90+.45=0\), proving (3). In particular (3) is not computed by applying BV to \(rq\) or to lopsided quartics.

## 3. An independent longer-window check and a fixed global negative direction

Still for \(Q>.490\), another linear diagnostic is
\[
 J(P)=\int_{.250}^{.489} A_v(P)\,dv .
\]
All times exceed T, are below Q, and straddle A. At composite h the identity is therefore \(A_v(P)=-A_{v-A}(h)\). Write \(\Delta=(A+T-.489)_+\le.021<\gamma\). The full tent area \(\int_0^T A_w(h)dw\) is \(ab\) at rank two, and zero at rank three by full quadratic difference. On the missing terminal segment \(A_{T-u}(h)=\mu(h)u\) for \(0\le u\le\Delta\). This yields
\[
 J(P)=
 \begin{cases}
 \ge0,&\Omega(P)=3,\\
 -ab+\Delta^2/2\le-.0011485,&\Omega(P)=4,\\
 -\Delta^2/2\ge-.0002205,&\Omega(P)=5 .
 \end{cases}
\]
For prime h the first line follows directly from \(A_v(P)=T-A_{v-A}(h)\ge0\). Thus \(-.0007\) strictly separates the parity classes. Also \(A_{.250}(P)\) is T at rank three and zero at ranks four/five. This independent near-half diagnostic is not needed for (1)–(3).

For *all* quartic F18 witnesses, even outside the large-q branch, the fixed projection
\[
 K(P)=A_{.5-10^{-7}}(P)+.001A_{.29}(P)
\]
satisfies \(K(P)\le-10^{-5}\) on the trimmed sample at large N. If \(Q\le.490\), C23 (5) gives the true midpoint \(F_{(\log P)/2}(P)/L\le-.010\) and \(|A_{.29}|\le16(.29)\). If \(Q>.490\), the true midpoint is still nonpositive, and \(.29>A,T,\ .29<Q\), so \(\Omega(h)=2\) implies \(A_{.29}(P)=-(.29-A)\le-.018\). In either class, replacing the true midpoint by the displayed fixed time costs at most \(16\cdot10^{-7}+O(\log L/L)\). This removes the possibility that a lopsided quartic is invisible merely because its exact-center ramp equals zero.

The accompanying JS checks the two independent cutoff gaps and the global quartic estimate on integer-grid data. The Lean kernel checks only the stated finite-rank identities and basic signs over the integer grid, not the arithmetic distribution estimates. In particular the missing genuine signed estimate is still the one on the **jointly selected large-q sample**, not the already available cancellation (3).
