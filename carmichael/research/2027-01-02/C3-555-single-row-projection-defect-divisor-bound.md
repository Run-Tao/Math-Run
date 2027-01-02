# Single-row c-square projection: exact integer defect and divisor count

Jan 2. Positive arithmetic count for the independently audited single-label square-factor projection, without signed Fourier estimates. It gives one extra cap power over the known direct full count; not an endpoint or neighboring-box theorem.

Let actual positive normalized labels \(a,b,c\) be pairwise coprime with \(ab>1\), dyad scales \(A,B,C\), and positive integers \(m\asymp M,k\asymp K\). All dyadic parameters have polynomial height in X. Put \(q=bc,s=b+c\), \(D=q+a s\). In the original problem one has \(mD=a k q-s-a\). Here use only the c-square positive projection from the reviewed single-row note: weak congruence
\[
m+\bar a+\bar s\equiv0\pmod q,
\]
and congruence \(mD\equiv a k q-s-a\pmod{c^2}\). Indeed expanding the latter modulo c² gives exactly \(m-c k+\phi(a)+\bar s=0\pmod{c^2}\) as in that note; adding weak b congruence is equivalent to the compact \(m-Vk+\Psi(a)+\bar s=0\pmod{b c^2}\) condition. Weak modulo c is implied by the c² one. Therefore these are exactly the same positive projection, without requiring the original full equality.

## 1. Genuine defect, and the real short h window

The weak congruence gives the actual positive integer
\[
h_w=\frac{s(a m+1)+a}{q}.
\]
Indeed s,a are units modulo q. Then
\[
mD-(a k q-s-a)=q(m+h_w-a k).
\]
Because \(q=bc\) and gcd(b,c)=1, its divisibility by c² is exactly
\[
a k-m-h_w=c z,\qquad z\in\mathbb Z.
\tag{1}
\]
No inverse of c is canceled as a modulus; cancel the actual factor q and the actual unit b modulo c. Conversely this exact integer relation with weak h implies the projection. Thus true full rows have z=0, and no other defect is needed.

In general \(|z|\ll (AK+M+(B+C)(AM+1)/(BC)+A/(BC))/C\). For sorted \(A\le B\le C\) and the usual physical \(K\asymp M/A\) this is \(O(M/C)\): \(h_w\ll AM/B+1\ll M+1\). At the cap \(M/C=Z^1\). If the actual short \(h=a k-m\) window \(O(AM/B)\) is imposed in the enlarged count, then \(|c z|=|h-h_w|\ll AM/B+1\). In any box with \(AM/B=o(C)\) this forces z=0 and the projection becomes exactly the full equation (real masks and prime constraints remain as originally imposed). This is the exact short-h observation also obtained independently by Energy. Dropping the h window permits the genuine nonzero defects above; they are not artificial independent oscillators.

## 2. Uniform divisor count including all negative defects

By (1), the exact deformed full relation is
\[
m[(a+b)c+ab]=a k b c-b-c-a-b c^2 z.
\tag{2}
\]
Fix \(a,b,k,z\), and put \(B_0=ab\), \(L_0=a+b\), \(F_0=a^2+ab+b^2=L_0^2-B_0\). The denominator \(D=L_0 c+B_0\) must divide the right-hand polynomial in c,
\[
N(c)=a k b c-b-c-a-b c^2 z.
\]
Multiplying by \(L_0^2\) and substituting \(L_0 c\equiv-B_0\pmod D\) gives exactly the constant
\[
D\mid R_0=-[B_0^2(k L_0+b z)+L_0 F_0].
\tag{3}
\]
Expansion: the four terms yield respectively \(-k B_0^2 L_0\), \(-L_0^3\) from −b−a, \(+B_0 L_0\) from −c, and \(-b z B_0^2\); these sum to (3).

The integer \(R_0\) is NONZERO for every integer z and k, including negative defects. In fact
\[
R_0\equiv-L_0 F_0\pmod{B_0^2},
\quad \gcd(L_0 F_0,B_0)=1.
\]
Both gcd facts follow from gcd(a,b)=1: modulo a prime dividing a, \(L_0\equiv b\), \(F_0\equiv b^2\), both units, and symmetrically at primes dividing b. Since \(B_0>1\), zero is impossible. Thus no arch positivity or smallness of negative z is needed. Also D itself is positive, as all physical labels are positive. The integer \(R_0\) has polynomial height uniformly. Hence there are \(O_\epsilon(X^\epsilon)\) possible positive divisors D, each determining at most one integer \(c=(D-B_0)/L_0\). Equation (2) then determines at most one integer m. Retain all actual interval and gcd masks; ignoring additional restrictions only enlarges the upper bound.

Consequently for any integer defect range \(|z|\ll Z_{\rm def}\) produced by the real masks, the positive single-label projection has the uniform bound
\[
\mathcal N_{\rm proj}\ll_\epsilon X^\epsilon A B K(1+Z_{\rm def}).
\tag{4}
\]
Under \(A\le B\le C,\ K\asymp M/A\) and no h-short mask, take \(Z_{\rm def}=M/C\), giving \(ABK(1+M/C)\). At cap this is \(Z^{34+o(1)}\) vs single-count target Z33, just one power above. Under the genuine h-short mask in boxes with \(AM/B=o(C)\), z=0 is forced and (4) reduces to \(ABK\), the already known direct cap tie Z33. It neither improves the known cap by itself nor implies the desired uniform neighboring-box exponent. The reduced nonzero defect family is a concrete remaining arithmetic problem for this positive approach.

Permuting the squared physical factor and the other two labels gives the analogous formula with their actual scales and \(Z_{\rm def}\) from (1), not necessarily M divided by the squared factor if the remaining variable label is not the smallest. The modular nonvanishing proof remains valid whenever the product of the two fixed positive coprime labels exceeds 1.

## 3. Joint divisor target on nonzero defects (no estimate claimed)

At fixed a,b,k, equation (3) is the divisor progression
\[
D=B_0+L_0 c,\qquad D E=L_0(F_0+B_0^2 k)+b B_0^2 z,\qquad |z|\ll M/C.
\]
Here E is integral, signed if necessary. Actual \(\gcd(D,B_0)=1\), since gcd(a,b)=1 and \(D\equiv a c\pmod b,\ D\equiv b c\pmod a\) with c a unit both. Therefore for two distinct z, any common divisor of their D values divides z1−z2 (subtract the two R values and use unit \(B_0 b\)). Divisor choices across distinct z are thus almost coprime in the short z difference, but this observation alone does not bound the number of distinct z with a hit. Also any affine identity with D,E integer-coefficient affine polynomials in z satisfying this exact product identically would have one factor constant; in that case a nontrivial constant factor must divide both slope and constant, which are coprime since \(B_0\) is coprime to \(L_0 F_0\). A constant E=±1 cannot fit the physical D and ambient numerator sizes at the cap; a constant D=1 is nonphysical. This rules out a simple persistent integer-affine divisor family, not arbitrary rational affine families on arithmetic progressions, nor an arbitrary sporadic family.

A genuinely stronger estimate uniform or averaged over a,b,k for the COUNT in this short defect progression, saving its length in the critical boxes, remains open. It cannot be inferred from the pairwise gcd observation or the nonzero per-z divisor bound. Nor does counting only z=0 improve the already known direct cap tie. All statements here concern the actual positive enlarged graph, not independent short frequencies or a new proof of the endpoint.

Independent mathematical AI review passed the stated sections. No generic signed mean, global endpoint or external peer review is claimed.
