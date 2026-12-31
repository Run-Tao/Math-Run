# The fixed Eisenstein Hermitian triangle and its integral symplectic split

Research structural theorem, 31 December 2026. Two independent AI-assisted mathematical audits: PASS; external human peer review pending. This note changes the quadratic field to the fixed Eisenstein field and gives an exact positive Hermitian determinant $k$. It does not assert a new generic counting bound.

## 1. Integral Hermitian form

Use the already audited universal common lattice of an actual normalized tuple $a<b<c,m,k$, with $kabc=m(ab+bc+ca)+a+b+c$. Write $Q=ab+bc+ca$, $h=ak-m>0$, $N=am+1$, $t=1+a^2k$, $D_t=4t-1$, and $U_{ij}=ij k-m(i+j)-1>0$. The real reduced form has Gram
$$
 S=\begin{pmatrix}r&B/2\\B/2&C_0\end{pmatrix},\qquad 4rC_0-B^2=3m^2+4k,
$$
with $J=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$, $H=S-mJ/2$ integral. There are primitive integer vectors $u,v,w$ generating $\mathbb Z^2$, satisfying
$$
 av=cu-bw,\quad \det(u,w)=a,\quad\det(v,u)=b,\quad\det(w,v)=-c,
$$
$$
 u^THw=v^THu=1,\quad w^THv=-1,
$$
and real norms $U=U_{ab},V=U_{ac},U_{bc}$ for $u,w,v$, respectively. In particular $UV=N^2+ah$, $cU=Nb+a$, $bV=Nc+a$.

Put $\zeta=(1+i\sqrt3)/2$, $\mathcal O=\mathbb Z[\zeta]$, so $\bar\zeta=1-\zeta$, $\zeta^2=\zeta-1$, $\zeta^3=-1$. This is the Euclidean ring of integers in the Eisenstein field. On $L=\mathcal O^2$ define the Hermitian inner product, conjugate-linear in its first variable, with matrix
$$
 \mathcal T=S+(i\sqrt3m/2)J.
$$
It is integral over $\mathcal O$: the cross coefficient $(B+i\sqrt3m)/2=(B-m)/2+m\zeta$, and $B\equiv m\pmod2$ from $H\in M_2(\mathbb Z)$. It is positive definite because its leading minor is $r>0$ and
$$
 \det\mathcal T=rC_0-(B^2+3m^2)/4=k>0.
$$
Real vectors retain their old norm. In particular $\langle u,w\rangle=1+ma\zeta$, since $u^TSw=1+ma/2$; similarly $\langle v,u\rangle=1+mb\zeta$, $\langle w,v\rangle=-(1+mc\zeta)$.

This permits genuine $\mathrm{GL}_2(\mathcal O)$ reduction. For example, the standard four-dimensional lattice bound gives a nonzero vector with Hermitian norm $\ll\sqrt{k}$, since the real Euclidean covolume of $L$ with this metric is (3k/4). Such a vector may be genuinely complex: no short old real vector is implied. In a reduced complex basis one may reduce the cross term modulo its positive leading norm using the Eisenstein hexagonal fundamental cell. The resulting leading coefficient is $\ll\sqrt{k}$, and the remaining coefficient is determined by the cross term and determinant $k$. This is a new fixed-field reduction, not an estimate on the number of actual triples.

## 2. Equilateral triangle and primitive side

Let $P_1=u,P_2=\bar\zeta w,P_3=\zeta v$. Then the cyclic pairings become exactly
$$
 \langle P_1,P_2\rangle=ma+\bar\zeta,\qquad
 \langle P_2,P_3\rangle=mc+\bar\zeta,\qquad
 \langle P_3,P_1\rangle=mb+\bar\zeta.
$$
For the middle equality, $\zeta^2\langle w,v\rangle=-\zeta^2(1+mc\zeta)=mc+\bar\zeta$. All imaginary coefficients are thus $-\sqrt3/2$, independent of the size of the parameters.

Define weighted vertices $A'=cP_1,B'=bP_2,C'=aP_3$. The old triangle relation gives
$$
 C'=B'+\zeta(A'-B').
