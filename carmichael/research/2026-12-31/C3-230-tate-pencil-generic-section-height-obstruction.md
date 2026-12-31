Independent AI cross-audit: passed. Root verified the explicit rational surface, fiber valuations, Shioda–Tate rank, component correction/height argument, and Galois invariance. This is a generic rational-function-field statement for fixed m,k, not a specialized rank theorem or a counting bound.

# Exact Tate/Hesse pencil: generic Mordell-Weil group and a torsion-height obstruction

Internal algebraic-geometric theorem, December 31, 2026. It concerns the exact e=0 normalized Korselt equation and a pencil with m,k fixed as positive constants. It computes the generic elliptic-curve group over the rational function field in H, and rigorously rules out certain uniform rational section/height-descent mechanisms. It makes no claim about the ranks of the specialized rational elliptic curves at integer H, nor about their number of integral points, nor a new C3 counting bound.

## 1. Exact arithmetic origin and the two curves

Start from positive normalized integers a,b,c,m,k satisfying the exact equation
    m(ab+bc+ca)+a+b+c = k abc.
Put h_a=ka−m, h_b=kb−m, h_c=kc−m. These are positive on the physical branch by the original equation and its symmetric rearrangements. Let
    S=a+b+c, H=h_a+h_b+h_c=kS−3m, P=h_a h_b h_c,
    D0=m²+k, C0=2m³+3mk, D=3m²+4k.
Direct expansion of the h-product and use of the Korselt equation give
    P=D0 H+C0.
The exact identity
    4D0³−C0²=D k²>0
follows by expansion. Fix positive rational (in particular positive integer) m,k from now on and regard H as an indeterminate, P=P(H)=D0 H+C0.

Consider the Tate cubic over Q(H)
    E_H: y²+H x y+P y=x³.
Its rational point T=(0,0) has exact order three: its tangent y=0 meets the cubic three times at T, and T differs from the point at infinity O. The inverse is (x,−y−Hx−P), so −T=(0,−P). The cubic is generically nonsingular as verified below.

Put alpha=(m+sqrt(−D))/2, beta=(m−sqrt(−D))/2. These satisfy
    alpha+beta=m, alpha beta=D0, alpha³+beta³=−C0,
    alpha³−beta³=−k sqrt(−D).
They are algebraic integers for integral m,k, being roots of x²−mx+D0. The field L=Q(sqrt(−D)) is a genuine quadratic extension for m,k>0. The distinguished point
    Q0=(−D0,alpha³)
is a section of E_H over L(H), since at x=−D0 the coefficient Hx+P=C0 and alpha³ solves y²+C0 y=−D0³. Its conjugate is (−D0,beta³)=−Q0. Completing the square on E gives 2y+Hx+P=−k sqrt(−D) for Q0, exhibiting it as an anti-invariant quadratic-twist point.

The Hesse cover is
    u³+v³+P z³−H u v z=0.
For z≠0 the map to the Tate curve is x=−uv/z², y=u³/z³, as the cube identity gives y+Hx+P=−v³/z³. The degree-three map sends the actual point (u:v:z)=(alpha:beta:1) to Q0. At z=0 the three cube-root choices are the points above O. A useful explicit alternative equation is obtained by putting s=u+v,t=u−v,w=3s+Hz, and G=H³−27P. Expanding u³+v³ and uv yields
    27 w t²=−w(w−3Hz)²+4G z³.
On w≠0, coordinates X=z/w,Y=t/w satisfy 27Y²=−(1−3HX)²+4G X³. For the actual quadratic point w=H+3m=kS, X=1/(kS), Y=sqrt(−D)/(kS). The corresponding Weierstrass x-scale G/w is not reduced in the hard region: indeed
    G=k² S(k S²−9m S−27)
by substituting the original h relation, so G/w=k(k S²−9m S−27). The apparent divisor condition w|G is automatic there; it is not a new count. The small inverse coordinate X is a change of elliptic-curve model, not a height descent on the original equation.

