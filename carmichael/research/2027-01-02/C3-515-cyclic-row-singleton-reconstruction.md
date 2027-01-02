# Cyclic primitive row identities and finite actual singleton reconstruction

2 Jan 2027. Independent structural consequence of reviewed universal Eisenstein stabilizer and Sylvester duality. Gives actual reconstruction from an integral matrix and one primitive row, not an aggregate estimate; individual norm representations or fixed tuples cannot be promoted to endpoint.

Let a,b,c positive pairwise coprime, Jk=mP+S as usual, choose an oriented basis T of canonical Λ with det T=abc. Write its normalized row vectors X,Y,Z∈Z² by
 row1(T)=aX, row2(T)=cY, row1+row2=bZ.
Each X,Y,Z primitive because coordinate and sum projections of Λ are respectively aZ,cZ,bZ (CRT). We have
 aX+cY=bZ, det(X,Y)=b, det(Y,Z)=−a, det(Z,X)=−c.
Let M=T^-1(mZ_E+B)T integral, trace m, det D=m²+k; U=B T has rows −Y−Z and X+Z. As reviewed U=T M−m Z_E T.

Define λ_ab=kab−m(a+b)−1=(mab+a+b)/c>0, and cyclic λ_ac,λ_bc. Exact row equations:
 a X M+m cY=−Y−Z,
 c Y M−m(aX+cY)=X+Z,
 b Z M−m aX=X−Y
(the third is the sum of the first two). Substituting aX+cY=bZ into these respectively proves
 X(b M+I)=−λ_bc Y,
 Y(a M+I)=λ_ab Z,
 Z(c M+I)=λ_ac X.
For instance first times b yields aX(bM+I)=−(mbc+b+c)Y=−a λ_bc Y; second times a yields cY(aM+I)=(mab+a+b)Z=c λ_ab Z; third times c yields bZ(cM+I)=(mac+a+c)X=b λ_ac X. All signs fixed by orientation, no abstract ideal maximality required.

Take row determinants:
 det(X,XM)=−λ_bc, det(Y,YM)=−λ_ab, det(Z,ZM)=−λ_ac.
E.g. det(Y,Y(aM+I))=a det(Y,YM)=λ_ab det(Y,Z)=−a λ_ab. Other identities similarly using det signs. Equivalently the positive definite binary form Q_M(v)=−det(v,v M) on rows has these norms. It is definite with the positive orientation for actual matrices (conjugate of multiplication by α with positive imaginary part). For arbitrary candidate M of same char poly check sign rather than presume it.

## Primitive congruence injectivity

General lemma: for primitive integer row V, integer matrix M, positive integer λ, if n V M+V≡0 mod λ for some integer n, then gcd(n,λ)=1 (any p|n,λ would divide both V coordinates). Consequently V M≡−n^-1 V mod λ, which is collectively primitive mod λ, i.e. gcd((VM)_1,(VM)_2,λ)=1. If n′ also solves the same congruence, subtract to obtain λ|(n−n′) by this collective gcd. Thus solutions n occupy at most one residue class modulo λ, all gcds handled by primitive row. This is stronger than treating each coordinate separately; neither coordinate alone need be unit.

## Reconstruction of actual singleton from M and Y

Suppose given M integral with trace m and det m²+k, and primitive nonzero row Y. At cap or any box with A≪λ_ab and C≪λ_ac (strict interval lengths <positive λ), at most one actual ordered normalized triple with this M,Y can occur:
1. Compute λ_ab=−det(Y,YM); if nonpositive reject. Solve Y(a M+I)≡0 mod λ_ab. By lemma, at most one a in its interval. Compute Z=Y(aM+I)/λ_ab, integral required. It must be primitive for an actual tuple, reject otherwise.
2. Compute λ_ac=−det(Z,ZM)>0. Solve Z(c M+I)≡0 mod λ_ac. By same lemma, at most one c in interval. Compute X=Z(cM+I)/λ_ac, integral primitive required.
3. Set b=det(X,Y), check positive dyadic b, all coprimality, aX+cY=bZ, actual normalized equality and (if desired) prime-factor masks. These are necessary, and correct actual tuple is uniquely recovered. This is an injective recovery on fixed M,Y; changing basis T conjugates M and transforms all rows, so count of representations must not be treated as count of distinct tuples without quotient.

At cap m~Z^18,a~Z^13,b~Z^15,c~Z^17, λ_ab~mab/c=Z^29 and λ_ac~mac/b=Z^33, much larger than the respective a,c intervals. Thus injectivity is unconditional in actual cap, including nonfundamental discriminant. For generic other scales where a or c intervals may exceed λ, retain O(1+A/λ_ab), O(1+C/λ_ac), rather than claim unique.

## Aggregate limitation

One can choose a reduced representative of the positive definite form Q_M (discriminant −3m²−4k, up to primitive content), transforming rows accordingly. For fixed m,k and representative M, Y norm λ_ab~mAB/C, so by standard reduced lattice volume the balanced count of candidates is roughly λ_ab/m=AB/C (cap Z11); this is only a heuristic balanced scale, not a uniform class count (cusps/nonmaximal orders require care). Number of possible representatives across m,k can be ~M²K (cap Z41). Thus injective M,Y recovery alone has no aggregate gain beyond earlier ideal-divisor routes. The necessary rare congruence a derived from primitive row and λ, followed by c, remains the actual arithmetic bottleneck. In basis sending primitive Y to (1,0), the first congruence gives a s+1≡0 mod λ with M_11=s and M_12=−λ, and determinant yields λ | (m²+k)a²+ma+1, recovering norm-divisor condition; no independent density. This note does not claim any curve cover, moment transfer, or endpoint count.

Independent internal review passed exact cyclic signs, primitive gcd recovery and finite actual reconstruction. No aggregate matrix count asserted.
