# Addendum: dual-good grouped carry pairs for rough composite a

**Scope.** The dual-lattice and weighted bad-ratio energy conclusions of
`Grouped-Energy-Dual-Ratio-Pruning.md` hold for rough composite moduli
in the complement of the factorable-$a$ theorem. The finite-field
Gowers/hybrid signed exponential sum estimates do **not** follow
automatically over these composite moduli.

At the critical box $a\asymp T^4$, take fixed $0<2\delta<\Delta_0$ and
remove $a$ having a divisor in $[T^\delta,T^{\Delta_0}]$ by the proven
factorable-sector estimate. The product (with multiplicity) of all
prime factors below $T^\delta$ must be $<T^\delta$: otherwise greedily
multiply until crossing $T^\delta$, obtaining a divisor less than
$T^{2\delta}\le T^{\Delta_0}$. There are no prime factors in the
intermediate range. Also discard large squarepart of $a$ so that
the entire repeated-prime support is $\le T^{3\eta}$, with the
usual divisor-many completion bound costing
$T^{12-\eta+\varepsilon}$.
Thus write $a=a_0a_1$, $(a_0,a_1)=1$, where $a_0\le T^{\delta+3\eta}$
contains all small and repeated prime-power factors, and $a_1$ is
squarefree with every prime factor $>T^{\Delta_0}$.

For two low cells with unit inverse residues and same $h_0$ modulo $a$,
write $y=\lambda x$, $x'=t x$, $y'=(1+\lambda-t)x\pmod a$;
the three ratios are units. This uses only unit $x$, not unit $h_0$.
The denominator lattice $\Lambda\subset\mathbf Z^4$ is given by the
same modular ratio column as before, now over $\mathbf Z/a$, with
$\det\Lambda=a^3$ and
\[
a\Lambda^*=\{w\in\mathbf Z^4:
 w_1+w_2/\lambda+w_3/t+w_4/(1+\lambda-t)=0\pmod a\}.
\]
Fix $0<\gamma<\Delta_0/4$. A nonzero integer $w$ with
$\|w\|_\infty\le a^\gamma$ has at least one coordinate nonzero
modulo every large prime $p\mid a_1$ for all sufficiently large $T$,
since $a^\gamma<T^{\Delta_0}<p$.
For each such prime the relation numerator is therefore a nonzero
bivariate polynomial of degree at most three, by the same three
line specializations as in the prime-modulus note.
It has $O(p)$ residue-pair zeros. For each prime power in $a_0$ use
the trivial count of residue pairs. CRT gives, for each fixed $w$,
\[
\#\{\text{unit ratio pairs satisfying the dual relation mod }a\}
\ll C^{\omega(a_1)}a_0^2\prod_{p\mid a_1}p
\ll_\varepsilon a^{1+\varepsilon}a_0 .
\]
Union over $O(a^{4\gamma})$ possible $w$ shows that bad ratio pairs
number $O_\varepsilon(a^{1+4\gamma+\varepsilon}a_0)$.
On the complementary set the same determinant-functional transference
gives $\lambda_4(\Lambda)\ll a^{1-\gamma}$, by Minkowski II.
For any $l\ll a^\gamma$ with $(l,a)=1$ (for example the short
multiplier least common multiple with prime factors less than all
large primes, additionally restricted coprime to the small part),
each prescribed residue tuple modulo $l$ gives a shifted lattice cube
of side $O(a/l)$ with $O(a/l^4)$ integer points. The coprimality is
necessary here to invert $l$ modulo $a$. This geometric assertion
does not invoke any prime-field exponential sum bound.

The established all-composite middle cubic-tail estimate on the
critical box gives $\sum n(x,y)^3\ll a^{2+\varepsilon}$. Discarding
cells with $n>a^\theta$ costs at most middle mass
$O(a^{2-2\theta+\varepsilon})$ per modulus, with divisor-many losses
as usual. There remain at most $a^{2\theta}$ pairs of middle triples
per low-cell pair. Since each bad ratio pair specifies at most $a$
choices of $x$, its entire retained grouped energy contribution is
\[
E_{\rm bad}\ll_\varepsilon
a^{2+4\gamma+2\theta+\varepsilon}a_0 .
\]
This is strictly less than $a^{9/4}$ by a fixed power when
$4\gamma+2\theta+(\delta+3\eta)/4<1/4$, with the parameters
fixed sufficiently small. This is a restricted pair-energy bound,
not deletion of every actual point incident with a bad pair.

The grouped energy-to-actual Cauchy--Schwarz reduction itself is
valid even if $h_0$ is nonunit: for each actual $a,b,c,h$, the exact
normalization fixes a unique integer $k$, and its reachable carry
$D\equiv h_0 k\pmod a$ ranges through at most $K+1$ values for each
$h_0$ if $k$ lies in the prescribed interval. Thus the number of
actual tuples is bounded by the sum of middle-triple multiplicities
in at most $a(K+1)$ bins, and its square is at most $a(K+1)$ times the
grouped energy. No injectivity of $k\mapsto D$ is needed for this
actual-triple upper bound. If counting *relaxed quadruples* with
multiple admissible $k$ per triple, or applying unit-dependent
phase/fibre lemmas, the small-gcd condition must be addressed
separately. Even-modulus carries use the known fixed shift in the
normalization.

The generic good-ratio composite energy and its signed Fourier
estimate remain open.
