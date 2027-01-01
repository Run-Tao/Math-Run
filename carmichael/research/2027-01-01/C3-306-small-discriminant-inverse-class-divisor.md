# C3-306: Small inverse-class norms in the simultaneous small-discriminant order
January 1, 2027. Restricted aggregate for invertible actual ideals. This is not a count of all actual tuples, and is not the small simultaneous-form-minimum theorem.

## Setup
Fix an actual cell (a\asymp A,k\asymp K), with pairwise coprime positive (a,b,c), (b,c\asymp B\ge A), and positive integers (m,k) satisfying
\[
 kabc=m(ab+ac+bc)+a+b+c.
\]
Write (s=b+c,q=bc,E=q+as,D=1+a^2k,h=ak-m>0,u=am+1=D-ah).
The simultaneous chart gives (hE=Ds+a) and (hq=us+a). In the imaginary quadratic order
\[
 \mathcal O=\mathbf Z[\theta],\qquad \theta^2-\theta+D=0,\quad \Delta=1-4D<0,
\]
let (I=\langle\beta,\gamma\rangle_{\mathbf Z}), where (\beta=a+b\theta,\ \gamma=a+c(1-\theta)). Its norm (integral index) is (E) since the ordered coefficient matrix has determinant (-E). It is an integral ideal: the multiplication-by-(\theta) matrix in this basis is
\[
 \begin{pmatrix}1-u&y\\-x&u\end{pmatrix},\qquad
 x=(Db^2+ab+a^2)/E,\quad y=(Dc^2+ac+a^2)/E,
\]
all integers by the core and cofactor identities. In particular (N(\beta),N(\gamma)\ll DB^2), (E\asymp B^2).

In this note, retain only tuples for which (I) is invertible as an (\mathcal O)-ideal. Define (n_{\min}(I)) to be the minimum norm of a primitive integral invertible ideal in the inverse ideal class of (I). For maximal order every nonzero (I) is invertible, but not for a general order. For an invertible class a primitive inverse representative exists with norm (O(\sqrt{|\Delta|})=O(\sqrt D)): choose a nonzero short element (\alpha_0\in I) by the elementary planar lattice area bound, so (N(\alpha_0)\ll N(I)\sqrt{|\Delta|}); the integral ideal (\alpha_0 I^{-1}) belongs to the inverse class and has norm (O(\sqrt{|\Delta|})); division by any positive integer content preserves the class, invertibility and decreases norm. Thus for each inverse class choose once and for all a primitive integral ideal representative (J) of minimum norm (n=n_{\min}) (the choice is independent of the tuple within a class).

## 1. Divisor completion at fixed inverse class
As (IJ=(\alpha)), choose a generator (\alpha\in\mathcal O); (N(\alpha)=En) by multiplicativity of norms of invertible ideals. Since (J\bar J=n\mathcal O), the elements
\[
 \lambda_1=n\beta/\alpha=x_1+y_1\theta,\qquad
 \lambda_2=n\gamma/\alpha=x_2+y_2\theta
\]
are an ordered integral basis of (\bar J). Their coefficient determinant is exactly (-n): multiplication by (n/\alpha) has positive real determinant (N(n/\alpha)=n/E), whereas the ordered original basis has determinant (-E). Thus
\[
 x_1y_2-x_2y_1=-n.
\]
The identity (J\bar J=n\mathcal O) is valid for primitive invertible ideals of a quadratic order (e.g., their primitive HNF and multiplicativity of norms show inclusion and equal index). Primitivity of (\bar J) implies its HNF is ((n,\theta+\eta)): if an ideal HNF is ((d,r+t\theta)), stability by (\theta) forces (t\mid d,r), and primitivity forces (t=1). Consequently (\gcd(y_1,y_2)=1), as the (\theta)-coefficient projection of (\bar J) is all of (\mathbf Z).

Also
\[
 |\lambda_i|\ll \sqrt{nD},\qquad |y_i|\ll\sqrt n.
\]
Indeed (N(\beta),N(\gamma)\ll DB^2) and (N(\alpha)=En\asymp B^2 n), while (|\Im\theta|\asymp\sqrt D).

