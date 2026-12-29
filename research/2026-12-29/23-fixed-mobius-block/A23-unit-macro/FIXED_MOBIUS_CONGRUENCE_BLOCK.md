# A23: Fixed-numerator nonzero Möbius blocks via the macro-unit amplifier

**Status and dependency.** This note derives a growing-shift, fixed-positive-slope **unit-scoped** two-point Möbius cancellation result under Dirichlet GRH, using the macro-unit Type II theorem proved in B19 (with B18 as its input) and the macro-unit Type I large-sieve ingredients of B20. The original Hughes theorem by itself does not give a growing shift: in [Hughes, Two-point Chowla and multiplicative functions at shifted primes, arXiv:2612.15815v1](https://arxiv.org/html/2612.15815v1), §2 (2.2) assumes fixed affine parameters and a threshold $\log x>\mathfrak a|\nu|$. We adapt the first, Möbius-type amplifier identity to the actual growing shift, with the unit restriction eliminating that nonuniform part of the Type I proof and B19 supplying the changed Type II theorem. All claims here are conditional on the stated GRH input and the correctness of the internal B19/B20 analytic proofs; those are separate research results, not independent external Lean certifications. The result removes each fixed $(d,e)$ nonzero-congruence block from A21's reflected arithmetic sum. It does not establish the sum over growing $d,e$, an inverse-weighted ratios asymptotic, or Goldbach.

## 1. Statement on fixed slopes and growing determinants

Let $A,B$ be fixed positive coprime integers, $j\ne0$ a fixed integer, $N\to\infty$. Restrict to $N$ with $(AB,N)=1$. Let $c_0,C_0$ be fixed positive constants and consider any smooth bounded test $H_N(r,k)$ supported on $r,k\in[c_0N,C_0N]$ whose restriction to the line $Ar-Bk=jN$ is uniformly bounded with total variation $O(1)$ in $r$ (fixed smooth compact functions of $r/N,k/N$ have this property). Then
$$\boxed{
 \sum_{\substack{r,k>0\\Ar-Bk=jN\\(rk,N)=1}}
     \mu(r)\mu(k)H_N(r,k)
 =O_{A,B,j,c_0,C_0,H}\!\left(\frac{N}{\log\log N}\right)=o(N),
}\tag{23.1}$$
under the above dependencies. It is important that $A,B,j$ are fixed **before** the limit, and that the unit restriction is respected; we do not claim unconstrained, variable-slope two-point Chowla.

For A21 take fixed positive $d,e$ with $(de,N)=1$, write $g=(d,e),d=ga,e=gb$, and $X=N$. The nonzero congruence is $ar-bk=jN$; compact support of $W(r/(Ne),k/(Nd))$ permits only finitely many nonzero integers $j$, bounded in terms of $d,e$ and $W$. Equation (23.1) proves the $o(1)$ normalized contribution of each such fixed $(d,e)$ nonzero indicator, uniformly over $|w|\le1/100$ because its shift-dependent coefficient outside the $(r,k)$ sum is bounded for fixed $d,e$. The independent centered subtraction for the same fixed pair is power-small by A21 §4. Thus each fixed $(d,e)$ reflected block is negligible, including those above the lcm threshold where nonzero congruences actually exist.

The rest of this note proves (23.1).

## 2. Fixed-prime stripping to a true unit macro shift

Let $C=\operatorname{rad}(|j|AB)$, a fixed integer. Terms where $r$ or $k$ are not squarefree already vanish. Partition the surviving terms by the exact products $r_0=\prod_{p\mid C,p\mid r}p$, $k_0=\prod_{p\mid C,p\mid k}p$; these range over a fixed finite set of squarefree divisors of $C$. Write $r=r_0n$, $k=k_0m$, so $(nm,CN)=1$, $(r_0k_0,N)=1$ for nonempty cases and $\mu(r)\mu(k)=\mu(r_0)\mu(k_0)\mu(n)\mu(m)$.

Divide the equation by $d_0=(A r_0,B k_0)$. Since $d_0$ is coprime to $N$ in every nonempty case, solvability forces $d_0\mid j$. Thus the reduced equation is
$$ a n-b m=j' N,\quad a=Ar_0/d_0,\quad b=Bk_0/d_0,\quad j'=j/d_0,\quad(a,b)=1.$$
In a nonempty case, $(ab,j'N)=1$: if a prime $p$ divided $a$ and $j'N$, then $p\nmid b$ and the relation would force $p\mid m$. Such a prime divides $CN$ (all primes of $a$ lie in $C$), contradicting $(m,CN)=1$; the argument for $b$ is the same. All $a,b,j'$ belong to a fixed finite set.

Let $\nu=-j'N$ and $P=a n+\nu=b m>0$ on the support. Both $n,m$ and $P$ lie in fixed positive comparable ranges $\asymp N$, with $\nu$ possibly positive or negative and $|\nu|\asymp N$. Define an extra fixed prime restriction $C$ for both $n,m$. We may impose $(nm,C\nu)=1$ in place of $(nm,CN)=1$ because the additional prime factors of $j'$ divide $C$. Since $a,b$ are units modulo $\nu$, the unit properties of $P,n,m$ modulo $\nu$ are equivalent on the equation. We seek uniform interval estimates on this fixed case; an interval $I$ in the allowed range of $n$ corresponds to an interval $P=aI+\nu$ of positive comparable integers. Bounded smooth weights in (23.1) will follow by Abel summation of the interval estimates.

## 3. Amplified Möbius-type cancellation at the macro unit shift

Put $x=N,L=\log x$ and retain the Hughes choices (with fixed parameters in their admissible ranges, allowing slack when changing the scale by fixed factors)
$$ Z=\exp(L^{1-\kappa}),\quad U=x^{1/5},\quad E=x^{1/100},\quad Q=x^{9/20}.$$
Use band primes in disjoint bands as in Hughes §2, with minimum $f\ge L^{C_\flat}$, maximum at most $e^{L^\vartheta}=x^{o(1)}$, and delete any prime dividing $\nu$ or the fixed $C a b$. Pick fixed $0<\kappa<\vartheta<1/2$ with $2\vartheta+3\kappa<1$, and for definiteness the standard start $w_1=L^\kappa$ so $f=e^{L^\kappa}$ (larger than every fixed power of $L$). At most $O(L/\log f)$ primes dividing $\nu$ can exceed $f$, so their total harmonic mass is $O(L/(f\log f))=o(1)$. Fixed primes are eventually below $f$. The remaining bands retain their uniform harmonic masses $V_i\asymp1$, and their number $B_{\mathrm{bands}}\asymp\log L$. For a fixed $K_0$-set of band indices $T$, let $\mathcal A_T$ consist of products of one remaining prime from each selected band.

Take any multiplier
$$F(P)=\sum_{\substack{v h=P\\v\in\mathcal A_T}}\xi(v)\gamma(h),\qquad |\xi(v)|,|\gamma(h)|\le1,\quad
\xi(v)=\prod_{p\mid v}\xi(p),$$
where $\gamma$ is arbitrary on integers and is supported on $(h,\nu)=1$. Since all selected band primes are units modulo $\nu$, $F(P)$ is zero on nonunits $P$ modulo $\nu$. We restrict $\gamma$ to positive $h$ and use intervals $I$ on which $P>0$; the shift may be negative and the condition on $P$ is imposed without replacing it by $n$ or changing interval endpoints. Define
$$ g(n)=\mu(n)1_{(n,C)=1}.$$
The factor $F(a n+\nu)$ already imposes $(n,\nu)=1$ on the sum. We prove
$$\boxed{\sum_{n\in I}g(n)F(a n+\nu)\ll_{A_*} xL^{-A_*}}\tag{23.2}$$
for every fixed $A_*>0$, by choosing the fixed amplifier size $K_0$ and other parameters sufficiently strong as in B19, uniformly over $T,\xi,\gamma,I$ and the growing shifts just described. No invocation of the final fixed-shift (2.2) is made. We adapt its first proof.

### 3.1 Type I lemmas with positive variable P, arbitrary fixed a

The essential B20 Type I estimates apply verbatim with $P$ in the positive comparable interval $a I+\nu$, and congruence target $\nu$ (instead of the specific $N$ of B20). We record why the parameter dependence is genuinely harmless here.

Uniformly $|F(P)|\le\tau(P)$ and $\sum_{P\ll x}|F(P)|\ll_{K_0} x$, from $\sum_{v\in\mathcal A_T}1/v=\prod_{i\in T}V_i\asymp_{K_0}1$ and $\#\mathcal A_T=x^{o(1)}$. For $y\le Q$,
$$\sum_{\substack{P\ll x\\P\equiv\nu\bmod y}}|F(P)|\ll_{K_0}x/y,$$
since each $v\perp\nu$ is either a unit modulo $y$ (one residue class for $h$), or affords no solutions. The additive $+1$ in counting each cofactor class costs $x^{o(1)}\ll x/Q$. The multiplicative large sieve on the separated product $v h=P$, grouping primitive conductors and using a truncated Mellin kernel for an arbitrary interval in $P$, gives the B20 Lemma21 high-conductor estimate, with exactly the same proof and uniformity:
$$\sum_{y\le Q}\frac1{\phi(y)}
 \sum_{\substack{\chi\bmod y\\ {\rm cond}(\chi)\in[R,2R]}}
 \left|\sum_{P\in J}F(P)\chi(P)\right|
 \ll_{K_0}xL^3(R^{-1}+f^{-1/2})$$
for every relevant interval $J$. In particular the argument depends on $v$ squarefree bands and cofactor bounds, not on $\nu$ being fixed. B20 §2 writes out the Cauchy bound
$R^{-1}[(R^2+Y)Y(R^2+x/Y)(x/Y)]^{1/2}$ for a dyadic band-product length $Y=x^{o(1)},Y\gg f$ and sums the induced character and Perron factors. Its hypotheses are unchanged. Character orthogonality and the same Hölder cutoff argument as B20 Lemma22 then give, for weights $W_y$ supported in $y\le Q$, $(y,\nu)=1$, $|W_y|\ll L^C\tau_C(y)$ and $R_0\le f^{1/10}$,
$$\begin{aligned}
\sum_y W_y\sum_{\substack{P\in J\\P\equiv\nu\bmod y}}F(P)
={}&\sum_{\ell\le R_0}\sum_{\psi\bmod\ell}^{*}
 \overline{\psi(\nu)}\sum_{P\in J}F(P)\psi(P)V_\ell(P)
  +O(xL^{C_2}R_0^{-1/3}),\\
 V_\ell(P)={}& \sum_{\substack{y:\ell\mid y\\(y,P)=1}}\frac{W_y}{\phi(y)} .
\end{aligned}\tag{23.3}$$
No division by a nonunit target occurs: $(y,\nu)=1$ makes the progression reduced. The high-conductor cutoff and divisor-weight Hölder bounds are the ones already proved in B20, with $C_2$ depending only on the fixed weight class; $K_0$ affects the fixed implicit constant. The source multiplier $a$ has not entered these positive-variable statements. Below a divisor condition $n\equiv0\bmod y$ translates **exactly** to $P\equiv\nu\bmod a y$. We incorporate this as the modulus $a y$ in (23.3), not as a congruence modulo $y$ with a potentially missing integrality condition.

### 3.2 Rough Möbius identity and uniform truncation

Let $s(n)$ be the $Z$-smooth part of $n$ and $r(n)=n/s(n)$ its $Z$-rough part. Here $R_Z(k)=1_{P^-(k)>Z}$, with $R_Z(1)=1$. Since fixed primes dividing $C$ are below $Z$, the source $g(n)$ is exactly $g_0(s(n))\mu(r(n))$ with $g_0(s)=\mu(s)1_{(s,C)=1}$.

The source integers $n\asymp x$ with $s(n)>E$ are negligible under the amplifier:
$$
\#\{n\ll x:s(n)>E\}
 \ll x\sum_{\substack{s>E\\s\ Z\text{-smooth}}}\frac1s
 \ll xL^{O(1)}e^{-cL^\kappa}.
$$
The last bound is Rankin with exponent $1/\log Z$, using the bounded-power-of-$L$ Euler product as in B20. Weighted errors with fixed powers of $\tau(n),\tau(P)$ and logarithms are $O_A(xL^{-A})$ for arbitrary fixed $A$ by Hölder and the usual integer divisor moments: $P=a n+\nu$ injectively ranges over positive comparable integers, so those moments are uniform for $P$ as well. This argument does not require fixed $\nu$.

Write
$$e_U(k)=1_{k=1}-(\mu_{\le U}*1)(k),\quad e_U(k)=0\ (k\le U),\quad |e_U(k)|\le \tau(k)+1.$$
The exact convolution identity (the algebra of Hughes first part of (2.2), §3) is
$$
 \mu R_Z=2\mu_{\le U}R_Z
   -(\mu_{\le U}R_Z)*(\mu_{\le U}R_Z)*R_Z
   +(\mu_{>U}R_Z)*(e_U R_Z). \tag{23.4}$$
It follows directly from $(\mu R_Z)*R_Z=\delta_1$ and $e_U R_Z=\delta_1-(\mu_{\le U}R_Z)*R_Z$. On $n=s r$ with $s\le E$ and $n\asymp x$, the rough part $r\gg x/E>U$, so the first term vanishes. We must estimate the second Type I term and the third Type II term.

For Type I expand $R_Z(k)=\sum_{e\mid k,\ e\mid \prod_{p\le Z}p}\mu(e)$ and truncate at $e\le E$. Any removed term has a smooth divisor exceeding $E$ in $k$, hence in $n$, and its full multiplicity/absolute weight is bounded by fixed divisor powers times $|F(P)|$. The same Rankin and Hölder estimate shows $O_A(xL^{-A})$ loss. This also justifies removing the rough remainder constraint by exact divisor expansion after the smooth factor $s$ was selected; the truncated errors were counted over all affected $n$, not only their original unique smooth decomposition.

The surviving Type I weight on $y=s d_1d_2 e$ is
$$ W_y=\sum_{\substack{y=s d_1d_2 e\\s,e\le E,\ d_1,d_2\le U\\
                 s\ Z\text{-smooth},\ e\mid\prod_{p\le Z}p\\
                 P^-(d_1d_2)>Z}}
g_0(s)\mu(d_1)\mu(d_2)\mu(e). \tag{23.5}$$
It is supported on $y\le E^2U^2=x^{.42}$ with $|W_y|\le \tau_4(y)$. The first term to estimate is, up to its sign, $\sum_y W_y\sum_{n\in I,y\mid n}F(a n+\nu)$. Because $F(P)$ imposes $(P,\nu)=1$, and $a\perp\nu$, every contributing $n$ is a unit modulo $\nu$. Therefore we may impose $(y,\nu)=1$ on (23.5), **without any splitting by the possibly large radical of the growing $\nu$**.

### 3.3 Low-conductor cancellation in Type I, with fixed multiplier

Translate to positive variable $P$, set modulus $q=a y$ and weight $\widehat W_q=W_{q/a}$ for $a\mid q$, zero otherwise, including the unit restriction. Since $a$ is fixed, $q\le a x^{.42}<Q$, $(q,\nu)=1$, $|\widehat W_q|\le\tau_4(q)$. Hence (23.3) applies.

Choose $R_0=L^B$ with sufficiently large fixed $B$ to make its error $O(xL^{-A_*})$, and $C_\flat$ sufficiently large (or the standard start) so $R_0\le f^{1/10}$. All primes in $a$ and any conductor $\ell\le R_0$ are $\le Z$. Consequently the divisibility $\ell\mid a s d_1d_2 e$ involves only the smooth factor $a s e$. The coprimality to $P,\nu$ also factors. The two rough $d_i$ are coprime to every prime of the smooth factor. Therefore the low-conductor coefficient in (23.3) factors as
$$
 \left[\sum_{\substack{s,e\le E\\s\ Z\text{-smooth},\ e\mid\prod_{p\le Z}p\\
               \ell\mid a s e,\ (a s e,P\nu)=1}}
      \frac{g_0(s)\mu(e)}{\phi(a s e)}\right]
 \left[\sum_{\substack{d_1,d_2\le U\\P^-(d_1d_2)>Z\\(d_1d_2,P\nu)=1}}
      \frac{\mu(d_1)\mu(d_2)}{\phi(d_1d_2)}\right].
\tag{23.6}$$
If the indicated fixed unit restrictions fail there are simply no terms. The first bracket is bounded absolutely by $O(L^2)$, using $\phi(a s e)\ge\phi(a)\phi(s)\phi(e)$ and $\sum_{m\le E}\phi(m)^{-1}\ll L$.

For $K=|P\nu|\ll x^2$ (a harmless fixed multiplicative constant), put
$$ D(K)=\sum_{\substack{d\le U\\P^-(d)>Z\\(d,K)=1}}\mu(d)/\phi(d).$$
B20 §5 proved uniformly $D(K)\ll_A L^{-A}$ for every fixed $A$, by Euler factor convolution with $1/\zeta(1+s)$ and the smooth Rankin tail. That proof only needs $\log K=O(L)$ and is unchanged by the fixed factor here. The second bracket in (23.6) is
$D(K)^2+O(L^{O(1)}/Z)$: multiplicativity of $\phi$ is exact for $(d_1,d_2)=1$, while any non-coprime pair with nonzero $\mu$ shares a prime $p>Z$. Bounding the changes in both reciprocals absolutely, their total cost is
$$
 \ll \sum_{p>Z}\left(\sum_{\substack{d\le U\\p\mid d,\ \mu(d)\ne0}}
                       \frac1{\phi(d)}\right)^2
 \ll L^2\sum_{p>Z}(p-1)^{-2}\ll L^2/Z.
$$
The use of this inequality is valid because $\phi(d_1d_2)\ge\phi(d_1)\phi(d_2)$, and for squarefree $d$ divisible by $p$ the inner sum is at most $(p-1)^{-1}\sum_{d'\le U}1/\phi(d')$.

Thus (23.6) is uniformly $O_A(L^{-A})$ for arbitrary fixed $A$. In (23.3) the number of primitive characters of conductor $\le R_0$ is $O(R_0^2)$, and $\sum_{P\in J}|F(P)|\ll x$. Choose the exponent in (23.6) after $R_0$ to absorb that count. This bounds the entire Type I contribution by $O(xL^{-A_*})$. It is the first Möbius-type Type I cancellation, now uniform in the macro **unit** situation; the large nonunit-radical split of the original fixed-shift proof was unnecessary and has not been applied.

### 3.4 Type II: check the actual decomposition matches B19

The last term of (23.4) contributes
$$
\sum_{\substack{n=s d k\in I\\s\le E,\ s\ Z\text{-smooth}\\d,k>U,\ P^-(dk)>Z}}
 g_0(s)\mu(d)e_U(k) F(a s d k+\nu).
$$
The unit property of $F$ allows the exact restriction $(a s d k,\nu)=1$. Truncate $|e_U(k)|$ at $L^{C'}$ for a sufficiently large fixed $C'$. The error is $O(xL^{-A_*})$: using $\tau(k)\le\tau(n)$ for $k\mid n$, overlarge divisor weights are bounded by $L^{-C'}$ times a fixed higher divisor power of $n$; include the factorization multiplicity and $|F(P)|\le\tau(P)$ and use the same uniform divisor moments. This avoids an unproved estimate uniform in arbitrary shifted nonunit progressions.

Set $m=a s d$; since fixed $a$ is $Z$-smooth and $d$ is $Z$-rough, the smooth part of $m$ is $a s$ and its rough part is $d$. The coefficient on $m$ is exactly an admissible B19 coefficient: arbitrary bounded smooth-part function $g_0(s(m)/a)$ with the restrictions $a\mid s(m)$ and $s(m)/a\le E$, times $\mu(r(m))1_{r(m)>U}$, on the unit indices. The $k$ coefficient $e_U(k)R_Z(k)$ with the power-of-$L$ truncation is bounded by a fixed log power, rough, and a $\nu$-unit. Expand $F(mk+\nu)$ in the actual bands, splitting $m,k$ dyadically. Since $mk=a n\asymp x$, the products of dyadic scales are $\asymp x$, each factor is $\gg x^{1/5}$ and hence at least the $x^{1/6}$ minimum of B19. The macro shift satisfies $|\nu|\asymp x$ with fixed constants; positivity of $P=mk+\nu$ is imposed by $\gamma$ on the corresponding quotient and the interval (it does not rely on $\nu>0$). The fixed band parameter inequalities remain valid with slack on the scales $\asymp x$.

Separate $mk/a\in I$ exactly by the truncated log-Fourier interval kernel of B20 §4: use equivalent half-integer endpoints for the integer $mk$, with Fourier truncation at $x^4$, $L^1$ cost $O(L)$ and point error $O(x^{-3})$ for $mk\asymp x$. This introduces conjugate Mellin powers $m^{iv}$, $k^{iv}$ with $|v|\le x^4$ (the sign convention is immaterial) within the stated B19 coefficient bounds. The point error is dominated by $xL^{O(1)}$ times $x^{-3}$ via divisor moments. There are $O(L^2)$ dyadic pairs. B19's log saving can be chosen arbitrarily strong to absorb all these log costs and the fixed coefficient truncations. This proves the Type II bound $O(xL^{-A_*})$ under its hypotheses and completes (23.2).

## 4. Removing the marks: an elementary density bound suffices

We now use the amplifier to recover $\mu(m)1_{(m,C\nu)=1}$ on the second linear form. The needed unmarked error for a fixed block is only $o(x)$, so an elementary second moment avoids a delicate two-form lower-bound sieve.

Let $\omega_i(m)$ count distinct selected-band primes of band $i$ dividing $m$, and $\varpi(m)$ count occupied bands as in Hughes. With probability uniform on the integers $m\le C_1x$ for fixed large $C_1$, write
$$\omega(m)=\sum_i\omega_i(m),\quad
 S=\sum_i V_i\asymp B_{\mathrm{bands}}.$$
Every selected prime is $x^{o(1)}$, and there are $x^{o(1)}$ of them. The exact floor counts for multiples of $p$ and $pq$ show
$$\mathbb E\omega=S+o(1),\quad
 \operatorname{Var}\omega=O(B_{\mathrm{bands}})+o(1),\quad
 \mathbb E\sum_i\omega_i^2=O(B_{\mathrm{bands}})+o(1).$$
Indeed a prime indicator has mean $1/p+O(1/x)$, a distinct pair $1/(pq)+O(1/x)$; the total floor error over all pairs is $x^{-1+o(1)}$, and each $V_i$ is bounded. Chebyshev shows that $\omega<S/2$ has probability $O(1/B_{\mathrm{bands}})$. On the complement, if fewer than $K_0$ bands are marked, Cauchy–Schwarz gives
$$ \sum_i\omega_i^2\ge \omega^2/K_0\gg B_{\mathrm{bands}}^2/K_0.$$
Markov with the above first moment then bounds the remaining exceptional probability by $O_{K_0}(1/B_{\mathrm{bands}})$. Thus
$$\#\{m\le C_1x:\varpi(m)<K_0\}
 \ll_{K_0} x/B_{\mathrm{bands}}\ll x/\log\log x. \tag{23.7}$$
Counting on the entire ambient interval only weakens the bound for our fixed-slope progression. The argument is uniform in the deleted prime divisors of the growing modulus and in the interval endpoints.

For each $K_0$-set $T$ of bands define $F_T(m)$ to be the indicator that these are the first $K_0$ occupied bands, and $\rho_T(h)$ the usual cofactor weight
$$\rho_T(h)=\prod_{i\in T}(1+\omega_i(h))^{-1}
    \prod_{\substack{j\notin T\\j<\max T}}1_{\omega_j(h)=0}.$$
Then $\sum_T F_T(m)=1_{\varpi(m)\ge K_0}$; when no selected band prime divides $m$ twice,
$$F_T(m)=\sum_{\substack{v\mid m\\v\in\mathcal A_T}}\rho_T(m/v).$$
This equality follows by counting one selected prime in each occupied band, whose number cancels $1+\omega_i(m/v)=\omega_i(m)$; always the sum of absolute cofactor weights is at most 1 by the corresponding inequality when a square occurs. Thus
$$\mu(m)F_T(m)=\sum_{\substack{v\mid m\\v\in\mathcal A_T}}\mu(v)\mu(m/v)\rho_T(m/v)$$
apart from $m$ with a selected band prime squared. The latter cost $O(x/f)$ per $T$ by the bound $\sum_{p>f}x/p^2\ll x/f$ over the ambient $m\le C_1x$, since the error is at most 2. Multiplying by the finite polylogarithmic number of $T$ keeps this error arbitrarily log-small.

Now on $P=b m$ all band primes are coprime to fixed $b$, so the amplified summand in the last display, including the unit restriction on $m$, is exactly of the form in §3 with
$$\xi(v)=\mu(v),\qquad
\gamma(h)=
1_{b\mid h,\ (h/b,C\nu)=1}\,\mu(h/b)\rho_T(h/b)
$$
on positive $h$, and zero otherwise. Indeed $v h=P=b m$ with $v\perp b$ forces $b\mid h$, and $m/v=h/b$. Band primes are outside $C$ and $\nu$, so the cofactor unit condition is equivalent to the unit condition on $m$ in such a term. The source $g(n)$ also imposes units to $C$, while $F(P)$ imposes units to $\nu$ on $n$ because $a\perp\nu$. All replacements are therefore compatible with the unit restrictions, including those needed by Type II.

For each $T$, (23.2) bounds the marked correlation by $xL^{-A_*}$ uniformly. There are at most $O((\log L)^{K_0})=L^{o(1)}$ choices of the fixed-size band set. Hence an arbitrary fixed positive log saving beats this number. The unmarked terms cost (23.7), because $n\mapsto m=(a n+\nu)/b$ is injective on its integer solutions and the two Möbius functions are bounded by 1. Summing gives
$$
\sum_{\substack{n\in I,\ m=(a n+\nu)/b\in\mathbb N\\(nm,C\nu)=1}}
     \mu(n)\mu(m)
 =O_{a,b,j',C,I}(x/\log\log x). \tag{23.8}$$
The bound is uniform for allowed target intervals $I$ with $n,m\asymp x$; the notation permits constants for the fixed comparable ranges, not for variable endpoints. The fixed smooth weight obtained by restricting $H_N$ to the line costs only a fixed total variation via Abel summation. Finally sum over the finitely many fixed-prime strippings of §2, proving (23.1).

## 5. Consequence and precise remaining limitation

For each fixed $d,e$ in A21, the finitely many nonzero values of $j$ at $X=N$ satisfy the hypotheses after the fixed-prime stripping. The unit restriction $(de r k,N)=1$ is essential and present in that representation. If $(de,N)>1$ the block is zero. The shift-dependent scalar $d^{-1-w}e^{-1+w}$, the smoothing cutoffs, and any fixed dyadic cutoffs remain bounded on $|w|\le1/100$, so the proved $O(N/\log\log N)$ Möbius bound gives an $o(1)$ contribution after normalization by $N$. The independent principal background for this fixed pair is $O(N^{-1/2+o(1)})$ by the fixed-line Möbius estimate of A21 §4. Thus the actual **centered fixed numerator block** is negligible. This removes nonzero blocks by cancellation, not merely by the geometric no-congruence threshold.

To make the fixed-parameter dependence explicit, the stripping has at most $4^{\omega(C)}$ cases, with $C\le |j|AB$, stripped factors $\le C$, and reduced slopes $a\le AC$, $b\le BC$, $|j'|\le|j|$. Source intervals have positive lower scale at least $c_0N/C$, and upper scale $O(C_0N)$; $P=Bk/d_0$ is positive and at most $BC_0N$. The Type I modulus becomes $a y\le ACN^{.42}$ and $\log|P\nu|\le2\log N+O(\log(BC_0|j|+2))$; after the unit restriction no radical-size loss occurs. The moment bounds, prime deletions, and exceptional density estimate are uniform at these fixed scales. The macro-shift Type II invocation, however, uses its theorem constants for the fixed ratios of $|\nu|$ to the block product and comparable interval scales. Their dependence as these ratios grow is not quantified in this proof, so we do not substitute a growing $A,B,j$ into them.\n\nFor every fixed cutoff $D_0$, the sum of all $d,e\le D_0$ therefore tends to zero uniformly on the shift disk. A purely non-effective diagonalization gives some slowly increasing cutoff $D_0(N)\to\infty$ with the same property, by choosing successively large thresholds for each fixed cutoff. This does not give a specified polynomial, polylogarithmic, or other useful uniform length. In particular it is invalid to sum (23.1) over $d,e$ growing as the powers required by A21–22, because the fixed slope/determinant/stripping parameters, comparison constants, amplifier bounds, and number of blocks may then vary. Even the harmonic weight ranges can accumulate growing logarithmic factors, and the count of $j$'s grows; a new summation theorem with quantified uniformity or a different cancellation mechanism is necessary. The A16 inverse-parity multiplier and its rational Mellin tests are not resolved by fixed-block cancellation.

## 6. Sources, dependence and verification

- [Hughes, arXiv:2612.15815v1](https://arxiv.org/html/2612.15815v1), §2 Lemma 14 and first proof of (2.2) in §3: exact amplifier marking weights and rough Möbius convolution identity. We did **not** invoke the fixed-shift theorem for the growing shifts. The source's Lean statements and verification are for its specified hypotheses, not this extension.
- [B19](../../19-unbalanced-unit-bilinear/B19/B19-unbalanced-unit-bilinear-GRH-zh.md): internal macro-shift unit Type II theorem, all relevant unbalanced power ranges, used in §3.4. This is a conditional research proof, not asserted as an externally independently certified theorem.
- [B20](../../20-reflected-prime-cramer/B20/B20-reflected-amplified-prime-cramer-GRH-zh.md): macro-unit positive-variable Type I Lemmas 21–22, uniform rough factor $D(K)$, divisor-moment truncation and interval separation, explicitly adapted here to the first Möbius-type formula.
- [A21](../../21-reflected-congruence/A21-regularized-joint/FINITE_REFLECTED_CORRELATION.md) and [A22](../../22-dyadic-reflected/A22-joint-blocks/REFLECTED_DYADIC_DELETION.md): the actual reflected joint finite sum and dyadic deletion.

The accompanying JS checks the fixed-prime stripping and unit slope reduction, the exact modulus translation, and the rough Möbius convolution identity on finite ranges. This is not verification of the analytic theorem in Lean, nor an independent certification of the B19/B20 ingredients.
