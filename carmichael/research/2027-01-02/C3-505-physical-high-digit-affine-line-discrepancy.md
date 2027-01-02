# Physical high-digit signed affine-line incidence: all gcds and rich-direction constraints

2 Jan 2027. Exact positive majorant and precise missing signed lemma for the total-sum chart. This is distinct from the complete carrier moment theorem. No bound on generic singleton line occupancy, no new global exponent.

## 1. Universal reduced modulus and line chart

Let positive pairwise coprime a,b,c in dyadic boxes A,B,C, S=a+b+c~C, P=ab+ac+bc, R=a²+ab+b²=S(a+b)−P. Actual normalized equation Jk=mP+S, J=abc, h=ka−m yields hP=(ka²+1)S−ka³. At cap X=Z^99, A=Z13,B=Z15,C=Z17,H=Z16,K=Z5, h~H,k~K. Put g=gcd(P,S)=gcd(R,S). Then gcd(g,J)=1 (if p|a,b,c individually, P≡product of the other two mod p is unit), so g|k. Let
 S1=S/g, R1=R/g, P1=P/g=S1(a+b)−R1, k1=k/g.
Since g is full gcd, gcd(R1,S1)=gcd(P1,S1)=1. Exact equation becomes
 h P1=(g k1 a²+1)S1−k1 a³=:N1.
Every solution therefore satisfies modulo S1². This is a POSITIVE RELAXATION; the original congruence mod S² after dividing g would require modulus g S1², but we impose only S1², so no claim of equivalence to stronger modulus or to physical count.

Let r0 be the least nonnegative residue of a³/R1 mod S1 (a need not be a unit), and L0=(R1 r0−a³)/S1∈Z. The first digit of h=N1/P1 is h≡r0 k1 mod S1, i.e.
 h=r0 k1+S1 j, j∈Z.
Modulo S1², use P1^-1≡−R1^-1−S1(a+b)R1^-2. Then
 N1/P1 ≡ k1 a³/R1 +S1[k1 a³(a+b)/R1²−(g k1 a²+1)/R1].
Substituting h and dividing the difference by S1 gives exact second digit
 j+C_line k1+γ≡0 mod S1,
 C_line = L0/R1+a² b²/R1², γ=1/R1 (all fractions here mod S1).
The formula uses g R1=R, so g a²/R1−a³(a+b)/R1²=a² b²/R1². No inverse of a,k1 or h taken. This works for COMPOSITE S1 and ALL gcds g.

Define the low-point set P_{S1,r0,g} of integer (k1,j) with k1~K/g, h=r0 k1+S1 j in h-window ~H; weights W_K(g k1) W_H(h) may be retained. This is a thin strip of k1-length O(K/g), transverse j-width O(H/S1)=O(Hg/C), and area scale O(KH/C) independent of g. The line for each actual base (S,a,b,g) is j+C_line k1+γ=0 mod S1. Counting incidences in these moving affine lines is exactly the relaxed mod S1² count. The first-digit mass is |P_set|/S1, and its signed second-digit discrepancy is
 Δ(S,a,b,g)=Σ_{(k1,j)∈P_set} weights [1_{j+C_line k1+γ=0 mod S1}−1/S1].
Thus relaxed count = sum of low mass + sum of Δ, exactly. This also is the split of additive delta mod S1² into ν divisible S1 and ν not divisible S1; it is not claiming equivalence to the earlier order L≤S sector of the stronger original S² modulus (some additional composite orders differ).

## 2. Low mass, all gcds and strict prime saving

As in reviewed total-sum-square-modulus note, g|R,S,k and gcd(a,g)=1. For p^ν|g, the ratio b/a mod p^ν solves t²+t+1=0, Hensel-simple at p≠3 with ≤2 roots, and at 3 valuation exactly 1 for a unit root. Thus #b in interval with this condition ≪_ε X^ε B/g (since g≪K≪B); #S multiples g ≪C/g; #a O(A); #k1 O(K/g). For fixed k1 at most O(1+H/S1) h in the residue class. The low mass for fixed g cohort is consequently
 ≪_ε X^ε (C/g) A (B/g)(K/g) (1+H g/C)·g/C
 =X^ε ABK[g^-2+(H/C) g^-1].
Sum g≪K yields O_ε(X^ε ABK) since H<C at cap. All masks independent of h respected; inequalities remain for bounded nonnegative h weights. This is unconditional static low part of this positive relaxation.

