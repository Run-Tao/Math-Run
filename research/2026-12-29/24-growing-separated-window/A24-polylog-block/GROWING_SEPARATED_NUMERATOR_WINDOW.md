# A24: Explicit logarithmic-power numerator window on separated complementary tests

**Status.** We extend A23's fixed $(d,e)$ reflected congruence cancellation to an explicit growing window $d,e\le(\log N)^{1/10000}$, under the same GRH and internal B19/B20 macro-unit analytic results. A quantitative elementary Bonferroni sieve replaces A23's variance-only bound for unmarked ordinary integers. The key enabling geometry is the strict separation of the two spatial windows: after every stripping and gcd division, the magnitude of the additive shift remains comparable to the product scale, uniformly even for the growing numerator indices. Thus the **existing** B19 macro-ratio theorem applies; we do not assume an unproved extension of it to $|\nu|/X\to0$. This is another genuinely negligible portion of the A21 reflected arithmetic sum, not cancellation of the full sum or a Goldbach proof. The analytic proofs have not been verified in Lean.

## 1. Detector and claimed growing block

Let $N\to\infty$, $L=\log N$, $\rho=1/100$, and let $V\in C_c^\infty((0,1)^2)$, $W=-(u\partial_u+v\partial_v+1)V$. Suppose the actual support of $W$ obeys fixed constants
$$0<c_0\le u,v\le C_0<1,\qquad 0<h_0\le |u-v|\le h_1<1.\tag{24.1}$$
This is compatible with the Goldbach detector: take nonnegative smooth one-variable windows $f,g$ with disjoint compact supports separated by a positive gap, on complementary subintervals (e.g. inside $(.4,.45)$ and $(.55,.6)$), and set $V=(1-u-v)f(u)g(v)$. Then $W$ remains supported on those separated windows and $W(u,1-u)=f(u)g(1-u)$, which can be chosen to have positive integral. The construction preserves the Mellin zero $\widetilde W(s,t)=(s+t-1)\widetilde V(s,t)$.

In the A21 reflected regularization take $X=N$ and its fixed smoothing parameters (for example $Y=N^{1.1},M=41$). Set
$$ D_L=\left\lfloor L^{1/10000}\right\rfloor.$$
Consider the actual finite centered sub-block
$$\begin{aligned}
\mathcal C_{\le D_L}(N,w)
={}&\frac1N\sum_{\substack{d,e\le D_L\\ r,k\ge1,\ (d e r k,N)=1}}
\frac{\mu(r)\mu(k)\psi_{Y,M}(d)\psi_{Y,M}(e)}
     {d^{1+w}e^{1-w}}\,
 W\!\left(\frac{r}{Ne},\frac{k}{Nd}\right)
 \left(1_{dr\equiv ek\bmod N}-\frac1{\varphi(N)}\right).
\end{aligned}\tag{24.2}$$
Here $|w|\le\rho$ uniformly. This is precisely a restriction of formula (21.6) in A21, not a substitute integrand. The true equality $dr=ek$ has identically zero weight under (24.1). We prove, with the dependencies above,
$$\boxed{\mathcal C_{\le D_L}(N,w)\ll_W L^{-1/1000}.}\tag{24.3}$$
The exponent is deliberately conservative and not optimized. No restriction on $N$ beyond the unit conditions in the arithmetic sum and the stipulated GRH input is used.

## 2. Uniform growing-slope geometry

Fix $d,e\le D_L$ with $(de,N)=1$; other pairs contribute nothing. Write $g=(d,e)$, $a=d/g,b=e/g$, $\ell=\operatorname{lcm}(d,e)=de/g= gab$. A nonzero congruence is
$$ ar-bk=jN,\qquad j\ne0,$$
because $g$ is coprime to $N$. With $u=r/(Ne)$, $v=k/(Nd)$, this equation gives the exact relations
$$ ar=N\ell u,\quad bk=N\ell v,\quad j=\ell(u-v).\tag{24.4}$$
By (24.1), $h_0\ell\le|j|\le h_1\ell$, $|j|\le D_L^2$ and $r,k$ lie in the indicated positive comparable windows. Thus there are at most $2D_L^2$ possible nonzero $j$ for each $d,e$, and **each occupied $j$ has macro size relative to the lcm**. This is the reason small-shift Type II extensions will not be needed.