$$
Hence these three vertices form an exact equilateral triangle in one complex affine line for the Hermitian metric. Put $R=A'-B'=cu-b\bar\zeta w$. Its length satisfies
$$
 \langle R,R\rangle=c^2U+b^2V-2bc(ma+1/2)=Q.
$$
Indeed $c^2U=mabc+ac+bc$ and $b^2V=mabc+ab+bc$. Also
$$
 \langle R,B'\rangle=-b(a+c\zeta),\quad
 \langle R,A'\rangle=c(a+b\bar\zeta),\quad
 \langle R,C'\rangle=a(c\zeta-b\bar\zeta).
$$
All these side pairings are independent of $m$.

The vector $R\$ is primitive over $\mathcal O$. Suppose an Eisenstein prime $\pi$ divides both coordinates. Its divisibility of $\det(R,w)=ac$ and $\det(u,R)=-ab\bar\zeta$ forces $\pi\mid a$, since $b,c$ are coprime integers. Then $C'\equiv0\pmod\pi$ and $C'=B'+\zeta R$ imply $B'\equiv0\pmod\pi$. But $b$ is coprime to $a$ even over $\mathcal O$, and $w$ is primitive over $\mathcal O$ because it is primitive over $\mathbb Z$ (integer Bezout). This is a contradiction.

Thus extend $R$ to an Eisenstein unimodular basis ((R,e)), taking determinant one by adjusting a unit. Its Hermitian matrix has first coefficient $Q$, cross term $\eta=\langle R,e\rangle\in\mathcal O$, second coefficient $C_1>0$, and
$$
 QC_1-|\eta|^2=k.
$$
Because $\det(R,B')=abc\bar\zeta$, the coordinates of (B') in this basis are $(b\beta,abc\bar\zeta)$ with $\beta\in\mathcal O$ (both coordinates are multiples of (b)). The preceding pairing now gives
$$
 Q\beta+ac\bar\zeta\eta=-a-c\zeta.
$$
The integers $a,c$ are units modulo $Q\mathcal O$, since $Q\equiv bc\pmod a$, $Q\equiv ab\pmod c$. Consequently the exact complex residue is
$$
 \boxed{\ \bar\zeta\eta\equiv-c^{-1}-\zeta a^{-1}\pmod{Q\mathcal O}.\ }
$$
Changing $e$ by an integral Eisenstein multiple of $R$ shifts $\eta$ by $Q\mathcal O$, so it may be reduced in the hexagonal fundamental cell modulo $Q$, or by its two integer coefficients modulo $Q$.

The two inverse components are exact, not distributional assumptions. In the basis $1,\zeta$, they recover $c,a$ uniquely, since these are positive and less than $Q$. Then $b=(Q-ac)/(a+c)$ is recovered. The determinant equation gives $Q\mid |\eta|^2+k$; on substituting the residue and multiplying by $a^2c^2$, it is precisely
$$
 Q\mid k a^2c^2+a^2+ac+c^2.
$$
For pairwise coprime $a,b,c$ and $Q=ab+bc+ca$, this is equivalent to $Q\mid kabc-(a+b+c)$: substitute $b\equiv-ac/(a+c)\pmod Q$, with (a+c) a unit modulo $Q$. Thus this chart encodes, rather than removes, the original arithmetic condition.

## 3. Integral symplectic splitting

On the rank-four integer lattice underlying $L$ let
$$
 \Omega(x,y)=(2/\sqrt3)\Im\langle x,y\rangle.
$$
It is integral alternating. In the integer basis $x+\zeta y$, $x,y\in\mathbb Z^2$, its matrix is
$$
 \begin{pmatrix}mJ&H^T\\-H&mJ\end{pmatrix}.
$$
Its determinant is $k^2$, either by its Pfaffian or by realification of the Hermitian form. The plane $P=\mathbb Z P_1+\mathbb Z P_2$ has alternating Gram (-J). It is an integral unimodular summand: for any $x\in L$, the projection
$$
 x\mapsto\Omega(P_2,x)P_1-\Omega(P_1,x)P_2
