# An actual signed pair-anchor reduction and prime-center pair density

January 2, 2027. This is a different exact reduction of the remaining HB high-band problem, retaining a genuine inverse-square center in a signed two-a covariance. It bounds its complete repeated-label sectors, and deletes small shifts and small/very large difference-denominator dyads. The generic middle cross correlation is not closed. Work here is confined to prime a and prime s=b+c on the true pairwise-coprime b,c rows, as in the prime/prime dual and dispersion work.

## 1. Cauchy only on the true outer rows

At HB use A~H=X^(16/160), B,C~X^(24/160)=A^(3/2), Q=BC~A³. Let a run through the smaller primes and b,c through their comparable positive actual factors with s=b+c prime. Retain (a,bc)=1 and the high-band (a,n)=1 mask; for prime a this is the actual small-common-factor high-band selection. Put q=bc and theta_a=(inv(a;q)+inv(s;q))/q. The actual high coefficient c(n)=c_H(n) is supported J<n<=H, bounded by a logarithm and of bounded total variation at that scale. Define
   L=sum_{true b,c} | sum_{a prime~A,n} c(n) 1_((a,q n)=1) e(n theta_a)|².     (1)
Cauchy over at most O(Q) actual rows shows that the required signed high-band bound follows if
                          L << X^epsilon A^(45/8).                     (2)
Indeed (Q L)^(1/2) then has exponent (3+45/8)/2=69/16 in A-units. No use of independent n or s shifts has been made.

The complete n=n' contribution of the expansion of (1) is O(X^epsilon Q A²)=A^5, as follows. For fixed n, the unit-mod-a sum of e_q(n inv(a;q)) loses the common s character in its absolute square. Enlarge its resulting positive q-sum to all integer q in a fixed comparable interval Q, with divisor-many original factor-pair multiplicity. The exact reciprocity correction e(n/(a q)) may be replaced by one here with negligible error since n<=H~A and q~Q. For a=a' the complete q diagonal is O(Q A). For distinct primes a,a', the product mod aa' of the two inverse characters has a complete zero-mode equal to the product of Ramanujan sums at n, magnitude one because (n,aa')=1. All complete additive twists of its local inverse-linear factors satisfy the standard Weil bound O(sqrt(aa')) under CRT. Interval completion over length O(Q) therefore costs O(X^epsilon(Q/(aa')+sqrt(aa')))=O(X^epsilon A) per a,a' pair. Summing gives O(X^epsilon Q A) per n, and then A n values give the claimed A^5. Smooth or bounded original row weights can be enlarged after the positive square.

The complete a=a' contribution (all n,n') is O(X^epsilon H Sigma_1), where Sigma_1 is the actual positive geometric majorant bounded by Codex25 on this HB box. The geometric sum with the actual bounded-variation c(n) after removing the at most O(1) multiples of a has size O(X^epsilon min(H,||theta_a||^-1)). Squaring costs at most H times the same majorant. Codex25 yields Sigma_1<<X^epsilon A^(13/3), so this diagonal costs A^(16/3), also within (2). The intersection of the two diagonal selections is harmless. No estimate on the distinct-a,n off-diagonal follows from these diagonal bounds.

## 2. Exact short parameter and h-anchored convolution

