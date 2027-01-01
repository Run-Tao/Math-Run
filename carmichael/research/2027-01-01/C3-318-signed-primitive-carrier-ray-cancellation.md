# C3-318: Signed cancellation on a unique primitive carrier ray at high \(R/B\)

January 1, 2027. An exact arithmetic ray-compression plus smooth signed cancellation, not an absolute cardinality count. This result treats a restricted sector of the smooth original \(r\)-Poisson carrier representation, which is endpoint-equivalent to the smooth triple transform established in the homogeneous carrier note. No bound for the remaining small primitive-multiple sector or for arbitrary nonsmooth masks is claimed.

## 1. Setup

Use adjacent scales
\[
 X=T^{21},\quad A=T^{3-\delta},\quad B=T^3,\quad
 \rho=A/B,\quad K=T^{1+4\delta/3},\quad
 M=AK,\quad H=AK\rho=BK\rho^2,\quad L=B\rho^{-1/3},
\]
with \(0\le\delta\le .1\), \(B\ll R\lesssim L\), \(a\asymp A\), and positive integer \(b,c\asymp B\). Fixed box constants can be absorbed. Here \(H\) denotes the original \(h\)-scale, not the \(H\) of the joint-\((r,k)\) transform. Fix \(a,b,c\) and put
\[
 s=b+c,\quad E=bc+as,\quad q=a^2s,\quad
 t=hE-(1+a^2k)s.
\]
Let \(\kappa_r,\kappa_k\) be arbitrary uniformly smooth functions, supported in fixed compact positive intervals, with uniform bounds on all fixed-order derivatives. The original smooth dyad after Poisson summation in \(r\) is
\[
 \mathcal C_{a,b,c}
 =\frac1L\sum_{k,h\in\mathbb Z}\kappa_k(k/K)
 \int_{\mathbb R_+}\kappa_r(r/R)e\!\left(r\,\frac{a-t}{E}\right)dr .
 \tag{1}
\]
The \(h\)-sum is absolutely convergent by rapid Fourier decay; positive \(k\asymp K\) only appear. An external bounded smooth weight in \(a,b,c\) does not affect the pointwise estimates. This is precisely the direct Poisson representation in §5 of the homogeneous triple-transform note. The important additional assumption here is a smooth \(k\)-weight, chosen when forming the initial smooth positive Fejér upper weight; the argument does not apply unchanged to a sharp or arithmetically masked subset of \(k\) on a given ray.

Write \(C_0=R/B\) and assume \(C_0\ge X^\eta\) for a fixed \(\eta>0\). Let \(0<\zeta<\eta/4\) be fixed, and \(Z=X^\zeta\). Call a pair \((h,k)\) *near* in the fixed cell if \(\kappa_k(k/K)\ne0\) and
\[
 |t-a|\le Z E/R.
 \tag{2}
\]
Outside this window the normalized \(r\)-Fourier argument has magnitude \(>Z\). For each \(k\) the arguments are a translated progression of gap \(R\) as \(h\) varies. Thus the contribution of all nonnear pairs is \(O_J(K(R/L)Z^{1-J})\) for any fixed \(J>1\); this is arbitrarily small by choosing \(J\) depending on \(\eta\) and the desired power. This estimate is pointwise in \(a,b,c\) and remains true on discarding any subset of the nonnear terms. For example partition the possible absolute arguments into unit intervals; each contains at most \(O(1)\) terms since \(R\gg1\), and sum their \(O_J((1+|\cdot|)^{-J})\) decay.

## 2. All near pairs lie on one primitive ray

If there is a near pair, then \(|t-a|\le Z E/R\ll B Z/C_0=o(B)\), so \(s+t=s+a+o(B)\asymp B>0\). The near equation is
\[
 h E-q k=s+t.
\]
It gives \(h>0\), \(h\asymp H\) on the support of \(k\). For two near pairs, elimination of \(E\) yields the exact identity
\[
 q(h k'-h'k)=h'(s+t)-h(s+t').
\]
The magnitude of the right side is \(O(HB)\), whereas \(HB/q\asymp K/B=o(1)\) on the named scales. For sufficiently large \(X\), the integer determinant must therefore be zero. All near pairs are positive integral multiples
\[
 (h,k)=d(h_0,k_0),\qquad d\in\mathbb N,\quad (h_0,k_0)=1
\]
of the same primitive positive pair. Define
\[
 D_0=K/k_0,\qquad \ell=h_0 E-q k_0.
\]
Then \(d\asymp D_0\) whenever \(k\) belongs to the weight support, and on the near ray \(d\ell=s+t=s+a+o(B)\). In particular
\[
 \ell>0,\qquad \ell\asymp B/D_0,\qquad
 t=d\ell-s .
 \tag{3}
\]
The dyadic multiplier \(D_0\) is determined by the primitive ray, not by a chosen near pair.

## 3. Large-multiple rays give genuine signed cancellation

There is a sufficiently large fixed constant \(C_*\), depending only on support and box constants, such that for every fixed cell with a near ray and
\[
 D_0\ge C_* C_0 ,
 \tag{4}
\]
one has, for every fixed \(J>1\),
\[
 \mathcal C_{a,b,c}
 =O_J\!\left(\frac R L D_0(1+C_0)^{-J}
             +K\frac R L Z^{1-J}\right).
 \tag{5}
\]
In particular for each fixed \(\eta\) in the high range \(R/B\ge X^\eta\), summing all cells satisfying (4) gives an arbitrarily small power of \(X\), and hence an endpoint-compatible signed contribution. Cells containing no near pair contribute only the second term by §1.

