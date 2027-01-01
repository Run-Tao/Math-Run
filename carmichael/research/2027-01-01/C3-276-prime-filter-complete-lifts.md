# An unconditional three-prime upper sieve on the complete-lift sector

**Statement.** Use the normalized shapes and lift model of the complete-progression note: $a_1<a_2<a_3$ are positive and pairwise coprime, $P=a_1a_2a_3$, $m$ lies in the unique admissible residue class modulo $P$, and $n=\prod_i(a_i m+1)\le X$. The number of tuples in which all three factors are prime and $m\ge P$ is
$$
O\!\left(\frac{X^{1/3}}{(\log X)^3}\right)\qquad(X\ge 3).
$$
Thus the positive constant in the prime-free complete-lift asymptotic is not a prime-counting constant. This observation does not control exceptionally small first residues, nor does it give a lower bound. No novelty relative to the established upper-bound sieve is asserted.

**1. Truncating the shapes.** For $P>X^{1/12}$ the total number of complete lifts, even before primality, is $\ll X^{11/36}(1+\log X)^2+X^{1/4}(1+\log X)^2$, by the complete-lift tail estimate. It suffices to consider $P\le X^{1/12}$. Write $m=m_0+Pj$, with $1\le m_0\le P$. All eligible $j$ are nonnegative and lie in an interval of length at most $L=X^{1/3}P^{-4/3}\ge X^{2/9}$; harmless additive constants in the interval length are allowed. We upper bound using $0\le j\le L$.

**2. The elementary sieve on one progression.** Put $F_i(j)=a_iPj+a_i m_0+1$ and $D=6P\prod_{i<k}|a_i-a_k|$. For each prime $p\nmid D$, all three slopes are units and the three roots of $\prod_iF_i(j)=0\bmod p$ are distinct, since the pairwise resultants equal $\pm P(a_i-a_k)$. Write $g(p)=3/p$, $h(p)=g(p)/(1-g(p))$ for such primes, extended multiplicatively to squarefree integers supported on them. CRT gives $3^{\omega(d)}$ forbidden roots modulo each such $d$.

Take $z=L^{1/10}$ and $G(z)=\sum_{d\le z}h(d)$, summing over squarefree good $d$. Except for $O(z+1)$ indices with a positive $F_i(j)\le z$, a simultaneous prime value has no forbidden prime $p\le z$. Taking a square upper weight $\big(\sum_{d\mid\prod_i F_i(j),\,d\le z}\lambda_d\big)^2$ with $\lambda_1=1$ gives the upper bound
$$
(L+1)\sum_{d,e\le z}\lambda_d\lambda_e g([d,e])
+O\!\left(z+1+\sum_{d,e\le z}|\lambda_d\lambda_e|\,3^{\omega([d,e])}\right).
$$
Here the interval length in the main term is its exact integer cardinality, which is $\le L+1$; after optimal weights the main quadratic form is positive. The weights in all sums vanish on nonsquarefree or bad-supported indices.

For completeness, the quadratic form is $\sum_r h(r)y_r^2$, where $y_r=h(r)^{-1}\sum_{r\mid d}\lambda_d g(d)$, since $1/g((d,e))=\sum_{r\mid(d,e)}1/h(r)$. Choose $y_r=\mu(r)/G(z)$ for allowed $r\le z$. Finite Möbius inversion yields $\lambda_1=1$, quadratic form $1/G(z)$, and
$$
|\lambda_d|=\frac{h(d)}{g(d)}\frac{\sum_{s\le z/d,(s,d)=1} h(s)}{G(z)}
\le\prod_{p\mid d}(1-3/p)^{-1}\le d .
$$
Thus the remainder is $O(z^6+z+1)$ by $3^{\omega([d,e])}\le[d,e]\le z^2$.

For a fixed small absolute $\eta>0$, put $y=z^\eta$. On subsets of the good primes $\le y$ with weights proportional to $\prod_{p\mid d}h(p)$, the mean of $\log d$ is $\sum_{p\le y,\,p\nmid D}3\log p/p\ll\log(2y)$ by the elementary Chebyshev bound. Choosing $\eta$ small, at least half the total weight has $d\le z$ for large $z$. Hence
$$
G(z)\gg\prod_{p\le y,\,p\nmid D}(1-3/p)^{-1}
\gg (\log z)^3 \left(\frac{\phi(D)}{D}\right)^3 .
$$
For the second estimate use $1-3/p\le(1-1/p)^3$ for $p>3$, then $\prod_{p\le y}(1-1/p)^{-1}\ge\sum_{n\le y}1/n$. Therefore the number of simultaneous prime hits on a fixed shape is $\ll L(D/\phi(D))^3/(\log L)^3+L^{3/5}+1$.

**3. Summation.** We have $D\ll P^4$ and $(D/\phi(D))^3\ll_\epsilon P^\epsilon$. Since $\log L\gg\log X$ and $L^{3/5}+1\ll L/(\log L)^3$ on the truncated range (for large $X$), summing the fixed-shape estimate costs at most an absolute constant times
$$
\frac{X^{1/3}}{(\log X)^3}\sum_{P\ge1}d_3(P)P^{-4/3+1/12}.
$$
The displayed series converges. Adding the discarded tail proves the claim. The only primality use is an upper sieve; the argument neither assumes correlations of primes nor establishes any. The proof applies to counting, not to the construction of prime triples.
## Large common-gcd corollary
For actual three-prime Carmichael tuples with m≥X^{2/9}(log X)^{5/3}, combine the complete-lift sieve above with the range m<P. In the latter n≥P m³ implies P≤X^{1/3}/(log X)^5. At most one residue per shape is in m<P; the number of shapes is O(Y log²(2Y)), with Y=X^{1/3}/(log X)^5. This proves the same O(X^{1/3}/log³X) bound under the stated common-gcd condition. It does not address the hard small-m range.

Independent mathematical review PASS for the complete-lift sieve, including the Selberg quadratic form, errors, and summation. The coordinating lane checked the direct large-gcd corollary. No external peer review or new global exponent is claimed.
