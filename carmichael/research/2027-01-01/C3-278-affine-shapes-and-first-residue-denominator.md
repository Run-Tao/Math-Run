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

## Curved shape labels: boundary factors and sparse first residues

**Scope.** Let $R=\mathbb Q[t_1,\ldots,t_\ell]$. A polynomial tuple satisfies
$$
kabc=m(ab+bc+ca)+a+b+c
$$
identically. We count distinct normalized positive integer tuples obtained at integer parameter inputs, with pairwise coprime distinct labels and $n=(am+1)(bm+1)(cm+1)\le X$. No primality condition or generic dominance assumption is made. Denominator-clearing constants may depend on the fixed polynomials but not the inputs. Extra parameter coordinates are unrestricted; multiple parameter choices giving a single tuple count only once. The first-residue sector is $0<m<P=abc$.

**Good factors.** Call an irreducible factor $F$ of one shape label good if the units of $R/(F)$ are precisely $\mathbb Q^\times$ and at least one of the two other labels is nonconstant modulo $F$. We only need this sufficient hypothesis; it is not a characterization of all forced divisors. For any selection of distinct nonassociated good factors, let $H$ be their squarefree product, choosing primitive integer-polynomial representatives.

**Boundary lemma.** $H\mid m$ in $R$. For instance, if $F\mid a$, reduction gives $mbc+b+c=0$, so $(1+mb)(1+mc)=1$ in the integral domain $R/(F)$. Both factors are constants by the unit hypothesis. If $b$ is nonconstant there, it is not a unit; the constant $mb$ must therefore vanish, and $m=0$ modulo $F$. The case of nonconstant $c$ is identical. Distinct irreducibles multiply in the UFD $R$. No conclusion about multiplicity beyond one is needed.

If $H\mid U$ and $H\mid m$ in $R$, where either $U=ab$ or $U=P$, write $U=H K$, $m=HJ$. Choose a single positive integer $D_0$ clearing coefficients of $K,J$. At each counted input, $H$ is a nonzero integer and divides $D_0 U$ and $D_0 m$. Consequently $\gcd(U,m)\ge |H|/D_0$ and $m\ge |H|/D_0$. All absolute values on polynomials hereafter refer to their evaluated values.

**Two-label consequence.** Suppose the selected factors divide $U=ab$, and along the inputs being counted $|U/H|\le C U^\eta$ for a fixed $0\le\eta<1$. Then
$$
d:=U/\gcd(U,m)\ll U^\eta,\qquad
X>U c m^3\gg U^{4-3\eta}.
$$
Thus $d\ll X^{\eta/(4-3\eta)}$. By the actual first-residue denominator estimate established separately, these tuples number
$$
O_{\epsilon,\mathrm{family}}\left(X^{\,1/4+3\eta/(2(4-3\eta))+\epsilon}\right).
$$
In particular $\eta\le4/21$ gives the endpoint exponent $1/3$ or better. This does not assert that all actual tuples arise from such polynomial factors.

**Symmetric consequence.** Select good factors from any of the three labels and suppose $|P/H|\le C P^\eta$. Now $m\gg P^{1-\eta}$, so $X>P m^3\gg P^{4-3\eta}$. Each shape yields at most one first residue, and the number of ordered shape triples with product $\le Y$ is $O(Y(1+\log Y)^2)$. The first-residue count is therefore
$$
O_{\epsilon,\mathrm{family}}\left(X^{\,1/(4-3\eta)+\epsilon}\right),
$$
which is strictly subendpoint whenever $\eta<1/3$. If $H$ equals $P$ up to a nonzero rational scalar, then $m/P$ itself is a rational-coefficient polynomial with fixed denominator on integer inputs, and hence is bounded below by a positive family-dependent constant. Such a family cannot populate the ultra-small tail.

**Genuinely nonlinear labels.** Let $a=t^2(t^2+u)$ and $b=u^2+t$, with positive integer parameters $t,u\asymp T$. The three factors $t$, $t^2+u$, and $u^2+t$ are distinct and irreducible. Each quotient ring is a polynomial ring (including any extra variables). The other label restricts nonconstantly: modulo $t$, $b=u^2$; modulo $u+t^2$, $b=t^4+t$; modulo $t+u^2$, $a=u^4(u^4+u)$. Hence
$$
H=t(t^2+u)(u^2+t)\asymp T^5,\qquad U=ab\asymp T^6,\quad U/H=t .
$$
Any polynomial completion $c,m,k$ at normalized integer inputs therefore has $m\gg T^5$, $n\gg T^{21}$, and $d\ll T\ll X^{1/21}$. Its distinct first-residue tuples number $O_{\epsilon,\mathrm{family}}(X^{9/28+\epsilon})$, even if the completion depends on additional parameters. This implication alone does not assert existence of a positive polynomial completion.

For comparison, nonempty growing-$d$ examples exist arithmetically with these curved labels. Specialize $u=t+1$, $t\ge3$, let $g=ab/t$, and choose $c=g-a-b>0$. Then $b=t^2+3t+1$ is coprime to $t$ and to $t^2+t+1$, the latter by subtracting $2t$ and noting $t^2+t+1$ is odd. Thus $(a,b)=1$. Every prime dividing $ab$ divides $g$, so $(c,ab)=1$ since $c\equiv-(a+b)\pmod g$. For $t\ge3$, $c>b,a$ (indeed $g/a=b/t$ and $b/t>t+3$). The coprime normalized shape has a unique positive representative $1\le m_0\le P$ and a positive integral $k$. The exact identity $\gcd(ab,m_0)=\gcd(ab,a+b+c)=g$ follows from the core congruence modulo $ab$ and invertibility of $ab+bc+ca$ there. Also $0<a+b+c=g<P$, so $m_0<P$ and $d=t$ exactly. This proves the small, genuinely growing denominator class is nonempty for true first residues, without asserting that these $m_0$ are polynomials or that their three raw factors are prime.

Independent review PASS: boundary factors and integer denominator clearing, symmetric and two-label exponents, nonlinear example and nonempty actual growing-denominator construction. No assumption of primality or generic cover.
