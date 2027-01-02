# Small-difference determinant-frequency slice by sparse k resonances

January 1, 2027. A restricted signed estimate in the exact common determinant-frequency partition of the centered x variance. It treats a region beyond the negligible zero-frequency interval, using sparse stationary resonances in the actual integer k labels. No full intermediate or minor-arc bound is claimed.

Use the established adjacent scales \(H=A^2K/B\), \(P\asymp H C_0\), \(C_0=R/B\), \(1\lesssim C_0\lesssim\rho^{-1/3}\), \(\mathcal L=AKH\). Retain arbitrary smooth normalized positive-box label weights, with x-center support \(x=(1+a^2k)/h-a\asymp B>0\) and likewise for primed labels. Let \(d=a-a'\ne0\), \(D\) denote its positive dyadic size \(|d|\asymp D\) (to avoid conflict with the numerator below), and let \(|t|\asymp T\) be a determinant-frequency dyad beyond the zero neighborhood, so \(M=T B H\gtrsim1\). Put \(U=T D H=M D/B\).

We show that whenever \(U\lesssim1\), the signed discrete contribution of this dyadic slice, in the exact determinant-centered partition, is at most
\[
 O_\epsilon\left(X^\epsilon\frac{A H}{C_0}
       (1+M)^2(1+DK/B)^2\right).                    \tag{1}
\]
In particular it is endpoint-compatible if
\[
 (1+M)(1+DK/B)\lesssim (K C_0\rho^{-1/3})^{1/2}.     \tag{2}
\]
On the adjacent boxes (2) itself implies \(U\ll\sqrt{C_0\rho^{-1/3}/K}=o(1)\), so the central hypothesis is automatic up to fixed constants. At exact balance with bounded \(C_0\), this includes for example \(M\asymp1,D\lesssim B/\sqrt K\), and \(M\lesssim\sqrt K,D\lesssim B/K\), subject to the stated product condition.

## Proof

Write \(D_a=1+a^2k\), \(D_{a'}=1+a'^2k'\), so the exact determinant phase is
\[
 t z=t(D_a h'-D_{a'}h-dhh').
\]
The centered partition in t and the prefactor \(hh'/P\) are exactly those of the reviewed determinant chart. Normalize the prefactor by extracting \(H^2/P\asymp H/C_0\), and retain the remaining smooth label weights, optional smooth real d-dyad cutoff, and \(W(t hh'/P)\). Their normalized h,h' derivatives are uniformly bounded on the slices because \(|t|H^2/P\lesssim1\) in the natural band. Under (2) we lie inside that band; more generally we restrict (1) to it.

Fix actual \(a,a',d,k,k'\) and t. Poisson in the two carrier variables h,h' introduces dual integers m,n. The exact phase after subtraction of the dual linear terms is
\[
 -(t d)hh'-(t D_{a'}+m)h+(t D_a-n)h'.
\]
In scaled h/H,h'/H coordinates its mixed Hessian is nondegenerate with parameter \(\mathfrak L=T |d|H^2\asymp T D H^2\). This is power-large uniformly on the stated slices, since \(T\gtrsim1/(BH)\), D\ge1, and \(H/B=K\rho^2\) grows by a fixed power.

The possible stationary support forces
\[
 |m+tD_{a'}|\lesssim U,\qquad |n-tD_a|\lesssim U .
\]
Take fixed suitably enlarged intervals of this size. Noncentral dual modes are summably power-small by normalized nonstationary integration by parts: the gradient in a separated coordinate is at least a fixed multiple of \(\mathfrak L\) (or of the dominating normalized dual displacement), and all higher normalized derivatives are bounded by O(\(\mathfrak L\)). Equivalently the phase is linear in either carrier coordinate with the other fixed; the compact support provides no boundary terms. Summing the remote duals with large prescribed decay and restoring the polynomial-volume factors makes the error arbitrarily small. This is uniform even when one of the enlarged intervals contains no integer.

If the enlarged intervals are occupied, their widths are \(O(U)\), and \(U\lesssim1\) leaves only O(1) dual pairs. Each integral has magnitude \(O(H^2/\mathfrak L)=O((TD)^{-1})\). One direct justification is to complete the bilinear phase by translating its stationary point and use the two-dimensional Fourier transform of \(e(-\mathfrak L y y')\), whose multiplier has constant magnitude \(\mathfrak L^{-1}\). The smooth compact amplitude has bounded Fourier L¹ norm in the normalized coordinates; the same estimate holds when the stationary point lies outside its support. Thus the entire h,h' sum is power-small unless
\[
 \|t D_a\|\lesssim U,\qquad\|t D_{a'}\|\lesssim U,          \tag{3}
\]
and when it is not small its magnitude is \(O((TD)^{-1})\).

For fixed a,t on the k interval, the real function \(t(1+a^2 k)\) is monotone, with derivative magnitude \(\asymp T A^2\). Its range has length \(O(TA^2K)=O(M)\), so there are \(O(1+M)\) possibly intersected integer levels. The inverse image of the O(U) neighborhood of each level has length
\[
 O(U/(T A^2))=O(DH/A^2)=O(DK/B).
\]
It consequently contains only \(O(1+DK/B)\) integer k values. This proves that the number of actual k satisfying the first condition of (3) is \(O((1+M)(1+DK/B))\), and likewise for k'. No stochastic distribution assumption is used, and this remains an upper bound on arbitrary smooth support subranges.

There are O(AD) ordered a,a' with the stated difference dyad. Summing the preceding signed carrier bound over a,a',k,k' gives
\[
 \ll_\epsilon X^\epsilon \frac{A}{T}
                   (1+M)^2(1+DK/B)^2
]
for each t. Integrate over its dyad of length O(T) and restore the prefactor \(H/C_0\) to obtain (1). Its ratio to the centered target \(AKH\rho^{-1/3}\) is at most a constant times
\((1+M)^2(1+DK/B)^2/(K C_0\rho^{-1/3})\), so (2) suffices. The inequality
\(U=M D/B\le (1+M)(1+DK/B)/K\)
gives the stated automatic smallness of U on the endpoint-compatible slices.

Finally the original centered covariance has a legitimate common t partition in all four discrete/continuous terms. Insert the same smooth real d-dyad cutoff in those terms if selecting this sector. It is independent of k,k'. Since \(|t|\gtrsim1/(BH)\), the normalized derivative in any continuous k or k' coordinate has magnitude \(\asymp T A^2 K H= T B H^2=MH\), a fixed positive power. Smooth integration by parts in that coordinate thus makes every term involving a continuous triple arbitrarily power-small, as in the reviewed nonzero-arc argument. The actual centered contribution selected by this common t and d cutoff consequently equals the estimated signed discrete part up to negligible errors. This does not authorize unions with unrelated transformed label masks.

All bounds retain the finite +1 in D_a,D_{a'}. The generic separated d region and higher determinant frequencies are not covered. No global exponent change follows.

Two independent mathematical cross-checks passed. The theorem controls only the stated small-gap determinant-frequency sector and retains the same centered cutoff.
