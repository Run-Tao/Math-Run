# C3-304: Low-frequency signed Fejer block by two-dimensional Poisson and convexity

January 1, 2027. Restricted unconditional contribution to the real exact-core Fejer majorant of C3-302. It uses a new smooth rectangular positive majorant for that purpose and does not claim pointwise Fourier domination of masked edges. It controls the actual signed low-frequency portion at the endpoint scale. The remaining high frequencies and their signed mixed covariance are open.

## 1. Positive smoothing and the exact phase

Fix a~A, k~K=M/A, comparable B,C~B and rho=A/B<=1. Put J=K rho^2, and assume J>=1, J<<B as on the adjacent T21 boxes. Let D=1+k a^2~K A^2. For b,c positive in the indicated boxes set

    q=bc, s=b+c, E=q+a s,
    w=1/b+1/c,
    psi(b,c)=(D s+a)/E = D w/(1+a w)+a/E.

At every actual tuple the core gives psi=h_core=ak-m, an integer.

Choose fixed nonnegative smooth functions omega_1,omega_2, equal to 1 on the respective rescaled dyadic intervals for b/B and c/B, each supported in a fixed compact subinterval of (0,infinity). Put Omega(x,y)=omega_1(x)omega_2(y). The comparable intervals and their enlargement are uniformly away from zero and Infinity. The weights and all fixed-order derivatives are bounded uniformly in the boxes. With the normalized nonnegative Fejer kernel

    K_L(t)=|sum_{r=0}^{L-1} e(rt)|^2/L^2
          =(1/L) sum_{|h|<L} (1-|h|/L)e(ht),

the actual count for this a,k is bounded by

    sum_{b,c integers>0} Omega(b/B,c/B) K_L(psi(b,c)).

Indeed K_L=1 at every integral psi and Omega=1 on the original box. Thus coprimality/order/prime filtering may be dropped **at this full positive majorant**. One must not infer that an individual signed Fourier sum with masks is bounded by its unfiltered analog. The signed analysis below is for this chosen smooth majorant itself, including any extra nonnegative Fejer terms from the enlarged support.

Take integer L~B rho^(-1/3). The zero-frequency contribution is O(B^2/L)=O(B rho^(1/3)) per a,k.

## 2. Uniform convexity and phase scale

The Hessian of the leading term D w/(1+a w) in (b,c) is exactly

    2D/(1+a w)^3 [
       (1+a w) diag(b^(-3),c^(-3)) - a v v^T ],
    v=(b^(-2),c^(-2))^T.

For every real vector z, Cauchy-Schwarz gives

    (v^T z)^2 <= (b^(-1)+c^(-1))
                         (b^(-3)z_1^2+c^(-3)z_2^2)
                = w z^T diag(b^(-3),c^(-3)) z.

Consequently the bracket is bounded below by the positive diagonal form and above by a constant times it, as a w=O(rho) on the enlarged positive comparable box. Its Hessian eigenvalues are comparable to D/B^3. Each derivative of fixed order r of the other term a/E is O(a/B^(2+r)), by E~B^2 and its derivative scales. In particular its Hessian O(a/B^4) is negligible relative to D/B^3 in the hard boxes. The full psi therefore has a uniformly positive definite Hessian with eigenvalues comparable to D/B^3; higher fixed-order derivatives have size O_r(D/B^(1+r)).

In scaled coordinates x=b/B,y=c/B define phi(x,y)=psi(Bx,By)/(D/B). It has uniformly bounded derivatives of every fixed order needed, and Hessian eigenvalues bounded above and below by positive constants on a convex positive rectangle containing the support. For a signed nonzero Fourier integer h, set

    T=|h|D/B ~ |h| J B.

The scaled phase is sign(h) T phi. Its normalized Hessian is uniformly definite (positive or negative according to h).

## 3. Two-dimensional Poisson estimate

Define the smooth sum

    S_{h,k}=sum_{b,c integers} Omega(b/B,c/B) e(h psi(b,c)).

(The support makes this a positive-label sum; extend the smooth compact integrand by zero outside the positive rectangle.)

Poisson summation gives

    S_{h,k}=B^2 sum_{(u,v) in Z^2} I_{u,v},
    I_{u,v}=integral Omega(x,y)
                   e(sign(h) T phi(x,y)-B(u x+v y)) dx dy.

For near dual frequencies max(|u|,|v|)<=C T/B, subtract a bounded linear form and write the phase as T Phi. Its Hessian is still uniformly definite, independently of u,v. Uniformly,

    |I_{u,v}| <= C T^(-1).                                 (1)

