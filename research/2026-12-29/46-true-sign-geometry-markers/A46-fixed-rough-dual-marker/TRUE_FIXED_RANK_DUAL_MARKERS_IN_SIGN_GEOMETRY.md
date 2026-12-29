# A46. Actual fixed-size dual-marker boxes in the favorable signed-cofactor geometry

**Status.** Adapt the actual F16/F17 lower-sieve/log-budget theorem to two explicit polynomial boxes where A45's exact signed-cofactor selector has **no negative contribution from any surviving object**: the remaining cofactor contributes its log if prime and zero if composite. A fixed-proportion rank-tail subtraction yields genuine counts at every sufficiently large even target and finite rank bounds. This is stronger sign geometry than F16's original \(a=.190,b=.192,D=.530\) box, but does not establish that even one surviving object has the last cofactor prime. Also prove the reverse high-rank theorem for F16's small-\(\gamma\) general-window regime, quantifying why its positive count cannot automatically become a favorable signed budget.

## 1. Two explicit actual theorems

Let \(L=\log N,\ S=\mathfrak S(N),\ \gamma=1/60\). For **every sufficiently large even \(N\)** there are each of the following families of distinct genuine first primes \(n\), with \(P=N-n\) squarefree, a unit modulo \(N\), and each of its prime factors \(>N^\gamma\):
\[
\begin{array}{c|c|c|c}
\text{marker }r\in (N^a,N^b]& D\text{ with }N^D<rq\le N^{59/60}
 &\text{rank }\omega(P)&\text{distinct count lower}\\
\hline
(a,b)=(.025,.026)&.527&3,\ldots,6&NS/(3000L^2)\\
(a,b)=(.048,.049)&.550&3,\ldots,7&NS/(1000L^2).
\end{array}\tag{46.1}
\]
Here \(q\) is another genuine prime factor and \(k=P/(rq)>1\). The families may overlap; we do not add their counts. Both boxes satisfy the strict \(D>1/2+b\). Thus \(q>N^{D-b}>\sqrt P\), and with \(g=\tfrac12\log P-\log r\), \(\log k<g\), as in A45:
\[
       \boxed{\quad \mu(P/r) F_g(P/r)=
             (\log k)1_{k\ {\rm prime}}\ge0 .\quad}\tag{46.2}
\]
This is a deterministic identity on the counted true samples, not a probabilistic expectation; \(F_g(h)=F_g(k)\) since \(q>e^g\), and \(F_g(k)\) collapses to \(\Lambda(k)\) by affine cancellation on all divisors of \(k\). The \(k=1\) exception with signed \(-g\) is excluded by (46.1). All higher ranks in these two positive-count families are sign-silent, rather than contributing a negative term. The second marker box lies inside A45's broad F12-discriminating interval, but its large \(q>\sqrt P\) excludes F12's altered balanced triples. This is actual positive-count control of the favorable geometry, not a strict positive lower of (46.2).

## 2. Reallocate the genuine BV bounds, with the signs and normalizations explicit

We use exactly F16 §§1–2, F17 §2's strip reallocation. Their underlying dimension-one lower sieve is applied to the true prime \(n\) with one polynomial marker \(r\); upper sieve in the middle strip applies to true \(n\) with two marker primes \(r,q\), and the allowed sieve level depends on the \(q\)-strip. Ordinary BV is used only below \(N^{.499}\). No extension of the level, signed parity distribution, or use of the recent D14 moving-shift extension is required for these results.

Write \(H_r=\log(b/a)\), \(X_0=NS H_r/(\gamma L)\), \(c=e^{-\gamma_E}\), and mark each \(r|P\) with its actual multiplicity. Remove nonunit, squareful rough \(P\), and \(P<N/L^4\), as F16. Since the lower sieve at parameter \(s=4\) for this single marker gives \(c f(4)=\log3/2>.549\), the total genuine first-log-weighted mass with an additional distinct \(q|P\), with extra weight \(\log q/L\), is at least \(((1-b)\cdot .549-o(1)) X_0\). This follows exactly from conservation \(\sum_{q|P}\log q=\log P\) on squarefree \(P\), with the marker excluded; there is no added multiplicity from a guessed product distribution.

