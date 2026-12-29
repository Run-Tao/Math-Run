# C16. Actual polynomial-rough rank profile in a right-hand arithmetic neighborhood of every prescribed target (GRH)

Fix u>1, 0<ε<1, η>0. Let N be any large even number, L=log N, and \(2\mid W,\ W\le N^{1-\epsilon}\). Write \(\kappa(t)=t/\varphi(t)\),
\[
 D_W=\prod_{r\mid W,\;r\nmid N}\frac{r-2}{r-1},\qquad
 S_W=\kappa(W)D_W
 =\prod_{r\mid(W,N)}\frac r{r-1}\prod_{r\mid W,\;r\nmid N}(1-(r-1)^{-2}).
\]
Here and throughout r in products denotes a prime. Thus \(S_W\asymp\kappa((N,W))\) uniformly. Let
\[
   C_{u,\eta,\epsilon}\frac{L^3}{\kappa(W)S_W}\le J,\quad
   H=JW\le N^{1-\epsilon/2}.
\]
This nonempty J range always includes the rounded-up lower threshold for all sufficiently large N. Let \(T_{k,M},V_M,U_M,f_k\) be as in C14–C15, with the true cutoff \(M^{1/u}\) and central prime sector \(M/3\le p\le 2M/3\). Under Dirichlet GRH, for every such fixed target, uniformly over W,J,
\[
 \left|\frac{\sum_{j=1}^J T_{k,N+jW}}{J S_W N/(3L)}-f_k(u)\right|\le\eta .
 \tag{1}
\]
All finitely many k≤u can be handled together. In particular the genuine signed and unsigned averages in the same scaling are \(-\rho(u-1)+O(\eta)\) and \(u\omega_{\rm Buchstab}(u)+O(\eta)\), respectively, after retuning the accuracy constant. At u=3, at least \(cJ\) distinct right-hand centers have \(V_{N+jW}\le-c' S_W N/L\). At any such center the true prime-complement weight already exceeds the true contribution from rough semiprimes; hence it really has a central binary Goldbach representation. There is **no statement about j=0**; the scale for calibrated rank profiles is not the smaller \(L^2\) scale for the different rich-edge conclusion of C1. The local multiplier \(S_W\) is the expected multiplier averaged in one congruence class, not the full singular series of each individual neighbor. No claim of priority.

### 1. Uniform macro density in the allowed channels
Let \(y=N^{1/u}\) or \((N+H)^{1/u}\), and \(b_k(m)=1_{\mu^2(m)=1,\omega(m)=k,P^-(m)>y}\). For any \(I\subset[cN,CN]\), fixed c,C, put \(E=\{m:(m,W)=(N-m,W)=1\}\). We claim uniformly that
\[
 \sum_{m\in I\cap E} b_k(m)
   =D_W\int_I w_N(t)\,dt+O_{u,k,c,C,\epsilon}(N^{1-c_u}),
 \qquad \sup_{cN\le t\le CN}|Lw_N(t)-f_k(u)|=o(1),
 \tag{2}
\]
where \(c_u>0\) can be decreased as needed and \(w_N\) is the exact X-dependent ordered last-prime density from C15 §1 with X=N. Its uniform convergence used only PNT with the upper/lower cutoff \(y/N^{1/u}=1+o(1)\). We do **not** multiply a merely o(1) simplex approximation separately across \(\tau(W)\) residue classes.

First discard integers with prime \(r\mid(m,W)\). On the rough support \(r>y\), so there are \(O(NL/y)\) such integers in the entire macro range. For unit m, the condition \((N-m,W)=1\) expands using only \(d\mid\operatorname{rad}(W),(d,N)=1\): if r divides N and W then \(N-m\not\equiv0(r)\) is automatic. Relax the discarded integers in each resulting sum at cost \(\tau(W)O(N L/y)=N^{1-1/u+o(1)}\). For each d one needs only the **single reduced residue** \(m\equiv N\pmod d\).

For this residue, count ordered k-tuples as in C15 §1, using GRH PNT in progressions on the last prime. For fixed ordered first tuple of product \(v\le CN/y\), with \((v,d)=1\), the cumulative prime count in the required residue has uniform absolute error \(O(\sqrt{N/v}\,L^{O(1)})\) at both endpoints (modulus \(d\le W\le N\)); this follows directly by character orthogonality + GRH for Dirichlet L, with the principal-character prime omission costing \(O(L)\). There are at most \((k-1)!\) ordered tuples per positive integer v; even summing over all such v costs \(O_{u,k}(N L^{O(1)}/\sqrt y)\). The repeated-large-prime error is \(O_k(N/y)\). For \((v,d)>1\) the omitted **continuous** integrals needed to recover the same \(w_N\) across all d have absolute cost \(O_{u,k}(N L/y)\): some prime \(r\mid d,\ r>y\) divides v, with resulting reciprocal tuple weight \(\ll_{u,k}\sum_{r\mid d,r>y}1/r\ll L/y\). For k=1 there is no such issue. After inclusion-exclusion the coefficient of the common integral is exactly \(\sum_{d\mid\operatorname{rad}(W),(d,N)=1}\mu(d)/\varphi(d)=D_W\). Multiplication of the uniform power errors by \(\tau(W)=N^{o(1)}\) still gives (2). Since \(D_W\gg1/\kappa(W)\gg1/\log\log(3N)\), these power errors are negligible relative to \(ND_W/L\). The same remains true if \(f_k(u)=0\), using absolute o(ND_W/L) errors.

### 2. Short-interval Selberg variance along the diagonal
Under GRH, C1 §2 proves the true-prime estimate, uniformly at the above moduli,
\[
 \sum_{(a,W)=1}\int_{cN}^{CN}
    |\theta_a(x,H)-H/\varphi(W)|^2dx\ll_{c,C}NH L^2,\qquad
 \theta_a(x,H)=\sum_{x<p\le x+H,\ p\equiv a(W)}\log p .
\]
There is a useful lattice feature: if integer \(n\equiv a\pmod W\) and \(H=JW\), then \(\theta_a(x,H)\) is constant on \([n,n+W)\), up to endpoints of measure zero. Its value there equals \(\sum_{j=1}^J \log(n+jW)1_{\mathbb P}(n+jW)\), with the endpoint convention shown. Thus by partition into disjoint cells for each a and enlarging the macro integration range by O(W),
\[
 \sum_{\substack{cN\le n\le CN\\(n,W)=1}}
  \left|\sum_{j=1}^J\log(n+jW)1_{\mathbb P}(n+jW)-J\kappa(W)\right|^2
 \ll_{c,C}NJ L^2. \tag{3}
\]
Dividing the **sum** of character-orthogonality integrals by W eliminates the extra modulus. No \(1/\varphi(W)\) factor in front of the integral over residue sums was inserted illicitly.

### 3. Weight by real rough complements
Let I be a macro interval for m near \([N/3,2N/3]\) and keep a single fixed cutoff as in (2). As \(N-m+jW\asymp N>W\), nonunits \((N-m,W)>1\) cannot be primes. The exceptional nonunit m contribute \(O(JNL^2/y)\) by the rough divisor count and the trivial bound \(JL\) on the prime sum. Put \(M=\sum_{m\in I\cap E} b_k(m)\). Cauchy on actual m only, with \(n=N-m\), bounds the difference from \(J\kappa(W)M\) by
\[
     \sqrt{M\,O(NJL^2)}
          \ll_{u,k} N\sqrt{D_W JL}
\]
since (2) gives \(M\ll_{u,k}ND_W/L\). The main-scale relative error is
\[
 O_{u,k}\!\left(\sqrt{\frac{L^3}{J\kappa(W)^2 D_W}}\right)
 =O_{u,k}\!\left(\sqrt{\frac{L^3}{J\kappa(W)S_W}}\right).
\]
This argument does not assume independence of the true prime and rough-factor events. The moving window and cutoff are dealt with by nonnegative bracketing for each exact rank. If \(m\in[N/3+H,2N/3-H]\), it is in the correct central sector for all j; every permitted m for any j belongs to \([N/3-H,2N/3+H]\). For the lower bound use the stronger cutoff \((N+H)^{1/u}\), for the upper the weaker \(N^{1/u}\). Both intervals have length \(N/3+O(H)=(1/3+o(1))N\) uniformly, and \(p\) is central iff \(m\) is central. Apply (2) to both and take the constant in J large: this proves (1).

### 4. From the local signed mean to a positive fraction
As in C14 §4 the elementary upper sieve gives \( |V_M|\le U_M\ll_u\kappa(M)N/L\) for any \(M=N+jW\asymp N\). Moreover
\[
 \frac1J\sum_{j\le J}\kappa(N+jW)^2\ll\kappa((N,W))^2\asymp S_W^2.
\]
Indeed every prime of W dividing \(N+jW\) divides N and conversely. For remaining primes set \(g(r)=(1-1/r)^{-2}-1\); primes \(r>L^2\) contribute a product \(\ll\exp(O(L/(L^2\log L)))\ll1\) by the factor-size bound on \(N+jW\). For \(r\le L^2,\ r\nmid W\) expand \(\prod_{r\mid N+jW}(1+g(r))\). A squarefree d occurs for ≤\(J/d+1\) shifts, so the result after division by J is
\[
 \ll \prod_{r\le L^2}(1+g(r)/r)+J^{-1}\prod_{r\le L^2}(1+g(r))
 \ll 1+(\log L)^2/J\ll1 .
\]
With \(\eta\) small in terms of u, (1) and C14 give a negative total \(\gg_u J S_W N/L\). Delete centers with negative amplitude less than a sufficiently small constant times \(S_WN/L\), then apply Cauchy–Schwarz and the second moment above. This gives ≥c_u J centers with genuinely negative signed mass, for any fixed u; only for \(2<u\le3\) (or the trivial single rank when u≤2) does that certify a prime complement.

**Quantifier check:** H is physical length, J is number of even steps of size W. Uniformity concerns \(J\ge C L^3/(\kappa(W)S_W)\), not every single integer shift in that neighborhood. Only GRH is used for the two stated standard analytic estimates, without B19/B20. C1 §2 includes the explicit-formula variance proof; finite verification here is not a proof of GRH.
