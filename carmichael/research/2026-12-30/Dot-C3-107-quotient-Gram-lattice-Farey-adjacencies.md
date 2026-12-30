# C3-107 — A primitive two-dimensional quotient lattice and three simultaneous Farey adjacencies

**Status.** Exact algebraic-geometric reformulation derived independently from the normalization and cross-checked by AI reviewers. It does not yield a new counting bound by itself. In particular, one cyclic unimodular basis recovers the existing edge factorization.

Let \(a<b<c\), \(m,k>0\) be an actual normalized triple with \(\gcd(a,b,c)=1\), satisfying
\[
kabc=m(ab+bc+ca)+a+b+c.
\]
Set \(D=m^2+k\), \(\Delta=3m^2+4k\), and use the positive symmetric edge factors \(e_{xy}=kxy-m(x+y)-1\). If \(z\) is the remaining vertex, then \(z e_{xy}=mxy+x+y\).
The exact product identities are
\[
e_{ab}e_{ac}=Da^2+ma+1=P(a)
\]
and the two cyclic analogues. For example with \(h=ak-m,p_0=am+1\), \(e_{ab}=hb-p_0,e_{ac}=hc-p_0\) and \(hbc=p_0(b+c)+a\) give their product \(p_0^2+ah\).

## 1. Positive quotient lattice

Define an even integral symmetric Gram matrix
\[
\mathcal G=\begin{pmatrix}
2e_{bc}&-(mc+2)&-(mb+2)\\
-(mc+2)&2e_{ca}&-(ma+2)\\
-(mb+2)&-(ma+2)&2e_{ab}
\end{pmatrix},\qquad
\mathbf r=(a,b,c)^{\mathsf T}.
\]
The equations \(a e_{bc}=mbc+b+c\) and their cyclic versions give \(\mathcal G\mathbf r=0\). For example, the principal cofactor at the first row is
\[
4e_{ca}e_{ab}-(ma+2)^2
=4P(a)-(ma+2)^2=\Delta a^2.
\]
The other two principal cofactors are \(\Delta b^2,\Delta c^2\). Positive first and second leading principal minors and the kernel show that \(\mathcal G\) is positive semidefinite of rank two. Since its symmetric adjugate has rank one and image spanned by \(\mathbf r\), the principal cofactors give
\[
\operatorname{adj}\mathcal G=\Delta\mathbf r\mathbf r^{\mathsf T}.
\]

The primitive vector \(\mathbf r\) can be completed to a unimodular integer basis. Thus the quotient
\(\mathscr L=\mathbf Z^3/\mathbf Z\mathbf r\) is free of rank two, with a positive definite even integral bilinear form \(S\) induced by \(\mathcal G\). Choose a basis of the quotient whose integer lifts, followed by \(\mathbf r\), have determinant \(1\). Transformation of the adjugate under this unimodular congruence (or direct determinant expansion) gives \(\det S=\Delta\). Its orientation can be expressed without a basis by
\[
[x,y]=\det(\mathbf r,\tilde x,\tilde y)
\]
for arbitrary integer lifts. This is independent of lifts and is a unimodular alternating form on the quotient.
Writing \(v_a,v_b,v_c\) for the images of the three coordinate vectors,
\[
[v_b,v_c]=a,\qquad [v_c,v_a]=b,\qquad [v_a,v_b]=c,
\qquad a v_a+b v_b+c v_c=0.
\]

## 2. Integral operator and simultaneous adjacencies

In an oriented quotient basis,
\[
S=\begin{pmatrix}2x&y\\y&2z\end{pmatrix},
\qquad \Omega=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad
J=-\Omega^{-1}S .
\]
Then \(J^2=-\Delta I\), and \([Jv,w]=S(v,w)\) for all quotient vectors. Since \(4xz-y^2=\Delta\equiv-m^2\bmod4\), \(y\equiv m\bmod2\). Hence
\[
W=\frac{mI+J}{2}
\]
is an integer endomorphism of the quotient lattice, and \(W^2-mW+DI=0\), \(\operatorname{tr}W=m\), \(\det W=D\).

Most notably, the off-diagonal coefficients of \(\mathcal G\) give the exact relations
\[
\boxed{[Wv_b,v_c]=[Wv_c,v_a]=[Wv_a,v_b]=-1.}
\]
Indeed, for the first relation,
\(2[Wv_b,v_c]=m[v_b,v_c]+S(v_b,v_c)=ma-(ma+2)=-2\), and the other two are cyclic. Thus each displayed pair is an integer basis (with the orientation reversed), and every \(v_a,v_b,v_c\) is primitive. This statement is exact, not an asymptotic approximation of slopes by neighboring Farey fractions. No prime splitting, unit distribution, or ideal-class assumption is required.

## 3. Why using just one of the bases does not yet save a power

For clarity, choose the (reversely oriented) basis \(e_1=Wv_b,e_2=v_c\). In these coordinates, \(v_b=(-a,y)\), where \(\gcd(a,y)=1\) by primitivity. Denote the matrix of \(W\) in this basis by \((w_{ij})\). Since \(Wv_b=e_1\), the second row satisfies \(-a w_{21}+y w_{22}=0\), so \(w_{21}=y z_1,w_{22}=a z_1\) for some integer \(z_1\). The first row satisfies \(a w_{11}-y w_{12}=-1\); the determinant \(D\) then implies \(z_1=-D\). Using trace \(m\),
\[
W=\begin{pmatrix}m+aD&P(a)/y\\-Dy&-aD\end{pmatrix},
\qquad v_a=(b,-(by+c)/a).
\]
The adjacency \([Wv_c,v_a]=-1\), computed in this basis with orientation sign \(-1\), gives
\[
(P(a)/y)c=-((am+1)b+a)=-e_{ab}c.
\]
Hence \(P(a)/y=-e_{ab}\) and \(y=-e_{ac}\); their product is the original edge norm factorization again.

This makes the remaining mathematical question precise. It is not enough to expand one unimodular basis. One would need a genuine counting advantage from the **simultaneous** three-basis structure, for example a uniformly effective reduced-basis description or a joint integral recurrence with fewer freely variable parameters. No such advantage is established in this note.
