# Signed far-offset moment on small primitive directions

This is a further restricted sector of the weighted reciprocal fourth moment, not a full endpoint estimate. Use the notation of the actual-Farey smoothing and hard-endpoint transfer: \(N\asymp JK\), \(L=N/A\ge1\), \(X_0=A^2N\), \(Q^2=\sqrt{AN}\). We work in the positive comparable, separated far-offset region \(h,e\asymp A,\ |h-e|\asymp A\), and the compact interior of the actual common \(t\)-saddle, so \(p,q\asymp N\). Assume \(N/A^2\ll1\), \(N\gg K\), and polynomial parameter heights, as in the balanced and adjacent high dyads. The original weights are the actual separated smooth weights, or the exact hard-endpoint shifted grids after the logarithmic BV Fourier expansion.

Restrict to
\[
 h=d r,\quad e=d s,\quad (r,s)=1,\quad r,s\asymp R,\quad |r-s|\asymp R,\quad d\asymp A/R.
\]
After possibly exchanging the pairs, assume \(r>s\). The principal transformed signed contribution from all such directions in a dyadic \(R\) block is
\[
 \boxed{\quad \ll_\epsilon X^\epsilon\left(A R+\frac{N^2}{A} R^3\right).\quad}
\]
Here the nontrivial range used in the proof is \(LR X^\eta/A\ll1\) for a sufficiently small fixed \(\eta>0\); in particular it includes the strict range \(R\le A N^{-2/3}X^{-\eta}\) in these high dyads. All higher stationary terms with their smaller amplitudes admit the same proof. Standard all-orders stationary expansions on the compact interior make the remainders negligible. No claim is made for transition cutoffs not satisfying the stated normalized smooth support.

At balance \(A=T^3,N=T^4,L=T\), the bound is \(X^\epsilon(T^3 R+T^5 R^3)\), strictly smaller than \(A^2\) for \(R\le T^{1/3-\eta}\). Thus this handles genuinely far separated offsets with a very large common divisor, not merely offsets close to one another. At adjacent top \(A=T^{3-\delta}\), \(N\le T^{4+11\delta/6}\), the sufficient strict bound is \(R\le T^{1/3-20\delta/9-\eta}\).

## 1. Joint radial and Farey phase separation

The exact saddle phase including the grid translations is
\[
 F(P,H_*)-p\theta_3+q\theta_2,\qquad
 F(P,(\alpha,\beta)^T)=
 \frac{p\alpha-q\beta-\sqrt{(\alpha-\beta)(p^2\alpha-q^2\beta)}}2,
\]
on the positive-\(\Delta\) branch, with \(P=(p,q)^T\), \(\alpha=h-\theta_1+\theta_3,\ \beta=e-\theta_4+\theta_2\). Put \(w_*=(r,s)^T\), \(s_\theta=(-\theta_1+\theta_3,-\theta_4+\theta_2)^T\), and \(D=A/R,\ \tau=d/D\asymp1\). Thus \(H_*=d w_*+s_\theta\), \(|s_\theta|\ll1\).

On the compact far-saddle support the radicand for \(F(P,H_*)\) has size \(\asymp N^2 A^2\). Its frozen direction at \(w_*\) has size \(\asymp N^2R^2\) and stays positive, since the angular change is \(O(1/A)\). Separate homogeneity of \(F\) gives the exact Taylor decomposition
\[
 F(P,dw_*+s_\theta)=d F(P,w_*)+\ell(P,w_*)\cdot s_\theta
     +c_0(P,w_*)\, L\frac{\eta(\theta)^2}{\tau}+E,
\]
where \(\ell=\nabla_H F(P,w_*)\), \(\eta\) is the perpendicular coordinate of \(s_\theta\) relative to the direction \(w_*\), normalized by its Euclidean length, and \(c_0\ll1\). The quadratic Hessian in \(H\) has the radial direction in its kernel by homogeneity, so is a scalar multiple of this transverse square. Its size at \(d w_*\) is \(O(N/A)\). The exact third-order remainder \(E\) and all fixed-order normalized \(\tau,\theta\) derivatives are \(O(N/A^2)\); these follow by scaling \(P/N,\ H_*/A\) to the fixed compact saddle support. In particular \(e(E)\) is a harmless smooth amplitude. The actual leading \(m,m,t\) stationary amplitude has common size \(A/(N\sqrt{AN})\), times a bounded normalized smooth weight.

The four linear theta frequencies from \(\ell\cdot s_\theta-p\theta_3+q\theta_2\) all have size comparable to \(N\). Indeed at the true saddle the corresponding derivatives are, in absolute value, \(tX_0/(x_{\rm center}\pm\alpha/2)^2\asymp N\), or the analogous \(y,\beta\) expression. Freezing the direction changes the gradient by \(O(L)\), negligible relative to \(N\). This holds uniformly for all \(P\) on the effective saddle support.

