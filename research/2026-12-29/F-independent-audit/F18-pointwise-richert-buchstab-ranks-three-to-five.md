# F18. A pointwise polynomially rough pair beyond the half-level among true ranks 3–5

**Theorem (unconditional).** For every sufficiently large even $N$, at least $N\mathfrak S(N)/(1000\log^2 N)$ distinct primes $n<N$ have the following properties: $P=N-n$ is squarefree, coprime to $N$, all its prime factors exceed $N^{.037}$, and $3\le\Omega(P)\le5$. There are distinct prime factors $r,q\mid P$ with
$$N^{.270}<r\le N^{.272},\qquad N^{.530}<rq\le N^{.963},\qquad P/(rq)>1.$$
Thus $q>N^{.258}$. Compared to [F17](F17-rank-recursion-two-prime-marker-ranks-three-to-six.md) we increase the guaranteed roughness and lower the maximum true rank from six to five, **but move the $r$ interval**. This does not upgrade F17's original $r\asymp N^{.19}$ exponent to ranks three through five. No assertion singles out rank three, a parity or a Goldbach representation.

## 1. A signed weight with an exact high-rank cutoff

Set $a=.270,b=.272,\gamma=.037,\sigma=.235,D=.530,H=7$, $L=\log N$, $S=\mathfrak S(N)$, $X=NS\log(b/a)/(\gamma L)$ and $T_1=1-a$, $T_0=1-b$. Mark a factor $r$ in $(N^a,N^b]$. Denote the exponents $\log p/L$ of **all other** prime factors of $P$ by $v_i$; the length of this list is $h=\Omega(P)-1$. Write
$$J=H-T_1/\sigma>0,\quad g(v)=(1-v/\sigma)_+,\qquad W=1-\frac1J\sum_i g(v_i).$$
Since $\sum v_i\le1-a$, $\sum_i g(v_i)\ge h-T_1/\sigma$. Consequently $W\le0$ at every $h\ge7$ and for $1\le h<7$
$$ W_+ \le w_h=\min(1,(H-h)/J). \tag{1}$$
This is an upper bound on the **positive part**; no true negative contribution is discarded from a purported upper bound. For this whole proof the $n$-weight is $\log n$ over actual first primes. Discard nonunits, $P<N/L^4$ and squareful rough $P$ as in [F16 §1](F16-pointwise-two-macroscopic-rough-prime-markers.md): their contribution to the single-marker positive mass is $o(X)$. On the retained polynomially rough set the rank and all our weights are bounded by constants.

Write $A$ for the raw first-prime log mass, with $r$ marked. F16's genuine level-$N^{4\gamma}$ lower linear sieve applies since $b+4\gamma=.420<.499$, and gives $A\ge(.549-o(1))X$. The penalty $B$ is the first-prime log mass with each distinct ordered $r,p$ weighted $g(v)/J$. It is nonnegative; thus its small-product BV upper sieve can broaden the sample instead of needing a sieve for a signed object. We require only a *lower* bound on the signed total $A-B$.

Specifically, partition $\gamma\le v\le\sigma$ in $1/M$-cells with $M=20000$. Let $\lambda=.5-b-.001=.227$. For cell right endpoint $v_1$, put $s=(\lambda-v_1)/\gamma$. Whenever $s\ge1$, F16's genuine ordered-marker linear upper sieve with level $N^{\gamma\min(s,4)}$ is available, because every resulting modulus is $\le N^{.499}$. For $1\le s\le3$ use $U_s=2/s$; for $3<s<4$ use $\min(2/3,2.3/s)$ (one may always lower the allowed level to $s=3$), and for $s\ge4$ use $.575$. These are F16's verified upper bounds for $e^{-\gamma_E}F$. Summed remainders are $o(X)$: in each fixed cell there are at most two large marker assignments to $rp$ in a given modulus, with the remaining level divisor supported on primes $\le N^\gamma$.

Independently each cell also has upper constant $2.284=4(.571)$ by F16's actual box cap and full cofactor density: $1-x-v\ge1-b-\sigma=.493$ so $(1-x-v)/\gamma>13$, and $\omega\le e^{-\gamma_E}+2/13!<.571$. There is no empty-cofactor atom in this penalty range. The non-weighted $p$ coordinate has $dv/v$, the $r$ coordinate has $dx/x$, and normalization by $X$ cancels the extra $1/\gamma$ from the cofactor density. Thus for $s\ge1$ a valid cell cost is $\min(U_s,2.284)J^{-1}\int g(v)dv/v$, and for $s<1$ use $2.284$ alone. Formally one can bound a cell by its width times the supremum of $g(v)/v$, as follows directly by weighting either upper sieve at its left endpoint and using $\int dv/v\le\Delta v/v_{\rm left}$. Summation of the finite bin error or a further Riemann refinement is harmless. Every constant invoked applies to the actual nonnegative family and is not a conjectured prime-pair asymptotic. The certified upper bound is
$$B/X\le .1795061729135693+o(1).\tag{2}$$

