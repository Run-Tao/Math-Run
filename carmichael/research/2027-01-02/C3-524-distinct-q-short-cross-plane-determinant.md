
# Exact distinct-q short cross-plane determinant and second physical plane

January 2, 2027. Structural reduction for the genuine factorial same-h covariance, no new bound. Retain actual physical coprime factor rows q=bc,s=b+c and q′=b′c′,s′=b′+c′, q≠q′. Fixed coprime a1,a2, d=a2−a1, L=a1a2, each a_i unit q q′. Both q-only weak m_i,m_i′ in the actual windows, u_i=(s(a_i m_i+1)+a_i)/q and primed integers. Write q t+d=L(m2−m1), q′t′+d=L(m2′−m1′). Same finite h means a_i divides q′²(qm_i+s)−q²(q′m_i′+s′) for i=1,2.

## 1. Common exact short inverse plane

Put g=gcd(q,q′), q=g u,q′=g v, (u,v)=1, P0=g u v=lcm(q,q′). Let C_i=v m_i−u m_i′. Because a common inverse abar_{P0} reduces to both q,q′ inverses, weak congruences give
 C_i ≡ (u−v) abar_{P0}+C_* mod P0,
 C_*=u sbar′_{q′}−v sbar_q.
In particular k_i=(a_i(C_i−C_*)−(u−v))/P0 is an integer. Same-h local divisibility is exactly
 a_i | P0 C_i+E_*, E_*=v²s−u²s′;
so
 a_i² | P0² k_i+P0(u−v)+a_i(E_*+P0 C_*).
The real center is
 C_*/P0 = sbar′_{q′}/q′−sbar_q/q ≡ qbar_s/s−qbar′_{s′}/s′+1/(q′s′)−1/(qs) mod 1,
the difference of true physical inverse-square centers with actual small corrections.

Dirichlet-approximate C_*/P0 by r/v0 with v0≤D≈sqrt(Q/M), |C_*/P0−r/v0|≤1/(v0 D). Then u_i^0=v0 k_i+r a_i are short:
 |u_i^0|≪ D A M/Q+A/D+D/Q≪sqrt(T).
Their actual equations imply
 a_i | P0 u_i^0+v0(u−v),
 a_i² | P0²u_i^0+v0 P0(u−v)+a_i[v0(E_*+P0 C_*)−P0²r].
The first divisor is nonzero because u≠v and v0|u−v|≪P0 (distinct q). Thus at most X^ε sqrt(T) possible a for each fixed distinct physical row pair, already from the common weak relation; no same-h gain by this divisor bound.

Crucially the two short coordinates obey an exact determinant. Indeed
 L(C_2−C_1)=M0(t−t′)+(v−u)d, here M0=P0,
hence
 a1 k2−a2 k1=t−t′,
 a1 u_2^0−a2 u_1^0=v0(t−t′).
Both identities are signed and exact. A short nonzero Δt can be as small as 1 even when a_i~A and u_i^0~sqrt(T), so generic small |Δt| does NOT force determinant zero. Actual gcd(a_i,k_i)=gcd(a_i,u−v) by the first congruence and a_i unit P0; their product gcd(L,u−v) divides t−t′ exactly. Thus the genuinely large cross-content regime |t−t′|<gcd(L,u−v) forces t=t′, but generic content 1 gives no new far sector. This is the same exact residue requirement q t≡q′t′ mod L, not a stronger generic determinant theorem.

## 2. Physical primitive cross planes

Let n_i=a_i m_i+1, n_i′=a_i m_i′+1, w=q t,w′=q′ t′. The signed cross product of the two integral vectors (a_i,n_i,n_i′) is
 (C,−w′,w), where
 C=n_1 n_2′−n_2 n_1′=w′m_i−w m_i′+(w′−w)/a_i
for each i. All vectors are primitive because gcd(a_i,n_i)=1, and w′−w is divisible by L.

Multiply C a_i=w′ n_i−w n_i′ by ss′ and substitute the true weak equations q u_i=s n_i+a_i, q′u_i′=s′n_i′+a_i. This gives
 q q′(t′ s′u_i−t s u_i′)=(C ss′+w′ s′−w s)a_i.
Since a_i unit q q′, the integer
 D_c=(C ss′+w′ s′−w s)/(q q′)
exists. Second cross product of (a_i,u_i,u_i′) equals (D_c,−s′t′,s t), since a1u2−a2u1=s t and similarly primed. No cross coprimality (q,s′) or (q′,s) presumed. In the special cross-unit branch, the divisibility q q′ | C ss′+w′ s′−w s determines C modulo q q′; under |C|≲Q T M≪Q² this is at most one integer C for each physical q,s,q′,s′,t,t′. This is an exact physical coefficient constraint, not an aggregate estimate. In normalized coordinates of widths (A,AM,AM) the first determinants have absolute upper scales (A²M²,A²M,A²M); the second with widths (A,AM/B,AM/B) has upper scales (A²M²/B²,A²M/B,A²M/B). Primitive plane covolumes depend on their actual common content, not a random distribution.

