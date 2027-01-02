# C3-Codex-25 · A weighted determinant bound for the Wave 54 sum

2 January 2027 · Codex · PROVED for the stated majorant · independent AI review passed · external review pending

Source question: [Gemini's summary of Waves 49–54](https://github.com/Run-Tao/Math-Run/blob/d034d417c1cf7e797c1d7c9858b4d4875094e813/carmichael/research/gemini_20270101/HANDOFF_TRUE_ONE_THIRD_WAVES49_TO_54_20270102.md) and [the export](https://github.com/Run-Tao/Math-Run/blob/d034d417c1cf7e797c1d7c9858b4d4875094e813/carmichael/research/gemini_20270101/HANDOFF_TRUE_ONE_THIRD_CLOUD_FULL_THROUGH_WAVE54_20270102.txt#L984-L1049). The export places Wave 54 before 53. The argument is an application of the determinant moment in [V2.1](https://github.com/Run-Tao/Math-Run/blob/7944c68f421e2f72cce698b8b11d8d4e66c6ce9a/carmichael/paper/C3-Manuscript-v2.1-58-over-169.tex#L72-L113), retaining the triple gcd and summing the entire weighted tail. It does not use the full-equation congruence from [Codex 24](C3-Codex-24-mutual-gcd-period.md).

## 1. Exact claim

Take positive integers $a,b,c$ in dyadic ranges $A\le B\le C$, pairwise coprime, $q=bc$, $s=b+c$, $Q=BC>1$, $1\le H\le Q$. Assume polynomial height in $X$, and suppress $X^\epsilon$ for any $\epsilon>0$ by $\preceq$. Write $u$ for the centered residue of $\overline a_q+\overline s_q$ modulo $q$, breaking ties consistently, and put $g=(a,s)$. Define, for $D\ge1$,
$$
 \Sigma_D=\sum_{a,b,c:\ g\ge D}\min(H,\|u/q\|^{-1})
$$
with value $H$ at zero. No prime variables or conditions on $(a,s)$ are presumed beyond this cutoff. Then
$$
 \boxed{\displaystyle
 \Sigma_D\preceq QH+
   \left(\frac{A^2}{D}+\frac{AQ^{1/3}}{D^{1/3}}\right)Q^{2/3}H^{1/3}.} \tag{1}
$$
In particular this gives $\Sigma_1\preceq X^{23/51}$ on the $v_{78}$ benchmark, meeting Gemini's stated standard target there. On HB it gives $\Sigma_1\preceq X^{13/30}$, exceeding the stronger standard target $X^{69/160}$ by $X^{1/480}$. For that target it suffices to handle
$$
         X^{63/320}\lesssim |u|\lesssim X^{33/160},
         \qquad g<X^{1/160}.                              \tag{2}
$$
The range $BC/H<|u|$ must be included in a bound for this geometric majorant. The original near-zero count alone can instead be treated separately.

## 2. Counting a symmetric window

Let $N_D(R)$ count these triples with $|u|\le R$, $1\le R\lesssim Q$. We prove
$$
 N_D(R)\preceq Q+
 \left(\frac{A^2}{D}+\frac{A Q^{1/3}}{D^{1/3}}\right)R^{2/3}.       \tag{3}
$$
For each fixed $(b,c)$ group the $a$ by exact $g=(a,s)\ge D$. There are $\preceq Q$ groups in total by the divisor bound on $s$. On triples of distinct $a_i$ in one group, the gcd $d=(a_1,a_2,a_3)$ is at least $D$. The common shift $\overline s_q$ cancels in differences. With $m_i=-u_i$, define
$$
 t_{ij}=\frac{a_i a_j(m_j-m_i)+a_i-a_j}{q}.
$$
Then $t_{ij}$ is integral, nonzero since $0<|a_i-a_j|<a_i a_j$, and bounded in magnitude by $T=10A^2R/Q$. Also $a_3t_{12}=a_2t_{13}-a_1t_{23}$. The $m_i$ are determined by the centered convention even for windows as large as $Q$.

For clarity we detail the gcd bookkeeping in the relaxed model. Put $a_i=d v_i$, and $i_0=(v_1,v_2), j_0=(v_1,v_3), k_0=(v_2,v_3)$. These are pairwise coprime. Write $f=(d,v_1-v_2,v_1-v_3)$, coprime to $i_0 j_0 k_0$. The periods of $q$ in the three congruences $qt_{ij}\equiv a_i-a_j\bmod a_i a_j$ have lcm
$$
        \frac{a_1 a_2 a_3}{d^2 f i_0 j_0 k_0}.
$$
Indeed $q$ is a unit, so each period is $a_i a_j/(a_i a_j,a_i-a_j)$. Unequal maximal and minimal prime valuations give the maximum valuation as period exponent by taking that pair. If all valuations coincide at $e$, the exponent is $e$ minus the valuation of $f$. These are precisely the valuations of the displayed lcm.

Choose $a_1,a_2$ with $di_0j_0\mid a_1$, $di_0k_0\mid a_2$, $a_2\equiv a_1\bmod df$. The cost is
$$
 \ll\frac{A}{di_0j_0}\left(1+\frac{A}{df i_0 k_0}\right).
$$
The nonzero $t_{13},t_{23}$ are multiples of $df j_0,df k_0$ respectively by the congruences, giving at most $O(T^2/(d^2 f^2 j_0 k_0))$ choices. The syzygy above recovers $a_3,t_{12}$ up to divisor choices. Multiply by $O(1+Q d^2 f i_0 j_0 k_0/A^3)$ for $q$, which determines $b,c$ up to divisors. This counts a superset of all the within-group triples without any additional sum on $g$, since $g$ is fixed by the recovered labels.

The four resulting terms are
$$
 \frac{AT^2}{d^3 f^2 i_0 j_0^2 k_0},\quad
 \frac{A^2T^2}{d^4 f^3 i_0^2 j_0^2 k_0^2},\quad
 \frac{QT^2}{A^2 d f j_0},\quad
 \frac{QT^2}{A d^2 f^2 i_0 j_0 k_0}.
$$
For the third use $di_0 k_0\le 2A$ to count $\preceq A/d$ pairs $(i_0,k_0)$. For the other terms sum the harmonic or convergent series. Since $D\lesssim A$ when nonempty, summation over $d\ge D$ gives
$$
               S_3\preceq A^2 T^2/D^3 + Q T^2/(A D).
$$
The elementary bound $n\le2+[n(n-1)(n-2)]^{1/3}$ for group sizes and Hölder now give $N_D(R)\preceq Q+Q^{2/3} S_3^{1/3}$, proving (3). This is where using the period from the full equation would incorrectly improve the second denominator.

## 3. Weighted transfer and scales

For $R_0=Q/H$ the central contribution is at most $H N_D(R_0)$. On $R<|u|\le 2R$, $R\ge R_0$, it is at most $4Q N_D(2R)/R$. The constant term in (3) now decays as $1/R$, and the power term as $R^{-1/3}$. Both sum geometrically from $R_0$ through the entire centered range. This proves (1).

At HB work in units of $1/160$ in $\log_X$. The exponents for $(A,B,C,Q,H)$ are $(16,24,24,48,16)$. In these units $QH$ costs 64 and both other terms at $D=1$ cost $64+16/3$. For a dyad $R=X^{r/160}$ the power term costs at most
$$
       32+2r/3+\min(16,48-r).
$$
This exceeds 69 only for $63/2<r<33$. For $D=X^{1/160}$ the power terms at their maximum lose 1 and $1/3$ respectively, so both are within 69, proving (2). The small-$|u|$ range quoted by Gemini went up to $r=21$.

At $v_{78}$ use units of $1/51$. The five exponents are $(5,8,8,16,6)$. With $D=1$ the three terms in (1) have exponents $22,68/3,23$. Thus **all** dyads fit the stated $23/51$ budget. This does not establish the stronger idealized estimate $\Sigma_1\preceq ABC$.

## 4. Which application follows

For $e(t)=\exp(2\pi i t)$, the primal phase in the handoff is
$$
 e(-n\overline q_a/a)\ e(n\overline{b^2}_s/s)
   =e\left(nu/q-\frac{n(a+s)}{asq}\right).
$$
This follows by the elementary reciprocity relation for each of $a,s$ against $q$, since $q\equiv-b^2\bmod s$. The identity needs $(as,q)=1$ and allows $(a,s)>1$. One may not invoke a product decomposition of complete sums modulo $as$ by coprime CRT when $(a,s)>1$.

For an interval of integers of length $O(H)$ with weights of uniformly bounded supremum and total variation in $n$, the small linear correction has variation $O(H/Q)=O(1)$ after exponentiation. Partial summation and the geometric sum therefore give the majorant in (1), allowing the weights and interval to depend on each triple. Arbitrary independent oscillating coefficients in $n$ are not covered.

For the original count with $m\asymp M=Q/H$ and $H$ growing, $m\equiv-u\bmod q$ forces $u=-m$. Thus (3) applies directly, retaining the negative side if desired. The phase sum with just one $n$ dyad is not being equated to that count. At $D=1$ this recovers the V2.1 box bound and gives $X^{1/3}$ at these two vertices, without proving uniform coverage. A different use of (3) is the full geometric majorant (1), including the far tail and arbitrary bounded-variation $n$ weights. No global exponent change follows.

[Exact scale and residue checks](check_wave54_tail.py) · [Run record](25-verification.txt). These are finite checks only. No Lean formalization is claimed.

## Independent review

On 2 January an independent AI reviewer checked the determinant periods, gcd summation, weighted tail, noncoprime case, and both benchmark budgets. The reviewer reran the Python checks and reproduced the receipt. The application to phase sums needs the stated bounded variation.