For distinct primes a,a' put P=a a'~A². At each actual q coprime to P let Delta be the centered integer representative of inv(a;q)-inv(a';q). Then
        Delta P = q tau + a'−a
for a unique integer tau. Since a!=a', |a'−a|<P and q>>A, Delta and tau are nonzero (otherwise the displayed exact divisibility or size fails as appropriate), |tau|<<P, and (tau,P)=1 by reducing mod each prime. In particular
      q ≡ (a−a') inv(tau;P) mod P,
      Delta/q = tau/P+(a'−a)/(P q).                        (3)
For h=n−n'≠0, the exact off-diagonal phase is e_q(n Delta+h(inv(a';q)+inv(s;q))). The n sum here keeps its actual coupled coefficients. Define
  kappa_{a,a',h}(tau/P)=sum_n c(n)c(n-h)
            1_((a,n)=(a',n-h)=1) e(n tau/P).
This sum depends on a,a',tau,h only, not on the varying q or s. Its uniform magnitude is O(X^epsilon min(A,P/|tau|)) on actual dyadic |tau| ranges (using actual centered convention; endpoints |tau| comparable to P/2 do not cause a small circular distance). This is ordinary partial summation because the product c(n)c(n-h) has logarithmic sup and total variation, and the removed nonunit indices are O(1) for each fixed h.

Reciprocity gives
  e_q(h inv(a';q))=e_{a'}(−h inv(q;a')) e(h/(a' q))
                  =e_{a'}(−h tau inv(a;a')) e(h/(a'q)),
and
  e_q(h inv(s;q))=e_s(h inv(b²;s))e(h/(s q)).
All three tiny real corrections here and in (3) can be replaced by one with total error O(X^epsilon A^4) or smaller in the expansion of (1): each phase perturbation is O(1/Q)=O(A^-3), and there are at most A² prime label pairs, A² n pairs and Q original rows, each bounded by logarithms. This error is well inside (2).

Consequently the true signed distinct-a,n off-diagonal is, up to that negligible error, exactly
   sum_{a!=a'} sum_tau sum_{0<|h|<=C A}
     kappa_{a,a',h}(tau/P) e_{a'}(−h tau inv(a;a'))
                    R_{a,a',tau}(h),                        (4)
where
   R_{a,a',tau}(h)=sum_{actual b,c:
              q≡(a−a') inv(tau;P) mod P,
              actual centered difference has label tau}
                         e_s(h inv(b²;s)).
Here the tau representative is unique for each actual q. One can keep that representative mask; for the ensuing positive energy one may enlarge its row support to the stated full q residue class. No arbitrary row mask is removed inside the unchanged signed sum. For fixed a,a',tau, there are O(Q/P) integer q in the class, each with divisor-many actual b,c. Thus the row population is O(X^epsilon A) and the total population on |tau|~T_tau is O(X^epsilon A³ T_tau).

This is a true anchored pair covariance: the kernel only uses inverse-a differences, while the distinct small h retains the actual inverse-square center and the fixed rational twist from a,a',tau. Taking absolute values in all h would give A^6, slightly too large. For example the shift-invariant near-difference pair count is O(X^epsilon A²R) at width |Delta|<=R: for fixed distinct a,a',Delta the nonzero integer P Delta−(a'−a) is divisible by q, so there are divisor-many q and factor pairs. Summing the geometric kappa weights over all such shells costs A^5, and the h range A yields A^6. That representation does not justify replacing the h anchor by an independent random phase.

## 3. Required true anchored row-pair density

Write K_tau=min(A,A²/T_tau), number of prime-label/tau dyads O(A² T_tau). Apply Cauchy over h and those fixed labels in (4), keeping actual rows in R. Smooth nonnegative majorization of the h range (enlarged AFTER Cauchy) gives
   sum_{labels,h}|R(h)|² << X^epsilon A N_tau,
where N_tau is the true aggregate weighted near-center row pair mass: ordered pairs of true rows in the SAME residue class q,q'≡(a−a')/tau mod P_a, with distance
               ||inv(b²;s)/s − inv(b'^2;s')/s'|| <=1/A
or its rapidly decaying dyadic enlargement. Explicitly N_tau may be taken as the sum over those pairs of (1+A||center difference||)^(-J0) with any fixed sufficiently large J0, by choosing a smooth h envelope with the corresponding Fourier decay. No h-dependent row mask or varying kappa is moved inside an unchanged signed square. For the actual equality case q=q', include all divisor-many factorizations; this costs O(X^epsilon A³ T_tau) in N_tau.

The Cauchy bound on this tau dyad is therefore
                 << X^epsilon K_tau A² sqrt(T_tau N_tau).           (5)
To meet (2) it suffices that
  N_tau <= X^epsilon A^(21/4)/T_tau  if T_tau<=A,
  N_tau <= X^epsilon A^(13/4) T_tau  if T_tau>=A.                     (6)
In particular an actual density bound N_tau<<X^epsilon A^(1/4)·A³ T_tau works everywhere, and at the critical breakpoint T_tau≈A the condition is N_tau<<X^epsilon A^(17/4): only a factor A^(1/4) above the natural A^4 row-diagonal mass. This is a true inverse-square anchor near-pair estimate in the actual q arithmetic progression whose short parameter tau is tied to a,a'. It is not a condition on unstructured independent shifts or on free CRT residues.

## 4. Actual new dyad deletions, and the remaining near pair problem

Small h shifts in (4) |h|<=A^(5/8) meet (2) by direct sum of K_tau times row population over tau dyads. Indeed K_tau A³ T_tau <=A^5 in every dyad, and the shift length A^(5/8) costs A^(45/8). This is only a selected shift sector; all other h remain signed.

For small tau, the trivial near pair bound N_tau<<X^epsilon A^4 T_tau (A rows per fixed label) suffices in (6) whenever T_tau<=A^(5/8). For large tau one gets an independent unconditional gain by true row-center geometry and divisor switching:

For distinct prime s,s'~B put z=inv(b²;s), z'=inv(b'^2;s'), P_s=s s', W=z s'−z' s and U=b s'−b' s, viewed as centered residues mod P_s. The center difference is W/P_s, so near distance at width 1/A forces |W|<<B²/A=A². Exact CRT gives
                   W U² ≡ s'^3−s³ ≡ (s'−s)^3   (mod P_s).
The right side and both U,W are units because s,s' are distinct primes of comparable size, b,b' units and z,z' units. For each allowed W the quadratic equation for U has at most four roots modulo P_s. Each (U,W) uniquely determines b,b',z,z' by CRT; integer b,b' lie in (0,s),(0,s'), so there is no multiplicity of representatives. Thus per fixed distinct prime s,s' the actual near row pair count is O(A²), summed over O(B²) possible primes giving O(A^5). For s=s', the near condition |z−z'| circular <=O(B/A) allows O(B/A) residues z' per z, each with at most two b' roots; over all same prime s this costs O(B³/A)=A^(7/2), smaller. These estimates extend to the dyadic larger widths by their linear shell factor, absorbed by the rapid kernel used in (5).

For q!=q', the actual label P_a=a a' divides the NONZERO integer q−q', so each such row pair has only divisor-many possible ordered prime a,a', and then tau is uniquely determined modulo P_a, with only O(1) possible representatives in its range. Thus the preceding actual center count bounds all nontrivial q pairs in N_tau by O(X^epsilon A^5), without any assumption of uniform q residues. Including the q=q' contribution gives
                    N_tau << X^epsilon(A^5+A³ T_tau).             (7)
This meets the large-tau condition (6) whenever T_tau>=A^(7/4). Hence the generic intermediate tau band only,
           A^(5/8) < T_tau < A^(7/4),
with the h shifts beyond the small selected range, remains for this actual anchored method. In the middle at T_tau≈A the count (7) still misses the sufficient A^(17/4) by A^(3/4), and q-divisor multiplicity alone has not used the short residue label tau. A new combined estimate of near-center pairs whose q,q' lie in the SAME true progression with tau in that range would be needed. No estimate of the remaining generic cross term and no global C3 endpoint is asserted. 


**Independent mathematical audit §§1–4: PASS within the prime-a, prime-s, actual unit-mask highband scope.** Checked exact pair-anchor phase, coupled BV coefficients, repeated-label contributions, true center CRT relation and weighted dyadic near-pair density. The stated small h and small/very large tau selections attain the desired bound; the generic middle tau region remains. Root checked scope and exponents. Internal AI review, not human peer review.
