# Physical average of the mixed E0² harmonic collision count

January 2, 2027. Proof of an aggregate improvement over the independently audited shared norm E0² complete collision count, not a bound for the actual short signed sum.

## 1. Exact sample and primitive rays

Use the notation and reciprocity identity of the independently verified [C3-521](C3-521-shared-norm-E0-square-h-reciprocity-collision.md). For actual positive coprime b,c in the B,C dyads, q=bc, s=b+c, E=s²−q≈C², S_i=s+a_i, Q_i=q+a_i s≈Q=BC, with A≤B≤C, a_i≈A, k_i≈K, unit S_i,k_i modulo E. Enlarge to all unit labels a_i,k_i in these dyads if desired; no full-k equation needed for this count. Nonzero signed harmonics n_i have |n_i|≤N and are E-units. Let
  P(a,k)=(E+k q²) inv(S−E sbar) mod E².
The complete residue collision is n₁ P(a₁,k₁)=n₂ P(a₂,k₂) mod E². Assume N²≪E², NA≪min(E,q), NK²≪E and K≲A with fixed strict power margins, as holds at the cap. Constants in dyadic bounds are fixed.

For each pair of labels there is at most one primitive signed ray (r₁,r₂) up to common sign, since the cross determinant of two harmonic pairs is 0 modulo E² and has size O(N²). Normalize one ray orientation; each pair is n_i=t r_i, 1≤|t|≲N/R where R≈max |r_i|, gcd(r₁,r₂)=1. Both r_i and t are E-units, so the primitive ray obeys the original collision. All counts below are on R dyads with 1≤R≲N.

For a primitive collision put u_i=r_i k_i, U=R K, D_n=r₁ S₂−r₂ S₁. The verified residue identities give
  u₁ S₂−u₂ S₁=E j,
  D_n≡s³ w mod E,
  w=u₁−u₂−s j,
  s w+u₁ a₂−u₂ a₁=−q j.                          (1)
Also E(−w)=u₁ Q₂−u₂ Q₁. Thus |w|≲U Q/E≈W=R K B/C. For j≠0 necessarily R≳C/K. If k₁=k₂, multiply the D_n congruence by k₁ or use gcd(k₁,E): E/g|w, g=(k₁,E), where |w|≲NK≪E/g. Therefore w=0, E|D_n, k₁|j. Then (1) gives n₁ a₂−n₂ a₁=−q (j/k₁) at the primitive ray, impossible for j≠0 by NA≪q. Hence all j≠0 collisions have k₁≠k₂. The j=0 branch and exact diagonals are already bounded by the previous note, per physical row by X^ε[A² K N/C+A K N].

## 2. Divisor and two-line recovery of label pairs from w

For fixed b,c,w, (1) restricts j to an interval of length O(U A/Q). There are O(1+U A/Q) possible integers j. For each j, v=u₁−u₂=s j+w is fixed. Each choice u₁ of size O(U) identifies u₂=u₁−v, so at most O(U) choices. Nonzero u_i each have X^{o(1)} signed divisor factorizations u_i=r_i k_i with positive k_i and nonzero r_i in the required bounds.

Now (1) fixes the exact integer u₁ a₂−u₂ a₁. The second line in (1) prescribes r₁ a₂−r₂ a₁ modulo E, because D_n=s(r₁−r₂)+r₁ a₂−r₂ a₁. This integer has magnitude O(R A)≪E; there are O(1) possible exact lifts in the full dyadic box (indeed at most one for sufficiently large X). The two linear equations in (a₁,a₂) have determinant of magnitude |r₁ r₂(k₁−k₂)|≠0. Thus the label pair is uniquely determined by those integers. Divisor factorization and bounded lift choices give at most X^ε U(1+U A/Q) primitive collisions per fixed b,c,w. Counting ray multiples multiplies this by O(N/R).

The high congruence in (1) gives an additional necessary condition independent of the selected u_i,j:
  || b³ w/E || ≲ R/C.                               (2)
Here s³≡s q≡−b³ mod E, since b E=b³+s q. Also |D_n|≲R C, which proves (2). Notice that (2) is a consequence of the exact physical norm E=b²+bc+c², not a model of a random modulus.

For w=0, (2) is automatic; directly the total (over b,c) j≠0 harmonic collision cost on the R dyad is
  ≪ X^ε Q N K(1+U A/Q).                             (3)

## 3. Actual outer discrepancy average on nonzero w

For nonzero integer |w|≲W take W at least a fixed positive constant (otherwise the nonzero branch is empty). For each positive b≈B, define f_b(c)=b³/(b²+bc+c²) on the c dyad. Its second derivative is
  f_b''(c)=6 b³ c(c+b)/(b²+bc+c²)³ ≈ B³/C⁴,
