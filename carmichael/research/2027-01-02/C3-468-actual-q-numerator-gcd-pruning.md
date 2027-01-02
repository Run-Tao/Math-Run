# Actual q-primary numerator gcd: quadratic divisor recovery and whole-factor deletion

January 2, 2027. Independently internally reviewed working result. This addresses the actual cancellations in the q-side phase numerators of the joint/single full anchor. It is a direct count of original actual full vertices, not a signed frequency estimate. It detaches large gcd sectors before the C3-448 light-fibre pair transfer; consequently it requires the global vertex endpoint X^(1/3), not the stronger cost of multiplying by an entire neighbour cap.

## 1. Exact divisor recovery for a large divisor of b and m

Let a<b<c be positive pairwise-coprime labels, m,k positive full integer completions,
  k a b c = m(ab+ac+bc)+a+b+c,
in dyads A,B,C,M, with K=M/A, Q=BC and A Q M³≲X. As usual k≲K. Let D>=1. We claim the uniform actual vertex bound

  N_b(D):=# full vertices with gcd(b,m)>=D
      ≪_ε X^ε B M²/D².                                  (1)

To prove this, for every actual counted vertex take any common divisor d|b,m with d>=D, e.g. its exact gcd. The full equation modulo d gives d|a+c. Write
  b=d b',  m=d m',  c=d j−a,
