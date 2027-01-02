# Distinct-pair route: exact two-row square chart and conic elimination

2027-01-02. Earlier stronger sufficient pair target: S2 (ordered distinct full-equation neighbors) <=X^eps(A^4 M²/Q²+A² M²/Q), which at A²<=Q is equivalent up to constants to A² M²/Q. Via R6 cap Y_bc<=X^eps M/A this would give S3<=X^eps(A³ M³/Q²+A M³/Q)<=X^eps X/Q², since A²<=Q and A Q M³<=X. No proof of this pair target obtained in this note. All statements below explicitly distinguish actual pair from relaxed first-digit pair.

## 1. Pair square chart, unweighted sparse inverse labels (proved using reviewed C3 common-form note)

Use the exact common shortest-vector chart and both square-modulus congruences of the independent proof record §§1–9 (independently reviewed). Let J=M/B>=1, D=A sqrt(J), D0=sqrt(C)J^(1/4), V0=sqrt(C)J^(-1/4), x=(r,l), d=r-l, t=br+cl and F=br²+cl². Then actual j_i=(h_i t²+a_i d²)/s are positive integers <<D, and
 a_1 j_2-a_2 j_1=t² t_12 !=0,
 t² | s j_i-a_i d²,
 a_i² | q j_i-t²+a_i(s j_i-F).                          (1)
Nonvanishing follows from Codex 24 t_12!=0, since M<Q, distinct a, and the actual short vector t!=0. Universal R6 F_univ=(t(br-cl))² pruning removes individual tuples with gcd(a_i,F_univ)>=G at the endpoint transfer level. In the remaining low-GCD pair, g_i=gcd(a_i,F_univ)<G, gcd(a1,a2)<G.

Fix d,l,a1,a2,j1,j2. First (1) recovers t up to divisor-many (nonzero integer square divisor of a1 j2-a2 j1, both signs allowed). For constant t, the all-singular Hensel valuation argument of common-form note §7 supplies, for each row, divisor-many choices of a direct z congruence modulo L_i dividing a_i² with L_i>=a_i²/g_i². This uses the p-adic chart ratio t/z when z is a unit; its lifted root has valuation <=v_p(t(br-cl)), so constant t fixes z modulo at least p^(2e-4w), loss covered by g_i². CRT overlap gives L=lcm(L1,L2)>=A^4/G^6. The exact Codex 26 polytope has strict margin 4x-z-6g>=5/99 (dual to be supplied below); hence L exceeds C by a power. In all shortest charts z=(s-U0 t)/d lies in O(C/|d|+V0)=O(C). Thus for each fixed t and root set there is at most one z, without the small-area subdivision used for variable t. Therefore the actual distinct low-GCD pair has divisor-many fibers for fixed d,l,a1,a2,j1,j2 even across all irregular directions, retaining all singular prime powers. This does not prove scarcity of these six labels.

## 2. Independent direct conic relation for fixed difference labels

Write alpha=a1<beta=a2, u=beta-alpha>0, Dm=m2-m1!=0, T=t12!=0 (uppercase T here denotes the actual determinant, not its upper-bound scale), DeltaK=k2-k1. Exact pair relations:
 qT=alpha beta Dm-u,
 sT=alpha h2-beta h1=alpha beta DeltaK+u m1-alpha Dm.
Thus u m1=sT+alpha Dm-alpha beta DeltaK. Multiply the full q h1=(alpha m1+1)s+alpha by beta u and substitute:
 beta u q h1=alpha beta T s²+alpha q T s+[u(alpha+beta)-alpha² beta² DeltaK]s+alpha beta u.
Set A0=alpha beta T, L0=u(alpha+beta)-alpha² beta² DeltaK, C0=alpha beta u. Consequently
 q | P(s), P(X)=A0 X²+L0 X+C0.                            (2)
Since q=bc, s=b+c, gcd(b,c)=1,
 b | P(c), c | P(b),
 A0(b²+c²)+L0(b+c)+C0=lambda b c, lambda in Z.            (3)
All signs are retained, including T<0 and DeltaK of either sign. The equivalent discriminant equation is
 (2A0-lambda)s²+(2A0+lambda)(c-b)²+4L0 s+4C0=0.
This is a fixed-coefficient binary quadratic family at fixed alpha,beta,T,DeltaK, with a variable lambda. The naive Vieta move c'=(lambda b-L0)/A0-c=P(b)/(A0 c) need not be integral; simply invoking monic Vieta-jumping is invalid. The lambda range can be as large as A³ M/B, so counting one conic at a time does not establish the pair target.

For comparison, fixed individual k1,k2 and alpha,beta,T give a simpler pair hyperbola: let e=alpha-beta, P1=alpha beta k1+1, P2=alpha beta k2+1. Expand T=h1 n2-h2 n1:
 T=e m1 m2+P1 m2-P2 m1+alpha k1-beta k2.
Thus (e m1+P1)(e m2-P2)=e(T-alpha k1+beta k2)-P1 P2.
The right side is nonzero on power-sized surviving boxes, because P1 P2 asymp A² M² while |e(T-alpha k1+beta k2)|<<A M using Q>=A². Hence divisor-many m1,m2 per these fixed labels. Summing them yields A² K² T_bound~A² M³/Q, which loses M over the pair target, and is not advertised as new global improvement. Here T_bound~A² M/Q and all labels are actual.

## 3. Obstructions to naive reduced-width iteration

On the short unit chart, let R=d²/s mod t² and write j_i=a_i R-t² u_i. The exact first digits give q u_i==-1 mod a_i. At typical t²~C/sqrt(J), the width in u_i/a_i of j_i<<D is D/(A t²)~J/C=M/Q, unchanged from the original inverse Farey density. Dropping the full second digit therefore merely returns the original m-only pair problem, no gain by shortening j.

