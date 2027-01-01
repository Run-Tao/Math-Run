# C3-302: Actual-edge continuous large sieve and the equal-frequency variance sector

January 1, 2027. Restricted unconditional harmonic estimates on the true factor-pair sample. The first is the sparse Farey grid average independently obtained in the geometry lane too. The second controls the equal-frequency diagonal in the variance of an exact-core Fejer majorant. It does not control the off-diagonal signed covariance and does not establish the endpoint.

## Setup and reciprocal spacing input

Fix a~A and true positive factor-pair labels e=(b,c), b,c~B, with A<=B and rho=A/B. Any coprimality, ordering or other fixed edge masks may be retained or dropped for upper bounds. The unfiltered set has cardinality N_e=O(B^2). Write q=bc, s=b+c, E=q+a s~B^2, and

    w=s/q=1/b+1/c,
    x=s/E=w/(1+a w),
    X_e=a x=O(rho),
    y=(s+a)/E=x+a/E.

As functions of w on the whole comparable interval, dX/dw=a/(1+a w)^2 is comparable to a. In particular X_e is in an absolute bounded interval and

    |X_e-X_e'|<=d  =>  |w_e-w_e'|<=C d/a.

Use the Robert--Sargos reciprocal spacing bound already justified in C3-260: for any tau>=0,

    # ordered edge pairs with |w_e-w_e'|<=tau
        <= X^epsilon (B^2+B^5 tau).                       (1)

This is Theorem 2 of O. Robert and P. Sargos, "Three-dimensional exponential sums with monomials", J. reine angew. Math. 591 (2006), DOI https://doi.org/10.1515/CRELLE.2006.012, alpha=-1. If b,c lie in different comparable dyadic intervals, the same estimate follows by the difference-bin Cauchy argument recorded in C3-260. For tau beyond the comparable reciprocal range the bound follows trivially. Every fixed subset of true positive edges obeys (1).

## A. Real-frequency large sieve with local multiplicity

Let R0>=1 and let a finite multiset of real frequencies r be supported on [-C R0,C R0], with at most P entries in any unit-length interval. Repetitions count toward P. For any fixed subset T of the edge labels define S_T(r)=sum_{e in T} e(r X_e), where e(t)=exp(2 pi i t). Then

    sum_r |S_T(r)|^2
        <= X^epsilon P R0 [B^2+B^5/(a R0)].               (2)

This estimate does not identify arbitrary real frequencies with integer periodic frequencies.