Write (\alpha=r+t\theta), (r,t\in\mathbf Z). Since the constant coefficient of (\beta=\alpha\lambda_1/n) is (a), and the sum of the constant and (\theta) coefficients of (\gamma=\alpha\lambda_2/n) is also (a), one has
\[
 \begin{pmatrix}
 x_1&-D y_1\\
 x_2+y_2 &x_2+(1-D)y_2
 \end{pmatrix}
 \binom r t=an\binom11.
\]
The determinant of this matrix is exactly (a h n>0). To see the sign and factor without approximation, its analogue for the natural ordered basis (\beta,\gamma) is
\[
 \begin{pmatrix}a&-Db\\a&a+Dc\end{pmatrix}
\]
with determinant (a(a+Ds)=a hE). The replacement of both basis elements by (n/\alpha) times themselves composes the two linear maps with multiplication by (n/\alpha), whose determinant is (n/E).

Cramer's rule gives the exact integer conditions
\[
 h r=x_2+y_2+D(y_1-y_2),\qquad
 h t=x_1-x_2-y_2.
\]
Eliminating the (x_i) using (x_1y_2-x_2y_1=-n) yields
\[
 h\mid -n-y_1y_2-D(y_1-y_2)^2.                 \tag{1}
\]
The right side is strictly negative, with no exceptional (n=1) case: (y_1y_2\ge -(y_1-y_2)^2/4) and (D>1/4).

Fix (a,k,J,y_1,y_2). Equation (1) gives only (X^\epsilon) choices for (h>0) by the integer divisor bound; all quantities have polynomial height. The integer solutions to (x_1y_2-x_2y_1=-n) lie on a single affine progression
\[
 (x_1,x_2)=(x_{10},x_{20})+z(y_1,y_2),\qquad z\in\mathbf Z,
\]
since the (y)-row is primitive. For each (h), the determinant of the displayed coefficient matrix must equal (a h n). It is a nonconstant quadratic in (z) with leading coefficient (y_1y_2) if both (y_i\ne0). If (y_1=0), then (y_2=\pm1,x_1y_2=-n), and the determinant is linear with slope (-n); if (y_2=0), it is linear with slope (n) by the same determinant identity. Hence there are at most two possible (z) in all cases. The Cramer equations recover (\alpha), then (\beta,\gamma) and the original sorted (b,c), and (m=ak-h). Choices of a generator of (IJ) cannot invalidate this upper bound: select any one generator per tuple; the ordered (\lambda)-basis and (h) recover the tuple. This proves
\[
 \boxed{\#\{\text{actual tuples in fixed }(a,k)\text{ and class }[I]\}
 \ll_\epsilon X^\epsilon n_{\min}(I).}                  \tag{2}
\]

## 2. Aggregate over small inverse-class norms, even in a nonmaximal order when I is invertible
A primitive ideal of norm (n) has HNF ((n,\theta+\eta)) and necessarily
\[
 \eta^2+\eta+D\equiv0\pmod n.
\]
Distinct HNF residues (\eta\bmod n) give different ideals. Write (\Delta=f^2\Delta_K), where (\Delta_K) is the fundamental discriminant. Here (Delta) is odd. For odd (p^e\parallel n), the congruence is equivalent to a square root of (Delta). If (e\le v_p(\Delta)), its number of roots is (p^{\lfloor e/2\rfloor}\); if (e>v_p(\Delta)) it is zero for odd valuation and at most (2p^{v_p(f)}) otherwise. Since (v_p(\Delta)=2v_p(f)+v_p(\Delta_K)) and (v_p(\Delta_K)\le1) for odd (p), this is bounded by (2p^{\min(v_p(f),\lfloor e/2\rfloor)}). At 2 the polynomial derivative (2\eta+1) is odd, so the count is at most two. Therefore the number of primitive ideal HNF residues of norm (n) satisfies
\[
 r_\Delta(n)\ll_\epsilon X^\epsilon\sum_{d\mid f,\ d^2\mid n}d.
\]
This counts all primitive integral ideals and so safely bounds the chosen invertible representatives without any class number assertion. In particular for any (L\ge1), including nonmaximal orders,
\[
 \sum_{n\le L} n r_\Delta(n)
 \ll_\epsilon X^\epsilon\sum_{d\mid f,d\le\sqrt L}
 d\sum_{n\le L,d^2\mid n}n
 \ll_\epsilon X^\epsilon L^2\sum_{d\mid f}1/d
 \ll_\epsilon X^\epsilon L^2.
\]
Combining with (2) gives the per-((a,k)) bound
\[
 \boxed{\#\{\text{actual tuples with }I\text{ invertible and }n_{\min}(I)\le L\}
 \ll_\epsilon X^\epsilon L^2.}                         \tag{3}
\]
At adjacent (A=T^{3-\delta},B=T^3,M=T^{4+\delta/3},K=M/A,\rho=A/B), summing over (a,k) gives (X^\epsilon M L^2), which meets the target (MB\rho^{1/3}) whenever (L\le B^{1/2}\rho^{1/6}).

