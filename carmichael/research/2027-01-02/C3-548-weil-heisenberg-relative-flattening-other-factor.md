# Weil–Heisenberg tensor contraction retaining the other-factor additive q phase
Candidate for hostile audit. Extends the prior restricted quadratic Fourier shear theorem in /agent_notes/c3/2027-01-02-restricted-quadratic-fourier-weil-shear-flattening.md. This is an actual local tensor operator bound on prime first label p, with another coprime physical label a' (possibly composite). It does not prove the generic full q t-mask pair estimate. Uses standard external weighted BSG and Helfgott product growth; their precise hypotheses are recorded.

Primary inputs:
- E. Breuillard, B. Green, R. Guralnick, T. Tao, Expansion in finite simple groups of Lie type, JEMS 17 (2015), Appendix A Proposition A.1 (weighted BSG; their L² uses normalized Haar density). https://www.imo.universite-paris-saclay.fr/~emmanuel.breuillard/expansion.pdf
- Helfgott's SL2(F_p) product theorem as stated in Bourgain–Gamburd, Annals 167 (2008), Theorem 6, p.635; Frobenius dimension bound (6), and finite-field Weil representation references in prior note.

## 1. Projection-based absolute flattening on a product group
Let G=SL2(F_p), H any finite group, π:G×H→G projection. Let σ be a symmetric probability (counting measure) such that
 sup_{g,H_0<G} π_*σ(gH_0) ≪ p^{-γ0},                     (1)
γ0>0 fixed, where H_0 denotes proper subgroups of G (not auxiliary H). This condition persists on all positive convolution powers by averaging translates. For every fixed δ>0 there is ε0=ε0(γ0,δ)>0 such that
 ||σ||₂>p^(−3/2+δ)  ⇒  ||σ*σ||₂<p^-ε0 ||σ||₂.            (2)
This is a projected variant of the standard flattening argument, proved as follows.

Assume failure with K=p^ε0. Weighted BSG in arbitrary finite group, in counting-probability normalization, produces a C K^C-approximate subgroup S⊂G×H of size |S|≪K^C||σ||₂^-2 and a right coset S x with σ(S x)≫K^-C (BGGT Appendix A Prop A.1: in its density norm |group|/||density||² converts exactly to ||mass||^-2). Constants absolute. Then A=π(S) is an O(K^C)-approximate subgroup of G, since projection preserves symmetry, identity and covering relation. Its size is ≤|S|≪p^(3−2δ+Cε0), while π_*σ(A π(x))≫p^-Cε0 and (1) for the trivial subgroup imply |A|≫p^(γ0−Cε0). If A lies in a proper subgroup, its right coset is a conjugate left coset, contradicting (1) for ε0 small. Otherwise A generates G, and when ε0 is sufficiently small it has |A|<p^(3−δ). Helfgott's theorem gives |A³|≫|A|^(1+κ0(δ)), while the approximate covering gives |A³|≪p^(O(ε0))|A|. The preceding lower size contradicts this for sufficiently small ε0 depending only γ0,δ. This proves (2), with no need for H to be an expander.

By repeated self-convolution and (1), after a fixed number m of convolution factors (a power of 2) one gets
 ||σ^{*m}||₂≤p^(−3/2+δ).                                  (3)
This is absolute, not an assertion of near-Haar conditional mixing on the auxiliary group. Its use below relies on the very small actual auxiliary support, not on full product-group diameter.

## 2. Correlated shear and Heisenberg representation
Let p>3 prime, q≥2 coprime to p, n0,n1 units mod p, h unit mod q (n0,n1 need not coincide). Set
 F=F_{p,n1}⊗F_{q,hbar},
with normalized unitary Fourier kernels p^-1/2 e_p(−n1 xy) and q^-1/2 e_q(−hbar ξζ) (hbar mod q). Let scale parameters U,V with fixed margins
 p^κ ≤ U,V,     UV ≤ p^(1/2−κ),                            (4)
and U,V≪q in the intended application. Fixed constants and small power margins are harmless. On the tensor coordinate space define the genuine correlated support windows
 X={(x,ξ): ||n0 x²/p − p ξ/q||≲1/U},
 Y={(y,ζ): ||n0 y²/p − p ζ/q||≲1/V}.
The coefficients p ξ/q are real representatives mod 1 (well-defined modulo 1). The support windows may also have arbitrary fixed translated centers.

