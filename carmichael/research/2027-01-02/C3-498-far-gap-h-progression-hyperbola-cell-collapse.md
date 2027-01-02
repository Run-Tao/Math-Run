# Far-gap h progression and true modular hyperbola small-cell collapse

2027-01-02. Independently reviewed restricted result. Follows §§1–9 of C3-480 (all independently FULL PASS including first fixed-label resultant and constrained large-gcd slope). C3-487 reviewed actual both-full deletion removes |Δa|≲Z10 at cap X=Z99; also reviewed actual joint near-band deletion |Δa|≲Z12, |Δk|≲Z3. These static physical masks may be imposed after deleting the actual pairs, never on an arbitrary relaxed q-only expansion as a presumed proved deletion.

## Actual progression with r=1

Use a1,a2~A, gcd(a1,a2)=1, v=a2−a1≠0, P=a1a2, t nonzero and κ=k2−k1. q=bc,s=b+c, h_i=a_i k_i−m_i, n_i=a_i²k_i+1−a_i h_i. From actual a1 h2−a2 h1=s t, choose integer particular (h1^0,h2^0) and write
 h1=h1^0+a1 j, h2=h2^0+a2 j,
where j has interval length O(M/B) since h_i≪AM/B. The actual identity q t=a1 n2−a2 n1 gives
 q t+v=P[a2 κ+h1^0−h2^0+v(k1−j)].
Here (t,P)=1 from q t≡−v mod P. Modulo |v|, h1^0−h2^0≡−s t a1bar, because a2≡a1 and a1 unit mod v, so
 t(q+a1s)≡a1³ κ mod |v|,
 equivalently t(b+a1)(c+a1)≡a1²(t+a1 κ) mod |v|.       (1)
This is the actual primitive k-gap congruence recovered directly using h progression, NOT an extra independent equation.

Set g_v=gcd(t,|v|), d=|v|/g_v; if g_v fails to divide RHS of (1) there are no tuples. Otherwise divide and invert t/g_v mod d to get genuine shifted modular hyperbola
 (b+a1)(c+a1)≡R_d mod d, bc≡−v tbar_P mod P.
Here (d,P)=1 even composite P, and R_d may be nonunit.

## Small-cell lemma, exact all-composite P

Suppose b~B,c~C, (bc,P)=1, bc≡q0 mod P, (d,P)=1. Fix one residue pair (b0,c0) mod d. Put H_b=1+B/d,H_c=1+C/d. If (H_b H_c)^2≪P by fixed power margin, there are X^ε such physical rows in that cell. All heights polynomial.

Proof. Write b=b0+dx,c=c0+dy with 0≤b0,c0<d and x,y nonnegative of scales H_b,H_c. Determinant of four rows (1,x,y,xy) is divisible by P by the congruence
 d² xy+d c0 x+d b0 y+b0 c0−q0≡0 mod P.
Replace fourth column by this expression, multiplying determinant by the unit d² modulo P. Arch bound is O(H_b² H_c²)<P. Thus rank≤3 and all points lie on an integer bilinear curve A0 xy+B0 x+C0 y+D0=0 of polynomial height (small minors of independent rows). Fewer than four points trivial. If A0≠0 and B0 C0−A0 D0≠0, factor (A0 x+C0)(A0 y+B0)=B0 C0−A0 D0 for divisor-many points. If product zero, two vertical/horizontal lines, each at most one point because the fixed physical factor and d are units modulo P and H_b,H_c<P. If A0=0, relation is an affine line. Vertical/horizontal same; oblique line: parameterize its integer points (x,y)=(x0,y0)+j(u0,w0) with nonzero primitive direction coordinates. Three distinct parameters j_i satisfying bc≡q0 mod P imply P|d² u0 w0 ∏_{i<j}(j_i−j_j), by Vandermonde determinant (replace j² column by quadratic congruence). Cancel d², a unit. Nonzero remaining absolute value ≤O(|u0 w0| min(H_b/|u0|,H_c/|w0|)^3)≤O(H_b H_c min(H_b,H_c))<P, impossible. Thus at most two in oblique line. No assumption of squarefree P or nonsingular quadratic roots.

Shifted hyperbola modulo d has ≤d τ(d) residue pairs, even nonunit RHS: for gcd(x,d)=e, ≤d/e choices x, ≤e choices y if e|R_d, so sum. At cap primitive d≳Z^10 yields H_b H_c≲Z12 and its square Z24≪P~Z26. Thus all physical rows at fixed a1,a2,t,κ are organized in at most X^ε d shifted-hyperbola cells, each carrying divisor-many actual rows. This positive cell aggregate can be worse than elementary q progression Q/P~Z6 at cap, so NOT a numerical improvement. It is a new structural sparse residue-cell encoding for far primitive gap. It does not cover all far gaps: r>1 or large gcd(t,v) may shrink d or introduce modulus overlap. Do not extrapolate from |v| alone. At fixed a1,a2,t the ordinary-mod-P sample is independent of κ; shifted product (b+a1)(c+a1) mod d selects a short interval of κ values through a linear map. Bounded residue-pair multiplicity gives no distribution of that product automatically. Genuine signed averaging across actual cells/first h progression remains to be proved.

Independent internal audit passed the small-cell collapse and actual factor-shape scope. No unrestricted endpoint claim.
