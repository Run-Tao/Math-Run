# A reversible Euclidean descent for the normalized Carmichael fiber

Independently AI-cross-audited research note, 31 December 2026. The algebraic transformation and its inverse are proved below. Independent cross-audits by the review and newmethod lanes passed the identities. This is an exact descent in an expanded arithmetic state space, not an iteration proving the C3 endpoint.

## 1. The determinant and positive definite form

Let a<b<c be pairwise coprime positive integers, m,k>0, and suppose
  kabc = m(ab+bc+ca)+a+b+c.
Put N=am+1, h=ak−m, S=b+c, q=bc. Equivalently,
  hq=NS+a,    N+ah=1+a²k.
In particular h>0. Define
  U=hb−N=(Nb+a)/c,    V=hc−N=(Nc+a)/b.
These are positive integers. They satisfy
  Uc−Nb=a,   Vb−Nc=a,   UV−N²=ah.
Thus the matrix and vector
  G=[[V,−N], [−N,U]],   w=(b,c)^T
obey G w=(a,a)^T. The matrix is symmetric positive definite: V>0 and det G=ah>0.

We enlarge the state to a primitive positive vector w=(b,c)^T, an integral symmetric positive definite matrix G=[[V,−N], [−N,U]], and positive coefficients B,A satisfying
  G w=(B,A)^T.
We permit N to be signed. Two exact invariants are
  Δ=det G=UV−N²,   I=w^T G w=Bb+Ac.
The initial invariants are Δ=ah and I=aS.

## 2. Euclidean moves and reversal

If c>b, put P_c=[[1,0],[1,1]], w'=P_c^{-1}w=(b,c−b)^T, G'=P_c^T G P_c, and (B',A')^T=P_c^T(B,A)^T. Explicitly,
  N'=N−U, U'=U, V'=V+U−2N, B'=B+A, A'=A.
If b>c, use P_b=[[1,1],[0,1]] and the transposed symmetric formula:
  w'=(b−c,c)^T,
  N'=N−V, V'=V, U'=U+V−2N, B'=B, A'=A+B.

Every step preserves Δ, I, gcd(A,B), and primitivity of w. Positive definiteness is preserved by integral congruence, so U',V'>0 even after N changes sign. Both new coefficients remain positive. The signed off-diagonal parameter must be allowed; positivity of N is not an invariant.

The sum of the vector coordinates decreases by at least one, so the subtraction algorithm terminates at (1,1), since gcd(b,c)=1. It is reversible on its image: initially A=B=a. Each step adds one coefficient to the other. Whenever the terminal unequal coefficient pair is given, its larger coordinate identifies the last addition, and subtracting the smaller coordinate reverses that step. Continue to (a,a). This recovers the entire shear word and hence the original vector and matrix. Accelerated Euclidean division is simply a finite sequence of these moves.

## 3. Explicit terminal coordinates and heights

Let P=P_1...P_l=[[r,e],[t,u]] be the product of the successive shear matrices. It is nonnegative integral with det P=1 and
  (b,c)^T=P(1,1)^T.
Hence b=r+e, c=t+u. Put x=r+t, y=e+u. These are the positive column sums, so gcd(x,y)=1 and x+y=S. The final coefficient vector is a(x,y)^T. The identity
  rS−xb=ru−et=1
gives the crucial modular inversion
  xb≡−1 (mod S),   yb≡1 (mod S).

Writing the integral terminal off-diagonal parameter as N_t, the terminal matrix must be
  G_t=P^T G P=[[N_t+ax,−N_t], [−N_t,N_t+ay]].
Its determinant is Δ=a S N_t+a²xy. Since Δ=ah initially,
  h=S N_t+a xy,    N_t=(h−a xy)/S.
In particular, if h≪H,
  |N_t|≤aS/4+O(H/S),
  V_t=(h+a x²)/S>0,   U_t=(h+a y²)/S>0,
and all terminal matrix entries have size O(aS+H/S). When S≪m by a positive power, this is smaller by a positive power than the original N≈am (the H/S term is harmless since H≪am/b). This is a genuine numerical height reduction in the enlarged state space.