Proof. All near pairs lie on the unique ray. We may replace the full sum in (1) by the sum over all positive \(d\) along that ray, including nonnear points of that ray: all discarded terms are among the nonnear pairs, so the discarded contribution is bounded by the stated tail. Using (3), the remaining sum is exactly
\[
 \frac1L\int \kappa_r(r/R)e\!\left(r\,\frac{s+a}{E}\right)
 \sum_{d\in\mathbb Z}\kappa_k(d/D_0)e(-\theta(r)d)\,dr,\qquad
 \theta(r)=r\ell/E .
\]
The extension to all integer \(d\) adds no nonpositive terms since \(\kappa_k\) has positive support. On the \(r\)-support, \(\theta(r)\asymp C_0/D_0\), and (4) ensures \(0<\theta(r)\le1/4\). Poisson summation, or Fourier inversion on the integer progression, gives
\[
 \sum_{d\in\mathbb Z}\kappa_k(d/D_0)e(-\theta d)
 =D_0\sum_{\nu\in\mathbb Z}\widehat\kappa_k(D_0(\nu+\theta)).
\]
In this expression the \(\nu=0\) argument has magnitude \(\asymp C_0\) while all \(\nu\ne0\) arguments have magnitude \(\gg D_0|\nu|\). Uniform Fourier decay bounds the sum by \(O_J(D_0(1+C_0)^{-J})\); changing \(J\) by a fixed amount is harmless since the weights are smooth to all fixed orders. Integration over the \(r\)-support proves (5).

As \(D_0\le K\), the number of cells is \(O(AB^2)\), and \(R/L\lesssim1\), the aggregate is
\[
 O_J\!\left(AK B^2 ((1+C_0)^{-J}+Z^{1-J})\right).
\]
Under \(C_0\ge X^\eta\) and \(Z=X^\zeta\), choose a sufficiently large fixed \(J\) (depending on \(\eta,\zeta\), but independent of \(X\)); this is negligible compared to \(M B\rho^{1/3}=AK B^2/L\). The selection of cells by their unique near ray poses no smoothness problem, since (5) is a pointwise estimate of the full smooth \(k,h\) carrier mean in each selected cell. The cancellation does, however, use *all* \(k\)-multiples in the smooth ray weight: one cannot first take absolute values of individual near terms or impose arbitrary discontinuous masks on the multiplier \(d\).

## 4. Scope and the surviving isolated rays

This shows a signed arithmetic cancellation, even though the number of near \(d\)'s on a large-multiple ray itself may be substantial. Their carrier values form the exact progression \(d\ell-s\); the smooth multiplier sum has no Poisson frequency near \(r\ell/E\) when \(D_0\gg R/B\), and its continuous zero mode is also rapidly oscillatory at scale \(R/B\). No distribution assumption about the products or their divisors is used.

For the remaining rays with \(D_0<C_*C_0\), the near interval with the enlarged cutoff (2) contains
\[
 O(1+ZD_0/C_0)=O(1+Z)
\]
integer multiples per cell by (3). For a fixed constant natural carrier window \(|t-a|\ll E/R\) this is \(O(1)\). Such isolated near multiples can have coherent weight; the signed cancellation in §3 does not bound their number across different cells. In particular it proves no uniform saving as \(R/B\) becomes bounded or subpower, and it is not a finite-scale estimate for the full all-distinct squareclass chirp. The core global obstruction remains to bound, or find a separate signed cancellation among, these small-multiple near rays in the actual smooth factor sample.

No global C3 exponent change is claimed.


Independent mathematical cross-check: two independent reviewers and the coordinating reviewer verified the integer determinant, nonnear-tail control, exact ray restoration, multiplier Poisson expansion, large-multiple condition, and restricted high-frequency scope. This is genuine signed cancellation on the stated whole-cell sector, not a full global bound.

## 5. Coherence of isolated exact rays (limitation of pointwise cancellation)

Suppose in the same power-high setting a cell contains an original exact carrier \(t=a\) at multiplier \(d_*\), with \(\kappa_k(d_*/D_0)\ge c_1>0\), and assume \(\kappa_r\) is nonnegative with integral at least \(c_2>0\). The smooth mean of that cell is, up to the negligible nonnear tail in §1, exactly
\[
 \frac{R}{L}
 \sum_{d\in\mathbb Z}\kappa_k(d/D_0)
       \widehat\kappa_r\!\left(\frac{R\ell}{E}(d-d_*)\right).
\]
Indeed \(d_*\ell=s+a\) and the full ray carrier is \(a-t=(d_*-d)\ell\). Set \(\Theta=R\ell/E\asymp C_0/D_0\). If \(D_0\le c_* C_0\) for a sufficiently small fixed \(c_*>0\), then \(\Theta\) is larger than any chosen fixed constant (by choosing \(c_*\) smaller). The \(d_*\)-summand has real part at least \(c_1c_2\), while all \(d\ne d_*\) summands together have magnitude \(O_J(\Theta^{-J})\), by bounding the weight and summing powers of \(1+\Theta|d-d_*|\). Thus for such cells, after taking \(c_*\) sufficiently small relative to the uniform weight bounds, the real part of the smooth carrier mean is \(\gg R/L\) for large \(X\).

This is a conditional pointwise diagnostic, not an assertion that prime exact solutions occur in this power-high sector. It identifies the opposite behavior to the cancellation on large rays: an isolated exact small multiplier can make its entire cell coherent. Therefore the same-cell signed progression argument cannot establish pointwise cancellation on every remaining cell. Counting actual incidences or proving cancellation between different cells is still necessary. No arbitrary discontinuous mask on the ray is used, and this observation gives no lower bound for the full signed global mean because other cells can have other signs.


The isolated-cell diagnostic received independent mathematical cross-check and coordinating review. No occurrence claim at high adjacent scales or global lower bound follows.
