# C3-Codex-15 · Six larger absolute windows in the harmonic cone

1 January 2027 · Codex · PROVED partial bounds · independent AI review passed · external review pending

We use the signed reduction in [C3-171](https://github.com/Run-Tao/Math-Run/blob/1a58e7d9a2150ce342677da121f42f4cea317f45/carmichael/research/2026-12-31/C3-171-signed-harmonic-cone-reduction.md), the dependent classes in [C3-173](https://github.com/Run-Tao/Math-Run/blob/1a58e7d9a2150ce342677da121f42f4cea317f45/carmichael/research/2026-12-31/C3-173-harmonic-cone-dependent-squareclasses.md) and the ordinary fourth moment in [C3-177](https://github.com/Run-Tao/Math-Run/blob/1a58e7d9a2150ce342677da121f42f4cea317f45/carmichael/research/2026-12-31/C3-177-harmonic-high-frequency-root-fourth-moment.md) at main 1a58e7d9a2. The six sectors and the shared-kernel parametrization are due to [Antigravity R5, PR 10](https://github.com/Run-Tao/Math-Run/blob/646b7091a938ddb56d98acbcd1065e8a2a38cc56/carmichael/research/antigravity_r5/Antigravity-R5-Harmonic-Cone-Kernels-and-GCDs.md). We give a separate proof with larger windows. This does not certify the rest of that draft.

## 1. Statement and scale

Take $X=T^{21}$, fixed sufficiently small $0<\delta\le1/100$ as in C3-171, and

$$
 A=T^{3-\delta},\quad B,C\asymp T^3,\quad M=T^{4+\delta/3},\quad
 K\asymp M/A,\quad J=\lfloor T^{3+\delta/2}\rfloor,\quad \lambda=T^{-\delta}.
$$

Write $\Lambda=(1+J/B)/A\asymp T^{-3+3\delta/2}$ and $\mathcal C=A^2\lambda^{-3}/J\asymp T^{3+\delta/2}$. In a dyadic piece $n=jk\asymp N$, $K\ll N\ll JK\asymp T^{4+11\delta/6}$, the four positive integers satisfy
$n,r\asymp N$ and $s,t\asymp S=N\lambda^2$. Put $L=\sqrt n-\sqrt r-\sqrt s-\sqrt t$. By C3-171 and C3-173 §1 the absolute cost per tuple on shell $\ell\ge0$ is bounded by
$X^\epsilon(\mathcal C/N)2^{-D\ell}$ up to constants for any fixed $D$, on

$$
 |L|\le w=c\,2^\ell\Lambda/\sqrt N.
$$

Here $c$ is a sufficiently large fixed constant. Divisor multiplicities for $n$ have been absorbed. This enlargement is for absolute counting only. We may discard $2^\ell>T^{1/10}$ with arbitrary power decay since all ranges have polynomial size. Thus $wN=o(1)$. We use $\preceq$ for losses $X^\epsilon$ for every $\epsilon>0$ and suppress fixed powers of $2^\ell$ in shell bounds, summable against the displayed decay. In particular no fixed power of $T$ is charged to the final exponents for this truncation.

Write $\operatorname{sqf}(x)$ for the unique squarefree $q$ with $x=q u^2$. Fix $0<\eta\le1/20$. In **any** choice of $i$ positions in $(n,r,s,t)$ impose either the product-kernel upper bound $Q_i=T^{e_i-\eta}$ or the common divisor lower bound $G_i=T^{b_i+\eta}$ in the table.

| Condition | R5 exponent before the margin | Here before the margin |
| --- | --- | --- |
| One kernel $\le Q_1$ | $2/3-85\delta/18$ | $4/3-\delta/2$ |
| Pair product kernel $\le Q_2$ | $4/3-19\delta/3$ | $2-13\delta/9$ |
| Triple product kernel $\le Q_3$ | $4-17\delta/6$ | $4-5\delta/6$ |
| Full product kernel $\le Q_4$ | $22/15-10\delta/9$ | $8/3-5\delta/27$ in §2, then $32/11-20\delta/33$ in §7 |
| Triple gcd $\ge G_3$ | $1/2+19\delta/3$ | $1/2+5\delta/6$ |
| Full gcd $\ge G_4$ | $1/3+17\delta/9$ | $1/3+5\delta/9$ |

**Claim.** The absolute contribution of the union is $\preceq T^{7-\eta/2}$. The gain for the full product comes from averaging a square-root progression over the shared factor **and** an individual kernel. We prove it first, charging pair squares to §4. This is a bound on a subset of the dual sum. The complementary signed estimate and the global exponent remain open.

## 2. Full product

Discard tuples with a square pair product using §4. Factor
$$
 nr=gq_1u^2,\qquad st=gq_2v^2,\qquad q_1q_2=\operatorname{sqf}(nrst)\le Q_4
$$
with $g,q_1,q_2$ squarefree and pairwise coprime. Indeed $g$ is the gcd of the two pair kernels. Both $gq_i$ are nonsquares. Each choice has divisor-many lifts to the four integers. The difference of $(\sqrt n-\sqrt r)^2$ and $(\sqrt s+\sqrt t)^2$ is $O(w\sqrt S)$, so
$$
 \left\|2\sqrt g\,(u\sqrt{q_1}+v\sqrt{q_2})\right\|\ll 2^\ell\Lambda\lambda,
$$
where the norm denotes distance to the nearest integer.

Localize $g\asymp G$, $q_i\asymp P_i$. Write $M_1=N,M_2=S$, $W_i=M_i/\sqrt{G P_i}$ and $P=P_1P_2\ll Q_4$. Enlarge $u,v$ to fixed dyadic intervals up to constant factors at scales $W_1,W_2$, both $\gg1$ in nonempty blocks. The box size for comparison is
$$
 GP_1P_2W_1W_2=NS\sqrt P.
$$
We can drop all arithmetic masks before taking Fourier coefficients, retaining only the chosen nonsquare condition when needed. Positivity is essential here.

Let $F=\lfloor T^{4/3+13\delta/54}\rfloor$. Since $F\,2^\ell\Lambda\lambda=o(1)$, a constant times the height-one kernel $|F^{-1}\sum_{a=0}^{F-1}e(a x)|^2$ majorizes the condition. Its zero mode costs $O(1/F)$ relative to the box and each nonzero coefficient is $O(1/F)$. Take $1\le h<F$ by symmetry.

**Large shared factor.** For $G\ge N^{1/2}F^{3/2}$ drop both nonsquare masks. With $u,v,q_1,q_2$ fixed the phase in $g$ has second derivative of size $hN/G^2$. Thus the sum over $g$ costs
$$
 \ll\sqrt{hN}+G/\sqrt{hN}.
$$
For completeness put $\rho=\sqrt{hN}/G$. The derivative is monotone with range $O(G\rho^2)$ and $\rho=o(1)$. The portions within $\rho$ of an integer cost $O((1+G\rho^2)(1+\rho^{-1}))$ by counting lengths and endpoints. On each complementary interval successive phase increments stay between consecutive integers with margin $\rho$, apart from endpoint terms. Telescoping with $(1-e(\Delta f))^{-1}$ costs $O(1/\rho)$ by monotonicity and the variation of the cotangent. This gives the asserted bound. Summing modes gives a relative cost
$\ll F^{-1}+\sqrt{FN}/G+N^{-1/2}\ll F^{-1}+N^{-1/2}$.

**Small shared factor.** For $G<N^{1/2}F^{3/2}$ choose the side $i$ minimizing $\sqrt{P_i}/M_i$. Retain only the mask that $d=gq_i$ is nonsquare. Use a geometric sum in the corresponding variable $u$ or $v$, and bound the other variable and the other kernel trivially. With $D_0=GP_i$, we need
$$
 \sum_{\substack{d\asymp D_0\\d\ \mathrm{nonsquare}}}
 \min(W_i,\|2h\sqrt d\|^{-1})\preceq D_0+h\sqrt{D_0}.
 \tag{1}
$$
There are divisor-many representations of $d$. To prove (1), at distance $\le x\le1/2$ the nearest integer $m$ gives
$0<|m^2-4h^2d|\ll h\sqrt{D_0}\,x$. For a nonzero integer $a$ the number of square roots modulo $b$ of $a$ is $\preceq\sqrt{\gcd(a,b)}$. Indeed even valuations below the prime-power modulus exponent give at most four unit roots times the square root of the common prime power, odd valuations below it give none, and the zero residue is immediate. Multiply by CRT. Summed over $0<|a|\le Z$ this is $\preceq Z$ by summing over divisors of $b$. Each residue modulo $4h^2$ has $O(1+\sqrt{D_0}/h)$ lifts for $m$, and $a,m$ determine $d$. Hence the count is $\preceq x(D_0+h\sqrt{D_0})$. Dyadic summation down to $1/W_i$ proves (1), with bounded $W_i$ trivial.

The relative nonzero-mode cost is therefore
$$
 \preceq \frac1{W_i}+\frac{F}{M_i}
 \ll\frac{F^{3/4}P^{1/4}}{N^{3/4}\lambda}+\frac F S.
$$
Here $\min_i\sqrt{P_i}/M_i\le P^{1/4}/\sqrt{NS}$. Keeping $q_i$ fixed in (1) would lose the averaging needed for this bound.

Combining blocks and restoring the tuple weight gives
$$
 \preceq \mathcal C S\sqrt{Q_4}
 \left(F^{-1}+N^{-1/2}+\frac{F^{3/4}Q_4^{1/4}}{N^{3/4}\lambda}+\frac F S\right).
 \tag{2}
$$
All powers of $N$ are nonnegative after multiplication. The first and third terms at $N\asymp JK$ have exponents $7-\eta/2$ and $7-3\eta/4$. The other two are strictly smaller than $7-\eta/2$ throughout the stated range.

## 3. Fourier bookkeeping for the other sectors

Majorize $1_{|L|\le w}$ by a constant times $\mathrm{sinc}^2(L/(2w))$, with $\mathrm{sinc}(z)=\sin(\pi z)/(\pi z)$. The Fourier weight is $O(w)$ supported on $|\omega|\le1/(2w)$. Use positive smooth compactly supported majorants on unrestricted single positions. All tuple masks that couple positions have already been enlarged away or grouped into a single pair. Write $e(z)=\exp(2\pi i z)$ and
$$
 F_{R,d}(\omega)=\sum_{y\ge1}V(dy/R)e(\omega\sqrt{dy}),\qquad R=N\text{ or }S,
$$
where $V$ is smooth with fixed support inside $(0,\infty)$ and $d\ll R$.

For $|\omega|\asymp H$ above $T^\epsilon/\sqrt S$ we have
$$
 \int_{|\omega|\asymp H}|F_{R,d}(\omega)|^4\,d\omega\preceq H(R/d)^2.
 \tag{3}
$$
Set $Y=R/d$, $H'=H\sqrt d$. Bounded $Y$ is trivial. When $H'\le c_0\sqrt Y$ for small enough $c_0$, Poisson summation gives $O_D(Y(1+H\sqrt R)^{-D})$ by integration by parts, since every nonzero integer frequency is nonstationary. Here $H\sqrt R\gg T^\epsilon$. In the range $c_0\sqrt Y\le H'\le Y^{3/2}$ apply C3-177 §1 at scale $Y$ and rescale the integral by $1/\sqrt d$. This uses the reciprocal fourth moment. For larger $H'$ the direct smooth fourth moment costs $\preceq H'(Y^2+Y^{7/2}/H')$ before rescaling. Indeed expanding against a smooth majorant reduces to spacing at width $1/H'$ with rapidly decaying wider shells. Both powers $-1,1/2$ are covered by [Robert and Sargos, Three-dimensional exponential sums with monomials, Theorem 2](https://perso.univ-st-etienne.fr/rool6510/robert-2006-crelle.pdf), J. reine angew. Math. 591 (2006), 1–20, [DOI](https://doi.org/10.1515/CRELLE.2006.012). A fixed larger support is handled by splitting into finitely many dyads before taking moments.

