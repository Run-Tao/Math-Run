# Single-row square projection retaining the actual smallest-label h window

January 2, 2027. Variant of the independently reviewed single-row square-factor projection, using the actual short positive h_p rather than a rectangular m-window. This gives a more separated weighted high sum on the smallest squared label and a strict cap axis improvement. The mixed nonzero signed sum remains OPEN. This is a positive necessary enclosure, not a converse to all actual rows or a new global cap.

## 1. Genuine h,k windows and exact CRT frequencies

Let p be the smallest physical label (scale A; it need not be prime), q_0 and r the two other physical factors (scales Q_0,R, respectively, one B and the other C). All three pairwise coprime, q=p q_0, s=q_0+p for the weak equation at r; the sum of the companions of p is q_0+r. Let actual normalized m≈M,k≈K=M/A, and actual positive h=p k−m. Its full equation is
  (q_0 r+p(q_0+r))h=q_0+r+p+p²(q_0+r)k,
so H=AM/B is an upper scale for h in the original positive chart (and h≈H on occupied standard hard boxes). Reducing mod p² gives the exact grid residue
  h≡L_p(q_0,r)=q0bar+rbar−p(q0bar²+rbar²+q0bar rbar) mod p².
This is the same checked partial-u grid as before. The weak congruence modulo q_0 is
  m≡−pbar−rbar mod q_0,
so h−p k≡rbar+pbar mod q_0. These two congruences are necessary for genuine full rows. We can drop the original m interval positively and count actual short h,k windows (each genuine row unique in these reconstructed variables). No assertion that the weaker system implies the original full graph is made.

Choose fixed even nonnegative smooth compact bumps w,v≥1 on the actual bounded h/H,k/K windows (including any needed positive endpoints; extending to signed windows only enlarges counts). Retain physical pairwise coprimality and all label dyads, bounded nonnegative separated weights as usual. For fixed p,q_0,r, finite orthogonality in α mod p² and β mod q_0 gives the exact positive projected count
  (p² q_0)^−1 Σ_{α,β} Σ_{h,k} w(h/H)v(k/K)
       e_(p²)(α[h−L_p]) e_(q_0)(β[h−p k−rbar−pbar]).          (1)

Take centered representative ω=β p mod q_0 and any integer β lift, and define actual ℓ=(pβ−ω)/q_0. Set n≡α+ℓ p mod p² (centered). Then the h-frequency is n/p²+ω/(p q_0) modulo 1, the k-frequency is −ω/q_0. This is an exact bijection (α,β)↔(n,ω) on the finite grid. The phase of the fixed physical labels is
  e_(p²)(−(n−ℓ p)L_p)e_(q_0)(−β[rbar+pbar]).
Use ℓ≡−ω q0bar mod p and L_p≡rbar+q0bar mod p, β≡ω pbar mod q_0, to see that this is EXACTLY
  e_(p²)(−n L_p(q_0,r)) · e_(p q_0)(−ω[rbar+sbar]).           (2)
Indeed the two mixed r inverse factors are e_p(−ω overline(r q_0)) and e_(q_0)(−ω overline(p r)), combining into e_q(−ω rbar); the remaining squared inverses combine into e_q(−ω sbar) by CRT s=q_0+p. No replacement of a long inverse-relabeled harmonic by a short variable is used.

Ordinary Poisson in h,k gives nonnegative finite Fourier coefficients if bumps are chosen with nonnegative transforms (reflected convolution), though nonnegativity is not necessary to estimate their signed sum. On the natural short harmonic box principal weights are
  what(−H n/p²−H ω/(p q_0)) vhat(K ω/q_0)
with scalar H K/(p² q_0). We have removable Schwartz tails and aliases, since H,K polynomially large and the fixed physical population polynomial. The effective ranges are |ω|≲X^η q_0/K and |n|≲X^η p²/H at the benchmark because H/(pK)=Z^−2. In other boxes use literal support of the combined frequency. Actual h window scale H gives a perturbation Hω/(p q_0)=(H/(pK))(Kω/q_0)=Z^−2+o(1), smaller than the O(1) perturbation of the m,k system with p=A.