Here is an elementary stationary phase justification. On the positive convex rectangle, definiteness gives
    |grad Phi(x)-grad Phi(y)| >= c |x-y|
by integrating the definite Hessian along the segment and taking a dot product (use the sign for negative definiteness). Thus each gradient sublevel {|grad Phi|<=r}, if nonempty, has diameter O(r) and area O(r^2). The near-stationary piece |grad Phi|<=O(T^-1/2) costs O(T^-1). Partition the rest by smooth dyadic gradient-size cutoffs r~|grad Phi|, r>=T^-1/2. On the near dual range the gradient itself is uniformly bounded, so only r up to a fixed constant matter. For r<=1, the cutoff and its derivatives of order i are O_i(r^-i), while V=grad Phi/|grad Phi|^2 and its derivatives of order i are O_i(r^(-1-i)). The identity V dot grad e(T Phi)=2 pi i T e(T Phi) permits two integrations by parts with the adjoint on the compactly supported amplitude. The differentiated amplitude is O(T^-2 r^-4); combined with the O(r^2) shell area its integral is O(T^-2 r^-2). The dyadic sum from r~T^-1/2 is O(T^-1). The fixed large-gradient shells cost O(T^-2). All cutoffs can be made on the containing positive rectangle; the initial amplitude is smooth compactly supported, so there are no boundary terms. This proves (1), including a phase with no critical point on the support.

There are O((1+T/B)^2) near dual indices. As T/B~|h|J>=a positive fixed constant, their contribution to S is O(B^2 (T/B)^2/T)=O(T).

The far dual tail is summable. Let U=max(|u|,|v|)>C T/B with C large enough relative to the uniform first-derivative bound. In its maximal-frequency coordinate, the first derivative of the phase sign(h)T phi-B(u x+v y) has modulus >=c B U. Every fixed-order higher derivative is O(T)<=O(BU). Repeated one-variable integration by parts in that coordinate, keeping the other coordinate in its compact range, yields for each N

    |I_{u,v}| <= C_N (B U)^(-N).

For example each inverse phase derivative and all its fixed-order derivatives are O_N((BU)^(-1)); the amplitude derivatives are bounded, and N adjoint applications give the asserted decay. Summing exact integer shells U~n (O(n) pairs for max n) beyond C T/B gives

    sum_far |I_{u,v}| <= O_N(B^(-N) (T/B)^(2-N)),

for N>2, with fixed cutoff constants. Multiplying B^2 makes this negligible for N>=4 in the stated ranges. Thus uniformly

    |S_{h,k}| <= C B |h| J,                                (2)

for both frequency signs. This estimate is useful for |h|J<=B; beyond that the elementary O(B^2) cap may be smaller.

## 4. Endpoint-compatible low signed block

Let

    H0=floor(c sqrt(B/J))

with fixed c>0, assuming the live adjacent ranges where 1<<H0<<L and J<=B. Then every |h|<=H0 satisfies |h|J<=O(B). By (2) the absolute upper bound on the normalized signed contribution of these nonzero frequencies is

    (1/L) sum_{0<|h|<=H0} (1-|h|/L) |S_{h,k}|
       <= O(B J H0^2/L)
       <= O(B^2/L)
       = O(B rho^(1/3))                                  (3)

per a,k. In adjacent T21 scales A=T^(3-delta), B=T^3,
K=T^(1+4delta/3), rho=T^(-delta), 0<=delta<=0.1, one has
J=T^(1-2delta/3), H0~T^(1+delta/3), L~T^(3+delta/3).
The zero-frequency and low nonzero blocks are therefore both endpoint-compatible after summing a,k (A K~M), giving order M B rho^(1/3)=T^7.

This is a direct signed-block estimate of the positive-majorant expansion; it is not an estimate of actual tuples selected by a low-frequency label condition. High |h|>H0 still occur in the Fejer majorant and require a signed sum bound. The compatible equal-h variance diagonal in C3-302 can discard its low frequencies or keep them, but it still does not control the mixed high-h covariance. No bound for that complement, no full count, and no new global C3 exponent are claimed.

## Independent audit

The arithmetic and geometry reviewers independently passed the full positive smoothing scope, uniform Hessian, stationary phase gradient-shell estimate, summable Poisson tail, and endpoint-compatible cutoff. The coordinator independently checked these steps. The low signed block and zero mode are controlled, but high frequencies and their mixed covariance remain open. No external human review or global exponent change is claimed.