Set
\[
    \lambda=.5-b-.001,\qquad V_{\rm top}=D-a.
\]
We must subtract the entire middle region \(v=\log_N q\in[\gamma,V_{\rm top}]\) with \(rq\le N^D\). For its part at small \(v\), use the upper sieve at ratio 4 on \([\gamma,\lambda-4\gamma]\); its cost in units of \(X_0\) is at most \(.575\) times the length (clipped to the middle interval). For each \(s=K/4,\ K=4,\ldots,15\), use sieve ratio \(s\) on the fixed interval
\[
 [\lambda-(s+1/4)\gamma,\ \lambda-s\gamma]\cap[\gamma,V_{\rm top}].
\]
The combined modulus bound is \(N^{b+v+s\gamma}\le N^{.499}\); all marker primes exceed \(\gamma\), so the prime factors of the marker tuple can be recovered from the sieve divisor, with at most two possible ordered assignments for any modulus as in F16. There are only finitely many strips, so the true BV errors sum to \(o(X_0)\). The cost is the strip length times
\[
 U(s)=
  \begin{cases}2/s,&1\le s\le3,\\
          \min(2/3,\ 2.3/s),&3<s<4 .
       \end{cases}
\]
This uses the genuine linear sieve formulas and F16's exact \(I<.15\) bound, and at \(s>3\) the option of the valid ratio-3 upper sieve. Finally on \(q>\lambda-\gamma\) with \(rq\le N^D\) use F16's **actual positive angular upper cap**, whose positive residual density times \(\gamma\) is at most \(.571\) here. Indeed the residual \(z=1-x-v\ge1-D\), with \(z/\gamma\ge28.38\) in row one, or \(27\) in row two. F16's bound \(\omega(u)\le c+2/\lfloor u\rfloor!\) with \(c<.57\) gives \(.571\) in both cases. The cost is at most \(4(.571)(V_{\rm top}-\lambda+\gamma)_+\). (Using floor \(27\), not \(28\), in row two changes none of this numerical bound.) All these are upper subtractions on actual positive marked weight.

Independently subtract every semiprime \(P=rq\) at cost \(4\gamma X_0+o(X_0)\) by F16's separate empty-cofactor atom estimate. For any nonempty cofactor all factors are \(>N^\gamma\), hence automatically \(rq<N^{1-\gamma}\); no additional upper-end subtraction is required. After the middle strip and empty-atom subtractions the two rational raw margins are respectively
\[
    \boxed{\quad M_1>.08929765,\qquad M_2>.03736365\quad}\tag{46.3}
\]
in units \(X_0\). They are computed exactly from the above finitely many strip endpoints and rational upper coefficients, not asserted numerical approximate signs.

## 3. Independent positive rank-tail certificate

For residual cofactor rank \(j=\omega(k)\ge1\), write
\[
 J_j(T)=\frac1{j!}\int_{u_i\ge1,\ \sum_i u_i\le T}
                   \prod_i \frac{du_i}{u_i}.
\]
By F17 (1), the genuine positive weighted log budget of all tuples with \(rq>N^D\) and \(j\ge J\) is at most \(4\gamma X_0\sum_{j\ge J}J_j((1-D)/\gamma)+o(X_0)\). This bound is valid for arbitrary such selected tuples, not an equality or a claim of independence. To obtain a completely independent rational upper bound, split each scaled residual factor \(u_i\ge1\) into bins \([m/M,(m+1)/M)\) with \(M=20\), integer \(m\ge M\). If \(\sum u_i\le T\) then \(\sum m_i\le\lfloor M T\rfloor\); each bin has measure \(\log(1+1/m)\le1/m\). With \(Q=10^8\), choose integer coefficients \(w_m=\lceil Q/m\rceil\). The polynomial with coefficients \(w_m/Q\) majorizes all bin measures. Thus
\[
 J_j(T)\le \frac1{j!}\sum_{\sum m_i\le\lfloor MT\rfloor}
                \prod_i (w_{m_i}/Q).
\]
For exact coefficient upper convolutions, set \(A_{0,0}=Q\), all other \(A_{0,s}=0\); then define
\[
 A_{j,s}=\left\lceil
       \frac{\sum_{m\ge M} w_m A_{j-1,s-m}}{Qj}\right\rceil
\]
with support \(s\le\lfloor MT\rfloor,\ s\ge jM\). Since every coefficient and divisor is nonnegative, \(A_{j,s}/Q\) is an **upper** enclosure of the exact coefficient of the \(j\)-th polynomial power divided by \(j!\). This proves \(\sum_s A_{j,s}/Q\ge J_j(T)\). There is no accumulated downward rounding, negative coefficient trick, or float-assisted sign.