## 2. Exact singular fibers and geometric Mordell-Weil rank

We work initially over algebraically closed characteristic zero. The invariants of the above Tate model are
    c4=H(H³−24P),  Delta_E=P³ G,  G=H³−27P.
The polynomial P has one simple root H_0=−C0/D0, with H_0≠0. At that root G=H_0³≠0 and c4=H_0^4≠0. The polynomial G=H³−27D0 H−27C0 has three distinct roots, its cubic discriminant being
    27³(4D0³−C0²)=27³ D k²≠0.
None is the root of P. At any root of G we have H³=27P with H,P≠0, hence c4=3HP≠0. All finite roots therefore give multiplicative reduction in their displayed integral Weierstrass models; the model is locally minimal because c4 is a unit at each bad place. The local discriminant valuations give one I_3 fiber at P=0 and three I_1 fibers at G=0. All other finite fibers are smooth.

For infinity write t=1/H and use x=t^(−2)X, y=t^(−3)Y. The resulting integral local coefficients are a_1'=1, a_3'=D0 t²+C0 t³, all other a_i zero. The discriminant is
    (D0 t²+C0 t³)³ [1−27(D0 t²+C0 t³)]
of order exactly 6, because D0>0. Its c4 is a unit. Thus the model is minimal at infinity and the fiber is I_6. These are all singular fibers, with Kodaira configuration I_6 + I_3 + I_1 + I_1 + I_1. The minimal desingularization is the relatively minimal elliptic surface with its section O; for a unit c4, multiplicative reduction of discriminant valuation n gives type I_n (see Schütt–Shioda §4.3).

The total surface is rational: on the dense open set y(x+D0)≠0 the equation is uniquely equivalent to
    H=(x³−y²−C0 y)/(y(x+D0)),
so its function field is the rational function field in x,y. Hence its smooth projective resolution is a rational surface. The Euler number from the above five fibers is 6+3+1+1+1=12. For a complex rational elliptic surface this means b_2=10 and Picard number rho=10 (b_1=b_3=0 and all H² is algebraic). Equivalently its arithmetic genus parameter χ(O_S) is one.

Apply the Shioda-Tate formula:
    rho = 2 + Σ_v (number of fiber components−1) + rank E(C(H)).
Here only I_3 and I_6 are reducible, giving
    rank E(C(H))=10−2−2−5=1.
No other reducible fiber has been omitted. This computation is uniform for every positive rational m,k; the displayed nonzero discriminant guarantees no exceptional degeneration among these pencils.

## 3. Exact torsion and the geometric generator

We include a direct height argument so that neither a torsion classification table nor a specialization claim is needed. For a nonzero section R, the geometric Shioda height is
    <R,R>=2+2(R·O)−contr_{I_3}(R)−contr_{I_6}(R),
using χ=1. For a section on component j of an I_n fiber the correction is j(n−j)/n, with j=0 the identity component. Thus possible corrections are
    I_3: 0,2/3;
    I_6: 0,5/6,4/3,3/2.
The three I_1 fibers give zero correction. Distinct sections R,O have nonnegative intersection number.

If R is nonzero torsion, the height is zero. Since the maximal sum of corrections is 13/6, this forces R·O=0 and correction sum exactly 2. The only possibility is correction 2/3 at I_3 and 4/3 at I_6. In particular every nonzero torsion section meets the nonidentity component of I_3. The component specialization map at I_3 is a group homomorphism into Z/3Z (the component group over the algebraic closure), hence injective on torsion. As T has exact order 3, the entire geometric torsion subgroup is Z/3Z generated by T.

The section Q0 has x=−D0≠0, so differs from both nonzero torsion points and is not torsion. At the I_3 fiber it has nonsingular finite specialization, as that fiber's only node is (0,0). Thus its component is the identity component there. In the minimal local coordinates at infinity, Q0 is X=−D0 t²,Y=alpha³ t³. It specializes to the nodal point (0,0) of Y²+XY=X³ (the two distinct tangents are Y=0 and Y+X=0). Consequently it meets a nonidentity component of the resolved I_6 fiber: the identity component's smooth points map to the nonsingular part of the Weierstrass nodal cubic; the points mapping to its node on that component are precisely its intersections with the exceptional components, and a section meets the smooth locus of a multiplicity-one fiber. At every finite place and infinity the section remains in the finite Weierstrass chart, so Q0·O=0.

