# Two exact low-carry local counting lemmas

Independently AI-cross-audited C3 note. Both statements audited PASS by the energy lane, with the second also audited by the review lane, including the coefficient-height and prime-power issues below. Neither statement counts occupied cells globally.

## 1. General modular inverse-power small rectangle

Fix integer d≥1 and positive exponents ρ,λ,γ with dρ+λ<2γ/3 by a fixed margin. Let S≈X^γ be positive integral, gcd(a,S)=1, and rad(S)>X^(ρ+δ) for some fixed δ>0. Let j,z vary in integer intervals of lengths O(X^ρ), O(X^λ); after integer translation their coordinates are O(X^ρ), O(X^λ). For arbitrary integer offsets b0,z0 of polynomial height, count
  (a j+b0)^d (z+z0)≡−1 (mod S).
Then the number of solutions is ≪ X^(ρ/2+ε), uniformly in the parameters.

Proof. Choose a sufficiently large fixed integer D depending only on the margin and d. Take all monomials j^i z^k, 0≤i≤dD, 0≤k≤D. Normalize the polynomial
  (a j+b0)^d(z+z0)+1
modulo S to a monic polynomial F with leading monomial j^d z (the leading coefficient a^d is a unit modulo S). All other terms have coordinatewise smaller or equal powers and strictly smaller lexicographic leading monomial. Within the rectangular monomial space, replace each j^i z^k by
  F^t j^(i−dt) z^(k−t),    t=min(floor(i/d),k).
This is a unit triangular integral basis transformation. On solution rows the new columns are divisible by S^t. The exact leading asymptotic is
  sum t=(d/3)D³+O_d(D²).
For any square evaluation minor of full rectangular size, Hadamard's inequality on the original monomials bounds its logarithm divided by log X by
  (d/2)(dρ+λ)D³+O_d(D²).
The assumed strict inequality forces every full-size evaluation determinant to vanish for large X. If fewer than this fixed number of points exist, the conclusion is automatic. Otherwise there is a nonzero integer auxiliary polynomial G of degrees ≤dD in j and ≤D in z, vanishing at all points. Its coefficients have polynomial height, by bounded-size minors of the evaluation matrix.

Factor G. Non-absolutely irreducible rational factors have only boundedly many rational points away from the intersections of their distinct conjugate components (Bezout). A vertical factor fixes j, for which z is unique modulo S and the interval length is o(S). A horizontal factor fixes z; for every prime p|S the resulting polynomial in j is nonzero modulo p, so CRT gives O_d(d^ω(rad S)) classes modulo rad(S)>X^ρ. For absolutely irreducible factors of z-degree ≥2, the weighted plane-curve determinant bound has exponent ρλ/M with M the largest monomial weight; M≥2λ gives at most X^(ρ/2+ε) points.

For a remaining z-linear factor P(j) z+Q(j), take primitive coprime integer polynomials P,Q. If P is nonconstant, integrality gives P(j)|Q(j), hence P(j) divides a fixed nonzero polynomial-height integer resultant, giving divisor-many j. If P=D0 is constant nonzero, substitute z=−Q(j)/D0 into the congruence and multiply by D0:
  (a j+b0)^d(D0 z0−Q(j))+D0≡0 (mod S).
For every prime p|S this polynomial is nonzero modulo p. If p∤D0, evaluate at the root of a j+b0; if p|D0, primitivity prevents Q from vanishing identically mod p. Thus CRT again gives divisor-many j classes modulo rad(S). This completes the proof. No assumption that S itself is squarefree is made.

## 2. Stronger fixed C3 cell with the high-digit congruence

For a normalized C3 tuple write S=b+c, Q=bc+aS, and h=ak−m; then
  hQ≡S+a (mod a²S).
Fix a,S,b0 with b=b0+a j, gcd(a,S)=1, and gcd(a,b0(S−b0))=1. Assume in the relevant dyadic ranges
  H<aS,   H/a=o(S),   B/A·H/A=o(a),   rad(S)>X^ε B/A
with fixed power margins, where a≈A,b≈B,h≈H. The third condition is essentially M<A² since H≈AM/B.

The number of actual tuples in this fixed cell (a,S,b mod a) is X^ε. Indeed write
  h=S r+aρ,   0≤ρ<S.
Reduction modulo a fixes r modulo a: r q0≡1 mod a with q0=b0(S−b0). Since H<aS there are at most two signed representatives r to consider. Reduction modulo S gives ρ b²≡−1 mod S. Write C=(r q0−1)/a. Expanding Q modulo a²,
  Q≡q0+a[S+j(S−2b0)] mod a²,
the full high-digit condition yields exactly
  q0ρ+S r(S−2b0)j+S C+S²r≡1 (mod a).
This is an affine two-dimensional lattice of determinant a in coordinates (j,ρ). Their rectangle has widths O(B/A),O(H/A), so its area is o(a). Any noncollinear triple would have the determinant of its two differences a nonzero multiple of a, impossible by the width bound. Thus all occupied points lie on one line.

If the line is vertical, b is fixed and the low congruence determines ρ modulo S, hence uniquely. Otherwise parametrize its integral points by
  j=j0+u t,  ρ=ρ0+v t,  gcd(u,v)=1, u≠0,
with t in an interval of length O(B/A). Choose j0,ρ0 from an actual point. The low congruence gives
  (a(j0+u t)+b0)^2(ρ0+v t)+1≡0 (mod S).
For each prime p|S this polynomial of degree at most three is nonzero modulo p: if p∤u, evaluate at the root of the first factor; if p|u, then p∤v and the first factor is a nonzero constant since the actual b is coprime to S. CRT modulo rad(S), longer than the t interval, gives at most 3^ω(rad S)=X^ε points. Each (j,ρ,r) determines b,h,c and then m,k uniquely from the full equality.

No prime-power lifting estimate is needed: the radical modulus already suffices. The hypothesis on the radical is essential to this proof.

## 3. Limitation

The second lemma gives subpower occupancy per fixed (a,S,b mod a), but the number of possible cells is approximately A²C, larger than the endpoint at the hard scales. Counting singleton occupied cells, or joining them over different S for fixed (a,k,b mod a), remains the missing step. The modular inverse-power determinant alone likewise counts points within a given rectangle, not the distribution of its moving center or its high digit. No global improvement is asserted.
The [symbolic Lean file](C3TerminalCarry.lean) verifies the exact Q expansion and high-digit carry identity before reduction modulo a². Both universally quantified polynomial declarations compiled under Lean 4.19.0. The modular determinant, line and CRT counting arguments are mathematical proofs rather than Lean-formalized estimates.