The exact integer checker obtains
\[
\begin{array}{c|c|c|c}
T & J & \sum_{j\ge J}J_j(T)\text{ upper}\\
\hline
28.38 &5 &1.21805059\\
27 &6 &.27247877 .
\end{array}
\]
Thus in row one of (46.1) the remaining coefficient after deleting \(j\ge5\) is at least \(.08929765-(4/60)(1.21805059)>.008\); in row two after deleting \(j\ge6\), \(.03736365-(4/60)(.27247877)>.019\). This leaves residual \(j=1,\ldots,4\) or \(j=1,\ldots,5\), i.e. the stated total ranks \(3,\ldots,6\) or \(3,\ldots,7\). The nonempty-cofactor condition still holds.

For deduplication each \(n\) permits at most 40 or 20 choices of its \(r\)-marker (since all products are at most \(N\)); for each marker the sum of eligible \(q\) log weights is at most 1. External log prime weight is at most \(L\). In row one \(H_r=\log(26/25)\ge1/26\); in row two \(H_r=\log(49/48)\ge1/49\). Divide the strict raw margins times \(X_0\) by \(40L\) or \(20L\); the coefficients \(.008\cdot60/(40\cdot26)>1/3000\), \(.019\cdot60/(20\cdot49)>1/1000\) justify the stated safe distinct counts after all \(o(1)\) terms. This is every sufficiently large \(N\), not an almost-all sample.

## 4. Reverse rank theorem for a fixed wide window and sufficiently small roughness exponent

The general wide-window F16 theorem can also be sharpened in the *opposite* direction. It is important not to try to subtract all higher residual ranks using that theorem's \(\gamma\downarrow0\) limiting budget.

For example fix \(a=.05,\ b=.051,\ D=.56,\ U=.98\), so \(D>1/2+b\), \(U-D=.42>3/8\). Take \(\delta=.005,\ \lambda=.5-b-\delta\). Choose a fixed large linear-sieve ratio \(s\) making \(f(s),F(s)\) sufficiently close to 1, then \(\gamma>0\) arbitrarily small with \(s\gamma<\delta\) and \(\gamma<a\). In F16 §4 normalize by \(c X_0\). After the small-\(q\) subtraction, the actual positive lower log budget is at least \(1/2+\delta\) minus a chosen arbitrarily small constant error, plus \(o_N(1)\). The middle cost has limit at most \(4(D-1/2+(b-a)+\delta)\) as \(\gamma\downarrow0\): on its compact residual positive range the F16 Buchstab density tends uniformly to \(c/\gamma\). The high-product tail above \(U\), including its semiprime atom, costs at most \(4(1-U)+o_\gamma(1)\), by F16's exact integrated Buchstab formula. These error terms are uniform for all sufficiently small **fixed** \(\gamma\), then as \(N\to\infty\). The strict limiting balance is
\[
 4(U-D)-3/2-4(b-a)-3\delta
  =.161>0 .
\]
Choose the sieve approximation error sufficiently small and then any sufficiently small fixed \(\gamma\); this gives a real surviving lower coefficient \(c_*>0\) in units \(X_0\), uniformly over these fixed \(\gamma\)'s for sufficiently large \(N\) (eventual thresholds may depend on \(\gamma\)). This is F16's parameter argument with its strict margin, not just an unspecified existence statement for one \(\gamma\).

