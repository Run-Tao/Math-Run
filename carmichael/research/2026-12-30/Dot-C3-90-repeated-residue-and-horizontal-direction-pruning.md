# Sparse repeated-residue sectors in the actual fixed-discriminant fibre

**Scope.** This is a restricted deletion of actual normalized Carmichael triples in the critical box, not an upper bound for the generic fixed-discriminant fibre or a new global exponent. We use the already audited lattice direction count and actual-line arguments of the 12/35 proof. The relevant lattice direction and actual-line arguments of the 12/35 proof are reproduced below for clarity; compare the [global proof-development note C3-38](Dot-C3-38-global-12-over-35-subdivision.md) and the [earlier manuscript](../../paper/C3-Manuscript-v2.1-58-over-169.tex). The prime and composite modulus proofs have both passed independent review.

## 1. Setting and result

Put X=T^35, with a,b,c,m,h,k positive integers, a<b<c, a,b,c pairwise coprime, h=ak-m, t=1+a^2 k, s=b+c, Q=bc+as. In the critical box
\[
A=T^4,\quad B=C=T^5,\quad M=T^7,\quad H=T^6,\quad K=T^3,
\]
with variables in fixed dyadic dilations of their scales, the full normalization is
\[
hQ=ts+a.
\]
Write v=c-b>0, so the actual positive discriminant is Delta=v^2. We count distinct normalized tuples (a,b,c,h,k,m).

**Proposition.** For arbitrary positive a in the indicated box, all actual tuples having another distinct actual tuple in the same box with the same (a,v) and s residue modulo a belong to a set of size
\[
O_\varepsilon(T^{67/6+\varepsilon}).
\]
No primality or squarefreeness assumption on a is needed. Consequently, outside these strictly power-smaller exceptional sectors, s is injective modulo a on each actual fixed-(a,Delta) fibre.

This does not imply a saving beyond the available K bound on that fibre: there are about A residue classes and K<A. It does not apply to all relaxed non-square discriminant candidates.

## 2. Affine carry lattice

For any d|a with d comparable to a, work modulo d^2. The full equation implies hQ congruent to s+a modulo d^2. As b,c are units modulo d, the low residue h0 is uniquely determined by
\[
h_0\equiv b_0^{-1}+c_0^{-1}\pmod d.
\]
Put b=b0+d i, c=c0+d j, h=h0+d n. Expanding the congruence to first order in d and dividing by d gives an affine congruence on (i,j,n). Its homogeneous difference lattice is
\[
\Lambda_{d,b_0,c_0}=
\{(I,J,N)\in\mathbb Z^3:N+I\bar b_0^2+J\bar c_0^2\equiv0\pmod d\}.
\]
Indeed the coefficients of the first derivatives with respect to b and c, divided by Q modulo d, are (h0 c0-1)/(b0 c0)=b0^{-2} and c0^{-2}; the h coefficient is 1. The other coefficients, including a, reduce correctly since d|a. This establishes the same affine lattice even when a or d is even or composite.

Its index is d; upon scaling the coordinates by widths W1=B/d, W2=C/d, W3=H/d, its determinant is d/P comparable to 1, where P=W1 W2 W3 is comparable to T^4. Thus W1,W2 are comparable to T and W3 to T^2. All occupied points lie in a translated bounded-radius box in these scaled coordinates.

## 3. Counting special low-residue cells