## 3. Noninvertibility cannot be silently omitted
A genuine normalized tuple from a three-prime Carmichael number is (a=1,b=3,c=8,m=12,k=18), giving (13\cdot37\cdot97=46657). Then (h=6,D=19,u=13,E=35,\Delta=-75), and (I=(35,\theta-23)) in (\theta^2-\theta+19=0). The overorder element (\omega=(\theta+2)/5\notin\mathcal O) stabilizes (I): its products with the displayed generators are (14+7\theta) and (-4\theta-13), both in (I) by evaluation (\theta\equiv23\pmod{35}). Thus (I) has a larger multiplicator ring than (\mathcal O), and cannot be an invertible (\mathcal O)-ideal. Equivalently its norm form has content 5 ((x=5,y=35,2u-1=25)). All nonzero ideals in the maximal order are invertible, but the generic nonmaximal case requires the restriction in (3), with any noninvertible sector handled separately.

## 4. Scope
This uses the order of small discriminant (1-4D=-3-4ka^2) from the simultaneous torus/ideal chart. It is not the earlier imaginary norm class construction of discriminant (-3m^2-4k), nor the small-minimum theorem for (F) of determinant (ah). Its class-norm threshold (B^{1/2}\rho^{1/6}) is in a different invariant and is numerically smaller than the small-(F)-minimum threshold (B^{2/3}\rho^{5/9}); neither sector is asserted to contain the other. It provides a distinct exact structural deletion only. At the end of Sections 1–4, generic larger minimum norms and the noninvertible ideals are not yet counted at the target scale. Section 5 below extends the small weighted sector to the exact multiplier order. No global exponent change or priority claim.