The inverse matrix is P^{-1}=[[u,−e],[−t,r]]. Conjugating G_t back, the original off-diagonal identity is
  N=bc N_t+a L,    L=xue+ytr=(bcxy−1)/S.
The last equality follows by expansion using ru−et=1, or from the preserved equation hbc=NS+a. Thus L is integral.

Conversely, from positive coprime x,y with S=x+y, the unique b in [1,S−1] with xb≡−1 mod S gives c=S−b. The matrix P is recovered explicitly by
  r=(xb+1)/S, t=x−r, e=b−r, u=c−t.
These are nonnegative integers and ru−et=1. Equivalently the reverse Euclidean coefficient algorithm recovers P. This proves the terminal representation is injective and reversible.

## 4. Exact residual congruence and counting formulation

The original constraint N+ah≡1 mod a² becomes
  Q N_t+a L≡1 (mod a²),    Q=bc+aS.
Since gcd(a,bc)=1, Q is a unit modulo a². Thus for each a,S,x (with b,c recovered as above), N_t has one prescribed residue modulo a². Its permitted h-interval of length O(H) gives an N_t-interval of length O(H/S), centered at −a xy/S.

Conversely choose a,S,x,N_t with x coprime to S, 1≤x<S, recover b,c, impose a<b<c, pairwise coprimality, h=S N_t+a xy>0, N=bc N_t+a L>1, and Q N_t+a L≡1 mod a². Then m=(N−1)/a and k=(N+ah−1)/a² are positive integers, and hbc=NS+a recovers the normalized equation. Primality of N,bm+1,cm+1 must still be imposed to recover actual Carmichael triples; the relaxed count omits it.

Therefore the endpoint requires an average sparsity estimate for the intersection between a unique a²-residue and an interval of length H/S at the moving center −a xy/S, with b the inverse residue of −x modulo S. Merely bounding the number of N_t by O(1+H/(a²S)) does not prove the endpoint: the dual x,y pair has the same entropy as b,c. Original equal coefficients have become unequal; N_t is often negative. The terminal state is not another canonical C3 tuple.

## 5. Middle splits and an invariant obstruction

One might seek a better split of the Euclidean word. Write P=P_L P_R, set u=P_R(1,1)^T and w=P_L^T(1,1)^T. Then w^T u=S and the middle matrix G_k=P_L^T G P_L satisfies G_k u=a w. Choose any integral complement v with det(u,v)=1. In that basis the Gram matrix is
  [[aS,aT], [aT,z]],    T=w^T v,
so preservation of Δ yields h=S z−aT².

The residue T modulo S is independent of the split and the chosen complement of determinant 1. Indeed v=P_R(0,1)^T is a complement with T=(P_R^T w)_2=y, and every other complement differs by an integral multiple of u. Consequently T≡y mod S for every split. In a generic balanced dual sector, min(x,y) is comparable to S, and no middle split can make |T| subpower by a Euclidean reparameterization alone.

This identifies a genuine invariant obstruction to naive recursive contraction: the signed matrix height decreases, but the modular inverse/carry and coefficient entropy survive exactly. A new average bound using these invariants, rather than formal iteration or treating coefficients as bounded, is needed to prove C3(X)≪X^{1/3+ε}.

## Audit status

Independent review and newmethod PASS: initial Gram identities; both Euclidean moves; SPD and positive RHS, invariant determinant and quadratic value; row/column sums and reversal; terminal determinant and height; S L=bcxy−1; final a² congruence. No unconditional global exponent improvement is claimed.
## Symbolic Lean verification

[C3GeneralizedEuclid.lean](C3GeneralizedEuclid.lean) proves eight universally quantified integer identities: the two subtraction steps, determinant and quadratic-value invariance, terminal determinant, inverse residue numerator, the dual coefficient identity, and reconstruction. Lean 4.19.0 compiled all declarations successfully (exit 0). The signed positivity, Euclidean reversal and counting assertions are mathematical arguments above; no endpoint estimate is certified here.
