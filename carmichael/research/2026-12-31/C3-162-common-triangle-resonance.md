# Common-form quadratic norm and near-resonance counting

Research note, 31 December 2026. Independent AI-assisted audit PASS; external human review pending. Sectional high-minimum refinement of the universal common-lattice triangle. No new global exponent or forced resonance is asserted.

## 1. Setup and exact identity

For an actual normalized tuple
  abc k=m(ab+bc+ca)+a+b+c,
a<b<c positive pairwise coprime, let Q=bc+a(b+c), s=b+c, L=1+a²k, K=M/A in ordered dyadic scales (A,B,C,M), k≪K, ABCM³≤X. From the universally constructed common reduced positive binary form and primitive lattice triangle ([C3-153](C3-153-unconditional-reduced-form-positive-norm.md), [C3-155](C3-155-universal-common-lattice-triangle.md)), write r for its reduced leading coefficient, x,y,z for the second coordinates of u,w,v. Then
  a z=c x−b y,
  2abc r=(m a²+2a)z²+(m b²+2b)y²+(m c²+2c)x².
In particular r≪M. For r≤R, the coordinate widths are
  |x|≪sqrt(A R B/(M C)), |y|≪sqrt(A R C/(M B)), |z|≪sqrt(BC R/(M A)).
We work in the x y z≠0 sector; it is automatic throughout the balanced hard neighborhoods (primitive vectors with zero second coordinate would have form norm r, contrary to U,V,W_triangle≫M there).

Set C1=b²y²+c²x²−bc xy and C0=a z²+b y²+c x². The positive triangle identity and a²z²=(cx−by)² give abc r=m C1+C0. Define
  W=x²+y²+xy+z²+(x−y)z
   =(x+z)²+(y−z)²+(x+z)(y−z).
This is nonnegative by positive definiteness in x+z,y−z. If W=0 then x=−z,y=z, and a z=cx−by implies (a+s)z=0, hence x=y=z=0; impossible. Thus W>0.

An exact polynomial simplification using a z=cx−by gives
  C0 Q−(a+s)C1=abc W.
For example divide the left by abc and expand as
  x²+y²+xy+z² − c²x²/(ab)−b²y²/(ac)+(s/a)xy+(a/b+a/c)z².
Substitute a z=cx−by in the last term; the remaining correction is (x−y)z. Substituting the normal equation mQ=abc k−(a+s) yields
  r Q=k C1+W.
Also C1=a²z²+bc xy=b²y²+ac xz=c²x²−ab yz.

Define signed n=r−kxy, so
  n bc+a r s=k a²z²+W.                 (1)
Equivalently
  n Q=ak(a z²−s xy)+W.                  (2)
Cyclic versions n_b=r−kxz,n_c=r+k yz satisfy
  n_b ac+b r(a+c)=k b²y²+W,
  n_c ab+c r(a+b)=k c²x²+W.
Summing weighted n_i and using bc xy+ac xz−ab yz=C1 gives
  bc n+ac n_b+ab n_c=W.
In particular gcd(n,a) gcd(n_b,b) gcd(n_c,c)|W by vertex coprimality, and (2) gives gcd(n,ak)|W.

## 2. Counting with fixed (k,x,y,z,n), including all signs

Claim: in this nonzero-coordinate sector, fixing these five integers fixes at most O_ε(X^ε) actual tuples, with r=kxy+n>0 determined. All coefficients below have polynomial height X^{O(1)}.

If n=0, (1) yields a(r s−k a z²)=W>0. Hence divisor-many a, then s uniquely fixed since r>0. If x+y≠0 the linear relation recovers b,c; if x+y=0 then xy<0, r=kxy<0 impossible. This case therefore has the claimed count even outside the hard boxes.

Now n≠0; D0=x+y. If D0≠0,
  b=(x s−a z)/D0, c=(y s+a z)/D0,
so substituting q=bc into (1) and clearing D0² gives the binary quadratic equation
  A0 s²+B0 a s+C0' a²=D0² W,
with signed coefficients
  A0=nxy,
  B0=n(x−y)z+r D0²,
  C0'=−z²(n+k D0²).
Here A0≠0. The discriminant cannot vanish for an actual tuple: if A0<0 and B0²−4A0C0'=0, the left side is (2A0 s+B0 a)²/(4A0)≤0, contradicting D0²W>0. If A0>0, n and xy have the same sign; both negative would imply r=kxy+n<0. Thus both positive, C0'<0 because z≠0 and k>0, so B0²−4A0C0'>0. In either case actual solutions have nonzero discriminant.

