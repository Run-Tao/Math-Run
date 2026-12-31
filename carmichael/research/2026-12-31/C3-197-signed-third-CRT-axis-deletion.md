# CRT single-axis deletion in the signed reciprocal-third dual sum

Independently AI-audited restricted theorem, 31 December 2026. Section 6 resolves the shifted-center limitation described historically in Section 5. This addresses the dual signed sum obtained after the signed reciprocal-third Poisson reduction. It handles all individual CRT axes and their intersections for pairwise-coprime dual labels a,b,c, including the Fejér/k endpoint widths and linear Fourier center phases. It does not bound the generic unit sector or the noncoprime dual triples.

## 1. Scales and Fourier form

Use positive pairwise-coprime a~A,b~B,c~C, with A≤B≈C and all scales polynomial in X. Let P=abc, Q=ab+bc+ca, S=a+b+c, H1=A J0, L=K A, and N≈K J0 as in the reviewed mixed-cone reduction. The signed reciprocal-third sum has common original prefactor 1/(J A), integer variables h≈H1,n'≈L, phase
 e(-Q h n'/P)
and a smooth coupled weight (including correction e(-h S/P), the evaluated k0=(n'Q+S)/P, and the endpoint factors). The sign of the bilinear phase will not matter below.

For a Fejér endpoint b0=L_e/J (use b0=1 on ordinary blocks) and a smooth k endpoint block with relative width κ=L_k/K (κ=1 on ordinary blocks), the physical h cutoff has width H_b=b0 H1, and the n' cutoff has width L_κ=κ L. Centers may depend on a,b,c, but can be chosen independently of the other physical variable. Indeed j0=h k0/n'=h Q/P+h S/(n'P), and its second summand is O(J0/(K A B))≪1; the endpoint j width b0 J≥1 absorbs this. The n' center follows from the linear condition on k0. In normalized coordinates on these blocks, the smooth amplitude has O(b0) seminorms (after retaining the small hS/P correction in the phase or its exact polynomially smooth factor; on the neighboring top ray its derivatives at the narrow coordinate scale cost at most the correction parameter, which is absorbed as discussed below). For the CRT theorem it is enough to assume the following exact weight condition: after Fourier transformation, the dual weight has the form
 b0 Ψ(H_b u/P,L_κ v/P) e(-h_c u/P-n_c v/P),
where Ψ is uniformly Schwartz in both normalized coordinates, h_c≈H1, n_c≈L. This follows for the actual smooth amplitude after absorbing e(-hS/P) into the linear h center frequency: multiply a physical h-weight by e(-h S/P) shifts u to u+S. Here S≈B, and the normalized shift S H_b/P≈b0 J0/B; this may exceed one on the adjacent ray. Equivalently center the dual u at -S rather than zero. Its absolute range is then O(U_b+S), where U_b=P/H_b. On the top ray S/U≈J0/B; to avoid an apparent loss from this shift, see the final qualification in Section 5. The pure CRT axis statement here is for the unshifted uniformly Schwartz form (in particular the balanced boxes; and neighboring blocks where J0/B is bounded). No growing shift is silently absorbed.

Set H=H1 for the present two-dimensional Poisson (not the original root frequency), U=P/H1, V=P/L, U_b=U/b0, V_κ=V/κ. The arithmetic scales U,V may be replaced by their dyadic comparables over the a,b,c box. The actual Fourier prefactor is b0²κ H1 L/P, with uniformly Schwartz amplitude normalized to size 1. For each fixed abc the exact bilinear Poisson identity is the usual finite complete sum modulo P; gcd(Q,P)=1 by pairwise coprimality.

We prove that each single axis d|uv, d∈{a,b,c}, contributes, after original normalization and summing endpoint blocks, at most
 X^epsilon [ (other two scale product)²/(J A)+K ABC/J ].
Generic gcd(uv,P)=1 is not included.

## 2. Single axis, including both Fourier center phases

Take d=a; the other cases are cyclic with the same proof. Write q=bc, s=b+c. Then gcd(q,s)=1 and gcd(a,q)=1. Consider nonzero u and arbitrary v with a|uv. Put g=gcd(a,u)>0, a0=a/g, u=g u0, v=a0 v0 (where u0≠0). On a dyadic g∼G block, u0 has length O(U_b/G), up to the usual Schwartz tails. The phase becomes
 e(-u0 v0 Qbar/q)=e(-u0 v0 overline{a s}/q),
because Q≡a s modulo q. The original v center phase contributes e(-v0 n_c/(g q)). For fixed a,b,c,g,u0, the remaining weight as a function of v0 is Schwartz at scale
 V0=V_κ G/A.
Use one-dimensional Poisson in v0. The resulting kernel is bounded by V0 times a rapidly decaying function of the distance to an integer of
 (±u0 overline{a s}±n_c/g)/q
at scale V0 (the signs do not affect the argument). More explicitly, it is a sum over integer residues z satisfying
 a s z ≡ ±u0 (mod q)
and |z±n_c/g| bounded by W q/V0 in a dyadic shell W≥1, with weight O_D(V0 W^-D). Thus |z|≪W L/G, because n_c≈L and q/V0≈κ L/G. The u center phase has modulus one and is irrelevant to this upper bound.

Write
 a s z=±u0+ell q.
Since u0 has size at most O(U_b/G) and a s≈A B,
 |ell|≪ W A B L/(q G)+ U_b/(q G).
Reduction modulo s gives a single residue class for ell because gcd(s,q)=1. For fixed u0, b,c, and dyadic G, the number of ell is therefore
 ≪1+W A²/(V G).
Indeed A B L/(q G s)≈A L/(q G)=A²/(V G), since V=P/L=a q/L. The additional U_b/(q G s)=a/(b0 H1 G s) is O(1) in the hard boxes: b0 H1≳A and s≥A. All fixed dyadic comparison factors are harmless.

For every fixed (b,c,u0,ell), the right side ±u0+ell q is a polynomial-height integer. If it is nonzero, factor it as a·s·z. Since s is fixed and nonzero, there are divisor-many choices of a,z and then divisor-many possible g|a in the block. These choices reconstruct the original u and the v0 parametrization. Negative z is harmless. If the right side is zero, z=0 and u0 is a nonzero multiple of q, so u is itself divisible by q, and a|uv forces P|uv. These exceptional terms can be counted directly: writing u0=q e, e nonzero, the number of e times the v0 range is ≪U_b Vκ/P per tuple and divisor-many g. No polynomial-zero factorization is used. This yields a negligible contribution after the final normalization. If a modulus or interval has length below one, absence of nonzero integer variables is used, not an unjustified additive +1.

For the nonzero resultant case, summing u0 and ell, then the v0 kernel magnitude, gives for each fixed b,c and each dyadic G
 ≪_epsilon X^epsilon (U_b/G) (1+W A²/(V G)) (Vκ G/A)
 =X^epsilon UV/(b0 κ A) (1+W A²/(V G)).
The W shells and Schwartz tails in u,v are summable by choosing their fixed decay orders sufficiently large. Dyadic G summation costs only X^epsilon.

For any cancelled label of scale D0 (one of A,B,C), and q the product of the other two, the identical computation gives the total axis sum
 ≪ X^epsilon [q U V/(b0 κ D0)+q U D0/(b0 κ)]
 = X^epsilon [P U V/(b0 κ D0²)+P U/(b0 κ)],
with P interpreted by its dyadic scale. Multiply by b0²κ H1 L/P and the original factor 1/(J A). Since U V=P²/(H1 L), U=P/H1, L=KA, the normalized result is
 ≪ X^epsilon b0 [q²/(J A)+K ABC/J].
Summing b0 dyadic costs O(1). This proves the stated single-axis bound with arbitrary original linear center phases and narrow positive endpoint widths, under the uniformly centered Schwartz weight qualification above.

## 3. Intersections and zero axes

For nonzero u,v, an intersection of two single axes, e.g. a b|uv, has at most X^epsilon U_b Vκ/(ab) dual label pairs, by factoring the divisibility between u and v and applying the divisor bound (empty short intervals contribute nothing). Thus its absolute normalized contribution after the same prefactors is
 ≪ X^epsilon b0 C·ABC/(J A)=X^epsilon b0 B C²/J,
or the cyclic analogous bound. This is comfortably below the endpoint in the relevant boxes. The triple intersection is even smaller. This suffices to use inclusion-exclusion for the union of single axes without introducing non-smooth exclusions inside the v0 summation.

The axes u=0 and v=0 are not bounded by their individual absolute terms. They cancel exactly by one-dimensional Poisson: for fixed abc, sum the smooth Fourier transform in v at u=0, including its center phase. This equals the corresponding physical integral over h and a sum of samples in n' at integer multiples of P. Since n'≈L>0 and L≪P, all samples vanish. The same holds for v=0 (h≈H1>0, H1≪P). Thus removing the v=0 terms from the preceding a-axis sum costs only the single overlap (u,v)=(0,0), since a|u·0 is automatic for every u; the overlap is negligible after the prefactors. The same reasoning handles zero terms in the union of axes. No false assertion of pointwise cancellation of individual Fourier terms is needed.

## 4. Balanced endpoint scale

In the balanced interval A=B=C=T³, K=T, J≈A, H1=A J0, L=KA, with J0 up to J, the main normalized term K ABC/J is T^7; the other term q²/(JA) is T^6. Thus all single CRT axes, their intersections and zero axes are controlled at the desired balanced scale for the pairwise-coprime dual triples. Inserting X^epsilon gives the usual asymptotic slack. The generic coprime u v with gcd(u v,P)=1 remains completely outside this deletion.

## 5. Qualification for the neighboring anisotropic ray

If the signed reciprocal-third correction e(-hS/P) is absent or has bounded normalized size (J0/B bounded), the same proof on A=T^(3-δ), B≈C=T³, K=T^(1+4δ/3), J=T^(3+δ/2) gives KABC/J=T^(7-δ/6) and q²/(JA)≤T^(6+δ/2). This is a strict saving in that subrange.

On the full neighboring top ray the factor e(-hS/P) shifts the dual u center by -S, while U=P/H1≈B²/J0 is smaller than S by J0/B≈T^(δ/2). The preceding axis count then needs a separate treatment of this shift because a|uv is imposed on the unshifted integer u and the width estimate for u0 may worsen if one simply uses the magnitude rather than the width. The center depends on b,c,a through S, so it cannot be removed by a fixed relabeling without changing the axis condition. The balanced theorem and the bounded J0/B subrange remain rigorous; no strict top-ray axis bound is asserted until the shifted-center count is checked.

No generic signed-third bound is proved here.

## 6. Shifted center repaired by hybrid Poisson and exact Möbius splitting

This section supplies the missing adjacent-top extension in Section 5. Instead of dropping the correction, write the exact complete bilinear phase as
 e(-Qbar (u-S)v/P),
where u is Fourier-centered at zero at scale U_b=P/(b0 H1), v at zero at scale Vκ=P/(κ L), and the smooth physical weight has size b0. The sign of S may be reversed depending on Fourier conventions; all ensuing estimates use either sign. Define the actual shifted label w=u-S. Then |w|≪U_b+S, and its width is U_b. Single CRT axes are the actual divisibilities a|w v, b|w v, c|w v. They are not replaced by divisibility of the unshifted u.

We use two exact summations and choose between them by an auxiliary divisor t. Let the cancelled label a have dyadic scale D0 (which can be A, B, or C); retain q=bc, s=b+c for the other labels. Pairwise coprimality implies gcd(q,a s)=1. For the axis a|wv with w≠0, put g=gcd(a,w), a0=a/g, w=g w0, v=a0 v0. Insert the exact Möbius identity
 1_{gcd(w0,a0)=1}=sum_{d|a0,d|w0} μ(d).
For each d write w0=d r0, t=g d|a and u=S+t r0. The phase is now
 e(-Qbar d r0 v0/q).
We estimate each Möbius term absolutely after one of the following Poisson operations. There is no non-smooth gcd exclusion left inside a Poisson sum. Although the original axis was restricted to w≠0, one may include r0=0 separately in every (a,g,d) summation: its v0 phase is identically one, and ordinary Poisson in v0 samples the physical n' at integer multiples of P/a0=gq, all outside the positive support n'≈L≪q. Hence that entire v0 sum is exactly zero, independently for each t; this is not a cancellation between the two t ranges.

### 6.1. Small t: Poisson in the short Fourier coordinate r0

For fixed a,b,c,g,d,v0, sum the actual Fourier transform
 Ŵ((S+t r0)/P, a0 v0/P) e(-Qbar d r0 v0/q)
over all r0. Poisson in this coordinate, or simply expanding the Fourier integral and applying the integer Dirac comb, samples the physical h at
 t h+a Qbar d v0≡0 (mod P).
Since t|a, this is equivalent to
 h=(a/t) h0,    h0+d Qbar v0≡0 (mod q).
Therefore
 a s h0+d v0≡0 (mod q),
or a s h0=ell q-v1 with v1=d v0. The Poisson normalization is P/t, which cancels the P^-1 prefactor of the exact complete bilinear Poisson formula down to 1/t. The center shift contributes precisely e(-S h/P), of modulus one, in the remaining physical integral; it no longer creates a short dual-coordinate shift.

The remaining n' integral, at fixed physical h, has magnitude
 ≪_D b0 Lκ (1+|v1| Lκ/(t q))^(-D),
because a0 v0/P=v1/(t q), and the physical weight has length Lκ, size O(b0), and corresponding normalized derivative bounds. On a dyadic shell W≥1 we may restrict |v1|≪W t q/Lκ. Since h>0 and h≈H1, its integer h0 has magnitude O(H1 t/D0). Thus
 |ell|≪ H1 t s/q+W t/Lκ.
Modulo s, ell has one residue class for fixed (b,c,v1). It follows that there are
 O(1+W H1 t/q)
ell choices (the last W t/(Lκ s) term is harmless since t≤a≪B, Lκ≳A, s≳A).

For fixed b,c,v1,ell the integer ell q-v1=a s h0 is positive and polynomial-height, since h0>0. Factoring determines divisor-many a,h0, then t|a and g,d with g d=t in divisor-many ways. The condition d|v1 only reduces the count. We work on a dyadic t block, so the number of v1 choices is O(W t q/Lκ): this quantity is ≥1 on the hard boxes. Multiplying by the n' integral and 1/t gives, per fixed b,c and dyadic t,
 ≪ X^epsilon b0 (q+H1 t).
The W shells have been summed with arbitrary rapid decay. This argument also applies when v1=0; the factorization remains nonzero because h0>0. If no positive h0 lies in its range, there is no term.

Use this estimate for
 t≤T0:=max(1,K D0/J0).
Then after summing b,c and multiplying the original factor 1/(J A), the contribution per dyadic block is
 ≪ X^epsilon b0 [q²/(J A)+K ABC/J],
because q times H1 t/(J A)≤K D0 q/J=K ABC/J. At the relevant hard scales T0 grows by a positive power, so the harmless max(1,.) is not an issue.

### 6.2. Large t: Poisson in v0 after dividing the resultant by d

Now keep the same Möbius term u=S+g d r0, v=a0 v0, t=g d. Put dyadic g∼G,d∼D (thus t≈GD), and fix actual d while allowing g to vary in its range. Count r0 in its absolute range
 |r0|≪(U_b+S)/(G D).
The remaining v0 Fourier weight is smooth at scale Vκ G/D0 and has the original center phase e(-v0 n_c/(g q)). Poisson in v0 therefore selects integer residues z with
 a s z≡±d r0 (mod q),   |z|≪W L/G,
with kernel size O_D(Vκ G/D0) times rapid shell decay. Write a s z=±d r0+ell q. As d|a and gcd(d,q)=1, d|ell. Divide by d:
 (a/d) s z=±r0+ell' q.
The range of ell' is bounded by
 W a s L/(D G q)+(U_b+S)/(D G q).
Reducing modulo s gives one residue class for ell' per r0, so there are
 O(1+W D0²/(V GD))
possibilities. The additional (U_b+S)/(DGqs) term is harmless as before, since b0 H1≳A.

For fixed (b,c,d,r0,ell') with nonzero right side, factor (a/d)·s·z, recovering divisor-many a/d,z, then a=d(a/d), and divisor-many g|a. The d choices in its dyadic block cost O(D), canceling the D in the r0 range. Thus per b,c and dyadic G,D the kernel sum is
 ≪ X^epsilon (U_b+S) Vκ/D0 (1+D0²/(V t)).
Here W shells are absorbed. If the right side vanishes, then z=0 and r0 is a multiple of q. For each fixed a,g,d,r0 with q|r0 the v0 phase is identically one, so the entire smooth v0 sum cancels exactly by ordinary Poisson: n' is sampled at integer multiples of P/a0=gq and its positive support n'≈L is strictly below gq. This includes r0=0. Thus no absolute zero-resultant estimate or cancellation across different t ranges is needed.

The original complete Fourier prefactor is b0²κ H1 L/P and the original signed normalization is 1/(J A). Since U_b+S≪U_b R0 with R0=1+b0 J0/B, the normalized bound per dyadic block is
 ≪ X^epsilon b0 R0 [q²/(J A)+K ABC/(J t)].
For t>T0=K D0/J0, the ratio R0/t is O(1) (indeed tends to zero by a power in the hard neighboring boxes). Explicitly D0≥A, J0≤J, and
 (1+J/B) J/(K A) ≪ T^(-1+2δ/3)
on the top ray. Thus the second summand is bounded by the desired KABC/J, while the first has much larger slack; it is at most
 (1+J/B) B^4/(J A)≪T^(6+δ)
after summing b0.

This large-t argument is why the potentially growing dual shift does not cost a power on the main term. The small-t physical Poisson in Section 6.1 handles precisely the complementary range. Neither argument replaces a shifted axis by an unshifted one.

### 6.3. Shifted zero labels and intersections

For nonzero shifted w=u-S and v, divisor splitting gives
 # {d1d2 | wv}≪ X^epsilon (U_b+S)Vκ/(d1 d2),
where d1,d2 are two distinct pairwise-coprime labels. We may use the absolute magnitude U_b+S here since w is centered at -S. The same formula with denominator P holds for the nonzero full-divisibility intersection P|wv (the individual zero-resultant rows in Section 6.2 instead cancel exactly). After original normalization these bounds become at most
 X^epsilon b0 R0 (remaining scale) ABC/(J A)
for the pair intersections and still smaller for full P divisibility. On the adjacent ray the largest former bound is ≪(1+J/B) B³/J≈T^6. The divisor-many possible Möbius labels do not change it.

At w=0 (u=S), the bilinear phase is identically one as a function of v. The sum over all integer v of the smooth Fourier transform is exactly zero, because physical n' support is positive and below P. At v=0, the sum over all integer u is likewise exactly zero because physical h support is positive and below P. Their overlap consists of one negligible Fourier term. Thus zero-axis subtraction and inclusion-exclusion are rigorous for the shifted divisibilities. In particular no absolute estimate of the potentially large full zero-axis row is used.

### 6.4. Final restricted bound

Combining the two complementary t ranges, intersections, zero axes, and dyadic endpoints gives
 ≪_epsilon X^epsilon [(1+J/B) B^4/(J A)+K ABC/J]
for the union of the three shifted CRT axes in the pairwise-coprime dual sector. At balanced scales this is O(T^(7+epsilon)). On the adjacent top ray the first summand is O(T^(6+δ+epsilon)), and the second is T^(7-δ/6+epsilon), yielding a strict saving for fixed sufficiently small δ>0.

This supersedes the earlier limitation in Section 5: the actual shifted correction has been retained and handled by exact hybrid Poisson. It remains a restricted signed-third theorem. The generic unit sector gcd((u-S)v,P)=1 and noncoprime dual triples remain unresolved. No full near-count or signed-third estimate follows.

Independent audit: PASS for the shifted hybrid Möbius/Poisson argument, including per-label zero-resultant cancellation, endpoint weights and strict adjacent scaling. External human peer review pending.
