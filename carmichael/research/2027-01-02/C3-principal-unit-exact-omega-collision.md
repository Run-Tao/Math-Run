# Limits of the principal-unit reduction; exact-collision hyperbola estimate

Internally cross-checked follow-up research note (not a peer-reviewed paper). This is a follow-up mathematical proof concerning C3-568, January 2, 2027. It neither bounds the full two-dimensional energy nor improves the global exponent. Throughout \(a\asymp A,\ b\asymp B,\ p\asymp C\) are positive pairwise coprime in each row, \(A\le B\le C,\ B\ll p\), with dyadic lengths much smaller than \(p^2\). Cross-row coprimality is not assumed. Write \(P=ab,\ \sigma=a+b,\ S=\sigma+p,\ Q=P+p\sigma\).

## 1. Principal-unit shear without parity assumptions

Let \(D\equiv S/Q\bmod p^2\), \(\Omega=D/p^2\bmod1\). All inverses below exist with the actual masks. Put \(\widetilde D=D+pD^2\bmod p^2\). Since \(D\equiv \sigma/P\bmod p\),
\[
 \widetilde D\equiv(\sigma+p)/P\bmod p^2,\qquad
 1+p\widetilde D\equiv (1+p/a)(1+p/b)\bmod p^3.
\]
The shear \(D\mapsto D+pD^2\) is a permutation modulo every \(p^2\), since differences acquire the factor \(1+p(D+D')\), a unit. Thus **exact** equality of \(D\) values is equivalent to equality of the principal-unit products. It requires no oddness or prime hypothesis. If \(D_1-D_2\) is a multiple of \(p\), the shear preserves that high-digit difference modulo \(p^2\); not so for different low digits in general.

For the common carry, take \(0\le R<p\), \(R\equiv \sigma/P\bmod p\), \(j=(RP-\sigma)/p\in\mathbb Z\). Then \(p j\equiv-a\bmod b,\ p j\equiv-b\bmod a\), so \(j\) is a unit modulo \(ab\). Let \(D=R+p q\bmod p^2\), and write the weak numerators \(R+p k_b\bmod bp,\ R+p k_a\bmod ap\). Exact congruences:
\[
 j(pR+p^2 k_b-1)\equiv -1\bmod b,\quad
 j(pR+p^2 k_a-1)\equiv -1\bmod a,\quad
 q\equiv -R^2+(1-j)/P\bmod p.
\]
These follow by multiplication of the reviewed weak congruences and by expanding \(QD\equiv S\bmod p^2\); they are alternative formulations of the same conditions.

## 2. Exact moving-denominator quotient determines both high digits

From the complementary identity of the previous note, the weak high digits satisfy
\[
 H=\frac{S-Q R-pP q}{p^2}\in\mathbb Z,\qquad
 a k_b+b k_a\equiv H\bmod P.
\]
Indeed \(H=(S-QD)/p^2+q(a+b)\); multiplying the exact triangle identity by \(ab\) gives the displayed integer. Since \((a,b)=1\), the two classes \(k_b\bmod b,k_a\bmod a\) are determined uniquely by \(D\) and the physical row. The exact near-pair problem can therefore be posed as a quotient hitting the sparse two-offset progression
\[
 H\equiv a\lfloor bx_0\rfloor+b\lfloor ay_0\rfloor+a s_b+b s_a\bmod ab
\]
with the exact window restrictions from the preceding complementary weak-phase note, and with actual \(D\) and \(q\). Bounding the quotient in an ordinary real interval discards the progression sparsity and is not sufficient.

A sharper **exact** first-coordinate fiber statement illustrates the usefulness of high digits. At fixed \(p\), the coarsened angle \(p x_b\in\mathbb R/\mathbb Z\) has denominator in lowest terms \(b/(b,a+p)\). If it equals the angle of another actual row, that denominator divides \(b'\); there are \(O((b,a+p))\) \(b'\)'s. For any such \(b'\), the numerator modulo \(b'\) fixes \(a'\bmod b'\) via the weak congruence; there are \(O(1)\) possibilities since \(A\ll B\). Average \(\sum_{b\sim B}(b,a+p)\ll B\,\tau(a+p)\), by divisor expansion (divisors exceeding \(O(B)\) produce no multiples). Exact coarsened-angle pair count, including the diagonal, is therefore \(O_\epsilon(X^\epsilon AB)\) at each \(p\). This does not bound a real near-window: at the benchmark \(p/J=Z^3\) and the coarsened real window already crosses many whole periods.

## 3. Actual exact-\(\Omega\) pair energy: a modular-hyperbola bound

**Proposition.** Under the scale assumptions above, for every fixed \(p\), the number of ordered actual pairs with \(\Omega_1=\Omega_2\) is
\[
 \ll_\epsilon X^\epsilon\{AB+A^2(1+B/\sqrt p)\}.
 \tag{1}
\]
No claim for \(\Omega\) near but unequal follows automatically.

To prove this, write \(f(u)=(1+p/u)^{-1}\bmod p^3\), with \(u\) a \(p\)-unit, and regard \(f\) as a map on residues modulo \(p^2\). It is injective there by cancellation of the actual factor \(p\); exact collisions give \(f(a_1)f(b_1)=f(a_2)f(b_2)\). If \(a_1=a_2\), then \(b_1\equiv b_2\bmod p^2\), whence \(b_1=b_2\) in these intervals: only \(O(AB)\) pairs.

For fixed distinct \(a_1,a_2\), set the residue
\[
 c\equiv (a_2-a_1)/(a_1(a_2+p))\bmod p^2 .
\]
By comparing \(f(a_2)/f(a_1)\) with \(f(b_1)/f(b_2)\) (or directly comparing principal-unit ratios with the inverse orientation),
\[
 b_1-b_2\equiv c\, b_2(b_1+p)\bmod p^2 .
\]
This uses the identity \(f(v)/f(u)=1+p(v-u)/(u(v+p))\bmod p^3\). Put \(g=(c,p^2)=(a_2-a_1,p^2)\), \(q_0=p^2/g\), \(h=(b_1-b_2)/g\), \(U=(c/g)^{-1}\bmod q_0\). For sufficiently large \(p\), \(|a_2-a_1|\ll A\ll p\) with fixed constants, so \(g<p^2\). Bounded exceptional \(p\) are absorbed by constants; no assumption \(g\le p\) is needed. Dividing the congruence by the genuine integer \(g\) gives
\[
 b_2(b_1+p)\equiv Uh\bmod q_0.
\]
Let \(T=\lceil\max(1,\sqrt p/g)\rceil\). Elementary Dirichlet pigeonhole gives \(1\le \ell\le T\) and integer \(\beta\equiv \ell U\bmod q_0\) with \(|\beta|\le q_0/T\). No need that \(\ell\) is a unit. Multiplying produces the exact integer equation
\[
 L b_1b_2+Lp b_2-\beta(b_1-b_2)=p^2 z,\qquad L=\ell g .
\]
Since \(B\ll p\),
\[
 |z|\ll g T B/p+B/(gT)\ll B/\sqrt p+gB/p .
\]
For fixed such integer \(z\), factor:
\[
 (L b_1+Lp+\beta)(L b_2-\beta)= L p^2 z-Lp\beta-\beta^2.
\]
If the RHS is nonzero, the number of integer factor pairs is \(X^{o(1)}\) by the divisor bound, and both \(b\)'s recovered uniquely from them. If it vanishes, one factor is zero, fixing one of the \(b\)'s. For that fixed \(b\), the other is unique modulo \(p^2\) by injectivity of \(f\) and the original genuine pair relation. Thus all \(z\)'s cost \(\ll_\epsilon X^\epsilon(1+B/\sqrt p+g B/p)\). This also accounts for the \(\ell,\beta\) choice, made uniquely for the fixed \(a\)-pair if desired.

Finally average over the ordered distinct \(a\)'s: \(\sum (a_2-a_1,p^2)\ll A^2\tau(p^2)\), since \(0<|a_2-a_1|\ll A\) and each divisor class has only \(O(A/d)\) nonzero multiples. This proves (1) with an extra \(X^\epsilon\) absorbing the divisor factor. At the benchmark \(A=Z^{13},B=Z^{15},p\asymp Z^{17}\), (1) is \(Z^{32.5+o(1)}\) per \(p\), or \(Z^{49.5+o(1)}\) total. The desired *joint near* target is \(Z^{32}\) per \(p\) on average. An additional saving of even \(Z^{1/2}\) in (1) would only reach that target for exact square-phase collisions, not for all \(|D_1-D_2|_{\bmod p^2}\ll pK\) (a far wider band). The proof is consequently not a closing estimate.

## 4. Rigorous no-go for projections discarding exact weak coherence

This is an information-loss diagnostic, **not a counterexample to the actual energy**. Keep the true physical dyads and unit masks, and for every row its actual \(D,\Omega,R\), hence retaining the full principal-unit and shear identities and actual low-digit arithmetic. Instead of its true weak phase, choose the substitute
\[
 \widetilde x_b=(R+p k)/(pb)\bmod1,\qquad
 k=\operatorname{nearestint}(b\Omega-R/p)
\]
for a representative \(\Omega\in[0,1)\). It lies exactly in the permissible moving grid at the correct low digit, and differs from \(\Omega\) by at most \(1/(2b)\). Thus even the original low residue equations \(t\equiv b'R_1-bR_2\bmod p,\ d\equiv R_1-R_2\bmod p\) remain true. One can also choose a substitute second weak angle \(\widetilde x_a=(R+p\ell)/(pa)\) nearest to \(S/(abp^2)-2\Omega\). It has its correct grid and low digit too, and the triangle identity holds with error \(O(1/A+1/B)\). At the strict cap this is much smaller than the \(1/N\) target width, although it is not exact.

Partition the circle \(\Omega\) into \(O(J)\) arcs of width \(O(1/J)\). For every pair of rows in an arc, \(\|\Delta\widetilde x_b\|\ll 1/J+1/B\) and \(\|\Delta\Omega\|\ll1/J\). At the benchmark \(B\gg J\ge N\), these pairs have energy weight uniformly bounded below by a positive constant for any fixed decay exponent. By Cauchy their number is at least the squared row mass divided by \(O(J)\). There are \(\gg AB X^{-o(1)}\) actual coprime labels for each \(p\) at this benchmark: take \(a,b\) prime in their disjoint dyads, excluding prime divisors of \(p\); the prime number theorem supplies the stated abundance, and there are \(O(\log p)\) excluded primes. Hence the modified energy is \(\ge Z^{42-o(1)}\) per \(p\) and \(\ge Z^{59-o(1)}\) total, ten aggregate powers above \(Z^{49}\).

This proves that retaining every true \(\Omega\), its exact principal-unit law, physical label masks, correct low-\(p\) congruences, and even correct denominator grids with an approximate archimedean triangle identity is logically insufficient. The artificial model deliberately violates the *exact* modular weak congruences on the smaller physical factors. Exact triangle plus the two grids would force the original high digit classes uniquely by §2; it cannot be imposed in the countermodel. No failure of the true C3-568 target or the full conjecture is shown. A successful argument must exploit the exact quotient progression/mod-\(a,b\) inverses in addition to the \(p^2\) group, rather than assume free independence or equidistribution of two marginals.

## 5. Review and verification

The exact-collision hyperbola theorem (including orientation, composite \(p\), zero factor and averaged gcd endpoint) has independent internal AI audit from the root and Antigravity reviewer. The no-go with exact group and low digits was independently checked in principle; it applies to the explicitly modified phases only. The common carry and quotient identities are elementary, and the exact finite arithmetic checks in the accompanying script are not proofs of asymptotic bounds. No Lean proof, no external human peer review, and no general near-window theorem are claimed.