Use positive Fejér weights W_X,W_Y as in the prior note, with coefficients α_a,β_b nonnegative summing to 1, of lengths O(U),O(V), bounded below on support up to fixed constants. In the Weil representation with additive character e_p(−n1·), the chirp e_p(n0 a x²) corresponds exactly to A(n0 n1bar a), where n1bar is mod p; conjugation by F_{p,n1} gives B(n0 n1bar b). This fixed unit scaling preserves distinct p-residue parameters, their maximal weights, and the projective coset escape proof, which did not require arch-small scaled p-parameters. The auxiliary coordinate ξ Fourier phase in W_X is e_q(−p a ξ), a modulation. Thus W_X is an average of ρ_p(A(n0 n1bar a))⊗Mod(−p a), and F W_Y F* an average of ρ_p(B(n0 n1bar b))⊗Trans(λ b), with λ a fixed unit mod q determined by the normalized q Fourier (exact conjugation of a modulation by Fourier is a translation). All group parameter signs may be chosen accordingly. These are represented on G×Heis(q), where Heis(q) is the finite group of translations, modulations and central q-th root phases. Use the ordered convention: elements (r,s,t) act as e_q(t) Mod(s) Trans(r); product has a central bilinear term in r,s. This is a genuine unitary representation for any q, with no auxiliary irreducibility requirement. The AUXILIARY parameters a,b remain original arch-small ones; only p-group shears are scaled. This distinction preserves (5).

Let λ be the positive shear product probability on G×Heis(q) and λ̃ the potentially fixed-center complex version (unit factors in Fourier coefficients). The projection of λ to G is exactly the previous two-shear measure, with proper coset mass O(1/U+1/V) ≪ p^-κ, by the actual projective-action argument. Reversing order, taking inverses and convolution preserve the coset bound. Hence σ=λ^∘*λ satisfies (1), is symmetric, and √(W_X) F √(W_Y) squared norm reduces as before to the spectral radius (≤operator norm) of
 P=W_X F W_Y F*=(ρ_p⊗τ_q)(λ̃).
Complex domination gives |(λ̃^**λ̃)^{*m}|≤σ^{*m} pointwise; choose m from (3).

Crucial support count: after any fixed number of these blocks and inverses, the auxiliary translation coordinate is fixed unit times an integer sum of O_m(1) b's of magnitude O_m(V); modulation coordinate similarly fixed unit times a sum of a's of magnitude O_m(U). The central coordinate is a fixed scalar multiple of an integer bilinear sum of those parameters, magnitude O_m(UV). This remains true for inverses, since inverse central correction is the same product. Thus, even if these small integer ranges wrap mod q,
 # supp_aux(σ^{*m}) ≪_m (1+U)(1+V)(1+UV) ≪_m (UV)^2.      (5)
The constants do not depend on q,n,h, and the fixed m from (3) may be large but independent of p. This is why the auxiliary group does not cost its full order q³.

