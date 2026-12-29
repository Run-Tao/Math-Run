# C14. Polynomial roughness gives a genuine signed Dickman bias in the mean

**Status:** unconditional consequence of the prime number theorem and an upper-bound sieve; no priority claim for the classical rough-number/delay identities. This supplies a calibration of fixed-target parity proposals, *not* an all-target estimate. All sums here use actual primes and usual Möbius μ. In contrast B48 concerns subpower cutoffs with u→∞.

Put L=log X, fix u>1, and take an even integer X<N≤2X. Define
\[
 V_N(u)=\sum_{\substack{N/3\le p\le 2N/3\\p\text{ prime}}}
       (\log p)\,\mu(N-p)\,1_{P^-(N-p)>N^{1/u}}.
\]
Define \(U_N\) by replacing μ by μ². Endpoints of integer intervals have no effect on the results. Let ρ denote the Dickman function, ρ=1 on [0,1], \(v\rho'(v)=-\rho(v-1)\) for v>1 away from the breakpoints. Then
\[
 \sum_{X<N\le2X,\;2\mid N} V_N
   =-\{\rho(u-1)+o_u(1)\}\frac{X^2}{2L},
\quad
 \sum_{X<N\le2X,\;2\mid N} U_N
   =\{H(u)+o_u(1)\}\frac{X^2}{2L}.
\]
Here \(H(u)=\sum_k f_k(u)>0\) as defined below (equivalently u times Buchstab's function). In particular ≥c_u X even targets satisfy \(V_N\le-c'_u X/L\) for all sufficiently large X. Constants need not be uniform as u increases.

### 1. Classical simplex measure for macroscopic rough squarefree integers
For k=1 set \(f_1(u)=1\) if u>1 and zero if u<1. For k≥2 put
\[
 f_k(u)=\frac1{k!}\int_{\substack{\sum_{i=1}^k\alpha_i=1\\\alpha_i>1/u}}\frac{d\alpha_1\cdots d\alpha_{k-1}}{\alpha_1\cdots\alpha_k}.
\]
Thus \(f_k=0\) for k≥u apart from the irrelevant k=1 endpoint. Using Lebesgue coordinate measure, not Euclidean surface area, is essential.

For \([a,b]\subset[c,C]\subset(0,\infty)\) and y=hX^(1/u) for any fixed h>0, the number of \(aX<m\le bX\) squarefree with all k prime factors >y equals
\[
     ((b-a)f_k(u)+o(1))X/L.
\]
To see this, order and ultimately divide by k!. Repetition contributes \(O_k(X\sum_{r>y}r^{-2})=o(X/L)\): there are O_u(1) factors in this range. For k≥2 sum over ordered first k−1 primes with exponents α_i=log r_i/L, product d. On \(\sum_{i<k}\alpha_i<1-1/u-\eta\) the last prime lies in \((aX/d,bX/d]\), above y; uniform PNT gives \((b-a+o(1))X/[d L(1-\sum_{i<k}\alpha_i)]\). The reciprocal-prime measures on compact positive exponent intervals converge weakly to dα/α by partial summation. The remaining strip of width \(O(\eta+1/L)\) at the last-prime boundary costs \(O_{u,k}(\eta)X/L+o(X/L)\) by the ordinary prime upper bound at \(CX/d\gg X^{1/u-O(\eta)}\) and the same weak convergence; beyond the strip no last prime is possible. The h scaling merely moves the other faces by \(O(1/L)\). The cases k=1 and k=u (integer u≥2, zero-volume face) follow directly or by the same squeezing. Let \(\eta\downarrow0\). Uniformity in endpoints with absolute o(X/L) follows by bracketing a finite grid of endpoints then refining the grid. Only finitely many k can contribute (k≤u+O_u(1/L)).

### 2. Why the signed sum is not zero
Away from breakpoints and for k≥2, moving the k identical boundary faces \(\alpha_i=1/u\) gives
\[
 f'_k(u)=f_{k-1}(u-1)/(u-1).
\]
Indeed the speed of each face is \(1/u^2\), its reciprocal coordinate weight is u, and rescaling the remaining k−1 coordinates of total \(1-1/u\) gives a net Jacobian/density factor \(1/(1-1/u)\). Symmetry and the k! give \(1/(k-1)!\). For k=2 this reads \(f_2=\log(u-1)\) for u>2; it verifies the same formula including the point-mass interpretation for k−1=1. The integrals are continuous at all onset points k≥2, as the new face has vanishing total integral. Therefore \(G=\sum_k(-1)^k f_k\) equals −1 for 1<u≤2, and \(G'(u)=-G(u-1)/(u-1)\) for u>2 on each smooth interval. Uniqueness by successive unit intervals gives \(G(u)=-\rho(u-1)\). The plus-sign recursion yields \(H(u)=u\omega(u)\), if desired. To see ρ>0, integrate the delay equation to obtain \(v\rho(v)=\int_{v-1}^v\rho(t)\,dt\) for v≥1 (differentiate and check v=1). A first zero is impossible.

### 3. Transfer to a mean over actual even targets
In the central sector both p and m=N−p lie in \([X/3,4X/3]\). Freeze the moving cutoff at \(X^{1/u}\). For any p the absolute discrepancy is ≤ the difference of the two unsigned squarefree rough counts throughout this fixed macroscopic interval with cutoffs \(X^{1/u}\) and \((2X)^{1/u}\). By §1 this is o(X/L), since the leading unsigned counts agree term by term. Summing \(\log p\) costs O(X). (A naive unrestricted union bound on transition primes would not prove the required little-oh.)

For fixed p in the remaining sum, m lies in \((X-p,2X-p]\cap[p/2,2p]\). Its length is \(h_X(p)\); a zero-length endpoint costs O(1) per p. The rough condition forces m odd once X is large, so m+p is already even. **There is no extra factor 1/2.** The uniform statement in §1 and PNT give
\[
 \sum_{p}(\log p) h_X(p)=(1+o(1))\int h_X(t)\,dt
 =(1+o(1))\int_X^{2X}(N/3)\,dN
 =(1+o(1))X^2/2.
\]
The first equality follows by partial summation (the piecewise linear length has height O(X) and total variation O(X)). Combining with §2 proves the two displayed means. Adding the condition (m,N)=1 changes the averages negligibly: a central p prime with p|N forces N=2p or 3p, contributing at most O(X) in total.

### 4. Positive fraction, not only a signed mean
Write \(\kappa(n)=n/\varphi(n)\). Select fixed \(0<\eta<\min(1/u,1/100)\). Every survivor has no prime ≤\(X^\eta\) dividing either p or N−p for large X. The elementary two-linear-form upper-bound Selberg sieve on a length O(X) interval of integers gives
\[
 U_N\ll_u \kappa(N)X/L.
\]
For clarity: at ℓ∤N there are two forbidden residues and at ℓ|N one; choosing even N avoids the local obstruction at 2. The prime product is \(\ll\kappa(N)/(\log X)^2\), since \(\prod_{\ell\mid N,\ell>2}(\ell-1)/(\ell-2)\asymp\kappa(N)\); then multiply by \(\max\log p\ll L\). Standard fundamental-lemma upper sieve at a sufficiently small fixed prime power cut X^η' (reduce η further if needed) uses only interval discrepancies \(O(2^{\omega(d)})\) at a level \(X^c\) with c<1. Since \(\sum_{X<n\le2X}\kappa(n)^2\ll X\) (expand \(\prod_{p\mid n}[1+((1-1/p)^{-2}-1)]\) and bound counts of multiples up to 2X by 2X/d), one has \(\sum_N V_N^2\ll_u X^3/L^2\). The absolute negative contribution is \(\gg_u X^2/L\). Delete values with \(-V_N<c'_u X/L\) taking c' sufficiently small, then Cauchy–Schwarz gives the asserted positive fraction.

### 5. What this rules out, and what it doesn't
At u=3 there can be at most two prime factors >N^(1/3) because m<N. In units of \(X^2/(2L)\), the true mean signed mass is \(-[1-\log 2]\), not 0; the unsigned mass is \(1+\log 2\). At **each** such target \(V_N(3)<0\) would imply an actual prime complement, because μ(m)<0 then means m itself is prime. We have proved the sign for a positive fraction, **not every N**. For larger u other odd ranks can appear. A uniform fixed-polynomial analogue of the B48 subpower half/half leading law cannot hold: \(\sum U_N\asymp_u X^2/L\) and the signed/unsigned ratio of the two sums tends to \(-\rho(u-1)/H(u)\ne0\). B48 itself takes u→∞ and is not contradicted. All numerical checks alongside this note concern finite sums only.