uniformly since B≤C. Let δ=min(1,c₀ R/C) with a sufficiently large fixed c₀. When δ is bounded below by a positive constant the trivial count O(QW) is enough. Otherwise apply the ordinary Erdős–Turán discrepancy inequality to the c interval and the two circle intervals of total length O(δ) around zero. For any integer H_f≥1, the second derivative estimate on Σ_{c≈C} e(h w f_b(c)) gives
  ≪ C sqrt(|h w| B³/C⁴)+sqrt(C⁴/(|h w| B³))
for h≥1; the usual trivial bound also applies. Summing the Erdős–Turán bound over b and both signs 1≤|w|≲W, and then using Σ_{h≤H_f} h^{-1/2}≪sqrt(H_f), Σ h^{-3/2}≪1, yields
  #{(b,c,w): b≈B,c≈C,0<|w|≲W, (2)}
  ≪ X^ε Q W [δ+H_f^{-1}+sqrt(H_f W B³/C⁴)+C/(B^{3/2} sqrt(W))].
The density of coprime b,c or any other actual positive masks is not invoked: dropping these after obtaining the necessary condition only enlarges this positive count.

When W B³/C⁴≤1, take H_f an integer comparable to (C⁴/(W B³))^{1/3}, at least one. Then the middle two terms are O((W B³/C⁴)^{1/3}). When the ratio is larger the trivial QW bound suffices. Define
  E_R=min(1, δ+(W B³/C⁴)^{1/3}+C/(B^{3/2} sqrt(W))).
Combining (2) with the recovery of §2 and the w=0 bound proves that the total genuine j≠0 complete collision count on the R dyad, over all actual b,c and unit labels/harmonics, is
  ≪ X^ε Q N K (1+R K A/Q) (1+W E_R),   W≈R K B/C.    (4)
If the nonzero w interval is empty, interpret its contribution as zero, not needing E_R. All constants and the signed ray orientation cost O(1). No arbitrary weight-dependent mask or moduli independent of b,c were introduced.

Independently, the fixed-label ray bound gives the same R-dyad count
  ≪ X^ε Q A² K² N/R.                               (5)
We may take the minimum of (4),(5), and add the j=0 and diagonal contributions from §1.

## 4. Exact cap arithmetic and scope

At the hard cap X=Z^{99}, exponents of (A,B,C,Q,M,K,N) are (13,15,17,32,18,5,18), where N=C²/H and H=AM/B. Write R=Z^r, 12≤r≤18 in exponent notation (a fixed dyadic constant and Fourier truncation are absorbed in X^ε). Then W=Z^{r+3}, NK=Z^{23}, R K A/Q=Z^{r−14}. The final error C/(B^{3/2}sqrt W)=Z^{−11/2−(r+3)/2} is smaller throughout than the other relevant errors. The discrepancy density δ has exponent min(0,r−17), and (W B³/C⁴)^{1/3} has exponent (r−20)/3. For r≤17, the nonzero w part of (4) after dividing by Q is therefore bounded by Z to the exponent
  L(r)=26+r+max(0,r−14)−min(17−r,(20−r)/3).
Its w=0 part (3) has exponent at most 27. The competing bound (5) has exponent 54−r. On [12,14], L is increasing and L(14)=38. On [14,73/5], min(17−r,(20−r)/3)=(20−r)/3, so L(r)=(16+7r)/3 and reaches 197/5 at r=73/5. On [73/5,18], use (5), decreasing from 197/5. The previous j=0 and diagonal terms have exponents respectively 32 and 36 per Q. Summing O(log X) dyads, the full mixed unit E collision count over the ACTUAL physical pair family is consequently
  ≪ X^ε Q Z^{197/5},                                (6)
improving the previous Q Z^{42}. The improvement is a genuine positive aggregate on the physical norm family. The corresponding formula (4)+(5) supplies a scale-parametric result, and strict inequalities persist in an open cap neighborhood with the natural exponents perturbed.

This is the complete SAME-RESIDUE collision count of the E² coefficients nP(a,k), not the signed mean at the one actual parameter. It does not constrain high digits alone, nor supply an independent additive averaging variable modulo E². Fourier weights and the real reciprocity twist were not used in the positive upper bound, so arbitrary bounded weights only preserve this collision bound, not transform it into an estimate of the signed count. The new proof exploits genuine variation of physical c through b³/E, rather than completion over a fictitious interval of moduli.

Independent mathematical AI cross-check passed all four sections, including primitive-ray uniqueness, second-derivative discrepancy, zero part, and cap optimization. This is not external peer review; no signed transfer is implied.