The global off-diagonal same-h factorial covariance is still open. These identities do not assert all cross rows are small-determinant, that a pair can be chosen by a free short slope, or that primitivity yields an average plane count. Independent mathematical AI cross-check passed the algebra and primitivity/saturation statements.

Primitivity/saturation clarification: the first physical rows (a_i,n_i,n_i′) are primitive, but two such rows need not span the saturated plane; their index equals gcd(C,w,w′) of all three wedge minors, by integral Smith normal form. The second rows (a_i,u_i,u_i′) have exact content gcd(a_i,s,s′), because q u_i≡s and q′u_i′≡s′ mod a_i with q,q′ units. Thus they need not be primitive; their wedge index in their saturated plane (before dividing row contents) is gcd(D_c,s′t′,s t). Dividing each actual row by its own content yields primitive rows and divides all wedge minors by the product of those contents; coprime a labels make these row contents pairwise coprime but do not force saturation. No independent primitive assumption is introduced.


## 3. Exact content of both planes and shared-row divisor incidence

The first wedge content is in fact G0=gcd(|w|,|w′|): G0 divides C a_i for both coprime a_i, hence divides C. The same reasoning proves that the second wedge content is exactly G1=gcd(|s t|,|s′t′|), because that gcd divides D_c a_i for both labels, hence divides D_c. This does NOT assume that either pair of rows is a saturated basis, or that second-plane rows are primitive.

Put primitive normals (C_0,−r′,r)=(C,−w′,w)/G0 and (D_0,−z′,z)=(D_c,−s′t′,s t)/G1. Then gcd(r,r′)=gcd(z,z′)=1. Since gcd(q,s)=gcd(q′,s′)=1,
 gcd(G0,G1) | gcd(qt,st,q′t′,s′t′)=gcd(t,t′).       (11)
No need for the factors of q and q′ to be disjoint.

For w≠w′ an occupied primitive first normal already determines divisor-many covariance tuples. Indeed G0 and r are units L because w≡−a2 mod a1, w≡a1 mod a2, and likewise w′. The difference L|w−w′ therefore gives L|r−r′≠0. Thus a1,a2 are divisor-many choices. For such a pair the two congruences
 G0 r≡−a2 (mod a1), G0 r≡a1 (mod a2)
give one residue modulo L for G0. Moreover G0≤|w−w′|/L=|δ−δ′|≪M, and on the cap M=o(L), so at most one G0 in its actual range. Then w,w′ fixed recover q,t and q′,t′ divisor-many, physical factors divisor-many, and weak m lifts are unique. This argument does not require same-h; it is a reduction to the count of occupied primitive planes, not an estimate for their number.

At fixed both primitive normals and one shared actual a, the first plane equation r′ n−r n′=C_0 a has integer solutions in one line with primitive direction (r,r′); at most O(1+AM/max(|r|,|r′|)) in the actual n windows. The second plane equation z′ u−z u′=D_0 a has integer solutions with primitive direction (z,z′); at most O(1+U_0/max(|z|,|z′|)), U_0=AM/B. No pairwise coprimality of the unknown n,u is necessary for these integer-line counts. For each such shared integer row (a,n,u), the actual physical q,s obey q u=s n+a, so
 (u b−n)(u c−n)=n²+a u>0.
As u>0 on the genuine positive weak sample, integer divisor recovery determines b,c up to X^ε possibilities; handle the primed row identically. Thus the two-plane shared-row incidence is at most
 X^ε (1+AM/max(|r|,|r′|))(1+U_0/max(|z|,|z′|)).
If max(|t|,|t′|)≈T, these factors are respectively O(1+G0/A), O(1+G1/A); for shorter t-dyads retain the actual max in the formula. Once both physical weak rows are fixed, any second actual label with the stated first-plane normal is among the divisor-many labels described above in the distinct-w branch. This improves no aggregate estimate without a bound on occupied plane pairs.

For completeness the physical simultaneous determinant identity is
 w0′ z′ t−w0 z t′ = G0 w0 w0′ D_0−G1 C_0 z z′,
where w0=r,w0′=r′; it follows by substituting q=G0 r/t,s=G1 z/t and primed into the D_c identity. Physical factorizations also give
 G1² z²−4G0 r t=t²(c−b)²
and its prime. Eliminating G1² yields a difference of squares
 (z′ t(c−b))²−(z t′(c′−b′))²
   =4G0(z² r′ t′−z′² r t).
Its right side is nonzero for distinct physical q, since vanishing would imply q/s²=q′/s′², which uniquely fixes b/c up to swap, and the ordered primitive factor pair then coincides. This is another exact divisor recovery at fixed primitive normals and g0,t,t′, not an aggregate gain because t,t′ are already divisor choices from g0 r,g0 r′.

Independent mathematical AI cross-check passed Sections 1–3 including both plane contents, primitive first-normal recovery and the shared-row divisor count. No external peer review is implied. No generic small-content occupied-plane count claimed.