Another exact cancellation: write D_a=q+a s and N=t²+a F+a² d². The transformed full relation is j D_a=(a t)² k+N. Since
 t²=s(F+a d²)-D_a d²,
 N=(s+a)(F+a d²)-D_a d²,
in the unit chart modulo D_a the ratio N/(a t)² is precisely (s+a)/(a² s), the old k residue (when the indicated factors are units). Hence simple reciprocity in the square modulus returns the original phase. An independent signed or analytic averaged estimate must use both actual congruences, not introduce independence.

A finite exploratory enumeration (JS direct modular inverses, b<c<=300, a<b, m least positive residue mod q and exact second congruence) gave 73,173 actual tuples and 3,722 ordered same-dyadic-box distinct pairs. No violation of the target without the subpower factor in these small boxes; the largest observed ratio S2/(A² M²/Q) was 1/64. This is not asymptotic evidence sufficient for any claim; many points outside the surviving domain. Another run up to 600, requiring m/q<=0.1 and pair a,m ratios<2, gave 305 unordered pairs, showing actual small-m pairs exist and cannot be deleted pointwise.

The actual goal remains an averaged sparsity result in the six labels of section 1, or the conic parameters of section 2. Neither local inverse multiplicity nor the small j width by itself yields a nonlinear contraction.

Exact pair modulus certificate (notation of the common-form note §7):
(564 W+215 B+78 S+51 P+96 Jrow)/99 = -4x+z+6g <= -5/99.
(252 W+80 B+11 B2+24 S+117 Krow)/39 = -4x+z+6g <= -4/39.
Thus A^4/G^6>=C X^(5/99) on either surviving branch g>0. This supplies section 1 without a numerical polytope assumption.

## 4. Exact converse of the pair conic chart and the smaller remaining average (DRAFT)

For alpha,beta pairwise coprime and gcd(beta-alpha,q)=1, conditions (2),(3) become an exact full-equation parameterization, not merely a relaxation, once the two elementary divisibilities and original boxes are imposed. Fix alpha,beta,T,DeltaK,b,c with alpha<beta, T!=0, gcd(alpha beta,q)=1, gcd(b,c)=1. Require
 alpha beta | qT+u,     Dm=(qT+u)/(alpha beta),
 u | sT+alpha Dm-alpha beta DeltaK,     m1=(sT+alpha Dm-alpha beta DeltaK)/u,
 q | P(s),       m2=m1+Dm.
Then the exact identity
 beta u [(alpha m1+1)s+alpha]=P(s)+alpha q T s
proves h1=((alpha m1+1)s+alpha)/q integral using gcd(beta u,q)=1. The m1 formula modulo alpha gives beta m1==sT mod alpha; multiplying by q and using qT==-beta mod alpha proves q m1+s==0 mod alpha because gcd(alpha,beta)=1. Similarly modulo beta, -alpha m2==sT and qT==alpha prove q m2+s==0 mod beta. Thus k1=(h1+m1)/alpha is integer: h1 q==(alpha m1+1)s+alpha==s mod alpha and q m1+s==0 imply h1+m1==0. Put k2=k1+DeltaK and h2=beta k2-m2. The reconstruction equations imply alpha h2-beta h1=sT and alpha n2-beta n1=qT. Consequently q h2-s n2=beta, so both original full equations hold. Check all positivity, dyadic boxes, original product bound and other masks. Dm=0 is excluded by the full actual distinct pair setting; for parameterization discard it explicitly. This establishes a genuine bijective chart in the specified unit case.

Without gcd(beta-alpha,q)=1 one can retain the exact stronger condition q|P(s) and beta u | P(s)/q+alpha T s, which directly implies h1 integral. Without gcd(alpha,beta)=1, additionally retain the two reconstructed congruences m_i q+s==0 mod a_i to ensure k_i integral. With these masks the same converse is exact for arbitrary gcds; no modular division assumption is hidden.

Thus the actual pair target is equivalent (up to low-gcd deletion for the endpoint) to proving an averaged bound for the conic family over T and DeltaK only. Their widths are T_bound~A²M/Q and K=M/A. The desired A² M²/Q is A*T_bound*K. Hence it suffices to show that the number of (alpha,beta,b,c) satisfying the exact parameterization is O(X^eps A) on average over T,DeltaK, not O(A²). This is the precise missing global sparsity factor. The zero resultant or fixed-k divisor rules above do not supply it. An additional elementary factorization for fixed Dm is
 (Dm alpha-1)(Dm beta+1)=Dm q T-1,
which gives divisor-many alpha,beta for fixed q,T,Dm but leaves the Dm average. No estimate for this conic-label average is proved.

Independent review (2027-01-02 08:30 UTC): FULL PASS §§1–4 and pair modulus exact dual certificates. No aggregate estimate claimed. In light of now-reviewed C3-448 direct Cauchy transfer, the required low-pair target is the weaker X^(2/3)/Q. The exact conic parameterization now needs only O(X^eps C) actual quadruples per T,DeltaK (or that average), since C T_bound K ~ A C M²/Q and x+z+2w=V0-B1<=2/3. At the maximal-G Z99 box this is Z34 total, with Z17 average per difference labels, rather than the previous Z30 total/Z13 average. A divisor-many bound per fixed s,T,DeltaK would suffice. No proof of this weaker averaged estimate yet. The separate short-DeltaK Fourier anchor and symmetric local traces are in the independent proof record


Independent internal mathematical audit completed, full PASS within the stated scope. The current weaker direct target is C3-448. No generic coupled signed bound or endpoint proof; external human review pending.