As in A23, ignore the identically zero nonsquarefree terms and set $C=\operatorname{rad}(|j|ab)\le D_L^4$. Partition by the exact fixed-prime factors $r_0,k_0$ dividing $C$ and occurring in $r,k$. Now $C$ grows, but satisfies the displayed explicit bound, and the number of choices of $(r_0,k_0)$ is at most $C^2\le D_L^8$. Put $r=r_0 n,k=k_0 m$, so $(nm,CN)=1$. Define $A=a r_0,B=b k_0$, $s_0=(A,B)$. For a nonempty case $s_0$ is coprime to $N$, hence divides $j$ and $s_0\le|j|\le\ell$. Reduce to
$$a' n-b'm=j'N,\qquad a'=A/s_0,\quad b'=B/s_0,\quad j'=j/s_0 .$$
Exactly as in A23, $(a',b')=1$ and $(a'b',j'N)=1$ in a nonempty case: a common prime with the determinant and one slope forces the opposite stripped variable to be divisible by a prime of $CN$, impossible. The Möbius weight splits as $\mu(r_0)\mu(k_0)\mu(n)\mu(m)$ with fixed signs for each stripping. The reduced slopes satisfy $1\le a',b'\le D_L^5$, and all their prime factors, as well as those of $C$, lie far below the sifting cutoffs used below.

Introduce the correct macro scale for this case,
$$ x=\frac{N\ell}{s_0},\qquad L_x=\log x,\qquad
 P=b'm=a'n+\nu,\quad \nu=-j'N.$$
Then $N\le x\le ND_L^2$, $L_x=L+O(\log L)$, and (24.4) gives
$$ a'n=x u,\qquad P=b'm=x v,\qquad |\nu|=x\,|u-v|.\tag{24.5}$$
Hence $a'n,P\in[c_0x,C_0x]$ and $|\nu|/x\in[h_0,h_1]$. On any interval covering the support along this line, both $u,v$ remain between the same fixed positive bounds and their difference $j/\ell$ is fixed. The source intervals have
$$c_0x/D_L^5\le n,m\le C_0x,$$
and therefore $n,m\gg x^{.99}$ for large $N$ (or any fixed smaller exponent). The constants in (24.5) do not deteriorate with $d,e,j,r_0,k_0$ in the growing window.

Finally the actual weight along this reduced relation is uniformly of bounded variation. In fact
$$u=\frac{r_0n}{Ne},\qquad
 v=\frac{k_0(a'n+\nu)}{b'Nd},\qquad
 \frac{du}{dn}=\frac{dv}{dn}=\frac{r_0}{Ne}.$$
The last identity uses $a'/b'=a r_0/(b k_0)$ and $a/b=d/e$. Reparametrizing by $u$ therefore bounds its total variation by the fixed integral of $|\partial_u W|+|\partial_v W|$ along an interval of uniformly bounded length; its sup norm is at most $\|W\|_\infty$. This verifies the uniform bounded-variation condition needed for interval partial summation, even when the slopes and stripped factors grow.

We prove a source interval correlation estimate uniformly for all such reduced parameters. The constant-ratio property (24.5) allows B19 at every nonempty dyadic Type II product below; this is not an appeal to a previously unverified polylogarithmic *small-ratio* extension.

## 3. Amplified interval estimate with growing but small smooth slopes

Use the amplification in A23 §§3–4 on scale $x$, with $Z=e^{L_x^{1-\kappa}}$, $U=x^{1/5}$, $E=x^{1/100}$, $Q=x^{9/20}$. We track its actual parameter dependence to get uniformity, rather than substituting growing parameters into A23's fixed theorem.

Choose fixed Hughes band parameters
$$c=2,\quad \kappa=1/20,\quad \vartheta=1/4,$$
which satisfy the required inequalities $\kappa<\min(\vartheta,(1-2\vartheta)/3)$ and $2\vartheta+3\kappa<1$ in the B19 regime. Use standard start $w_1=L_x^\kappa$ and ratio $8c$. Strip primes dividing $\nu C a'b'$ out of all bands. The product $C a'b'$ has only primes $\le D_L^{14}$ (indeed much smaller), all below the first band for large $N$; primes dividing $\nu$ above the start have count at most $O(L_x/\log f)$ for $f=e^{L_x^\kappa}$ and total reciprocal mass $O(L_x/(f\log f))=o(1)$ uniformly since $\log|\nu|\ll L_x$. Thus the standard band masses satisfy $V_i=\log c+o(1)$ uniformly, and all remaining primes are units modulo $\nu,C,a',b'$. No fixed-prime threshold involving the growing $\nu$ is required.

For each fixed $K_0$-size band set $T$, define $\mathcal A_T$ and the amplifier
$$F(P)=\sum_{\substack{v h=P\\v\in\mathcal A_T}}\xi(v)\gamma(h),$$
with the same multiplicative $\xi$, bounded $\gamma$ and $(h,\nu)=1$ support as A23. In particular $F(P)$ forces $(P,\nu)=1$, which by $(a',\nu)=1$ implies $(n,\nu)=1$ for $P=a'n+\nu$. Set $g(n)=\mu(n)1_{(n,C)=1}$. We require an arbitrary fixed log saving,
$$\sum_{n\in I}g(n)F(a'n+\nu)\ll_{A_*}xL_x^{-A_*},\tag{24.6}$$
uniformly in all the current growing parameters and allowed source intervals $I$ (within (24.5)). Here and below all constants depend on the fixed chosen analytic/log-saving parameters and the support of $W$, not on the particular growing $d,e,j,r_0,k_0$. We establish that uniformity as follows.

### 3.1 Type I constants and unit restrictions, explicitly uniform

Use B20's Type I proof (as adapted in A23 §3.1) directly in the positive variable $P\asymp x$. Its large-sieve inputs depend on $P\ll x$, $\#\mathcal A_T=x^{o(1)}$, band-product lengths $x^{o(1)}$, fixed band count $K_0$, and $v\perp\nu$. All these hold uniformly here. Neither the coefficient $a'$ nor $b'$ enters that positive-variable proof: $|F(P)|\le\tau(P)$, $\sum_{P\ll x}|F(P)|\ll x$, and the progression bound $\sum_{P\ll x,P\equiv\nu\bmod q}|F(P)|\ll x/q$ for $q\le Q$ follow from the same single-unit-class count in $h$ and the same harmonic mass bound as in A23. The conductor high-tail bound and Lemma22-style reduction (23.3) are therefore uniform in these variables, provided the moduli remain $\le Q$ and are units to $\nu$. This checks the constants in the low-conductor method rather than assuming the original fixed-shift theorem.

All primes dividing $C\le D_L^4$ are below $Z$, so $g(n)$ remains exactly of Möbius type with smooth-part function $g_0(s)=\mu(s)1_{(s,C)=1}$ arbitrary bounded. Since $n\ge c_0 x/D_L^5$, when the $Z$-smooth part $s\le E$ the rough part is
$$r(n)=n/s\ge c_0 x/(D_L^5 E)\gg x^{.98}>U,$$
for all sufficiently large $N$, uniformly; the first term of the exact identity (23.4) therefore vanishes. The smooth-part tail $s>E$ and later rough-divisor expansion tail $e>E$ retain the Rankin bound $x L_x^{O(1)}e^{-c L_x^\kappa}$ on their integer support. For their weighted removal, $n\le Cx$ and the map $n\mapsto P=a'n+\nu$ is injective into positive $P\le Cx$ on the relevant intervals. The ordinary divisor moments for both variables give uniform Hölder bounds by $x L_x^{O(1)}$, independent of $a',b'$. There is no factor proportional to the slope from these counts. Thus all arbitrarily strong log-saving tail estimates in A23 §3.2 remain valid.

The surviving Type I weights are still (23.5), with $|W_y|\le\tau_4(y)$ and $y\le x^{.42}$. As before $F(P)$ imposes $(n,\nu)=1$, so all contributing $y\mid n$ can be restricted to $(y,\nu)=1$ without an extra divisor or residue decomposition. The translated modulus is exactly $q=a'y$, with
$$q\le D_L^5 x^{.42}<x^{.43}<Q,\qquad(q,\nu)=1.$$
The weight at $q$ is simply the old weight at $q/a'$ (zero unless that is an integer), bounded by $\tau_4(q)$, with no multiplicity loss.

For low primitive conductors $\ell_0\le R_0=L_x^{B_0}$, their prime factors and those of $a'\le D_L^5$ are below $Z$. Thus the factorization (23.6) holds with $a'$ in place of the formerly fixed $a$. Its smooth factor is bounded by $O(L_x^2)$ using $\phi(a'se)\ge\phi(s)\phi(e)$, with no dependence on $a'$. The rough factor equals $D(P|\nu|)^2+O(L_x^2/Z)$, uniformly since $|P\nu|\ll x^2$. This is the precise range of the B20 rough reciprocal coefficient proof (its argument uses only $\log |P\nu|\ll L_x$). Hence these low-conductor factors are arbitrarily log-small uniformly. Choose the fixed $B_0$ large for the high-conductor error and then the low-factor decay exponent large for the $O(R_0^2)$ character count. The first Type I contribution is $O(xL_x^{-A_*})$ with uniform constants as claimed.

### 3.2 Type II constants and actual B19 product scales

For the remaining term of (23.4), put $q_1=a' s d$, $k>U$ with $d>U$ and both rough. Because $a'$ is entirely $Z$-smooth, $s(q_1)=a's$, $r(q_1)=d$; thus the coefficient is still exactly the B19 admissible arbitrary bounded smooth-part function $g_0(s(q_1)/a')$ with the restrictions $a'\mid s(q_1)$ and $s(q_1)/a'\le E$, times $\mu(r(q_1))1_{r(q_1)>U}$. The fact that $a'$ grows as $D_L^5$ does not change the admissibility definition: that function may vary arbitrarily. Units modulo $\nu$ are forced by $F(P)$, and the $k$ coefficient is the rough $e_U(k)$ cut at a fixed sufficiently large power of $L_x$. The discarded coefficients are again bounded by the uniform divisor moments for $n\ll x$, $P\ll x$, using $k\mid n$; no slope loss occurs.

The actual Type II shift relation is $q_1 k+\nu=P$, with $q_1 k=a'n\asymp x$ and (24.5) bounding $|\nu|/x$ above and below by fixed constants. On each nonempty dyadic block, its product scale $X'=MN'\asymp x$, and each original factor exceeds $U$, up to a constant from dyadic subdivision. Thus the minimum scale is $\gg x^{1/5}\gg (X')^{1/6}$, the full B19 regime. The macro shift satisfies $|\nu|\asymp X'$ with constants depending solely on (24.1), not on the growing slopes. B19 is explicitly uniform in that fixed comparable-ratio range, in arbitrary admissible $g_0$, arbitrary bounded cofactor $\gamma$, band data obeying the fixed parameter inequalities, and all such unit factors. Our bands are defined at scale $x$; since $X'\asymp x$ with fixed constants, the exponent slack in these inequalities is unchanged. No assumption from B23 or a missing small-ratio theorem enters.

As A23/B20, separate the condition $q_1k\in a'I$ by equivalent half-integer endpoints and truncated log-Fourier integration with $L^1$ cost $O(L_x)$, height $\le x^4$ and point error $O(x^{-3})$ on the actual product support $\asymp x$. The scalar $a'$ merely specifies the endpoints, which lie in fixed comparable ranges of $x$; the half-integer distance for the integer product is uniform. This introduces allowed Mellin twists and, after $O(L_x^2)$ dyadic blocks, a fixed log cost. B19 with sufficiently strong log saving absorbs the costs and the bounded-log $\beta$ coefficients; its full proof uses fixed parameters chosen for that saving, not for the particular growing $a',b',\nu$. The point errors remain negligible by the same divisor-moment bounds. This proves (24.6) uniformly under the stated dependencies.

## 4. A quantitative plain-integer band sieve

We strengthen A23's elementary second-moment unmarked bound using a direct finite Bonferroni truncation; only ordinary integer counts are needed, not a sieve along primes or a shifting arithmetic progression.

Let $B_{\mathrm{bands}}$ be the number of bands. With $w_1=L_x^\kappa$ and ratio $8c$, for all sufficiently large $x$,
$$
B_{\mathrm{bands}}\ge
 \frac{\vartheta-\kappa}{2\log(8c)}\,\log L_x,\qquad
 B_{\mathrm{bands}}\ll\log L_x .
$$
The harmonic mass of each retained band is between $\frac12\log c$ and $2\log c$, uniformly as shown above. Fix the constant amplifier mark count $K_0$ supplied by (24.6). For any set $S$ of all but at most $K_0$ bands, let $\mathcal P_S$ be its retained primes and $\mu_S=\sum_{p\in\mathcal P_S}1/p$. Since $B_{\mathrm{bands}}-K_0\ge B_{\mathrm{bands}}/2$ for sufficiently large $x$,
$$
 \gamma_0\log L_x\le\mu_S\le C_\mu\log L_x,\qquad
 \gamma_0=\frac{(\vartheta-\kappa)\log c}{8\log(8c)}
          =\frac1{160},
\tag{24.7}$$
for a fixed constant $C_\mu$. Take $T$ so that $J=2T+1$ is an odd integer of size $O(\log L_x)$ with $J\ge e^2 C_\mu\log L_x$ and $J\ge2\gamma_0\log L_x$. Count integers $m\le C_1 x$ (fixed $C_1$) divisible by no prime in $\mathcal P_S$. The even Bonferroni upper bound is
$$
\sum_{j=0}^{2T}(-1)^j
 \sum_{p_1<\cdots<p_j\in\mathcal P_S}
       \left\lfloor\frac{C_1 x}{p_1\cdots p_j}\right\rfloor .
$$
There are at most $(1+|\mathcal P_S|)^{2T+1}$ floor corrections. As every prime is at most $e^{L_x^\vartheta}$, this is $\exp(O(L_x^\vartheta\log L_x))=x^{o(1)}$, uniformly in $S$ and the deleted primes.

The main part is $C_1x$ times a truncation of $\prod_{p\in\mathcal P_S}(1-1/p)$, which is at most $e^{-\mu_S}\le L_x^{-\gamma_0}$. The tail after the even truncation is bounded absolutely by
$$
\sum_{j\ge J}\frac{\mu_S^j}{j!}
 \le 2 (e\mu_S/J)^J\le 2 e^{-J}\le 2 L_x^{-2\gamma_0},
$$
using the factorial bound $J!\ge(J/e)^J$ and subsequent term ratio at most $e^{-2}$. This proves a uniform upper bound $O(x L_x^{-\gamma_0})$ for the count with no selected prime in $S$.

If $m$ occupies fewer than $K_0$ bands, there is such a set $S$ of all but at most $K_0$ bands having no prime factor of $m$. There are at most $O((1+B_{\mathrm{bands}})^{K_0})=L_x^{o(1)}$ choices. Union bounding and using (24.7), for every sufficiently large $x$ (threshold depending on fixed $K_0$),
$$\boxed{
 \#\{m\le C_1x:\varpi(m)<K_0\}\ll x L_x^{-1/320}.
}\tag{24.8}$$
All implied constants are uniform in the growing macro cases above. This is an ordinary integer bound; applying it to the actual fixed or growing-slope progression by counting a superset is legitimate, because the map $n\mapsto m$ along the equation is injective.

## 5. Uniform Möbius correlation and the final growing sum

The mark-removal argument of A23 §4 is now uniform in the growing $b'$ as well: all selected band primes exceed and are coprime to $b'\le D_L^5$. For each fixed-size set $T$, the identity for $F_T(m)$ and $\rho_T(h)$ is exactly the same. The marked function on $P=b'm$ is realized by
$$ \xi(v)=\mu(v),\qquad
 \gamma(h)=1_{b'\mid h,\ (h/b',C\nu)=1}
                      \mu(h/b')\rho_T(h/b')\quad(h>0).$$
This is just a single bounded cofactor function, with no factor $b'$ in the number of amplifier sums. Since selected primes are coprime to $b'C\nu$, $vh=P$ gives $b'\mid h$ and the source unit conditions are precisely those checked in §3. On terms with a selected prime squared the cofactor error at most 2 costs $O(x/f)$ per $T$; the ordinary integer count $m\le C_1x$ and injectivity suffice uniformly, even though $b'$ grows. For each $T$ the actual amplified sum is bounded by (24.6). The number of $T$ is $L_x^{o(1)}$, so taking a fixed sufficiently strong amplifier log saving makes the marked contribution negligible relative to $xL_x^{-1/320}$; this does not require $K_0$ to grow with $N$. The unmarked part is bounded by (24.8), since $|\mu(n)\mu(m)|\le1$. Consequently
$$
\sum_{\substack{n\in I,\ m=(a'n+\nu)/b'\in\mathbb N\\(nm,C\nu)=1}}
 \mu(n)\mu(m)\ll x L_x^{-1/320}\tag{24.9}$$
uniformly in all the growing slopes and stripping data satisfying (24.5). This improves A23's fixed-parameter bound for the separated detector and is an actual growing-parameter theorem, not a diagonalization. Bounded-variation partial summation, with the exact derivative equality in §2, gives the same bound with our $W(r/(Ne),k/(Nd))$ weight.

For fixed $d,e,j$ and stripping choices, $x=N\ell/s_0\le N D_L^2$ and $L_x\asymp L$. Thus (24.9) is at most $O(N D_L^2 L^{-1/320})$. There are at most $D_L^2$ pairs $(d,e)$, at most $2D_L^2$ nonzero $j$ per pair, and at most $D_L^8$ stripping patterns in each. The summation coefficient $d^{-1-w}e^{-1+w}\psi_{Y,M}(d)\psi_{Y,M}(e)$ has absolute value at most 1 for all our shifts. The total normalized nonzero-congruence indicator contribution in (24.2) is therefore bounded by
$$ O_W(D_L^{14}L^{-1/320}). \tag{24.10}$$
This count is deliberately coarse; no hidden average across variable slopes has been used.

The true-equality indicator is absent by (24.1). The independent principal subtraction in (24.2) is small on this growing window: A21's independent Möbius sum estimate at $\theta=3/4$ gives for each $d,e$ a bound $N^{3/2+o(1)}(de)^{3/4}$. After dividing by $N\phi(N)$ and including $d^{-1-\Re w}e^{-1+\Re w}$, the exponents of each of $d,e$ are negative. The total background over $d,e\le D_L$ is at most $N^{-1/2+o(1)}D_L^2$, hence negligible. This is only a bound for the small growing window; the principal subtraction on the full long range remains centered and is not declared negligible.

Combining,
$$
 |\mathcal C_{\le D_L}(N,w)|
 \ll_W D_L^{14}L^{-1/320}+N^{-1/2+o(1)}D_L^2.
$$
Since $14/10000-1/320=-0.001725<-1/1000$, equation (24.3) follows uniformly on the fixed complex shift disk. More generally any fixed logarithmic exponent $\xi>0$ with $14\xi<1/320$ may be used in the same separated argument, with the corresponding positive log saving. The explicit choice above is safely inside that range.

## 6. Limit and dependencies

This is an explicit, unconditionally-in-the-shift-size growing arithmetic window **given GRH and the previously proved internal macro-unit Type II theorem**. Its effectiveness comes from the separated detector: the actual large additive determinants have macro size (24.5), so neither a fixed-shift theorem nor a new polylogarithmic small-ratio theorem was used. The proof depends analytically on B19/B18 and B20 as in A23; their correctness is not claimed to be independently certified by the finite tests here. All large-prime omissions, source factorization bounds, and ordinary band-count estimates were tracked uniformly in the growing parameters rather than interpolating estimates with unquantified fixed-parameter constants.

For intersecting windows the quantity $|u-v|$ can tend to zero, so the macro-ratio argument fails in exactly that region; this note makes no claim there. Even with separated windows, $D_L$ grows logarithmically whereas the joint reflected numerator range after A22 can extend to powers near $N$. The retained centered long congruences remain uncontrolled. This theorem removes a true increasing set of arithmetic blocks with a log-saving error and preserves the positive Goldbach boundary test, but neither the full reflected ratios error nor A16's inverse-weighted conclusion follows.

The associated finite JS checks verify the scaled gcd/unit/macro identities including the derivative equality, the conservative exponent arithmetic and the exact even Bonferroni upper bound on small finite prime sets. They do not certify the sieve asymptotics, B19/B20 proofs, or any statement in Lean.