Proof. For a continuously differentiable scalar function S, the elementary one-dimensional local Sobolev inequality is

    |S(r)|^2 <= C integral_{r-1/4}^{r+1/4}
                             (|S(t)|^2+|S'(t)|^2) dt.

For example compare S(r) with S(v) by the fundamental theorem of calculus, square using Cauchy-Schwarz, and average over v in the displayed interval. Each t belongs to at most O(P) such intervals by the stated local multiplicity. Thus the frequency sum is bounded by P times the continuous integrals over |t|<=C'R0 of |S_T(t)|^2 and |S_T'(t)|^2.

For any coefficients |c_e|<=C, dominate this continuous interval by a nonnegative Gaussian on scale R0 with an absolute constant adjustment. Expanding the square and using its explicit Fourier transform bounds the integral by

    O(R0) sum_{e,e' in T} (1+R0 |X_e-X_e'|)^(-2).

The same applies to S_T' because its coefficients are 2 pi i X_e, uniformly bounded. Group distances dyadically, using (1) and the bi-Lipschitz relation:

    sum_{e,e'} (1+R0|X_e-X_e'|)^(-2)
      <= sum_{j>=0} O(2^(-2j)) # {|w_e-w_e'|<=C 2^j/(aR0)}
      <= X^epsilon [B^2+B^5/(aR0)].

The infinite dyadic tail converges (the second part grows only as 2^j). This proves (2) uniformly in T.

## B. Sparse grid collision average

Same-low-h-digit actual pairs in a fixed (a,k) require

    || k(X_e-X_e') || <= C/(A B).

Indeed, for W=1+k a^2 the exact core is h E=W s+a, so h/a=k X_e+y/a. If two integer h's have the same class modulo a, subtract and use y,y'=O(1/B). This necessary grid condition is counted on all unfiltered true edges.

Choose L_g~AB with a sufficiently small fixed constant for the given window. The normalized Fejer kernel

    K_L(t)=|sum_{r=0}^{L-1}e(rt)|^2/L^2
          =(1/L) sum_{|h|<L}(1-|h|/L)e(ht)

is nonnegative and bounded below by a positive constant inside the indicated distance O(1/L_g) to an integer. Therefore the total grid-close ordered pairs, summed over k~K, is bounded by a constant times

    (1/L_g) sum_{k~K} sum_{|h|<L_g}
                (1-|h|/L_g) |S(hk)|^2,

where S=S_T for the full chosen edge sample. The zero frequency contributes at most K B^4/L_g ~ K B^2/rho. For h nonzero, grouping the integer product r=h k has divisor-many representations per r, and |r|<<R_g=K L_g~M B with M=AK. By (2) its spectral sum is

    <= X^epsilon R_g [B^2+B^5/(a R_g)] <= X^epsilon R_g B^2

when K rho^2>=a fixed positive lower bound, as in adjacent hard boxes. Thus the nonzero portion after division by L_g is O(X^epsilon K B^2). The total grid-pair majorant is O(X^epsilon K B^2/rho). This replaces an estimate that sums each shifted near pair independently; it does not establish selected h0-grid hitting counts or the full pair endpoint.

## C. Exact-core Fejer majorant and variance diagonal

For the exact core, h=(W s+a)/E is an integer, so

    psi_k(e)=k a^2 x+y

is an integer at every successful actual incidence. Let L~B rho^(-1/3) be an integer bandwidth. For each k define the nonnegative majorant

    F_k = sum_e K_L(psi_k(e)) = N_e/L + R_k,
    R_k = (1/L) sum_{0<|h|<L}(1-|h|/L) S_{h,k},
    S_{h,k}=sum_e e(h psi_k(e)).

Here h in S_{h,k} is a signed Fourier frequency, not the positive core digit. Every actual tuple is counted with value 1 in this majorant; restrictions such as primality or the first-residue m box may be dropped on its edge sample. The zero mode per k is O(B^2/L)=O(B rho^(1/3)). Hence a sufficient (not proved) variance bound would be

    sum_{k~K} |R_k|^2 <= X^epsilon K B^2 rho^(2/3),        (3)

because then Cauchy gives the desired per-a total X^epsilon K B rho^(1/3). Summing a~A gives M B rho^(1/3), the adjacent endpoint.

Rewrite the phase exactly as

    h psi_k(e) = (a h k+h/a) X_e + h a/E.

On the frequency side, r_{h,k}=a h k+h/a is real with magnitude O(R0), R0=a K L. For h!=0 let n=h k. Its possible frequencies lie within distance L/a of the center a n. In the adjacent boxes L=o(a^2), so each unit bin meets at most O(1) such integer centers n. For fixed n the number of signed (h,k) representations is divisor-many. Thus the real multiset has local multiplicity P<=X^epsilon. No period assertion for r_{h,k} is used.

The variable coefficient omega_h(E)=e(h a/E) is controlled uniformly by partial summation in the actual E coordinate. On E~B^2,

    |omega_h'(E)| <= C L a/E^2,
    integral |omega_h'| <= C L a/B^2 = O(rho^(2/3)).

Writing S_{h,k} by summation by parts as omega_h(E_max) S_T(r_{h,k}) minus the integral of omega_h'(u) S_{T_u}(r_{h,k}), where T_u={e:E<=u}, and applying weighted Cauchy-Schwarz, bounds its square by a fixed multiple of

    |S_T(r_{h,k})|^2+
        integral_{E_min}^{E_max} (C L a/u^2)
                                         |S_{T_u}(r_{h,k})|^2 du.

The derivative envelope is independent of h,k and has bounded integral, so summing first over frequencies and using (2) uniformly for each T_u is legitimate. In particular

    sum_{k~K,0<|h|<L}|S_{h,k}|^2
      <= X^epsilon R0 [B^2+B^5/(a R0)]
      <= X^epsilon a K L B^2,                             (4)

since B^5/(a R0)~B^2/(K rho^(5/3)) and K rho^(5/3)>>1 on adjacent T21 boxes (exponent 1-delta/3).

The equal-frequency part of the variance on the left of (3) is nonnegative and exactly

    D_a=(1/L^2) sum_{k~K} sum_{0<|h|<L}
                    (1-|h|/L)^2 |S_{h,k}|^2.

By (4),

    D_a <= X^epsilon a K B^2/L
        ~ X^epsilon K B^2 rho^(4/3)
        <= X^epsilon K B^2 rho^(2/3).                    (5)

This is endpoint-compatible, with extra factor rho^(2/3) against (3) when rho is power-small. All signs of Fourier frequencies and endpoint weights are included.

## Remaining covariance

The full variance also contains

    (1/L^2) sum_k sum_{h!=h', both nonzero}
                 (1-|h|/L)(1-|h'|/L) S_{h,k} conjugate(S_{h',k}).

It is a signed sum, not automatically nonpositive or controlled by the equal-frequency part (5). Plain Cauchy across h loses an L factor, far beyond the permitted margin. Establishing a sufficient bound for this mixed-frequency covariance would complete the Fejer transfer (3); neither (4) nor the sparse grid bound B supplies that bound. No global upper exponent improvement is claimed.

## Independent audit

The arithmetic reviewer independently passed the reciprocal spacing transfer, real-frequency Sobolev/Gaussian large sieve, partial summation with the common derivative envelope, sparse grid and equal-frequency estimates, and the adjacent-box scale. The geometry reviewer independently obtained the sparse grid estimate. The coordinator independently checked the displayed inequalities. No off-diagonal variance estimate or global theorem is claimed.