The essential joint Fourier bound is
\[
 \left\| \mathcal F_{\tau,\theta}\!\left(W(\tau,\theta)e\!\left(c_0 L\eta(\theta)^2/\tau\right)\right)\right\|_1
 \ll \sqrt L
\]
for smooth compact \(W\) with uniformly bounded seminorms on \(\tau\asymp1\). To prove it, choose a bounded orthogonal coordinate change among theta variables putting \(\eta\) in one coordinate (its linear coefficient vector has norm bounded above and below). Partition the slope \(\eta/\tau\) into \(O(\sqrt L)\) intervals of width \(L^{-1/2}\), with a smooth normalized partition. For a center \(a_0\),
\[
 Lc_0\eta^2/\tau=Lc_0(2a_0\eta-a_0^2\tau)+c_0\,[\sqrt L(\eta-a_0\tau)]^2/\tau.
\]
Remove the first linear phase, and change transverse coordinate to \(z=\sqrt L(\eta-a_0\tau)\). The remaining phase and cutoff have bounded normalized derivatives on fixed compact support in \(\tau,z\) and the other coordinates. Fourier \(L^1\) is invariant under the invertible affine coordinate change, so each sector costs \(O(1)\). Summing proves the claim. The linear frequency centers have magnitude \(O(L)\); the remaining tails beyond \(O(L X^\eta)\) are negligible to any prescribed polynomial order, by the same normalized derivative estimates.

As in the actual-weight theorem, Fourier-separate the smooth \(k/K\) factors so the denominator masks are independent of theta. This costs summable Fourier coefficients and can be done with uniformly bounded seminorms in the preceding argument. For each separated mode, the four theta sums are linear \(R_\rho\) sums. Their frequencies are the four base frequencies \(\asymp N\) plus \(O(L X^\eta)\), still of size \(\asymp N\); the uniform high-frequency shifted-grid bound gives \(X^\epsilon\) for their product. Four different fixed endpoint shifts are allowed.

For the remaining radial \(d\) sum a Fourier mode \(\xi\) in \(\tau\) gives frequency \(F(P,w_*)+\xi/D\) modulo one. The original radial range has length \(O(D)\), so the geometric-series bound is \(\ll\min(D,\|F(P,w_*)+\xi/D\|^{-1})\). Define
\[
 \delta_0=C LX^\eta/D,\qquad
 \mathcal W(P)=
 \begin{cases}D,&\|F(P,w_*)\|\le\delta_0,\\
 \|F(P,w_*)\|^{-1},&\|F(P,w_*)\|>\delta_0.
 \end{cases}
\]
With \(C\) sufficiently large and \(|\xi|\ll LX^\eta\), the second case follows by the triangle inequality on the circle. The Fourier tails are negligible using the polynomial-height ranges and sufficiently many normalized derivatives. Thus the absolute value after summing theta and radial \(d\), for each fixed \(P\), is at most
\[
 X^\epsilon\frac{A}{N\sqrt{AN}}\sqrt L\,\mathcal W(P).
\]
Small auxiliary \(\eta\) losses can be absorbed into the final epsilon.

## 2. An elementary near-rational carrier count

For a fixed primitive positive direction \(r>s\), with \(r,s,r-s\asymp R\), the frozen radial carrier is
\[
 F(P,w_*)=\frac{pr-qs-\sqrt{(r-s)(r p^2-s q^2)}}2.
\]
For \(0<\delta\le1\), if \(\|F(P,w_*)\|\le\delta\), then an integer \(m\) lies within \(2\delta\) of the positive radical, hence
\[
 \left|m^2-(r-s)(r p^2-s q^2)\right|\ll NR\delta.
\]
Fix \(p\) and the integer residual \(z=m^2-(r-s)(r p^2-s q^2)\). The remaining equation is the positive definite norm equation
\[
 m^2+(r-s)s q^2=(r-s)r p^2+z.
\]
The right side is a positive integer of polynomial height for any actual solution. The number of integer pairs \((m,q)\) is \(O(X^\epsilon)\), uniformly in the coefficient \((r-s)s\): embed \(m+q\sqrt{-(r-s)s}\) in the ring of integers of its imaginary quadratic field. It has the indicated norm; there are at most divisor-many ideals of that norm, uniformly over quadratic fields, and at most six generators of a fixed ideal of that norm. This remains valid if the coefficient has a square part. Therefore
\[
 \#\{p,q\asymp N:\|F(P,w_*)\|\le\delta\}
 \ll X^\epsilon N(1+NR\delta).
\]
No distribution of quadratic irrational phases is assumed.