$$
is integral, and the residual vector lies in the alternating orthogonal complement $K$. Hence $L=P\oplus K$ over $\mathbb Z$; $K$ has rank two with alternating Gram $\pm kJ$ in any basis of fixed orientation.

Let $\mathscr C$ denote multiplication by $\zeta$, an integral automorphism satisfying $\mathscr C^2-\mathscr C+I=0$. With $G=\Re\langle\cdot,\cdot\rangle$, one has $\Omega\mathscr C=G+\Omega/2$. Thus the $P$-block of $\mathscr C$ is
$$
 A=\begin{pmatrix}ma+1&V\\-U&-ma\end{pmatrix},\qquad\operatorname{tr} A=1,\quad\det A=t.
$$
In a complement basis with alternating Gram (-kJ), write its cross blocks as $D=\mathscr C_{21},E=\mathscr C_{12}$. Symmetry of the real Gram gives $E=-k\operatorname{adj}(D)$, and the upper-left block of the quadratic equation gives $\det D=-(t-1)/k=-a^2$.

More is exact: $P+\mathscr C P$ is the Eisenstein span of $u,\bar\zeta w$, whose quotient in $L=\mathcal O^2$ is $\mathcal O/a\mathcal O$ $primitive (u), and determinant (a\bar\zeta), a unit times (a)$. Since $L=P\oplus K$, this is $K/DP\cong(\mathbb Z/a\mathbb Z)^2$ as an abelian group. The integral Smith invariants of $D$ are therefore ((a,a)); (D/a) is unimodular of determinant (-1). Reorient and choose the complement basis to make $D=aI$, so now its alternating Gram is (kJ). The matrix and all real Gram blocks are exactly
$$
 \mathscr C=\begin{pmatrix}A&akI\\aI&I-A\end{pmatrix},\qquad
 G=\begin{pmatrix}G_P&-akJ\\akJ&kG_P\end{pmatrix},\quad
 G_P=\begin{pmatrix}U&ma+1/2\\ma+1/2&V\end{pmatrix}.
$$
In particular $\det G_P=D_t/4$. The complement does not contain an independently varying determinant or class parameter; its real Gram is a scaled copy of $G_P$.

## 4. An orthogonal pair of exact norms

In the last complement basis $(K_1,K_2)$, the third rotated vertex is
$$
 P_3=-P_1-P_2+c K_1-b K_2.
$$
To verify this, use $aP_3=c\mathscr C P_1-b(\mathscr C-I)P_2$; its $P$-part is ((-1,-1)) by $cU=Nb+a,bV=Nc+a$.

Thus the unweighted sum $T=P_1+P_2+P_3=cK_1-bK_2$ belongs to the complement. The alternating form of $T$ against all of $L$ has content exactly $k$, since ((c,-b)) is primitive and the complement Gram of $\Omega$ is (kJ). The weighted side $R=cP_1-bP_2$ from Section 2 has
$$
 \langle R,R\rangle=Q,\quad\langle T,T\rangle=kQ,\quad\langle R,T\rangle=0,
\quad \det(R,T)=Q\bar\zeta.
$$
The orthogonality follows from $\Omega(P,K)=0$ and the skew cross block of $G$. The determinant can also be expanded directly using the common triangle determinants. The vector $T$ is primitive over $\mathbb Z$, but not necessarily over $\mathcal O$. There is no assumption here that $\gcd(k,Q)=1$.

## 5. Scope, reduction obstruction, and possible counting direction

These identities split into two levels. Sections 1 and 3 hold in an enlarged factor-pair model even if $b,c$ do not exist as integers. In fact fix positive integers $a,m,k$ with $h=ak-m>0$, and any positive factor pair $UV=(am+1)^2+ah$. Then $UV\equiv1\pmod a$, so choose $dU\equiv1\pmod a$, $j=(dU-1)/a$. The elementary universal real form
$$
 [U,\ m-2j,\ (V+d^2U-d(ma+2))/a^2]
$$
is integral positive with discriminant $-(3m^2+4k)$, since its last numerator multiplied by $U$ is $a^2(m^2+k+j^2-mj)$. It has primitive vectors $u=(1,0),w=(d,a)$ with determinant $a$, pairing one, norms $U,V$. All Hermitian pair and symplectic-splitting identities then apply unchanged. Original real conjugation also exists in this enlarged model by construction.

