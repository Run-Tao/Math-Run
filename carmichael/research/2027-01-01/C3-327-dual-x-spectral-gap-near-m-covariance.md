# C3-327: Low x spectral gap and a direct three-dimensional rational-chirp chart

January 1, 2027. Smooth centered x-measure of C3-323. The spectral gap and near-dual-index covariance sector below are unconditional. The separated dual-index covariance and the full centered variance are not proved.

## 1. Scales and the low-frequency gap

Use \(A=T^{3-\delta},B=T^3,K=T^{1+4\delta/3}\), \(\rho=A/B\), \(J=K\rho^2\), \(H=BJ=A^2K/B\), \(P=RK\rho^2\) with \(B\ll R\ll L=B\rho^{-1/3}\). Let \(\mathcal L=AKH\), the number scale of x centers. Let \(\alpha(a/A,k/K,h/H)\) be a compactly supported smooth normalized weight, with the smooth cutoff to \(x=(1+a^2k)/h-a\asymp B>0\) inserted as in the centered-transfer note. All variables on the support are positive and comparable. Write
\[
 G_x(t)=\sum_{a,k,h}\alpha(a/A,k/K,h/H)e(tx),\qquad
 G_{0,x}(t)=\int \alpha(a/A,k/K,h/H)e(tx)\,da\,dk\,dh.
\]
The latter is exactly the continuous pushforward reference Fourier transform.

For a sufficiently small fixed \(c>0\) (depending only on enclosing box constants), for any prescribed fixed \(C_1\) we have
\[
 G_x(t)-G_{0,x}(t)=O_{C_1}(X^{-C_1})\qquad (|t|\leq cJ).       \tag{1}
\]
The constants depend polynomially on a finite smooth derivative norm of \(\alpha\).

Proof. It suffices to treat \(t\geq0\), conjugating the weight otherwise. Apply three-dimensional Poisson summation; the zero dual mode is \(G_{0,x}\). In unscaled variables the derivatives are
\[
 x_a=2ak/h-1=O(1/\rho),\quad x_k=a^2/h\asymp B/K,\quad
 x_h=-(1+a^2k)/h^2\asymp-1/J .
\]
All positive-order derivatives of \(x/B\) in the normalized variables are uniformly bounded on a fixed enlarged positive support. Choose small fixed \(c_1>0\). If \(0\leq t\leq c_1 K/B\), all three components of the unscaled gradient of \(tx\) have magnitude at most \(1/4\), using \(K/(B\rho)=o(1)\) and \(1/(B\rho^2)=o(1)\). For any nonzero dual triple \((m,\ell,n)\), put \(M_0=\max(A|m|,K|\ell|,H|n|)\geq\min(A,K,H)=K\). A normalized coordinate attaining this maximum has shifted phase derivative of magnitude \(\gg M_0\). Higher phase derivatives are \(O(tB)=O(K)=O(M_0)\). Repeated integration by parts in that coordinate bounds its integral by \(O_s(\mathcal L M_0^{-s})\). Summing over nonzero triples costs \(O_s(\mathcal L K^{3-s})\), which is arbitrarily power-small for large fixed \(s\).

On the remaining range \(c_1K/B\leq t\leq cJ\), take \(c\) sufficiently small that \(|t x_h|\leq1/4\). For each dual triple put \(M_1=\max(tB,A|m|,K|\ell|,H|n|)\). If a normalized dual index is larger than a sufficiently large fixed constant times \(tB\), use its separated coordinate. Otherwise \(M_1\asymp tB\); the normalized h derivative has magnitude \(\asymp tB\) for \(n=0\) and is \(\gg H|n|\) for \(n\ne0\), hence is separated in either case. Higher derivatives are \(O(tB)\leq O(M_1)\). Integration by parts again gives \(O_s(\mathcal L M_1^{-s})\) per mode. The number of triples with \(M_1\leq Y\) is \(O((1+Y)^3)\); dyadic summation starts at \(Y\asymp tB\gg K\) and yields \(O_s(\mathcal L K^{3-s})\). All integrations use the compact support, so there are no boundary terms. Since \(K/B\ll J\), the two ranges cover the asserted interval without any gap. This proves (1).

## 2. Exact high dual stationary chart

Fix a dyad \(t\asymp T_0\) with \(cJ\lesssim T_0\lesssim P\). The relevant nonzero dual indices for Poisson in \((a,k,h)\) are \((m,\ell,-n)\) with
\[
 m\asymp T_0/\rho,\qquad \ell\asymp T_0B/K,\qquad
 n\asymp T_0/J
\]
positive. In fact the phase-critical support has \(m/t\ge1+c_2\) for a fixed \(c_2>0\): its a derivative is \(t(2ak/h-1)=t(1+2x/a-2/(ah))\), and \(x\asymp B>0\).
Set \(\Gamma=Bt\) and \(\varepsilon_f=1/(BH)\). In the Poisson integral use variables
\[
 a=A u,\qquad k=K v,\qquad h=a^2(K/B) z=H u^2 z.
\]
The Jacobian is \(\mathcal L u^2\), the normalized compact support remains positive, and the exact phase is \(\Gamma F(u,v,z)\), where
\[
 F=\frac vz-\lambda v-\mu u+\nu u^2z+\frac{\varepsilon_f}{u^2 z},
 \qquad
 \lambda=\ell K/\Gamma,\quad
 \mu=(t+m)A/\Gamma,\quad
 \nu=n H/\Gamma .
 \tag{2}
\]
On occupied central modes \(\lambda,\mu,\nu\asymp1\). Outside suitable fixed enlarged central frequency ranges, the original normalized gradients are separated by \(c(\Gamma+A|m|+K|\ell|+H|n|)\) in at least one coordinate; the same integration-by-parts argument as in (1) sums these tails to a negligible power. The zero mode is already subtracted.

