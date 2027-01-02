# C3-568 exact principal-unit factorization, quadratic shear, and adelic tensor obstruction

**Status:** Elementary exact identities and a finite-model limitation. No step invokes an unverified preprint theorem. No new global exponent, joint mean-square bound, or nonpersistent surface result. The proof applies to the actual coprime rows in C3-568 (including composite and even p).

## 1. The genuine local group law

Let a,b,p be positive integers, p>=2, pairwise coprime. Write Q=ab+p(a+b), e=a+b+p,
x=a^{-1} mod p^2, y=b^{-1} mod p^2. Define the actual C3-568 numerator
D=x+y-p(x^2+xy+y^2) mod p^2 and R_b=(a^{-1}+(b+p)^{-1}) mod bp, with the inverses in R_b taken modulo bp. Define R_a symmetrically modulo ap. We use Theta_b=R_b/(bp), Theta_a=R_a/(ap), Omega=D/p^2 (mod 1).

The denominator Q is a unit modulo abp^j for every j>=1: modulo a,b,p its reductions are respectively bp,ap,ab. Expanding QD modulo p^2 gives QD=e. Also QR_b=e modulo bp, since Q=a(b+p)+bp; similarly QR_a=e modulo ap. These three numerators represent the **positive** common rational e/Q. For R_b one can check directly that multiplying Q[a^{-1}+(b+p)^{-1}] gives (b+p)+a mod bp.

Let W=(ab-p^2)/Q =1-p e/Q as a rational number. The exact identity
\[
W-\frac{ab}{(a+p)(b+p)}
=-\frac{p^3(a+b+p)}{Q(a+p)(b+p)}
\]
follows from (a+p)(b+p)=Q+p^2. All denominators on the right are units modulo p^3, so
\[
1-pD = \frac{a}{a+p}\frac{b}{b+p}\pmod{p^3}.
\]
This holds for every p including composites and even p. The map d↦1-pd (mod p^3) identifies Z/p^2 with the principal-unit group 1+p Z/p^3, whose operation in d-coordinates is d⊕e=d+e-pde (mod p^2). Equivalently, if u=(a+p)^{-1}=x-px^2 and v=(b+p)^{-1}=y-py^2 mod p^2, then D=u⊕v. Thus the actual local phase Omega has a 1-dimensional abelian group law, with separated a,b inputs.

The other projections are linked, not independent: (1-W)/p=e/Q represents R_b modulo bp and R_a modulo ap. In particular W modulo bp^2 determines R_b modulo bp (division is performed on the divisible numerator, with denominators units). The factorized rational ab/((a+p)(b+p)) does **not** generally represent W modulo bp^2. The factor a+p need not even be a unit modulo b (e.g. a=2,b=5,p=3). This is exactly one source of the moving denominator obstruction.

In the critical cap a≈Z^13,b≈Z^15,p≈Z^17, the displayed rational difference has ordinary real magnitude ≍p/b≈Z^2, since e≈p, Q≈pb and (a+p)(b+p)≈p^2. It vanishes modulo p^3 but is emphatically not a small real error.

## 2. Exact quadratic shear, including even p

Choose c with 2c=p modulo p^2: when p odd use c=p·2^{-1} mod p^2, and when p even use integer c=p/2. Put F(t)=t-ct^2, G(t)=t+ct^2 (mod p^2). Then on the unit inputs
\[
G(D)=F(x)+F(y)\pmod{p^2}.
\]
Indeed D≡x+y mod p. For odd p, c(D^2-(x+y)^2) vanishes modulo p^2 since c is divisible by p. For even p, x,y are odd, so D and x+y are both even. The factorization (D-x-y)(D+x+y) then shows that c(D^2-(x+y)^2) is divisible by p^2. In either case expanding yields
\[
D+c(x+y)^2=x+y-cx^2-cy^2
\]
using 2c=p modulo p^2.

For odd p, F and G are inverse bijections of Z/p^2 because c^2=0 mod p^2. This proof allows arbitrary x,y for the polynomial identity, although the physical inputs require units. Also F(x)=2(2a+p)^{-1} mod p^2 for x=a^{-1}, by inverse lifting (2 is a unit).