Hence a short complex Hermitian basis or its symplectic complement alone does not enforce the missing divisibilities $h\mid U+N,V+N$, the integrality of $b=(U+N)/h,c=(V+N)/h$, or the pairwise-coprime and third triangle conditions. Sections 2 and 4 use the actual triangle, including those divisibilities. They are not asserted in the enlarged model. There is no inference that the short complex vector is a short real vector, nor that all positive forms of determinant $k$ correspond to actual Carmichael tuples.

The complex inverse chart does yield transparent restricted counting. For instance fix positive $q\$ coprime to $Q$, and let integers $\alpha,\beta$ represent the coefficients of $q\bar\zeta\eta\pmod Q$. Necessarily $Q\mid\alpha^2+\alpha\beta+\beta^2+kq^2\$, a strictly positive integer. Thus fixing $(k,q,\alpha,\beta)$ gives divisor-many $Q$ and uniquely recovers $a,c,b$ as above. Setting $q=a$ forces $\beta=-1$, $\alpha\equiv-ac^{-1}\pmod Q$, so the count for a short residue window $|\alpha|\le L\$ is $\ll_\epsilon X^\epsilon AK(1+L)\$. On near-balanced endpoint boxes this is useful only when $L\$ is at about the geometric mean of $a,b,c$; no generic short-residue guarantee is known. The two inverse-component short-interval distribution with the exact norm congruence and $Q=ab+bc+ca$ is a natural concrete arithmetic target, not a proved estimate.

All constructions are deterministic. No random class model, independence of congruence components, or generic small-minimum hypothesis is used.


## 6. O-content of the complementary vector and an actual sparse deletion

In the determinant-one basis $R,e$, orthogonality and det$R,T$=Q barζ give the coordinates of T as barζ(-η,Q). Its Eisenstein content ideal d therefore divides both η and Q, and also k=Q C1−η barη. Because T is primitive over Z, no rational prime p divides this content (equivalently d is not contained in (p)). Inert primes cannot occur in d. For a split rational prime, at most one of the two prime ideals above it can occur; its exponent is at most the rational valuation of gcd$k,Q$. For the ramified prime 3, at most one copy of its prime ideal occurs (two copies would make T divisible by 3), and if it occurs then 3 divides both k,Q. Consequently the positive integer Norm$d$ divides gcd$k,Q$. This explains the precise distinction between Z-primitivity and Eisenstein primitivity.

There is a direct actual-tuple pruning bound for this gcd. Put g=gcd$k,Q$; the complete equation gives g | a+b+c. Since a,b are units modulo Q, the residue x=b/a modulo g satisfies x²+x+1=0. The number of roots is at most 2^ω$g$: for p≠3, roots have nonzero derivative and at most two choices modulo p; for p=3 the only root modulo 3 has no lift modulo 9, by substituting x=1+3j. Here ω$g$ counts distinct prime factors.

For fixed a,b,k, the positive divisor identity
    Q | (1+a² k)b²+a(a+b)
follows by eliminating c from hQ=(1+a² k)(b+c)+a and Q=(a+b)c+ab. Thus there are divisor-many Q, and c and m are determined. Summing over all possible g≥G dividing k, and all a,b in their dyadic boxes, gives
    N(gcd(k,Q)≥G) ≪_ε X^ε A sum_{g≥G}^{O$K$} (K/g)(B/g+1)
                    ≪_ε X^ε (AKB/G+AK).
When AK≈M and B≫K, this is X^ε(MB/G+M). In the adjacent endpoint ray A=T^(3−δ), B,C≈T³, M=T^(4+δ/3), K=T^(1+4δ/3), the count is strictly below T⁷ for G=T^(δ/3+η) with fixed η>0 and sufficiently small ε. Thus O-content of T is controlled in an actual sparse deletion, unlike a blanket primitive assumption. This restricted estimate does not imply a generic primitive or global C3 count.

The content and sparse-deletion argument passed independent mathematical AI audit; no novelty claim is made for this elementary gcd bound.