On PRIME S=p~C, actual g=1 since g|k and k<p. For fixed a,k, both units, count first-digit b,h through h≡ k a³/(a²+ab+b²) mod p, denominator unit. For ν≠0 complete b additive sum e_p(νka³/R(b)+u b) is O(√p) uniformly in additive twist u: R(b) has two distinct geometric roots (discriminant −3a²≠0 for p>3), rational phase has simple poles, so cannot be Artin–Schreier; apply classical curve additive Weil bound (e.g. primary Perel'muter Theorem 1 with constant multiplicative factor). Fourier completion of b-interval costs O(log p), normalized h Fourier l1 likewise O(log p). Dropping pairwise coprimality and other masks positively, first-digit COUNT per p is ≪_ε X^ε A K (BH/p+√p). Divide by p to obtain low mass, and sum primes p~C by O(C) upper count:
 ≪_ε X^ε [ABK H/C + A K √C].
At cap these are Z32 and Z26.5, strict saving versus ABK=Z33. This is not a composite first-digit theorem, although all-gcd trivial low mass above applies to all S.

## 3. Rich line Euclidean collinearity and exact determinant

For fixed base S,a,b,g, suppose two distinct low points satisfy the high line. Their difference obeys Δj+C_line Δk1=0 mod S1. For any two such difference vectors (from three high points), determinant divisible S1 but
 |Δk1 Δj'−Δk1' Δj|
 =|Δk1 Δh'−Δk1' Δh|/S1
 ≪(K/g) H/(C/g)=KH/C.
At cap KH/C=Z4≪S1≥C/K=Z12, so determinant is zero over Z. Thus all high points on any rich line are collinear in the ordinary Euclidean sense. No primitivity/inversion of Δk1 needed here. Also if Δk1=0, congruence forces Δj multiple S1, so Δh=S1 Δj has size≥S1² for distinct points; at cap S1²≫H, impossible. Therefore distinct high points have distinct k1.

For two high points with labels (k_1,j_1),(k_2,j_2) (here k_i denote the reduced k1 coordinate), let D=j_1 k_2−j_2 k_1, Δk=k_2−k_1. Subtract the line equations after multiplying by the opposite k:
 D=−γ Δk mod S1, i.e.
 R1 D≡−Δk mod S1.
Archimedean |D|=|h_1 k_2−h_2 k_1|/S1≪KH/C. Since 0<|Δk|≪K/g<S1 and R1 unit, D≠0 and gcd(D,S1)=gcd(Δk,S1). For prime S1 this specifies γ=−D/Δk as a ratio with numerator O(KH/C) and denominator O(K/g). Thus rich lines have constrained rational intercept, not generic affine line families. This exact relation is the same compatibility underlying the reviewed complete carrier second moment; it does not by itself estimate the number of singleton occupied lines.

### Prime S: exact primitive-direction next congruence

Specialize S=p prime, g=1. Take actual difference of two high points, divide by d=gcd(Δk,Δj)>0, choose orientation so primitive direction (u,v) has u>0; d<p because k≪p. Thus primitive difference itself satisfies v+C_line u=0 mod p. Define Euclidean line content d0=u j_1−v k_1 (so D=d d0), and w=r0 u+p v. Then
 1≤u≪K, |d0|≪KH/p, |w|≪H, d0≠0,
 R d0≡−u mod p and
 R w−u a³−p d0 a² b²≡0 mod p².
Proof: R d0+u=p q for integer q. Multiply slope equation by R², giving v R²+u R L0+u a² b²≡0 mod p. Substituting u≡−R d0 gives R(v−d0 L0)−d0 a² b²≡0 mod p. Multiply by p and use p v=w−r0 u, p L0=Rr0−a³. The resulting expression
 R w−Rr0(u+R d0)+R d0 a³−p d0 a² b²
 agrees modulo p² with R w−p q a³+R d0 a³−p d0 a² b² because R r0≡a³ mod p; cancel p q=u+R d0, proving stated congruence. Also w≡−d0 a³ mod p follows from w≡r0 u and Rr0≡a³. This is a second exact restriction on rich lines, not an asserted divisor bound. For composite S1, dividing a difference by d may lose congruences if d not unit; only undivided determinant statement universal.

## 4. Minimal weighted discrepancy target and prime carrier equivalence

A sufficient new theorem for this positive relaxation is
 Σ_{S~C,a~A,b~B,c=S−a−b>0 pairwise coprime} Δ(S,a,b,gcd(P,S))
 ≪_ε X^ε ABK,
 with g|k retained in the reduced point weights. Only an upper bound on the signed sum is required. With §2 this counts the dyadic normalized solution set at cap X^(1/3); strict improvement or more favorable neighboring scale necessary for endpoint argument outside boundary. No independence, equidistribution of C_line, or absolute values inside Δ permitted.

For prime p this is the same weighted high carrier as reviewed H_p. Indeed let t=b/a mod p,Q=1+t+t², r=a³/R mod p. Since a,b,h,k<p, for each t and low ratio r at most one a,b (a=rQ,b=at modp), while low points h=r0 k+p j retained. In prior notation
 L_A(a,b)=a/Q+(at−b)Q′/Q² mod p²,
 L_t(h,k)=h/k+p[t²/Q²+k/(h²Q³)].
Choose lift t=b/a mod p² in paired expression (both carrier definitions lift invariant when matching residues; alternatively direct Taylor). Then L_A=a³/R. On low digit h/k=r0 modp,
 (L_t−L_A)/p≡j/k+L0/R+t²/Q²+1/(r² Q³ k)
 =(j+C_line k+γ)/k mod p,
 using t²/Q²=a²b²/R² and 1/(r²Q³)=1/R. Thus primitive G Ramanujan sum gives precisely indicator(line)−1/p after its normalization and high/low split; no sign loss. This equality can also be checked directly from §1 formula without any lift choice. It is an affine-line discrepancy, not a complete moment of F_t by itself.

The verified complete prime-averaged natural fourth theorem bounds collision moments of L_t and signed off-root average, but H_p cross-correlation with actual a,b carrier remains separate. Rich-line clauses above constrain any multiple occupancy. The outstanding physical issue is the aggregate signed contribution of largely SINGLE occupied affine lines, where no second difference direction exists and complete F carrier moments cannot manufacture one. Need new arithmetic use of actual low conic r R≡a³ and its carry L0, or another signed cross-carrier mechanism. No such estimate obtained here.

Independent internal Review passed Sections 1–4: all-gcd reduced positive majorant, strict prime low-digit bound, exact physical weighted affine-line discrepancy, and rich-line rational direction. Generic singleton incidences remain unresolved; no global endpoint is inferred.