## 5. Exact multiplier order: extension to noninvertible original ideals
There is a way to retain even the noninvertible original \(I\)'s without assuming invertibility in \(\mathcal O\). Let
\[
 g=\gcd(x,y,2u-1)\ge1
\]
be the content of the small-discriminant norm form in the natural basis. It is odd and \(g^2\mid \Delta\), since \(4xy-(2u-1)^2=4D-1\). Put
\[
 \theta'=\frac{\theta+(g-1)/2}{g},\qquad
 \mathcal O'=\mathbf Z[\theta'],\qquad
 \Delta'=\Delta/g^2,\quad D'=(1-\Delta')/4.
\]
Then \(\theta'^2-\theta'+D'=0\) with integral \(D'\), because \(\Delta\equiv1\pmod4\) and \(g\) is odd. The order \(\mathcal O'\) contains \(\mathcal O\) with index \(g\). The displayed multiplication matrix for \(\theta\) shows that \(\theta'\) preserves \(I\): after adding \((g-1)/2\) to the diagonal, every entry is divisible by \(g\); for the diagonal this follows from the odd quotient \((2u-1)/g\). Thus \(I\) is an integral ideal of \(\mathcal O'\) of norm \(gE\).

In fact \(\mathcal O'\) is exactly the multiplier ring of \(I\). That multiplier ring is an order (its elements preserve the rank-two integer lattice and hence are algebraic integers). If it were a strictly larger order of index \(d>1\) over \(\mathcal O'\), its discriminant would be \(\Delta'/d^2\) and, since the discriminants are odd, \(d\) is odd and it would contain the generator
\[
 \theta''=(\theta'+(d-1)/2)/d.
\]
Stability by \(\theta''\) would force \(d\) to divide the two off-diagonal entries \(x/g,y/g\) and the diagonal difference \((2u-1)/g\) of the multiplication matrix of \(\theta'\). This contradicts the definition of \(g\).

For completeness, a proper ideal (one whose multiplier ring is exactly the current quadratic order) is invertible here. Divide its integer content first to reduce to a primitive proper ideal \(J_0=(n_0,\theta'+\eta_0)\). Write \(f_0=\eta_0^2+\eta_0+D'\), a multiple of \(n_0\). If a prime \(p\mid\gcd(n_0,2\eta_0+1,f_0/n_0)\), then \((\theta'+\eta_0)/p\) preserves both generators of \(J_0\): the second uses
\[
 (\theta'+\eta_0)^2=(2\eta_0+1)(\theta'+\eta_0)-f_0.
\]
But that element lies outside \(\mathcal O'\), contradicting properness. Therefore this gcd is 1. The product \(J_0\bar J_0/n_0\) is the integral ideal generated by \(n_0,\theta'+\eta_0,\bar\theta'+\eta_0,f_0/n_0\); the three indicated integer elements have gcd 1, so this product equals \(\mathcal O'\). Hence \(J_0\) is invertible; multiplying back by the original integer content preserves invertibility. In particular the actual \(I\) is invertible over its exact multiplier order \(\mathcal O'\), not necessarily over \(\mathcal O\).

### Re-derived completion over \(\mathcal O'\)
For a fixed actual cell \(a,k\), fixed content \(g\), and a fixed ideal class of \(I\) in \(\mathcal O'\), let \(J'\) be a primitive minimum-norm integral inverse representative, norm \(n=n_{\min}'\). Then \(IJ'=(\alpha)\), \(N(\alpha)=gEn\), \(\alpha\in\mathcal O'\). The ordered elements
\[
 \lambda_1=n\beta/\alpha,\qquad \lambda_2=n\gamma/\alpha
\]
are an integral basis of \(\bar J'\). Their coefficient determinant in \(1,\theta'\) is \(-n\) (the natural determinant in this basis is \(-gE\), and \(N(n/\alpha)=n/(gE)\)). Write
\[
 g\lambda_i=X_i+Y_i\theta,\qquad g\alpha=R_0+T_0\theta.
\]
All coefficients are integral, \(X_1Y_2-X_2Y_1=-gn\), and \(\gcd(Y_1,Y_2)=1\) because the \(Y_i\) are exactly the \(\theta'\)-coefficients of the primitive integral basis \(\lambda_i\). Moreover
\[
 |\lambda_i|\ll \sqrt{nD/g},\qquad |Y_i|\ll\sqrt{ng},
\]
by \(N(\beta),N(\gamma)\ll DB^2,\ N(\alpha)=gEn\) and \(|\Im\theta'|\asymp\sqrt D/g\).

Now \(\beta=(g\alpha)(g\lambda_1)/(g^2n)\) and similarly for \(\gamma\). The same two constant-coefficient constraints as in section 1 give the matrix
\[
 B_0=\begin{pmatrix}
 X_1&-DY_1\\X_2+Y_2&X_2+(1-D)Y_2
 \end{pmatrix}
\]
on \((R_0,T_0)\), with right side \(ag^2n(1,1)^T\). Its determinant is \(ahgn\), since the multiplier from the natural basis to \(g\lambda_i\) is \(gn/\alpha\), of norm \(gn/E\). Thus Cramer's rule gives
\[
 hR_0=g[X_2+Y_2+D(Y_1-Y_2)],\qquad
 hT_0=g[X_1-X_2-Y_2].
\]
Here \(\gcd(h,g)=1\): each prime dividing \(g\) has \(2u\equiv1\) and \(hb\equiv u\) modulo that prime, so is prime to \(h\). Consequently \(h\) divides both bracketed quantities. Eliminating \(X_i\) gives the exact nonzero divisor
\[
 h\mid -gn-Y_1Y_2-D(Y_1-Y_2)^2<0.
\]
The strict sign is immediate from \(Y_1Y_2\ge -(Y_1-Y_2)^2/4\). Fixed primitive \(Y\)-row gives \(X_i\) on a single integer progression with steps \(Y_i\), and the required determinant \(ahgn\) is nonconstant quadratic, or linear of slope \(\pm gn\) when one \(Y_i=0\), exactly as before. Therefore each \(Y\)-row gives divisor-many \(h\), then at most two \(X\)-rows, then the Cramer solution and the tuple. The per-class bound is now \(X^\epsilon gn\).

The HNF root argument of section 2 applies in \(\mathcal O'\) with its own discriminant \(\Delta'\) (still odd). Thus for fixed \(g\) and \(n'_{\min}\le L\), the per-cell aggregate is \(X^\epsilon gL^2\). The possible \(g\)'s divide the conductor of \(\mathcal O\), since \(g\) is odd and \(g^2\mid\Delta=f^2\Delta_K\); hence there are divisor-many. In particular the entire weighted class sector
\[
 g(n'_{\min})^2\le B\rho^{1/3}
\]
meets the desired per-cell \(X^\epsilon B\rho^{1/3}\) bound when summed over \(g\), including the originally noninvertible ideals. The complementary larger weighted inverse-class minima remain open.

### Additional large-content deletion
Also, \(\gcd(a,g)=1\) since \(2u-1=2am+1\). Modulo \(g\), one has \(u\equiv 1/2,\ D\equiv1/4,\ ah=D-u\equiv-1/4\); using \(hb\equiv hc\equiv u\) yields \(b,c\equiv-2a\pmod g\). In the fixed \(a,k\) cell, \(g\) divides the polynomial-height \(\Delta\), so for \(g\ge G\) one may sum divisor-many \(g\), choose \(O(1+B/G)\) possible \(b\) in its congruence class, and recover divisor-many \(c,m\) at fixed \(a,b,k\) from \(E\mid (1+a^2k)b^2+ab+a^2\). This gives \(X^\epsilon(1+B/G)\) per cell; summing over \(a,k\) deletes \(g\ge \rho^{-1/3}\) at the endpoint scale (with the harmless \(1\) retained). It does not restrict small content to the invertible original case.

No global count is proved for the remaining larger weighted inverse-class norm sector.


## Independent audit

The geometric reviewer independently passed the entire theorem, including exact multiplier ring, proper-to-invertible reduction, scaled Cramer completion, weighted minimum norm sector, and large-content deletion. A separate reviewer independently passed Sections 1–4, including the concrete noninvertibility example. The coordinator independently checked the extension and the conductor-aware sums. This does not control the larger weighted class minima and is not a global exponent change or external human certification.

## Scope clarification: comparison with C3-301

The two invariants are different but the weighted deletion is not an additional disjoint sector on the named adjacent boxes. In the natural basis, the norm form Q_-(r,s)=N(rβ+sγ)/E equals F(r,s)+rs. For rs≥0, Q_-≥F; for rs<0, positivity of x,y and u≥1 gives Q_-≥min(x,y)≥min F (r,s are integers and both nonzero). Thus min F≤min Q_-. Over the exact multiplier order, the minimum of Q_-/g is the minimum inverse-class ideal norm n′: nonzero α∈I gives the integral inverse-class ideal α I^{-1}, and every integral ideal in that class has this form; a least-norm representative is primitive. Hence min F≤g n′. If g≤ρ^(-1/3) and g(n′)²≤Bρ^(1/3), then min F≤sqrt(B), which lies inside the C3-301 cutoff B^(2/3)ρ^(5/9) on the stated adjacent scales. The remaining g≥ρ^(-1/3) range is covered by the large-content deletion in Section 5. Therefore the class result is a structural counting and normalization alternative, not additional generic endpoint coverage over C3-301 and the large-content sector. This clarification was independently identified by the reviewer and arithmetic specialist and checked by the coordinator.

### 6a. Averaging the large-content bound
The separate content deletion of section 5 can be strengthened. For an actual content \(g\) we have \(g\) odd, \(\gcd(a,g)=1\), and \(g^2\mid -3-4a^2k\). Thus at fixed \(a,g\) the admissible \(k\)'s lie in one residue class modulo \(g^2\). If \(1\le G\le g\le\sqrt K\), this gives \(O(K/g^2)\) choices; the already established \(b\equiv-2a\pmod g\) gives \(O(B/g)\) choices in adjacent boxes. At fixed \(a,b,k\), the shifted cofactor identity and divisor factorization complete the actual tuple divisor-many as above. Summing \(a,g\) bounds this sector by
\[
 X^\epsilon A K B\sum_{g\ge G}g^{-3}\ll_\epsilon X^\epsilon MB/G^2.
\]
For \(g>\sqrt K\), first fix \(a,k\); only divisor-many \(g\)'s divide the fixed \(\Delta\), and \(O(1+B/\sqrt K)\) choices of \(b\) suffice. Thus this upper tail is \(X^\epsilon MB/\sqrt K\) in adjacent boxes. Since \(K\gg\rho^{-1/3}\) and \(K^{-1/2}\ll\rho^{1/3}\) there, the full content sector \(g\ge \rho^{-1/6}\) is endpoint-compatible, improving the earlier \(\rho^{-1/3}\) threshold. The objective remains local; no count of all larger inverse-class minima is inferred.

Independent review15 and the coordinator passed the averaging argument, including the large-g tail and all scales. The condition K^{-1/2}≪ρ^{1/3} holds in the named adjacent boxes.