The critical equations are
\[
 z=\lambda^{-1},\qquad
 2\nu u z-\mu-\frac{2\varepsilon_f}{u^3z}=0,\qquad
 v=\nu u^2 z^2-\varepsilon_f/u^2 .
\]
The second equation is strictly increasing in u, so there is at most one positive critical point. On central stationary support \(u,v,z\) are in fixed compact positive ranges. Its Hessian determinant is
\[
 \det\nabla^2F
  =-z^{-4}(2\nu z+6\varepsilon_f/(u^4z))\asymp-1.
\]
Indeed \(F_{vv}=F_{uv}=0,\ F_{vz}=-1/z^2\); the v,z block has one positive and one negative eigenvalue, and the Schur complement in u is \(F_{uu}>0\). The signature is therefore \(+1\). Uniform stationary phase is valid, including if the point falls outside the original compact support where the weight extends smoothly by zero. The leading coefficient is \(\mathcal L\Gamma^{-3/2}\) times a bounded smooth normalized weight and \(e(1/8)\). Its error \(O(\mathcal L\Gamma^{-5/2})\) per central mode sums to \(O(\Gamma^{1/2})\), since there are \(O(\Gamma^3/\mathcal L)\) modes on a dyad \(t\asymp T_0\). This error is power-smaller than \(\sqrt{\mathcal L}\) uniformly on the named boxes, because \(\Gamma^{1/2}/\sqrt{\mathcal L}\ll K^{-1/2}\rho^{-2/3}\).

Put \(u_0=\mu\lambda/(2\nu)\), \(a_0=A u_0=\ell(t+m)/(2nt)\). The exact critical value in (2) differs from
\[
 -\frac{\mu^2\lambda}{4\nu}+\frac{\varepsilon_f\lambda}{u_0^2}
\]
by \(O(\varepsilon_f^2)\), uniformly, since the critical u differs from \(u_0\) by \(O(\varepsilon_f)\). Multiplication by \(\Gamma\) gives the explicit phase
\[
 -\frac{\ell}{n}\frac{(t+m)^2}{4t}+\frac{\ell}{a_0^2},
 \tag{3}
\]
with error \(O(\Gamma/(BH)^2)\). The discarded phase error costs \(O(\Gamma^{5/2}/(BH)^2)\) after summing the absolute main amplitudes. This too is power-smaller than \(\sqrt{\mathcal L}\): at the largest \(t/H\ll\rho^{-1/3}\) its ratio is \(O(K^{-1/2}\rho^{-4/3})\). The \(O(t/H)\) term \(\ell/a_0^2\) in (3) is retained exactly.

We thus have, on each high t dyad, the smooth signed expansion
\[
 G_x(t)-G_{0,x}(t)
  = e(1/8)\frac{\mathcal L}{(Bt)^{3/2}}
      \sum_{m,\ell,n} W_t(m,\ell,n)\,
           e\left(-\frac{\ell}{n}f_m(t)+\frac{\ell}{a_0^2}\right)
       +O(\sqrt{\mathcal L}X^{-\eta}),
 \quad f_m(t)=\frac{(t+m)^2}{4t}.                 \tag{4}
\]
Here \(\eta>0\) can be fixed uniformly on the named adjacent boxes. Smooth normalized derivative bounds for \(W_t\) follow from (2), the explicit critical equations, and the uniformly positive Hessian determinant in absolute value. Choose its enlarged support with \(m/t\ge1+c_2/2\) and \(m/t\asymp1/\rho\). In particular (4) retains the correct support rather than inserting the unfiltered quadratic resonance \(m/t\approx1\).

## 3. Localized product structure and near-m covariance

