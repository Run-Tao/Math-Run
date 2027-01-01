# C3-301: Improved small-minimum aggregate for the simultaneous binary forms

This is a restricted sector of the actual shapes in C3-299, using its positive forms and primitive-lattice recovery. In particular it is not a global estimate of reduced-form class occupancy.

Use the notation \(s=b+c\asymp B,\ E=bc+as,\ D=1+ka^2,\ h=ak-m\asymp H,\ u=D-ah\) for an actual normalized positive shape, pairwise-coprime labels, \(a\asymp A\le B\) and \(H\asymp M A/B\). Work on the adjacent hard boxes with \(H\gg B\) (in fact by a power); put \(\rho=A/B\). Every nonzero lattice vector \((j,y)\) in
\[
 \Lambda_s=\{(j,y)\in\mathbb Z^2:y\equiv b j\bmod s\}
\]
has positive integer values
\[
 r=\frac{a j^2+h y^2}{s},\qquad R=\frac{E j^2+y^2}{s},
 \qquad hR=D j^2+r .
\]
The integrality and last identity follow componentwise from \(hE=Ds+a,\ E+b^2\equiv0,\ h b^2+a\equiv0\bmod s\).

## 1. Count of shapes with a short vector of small norm

Fix a,k. For \(1\le L\ll B\), the number of actual shapes in this cell admitting a nonzero \((j,y)\in\Lambda_s\) with \(1\le r\le L\) is
\[
                  O_\epsilon\!\left(X^\epsilon \rho^{-1/2}L^{3/2}\right).
\]
Overcounting vectors or choices of r is allowed, as this is an upper bound. If the norm minimum of the simultaneous F form (in any unimodular basis of this lattice) is at most L, the shape lies in the stated sector.

Indeed neither coordinate can be zero in this short sector: if y=0, coprimality of b and s forces s|j and r≥as≫B. In particular j cannot be zero: then y is a nonzero multiple of s, and \(r\ge h s\gg B\). Hence for fixed r there are \(0<|j|\le J=C\sqrt{Br/A}\) possibilities with a fixed box-dependent constant C. For fixed a,k,r,j the positive nonzero integer \(D j^2+r\) has divisor-many possible positive divisors h, since \(hR=D j^2+r\). Every integer here has polynomial height in X. Also
\[
 (h,D)=1,\qquad g=(h,r)\mid j^2.
\]
The first assertion follows from \(hE=Ds+a\) and \((D,a)=1\); the second follows by reducing \(hR=Dj^2+r\) modulo g.

Now \(r s=a j^2+h y^2\). With \(N=r/g\) this implies
\[
 y^2\equiv -a(j^2/g)\,\overline{h/g}\pmod N .
\]
The inverse exists since \((h/g,r/g)=1\), regardless of other label or conductor gcds.

For any integer C and any positive N, solutions to \(z^2\equiv C\bmod N\) occupy at most \(4^{\omega(N)}\) residue classes modulo
\[
 \Xi(N)=\prod_{p^e\parallel N}p^{\lceil e/2\rceil}\ge\sqrt N.
\]
For a prime power, if \(C=0\bmod p^e\), all roots are zero modulo \(p^{\lceil e/2\rceil}\). Otherwise its valuation must be \(2v<e\), every root has valuation v, and division by \(p^{2v}\) leaves an invertible square congruence. Such roots have at most two primitive classes at odd p and at most four at p=2; the original roots occupy at most this many classes modulo \(p^{e-v}\), hence also modulo \(p^{\lceil e/2\rceil}\). CRT gives the claim including N=1. Since \(|y|\ll\sqrt{Br/H}\), the number of y for fixed r,j,h is at most
\[
 X^\epsilon(1+ \sqrt{B g/H}).
\]
This bound does not incorrectly assume the square congruence has a unit right-hand side.

Finally sum the extra square root of the gcd over j. For each r, the divisor-many choices of h may be absorbed into \(X^\epsilon\), and \(g\mid(r,j^2)\) gives
\[
 \sum_{0<|j|\le J}\sqrt{g}\ \le
 \sum_{d\mid r}\sqrt d\,\#\{0<|j|\le J:d\mid j^2\}
 \ll_\epsilon X^\epsilon J .
\]
Indeed the divisibility \(d\mid j^2\) is equivalent to \(\Xi(d)\mid j\), with \(\Xi(d)\ge\sqrt d\). The nonzero-multiple count is at most \(2J/\Xi(d)\), with no spurious additive 1 for divisors whose module exceeds J. Thus the sum of the y-count over j and h is at most \(O_\epsilon(X^\epsilon J(1+\sqrt{B/H}))\). Under \(H\gg B\) this is \(O_\epsilon(X^\epsilon\sqrt{r/\rho})\). Sum over \(r\le L\) to obtain the stated result.

To recover at most one unordered shape from each a,k,r,j,h,y, use \(s=(a j^2+h y^2)/r\), \(E=(Ds+a)/h\), \(bc=E-as\). Positive integral roots of \(Z^2-sZ+(E-as)\) give b,c; reject all invalid choices. No unproved distribution of r or of short residue roots is used.