It follows that Q0 has positive height strictly less than 2. In fact every positive geometric height is at least 1/2: inspect the correction possibilities above when R·O=0, and if R·O≥1 the height is at least 4−13/6>1/2. Thus Q0 cannot be a nontrivial integer multiple of a section modulo torsion, since a multiple by |n|≥2 of a non-torsion section would have height at least 4·(1/2)=2. Hence Q0 is a primitive geometric generator of the rank-one group modulo torsion.

For exact height one may also use the standard determinant relation of Mordell-Weil lattices. NS of a smooth complex rational surface is unimodular, the trivial lattice here has absolute discriminant 3·6=18 (span of O and fiber has determinant −1, plus A_2 and A_5), and torsion order is 3. Shioda's determinant formula gives the rank-one Mordell-Weil lattice discriminant 3²/18=1/2. Since Q0 is primitive, its geometric height is exactly 1/2; it therefore meets component j=3 of I_6 (correction 3/2). The primitive-generator proof above already suffices without this additional formula.

All the sections just found are defined over algebraic constants, and the rank over Qbar(H) is bounded by that over C(H). Since Q0, T generate the full group over C(H) and are defined over Qbar(H), we have in particular
    E(Qbar(H)) = Z Q0 ⊕ (Z/3Z) T.

References for the standard surface facts used here: T. Shioda, On the Mordell-Weil lattices, Commentarii Mathematici Universitatis Sancti Pauli 39 (1990), 211–240 (original height/lattice theory); M. Schütt and T. Shioda, Elliptic Surfaces, Advanced Studies in Pure Mathematics 60 (2010), 51–160, primary author preprint https://arxiv.org/abs/0907.0298, especially §4.3 (multiplicative fibers), Corollary 6.13 (Shioda-Tate formula), Lemmas 7.3–7.4 (component groups and specialization homomorphism), §§11.6/11.8 and Table 4 (height formula and corrections), and §11.10 equation (22) (lattice discriminant relation). All fiber calculations and applications to this specific pencil are explicit above.

## 4. No rational generic section, and exact meaning for the h-cubic

The nontrivial automorphism of L/Q sends Q0 exactly to −Q0, as noted in Section 1; T is rational. Extend this automorphism to Qbar. On the free geometric rank-one group it acts by −1. A section defined over Q(H) must be fixed, so its free coefficient is zero. Since all torsion is rational, the exact generic group is
    E(Q(H)) = {O,T,−T} ≅ Z/3Z.
More precisely all geometric sections are defined over L(H), and E(L(H))=Z Q0⊕Z/3Z.

This is directly an obstruction on the original h-factor pencil, not just on an auxiliary curve. Its projective cubic fiber is
    h_1 h_2(H z−h_1−h_2)=P z³.
For z≠0 write h_3/z=H−h_1/z−h_2/z. A triple with all h_i/z nonzero maps to the Tate curve by
    x=−h_1 h_2/z², y=h_1² h_2/z³.
The substitution follows from H=h_1/z+h_2/z+h_3/z and P=h_1h_2h_3/z³; conversely when x,y≠0
    h_1/z=−y/x, h_2/z=x²/y, h_3/z=−P/x.
The inverse equality of the sum is exactly the elliptic equation divided by xy. The three points at infinity of the projective h-cubic are rational and correspond under the birational transformation to O,T,−T. Therefore for fixed m,k and free indeterminate H there is *no* affine all-nonzero triple of rational functions h_1(H),h_2(H),h_3(H) with sum H and product P(H). In particular there cannot be a polynomial solution family of that type. This does not forbid rational multisections after a nontrivial base change, and says nothing about existence or rank of rational points on fibers at particular integer H. The original full surface is rational (indeed one may solve h_3=(D0(h_1+h_2)+C0)/(h_1h_2−D0) on a dense open set), so this is a specifically one-parameter-section obstruction.

