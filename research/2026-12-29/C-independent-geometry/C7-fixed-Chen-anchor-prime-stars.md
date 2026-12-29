# C7. True prime neighborhoods rooted at a Chen representation of each prescribed even integer

Fix distinct integers \(b_1,\ldots,b_s\) for which the offset blocks \((b_i,b_i+1]\) are disjoint and bounded away from zero. All constants below may depend on this fixed list. Set \(L=\log N,\ \kappa(n)=n/\varphi(n)\). Let \(H\) be an integer divisible by four, \(H\le N^{1/2}\). The following holds for every sufficiently large even \(N\), without averaging in \(N\):

* **Unconditional:** \(H\ge N^{2/15+\varepsilon}\) for any fixed \(\varepsilon>0\).
* **Under RH for the Riemann zeta function alone:** \(H\ge C_s L^3/\kappa(N)\), with a sufficiently large constant (depending on the fixed blocks).

There is \(\delta_s>0\) such that at least \(\delta_s H^s\) choices of the **fixed** integer vector \(d_i\in(b_iH,(b_i+1)H]\) each admit at least
\[
                    c_s\,\kappa(N) N/L^{s+2}
\]
distinct representations with **one common prime** \(p\), in the sense that each such representation satisfies all of
\[
  N=p+m,\quad
  m\text{ squarefree},\quad 1\le\Omega(m)\le2,\quad P^-(m)\ge N^{1/8},
  \qquad m+d_1,\ldots,m+d_s\text{ all prime}.
\]
Both \(p,m\ge N/L^4\), and \((m,N)=1\). All occurring leaves are positive and differ from the root. The common prime \(p\) can vary between representations. For example choose one left and one right block: \((-3H,-2H],(H,2H]\). Thus the same exact-center rough almost-prime simultaneously has a genuine prime on either side, at common displacements across many representations. \(m\) itself is **not** asserted prime. The positivity constant necessarily absorbs parity and other local obstructions.

### 1. Audit of the rough Chen input