The natural per-(a,k) goal on the adjacent boxes is \(B\rho^{1/3}\). Hence the small-norm sector reaches the endpoint whenever
\[
                L\ll B^{2/3}\rho^{5/9}.
\]
This improves the direct enumeration of r and both short vector coordinates, which costs \(O_\epsilon(X^\epsilon B L^2/\sqrt{a h})\) and gives a smaller cutoff. The new sector count still leaves much larger minima of generic positive forms.

## 2. Uniqueness above the first-minimum threshold for arbitrary reduced bases

Let the simultaneous positive definite integral F matrix in any lattice basis have the expression from C3-299:
\[
 F=(a j^\top j+h y^\top y)/s,\qquad \det F=a h
\]
where now j,y are two row vectors of that basis and \(|\det[j;y]|=s\). Both j and y are primitive: the projection of \(\Lambda_s\) onto its first coordinate is all of \(\mathbb Z\), and its projection onto its second coordinate also is all of \(\mathbb Z\), using \((b,s)=1\). This assertion is about each row's coordinate gcd in a lattice basis, not every individual lattice vector being primitive in the ambient plane.

In the natural basis the F entries are \(h b-u,\ h c-u,\ -u\). Since \((h,u)=1\) follows from \(hbc-u(b+c)=a\) and \((u,a)=1\), and \((b,c)=1\), their content is 1. Unimodular basis changes preserve this content. The Smith form of F is therefore \(\operatorname{diag}(1,ah)\).

Assume F is any reduced integral positive binary-form matrix: write the diagonal entries \(r\le R_f\) and off-diagonal t with \(|2t|\le r\). Then \(\det F\ge3rR_f/4\), so
\[
 \operatorname{tr}F\le2R_f\le \frac83 ah/r,\qquad
 \|y\|^2\le \frac{s}{h}\operatorname{tr}F\le\frac83 s a/r,\qquad
 \|j\|^2\le\frac83 s h/r.
\]
Fix a uniform constant \(C_s\) with every eligible \(s\le C_s B\). If \(r>(8/3)C_s B\), the norms satisfy \(\|y\|^2<a,\ \|j\|^2<h\) for every such shape represented by F, with no assumption that the reduced diagonals are comparable.

For fixed a,F, the integer h is determined by \(\det F/a\). The primitive perpendicular vector \(v=(y_2,-y_1)^\top\) is in the matrix kernel of F modulo a, since \(Fv=\pm a j^\top\). The Smith form implies that modulo a this kernel is an invertible coordinate transform of a single coordinate ray. Thus for any two actual primitive vectors v,v' arising from the same fixed a,F, their determinant is divisible by a and has absolute value at most \(\|v\|\|v'\|<a\); it is zero. Primitivity now implies \(v'=\pm v\), hence y is determined up to sign. Then \(j^\top=\pm Fv/a\) too. The corresponding rows determine s by \(|\det[j;y]|\). Since j is primitive, a Bézout combination of \(y_i\equiv b j_i\bmod s\) determines b modulo s, and \(0<b<s\) fixes it. Sign choices of the rows may interchange b and c. The remaining D,k,m follow from E and the exact core. This proves at most one unordered actual shape for fixed a,F under the stated lower bound on the *first* reduced diagonal, regardless of imbalance between the diagonals or whether a,h are squarefree.

For comparison, the previous balanced-basis argument instead required a uniform upper bound on both diagonals by \(O(\sqrt{ah})\). Our sufficient first-minimum condition still does not count the occupied F matrices. The intermediate range above the small-norm cutoff but below a constant multiple of B, and the number of large-minimum occupied form classes, remain unestimated at the endpoint.

## Independent audit

The arithmetic reviewer independently passed the norm-divisor identity, nonunit square-root compression (including 2), averaging over nonzero j, exact shape recovery and cutoff. The coordinator independently checked the proof, including the unrestricted reduced-basis uniqueness argument. This proves the stated restricted sector and does not count the remaining generic form classes or establish a new global exponent.

## Further uniform multiplicity for any reduced F

For fixed a,F, let Λ be the integer preimage of ker(F mod a). The primitive Smith form diag(1,ah) gives [Z²:Λ]=a. Every actual perpendicular row v from Section 2 is primitive in Z², lies in Λ, and has squared length O(Ba/r). Count its unoriented directions in this disk. If there is only one direction, there are at most two primitive vectors. Otherwise choose primitive representatives of the directions in an open half-plane, sorted by angle (choose its boundary to avoid the finitely many directions). Consecutive distinct representatives span a triangle with vertex at the origin and area at least a/2 since their determinant is a nonzero multiple of the lattice index. These triangles have disjoint interiors and lie in the disk. The total area is O(Ba/r), so the direction count is O(1+B/r). Each direction determines the primitive perpendicular row up to sign and recovers the entire actual shape as in Section 2. Consequently the actual shape multiplicity for fixed a,F is O(1+B/r), for every reduced form, and in particular O(1) as soon as r is comparable to B. This still leaves counting which reduced F are occupied.

The arithmetic reviewer supplied the primitive-direction lattice estimate, the inspiration reviewer verified it in the simultaneous form chart, and the coordinator independently checked the index and area argument. No global bound follows solely from this multiplicity.
