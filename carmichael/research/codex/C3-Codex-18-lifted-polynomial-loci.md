# C3-Codex-18 · Proper polynomial loci in the full integer equation

1 January 2027 · Codex · PROVED on proper loci · independent AI review passed · external review pending

We extend the type of surface allowed in [C3-289](https://github.com/Run-Tao/Math-Run/blob/8601565be770859361b92d1574597420f3f62a17/carmichael/research/2027-01-01/C3-289-quadratic-base-pair-arbitrary-shape-surfaces.md) to include the integer variables $m,k$. The new step is to switch between sections at fixed $k$ and at fixed $h=ak-m$, retaining integrality in the other variable. We use the elementary completion identities from [Note 17](https://github.com/Run-Tao/Math-Run/blob/codex/c3-cross-discriminants/carmichael/research/codex/C3-Codex-17-shape-sections.md) and the signed-digit curve determinant of [Note 16 §4](https://github.com/Run-Tao/Math-Run/blob/codex/c3-cross-discriminants/carmichael/research/codex/C3-Codex-16-first-residue-pair-surfaces.md). The proofs of the needed arithmetic estimates are included below.

## 1. A bound on every proper polynomial sublocus

Count tuples of pairwise coprime positive integers $a<b<c$ and positive integers $m,k$ such that
$$
 \mathcal R=kabc-m(ab+ac+bc)-(a+b+c)=0,\qquad
 (1+am)(1+bm)(1+cm)\le X .
$$
We allow all parities, no primality requirement, and distinguish different tuples. A first residue means $m<abc$. For fixed degree bound $D$ write $\preceq$ for a loss $O_{D,\epsilon}(X^\epsilon)$. Polynomial coefficients may be real and vary with $X$.

**Theorem.** For any real polynomial $F(a,b,c,m,k)$ of degree at most $D$ **not divisible by** $\mathcal R$, the tuples with $F=0$ satisfy
$$
 N_F(X)\preceq X^{1/3}. \tag{1}
$$
More precisely, on first residues put $Q=ab+ac+bc$ and form the nonzero polynomial
$$
 G(a,b,c,k)=Q^D F(a,b,c,(kabc-a-b-c)/Q,k). \tag{2}
$$
Then
* the contribution where $G(a,\cdot,\cdot,k)$ is a nonzero polynomial in $b,c$ is $\preceq X^{2/7}$,
* the contribution from the bounded number of $a$ for which $G(a,\cdot,\cdot,\cdot)$ vanishes identically is also $\preceq X^{2/7}$,
* for every other $a$, the levels $k$ where $G(a,\cdot,\cdot,k)$ vanishes identically are bounded in number. On a dyadic box $a\asymp A,\ b\asymp B,\ c\asymp C,\ m\asymp M$, $A\le B\le C$, these whole levels cost
$$
 \preceq A\min(B,AM/B)\ \ll M(ABC)^{1/3}. \tag{3}
$$

The restriction in (1) is essential to this argument. The polynomial $\mathcal R$ itself would impose no additional condition. Conversely $Q$ is irreducible by primitivity and linearity in $c$, and is coprime as a polynomial to $kabc-a-b-c$ (it does not divide $abc$). Thus $\mathcal R$ is primitive as a polynomial in $m$ over $\mathbb R[a,b,c,k]$. The linear substitution in (2) annihilates precisely its multiples by polynomial division over the fraction field and Gauss's lemma.

The proof actually allows a different bounded-degree real polynomial $G_a(b,c,k)\not\equiv0$ for **each** $a$, with no common formula. In this version the second bullet is unnecessary. The theorem gives no proof that the full set lies on a sufficiently small family of such loci.

## 2. Completion tools

Write $s=b+c$, $h=ak-m$ and $L=1+a^2k$. On every tuple
$$
 hQ=Ls+a,\quad hbc=(am+1)s+a,\quad
 1\le k\ll K=M/A,\qquad 1\le h\ll H=AM/B. \tag{4}
$$
The bound for $k$ follows by dividing $\mathcal R=0$ by $abc$ and using the ordering. In particular $A\ll M$. We consider only nonempty boxes. Three completion counts will be used repeatedly.

1. For $a,b,k$ fixed, $Q$ divides $(ab)^2k+(a+b)^2-ab>0$, so there are divisor-many $c$. The identity follows by eliminating $c$ from $\mathcal R=0$ modulo $Q$.
2. For $a,b,h$ fixed,
$$
 (b+c)\ell=a+h b^2,\qquad \ell=h(a+b)-1-a^2 k. \tag{5}
$$
Thus there are divisor-many $s$ and $k,m$ are forced.
3. For $a,k,h$ fixed, put $r=ah-L$. Then
$$
 (hb+r)(hc+r)=r^2+a h>0,
$$
so there are divisor-many pairs, including both possible signs in the factorization.

Here and below all arithmetic divisors used in estimates are divisors of nonzero integers of polynomial height in $X$. The usual divisor bound therefore costs $\preceq1$.

### Plane section tools

We recall the fixed-degree estimates used in the two orders of summation. A nonzero real equation in $(b,c)$ containing a set of points in the box can be replaced by a nonzero polynomial of no larger degree with integral coefficients of polynomial height. Indeed the integer matrix of monomial evaluations has rank deficiency and boundedly many columns. Maximal minors give a nonzero vector of this height in the kernel. Factor over $\mathbb Q$ and treat primitive factors separately. These retain polynomial height by bounded-degree substitution into a univariate polynomial with separate monomial exponents and the ordinary factor bound. Non-absolutely-irreducible rational factors have only boundedly many rational points by intersecting two conjugate components.

For an absolutely irreducible factor of total degree $e$ and degree $f\ge1$ in $c$, the number of integer points costs
$$
 \preceq B^{1/f},\qquad \text{and also}\qquad \preceq C^{1/e}. \tag{6}
$$
For the first bound apply the determinant argument of Note 16 §4 to the monomials $c^i b^j$, $0\le i<f$, $0\le j<J$. There are $n=fJ$ monomials, and the determinant bound is $O_{D,J}(C^{n(f-1)/2} B^{n(J-1)/2})$. In a smooth residue class modulo a prime of size $X^\tau B^{1/f}$ up to constant factors, the divisibility by the $n(n-1)/2$ power of that prime forces vanishing for sufficiently large fixed $J$, since $C\le X$ and $(n-1)/f\ge J-1$. The auxiliary equation has $c$-degree $<f$ so intersection costs $O_{D,J}(1)$ per class. A bounded pool of primes covers all nonsingular points by polynomial height of the gradient. The second estimate follows by a bounded integral shear putting the full degree in the first coordinate, with both coordinates $O_D(C)$. See also the determinant method in [Heath-Brown (2002)](https://doi.org/10.2307/3062125).

The replacements by small integral equations in the next two sections are made **after fixing** $a,k$ or $a,h$. No substitution identities between two independently recovered equations are required.

## 3. The regular levels at fixed k

Fix $a$ with $G_a\not\equiv0$. At every $k$ for which $G_a(b,c,k)$ is nonzero as a polynomial in $b,c$, recover a plane equation as in §2. The conic completion of Note 17 §3 gives $\preceq1$ for components of degree at most two: the base pair either gives a nonzero divisor for $Q$ or forces the conic to be a combination $VQ+(Ls+a)J$ up to a scalar, with $V$ a nonzero integer and $J$ integral affine, after removing factors without positive points. Then $h\mid V$ and completion 3 applies.

For larger degrees (6) gives $\preceq C^{1/3}$ per component. We also need $\preceq\sqrt B$. This follows from (6) unless the degree in $c$ is at most one. Degree zero fixes $b$ up to bounded multiplicity, so use completion 1. In degree one write $c=P(b)/R(b)$ in lowest terms. If $R$ is nonconstant, it divides a fixed nonzero resultant at each integral point, giving divisor-many $b$. Here and in §4 the denominator cannot vanish at a solution since $P,R$ have no common root. In the polynomial case a constant $c$ permits the symmetric use of completion 1. Otherwise
$$
 h=\frac{L(b+c(b))+a}{b c(b)+a(b+c(b))}
$$
has numerator of strictly lower degree than the denominator and is nonzero on positive points. In lowest terms a nonconstant denominator therefore remains. Its values divide a fixed nonzero resultant since $h$ is integral. In these rational-function arguments denominators are cleared after cancellation, with polynomial height by bounded-degree arithmetic.

Summing over $a,k$ proves for the regular part
$$
 N_{\rm reg}\preceq M\min(\sqrt B,C^{1/3}). \tag{7}
$$

## 4. The change to h and the polynomial graph exceptions

For this same $a$ replace $k$ in the **original** $G_a$ by
$$
 k=\frac{h Q-s-a}{a^2 s}.
$$
Clear the denominator to obtain a nonzero polynomial in $b,c,h$ of bounded degree. The map is an invertible affine change of the indeterminate $k$ over $\mathbb R(b,c)$. At most boundedly many $h$ therefore give the zero polynomial in $b,c$. For each such $h$, use completion 3 over $O(K)$ choices of $k$. This costs $\preceq AK=M$ after summing $a$.

For each other $h$ recover a plane equation and factor as before. Components of $c$-degree at least two cost $\preceq\sqrt B$ by (6). Those of degree zero are handled by completion 2. In degree one work in $b,s=b+c$, so that the graph is $s=P(b)/R(b)$. A nonconstant denominator again costs divisor-many points. On a polynomial graph $s=s(b)$ the quotient
$$
 \ell=\frac{a+h b^2}{s(b)}
$$
is integral. The zero polynomial $s$ has no positive points. If the reduced denominator is nonconstant, the same resultant bound applies. The numerator $a+h b^2$ has no real roots. Hence the only remaining polynomial graphs are as follows.

* **Constant sum.** For $s=s_0$ integral, $(b,s_0)=1$ and $h b^2\equiv-a\bmod s_0$. With $g=(h,s_0)$ one has $g=(a,s_0)\le(a,h)$. After division by $g$ we have a unit square-root congruence modulo $s_0/g$, with at most $4\cdot 2^{\omega(s_0/g)}$ roots by prime powers and CRT. Thus the number of $b$ is $\preceq 1+B g/s_0\ll 1+(a,h)$ as $s_0\asymp C\gg B$.
* **Quadratic sum proportional to the numerator.** Now $\ell$ has one fixed value. It must be an integer. Equation (5) gives $hb\equiv 1+\ell-ah\bmod a^2$, so the number of $b$ is $O(1+B(h,a^2)/a^2)$. No cancellation of a possibly nonunit $h$ modulo $a^2$ is assumed.

For $j=1,2$ the bound $\sum_{1\le h\ll H}(h,a^j)\preceq H$ follows by summing over divisors of $a^j$, counting multiples from 1. These estimates are uniform even when the graph components change with $h$. Adding all terms, including the exceptional $h$ above, we obtain
$$
 \begin{aligned}
 N_{\rm reg}&\preceq M+A H\left(\sqrt B+1+B/A^2\right)\\
 &\preceq M(1+A^2/\sqrt B).
 \end{aligned} \tag{8}
$$
This second estimate may overcount whole $k$-levels. We only need it as an upper bound on the same regular part as in (7).

## 5. Combining the orders and the exceptional levels

Put $V=ABC$. Let $R=\min(\sqrt B,C^{1/3},A^2/\sqrt B)$. Then $B\ge R^2$, $C\ge R^3$ and $A^2\ge R\sqrt B\ge R^2$. Thus $R^6\le V$. Combining (7) and (8) costs $\preceq M(1+R)\ll M V^{1/6}$ up to the usual losses. On first residues there is at most one $m$ per shape because $(Q,abc)=1$. Consequently
$$
 N_{\rm reg}\preceq \min(V,M V^{1/6})
 \ll \min(V,X^{1/3}V^{-1/6})\le X^{2/7}. \tag{9}
$$
The three envelopes in $R$ tie at $A=Y,B=Y^2,C=Y^3$. Taking $M=Y^5$ ties the two caps in (9) at $Y^6$ for $X\asymp Y^{21}$. This is a scale check only.

For a global nonzero $G$, at most boundedly many $a$ annihilate the entire polynomial in $b,c,k$. Each such plane costs $\preceq X^{2/7}$ on first residues by Note 17 §5 (or C3-289). For every other $a$, at most boundedly many $k$ annihilate the equation in $b,c$. Completions 1 and 3 give (3), since
$$
 A\min(B,H)\le A\sqrt{AM}\ll AM\le M V^{1/3}\ll X^{1/3}.
$$
For $m\ge abc$ the entire unrestricted count is already $\preceq X^{1/3}$ by summing the unique progression in $m$ over shapes as in [C3-270](https://github.com/Run-Tao/Math-Run/blob/fefa69397235ec6b9e5f10cdd77aa4e5481cdfd9/carmichael/research/2027-01-01/C3-270-complete-progression-asymptotic.md). More explicitly $P=abc\le X^{1/4}$, each progression contributes $O(X^{1/3}P^{-4/3})$, and $\sum d_3(P)P^{-4/3}$ converges. Summing dyads proves (1).

## 6. What the theorem does and does not remove

For $X=T^{21}$ and the adjacent boxes of Note 17, the active variables have $A=T^{3-d}, B=C=T^3,M=T^{4+d/3}$, $0\le d\le1/2$. The regular contribution in (9) is at most $\preceq T^6$, and the whole levels in (3) cost $\preceq AB\le T^6$. In fact (7) gives $\preceq T^{5+d/3}$ for the regular part alone. The boxes are in the first period. A cover by $\preceq T$ bounded-degree relations proper on the original variety would therefore suffice here. For regular sections the moving-curve estimate (9) of Note 17 is sharper still.

For a single locus the exceptional $k$ clause cannot be inferred from whether the equation genuinely contains $b$ or $c$ somewhere. For example the equation $(k-k_0)b=0$ contains a whole level. In contrast the relation $k-b=0$ never annihilates all $b,c$ at a fixed $(a,k)$. No uniform construction of the asserted cover for arbitrary tuples follows from the preceding estimates. The unrestricted endpoint remains open.

[Verification script](check_lifted_loci.py) · [Finite Lean identities](C3LiftedLoci.lean) · [Run record](18-verification.txt) · [Review](../../review/codex/PR7-independent-review.md).