Over algebraic constants the rank-one calculation also limits the free coefficient of sections whose x,y coordinates are polynomials in H of degrees at most 2,3: such sections are disjoint from O even at infinity in minimal local coordinates, hence have geometric height at most 2, forcing free coefficient in {−2,−1,0,1,2} since h(Q0)=1/2. Over Q the earlier rank-zero assertion is stronger. No classification of arbitrary specialized heights is inferred.

## 5. Arithmetic height obstruction to a torsion translation

Finally consider an actual specialized integer tuple, with positive h_i of comparable order M (balanced hard chart) and gcd(m,k)=1. Thus D0≈M², P≈M³, alpha,beta of magnitude sqrt(D0)≈M. This is a separate elementary arithmetic height assertion for the specialized quadratic point Q0, not the geometric height over the free pencil.

The line through T=(0,0) and Q0 has slope alpha³/(−D0). Its third intersection with E has x-coordinate −P y(Q0)/x(Q0)², by Vieta after substituting the line; negating that point gives Q0+T with the same x. Hence
    x(Q0+T)=−P alpha/ beta²,
    x(Q0−T)=−P beta/ alpha²
(the second also follows by conjugation and the elliptic inverse). In L=Q(sqrt(−D)), the principal ideals (alpha),(beta) of the ring of integers are coprime: any common prime ideal divides their sum m and product D0=m²+k, impossible when gcd(m,k)=1. Likewise gcd(P,D0)=1 as rational integers: P≡C0=m(2D0+k)≡mk mod D0, and both m,k are coprime to D0. Thus the ideal denominator of x(Q0+T) is exactly (beta)², with absolute norm D0²; no cancellation is possible. The conjugate has the symmetric denominator.

Use the usual absolute multiplicative Weil height of an algebraic number in a quadratic field: the nonarchimedean factor is the square root of the norm of its denominator ideal and the archimedean factor is the geometric mean over the two embeddings of max(1,|x|). Here both embeddings have the same complex absolute value |P alpha/beta²|=P/sqrt(D0). On the stated hard scale this is >1, so
    H_abs(x(Q0±T))=D0(P/sqrt(D0))=P sqrt(D0)≈M⁴,
whereas H_abs(x(Q0))=D0≈M² (x rational integral). Thus translating by either nontrivial rational 3-torsion point increases this actual arithmetic x-height by a power, rather than yielding a descending parameter of comparable positive integer height. The cyclic alternatives in the Hesse cover likewise require the corresponding torsion translate (permuting the z coordinate needs a cube-root scaling). These statements do not exclude arbitrary non-torsion translations or other descent mechanisms, but this simplest one demonstrably goes in the wrong direction in the genuine coprime hard sector.


## 6. Translation by the rational h-factor points: strict archimedean obstruction

For any actual positive h_1,h_2,h_3 with distinct h_i (so G>0 by strict AM-GM), there are six rational points on the specialized nonsingular E,
    R_{ij}=(-h_i h_j,h_i² h_j),  i≠j.
Their substitution into the Tate equation uses H=sum h_i and P=product; the inverse of R_{ij} is R_{ji}. These are the rational points supplied by the original factorization, independently of generic section issues (they need only exist after the specialization).

In fact translating Q0 by any such point increases the archimedean x-height for every positive exact h tuple, without a coprimality or compactness assumption. Write
    r_i=h_i/m, r=r_i r_j, τ=k/m², A0=1+τ,
    c0=1+3τ/2, dτ=τ sqrt(3+4τ)/2.
Then c0²+dτ²=A0³ and alpha³/m³=−c0−i dτ for the chosen imaginary embedding. The exact h relation becomes
    r_1 r_2 r_3=A0(r_1+r_2+r_3)+2c0.