For even p, F is injective on all odd residues because
F(x)-F(x')=(x-x')[1-c(x+x')] and the bracket is congruent to 1 modulo p. The image is the full parity class 1-c mod 2, by cardinality. It can be extended to a permutation of Z/p^2. Similarly G is a bijection on even residues (its output is even, and the difference multiplier is 1 mod p). It too extends to a permutation. Physical x,y are odd and D even, so this is precisely the domain needed.

Write the canonical low/high digits D=r+ph, 0<=r<p. For odd p, G(D)=r+p(h+r^2/2) mod p^2, with 2^{-1} interpreted modulo p; for even p, r is even and the same formula uses integer r^2/2. Thus the shear translates each high-digit fiber at fixed low digit. In particular
\[
D_1\equiv D_2\pmod p\quad\Longrightarrow\quad G(D_1)-G(D_2)=D_1-D_2\pmod{p^2}.
\]
More generally, the high difference is translated by (r_1^2-r_2^2)/2 mod p; it depends on the two low labels and their carry, not only on the high-window separation.

For physical rows let r=D mod p=x+y mod p. Since R_b≡r mod p, write
R_b=r+p h_b mod bp. The exact remaining residue is
\[
h_b=p^{-1}(a^{-1}+p^{-1}-r)\pmod b
\]
with all inverses in this display modulo b. Similarly h_a=p^{-1}(b^{-1}+p^{-1}-r) mod a. These retain all cross-coupling. If a,b are in intervals of length <p, then at a fixed r and a there is at most one b in its interval, and conversely, since inversion is injective on unit residues. For two rows in a same-low slice, t=b_2 R_{b,1}-b_1 R_{b,2}≡r(b_2-b_1) mod p. If p is prime, a+b<p in both rows implies r≠0; hence no nontrivial b difference in that slice can give t≡0 mod p, unless the b labels agree mod p.

An exact multiplicative difference identity is also available. Let A_i=a_i b_i, B_i=(a_i+p)(b_i+p), and Δ=D_1-D_2 mod p^2. Then
\[
A_1 B_2-A_2 B_1\equiv -p\Delta(1-pD_2)^{-1} A_2 B_1\pmod{p^3}.
\]
For same low digit Δ=pη, the factor (1-pD_2)^{-1} drops out. Dividing the integer numerator difference by p gives
\[
a_1a_2(b_1-b_2)+b_1b_2(a_1-a_2)+p(a_1b_1-a_2b_2)
\equiv -p\eta\,a_2b_2(a_1+p)(b_1+p)\pmod{p^2}.
\]
For general Δ=δ+pη the right side after division has coefficient -[δ+p(η+δD_2)] modulo p^2. These are exact two-digit equations, not asserted spacing estimates.

## 3. Actual local tensor model

Let m=p^2. On three separate based spaces indexed by Z/m, consider the 0/1 tensor with entry 1 at (x,y,D(x,y)) and zero elsewhere. For odd p on the full ring, permuting the three factors by F,F,G transforms this into the cyclic addition tensor
\[
\sum_{u,v\in Z/m}e_u\otimes e_v\otimes e_{u+v}.
\]
Over a characteristic-zero field containing a primitive mth root, Fourier transforming the first two factors with the positive and the third with the negative exponent gives m^2 times the shared-label diagonal of length m. This follows by summing the two independent characters; the only nonzero entries have all three Fourier labels equal. No spectral theorem is required for this exact tensor equivalence. The Fourier inverse has denominator m. At finite places dividing m it is not an integral reversible map.

Physical a,b intervals restrict the first two residue coordinates (with local duplicate handling if an interval exceeds p^2). The coprimality (a,p)=(b,p)=1 is local; the cross-mask (a,b)=1 remains an actual two-leg restriction/selection, not a separate local map. For even p the physical unit-input tensor after the described permutations is a subset of the full addition table subject to the actual masks. This gives a precise tensor model of the local lift, not a reduction of the entire C3-568 joint phase to independence.

The central Omega window is not an ordinary additive interval after G: it is a union of high-digit intervals translated by the quadratic low-label shifts. In the same-low slice it remains a translated interval. This is the appropriate scope for any additive-convolution method; removing the low-label-dependent shifts or the Theta_b constraint is not justified.

## 4. Why a natural adelic comparison encoding is insufficient

In C3-568, at fixed p let S_p be the actual physical row set (a,b), retaining pairwise coprimality, and use J=Bp/M and N=p/K >=1. Define bin labels u=floor(ceil(J)Theta_b), v=floor(ceil(N)Omega) using representatives in [0,1), and multiplicities n_uv. For any D_tail>1 the energy
\[
E_p(D_{\mathrm{tail}})\asymp_{D_{\mathrm{tail}}}\sum_{u,v}n_{uv}^2.
\]
For the lower bound, same-bin distances are <=1/J and <=1/N. For the upper, let circular bin distance be d_u or d_v. The phase kernel is bounded by a fixed constant times (1+d_u)^(-D_tail)(1+d_v)^(-D_tail), because the distance between intervals is at least (d-1)/ceil(J) and J/ceil(J)>=1/2 (and similarly N). The sum of this product kernel over offsets is O_D(1); applying 2n_i n_j<=n_i^2+n_j^2 establishes the claimed upper bound. Thus the cap average target is average_p sum n_uv^2 <= Z^(32+o(1)), not just a support/rank lower bound.

Consider the placed **integral** tensor U=sum_{x in S_p} e_x⊗e_{u(x)}⊗e_{v(x)}, at three points. It is mutually obtainable by integral local maps from V=sum_{(u,v) occupied} e_(u,v)⊗e_u⊗e_v. In one direction map e_(u,v) to sum of e_x over the bin. In the other choose one representative e_x per occupied bin and send all other e_x to zero. Therefore every quantity monotone under integral local maps in the Adelic comparison and its Simultaneous version gives exactly the same value on U and V at all places, and every geometric functional monotone under complex restrictions does likewise.

If the two bin coordinates are placed at one point and the row label at another point at distance one, the matrix is one-hot in each row, with one column per bin. Its nonzero Smith invariant factors over Z are all 1 (subtract the representative row from the other rows of its bin and permute). Under the two-point rules in the cited sources, the global value is log(number of occupied bins) and the finite local values are identical; all prime losses are zero. The norm height is (1/2)log|S_p|. Neither these values nor the height see the multiplicities' second moment. E.g. in a relaxed occupancy model with |S_p|=Z^28 and Z^26 occupied bins, balanced occupancies give energy Z^30; concentrating all but one per bin in one bin gives order Z^56, with the same height and all those values. This is a limitation of the encoding, **not** a claimed actual Carmichael counterexample. Splitting a,b across different geometric points might preserve more arithmetic; selecting a tensor with a genuine effective comparison remains open.

A second direct test uses the cyclotomic tensor of the actual Omega phase, T_{a,b,nu}=ζ_(p^2)^(nu D(a,b)) on actual rows, zero on the cross mask. For prime p, at its ramified place in Q(ζ_(p^2)), the absolute value of ζ_(p^2)-1 is p^(-1/[p(p-1)]) (Φ_(p^2)(1+t) is Eisenstein: reduction modulo p is t^(p(p-1)), constant term p). At the cap, a+b<p, so D is a unit modulo p and the ν=1 entries attain this exact distance from the corresponding unit-mask entries; it tends to 1, not to zero. Including ν=0 makes the same obstruction persist under powers: a tensor product entry with one ν=1 and all other ν=0 still has that distance. Averaging the square of a complete cyclotomic conjugate sum for p∤ν gives the exact Ramanujan kernel 1 for D_1=D_2 mod p^2, -1/(p-1) for equal low but unequal high digits, and 0 otherwise, by subtracting all multiples of p from the full geometric sum. This is not the short actual joint (j,ν) range; conjugation by one root-field scalar also does not average those coordinates independently.

### Primary-source comparison, not a claimed application

- [Arithmetic tensor geometry (Dec 11 2026), source](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex): named theorem Planar spectral functionals and the two-error bound, and Transfer through a finite prime. The first is a lower bound on shared-index wire capacity, stable under small Frobenius error and divisible error. The finite-prime theorem explicitly requires a fixed geometrically integral parameter space, compatible generic local point and complex sheet certificates, in addition to Q/P superpolynomial (precision parameters), with P<=H<=P·poly. Our changing p, changing intervals, and modulus-p^2 or p^3 congruence provide only O(log X) bits and no such low-value uniform certificate; the real correction above is large. Treat this as a hypothesis/scale check, not an independent verification of the preprint's theorem.
- [Adelic comparison for tensors and Hodge filtrations, source](https://github.com/openai/math/blob/main/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex), named Adelic comparison theorem for tensors: P_v(T)<=H(T)+λ log F_v(T), Σ n_v(E P_v(T)-H(T))>=0. The comparison bounds expected losses by λ times log height; it is not a rank or multiplicity upper estimate without additional local structure.
- [Simultaneous adelic comparison and arithmetic tensor geometry, source](https://github.com/openai/math/blob/main/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex), named Simultaneous adelic comparison: for integral placed tensors P_{p,λ}<=H and Σ_p E[H-P_{p,λ}]<=λ h_∞(T). Local scalar maps and tensor-integral equivalence suffice for the encoding limitation above. No result from this preprint is used to establish a new C3 bound.

**Remaining task:** a uniform actual joint count in the (Theta_b,Omega) near windows, or signed estimate before the positive Cauchy step, preserving the moving b congruence and the low-label high-digit translations. The exact principal-unit/shear structure provides a possible way to reorganize this calculation, not its solution.

Verification script accompanies this note. All calculations use modular identities and exact integers; finite checks are not the asymptotic proof.

**Independent internal mathematical cross-check: scoped PASS** of the rational W identity, the odd/even shear equation, same-low invariance, the finite-place precision/coefficient caveats, and the parity image restriction for even p. It explicitly warns that the p≡2 mod 4 F map sends odd units to even residues and that (a+p)(b+p) need not be a unit at a moving b-modulus. Both points are preserved above.

**Independent verifier run** (Python -I -B, exit 0):
```text
Full-ring unit-pair shear and group checks: 2130928
Digit-shift and within-low-fiber checks: 158624
Actual row, cross-row pair, same-low pair checks: (2827, 245347, 30162)
PASS: modular and integer identities only.
```