For every fixed \(K\), the actual angular cap on all residual ranks \(1\le j\le K\) in the window is at most
\[
 4\gamma X_0\sum_{j=1}^K J_j((1-D)/\gamma)+o(X_0)
 \le 4\gamma X_0\sum_{j=1}^K
      \frac{\log^j(1/\gamma)}{j!}+o(X_0).
 \tag{46.4}
\]
The bound follows simply by dropping the sum constraint in \(J_j(T)\) but retaining \(1\le u_i\le T<1/\gamma\). It uses a true positive compact polynomial-angle upper sieve for each fixed \(\gamma>0,j\) as in F16, not a claim uniform in a growing \(K(N)\). For each **fixed** \(K\), choose \(\gamma\) smaller still so \(4\gamma\sum_{j\le K}\log^j(1/\gamma)/j!<c_*/2\). Then subtract all these **low** ranks from the genuine F16 lower. Thus for every fixed \(K\) there is a fixed \(\gamma>0\) and a constant \(c_K>0\) such that every sufficiently large even \(N\) has at least \(c_K NS/L^2\) distinct true first primes \(n\), squarefree unit \(P\), every prime factor \(>N^\gamma\), and markers \(r,q\) in the fixed box/product window above with
\[
                rq\in(N^D,N^U),\qquad \omega(k)>K,\quad k=P/(rq).
\]
Deduplication is exactly as in §3 with marker count at most \(1/a\). This is a true dust-free high-order positive count (the fixed polynomial roughness may depend on \(K\)); it is not a statement that \(K\) grows unboundedly for one fixed \(\gamma\). In this region \(q>\sqrt P\), \(\log k<g\), so for \(K\ge1\) these forced higher-order objects are **exactly zero** in the signed critical cofactor ramp, by (46.2). The limiting \(\gamma\downarrow0\) F16 strategy can itself force high-order dominance. To reach prime cofactors one must use a well-controlled fixed-\(\gamma\) criterion, not infer a favorable signed mass from its positive log-budget in the small-\(\gamma\) limit.

## 5. Precise remaining target and structural limitation

For the fixed-\(\gamma\) boxes, a pointwise actual count lower on the \(j=1\) residual layer would yield a favorable signed contribution of at least \(\gamma L\) per marker tuple (times the true first-prime log). To obtain it by this exact log-budget subtraction, one must bound the actual total \(j\ge2\) weighted residual cost strictly below the raw margin in (46.3) (plus any rigorously improved middle and atom budgets). The present rank cut bounds only \(j\ge5\) or \(j\ge6\). Simply replacing \(J\) by 2 in the positive density upper cap does not close (the low residual composite ranks are not controlled with that precision). The exact identity (46.2) means they supply zero favorable signed weight irrespective of how many are counted, so no positive signed lower was inferred from the counts. The D15 improved upper cap, if available with the correct conditions, can be inserted only where its scope applies; we did not assume it.

There is also a direct reason why one cannot simply replace the moving-shift Rosser groupings in D14a by two arbitrary F12-separating polynomial prime moduli. Suppose their log exponents \(p\le q\) satisfy \(h=p+q>.524\), and choose a Type II source exponent \(v\) just below \(p\), when it lies in the Prop. 5.2 range. Neither prime fits its required first group (capacity essentially \(N^v\)); if assigning \(Q_2\) the smaller prime and \(Q_3\) the larger, the first exponent condition \(2v+p+2q<1\) tends to \(p+2h>1\), impossible. In the opposite assignment the second condition is \(t+v+5q+2p<2\), tending to \(t+5h-2p\ge t+4h>2\) for \(t=7/32\). Both in group 2 or both in group 3 violate respectively the second or the first condition even more directly. Thus that particular all-source-length packing argument is not an estimate for a generic two-prime polynomial marker above .524. A different source grouping, appropriate Type III input, or additional arithmetic structure would be needed; this does not establish impossibility of a future dispersion estimate.

The actual broad-marker signed constraint of A44/A45 remains unresolved at exceptional individual \(N\). The present theorem supplies nonnegative-sign geometry with real finite rank counts in new genuine boxes and signed-silent high-order forcing in the wider limiting theorem; it does not certify any positive count of residual primes or disprove F12's absent low-layer parity cancellation.

## Finite exact certificates

The companion finite checker uses rational arithmetic for every strip length, upper coefficient, margin and the independent upward-rounded residual convolution. It also checks the exact sign geometry thresholds and distinct-count constants. The verified finite margins do not certify the underlying ordinary BV or true linear sieve theorems themselves.

Actual V8 execution: `PASS exact A46 checks: 14845`. Row one raw margin `5304281/59400000`, tail `121805059/100000000`, remainder `1202001659/148500000000`. Row two raw margin `11097007/297000000`, tail `27247877/100000000`, remainder `2850963677/148500000000`.