In particular g=r−A0>0 (multiply by the remaining positive r_k). Solving this relation for r_k gives
    H/m=[r(r_i+r_j)+2c0]/g.
The slope of the line through Q0 and R_{ij} is
    slope/m=−(c0+r r_i+i dτ)/g,
because their x difference is h_i h_j−D0=m² g. The addition formula on the Tate model gives x(Q0+R_{ij})=slope²+H slope+D0+h_i h_j. Substitution and expansion yield the exact expression
    x(Q0+R_{ij})/m²
      = r[-c0(r_i+r_j)−A0(r+A0)+i dτ(r_i−r_j)]/(r−A0)².
For the conjugate embedding the imaginary sign is reversed. The real part here is negative, and its absolute value is larger than A0, since r>A0 and r(r+A0)>(r−A0)². Thus
    |x(Q0+R_{ij})|>m² A0=D0
in both archimedean embeddings, for every positive exact tuple on the stated nonsingular curve. The same covers Q0−R_{ij} by interchanging i,j. Since nonarchimedean factors in the absolute multiplicative Weil height of an algebraic number are at least one, all six such elementary translates strictly increase the actual x-height relative to H_abs(x(Q0))=D0. This is an exact obstruction, not just an asymptotic inequality on one branch.

There is also a denominator bound showing a power increase in the balanced hard region without assuming gcd(m,k)=1. Let g_0=h_i h_j−D0>0 and eta=alpha³−h_i² h_j. The slope is eta/g_0; write its integral ideal denominator as d_1=(g_0)/(g_0,eta), where the gcd means the sum of the two principal ideals. Its conjugate denominator is bar d_1. At each prime ideal, the exponent in the lcm of d_1 and bar d_1 is at least the exponent in (g_0)/(g_0,eta−bar eta), by the valuation triangle inequality. Since eta−bar eta=−k sqrt(−D), norm comparison gives
    N(d_1)^2 ≥ N(lcm(d_1,bar d_1))
               ≥ g_0²/gcd(g_0²,k²D),
so N(d_1)≥ g_0/(k sqrt(D)) as well as the potentially stronger displayed bound. Here the rational gcd bounds the norm of the ideal gcd since that norm divides the norms of both containing principal multiples. At every prime where the slope has negative valuation, its square is the unique term of smallest valuation in slope²+H slope+D0+h_i h_j; elsewhere all terms are integral. The denominator ideal of x(Q0+R_{ij}) is therefore exactly d_1². Its nonarchimedean factor in the absolute Weil height is N(d_1).

On the balanced hard compact h_i≈m, k≪m², g_0=(D0(h_i+h_j)+C0)/h_k≈m² and sqrt(D)≈m. Hence
    H_abs(x(Q0+R_{ij})) ≫ m² · (m/k)=m³/k,
a power increase over m² since m/k grows by a power. In the absence of significant gcd(g_0²,k²D), the stronger bound is ≫m⁴/gcd(g_0²,k²D)^(1/2). This argument imposes no gcd(m,k)=1 condition. The precise archimedean formula remains valid also at anisotropic positive ratios, regardless of the compact-scale statement of the denominator gain.

For completeness the earlier torsion translates themselves have strict archimedean increase for every positive h tuple, even without gcd(m,k)=1: AM-GM gives H³/27≥P=D0 H+C0>D0 H, hence H>3sqrt(3) sqrt(D0), so |x(Q0±T)|=P/sqrt(D0)>3sqrt(3)D0. The coprime ideal statement of Section 5 gives the stronger exact arithmetic height in its stated sector. Over the extension containing a cube root of P the Hesse cyclic permutation of (u,v,P^(1/3)z) gives x=−P v z/u² or −P u z/v², exactly the two torsion-translate x coordinates, so the cyclic alternatives do not recover a lower-height x under the same map.

None of these elementary-translation obstructions classifies arbitrary sums of specialized rational and anti-invariant points, or implies a bound on the specialized Mordell-Weil rank or the count of original Korselt triples.