For prime a take d=a. For general a take d=a/gcd(2,a), still comparable to T^4. If two tuples have the same a,v and s modulo a, then
\[
b'-b=c'-c,\qquad a\mid 2(b'-b),
\]
so they are in the same (d,b0,c0) low cell. If b'=b, then c'=c. The unit Q modulo a^2s (from pairwise coprimality) and hQ congruent to s+a modulo a^2s fix h in a single residue class. The interval O(H) has length far smaller than a^2s, so h'=h. The full equation then fixes k and m, contradicting distinctness. Thus their nonzero difference direction has I=J !=0, |I|=O(T), |N|=O(T^2).

Write x=b0^{-1}, y=c0^{-1}. Such a low cell must support the congruence
\[
I(x^2+y^2)\equiv-N\pmod d,
\]
with x,y units. For prime a, I is a unit for large T; fixing x yields at most two y, so at most O(d) cells for each direction. There are O(T^3) choices of (I,N), hence O(T^7) special cells for each prime a.

For composite d put g=gcd(I,d). There are no solutions unless g|N. In that case divide by g and invert I/g modulo d/g. Fixing the unit x modulo d/g leaves y^2 equal to a specified residue; if this residue is not a unit there are no unit roots. Otherwise there are O(2^omega(d/g)) roots, since at an odd prime power there are at most two and at a 2-power at most four. Lifting x and y to residues modulo d multiplies the count by at most g^2. Therefore at most O_epsilon(T^epsilon d g) cells support the given direction. Since |I|<=const T is nonzero, g<=|I|, while the N-range is O(T^2); thus the number of N divisible by g is O(T^2/g+1)=O(T^2/g). Summing over I,N gives O_epsilon(T^{7+epsilon}) special cells at each a. Summing across a comparable to T^4 yields O_epsilon(T^{11+epsilon}) cells.

This count need not assume the other tuple survives any deletion. Mark all low cells in the original box admitting such a repeated tuple.

## 4. Weighted special-cell sum

Let lambda_1<=lambda_2<=lambda_3 be the successive Euclidean minima of the scaled homogeneous lattice. For r less than a fixed small constant, two linearly independent directions of scaled norm <=r have every minor bounded by O(r^2 T^3)<d. Their horizontal minor D=IJ'-JI' is nonzero: otherwise the two lattice congruences imply both remaining minors are zero modulo d and hence as integers, contradicting independence. Their horizontal columns are nonzero. Nor can both vertical coordinates N,N' vanish, since multiplication by the adjugate horizontal matrix would imply D x^2 congruent to zero modulo d despite x a unit and 0<|D|<d.

If such pairs exist, each U_i=r W_i is at least 1. For prime d, solving the two linear congruences for x^2,y^2 gives a unique pair of coefficient residues, and hence at most four unit inverse-residue pairs. The number of direction pairs is O(U1^2 U2^2 U3^2)=O(r^6 T^8). Thus for every prime a the number of its cells with lambda_2<=r is O(r^6 T^8).

For composite d, let e1 be the gcd of all four horizontal entries, and e2=|D|/e1. Smith normal form gives at most gcd(d,e1)gcd(d,e2) coefficient pairs modulo d, multiplied by a divisor-bound root factor. The average over d comparable to A satisfies
\[
\sum_{d\sim A}(d,e_1)(d,e_2)
\le 2A\sum_{f\mid e_1,\,g\mid e_2}
\frac{\varphi(f)\varphi(g)}{\operatorname{lcm}(f,g)}
\le2A e_1\tau(e_2).
\]
Here the first inequality counts positive multiples of the lcm, and d, e2 have polynomial size. Expanding e1=sum_{f|e1} phi(f), each admissible f is at most min(U1,U2), as both horizontal columns have nonzero entries. The weighted horizontal direction sum is at most
\[
O(U_1^2U_2^2)\sum_{f\ge1}\varphi(f)f^{-4}
=O(U_1^2U_2^2).
\]
The vertical coordinates give O(U3^2). The map a -> d=a/gcd(2,a) has multiplicity at most two and its possible ranges are within fixed dilations of A. Therefore, globally for all a,
\[
\#\{\text{cells}:\lambda_2\le r\}
\ll_\varepsilon T^{12+\varepsilon}r^6.
\]

For the special subset, split at r*=T^{-1/6}. The cells with lambda_2>r* contribute at most T^{11+epsilon}/r*. The smaller minima have convergent dyadic reciprocal cost
\[
\ll_\varepsilon T^{12+\varepsilon}(r^*)^5
\sum_{j\ge0}2^{-5j}.
\]
Hence for all a (or just primes)
\[
\sum_{\text{special cells}}(1+\lambda_2^{-1})
\ll_\varepsilon T^{67/6+\varepsilon}.
\]
For each prime the analogous sum is O_epsilon(T^{43/6+epsilon}).

## 5. Converting cells to actual tuples, with explicit preliminary deletions

A shortest nonzero lattice vector is primitive in the homogeneous lattice, and its orthogonal projection quotient is discrete of rank two, with projected successive minima at least sqrt(3)/2 times lambda_2 and lambda_3. To see this, lift projected independent vectors and adjust their components along the shortest vector within half its length; the lifted vectors remain independent with this shortest vector. The number of occupied parallel lattice lines in the bounded-radius affine box is consequently
\[
O((1+R_2)(1+R_3))=O(1+R_2+R_2 R_3),
\qquad R_i=1/\lambda_i.
\]
Minkowski's product estimate and det scaled lattice comparable to one give R2 R3=O(1), since R1>=R2>=R3. Thus the number of lines is O(1+lambda_2^{-1}).

Here is the actual-point bound on these lines, including its deletion costs. A shortest primitive direction (u,w,v_h)=(I,I+J,N) has |u|,|w|=O(T), by the first-minimum bound. Along its affine line, through an actual anchor, the physical coordinates are (b,s,h)=(b_*,s_*,h_*)+d j(u,w,v_h), j integral. In the following only, use s_good for the product of the primes occurring exactly once in s and not dividing a.

If w!=0, the integers e=w b-u s and f=w h-v_h s are constant. The congruence s|h b^2+a follows from the full equation. Consequently s divides D0=f e^2+a w^3. If D0!=0, divisor counting gives divisor-many positive s and hence j. If D0=0, then e!=0 and e^2 divides a|w|^3. Count the entire exception by fixing a,k,u,w,e, with divisor-many e. The polynomial
\[
P_2(s)=w^2Q
=u(w-u)s^2+[e(w-2u)+a w^2]s-e^2
\]
is nonconstant since P2(0)<0 and P2(s)>0 at actual points. It divides w^2(ts+a). The integer w^4t^2P2(-a/t) is divisible by P2(s), by substitution after multiplying by w^4 t^2, and is nonzero: at s=-a/t the real affine b,c have sum s, so P2(-a/t)/w^2 <=a^2/(4t^2)-a^2/t<0. This gives divisor-many s, and b,c,h,k,m follow. The total exception is O_epsilon(A K T^2 T^epsilon)=O_epsilon(T^{9+epsilon}).

If w=u=0, b,s fixed and h is unique by the unit Q modulo a^2s. If w=0,u!=0, use
\[
G(j)=(h_*+d v_h j)(b_*+d u j)^2+a\equiv0\pmod s.
\]
For each prime p|s with p not dividing a, p does not divide d. Both u,v_h cannot be zero modulo p: division of the homogeneous primitive direction (u,-u,v_h) by p would leave a nonzero homogeneous lattice vector, contradicting primitivity. If u is nonzero modulo p, evaluate G at the root of b_*+d u j modulo p to show G is nonzero; if u vanishes, then v_h and b_* are units and G has nonzero linear coefficient. Thus at most three roots modulo every prime dividing s_good, including p=2,3. CRT gives O(3^omega(s)) residue classes modulo s_good. The integer parameter interval has length O(B/d)=O(T), so each class has at most one point provided s_good is larger by a fixed power of T.

For prime a, first discard a|s at cost O_epsilon(A K(C/A+1)T^epsilon)=O_epsilon(T^{8+epsilon}), using fixed a,k,s and divisor-many h|ts+a (then b,c determined by s,Q). Discard also s having a square divisor >T^2 at cost O_epsilon(A K C/T)=O_epsilon(T^{11+epsilon}), by summing C/q^2 over integers q>T. The remaining powerful part of s is <=T^3, because for any prime exponent e>=2, e<=3 floor(e/2). Hence s_good is bounded below by a constant times T^2, as required. These exceptions and T^9 are all smaller than T^{67/6}.

For general a, discard gcd(a,s)>G0=T^{5/6} and a square divisor of s>S0=T^{5/3}. The large-gcd deletion is especially simple: for each fixed a, the number of possible positive s is at most
\[
\sum_{q\mid a,\,q>G_0}O(C/q)\ll_\varepsilon T^\varepsilon C/G_0.
\]
A fixed (a,k,s) allows divisor-many h|ts+a, and then b,c are determined by their sum and product; hence the cost is O_epsilon(A K C/G0)=O_epsilon(T^{67/6+epsilon}). This is sharper here than averaging common divisors of m,h. The square-divisor exception has the same cost O_epsilon(A K C/sqrt(S0))=O_epsilon(T^{67/6+epsilon}), by summing q^2|s with q>sqrt(S0). For the retained points,
\[
s_{\rm good}\gg C/(G_0 S_0^{3/2})=T^{5/3}\gg T.
\]
Thus constant-s lines are harmless, and the same T^9 exceptional-line count applies.

After these preliminary deletions, there are divisor-many actual tuples per occupied line. Multiplying the line bound by the weighted special-cell sum in Section 4 proves the Proposition for every a.

## 6. Optional near-gap extension

In the same low cell, suppose distinct actual points have |v'-v|<=d T^beta for a fixed 0<=beta<1. Their direction satisfies |I-J|<=T^beta, with I,J not both zero, and O(T) bounds on each. There are O(T^{1+beta}) horizontal direction choices. In the composite case put g=gcd(I,J,d); g|N is necessary. Modulo d/g, at each prime power at least one of I/g,J/g is a unit. Fix the other inverse residue and solve a unit square for the remaining one, then apply CRT and lift: again there are at most O_epsilon(d g T^epsilon) cells per direction. Summing N over multiples of g leaves O_epsilon(T^{7+beta+epsilon}) special cells per a. The tail split now uses r*=T^{-(1-beta)/6}; globally
\[
\sum_{\rm special}(1+\lambda_2^{-1})
\ll_\varepsilon T^{12-5(1-\beta)/6+\varepsilon}.
\]
With the same actual-line deletions, the exponent for all a is 12-5(1-beta)/6, since this is at least 67/6. It is strict for each fixed beta<1. This variant requires the same low b,c residues, not merely a small absolute discriminant difference between arbitrary different cells.

The same argument allows an alternative geometric cutoff: if the primitive horizontal slope (I,J)/gcd(I,J) has maximum absolute coordinate at most D=T^theta, 0<=theta<1, there are O(TD) horizontal directions, because for primitive height q there are O(q) signed pairs and O(T/q) possible positive multiples. This includes axis directions. The composite-modulus local count with g=gcd(I,J,d) and vertical summation is unchanged. Replace beta by theta in the preceding bounds. Thus all actual tuples whose low cell contains such a nonzero horizontal difference are removable at cost O_epsilon(T^{12-5(1-theta)/6+epsilon}). This does not concern the different-low-cell projective directions of the earlier C3-30 criterion.

**Limit.** This proof removes repeated-residue collisions and short difference directions in the actual square fibre. It does not control generic collisions across distinct low-residue cells, where a saving is still needed.