Complete square:
  (2A0 s+B0 a)²−(B0²−4A0C0')a²=4A0 D0²W≠0.
This is a uniformly divisor-bounded norm equation for integer (s,a) of polynomial height. For completeness if the nonzero discriminant is a positive integer square, factor into two signed linear factors of the fixed nonzero right side. Otherwise write the discriminant as f² times a squarefree integer d (possibly negative), and use the algebraic integer U+f a sqrt(d), U=2A0 s+B0 a, in the maximal order of Q(sqrt(d)). Its nonzero signed norm is the fixed RHS. The number of ideals with given absolute norm is at most divisor-many, uniformly in the quadratic field (at most two prime ideals above each rational prime). Generators of one principal ideal differ by units. In imaginary quadratic fields at most six units; in real quadratic fields their logarithmic spacing is uniformly bounded below because a unit with absolute embedding >1 has integral trace and norm ±1, hence absolute embedding ≥(1+sqrt(5))/2. Bounded polynomial-height embeddings and their reciprocals allow O(log X) unit multiples per ideal. This proves O_ε(X^ε), without primitivity assumptions on the binary form. Since a,s uniquely recover b,c by the line, and h=(Ls+a)/Q,m=ak−h, the actual tuple count follows.

If D0=0, x=−y≠0, xy<0, so n=r+kx²>0, and s=a z/x. Put d=c−b>0, q=(s²−d²)/4. Equation (1) times 4x² becomes
  P a²−n x² d²=4 x² W,
  P=n z²−4k x² z²+4r x z.
An actual solution forces P>0 because n>0 and RHS>0. The same nondegenerate norm argument bounds (a,d) by X^ε; recover s,b,c,h,m as before. This completes all branches in the stated sector.

## 3. Sectional bound and empty exact resonance

For r≤R and |n|≤U (U≥0), count k (≪M/A), coordinates x,y,z and n. Nonzero coordinates mean each range contributes its width without additive endpoint 1 (if below one, the corresponding sector is empty, up to uniform constants). Width product is
  ≪ sqrt(ABC)(R/M)^(3/2).
Consequently
  N(r≤R, |r−kxy|≤U, xyz≠0)
  ≪_ε X^ε (M/A)(U+1) sqrt(ABC)(R/M)^(3/2).
It is endpoint-sized whenever (U+1)(R/M)^(3/2)≲A(ABC)^(−1/6).
For generic R≈M this permits U≤T^(5/3) in the old T35 box and T^(3/2) in the balanced T21 box. This is a genuine high-r but near-resonant subregion, not a reason all large-r tuples are resonant.

In fact exact resonance n=0 is EMPTY in any balanced neighborhood with BC<AM by a strict power margin. From (2), W=a k(xy s−a z²), a positive multiple of a k≥m≈M. But by coordinate widths W≪BC R/(M A)≪BC/A (the largest of the three squared widths, since A≤B≤C), and BC/A=o(M). Contradiction. This includes both T35 and T21 hard neighborhoods. Cyclic exact n_b=0, n_c=0 force W positive multiples of b k,c k; similarly excluded respectively if C=o(M), B=o(M), both true there.

These identities and the near-resonance sector complement the reduced-minimum triangle cap, but no argument yet forces a sufficiently large fraction into either sector. Generic r≈M and |r−kxy|≈M with all cyclic deviations large remains unresolved.


## 4. Simpler indefinite-form proof and cyclic near-resonances

A cleaner proof of Section 2 avoids its signed-coefficient case split entirely. Fix k,r,x,y,z with xyz≠0. The plane a z=c x−b y is parameterized by real coordinates b,c because z≠0. The ambient form Q=ab+bc+ca has signature (one positive, two negative), for example by its symmetric matrix with zero diagonal and off-diagonal 1/2. Any two-dimensional plane intersects the two-dimensional negative eigenspace nontrivially, so the restriction Q has a strictly negative direction. On this plane C1=b²y²+c²x²−bc xy is positive definite in (b,c), as xy≠0 and its two-by-two determinant is 3x²y²/4>0. Thus rQ−k C1 has a strictly negative direction; an actual tuple supplies the strictly positive value W. The restricted binary form is therefore indefinite and nondegenerate. Multiply by z² to clear the denominator a=(cx−by)/z; the resulting integral binary quadratic form equals z²W>0. Standard norm argument of Section 2 gives X^ε integer (b,c) of bounded height, then a,h,m recovered. If a chosen diagonal coefficient vanishes, exchange coordinates or shear by adding one variable to the other to get a nonzero diagonal coefficient (a nondegenerate pure cross form can also be factored directly). This does not affect polynomial heights or integrality. The argument counts for every fixed (k,r,x,y,z), with no sign or x+y restriction.

Since fixing k,x,y,z and any one signed deviation n_a=r−kxy, n_b=r−kxz, n_c=r+k yz determines r, the identical bound of Section 3 holds for each of the three near-resonance sectors |n_i|≤U (or their union, a factor three). At exact zero, cyclic formulas give W=a k·integer, b k·integer, c k·integer, respectively. In a hard neighborhood where M exceeds BC/A (respectively C or B) by a fixed power, the relevant zero is empty.

The cleaner indefinite-form argument was obtained by an independent mathematical reviewer; both algebraic proofs count the same sector.

## 5. Large common divisor of the reduced minimum and k

The exact identity rQ=kC1+W also shows that gcd(r,k) divides the fixed positive row norm W. Fix the nonzero integer row (x,y,z). The possible divisors g of W with g≥G are divisor-many. For each such g, the positive k≪K that are multiples of g number O(K/g), without an additive endpoint term. Thus only O_ε(X^ε K/G) k labels occur in the sector gcd(r,k)≥G. Applying the independently audited per-row estimate of [C3-161](C3-161-triangle-row-lattice-resultant.md) and its identical weighted row summation gives

    N(r≤R, gcd(r,k)≥G) ≪_ε X^ε (M/(A G))(ABC)^(3/4)(R/M)^(5/4).

For R≈M this reaches endpoint size when G≥(ABC)^(5/12)/A, namely G≥T^(11/6) at T35 or G≥T^(3/4) at balanced T21. If G exceeds the k range there are no points. This covers another genuine high-minimum subgroup, including those for which k divides r, without assuming resonance; no statement that gcd(r,k) is typically large is made. Independently AI-audited: PASS.

## 6. Joint W-divisor sublattices (independently audited)

Use actual normalized tuples in ordered hard boxes A≤B≤C, a≈A,b≈B,c≈C,m≈M,k≲K=M/A, ABCM³≤X, with common reduced triangle leading coefficient r≪M, second row (x,y,z) nonzero and primitive, relation a z=c x−b y. Let
  Q=ab+bc+ca,
  C1=b²y²+c²x²−bc xy=a²z²+bc xy=b²y²+ac xz=c²x²−ab yz,
  W=(x+z)²+(y−z)²+(x+z)(y−z)>0.
Then r Q=k C1+W. Put signed deviations n_a=r−kxy, n_b=r−kxz,n_c=r+k yz. Exact cyclic identities imply
  n_a Q≡W mod a k, n_b Q≡W mod b k, n_c Q≡W mod c k,
and gcd(r,k)|W. In particular any divisors d_a|gcd(n_a,a), d_b|gcd(n_b,b), d_c|gcd(n_c,c) are divisors of W and pairwise coprime (as a,b,c pairwise coprime), and d_a d_b d_c|W. Any independently chosen g_k|gcd(r,k) also divides W; its prime overlap with d_a,d_b,d_c is unrestricted. We enumerate these divisor labels of W (only X^ε choices), so no false disjointness assumption is needed.

Fix r≤R and the row. Its widths are X1=H0/C, Y1=H0/B, Z1=H0/A, H0=sqrt(ABC R/M). W has polynomial height and W≪BC R/(M A)=H0²/A².

## Exact congruence sublattice index

Let Λ={(a,b,c)∈Z³:z a+y b−x c=0}, saturated rank two because gcd(x,y,z)=1. The image of the a-coordinate on Λ is exactly gcd(x,y)Z: solving y b−x c=−z a is possible iff gcd(x,y)|z a, equivalently gcd(x,y)|a since row primitive. Likewise images of b,c are gcd(x,z)Z and gcd(y,z)Z. Crucially gcd(W,gcd(x,y))=1 since W≡z² modulo gcd(x,y), and cyclically W≡y² modulo gcd(x,z), W≡x² modulo gcd(y,z).

It follows for d_a,d_b,d_c|W that each coordinate map Λ→Z/d_i is surjective. As d_a,d_b,d_c pairwise coprime for actual labels, their joint map to the direct product is surjective by multiplying chosen preimage vectors by CRT idempotents and summing. Thus simultaneous constraints a≡0 mod d_a,b≡0 mod d_b,c≡0 mod d_c define a rank-two sublattice of exact index Dv=d_a d_b d_c in Λ. For just a single vertex, index is its d_a with no extra factors.

Under scaling diag(1/A,1/B,1/C), the sublattice covolume is
  Dv·Dn, Dn=||(Az,By,−Cx)||/(ABC),
by the cross-product formula of C3-161. Apply its shortest-basis-vector proof on this sublattice. The shortest vector is primitive in the sublattice, not necessarily Z³, which causes no loss: on the line of its nonzero integer multiples t=0, an actual original triple is primitive in Z³, so its scalar is ±1 if the vector is primitive in Z³, and there are no actual triples otherwise. For every fixed nonzero transverse coordinate t, the original unscaled plane parametrization (a,b,c)=s e+t f still consists of integer linear polynomials. All basis coordinates polynomial in X since covolume inverse-polynomial and scales/indices polynomial. The same real-null-cone sign proof applies: Q=ab+bc+ca restricted to the plane containing an actual positive triple is indefinite nondegenerate, so along t≠0 it is nonconstant with real roots; at any real nonzero vector with Q=0, abc and S=a+b+c have opposite signs if all coordinates nonzero, or abc=0,S≠0, hence k abc−S≠0. The nonzero integer resultant of Q(s) and k abc−S has polynomial height; actual Q(s) divides it, and ≤2 s per divisor. Thus per fixed row,k,vertex labels the count is
  ≪ X^ε (1 + sqrt(ABC/(Dv ||(Az,By,−Cx)||))).

Independently k is a positive multiple of g_k with k≪K, at most O(K/g_k) possibilities (if g_k>K times the absolute constant, empty). Summing over row widths exactly as C3-161, using ||...||≥A|z| and Σ_{1≤|z|≲Z1}|z|^−1/2≪sqrt(Z1), gives, for any actual labels satisfying g_k sqrt(Dv)≥G,
  N(r≤R, such labels)
   ≪_ε X^ε K [X1Y1Z1 + (X1Y1Z1) sqrt(ABC/H0)/G]
   = X^ε (M/A)[sqrt(ABC)(R/M)^(3/2)+(ABC)^(3/4)(R/M)^(5/4)/G].
Here labels are enumerated separately per row as divisors of W, absorbing their number in X^ε.

In balanced hard neighborhoods where BC≪A³ by a fixed power, W Dn≪(H0²/A²)(H0/(ABC))=sqrt(BC/A³)(R/M)^(3/2)≪1. Hence Dv|W implies Dv Dn≪1, so the second term of each per-row estimate dominates its +1 before summation. The first global term may be dropped:
  N ≪_ε X^ε (M/(A G))(ABC)^(3/4)(R/M)^(5/4).
At generic high R≈M, endpoint size follows if G≥(ABC)^(5/12)/A (strictly larger by a power gives strict saving).

## Applications

1. Let g=gcd(r,k). Choose g_k=g, Dv=1. At r≈M, all g≥(ABC)^(5/12)/A are endpoint-covered. Thresholds T35 g≥T^(11/6) (k~T³) and balanced T21 g≥T^(3/4) (k~T). In particular r divisible by k is a genuine high-r sector when admissible.

2. For a cyclic deviation n_a, let g=gcd(n_a,a k). By the exact congruence g|W. Factor g=g_a g_k with g_k=gcd(g,k) and g_a=g/g_k|a; both divide W. We have g_k|k and g_k|r (because n_a≡r modulo k), and g_a|a, so impose index Dv=g_a (it is also a divisor of gcd(n_a,a)). The saving g_k sqrt(g_a)≥sqrt(g). Thus at r≈M the endpoint follows for g≥(ABC)^(5/6)/A² (T35 T^(11/3), balanced T21 T^(3/2)). The same proof applies at b or c. No pairwise coprimality of the two factors g_a,g_k is required.

3. General joint sector: d_a|gcd(n_a,a),d_b|gcd(n_b,b),d_c|gcd(n_c,c),g_k|gcd(r,k), with g_k sqrt(d_a d_b d_c)≥G threshold above. Their independent coordinate constraints yield the product index and k counting gain even when k-label shares primes with coordinate labels.

All are genuine high-minimum congruence sectors, not a generic statement that such large divisors exist. Exact n_i=0 is separately impossible in balanced hard BC<AM (and cyclic corresponding margins), by W positive and too small to be a nonzero multiple of the relevant vertex times k. Generic r≈M, all deviations large and all these gcds small, remains open.
