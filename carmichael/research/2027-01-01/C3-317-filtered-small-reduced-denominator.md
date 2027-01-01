# C3-317: Reduced rational denominators in the filtered carrier chart

January 1, 2027. A restricted unconditional estimate for the smooth filtered carrier representation of the reviewed centered short-product transform. This does not establish the rectangular signed discrepancy condition of the preceding note in its entirety, nor control the generic large-denominator sector.

## 1. Smooth rational homogeneous quadratic-root sum

Let \(u,v\asymp P\), where \(P\) has the adjacent high-frequency scale, and \(\gamma=d/q>0\) be a reduced rational number of size \(B\). All heights are polynomial in X. For any uniformly smooth compact positive rectangular weight \(V(u/P,v/P)\), we claim
\[
 \mathcal F(\gamma)=\sum_{u,v\in\mathbb Z}
 V(u/P,v/P)e(\gamma(\sqrt u+\sqrt v)^2)
 \ll_\epsilon X^\epsilon
   \frac{P^2}{\sqrt{\gamma P}}\left(1+\frac{q\gamma}{P}\right).       \tag{1}
\]
Only evaluate the square roots on the positive support. The estimate is uniform in all fixed-order derivatives of the weight. It is not claimed here for arbitrary discontinuous \(u,v\) masks.

Proof. Set \(T_0=\gamma P\). Apply Poisson summation to u,v with dual indices \(m,n\). In a Poisson integral use \(u=t^2 v,\ v=P\lambda\); the Jacobian is \(2P^2t\lambda\). The phase is exactly
\[
 P\lambda[(\gamma-m)t^2+2\gamma t+\gamma-n].
\]
The smooth normalized amplitude is \(2t\lambda V(t^2\lambda,\lambda)\), supported in a fixed compact positive quadrant. Central stationary modes satisfy \(m-\gamma\asymp\gamma\) and \(n-\gamma\asymp\gamma\): this follows from the original phase gradients \(\gamma(1+\sqrt{v/u})\), \(\gamma(1+\sqrt{u/v})\). The complement is negligible by repeated integration by parts in an original scaled coordinate with gradient bounded below by \(c(T_0+P|m|+P|n|)\); summing those errors gives \(O_C(T_0^{2-C})\). Fix suitable positive central ranges, slightly enlarged if needed.

For the central modes, complete the square:
\[
 (\gamma-m)t^2+2\gamma t+\gamma-n
 =-(m-\gamma)\Big(t-\frac{\gamma}{m-\gamma}\Big)^2
      -\frac{mn-\gamma(m+n)}{m-\gamma}.
\]
The first term has negative transverse Hessian of size \(T_0\) in the scaled \(t\) coordinate. As in the joint-r,k transform, apply the three-term quadratic Fresnel expansion in \(t\), uniformly in \(\lambda\): the coefficients are smooth compact functions of \(\lambda\) and the remainder in the scaled integral is \(O(T_0^{-7/2})\). For each coefficient, the radial integral is a rapidly decreasing Fourier transform at the argument
\[
 \xi=\frac{P(mn-\gamma(m+n))}{m-\gamma}.
\]
The leading factor in the unscaled integral is \(P^2 T_0^{-1/2}\), and its two higher terms have additional \(T_0^{-1},T_0^{-2}\) factors. Summing the uniform remainder over \(O(\gamma^2)\) central modes costs \(O(T_0^{-3/2})\).

For the reduced fraction \(\gamma=d/q\), set \(J=qmn-d(m+n)\in\mathbb Z\). The exact factorization
\[
 (qm-d)(qn-d)=d^2+qJ                                           \tag{2}
\]
has positive factors comparable to \(d\) on all central modes, hence a nonzero right side of polynomial height. For each fixed \(J\) the divisor bound gives \(O_\epsilon(X^\epsilon)\) pairs \(m,n\). The Fourier argument has magnitude comparable to \(P|J|/(q\gamma)\), so the absolute sum of any fixed-order rapidly decaying coefficient is
\[
 \ll_\epsilon X^\epsilon\sum_{J\in\mathbb Z}
       (1+P|J|/(q\gamma))^{-C}
 \ll_\epsilon X^\epsilon(1+q\gamma/P).
\]
This handles the central leading term and both smaller terms uniformly, proving (1). There is no assumption of uniformity of the divisor multiplicities.

## 2. Endpoint-compatible reduced denominator sector

In the exact smooth filtered carrier representation obtained by the j-Poisson reversal in the centered chart, the main leading expression before the common \(N/\sqrt{H_*}\) factor (where \(H_*=BP\)) is
\[
 \frac1K\sum_{a,h,\ell,u,v}
     W_{a,h,\ell}(u/P,v/P)
       e\left(\left(\frac{1+a^2\ell}{h}-a\right)
                      (\sqrt u+\sqrt v)^2\right).               \tag{3}
\]
Here \(a\asymp A,\ell\asymp K,h\asymp H_*/R=B K\rho^2\). The weights are from the exact smooth stationary transforms and the smooth Fejér coefficient. Their derivatives in u/P,v/P are uniformly bounded by the explicit formulas, including the modulation and common \(H_*/H\) factor. The support margin in the independently reviewed filtered-discrepancy note ensures
\(\gamma=(1+a^2\ell)/h-a\asymp B>0\) (since \((1+a^2\ell)/h\asymp B\) and \(a(\ell+a^{-2})/h\ge1+c_0\)). Thus (1) applies to its u,v sum for each fixed \(a,h,\ell\).

Write \(D=1+a^2\ell\). The reduced denominator of \(\gamma\) is \(q=h/\gcd(D,h)\), because subtracting the integer a leaves the denominator unchanged. For fixed a,ℓ,q, the necessary condition \(h\mid qD\) allows only divisor-many h. Consequently the part of (3) with \(q\le Q\) costs at most
\[
 \ll_\epsilon X^\epsilon
      A Q\,\frac{P^{3/2}}{\sqrt B}
                    \left(1+\frac{QB}{P}\right) .
\]
This used the original \(O(AK)\) choices of \(a,\ell\) and the factor \(1/K\) in (3). The \(q\)-mask is independent of u,v, preserving the smooth stationary estimate (1).

Compare with the required scale \(AP\sqrt{BP}\rho^{1/3}\) before the common \(N/\sqrt{H_*}\) factor. The sector meets it whenever
\[
 Q+\frac{Q^2B}{P}\ll B\rho^{1/3}.
\]
In particular all \(q\le c\sqrt P\,\rho^{1/6}\) are admitted on the named adjacent high-frequency boxes, since \(\sqrt P\ll B\rho^{1/6}\). A uniform high-dyad threshold is \(q\ll\sqrt{BK}\rho^{7/6}=T^{\,2-\delta/2}\) using \(P\gg BK\rho^2\), \(A=T^{3-\delta},B=T^3,K=T^{1+4\delta/3}\). Restoring both common stationary/Fejér prefactors yields the endpoint-compatible \(X^\epsilon MB\rho^{1/3}\) bound on this restricted smooth carrier sector.

This bound controls the actual positive-margin **rational carrier sum** for reduced denominator up to the square-root scale. It supplies no pointwise bound on the whole generic \(q\asymp h\) family. It does not automatically bound the full rectangular discrepancy criterion with arbitrary sharp u,v filters, and it must not be combined with earlier masks originally imposed on n=rk without checking new intersections after reversing Poisson. No global exponent claim is made.

Independent mathematical cross-check: a separate sequential B-process proof yields the same estimate, and both the homogeneous transform and scale were independently cross-checked and verified by the coordinating reviewer. No sharp-mask or generic large-denominator estimate is claimed.