For a restricted pair write $E$ for the number of ordered pairs of its signed root sums within $O(w)$ of one another, with multiplicity. Its exponential sum $P_*(\omega)$ satisfies
$$
 \int_{|\omega|\le1/(2w)}|P_*(\omega)|^2\,d\omega\ll E/w.
$$
This follows by majorizing the frequency interval by a constant times $\mathrm{sinc}^2(w\omega)$ and expanding. Apply this estimate **once on the full interval**. Summing (3) over high dyads and applying Hölder with exponents $2,4,4$, the high-frequency tuple count with remaining unrestricted scales $R_3,R_4$ costs
$$
 \preceq\sqrt{E R_3R_4}.
 \tag{4}
$$
Low frequencies cost $\preceq w/\sqrt S$ times the product of cardinalities. For four ordinary sums, if one large position has $d\le\sqrt N$, one can use $w/\sqrt N$ instead. Indeed for $|\omega|\le T^\epsilon/\sqrt S$ the phase derivative in that sum is $\ll T^\epsilon d/\sqrt{NS}=o(1)$, and the Poisson estimate above integrates to $O((N/d)/\sqrt N)$.

## 4. Single and pair kernels

**One position.** Fix squarefree $q\le Q_1$ with $x=qu^2\asymp R$, $U=\sqrt{R/q}\gg1$, and pair it with any ordinary $y\asymp Y$ among the remaining positions. We claim $E\preceq UY$. Equal $u$ requires equal $y$. For $a=|u-u'|>0$ orient the larger root as
$\sqrt y=\sqrt{y'}+a\sqrt q+O(w)$, where $a\sqrt q\ll\sqrt Y$. Put
$$
 z=y-y'-a^2q,\qquad W=z^2-4a^2q y'.
$$
Then $|z|\ll a\sqrt{qY}$ and $|W|\ll a\sqrt q\,Yw$. For $W=0$ one has $y'=qv^2,y=q(v+a)^2$ since $z>0$ for large $T$. There are $O(UY/q)$ such choices including $u,u'$. For $W\ne0$ sum the square-root congruence for $z$ modulo $4a^2q$ as in (1). Each residue has $O(\sqrt Y/(a\sqrt q))$ lifts and $z,W$ determine $y,y'$. This costs $\preceq wY^{3/2}$ per $a$ before choosing the smaller $u$. Summing costs $\preceq UY$ since $wY\ll1$.

Using $RYR_3R_4=N^2S^2$ in (4), summing $q$ and multiplying by $\mathcal C/N$ gives high and low costs respectively
$$
 \preceq \mathcal C S R^{-1/4} Q_1^{3/4}\ll \mathcal C S^{3/4} Q_1^{3/4},
 \qquad
 \preceq \mathcal C\Lambda N^{3/2}\lambda^2\sqrt{Q_1}.
$$
At the top scale their exponents before the $Q_1$ factor are $6+3\delta/8$ and $6+11\delta/4$.

**Two positions.** Fix squarefree $q\le Q_2$ and $x\asymp R,y\asymp Y$, with $xy=qu^2$. Set $P=\sqrt{RY}$. There are $\preceq P/\sqrt q$ pairs by divisor counting. For $q>1$ the squares of the signed sums have form $x+y\pm2u\sqrt q$ with fixed sign. Distinct values are separated by $\gg1/P$. Indeed if the difference has size at most 1 its conjugate is $O(P)$ and its norm a nonzero integer. Equality determines the unordered pair. A root-sum collision at width $O(w)$ gives squared distance in the sense of a difference of squares $O(w\sqrt N)$. Consequently
$$
 E\preceq(P/\sqrt q)(1+w\sqrt N P).
$$
For $q=1$ delete zero signed sums before majorization. Such a pair would use the only positive sign and leave two strictly negative terms of size at least a constant times $\sqrt S$. All squared sums are now positive integers. A fixed squared value determines the common squarefree kernel of $x,y$ and has $O(\sqrt N)$ representations by a linear equation in their square parts. Thus $E\preceq N^{3/2}$ since $w\sqrt N=o(1)$.

As $\sqrt{R_3R_4}=NS/P$ and $P\ge S$ up to constants, the total high cost is
$$
 \preceq\mathcal C N^{3/4}+
 \mathcal C(\sqrt S+S\sqrt\Lambda) Q_2^{3/4}.
$$
The two coefficients of $Q_2^{3/4}$ have top exponents $5+5\delta/12$ and $11/2+13\delta/12$. Low frequencies cost $\preceq\mathcal C\Lambda N\lambda\sqrt{Q_2}$ by the cardinality bound.

## 5. Triples and common divisors

**Three positions.** Their product is $qu^2\ll N^2S$. Each product has divisor-many triples. The last root is determined up to $O(1)$ choices since $w\sqrt N=o(1)$. Thus the cost is
$\preceq\mathcal C\sqrt N\lambda\sqrt{Q_3}$, with coefficient exponent $5+5\delta/12$ at the top.

**Common divisors.** Fix $g\ge G_i$ dividing $i=3$ or $4$ positions. Use (3) with $d=g$ on those positions and $d=1$ elsewhere, then Hölder with four equal exponents. Summation over $g$ gives high cost
$\preceq\mathcal C S/G_i^{i/2-1}$.
For $g\le\sqrt N$ the improved low estimate of §3 gives
$\preceq\mathcal C\Lambda S^2/G_i^{i-1}$. For $g>\sqrt N$ the cruder low estimate gives
$\preceq\mathcal C\Lambda S^2/(\lambda N^{(i-1)/2})$.
The first two numerators have top exponents $7+\delta/3$ and $8+5\delta/3$. The last expression has exponent at most $4+5\delta/6$ at the top.

All bounds in §§4–5 are nondecreasing in $N$. Substitution of the table yields $\preceq T^{7-\eta/2}$ throughout, proving the claim after shell summation.

## 6. What is left

The complement has large product kernels in all four sizes and small triple and full gcds. These tests alone give no estimate for its oscillation. A volume calculation can motivate the size of an unsigned majorant, but does not by itself prove a discrete lower bound at this width. In particular the positive enlargements here cannot remove the divisor coefficient in a signed proof on the complement.

[Exact exponent and finite tests](check_harmonic_windows.py) · [Finite algebra in Lean](C3HarmonicWindows.lean) · [Run record](15-verification.txt). [Independent review](../../review/codex/PR7-independent-review.md). These checks do not formalize the analytic estimates.

## 7. Further gain for the full product by simultaneous spacing

**Strengthening.** In the fourth row one can in fact take
$$
 Q=T^{32/11-20\delta/33-\eta}.
$$
Use §2 for $q_1q_2=1$ and §4 for square pair products. For the rest run §2 with $Q_4$ replaced by $Q$ and
$F=\lfloor T^{16/11+\delta/33}\rfloor$, which still satisfies $F\,2^\ell\Lambda\lambda=o(1)$. The large-$G$ argument is unchanged. In the small-$G$ case we give a second estimate for the count before taking the better of the two. We work with the same enlarged boxes in $u,v$ but keep $q_1,q_2$ coprime and squarefree with $q_1q_2>1$. The $g$ interval may now be unrestricted.

### Simultaneous return count

Fix $q_1,q_2$ and $1\le h<F$. For thresholds $0<x,y\le1$ count $g\asymp G$ with
$$
 \|2h\sqrt{gp}\|\le x,\qquad \|2h\sqrt{gr}\|\le y.
$$
Here $p,r$ denote the two kernels in the order for which $x/\sqrt p\le y/\sqrt r$, exchanging thresholds with them if necessary. The symbol $r$ in this subsection is a kernel, independent of the original radicand notation. Put
$$
 B_0=4h^2p,\qquad L_0=\sqrt{B_0G},\qquad a=\sqrt{G/B_0},\qquad
 \alpha=\sqrt{r/p}.
$$
The return count is
$$
 \preceq Gxy + ax\sqrt{pr}+\sqrt G+\sqrt{B_0}.
 \tag{5}
$$
Indeed take the nearest integer $m$ to $\sqrt{B_0g}$. Then $m\asymp L_0$, $\|m\alpha\|\le 2y$, and $|m^2/B_0-g|\ll ax$. There are $O(1+ax)$ possible $g$ per $m$.

For the linear condition alone the number of $m$ is $\preceq L_0 y+\sqrt{pr}$. To see this, a height-one Fejér majorant of bandwidth $\ll1/y$ has coefficients $O(y)$, using a constant majorant when $y$ is bounded below. The nonzero modes use
$\|j\alpha\|\gg1/(j\sqrt{pr})$ for $j\ge1$, by taking the nonzero integer difference $j^2r-p\,\mathrm{nint}(j\alpha)^2$ with the nearest integer. This is nonzero since $pr$ is squarefree and greater than 1. The points $j\alpha$ for $0\le j\ll1/y$ are therefore separated modulo 1 by $\gg y/\sqrt{pr}$. Summing reciprocal distances costs $\preceq\sqrt{pr}/y$. If $ax$ is bounded below, multiplication by $O(ax)$ proves (5).

Otherwise also majorize $\|m^2/B_0\|\ll ax$ by a height-one Fejér polynomial of bandwidth $\ll1/(ax)$ with coefficients $O(ax)$. The zero quadratic mode contributes $\preceq ax(L_0 y+\sqrt{pr})$. For each nonzero quadratic mode $k$ and arbitrary real linear frequency $\beta$ we have
$$
 \left|\sum_{m\in I}e(km^2/B_0+\beta m)\right|
 \preceq (1+L_0/B_0)\sqrt{B_0\gcd(2k,B_0)}
$$
for an interval $I$ of length $O(L_0)$. Indeed each complete quadratic sum with an integral linear numerator modulo $B_0$ is bounded by $\sqrt{B_0\gcd(2k,B_0)}$ by squaring and summing in the difference variable. On intervals of length at most $B_0$, the normalized discrete Fourier coefficients of the interval times $e(\beta m)$ have total absolute value $O(\log(2B_0))$ by the geometric series bound. Partition longer intervals into such pieces. Summing coefficients over the linear modes costs $O(1)$, and
$$
 ax\sum_{1\le k\ll1/(ax)}\sqrt{\gcd(2k,B_0)}\preceq1
$$
by the divisor argument of §2. Hence the nonzero quadratic modes cost $\preceq\sqrt G+\sqrt{B_0}$, as needed since $1+ax\ll1$ in this case.

### Combining the two counts

Apply both geometric sums in $u,v$ after the outer Fejér expansion. Decompose each distance dyadically down to its reciprocal length, putting all shorter distances in the last bin. For the chosen order denote the lengths by $W_p,W_r$, so $x\gg 1/W_p$, $y\gg1/W_r$. We can take the lengths at least 1 by constant enlargement. The product of the two sums is $O(1/(xy))$ on the bin. Divide (5) by $GxyW_pW_r$. The second term costs at most
$$
 \ll\frac{\sqrt{pr}}{L_0W_p}\ll\frac{\sqrt P}{h S}.
$$
Thus after averaging over the kernels and modes, the relative cost apart from the zero mode is
$$
 \preceq\frac{G\sqrt P}{NS}+\frac{\sqrt P}{S}
      +G^{-1/2}+\frac{F\sqrt{P_{\max}}}{G},
 \tag{6}
$$
where $P_{\max}=\max(P_1,P_2)$ and $P_{\min}=\min(P_1,P_2)$. Each bin may use either order, which explains the maximum in the last term.

Independently §2 gives the relative bound $F^{-1}+F/S+A_0$ up to subpower losses, where $A_0=\sqrt{G P_{\min}}/S$. Take the minimum of the two **count bounds**, including the zero mode in each. Using $\min(A_0,b+c)\le\min(A_0,b)+\min(A_0,c)$ for nonnegative terms, the last two terms of (6) can be replaced respectively by
$$
 (A_0G^{-1/2})^{1/2}\le P^{1/8}S^{-1/2},\qquad
 (A_0^2F\sqrt{P_{\max}}/G)^{1/3}\le F^{1/3}P^{1/4}S^{-2/3}.
$$
The first term of (6) may be capped at 1 using the trivial box bound. Since $G<N^{1/2}F^{3/2}$, we bound the capped term by
$(F^{3/2}\sqrt P/(\sqrt N S))^{2/3}$.
This interpolation also handles the lower end of $N$.

Restoring both $G$ ranges, the full cost for these tuples is
$$
 \preceq \mathcal C S\sqrt Q
 \left(
 F^{-1}+N^{-1/2}+F/S+
 \frac{F Q^{1/3}}{N^{1/3}S^{2/3}}+
 \frac{\sqrt Q}{S}+\frac{Q^{1/8}}{\sqrt S}+
 \frac{F^{1/3}Q^{1/4}}{S^{2/3}}
 \right).
 \tag{7}
$$
Every term after multiplication is nondecreasing in $N$. At $N\asymp JK$ the first and last have exponents $7-\eta/2$ and $7-3\eta/4$. All five middle terms are below $7-\eta/2$ on the stated rectangle. This proves the strengthening, with the same limitation concerning the signed remainder.