On the dyad \(t\asymp T_0\), set
\[
 \ell_0=T_0B/K,\quad n_0=T_0/J,\quad r_0=\ell_0/n_0=B\rho^2,\quad
 Q=1+T_0/H\ll\rho^{-1/3},\quad \eta_0=Q/r_0\ll1 .
\]
For fixed m, the sum of the \(\ell,n\) terms in (4) has the uniform bound
\[
 \left|\sum_{\ell,n}W_t(m,\ell,n)
   e\left(-\frac{\ell}{n} f_m(t)+\frac{\ell}{a_0^2}\right)\right|
 \ll_\epsilon X^\epsilon\,\ell_0
       (1+\eta_0^{-1}\|f_m(t)\|)^{-C}               \tag{5}
\]
for any fixed \(C>0\). Indeed, at fixed n the finite correction \(\ell/a_0^2\) and its normalized \(\ell\) derivatives have size \(O(T_0/H)\), so the corresponding amplitude has derivative norms \(O_C(Q^C)\) in \(\ell/\ell_0\). Combining trivial summation with smooth one-dimensional Poisson in the linear \(\ell\) phase bounds its sum by
\(O_s(\ell_0(1+(\ell_0/Q)\|f_m(t)/n\|)^{-s})\).
For each \(n\asymp n_0\), choose an integer j nearest \(f_m(t)/n\), which is \(\asymp K>0\). Then \(j n\) is a positive integer of polynomial height; it has divisor-many representations, and \((\ell_0/Q)/n\asymp\eta_0^{-1}\). Thus summing in n and enlarging to all integer products bounds the normalized sum by
\[
 X^\epsilon\sum_{M\in\mathbb Z}(1+\eta_0^{-1}|f_m(t)-M|)^{-s}
 \ll_\epsilon X^\epsilon(1+\eta_0^{-1}\|f_m(t)\|)^{-C},
\]
as \(\eta_0\ll1\). This proves (5). Only after the \(\ell\)-sum is the divisor bound used; treating it as originally positive would lose the localization.

On the occupied m support, \(|f_m'(t)|\asymp1/\rho^2\), because \(f_m'(t)=(1-m^2/t^2)/4\) and \(m/t\ge1+c_2/2\), \(m/t\asymp1/\rho\). For a fixed m or pair m,m', these support inequalities restrict t to an interval. It follows that the integral of the squared normalized localization in (5) over one dyad is \(O(T_0\eta_0)\) for a single m: an interval \(f_m(t)\) of length \(O(T_0/\rho^2)\) hits that many integer windows of width \(\eta_0\), and its inverse derivative is \(O(\rho^2)\).

For distinct m,m' put \(d=|m'-m|\ge1\). Their exact difference is, up to sign,
\[
 f_{m'}(t)-f_m(t)=\frac d2+\frac{d(m+m')}{4t},
\]
whose derivative has magnitude \(\asymp d/(T_0\rho)\), with fixed sign on this t dyad. If both \(f_m,f_{m'}\) are respectively within \(u,v\le1/2\) of integers, their difference is within \(u+v\) of an integer. That difference traverses \(O(1+d/\rho)=O(d/\rho)\) integer levels. Each corresponding t-preimage interval has length \(O((u+v)T_0\rho/d)\). Within any such interval of length Y, the measure where \(f_m\) is within u of an integer is \(O(uY+u\rho^2)\) by its derivative bounds and bounded number of endpoint levels. Therefore the simultaneous near-integer measure is
\[
 O\big(T_0u(u+v)+u\rho d\big).
\]
For \(u+v\ge1/2\) the same bound follows from the single f_m near count, with absolute constants. Dyadically expanding the two rapid-decay localization factors in (5) with \(u,v\) ranging from \(\eta_0\) to a fixed width, their product has integral
\[
 \ll T_0\eta_0^2+\eta_0\rho d
\]
for all distinct m,m' (choose the decay exponent sufficiently large).

Let \(G_m(t)\) denote the grouped m part of the main expansion (4), including its common amplitude. Summing these absolute integrated pair bounds over \(|m-m'|\le D_0\), plus m=m', gives
\[
 \begin{aligned}
 \sum_{|m-m'|\le D_0}\int_{t\asymp T_0}|G_m(t)\overline{G_{m'}(t)}|\,dt
 &\ll_\epsilon X^\epsilon
 \frac{\mathcal L^2}{(BT_0)^3}\ell_0^2\frac{T_0}{\rho}
 (T_0\eta_0+D_0T_0\eta_0^2+\eta_0\rho D_0^2).
 \end{aligned}
\]
For
\[
 D_0\ll\min(r_0/Q,\sqrt{T_0/\rho})
\]
the bracket is \(O(T_0\eta_0)\). Since \(\mathcal L=B^2K^2\rho^3\), direct substitution simplifies the bound to
\[
 \ll_\epsilon X^\epsilon\, T_0\mathcal L Q
       \ll_\epsilon X^\epsilon T_0\mathcal L\,\rho^{-1/3}.       \tag{6}
\]
This is the required variance scale per t dyad. In particular the leading m-diagonal and a growing near-m covariance band obey target bounds. The stationary errors in (4) have negligible centered squared mass and can be treated by Cauchy once the rest is bounded.

The argument retains the original smooth weights; in particular no arbitrary discontinuous filters of \(\ell,n\) were inserted before (5). This is an absolute bound only **after** the genuine signed \(\ell\)-sum. The full separated m,m' covariance is not controlled by (6): the positive overlap estimate over all pairs loses the necessary cancellation. No proof that the whole x variance is diagonal order, no counterexample to that variance, and no global endpoint conclusion is claimed.

Independent mathematical cross-check: independent energy and coordinating review verified the low-frequency gap, exact three-dimensional stationary phase and remainder, signed linear completion and near-m covariance. The separated covariance remains open.