Use [Bordignon, Johnston, Starichkova, *An explicit version of Chen's theorem and the linear sieve*](https://arxiv.org/pdf/2207.09452), Theorem 3 **and its proof**, especially definitions (105)–(109), Lemma 37, and §§6–9. The roughness we need is not being read off the abstract or the bare statement of Theorem 3. Write \(z=N^{1/8}, y=N^{1/3}\) and \(P(t)=\prod_{\ell<t,\ell\nmid N}\ell\). Define
\(\mathcal A=\{N-p:p\le N,\ p\text{ prime},\ p\nmid N\}\),
\(\mathcal A_q=\{a\in\mathcal A:q\mid a\}\) and \(S(E,D)=\#\{n\in E:(n,D)=1\}\);
\(\mathcal B\) consists of \(N-rvw>0\) with primes \(z\le r<y\le v\le w,\ (rvw,N)=1\). Their proof lower-bounds the following **actual sieve expression**, not merely the unrestricted representation count:
\[
 T=S(\mathcal A,P(z))-\tfrac12\sum_{z\le q<y,\;q\nmid N}^{q\ {\rm prime}}S(\mathcal A_q,P(z))-\tfrac12 S(\mathcal B,P(y))
 \gg U_N N/L^2.
\]
Indeed §9 gets the lower bound in Theorem 3 by inserting bounds on these three terms on the right side of Lemma 37, which additionally subtracts \(2N^{7/8}+N^{1/3}\). Here \(U_N\asymp \kappa(N)\): the odd-prime factor for \(\ell\mid N\) is \((\ell-1)/(\ell-2)\); dividing by \(\ell/(\ell-1)\) leaves \(1+1/(\ell(\ell-2))\), with bounded product.

Every \(m\) in the first term is coprime to \(N\), hence has no prime factor below \(z\). Discard \(m=1\) and all nonsquarefree such \(m\), at a total **positive** cost \(\le1+N\sum_{j\ge z}j^{-2}=O(N^{7/8})\). The local weight in the first two terms is \(1-\tfrac12\#\{q\mid m:z\le q<y\}\). For a squarefree \(m<N\) with at least three factors and at least two in this middle range the weight is nonpositive. With fewer than two in the range, three factors \(\ge y\) are impossible as \(y^3=N\), so \(m=rvw\) with exactly one middle prime \(r\) and two larger primes; its weight is \(1/2\). Unless \(p=N-m<y\) (at most \(y\) exceptional values), \(p\) belongs to \(S(\mathcal B,P(y))\); different \(m\)'s give different \(p\)'s, so the last subtractive term cancels the weight. Surviving desirable \(m\)'s each have weight at most 1. This proves there are \(\gg\kappa(N)N/L^2\) distinct squarefree \(z\)-rough prime-or-semiprime \(m\)'s with \(N-m\) prime. Delete the two ends of length \(N/L^4\) at total cost \(O(N/L^4+1)\); the bound persists. Call the resulting set \(\mathcal C_N\).

### 2. True primes in short windows at these same witnesses

In the unconditional range apply [Guth and Maynard, *New large value estimates for Dirichlet polynomials*, Corollary 1.4](https://arxiv.org/pdf/2405.20552), which concerns **integer** starting points and \(\pi(t+H)-\pi(t)\), with stretched-exponentially small exceptional set. On dyadic blocks covering the translated ranges \(m+b_iH\in[N/(2L^4),2N]\), the hypotheses \(Y^{2/15+\varepsilon/2}\le H\le Y^{.99}\) hold for large \(N\), and \(\log Y\sim L\). Summing \(O_{A,\varepsilon}(Y/L^A)\) over those blocks leaves \(O_{A,s,\varepsilon}(N/L^A)\) bad integer witnesses. Thus for at least half of \(\mathcal C_N\) all \(s\) windows have \(\gg H/L\) primes. No distribution conjecture about Chen witnesses is used.

For the shorter conditional range write \(\theta(t,h)=\sum_{t<q\le t+h,\ q\ {\rm prime}}\log q\), and use the classical zeta-RH Selberg integral
\[
 \int |\theta(t,h)-h|^2\,dt\ll Nh L^2
\]
over either macroscopic union of dyadic blocks in \([N/(3L^4),3N]\), for \(h=H/4,3H/4\). One proof filtering genuine prime powers is [C1, §2](./C1-prime-bicliques-GRH.md) with modulus 1; sum the dyadic lengths (not the number of intervals) to obtain the stated uniform bound. For one fixed \(B=b_iH\), call a true prime \(p\) in the trimmed range bad if \(\theta(N-p+B,H)<H/2\). Put \(h=H/4\) and let \(E\) be the union of the real intervals \([p-h,p)\) of all such bad primes. For \(t\) in each interval,
\[
 (N-t+B,N-t+B+3H/4]\subset(N-p+B,N-p+B+H],
\]
so the smaller window is deficient by at least \(H/4\) and \(|E|\ll NL^2/H\). Also
\[
 h\sum_{p\ {\rm bad}}\log p\ \le\ \int_E\theta(t,h)\,dt
 \ \le\ h|E|+\sqrt{|E|\,O(NhL^2)}.
\]
This simultaneously uses the density and mean-square error of primes on the anchor side. Since \(\log p\sim L\), the bad **prime** count is \(O(NL/H)\). A union bound over the \(s\) shifts makes the number lost smaller than half of \(\#\mathcal C_N\) once \(H\ge C_sL^3/\kappa(N)\). Their surviving true leaf counts are each at least \(cH/L\). This last log is essential: bounding all bad integers instead would cost an additional log.

### 3. Common displacements via double counting and an upper sieve

Let \(K_{\bf d}\) count the indicated roots \(m\). The preceding argument and multiplication of the independent **choices of offsets for a fixed \(m\)** give
\(\mathbb E_{\bf d}K_{\bf d}\gg_s\kappa(N)N/L^{s+2}=:M\),
where the implicit multiplicative constant is not part of the definition of the scale. Independence of prime events is neither asserted nor required.

For each fixed vector set \(k=s+2\), and on \(1\le m\le N\) sieve all \(k\) forms \(m,N-m,m+d_i\) at \(\ell\le N^{u_s}\), \(u_s>0\) small, \(u_s<1/8\). Every counted root survives because all leaves/anchors are \(\gg N/L^4\) and the almost-prime root is \(N^{1/8}\)-rough. Roots mod \(\ell\) are the reductions of the distinct integers \(0,N,-d_1,\ldots,-d_s\). Write \(\nu_\ell\) for the number of distinct residues. If \(\nu_\ell=\ell\) the count vanishes. Otherwise the fixed-dimensional elementary Selberg upper-bound sieve yields
\[
 K_{\bf d}\ll_s N L^{-k}\,
 \kappa(N)\prod_i\kappa(|d_i|)\kappa(|N+d_i|)
 \prod_{i<j}\kappa(|d_i-d_j|).
\]
Details: with sieve level \(R=N^{1/10}\), the CRT counting error for a squarefree modulus \(r\) is \(O_s(k^{\omega(r)})\); the Selberg upper bound is \(O_s(N/G(R)+R^{2+o(1)})\). In the proof of [C1, one-dimensional sieve appendix](./C1-prime-bicliques-GRH.md), replace its bound 2 by \(k\). The auxiliary random divisor has \(\mathbb E\log r\le k\sum_{\ell\le N^{u_s}}\log(\ell)/\ell\le\tfrac12\log R\) after fixing \(u_s\) small, so \(1/G(R)\le2\prod_{\ell\le N^{u_s}}(1-\nu_\ell/\ell)\). For large \(\ell\), the logarithm of the normalized local factor is \((k-\nu_\ell)/\ell+O_s(\ell^{-2})\); this deficit is at most the number of colliding **pairs**, each captured by \(\kappa\) of its difference. Finitely many small primes cost only \(O_s(1)\). Mertens' product gives \(L^{-k}\). Power-saving remainder is harmless.

Each \(\kappa\) factor other than \(\kappa(N)\) has uniformly bounded moments of every fixed order on the offset box. To see this, freeze all but one free coordinate on which its argument depends with coefficient \(\pm1\). It ranges over a translated length-\(H\) integer interval away from zero, of magnitude \(O_s(N)\). For primes \(>H\), the log product is \(O_s(L/H)\); for primes \(\le H\) expand \(\kappa(\cdot)^b\) over squarefree divisors with weights \(w_\ell=(1-1/\ell)^{-b}-1\). The average is bounded by
\[
 \prod_{\ell\le H}(1+w_\ell/\ell)+H^{-1}\prod_{\ell\le H}(1+w_\ell)
 \ll_b 1+(\log H)^b/H.
\]
Hölder over finitely many factors requires no independent difference variables. Therefore \(\mathbb E K_{\bf d}^2\ll_s M^2\), which with the lower first moment yields the asserted positive fraction, by Cauchy–Schwarz/Paley–Zygmund. This also explains why a polynomial roughness cutoff on the *anchored* almost prime, rather than merely a generic \(P_2\) count, was worth verifying.

### 4. Boundary: the remaining sign is explicit

At each fixed rich vector let \(S_{\bf d}=\sum_{m\ {\rm counted}}\lambda(m)\); here \(\lambda=-1\) on primes and \(+1\) on the squarefree semiprimes. Then
\[
               2\#\{m\ {\rm counted}:m\ {\rm prime}\}
                = K_{\bf d}-S_{\bf d}.
\]
Nothing above precludes \(S_{\bf d}=K_{\bf d}\) for every vector at an exceptional prescribed center. A strict deficit for even one rich vector would give an actual Goldbach representation there. This identity isolates the remaining obstacle and is **not** a parity estimate. The result is a mathematical corollary of established theorems plus an incidence/sieve argument; no novelty or publication priority asserted. See [verification](./verify_C7.js) and [receipt](./C7-receipt.json), which test only finite switching, root-collision, and double-counting identities, not RH or any asymptotic theorem.