For ω=(λ̃^**λ̃)^{*m}, write ω_s(g)=ω(g,s) for each auxiliary s. The Weil rep has no trivial invariant part, and Frobenius's dimension bound plus Plancherel gives ||ρ_p(ω_s)||≪p ||ω_s||₂. Since τ_q(s) unitary,
 ||(ρ_p⊗τ_q)(ω)|| ≤ Σ_s ||ρ_p(ω_s)||
   ≪ p ( # supp_aux σ^{*m} )^1/2 ||σ^{*m}||₂
   ≪_m UV p^(−1/2+δ).                                    (6)
Take δ<κ/2 in (3); using (4), the last term is power-small. The left side equals ||P||^{2m}. Thus for some η>0 depending only fixed κ, one obtains
 ||1_X F 1_Y||² ≪ p^-η.                                   (7)
All normalization is unitary, constants from positive majorants fixed; multiply by √(p q) to convert to the unnormalized tensor kernel. This proves a true tensor contraction with an actual correlated support shift, not arbitrary elementwise masks. Shifted Fourier coefficients are allowed by pointwise domination. No numerical value of η asserted.

## 3. Application to BOTH actual mask digits in a generic nonzero slice
Take p=a1 prime, q=a2 coprime p (rename q here from physical modulus bc; this is the other label q, not bc). Let d=a2−a1. Use fixed physical b~B,c~C with B,C≪p q, B,C>p, U=B/p,V=C/p satisfying (4) (benchmark U=Z2,V=Z4,p=Z13, UV=p^(6/13)<p^1/2). In the exact partial-u pair projection, other-label mask is t b c+d≡0 mod pq, with (d,pq)=1 and signed |t|≤T, t necessarily unit mod pq. The exact same mask may be expanded using DIFFERENT but equivalent local congruences:
  t+d bbar_p cbar_p≡0 mod p,    t b c+d≡0 mod q.
Thus for t fixed, add Fourier digits m mod p and h0 mod q. Their phase is e_p(m t)e_q(h0 d) times e_p(m d x y)e_q(h0 t b c), with x=bbar_p,y=cbar_p. Changing h=h0 t (a bijection for unit t) gives external factors e_p(m t)e_q(h d tbar_q), and kernel e_p(m d x y)e_q(h b c).
The partial-u grid filter is exactly the S-grid L(b,c)=bbar+cbar−p(bbar²+cbar²+bbar cbar) mod p² proved earlier (the tiny real correction may be enlarged positively before inserting the exact grid Fourier). Its nonzero n slice multiplied by the two mask digits is
 S_{n,m,h}=Σ_{b,c units p} w_b(b/B)w_c(c/C) e_{p²}(n L(b,c)) e_p(m d bbar_p cbar_p)e_q(h b c).
All original Fourier normalizations are 1/p,1/q and N^-1 v_hat(n/N); no independence of their weights. The selected branch is n unit p, n1=n−md unit p, h unit mod q. At each n there is exactly one excluded p resonance m=n dbar_p. Crucially the GENERIC p mask digit is now another Fourier coefficient n1, not a non-Weil inverse factor. This is an exact rechoice of the congruence BEFORE Fourier, using physical unit labels, not a deletion of g modes.

If original b,c are required coprime q, one may include all of them in this additive expansion BEFORE summing the h modes because the actual tbc congruence with unit RHS forces each coprime q. Pairwise (b,c)=1 may be dropped only in a stated positive enlargement of the genuine grid-window count, as the formula is defined for all units p. This does not allow arbitrary additional individual or coupled masks in an h-norm estimate.

Write b=b0+p i, with x=b0bar mod p and z=b mod q. The map b↦(x,z) is injective on the fixed b dyad by CRT (length ≪pq); similarly c↦(y,w). Separate own p² phases:
 A(x,z)=w_b(b/B)e_{p²}(n bbar)e_p(−n bbar²), zero on absent tuples; B(y,w) similarly. Then S=Σ A(x,z) B(y,w) e_p(−n1 xy)e_q(h z w).
Take normalized Fourier transforms in z and w independently with sign plus, yielding Atilde(x,ξ), Btilde(y,ζ). Exact inverse substitution and finite orthogonality give
 S=Σ Atilde(x,ξ) Btilde(y,ζ) e_p(−n1 xy)e_q(−hbar ξ ζ).
There is no extra scalar in this UNNORMALIZED tensor bilinear identity: two q^-1/2 inverse factors cancel q from z-orthogonality. Exact inverse lift modulo p², bbar_{p²}=b0bar_{p²}−p i b0bar_p², gives the transformed high-digit Poisson form
 Atilde(x,ξ)=q^-1/2 (unit phase) Σ_i w_b((b0+p i)/B)
                         e(i[−n x²/p+p ξ/q]).
Thus it is localized to the exact X shifted quadratic support with n0=n and width 1/U, magnitude ≤q^-1/2 O_M(U (1+U||n x²/p−p ξ/q||)^−M). Similarly for Btilde. On shells 2^s/U and 2^t/V, their squared ℓ² norms are at most X^ε B 2^-M s and X^ε C 2^-M t: at fixed x, ξ runs a permutation of a q-grid of slope p (unit q), so O(1+q2^s/U) ξ satisfy enlarged support, and U≪q. Sum x~p. Use (7) uniformly to retained widths U/2^s,V/2^t with positive lower power margins; product upper bound only improves when widths shrink. Remaining shells have arbitrarily rapid power-small ℓ² and use trivial full tensor norm. This proves
 |S_{n,m,h}| ≪_ε X^ε √(p q B C) p^(-η/2),                 (8)
with some fixed η>0, on the selected genuinely BOTH-mask generic nonzero slice. Formula (8) is a strict improvement over complete tensor Z29 at cap, NOT close to direct target after absolute m,h,t summation. No nonunit h, zero n or resonance n=md estimate claimed by this operator. h=0 and n1 unit has the corresponding unmasked shifted-support shear theorem.
 
### 3.1 Exact signed short-t completion (separate local gain)
For any fixed m and unit h mod q, the remaining t factor on a smooth nonzero signed dyadic shell of scale T'≤T≪min(p,q) is
 T_{m,h}=Σ_{t,(t,q)=1} w_t(t/T') e_p(m t)e_q(h d tbar_q).
All t units p automatically on such a shell, so extend the function e_p(m t) to the full mod-p period for this completion. Poisson modulo pq yields additive twist frequencies ℓ with Schwartz coefficient (T'/(pq)) w_hat(ℓ T'/(pq)), complete mod-p linear sum exactly p if ℓ≡−m q mod p, otherwise 0, and complete mod-q Kloosterman sum
 Σ_{t_q unit} e_q(h d tbar_q+ℓ pbar_q t_q).
Here h d unit q, so classical complete Kloosterman bound is O_ε(X^ε √q), including prime powers with unit first coefficient and CRT for general q. The retained ℓ progression has one class modulo p and O(1+q/T') effective members, with Schwartz tails summed. Thus
 |T_{m,h}| ≪ X^ε (T'/q)√q (1+q/T') ≪ X^ε √q.
The t sum may be taken outside S_{n,m,h} after h=h0 t because then S depends on h,m,n but not t. This is another genuine signed local gain (T=Z12 versus √q=Z6.5 at cap). If one now sums h completely inside this t completion, finite orthogonality returns the reciprocal-product phase mod q, so no automatic extra tensor contraction; do not conflate the two representations. The aggregate of (8) and this t bound under absolute frequency summation remains far above the direct pair target; no endpoint claim.
 
This is an unconditional local power contraction using precisely stated external BSG/product-theorem ingredients, with actual shifted high-digit supports and both genuine mask digits generically. It may suggest a way to handle correlated masks via solvable auxiliary supports alongside separate signed frequency averaging, but does not supply the required full signed pair mean.

### 3.2 Exact resonance n1=n−md=0 (separate improved bound)
The p-kernel now equals 1, so do not apply the nontrivial Weil operator. On the selected n unit p and h unit q slice, keep exact q Fourier from the previous section. Sum the x and y directions of the transformed arrays:
 AΣ(ξ)=q^-1/2 Σ_b w_b(b/B) e_{p²}(n bbar−p n bbar²)e_q(ξ b),
 BΣ(ζ) analogously.
Then S_{n,m,h}=Σ_{ξ,ζ} AΣ(ξ)BΣ(ζ)e_q(−hbar ξζ). In the benchmark p~q, B/p=Z2,C/p=Z4 both ≪p, one has
 Σ_ξ |AΣ(ξ)|²≪_ε X^ε B,  Σ_ζ |BΣ(ζ)|²≪_ε X^ε C.         (9)
Proof by exact q-Parseval. The A square is a sum over b,b' with b'≡b mod q. Write b'=b+q h0, |h0|≲B/q. The diagonal is O(B); for nonzero h0 in this range, q h0 is unit modulo p (q unit, |h0|<p). The signed smooth b-sum with the two unit conditions involves phase difference f(b)−f(b+q h0) modulo p², f(b)=n bbar−p n bbar². For each additive completion twist ℓ mod p², split b=b0+p i and sum the full p high digits. Stationary low-digit equation
 ℓ + n[−b0^-2+(b0+q h0)^-2]≡0 mod p
after clearing the two unit denominators is a nonzero polynomial of degree ≤4: distinct poles ensure nonzero, even if ℓ=0. Hence at most four stationary unit residues, each high sum has modulus ≤p. Completed sum ≤4p. Smooth completion of the b weight and its b+q h0 translate costs only X^ε (normalized finite Fourier ℓ¹ uniformly bounded by Poisson on these dyadic boxes). There are O(B/q) nonzero h0; their total is O(X^ε p B/q)=O(X^ε B). Same for C, using C/q≪p. This proof preserves exact unit masks at both b values and uses no unproved signed t-correlation. The coprimality-to-q masks may be dropped before the actual additive expansion as explained in §3, not removed from arbitrary physical data.

Thus complete q-Fourier norm √q and (9) prove the true resonance bound
 |S_{n,m,h}|≪_ε X^ε √(q B C),                              (10)
at cap Z22.5, strictly below the generic complete tensor Z29. This is local and excludes h=0 or nonunit (except when using separate methods); only one m per n resonates. Combined with the signed t completion √q, absolute summation of h with normalization 1/q and one m with normalization 1/p gives ≤X^ε q√(BC)/p≈Z16 per fixed a pair. This is still above direct target Z8; do not assert resonance fully paid from (10).

For the isolated h=0 and n1=0 intersection, the two own b,c sums separate, each bounded O(X^ε p) by the same method (single inverse phase modulo p², derivative equation ℓ−n b0^-2=0, ≤2 stationary residues). Smooth t shell is Σ_t w_t(t/T')e_p(m t), with m≡n dbar_p≠0. If q is prime (so all nonzero |t|≪q are units), its magnitude is O_J(T'(1+T'||m/p||)^−J), with exact Poisson tails. For each small m representative, n determined mod p and under |n|≤N X^ι≪p has at most one representative. Since n coefficient ≪1/N, summing all m shell tolerances yields O(X^ε p/N) for the t sum weighted over resonant n (use p/T'≥1 and the factor T'). Restoring 1/(p q) and p² bounds the combined h=0 resonance contribution by O(X^ε p²/(q N)), cap Z3 per a pair. This extra deletion is scoped to the prime q (or otherwise unmasked t shell) case; a composite q unit mask might be handled by its divisor expansion but is not needed here.
Independent mathematical AI review passed Sections 1–3.2, including selected resonance cases with the specified unit/prime conditions. The complete frequency average and general resonance branches remain open; no global bound or external peer review is claimed.