At cap p≈Z13, q_0≈Z17, r≈Z15, H≈Z16, K≈Z5, the natural n length is Z10, ω length Z12, prefactor Z^−22. Other ordering q_0≈Z15, r≈Z17 gives ω length Z10, prefactor Z^−20. Both harmonic lengths are actual variables short relative to their underlying moduli. Raw physical population R Q_0 A=Z45; frequency product and prefactor cancel, so a genuinely signed Z12 gain is still needed for cap direct row target Z33. The perturbation permits finite Taylor separation if needed: retaining degree 6 yields normalized absolute error ≪X^ε Z45 (H/(pK))^7=Z31 at cap. This error proof uses Schwartz weights on the two short boxes and sufficiently many fixed derivatives, not an unweighted count of all finite modes. No nonzero main bound follows from Taylor separation.

## 2. Exact axes after actual h localization

At ω=0, β=0,ℓ=0 and the exact finite n sum is the positive h-grid window with scalar Σ v(k/K)/q_0=O(K/Q_0). The local grid count over actual r,q_0 at fixed p has bound X^ε [R Q_0/N+√(p R Q_0)] at the displayed cap (N=p²/H), by the previously verified composite Fourier-matrix high-digit count, or strict power improvement of the latter term on selected prime p via the Weil-shear theorem. Take a nonnegative smooth q_0 envelope including Q_0/q_0=O(1); physical r,q_0 coprimality may be dropped positively for this axis grid count. For q_0=C, the trivial per-label h-grid upper bound 1 at each physical pair already gives total O(A R K)=Z33; the stronger proven D_p estimate yields O(X^ε A K/Q_0 [R Q_0/N+√(p R Q_0)])=Z^(23.5+o(1)) at cap. For q_0=B the latter bound is Z25.5. The precise earlier grid hypotheses are needed; no arbitrary mask is dropped after a signed expansion.

At n=0, the principal weights of (1) are
 H K what(−Hω/(p q_0)) vhat(Kω/q_0),
and phase e_q(−ω[rbar+sbar]). Put M0=p K≈M and ε0=H/M0≪1 at cap. Product Fourier weight is the transform at M0ω/q of the convolution of v with the reflected scaled w_{ε0}; fixed nonnegative compact convolution has uniformly bounded support and supremum. Extending short centered ω to integers with negligible Schwartz/alias errors, exact Poisson thus returns the weak count
 m≡−rbar−sbar (mod q),  |m|≲M0,
with the positive convolution weight, multiplied by H/p². Indeed the factor HK/(p²q_0) times q/M0 is H/p². This is a positive enlargement of signed weak m windows, not original positive m endpoints. The weak upper bound from the reviewed single-row Dirichlet lemma, all composite q, is X^ε(1+R sqrt(M0/q)) at fixed physical p,q_0. Thus n=0 summed axis is
 X^ε A Q_0 (H/A²) [1+R sqrt(M/(A Q_0))].
With p=A,q_0=C,r=B this is Z^(30−10+9)=Z29; with q_0=B,r=C it is Z^(28−10+12)=Z30. The overlap of the axes is the nonnegative double zero, computed exactly as raw A Q_0 R times HK/(A² Q_0) at height Z23 (q_0=C) or Z25 (q_0=B). No arbitrary independence of the two axes is asserted.

## 3. Precise scope

This variant uses the actual single-row h_p window and combines its same p² grid with the weak other-factor congruence. The double nonzero mean of (2) with the actual joint weights remains the bottleneck. It is related to the preceding m,k projection, not a free extra short harmonic or two independent conditions. In particular the tiny perturbation may facilitate the genuinely coupled tensor restricted Fourier methods but does not give any cancellation by itself. No special prime p,q_0 assumption is required for the exact graph or weak n-axis; selected local spectral improvements have their own prime/unit and mask hypotheses. No endpoint on neighboring boxes follows from the cap arithmetic.

Independent mathematical AI cross-check passed the stated scope.

Independent mathematical AI review passed the stated sections. No generic signed mean, global endpoint or external peer review is claimed.
