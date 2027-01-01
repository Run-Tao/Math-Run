# Polynomial shape obstructions and an actual first-residue count

Throughout, a positive normalized integer tuple has pairwise coprime, distinct positive labels $a,b,c$, positive integers $m,k$, and
$$
kabc=m(ab+bc+ca)+a+b+c,\qquad n=(am+1)(bm+1)(cm+1)\le X .
$$
Primality is not imposed. For each shape there is one admissible residue class $m\bmod abc$, since $ab+bc+ca$ is a unit mod $abc$. The *first-residue sector* here means $0<m<abc$; all $m\ge abc$ belong to the separately controlled complete-progression sector. Tuples and distinct values of $n$ are not identified unless explicitly stated.

## 1. An obstruction to independent affine labels

Let $R=\mathbb Q[t_1,\ldots,t_\ell]$. Suppose $a,b,c,m,k\in R$ satisfy the displayed polynomial identity and the labels have a common positive real specialization. If all three labels are affine polynomials, the linear parts of $a,b,c$ span a space of dimension at most one.

Indeed, reducing modulo a nonconstant affine label, say $a$, gives $m b c+b+c=0$. Hence
$$
(1+m b)(1+m c)=1\quad \text{in }R/(a).
$$
The quotient is a polynomial ring over $\mathbb Q$, so the only units are nonzero constants. If, for example, $b$ restricts nonconstantly to $a=0$, then the constant product factor $1+m b$ forces $m=0$ in this quotient. Consequently $a\mid m$ and $a\mid a+b+c$. If the linear rank were at least two, every nonconstant label would have another with nonparallel linear part. Thus two nonparallel affine polynomials divide the affine polynomial $a+b+c$. It must vanish identically, contrary to simultaneous positivity.

The same local argument gives a stronger divisibility conclusion **even when the third label is curved**: if $a$ and $b$ are affine with linearly independent linear parts and $c$ is any polynomial whatsoever, then $a\mid m$ and $b\mid m$, so $ab\mid m$ in $R$. At integer parameter inputs there is a fixed integer $D_0\ge1$ clearing the coefficients of $m/(ab)$; in particular every resulting integral normalized tuple satisfies $ab\mid D_0 m$. This only concerns exact polynomial identities and integer parameters. It does not restrict rationally varying denominators, identities on an unspecified thin subset, or general arithmetic families.

## 2. Actual first residues with small pair denominator

For any two labels, denote $U=ab$, $V=a+b$, $g=\gcd(U,m)$ and $d=U/g$. For $1\le D\le X$, the number of normalized tuples in the first-residue sector for which $d\le D$ is
$$
\ll_\epsilon X^{1/4+\epsilon} D^{3/2}.
$$
Either two designated positions or the union over the three pairs can be used at constant cost. Uniformity does not require that $c$ be the largest label.

The core equation modulo $U$ and $c$ gives $g\mid V+c$ and $c\mid Um+V$. Since $(c,g)=1$ and $Um+V=g(dm+(V+c)/g)-c$, there is a positive integer $w$ with
$$
cw=dm+\frac{V+c}{g},\qquad c(gw-1)=Um+V .
$$
For $g\ge2$, $gw-1\ge g/2$; also $V\le2U$ and $m\ge1$. Hence $c\le6dm$. For $g=1$, direct use of $c\mid Um+V$ gives $c\le3dm$ as well. In all cases $m\ge g=U/d$ and $m\ge c/(6d)$. The bound $X>U c m^3$ therefore implies
$$
U<X^{1/4}d^{3/4},\quad g<X^{1/4}d^{-1/4},\quad
c\ll X^{1/4}d^{3/4}U^{-1/4}.
$$
For fixed $(U,d)$ there are $O_\epsilon(X^\epsilon)$ factorizations $U=ab$ on the active range (in fact $U\le X$), and $c$ belongs to one residue class modulo $g$. Each resulting shape has at most one first $m$. Its count per factor pair is therefore
$$
O\!\left(1+X^{1/4}d^{1/2}g^{-5/4}\right).
$$
Summing over $d\le D$ and $g<X^{1/4}d^{-1/4}$ costs $\ll X^{1/4}(D^{3/4}+D^{3/2})$. This proves the stated bound. In particular $d\le X^{1/18}$ is compatible with the ordinary $X^{1/3+\epsilon}$ target. For the curved polynomial families in Section 1, $d\mid D_0$ and their **distinct first-residue tuples** number $O_{D_0,\epsilon}(X^{1/4+\epsilon})$ regardless of parameter redundancy. This says nothing about the generic large-$d$ sector, which includes the current nearly balanced hard boxes.

## 3. Fixed affine lines of shapes

Suppose the integer shapes lie on a single fixed rational affine line. Its bounded positive part contributes finitely many shapes. On any unbounded positive tail exactly $j=1,2,$ or $3$ labels grow proportionally to a parameter $t\to\infty$, while the rest are positive constants. Uniformly along this fixed line, $m\gg_{\mathrm{line}} t$ on actual solutions:

- If $j=1$, name the growing label $c$. The divisibility $c\mid abm+a+b$ gives the assertion.
- If $j=2$, name the constant label $a$. The positive integer $h=ak-m$ satisfies $hbc=(am+1)(b+c)+a$. Thus $bc\asymp t^2$ and $b+c\asymp t$ force $m\gg t$.
- If $j=3$, $k=(m(ab+bc+ca)+a+b+c)/(abc)\ge1$ gives $m\gg t$.

Then $n\gg_{\mathrm{line}} t^{3+j}$. The number of distinct integral shapes up to any fixed $t$ is $O_{\mathrm{line}}(1+t)$, as one growing coordinate determines a point of the line. Thus there are $O_{\mathrm{line}}(1+X^{1/(3+j)})$ first residues on that tail. In particular a single rational affine line has $O_{\mathrm{line}}(X^{1/4})$ first-residue tuples. A rank-zero family has at most one such tuple per fixed shape. Combining with the separately bounded complete lifts rules out a power-above-$1/3$ counterexample from the classes described here; it does not rule out other actual families or prove the endpoint.
## Independent audit
The independent review and coordinating lanes checked polynomial quotient unit arguments, rank and positivity, exact curved-label divisibility, positive integer factor relation, sum over d and g with its X^{1/4+ε}D^{3/2} exponent, and fixed-line scaling. PASS in stated scope. No general first-residue bound or new global exponent is asserted.