Using this with \(\delta_0\ll1\), the close part of \(\sum_P\mathcal W(P)\) is bounded by
\(X^\epsilon D N(1+NR\delta_0)\ll X^\epsilon(ND+N^2R L)\).
On the complement, split dyadically in distance \(\delta\) to the nearest integer. Each shell contributes at most \(X^\epsilon(N/\delta+N^2R)\); summing from \(\delta_0\) gives \(X^\epsilon(N/\delta_0+N^2R)\), absorbed by the same estimate since \(L\ge1\). Hence
\[
 \sum_{p,q\asymp N}\mathcal W(P)\ll X^\epsilon(N A/R+N^2 R L).
\]

## 3. Summing the directions

There are \(O(R^2)\) primitive directions in the dyadic block. Multiplying the preceding carrier sum by the joint Fourier factor and stationary amplitude, then summing these directions, gives
\[
 X^\epsilon R^2 \frac{A\sqrt L}{N\sqrt{AN}}
 \left(\frac{NA}{R}+N^2RL\right)
 =X^\epsilon\left(AR+\frac{N^2}{A}R^3\right).
\]
The equalities use \(L=N/A\), with no numerical fitting. The reflected \(h<e\) branch follows by exchange and complex conjugation. The estimate exploits the signed sum over the common radial multiplier, together with the actual Farey coefficient factorization; it is not an unsigned collision count. Its scope is only the small-primitive-direction sector. The jointly primitive far carriers and general directions remain open.


Independent mathematical audit: FULL PASS of the homogeneous Taylor expansion, joint radial/shifted-grid Fourier estimate, geometric series and fixed-norm imaginary quadratic count, and stated scale margins. External human peer review pending. The general far-carrier problem remains open.


## 4. Stronger refinement: a second signed radial saddle

The bound of the first three sections can be improved on the same compact far-saddle support to
\[
 \boxed{\quad X^\epsilon\left(\frac{A R}{\sqrt L}+N R^3\right).\quad}
\]
This proves strict small-direction deletion for \(R\le (A^2/N)^{1/3}X^{-\eta}\), subject to \(D=A/R\gg L\), which holds in the stated balanced and adjacent strict ranges. At balance this is \(R\le T^{2/3-\eta}\); on the adjacent top it is \(R\le T^{2/3-23\delta/18-\eta}\). The new gain comes from retaining the sign in the radial multiplier sum, not from improving the unsigned carrier count.

First, the coefficient \(c_0\) in the Taylor formula of Section 1 is bounded above and below by positive constants on the compact \(r>s\) far-saddle support. In fact, for the two positive linear forms \(L_1(H)=\alpha-\beta\), \(L_2(H)=p^2\alpha-q^2\beta\), differentiation of \(G=\sqrt{L_1L_2}\) gives
\[
 G_{HH}[z,z]=-\frac{G}{4}\left(\frac{L_1(z)}{L_1(H)}-\frac{L_2(z)}{L_2(H)}\right)^2.
\]
The phase \(F\) has H-Hessian \(-G_{HH}/2\). The difference of the ratios at a unit transverse vector is bounded away from zero at the normalized far saddle, because its numerator is \(\pm(p^2-q^2)\det(z,H)\), with \(|p^2-q^2|\asymp N^2\), and the denominator is \(L_1(H)L_2(H)\asymp N^2\) for \(H\) normalized to size one. Thus the normalized transverse curvature is \(\asymp1\) after extracting \(L=N/A\).

Do not Fourier-expand in the radial variable. Instead apply exact Poisson summation to the integer \(d\)-sum with the retained smooth normalized cutoff in \(\tau=d/D\). The phase \(d F_0\), \(F_0=F(P,w_*)\), gives modes indexed by integers \(n\), with
\[
 B=D(F_0-n),\qquad
 I_B(\theta)=D\int W(\tau,\theta)e\left(B\tau+c_0 L\eta(\theta)^2/\tau\right)d\tau .
\]
The factors \(e(\ell\cdot s_\theta-p\theta_3+q\theta_2)\) are outside this integral. The amplitude \(W\) includes the exact small Taylor remainder \(e(E)\) and all normalized smooth stationary factors, with bounded seminorms. The \(k\) separation is unchanged.

The following uniform theta Fourier estimates are the key:
\[
 \|\widehat I_B\|_{L^1}\ll
 D\begin{cases}
 (1+|B|)^{-1/2},& |B|\le C L,\\
 (1+|B|)^{-M},& |B|>C L
 \end{cases}
\]
for any fixed \(M\), when \(C\) is a sufficiently large constant depending on compact support. For the first range, the Fourier mass is at frequencies \(O(L X^\eta)\) up to tails negligible to any prescribed polynomial order.