where b',m',j are positive integers. In particular a+s=d(b'+j) and the quadratic expression ab+ac+bc equals d² b' j+a d j−a². Substitution in the full equation and division by d gives the exact identity
  k a b'(d j−a)=m'(d² b' j+a d j−a²)+b'+j.
Rearrange as
  j[d k a b'−d² m'b'−d a m'−1]
       = a²(k b'−m')+b' =: N_*.                         (2)
The right side is a positive nonzero integer of polynomial X-height: indeed k b'−m'=(kb−m)/d>0 from the positive full formula k=m(1/a+1/b+1/c)+1/(ab)+1/(ac)+1/(bc). Thus for fixed (a,k,b',m'), equation (2) fixes j up to divisor-many choices. With λ=N_*/j fixed, d is an integer root of the EXACT quadratic
  m'b' d² − (k a b'−a m') d + (λ+1)=0.
Its leading coefficient is positive, so at most two d. Then b,m,c are all recovered. No summation over d is left after this quadratic recovery.

There are O(A K (B/D)(M/D)) possible (a,k,b',m'), as positive integers b'<=2B/D, m'<=2M/D, and k≲K; if D is larger than any allowed b or m the sector is simply empty. The divisor bound and the at most two recovered roots prove (1). All actual archimedean, coprimality, primality and remaining full-equation masks may be checked at the end. No assumption that d is prime or coprime to a is needed in the algebra.

Interchanging the role of b and c in (2) proves identically
  N_c(D):=# full vertices with gcd(c,m)>=D
      ≪_ε X^ε C M²/D².                                  (3)
These are counts of vertices, not a claim about the same relaxed q-only necessary difference tuples without the full k.

The improvement over summing the common divisor is substantive: fixing d before counting would give a factor ∑_{d>=D}1/d²≈1/D, whereas recovering d quadratically retains D⁻².

## 2. Uniform whole-factor deletion and selected prime physical factors

The full congruence mod b gives a+c≡−m a c mod b, with ac a unit modulo b. Similarly a+b≡−m a b mod c. Therefore exactly
  gcd(b,a+c)=gcd(b,m),  gcd(c,a+b)=gcd(c,m).
As in the previously reviewed joint qL phase, these are the cancellations of the q-primary numerators in e_b(−n(a+c)overline(a c²L)) and e_c(−n(a+b)overline(a b²L)), respectively. These identities also apply to the q-side of the one-full-anchor chart with L=a. We may delete actual vertices with high values of these gcds by (1)–(3) before counting remaining pairs. The raw conductor cutoffs themselves did not require unit numerators.

In particular if b|m then d=b in (2), b'=1, and b>=B; (1) gives N_{b|m}≪X^ε M²/B. Similarly N_{c|m}≪X^ε M²/C. These whole-factor sectors fit the global endpoint X^(1/3) on the entire remaining full-equation domain as follows. The trivial actual uniqueness of m,k at fixed (a,b,c) when M<Q gives N≪A Q; thus a box with AQ≲X^(1/3) is already handled. In the complementary boxes x+y+z>=1/3 (up to dyadic margins). Since V₀=x+y+z+3w<=1, we have w<=2/9. The surviving divisor condition B₁=y+w>=1/3 then gives
  2w−y<=3w−1/3<=1/3.
Hence M²/B≲X^(1/3), and M²/C is no larger. The boxes M>=Q were already handled by the usual lift bound. Thus whole-factor cancellations b|m or c|m may be deleted as actual first vertices everywhere, at the global endpoint cost.

Consequently on the selected actual prime-b, prime-c branch of the surviving vertices, the q-primary anchor phase numerators are genuinely units at both physical primes, not merely high raw mode denominators. This applies to the true first anchor (and to each actual second neighbour if its own vertex is retained). In a relaxed necessary pair majorant, one can enforce the corresponding necessary physical gcd masks at the true anchor, independent of the Fourier index: gcd(b,a_i+c), gcd(c,a_i+b) depend only on a_i,b,c. If a second lift is not required, it is an enlargement rather than an assertion of a true m_i. No arbitrary bounded-weight insertion into the local completion formula is made.

For composite b,c, (1)–(3) give the adaptive absolute deletions of actual vertices once
  D_b >= (B M²/X^(1/3))^(1/2),   D_c >= (C M²/X^(1/3))^(1/2),
with 1 or fixed dyadic constants included when needed. Remaining numerator gcds are smaller than their chosen thresholds; this does NOT imply unit numerators at arbitrary small composite prime factors. At cap X=Z^99, B=Z^15,C=Z^17,M=Z^18, the two thresholds have exponents 9 and 10, respectively. Since the vertices are removed directly at X^(1/3), no K=M/A lift cost appears.

This is a genuine arithmetic sharpening of the raw/actual conductor distinction in the direct pair problem. It does not bound the signed high-conductor residual, and in composite branches substantial partial gcd cancellation can remain. Independent mathematical audit completed.


Independent internal mathematical cross-audit FULL PASS within the stated original actual vertex / exact smooth q-only pair scopes. The remaining generic large coupled harmonic difference has not been bounded. No global endpoint or external human peer review.


## 3. Stronger joint numerator gcd recovery (d divides q and m)

There is a further exact bound for the PRODUCT of the physical q CRT numerator gcds, without treating the two factors separately. Let d|gcd(q,m), d>=D. The full equation modulo d implies d|a+s. Write

  q=d q',   m=d m',   s=d ℓ−a,

with q',m',ℓ positive integers. Here ℓ=(a+s)/d≲C/D, m'≲M/D. Divide the full equation by d:

  a k q' = m' d q' + a m' d ℓ − a² m' + ℓ.

Set h=ak−d m'=ak−m; h is positive on the actual full equation since h q=(am+1)s+a>0. Rearranging gives the exact divisor identity

  h(q'+aℓ) = ℓ(a² k+1)−a² m' =: N_**.                (4)

The right side is a nonzero positive integer of polynomial height on actual solutions, as the left side is positive. Thus for fixed (a,k,m',ℓ), h is a positive divisor of N_**, with divisor-many choices. Each h then recovers

  d=(ak−h)/m',   q'=N_**/h−aℓ,

and hence q=d q', s=dℓ−a, m=d m'. Finally b,c are the positive roots of u²−s u+q=0, at most two possible orderings. All integrality and positivity can be checked at reconstruction. As in §1, we do not need to sum over d and do not assume any d squarefreeness. Taking d=gcd(q,m) if desired, and counting the O(A K (M/D)(C/D)) fixed labels, proves the stronger joint vertex bound

  N_q(D):=# actual full vertices with gcd(q,m)>=D
      ≪_ε X^ε C M²/D².                                  (5)

This directly controls gcd(q,m)=gcd(b,a+c)·gcd(c,a+b), the exact total numerator gcd at the physical q factors. It may be combined with the separate stronger bound of §1 for the b-primary large gcd. The joint vertex sector can be removed globally once D≳(C M²/X^(1/3))^(1/2), or with D=1 if that bound already fits; no pair K factor. At the cap X=Z^99, this gives deletion at D=Z^10 for the total gcd, as opposed to the product Z^(9+10) from independent individual thresholds. For a retained actual anchor with this numerator gcd <D and any raw q-frequency denominator e_q=q/gcd(n,q), the actual q phase conductor is at least e_q/D, because gcd(q,n r_q)≤gcd(q,n)gcd(q,r_q) and gcd(q,r_q)=gcd(q,m). At cap high e_q scale Z^22 gives actual total conductor at least scale Z^12 (up to margins). This does not itself ensure separate full b- and c-factor conductors in the composite case. The whole-factor prime-b,c conclusion of §2 remains in force.

This stronger joint bound uses only the actual full integer k equation and exact positive divisor reconstruction. It is not a bound on arbitrary relaxed q-only differences without an actual first vertex. Independent internal mathematical cross-audit of (4)–(5) completed (FULL PASS).
