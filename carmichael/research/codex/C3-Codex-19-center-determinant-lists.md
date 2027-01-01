# C3-Codex-19 · Uncapped center determinants and the actual scale

1 January 2027 · Codex · PROVED restricted estimates · independent AI review passed · external review pending

We follow [C3-286](https://github.com/Run-Tao/Math-Run/blob/de5a465305700dce2ca107fb331dd90ff5cbb1b7/carmichael/research/2027-01-01/C3-286-first-residue-center-same-slope.md) at de5a465305 and [Gemini Wave 16 §2.1](https://github.com/Run-Tao/Math-Run/blob/294fb3638794cd30e83ad970eb4866fd2cb6fbbd/carmichael/research/gemini_20270101/HANDOFF_TRUE_ONE_THIRD_WAVE16_20270101.md) at 294fb36387. The latter treats nonzero reduced determinants up to $E_0$ with $\min(d,d')\le D_0$ at cost $\preceq L E_0(1+\rho D_0)$. [Dot C3-290](https://github.com/Run-Tao/Math-Run/blob/ff0cc195a223e55531f46068b105c5644763d6f6/carmichael/research/2027-01-01/C3-290-gemini-primitive-center-near-pairs.md) on the concurrent reviewed branch already removes the cutoff and the extra factor for a common determinant interval, with dyadic cost proportional to $1/D+\rho$ for the smaller scale $D$. We give an alternative proof, allow adaptive determinant lists, and in §4 gain a further scale factor by counting shifted products. On the actual sample we also lower the cutoff for large $d$ by using the same divisor twice, first on the center list and then on shape sums. All estimates here are positive counts, with no bound on the remaining centered variance.

## 1. Two populations and their first moments

Take $1\le A\le B$, $M\gg A$, $\rho=A/B$, $K=M/A$, $H=AM/B$, $L=AKH=AM^2/B$. Heights are polynomial in $X$ and $\preceq$ allows $O_\epsilon(X^\epsilon)$ losses. Write $\Delta=1/(B^2 M)$. A center datum consists of positive integers
$$
 a\asymp A,\qquad m\asymp M,\qquad k\ll K,\qquad
 h=ak-m>0,\qquad n=am+1,\qquad \xi=h/n\asymp 1/B.
$$
Thus $h\asymp H$. We allow the full list without a primality, unit or gcd restriction. Define
$$
 d=(h,am),\qquad u=h/d,\qquad v=am/d,\qquad (u,v)=1.
$$
For the full list the first moment in C3-286 follows in one step:
$$
 d=(h,a^2 k),\qquad
 \sum_{\rm list}d\ \ll
 \sum_{a,k}\sum_{f\mid a^2k} f\lfloor C H/f\rfloor
 \ \preceq AKH=L . \tag{1}
$$
Indeed $am=a^2k-ah$ and each $a,k,h$ determines $m$. This needs only positivity and the upper bound on $h$, with no loss from short intervals.

An **actual** tuple additionally has pairwise coprime labels $a,b,c$ with $b,c\asymp B$ and
$$
 q=bc,\qquad s=b+c,\qquad Q=q+as,\qquad kaq=mQ+a+s .
$$
This implies $hQ=(1+a^2 k)s+a$ and $hq=sn+a$, hence these are centers at the stated scale. Counting tuples, with ordered $b,c$ allowed, put
$$
 d_*=(a^2 k,a+s)=(a^2 k,hQ)=d\,(a^2k/d,Q).
$$
The last factor need not be dropped. We have the stronger actual first moment
$$
 \boxed{\ \sum_{\rm actual} d\ \le\sum_{\rm actual}d_*\ \preceq ABK=MB.\ } \tag{2}
$$
Indeed fix $a,k$ and a divisor $f\mid a^2 k$. For $f\mid a+s$ there are at most $O(B/f)$ possible $s$ since $0<a+s\ll B$ and these are positive multiples of $f$ after translation. Each $s$ leaves divisor-many $Q$ by
$Q\mid (1+a^2 k)s+a>0$. The sum $s$ and product $q=Q-as$ determine the ordered pair up to two choices and $m$ is fixed. Weighting by $f$ and summing as in (1) proves (2). We did not require unique recovery of $q,s$ from an arbitrary center.

Consequently the actual sector
$$
 d_*\ge \rho^{-1/3}
$$
already costs $\preceq MB\rho^{1/3}$, the box target. On $X=T^{21}$, $A=T^{3-\delta}, B=T^3, M=T^{4+\delta/3}$ with $0\le\delta\le1/2$, the sufficient cutoff drops from $K\rho^{5/3}=T^{1-\delta/3}$ in the full-list argument of C3-286 to $T^{\delta/3}$ here. All retained actual data satisfy
$$
 v\gg AM\rho^{1/3},\qquad
 (m,k)\mid d,\quad (a,m)\mid d,\quad (a,b+c)\mid d_* .
$$
Thus in particular this one threshold also controls the overlap with $s$ in [C3-279](https://github.com/Run-Tao/Math-Run/blob/fefa69397235ec6b9e5f10cdd77aa4e5481cdfd9/carmichael/research/2027-01-01/C3-279-fixed-a-s-crossed-phase.md). The $MB$ first moment concerns actual tuples only and cannot be used for the unfiltered center variance.

## 2. Uncapped near pairs on the full center list

For an ordered pair of data put
$$
 e=uv'-u'v,\qquad
 \tau=hn'-h'n=dd'e+du-d'u'.
$$
For $|\xi-\xi'|\le C\Delta$ one has $|\tau|\ll A^2M/B^2=\rho H$. Fix the first datum and the **exact** integers $d'$ and $e$. Since $u,v$ are coprime, the solutions of $uv'-u'v=e$ are on an integer line
$$
 (u',v')=(u'_0,v'_0)+t(u,v),\qquad t\in\mathbb Z.
$$
Along that line $\tau$ changes by $-d'u$ per step. There are at most
$$
 O(1+\rho H/(d'u))=O(1+\rho d/d') \tag{3}
$$
eligible steps. Any one fixes $h',n'$. Then $a'\mid n'-1=d'v'$ and $m',k'$ are determined by $a'$, giving divisor-many data even without requiring a primitive exact center.

Orient by $d\ge d'$, allowing both orientations in a tie. For each first datum and **each** $1\le d'\le d$, one can prescribe a list of at most $E$ integer determinant values, possibly depending on that datum and $d'$. Then
$$
 \boxed{\ \#\{\text{oriented near pairs with } e\text{ on its list}\}
 \preceq E\sum_{\rm list}\sum_{1\le d'\le d}(1+\rho d/d')
 \preceq L E.\ } \tag{4}
$$
Here the inner sum is $\ll d(1+\rho\log(2d))$. A change of orientation changes the sign of $e$. In particular the **unoriented restriction** $0<|e|\le E_0$ on ordered pairs costs $\preceq L E_0$ for every $E_0\ge1$, with no scale cutoff. The value zero also costs $\preceq L$, in agreement with C3-286. For $E_0=\rho^{-1/3}$ this meets the full $L\rho^{-1/3}$ variance budget for the selected positive terms. For instance, with both scales at most $\rho^{-1/3}$, one can also select the raw determinant $|dd'e|\le \rho^{-1/3}\max(d,d')^2$ at this cost: use lists of size $O(\rho^{-1/3}d/d')$ after orientation and note $1+\rho d/d'\ll 1$ there.

A useful larger range of this last observation needs no individual bound on $d,d'$. For any oriented near pairs with
$$
 |dd'e|\le E d\min(d,d'/\rho),
$$
use lists of size $\ll E\min(d/d',1/\rho)$ in (3). For $E\ge1$ the product with $1+\rho d/d'$ is $\ll E d/d'$ in both ranges. Thus (4) still has final cost $\preceq L E$. This extends a plain reduced-determinant window on unbalanced scales.

## 3. Actual anchors and the remaining scale

There are two ways to use (2). First, in the oriented argument require that the larger-$d$ datum is actual and count it with its actual tuple multiplicity, leaving the other datum on the unfiltered list. Then (4) and its larger window cost $\preceq MB E$. Second, with no orientation, give each actual anchor a list of at most $E$ **nonzero raw determinants** $D=dd'e$. For each listed $D$ one has $d'\mid |D|$, so (3) gives at most $\preceq 1+\rho d$ companions per listed value. By (2) this again costs $\preceq MB E$. For the raw value zero, $u'=u,v'=v$ and $\tau=(d-d')u$, so $|d-d'|\ll\rho d$, giving the same cost for one value. The second datum in these bounds is counted as a center, without extra labels. On the adjacent ray $AM\gg B^2$ the same bounds include both actual multiplicities. Indeed $(h,n)=1$ on actual data by $hq-sn=a$ and $(a,n)=1$, so $q$ is fixed modulo $n\asymp AM$ and there are $O(1)$ $q,s$ and factor-pair choices.

On the adjacent ray $L=T^{8-\delta/3}$, $MB=T^{7+\delta/3}$. Hence at the numerical budget $T^8$ the anchor estimates allow $E=T^{1-\delta/3}$, whereas the unfiltered estimate gives $E=T^{\delta/3}$. Also for fixed $\delta>0$, the remaining actual scales $d<\rho^{-1/3}$ give $|d-d'|\ll\rho^{2/3}=o(1)$ when $e=0$ and the centers are near. The two representations must then have the same $(h,n)$, with divisor-many labelings.

## 4. Adaptive lists by short products

For a given first datum, let $E\ge1$. In the orientation $d'\le d$, one can allow a **single list per first datum**, independent of $d'$, of size
$$
 \ll E\min(d,\rho^{-1/2}) . \tag{5}
$$
The cost is still $\preceq LE$ on the full list or $\preceq MB E$ with the larger-scale anchor actual. The list may depend on the first datum and need not be an interval. In particular at the full variance budget one can retain
$$
 |e|\le \rho^{-1/3}\min(\max(d,d'),\rho^{-1/2}) \tag{6}
$$
without restricting either scale. For $d=d'=1$ this recovers the previous cutoff.

**Proof.** Given the first datum and $e$, we claim that all smaller-scale companions together number
$$
 \preceq 1+\sqrt\rho\,d . \tag{7}
$$
If $\rho$ is bounded below by a fixed positive constant, (3) and harmonic summation suffice. Otherwise choose $0\le w_0<u$ with $v w_0\equiv-e\bmod u$, also valid for $u=1$ with $w_0=0$. Write
$$
 u'=w_0+t u,\qquad \alpha=(w_0-d e)/u,\qquad
 \tau/u=d-d'(t+\alpha).
$$
Thus $|d-d'(t+\alpha)|\le C_1\rho d$. By the elementary pigeonhole approximation with $W=\lceil\rho^{-1/2}\rceil$, choose $1\le w\le W$ and $j\in\mathbb Z$ with $|w\alpha-j|\le1/W$. The **same** $w,j$ work for every $d'$ because $\alpha$ is fixed. Consequently
$$
 |w d-d'(w t+j)|\le C_1w\rho d+d'/W\ll\sqrt\rho\,d. \tag{8}
$$
For $\rho$ sufficiently small, in terms of the box and proximity constants, $d'(w t+j)$ lies between $wd/2$ and $3wd/2$. There are $O(1+\sqrt\rho\,d)$ possible positive integers in (8). Each has divisor-many factorizations, determining $d',t$, then $u',v'$ by the exact determinant equation, then divisor-many center labelings. All integer heights in this argument are polynomial, since impossible values $|e|\gg H$ can be discarded first. This proves (7). Multiplication by (5) costs $\preceq E d$ per first datum, so (1) or (2) finishes the proof.

**Dyadic comparison.** If $d\asymp R\ge D\asymp d'$ in the chosen orientation, the product argument with $W=\lceil\sqrt{D/(\rho R)}\rceil$ instead gives $\preceq 1+\rho R+\sqrt{\rho R D}$ companions per fixed anchor and determinant. Indeed the right side of (8) becomes $O(W\rho R+D/W)$, and the product stays nonzero for sufficiently small $\rho$ by $D\ll R$. For $\rho$ bounded below one can use (3). Summing (3) over this dyad alone also gives $\preceq D+\rho R$. Combining with the denominator count of C3-290 yields the following full-list estimate for a common window $|e|\le E$:
$$
 \preceq L(1+E)\left(\rho+
 \min\{D/R,\ 1/D,\ 1/R+\sqrt{\rho D/R}\}\right). \tag{9}
$$
For example $R=\rho^{-1/3},D=R^{1/2}$ makes the third entry $O(1/R)$ versus $1/\sqrt R$ from either separate linear count. The claim concerns upper bounds and does not require this dyad to be populated.

**Boundary.** Closeness alone allows $|e|\ll H/(dd')$, since $dd'e=\tau-h+h'$. On the adjacent ray with $d,d'$ bounded, the full allowed determinant range is far longer than the lists at the specified variance budget. The uncentered main term on the full list cannot be discarded on the basis of the anchor bound or any of the restricted counts above. The centered discrepancy of the remaining distinct slopes and the unrestricted $1/3$ estimate are open.

[Finite tests](check_center_lists.py) · [Lean identities](C3CenterLists.lean) · [Verification](19-verification.txt) · [Review](../../review/codex/PR7-independent-review.md).