## 2. Which configurations can pay positive weight without satisfying the conclusion?

Remove the following disjoint bad classes, **upper-bounding only their positive mass**; negative bad mass cannot fund a positive lower bound.
- $h=1$: all semiprimes (the other prime is unrestricted).
- $h=2,3,4$: only those for which *every* other $v_i\le D-x$, $x=\log_N r$. For a common upper majorant impose $v_i\le V=D-a=.260$ instead.
- $h=5,6$: all. For $h\ge7$, no subtraction by (1).
- $h=0$ is impossible after the endpoint deletion, since then $P=r\le N^b$.

F16 §2's true angular rectangle cap 4 applies at each fixed rank to these positive majorants, after multiplying by $w_h$. Sorting/dividing by factorial accounts for multiplicities: fixing the marked $r$ coordinate results in $dx/x$ and the other $h$ slots at total $T=1-x$ have precisely density
$$ B_h^{g,V}(T)=\frac1{h!}\big(1_{[g,V]}(v)/v\big)^{*h}(T),\qquad g=\gamma, \tag{3}$$
using $V=1$ if unrestricted. All coordinates are on compact polynomial ranges, which also justifies replacing $\log_N$ with $\log_P$ in the upper boxes after the deleted endpoint. At the $x$ endpoints/thresholds the functions may be upper approximated by slightly wider boxes with vanishing extra angular mass; the independent semiprime case has density $1/T$ as in (3). With the displayed $X$, the total bad cost at $h$ is therefore at most
$$\big(4\gamma w_h\sup_{T_0\le T\le T_1}B_h^{g,V}(T)+o(1)\big)X .\tag{4}$$

For an auditable computation define $I_0(t)=1_{t\ge0}$, $I_h(t)=\int_0^t B_h^{g,V}(u)du$ when $t\ge0$, zero otherwise. The delayed recursion with **two endpoints** is
$$t B_h^{g,V}(t)=I_{h-1}(t-g)-I_{h-1}(t-V).\tag{5}$$
This holds almost everywhere, enough for all integrals (for $h>1$ take the continuous representative). To prove it, multiply the defining convolution by $t=\sum_i v_i$, sum $h$ symmetric terms, eliminate $v_h$ and keep $g\le t-\sum_{i<h}v_i\le V$. Each remaining term has normalization $1/(h-1)!$. At $h=1$, choose any value at the endpoints consistent with the upper majorant; $T_0,T_1$ are away from those endpoints for our singleton case.

Our [integer proof checker](verify-f18-richert-rank-five.mjs) uses $M=20000$, $Q=10^{16}$. On each cell $[(j-1)/M,j/M]$ the exact numerator in (5) is bounded above by using the *upper* cumulative at $j/M-g$ minus the *lower* cumulative at $(j-1)/M-V$; the lower bound switches the two endpoints and rounded tables. Clip both bounds from below at zero, since the numerator is nonnegative. Divide the upper cell increment by $j-1$ rounding up in units of $1/Q$, and the lower by $j$ rounding down. Cells at or below $hg$ have integral zero. $I_0$ is exact. Induction gives valid simultaneous one-sided bounds for each cumulative, without assuming that the *difference* of the two cumulatives is monotone. For the supremum in (4), bound the numerator by $I_{h-1}^{up}(T_1-g)-I_{h-1}^{lo}(T_0-V)$ and divide by $T_0$. This last use of uniform $x$ endpoints is significant.

In units $X/Q$, the resulting six upper numerators for $h=1,\ldots,6$, respectively, are
$$2032967032967033,\ 2747252748157,\ 31797657828098,\ 266743474148278,\ 1009368375500405,\ 137356530749888.$$
(For $h=2$ the actual restricted density is zero since $2V<T_0$; keeping the small positive overcharge is valid.) After subtracting (2) and all these amounts from $.549$, one obtains the true lower bound
$$\left(\frac{213957946922448}{10^{16}}-o(1)\right)X>.016X$$
eventually for the good positive first-prime marked mass. Negative values of $W$ on good configurations do not cause a problem: the total signed mass is no larger than all good positive mass plus all bad positive mass.

Finally $W_+\le1$, and $n$ has weight $\le L$ and at most three choices of $r$ because $4a>1$. A remaining mark satisfies $2\le h\le4$ and has **some** $q$ with $x+\log_N q>D$; we do not count each such $q$ again. At least one additional prime remains besides $q$, implying $rq\le N^{1-\gamma}$. Since $\log(b/a)\ge (b-a)/b=1/136$, the number of distinct $n$ is at least $.016X/(3L)\ge NS/(1000L^2)$. This is a true four-to-three-family narrowing (three surviving total ranks), not a proof that any one of them occurs at a given $N$.