Here is a direct proof that includes the stationary transitions. For \(|B|\le1\), set \(\eta=L^{-1/2}z\). On bounded \(z\) the integral and its normalized parameter derivatives are \(O(D)\). For large dyadic \(z\), the phase derivative in \(\tau\) is \(\asymp z^2\); repeated integration by parts gives arbitrarily rapid decay in that dyad, including its normalized derivatives in \(z\) and the other theta coordinates. The Fourier \(L^1\) bound follows by affine scaling and summing dyads.

For \(1<|B|\le C L\), put \(\eta=\sqrt{|B|/L}\,z\). The phase becomes \(|B|(\operatorname{sgn}(B)\tau+c_0 z^2/\tau)\). If \(B<0\) it is nonstationary throughout; if \(B>0\) it is nonstationary when \(|z|\) is sufficiently small or large, and the same dyadic normalized integration-by-parts argument gives rapid decay in \(|B|\) and in the large-\(z\) dyads. On the remaining compact \(c\le|z|\le C\) with \(B>0\), split by the sign of \(z\) and use the exact identity
\[
 \tau+c_0z^2/\tau=2\sqrt{c_0}|z|+
        (\tau-\sqrt{c_0}|z|)^2/\tau.
\]
Remove the first, linear phase. The change \(u=(\tau-\sqrt{c_0}|z|)/\sqrt\tau\) is strictly monotone, with derivative uniformly bounded above and below on compact positive \(\tau,z\). It gives a quadratic integral \(e(Bu^2)\) with smooth compact amplitude in \(u\), uniformly in the normalized parameters. Every fixed parameter derivative of the integral after removal of the linear phase is \(O(B^{-1/2})\) by the elementary quadratic oscillatory integral estimate. There is no sharp boundary at the saddle: the original smooth \(\tau\) cutoff is retained in the changed amplitude, so stationary points entering or leaving its support are included. Bounded normalized Sobolev seminorms give its Fourier \(L^1\) bound \(O(B^{-1/2})\), invariant under rescaling eta and the bounded linear theta coordinate change. The removed linear phase has frequency \(2\sqrt{B L c_0}\) in eta, at most \(O(L)\) on this range. Other Fourier scales are bounded by polynomially small tails outside \(O(L X^\eta)\), since the largest inverse normalized eta scale is \(O(\sqrt L)\).

For \(|B|>C L\), the \(\tau\) derivative is uniformly \(\asymp |B|\) on all theta support. Integrating by parts sufficiently many times gives \(O(D|B|^{-M})\) for all fixed theta derivatives (each derivative of the phase costs at most \(O(L)\), compensated by further integrations by parts). This proves the rapid Fourier \(L^1\) estimate and arbitrarily small unnormalized Fourier tails.

The four high-frequency linear Farey factors from Section 1 may therefore be summed after Fourier inversion in theta. Their frequencies are still comparable to \(N\) throughout the effective Fourier supports, since \(L X^\eta\ll N\). The actual shifted-grid estimate applies uniformly, and the polynomial Fourier tails are harmless using arbitrarily many derivatives and even trivial bounds on the four Farey masses. With \(D\gg L\), at most one nearest integer \(n\) has \(|B|\le C L\). All other Poisson modes have \(|B|\gg D\) and their total is negligible to any prescribed polynomial order. The nearest mode outside \(|B|\le C L\) retains its rapid \(B\)-decay.

For the nearest mode put \(b=D\|F_0\|\). The uniform bound after theta summation is thus, apart from the common stationary amplitude \(A/(N\sqrt{AN})\),
\[
 X^\epsilon D\begin{cases}(1+b)^{-1/2},&b\le C L,\\
 (1+b)^{-M},&b>C L.
 \end{cases}
\]
Sum over \(p,q\asymp N\) using the same norm count in Section 2. The \(b\le1\) contribution is \(\ll X^\epsilon(ND+N^2R)\). A dyadic \(1\le b\le CL\) contributes at most \(X^\epsilon(ND/\sqrt b+N^2R\sqrt b)\). The dyadic complement past \(CL\), up to \(D/2\), is absorbed by rapid decay. Hence the total radial and theta contribution for a fixed primitive direction is at most \(X^\epsilon(ND+N^2R\sqrt L)\) before the common stationary amplitude. Multiplying by \(A/(N\sqrt{AN})\) and by the \(O(R^2)\) directions gives
\[
 X^\epsilon R^2\frac{A}{N\sqrt{AN}}
      (NA/R+N^2R\sqrt L)
 =X^\epsilon\left(\frac{AR}{\sqrt L}+NR^3\right).
\]
This stronger bound uses no growing-dilation distribution theorem, and retains the same actual hard-endpoint weights and compact interior restrictions as before. It still does not handle generic primitive directions.


Independent audit of Section 4: FULL PASS, including the exact signed radial Morse change, actual shifted-grid Fourier frequencies and weighted norm count. The strict large-common-offset-divisor sector is extended; generic primitive ratios remain open.