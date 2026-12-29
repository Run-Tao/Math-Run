# C17. Genuine, unforced macro-factor tuples beyond the half line, with subpower roughness and cofactor parity

**Conditional manuscript result.** Uses B19/B20/B23's moving-reflection true–model amplified comparison under GRH, B46's band parameters and B48's few-mark bound; they are not replaced by a theorem for fixed shifts. B48's unsigned ordinary BV argument itself has the level-1/2 restriction. Here even the **unsigned** beyond-half extension invokes the amplified comparison. No assumption of uniform BV at level \(N^B\), no prime detection for a specified target, no novelty claim.

Fix \(0<\epsilon\le 1/4,\ s=1/2-\epsilon,\ z=\exp((\log N)^s)\), even N, L=log N, central macroscopic interval I. Choose finitely many disjoint polynomial prime bands \(\mathcal P_i=[N^{a_i},N^{b_i}]\cap\mathbb P,\ 0<a_i<b_i,\ B=\sum b_i<1\). They need **not** have \(B<1/2\). Let \(\mathcal D\) consist of \(u=p_1\cdots p_r\) from these bands with \((u,N)=1\) (r fixed); each u labels a unique tuple. Let \(0\le\xi(u)\le1,\ M(P)=\sum_{u\in\mathcal D,u\mid P}\xi(u),\ C_\xi=\sum_{u\in\mathcal D}\xi(u)/u\). Throughout \(M(P)\ll_{\mathbf a,r}1\), as numbers ≤N have only boundedly many prime factors ≥\(N^{\min a_i}\). For ξ≡1, \(C_\xi\to\prod_i\log(b_i/a_i)>0\).

For each sign \(\tau\in\{-1,1\}\) with \(P=N-p,\ R_z(P)=1_{P^-(P)>z}\),
\[
 \sum_{\substack{p\in I\ {\rm prime}\\(P,N)=1,\ \mu^2(P)=1}}
  (\log p)R_z(P)\sum_{\substack{u\in\mathcal D,\;u\mid P\\\mu(P/u)=\tau}}\xi(u)
  =\frac{|I| e^{-\gamma_E}\mathfrak S(N)}{2\log z} C_\xi
     +o\!\left(\frac{N\mathfrak S(N)}{\log z}\right).
 \tag{1}
\]
Errors uniform across bounded weights at fixed parameters; to claim a relative error the limiting tuple mass must be positive. Replacing \(1/u\) in \(C_\xi\) by \(\prod_{\ell\mid u}(\ell-1)/(\ell^2-\ell-1)\) has super-log-small effect (all \(\ell\gg N^{\min a_i}\)). The theorem evaluates actual presence of e.g. factors of sizes \(N^{.30},N^{.33}\) together, at *each* N, without explicitly requiring subpower amplifier factors in the statement. Unlike C18 it does not bound total factor rank, and its leading mass \(\asymp N\mathfrak S/\log z\) is much larger than the \(N\mathfrak S/L\) weight of one fixed undusted rank. The constants/error are not uniform as \(B\uparrow1\) with N.

### 1. Comparison on the genuinely marked part; control the complement in each measure
Use B46/B48's separated bands with top log-exponent \(\vartheta>s\), and the same K large in the amplified identity, choosing the comparison precision large and fixed. Choose its Cramér cutoff \(w=L^{B_*}\) with \(B_*\) sufficiently large, so \(w<z\) and below the amplifier primes. Let \(\mathcal U\) denote fewer than K occupied amplifier bands, with original margin \(\delta_> > .9\epsilon\) for harmonic avoidance exponent above z. On the marked identity \(P=ah\) from these bands, every polynomial marker belongs to h: \(M(P)=M(h)\). The weights \(R_z(a),R_z(h)\) factor exactly. The unsigned target on this support is obtained directly with \(\xi_{\rm amp}(a)=R_z(a),\ \gamma_{\rm amp}(h)=R_z(h)M(h)\rho_T(h)1_{(h,N)=1}\) (normalize by a fixed bound for \(M\)). For the signed target multiply respectively by μ(a), μ(h); bad repeated amplifier prime cases cost \(O_A(NL^{-A})\) as in B48. B23's occupancy amplification therefore replaces true Λ by \(\Lambda_w\) on the marked parts of either sum at arbitrary log saving. This use has no dependence on the size of the tuple product except that \(M\) is bounded and lives in h.

For the unsigned results one can omit squarefreeness until the end: \(R_z(P)\) and a square factor imply \(r^2\mid P,\ r>z\); there are \(\ll N\sum_{r>z}r^{-2}\ll N/z\) such integers. Both true and model errors with \(M\) are \(\ll NL/z\). Dropping nonunit P in the model similarly costs \(O(c_wNL/z)\) on rough support: any common prime \(r\mid N,\ r\mid P,\ r>z\); \(\sum_{r\mid N,r>z}1/r\ll L/z\). Dropping prime powers in the true measure costs \(N^{1/2+o(1)}\).

The true unmarked contribution in either sign is bounded positively by B48 §4 for its **unmarked rough sample without any markers**, times the fixed bound for M:
\[
 \sum_{\mathcal U}\Lambda(n)R_z(P)|M(P)|
 \ll_\epsilon \frac{N\mathfrak S(N)}{\log z}\,L^{-\epsilon/2}.
\]
The corresponding unsigned model bound follows by direct simultaneous sieve as in §2 below with u=1, imposing additionally \(P\not\equiv0\pmod \ell\) on the absent-band primes above z. For a configuration of fewer than K occupied bands, the others contribute \(\sum_{\ell\ {\rm absent},\ell>z,\ell\nmid N}\ell^{-1}=\delta_>\log L+O(1)\) or more. Since \(w<z\), these affect only P, multiplying the model density by \(\prod(1-1/\ell)\ll L^{-\delta_>}\). The usual \(O((\log L)^{O_K(1)})\) choices do not remove the power saving. All these sieving primes are ≤\(\exp(L^\vartheta)\), so the box count in §2 still works. A signed absolute model upper follows from the same positive bound. Consequently we may compare the **full** true and model means at relative error \(O(L^{-\epsilon/2})\) on the \(N\mathfrak S/\log z\) scale, even without controlling unmarked parity by cancellation. We still have to compute those two full model means, rather than inserting their values by independence.

### 2. Full unsigned model by small, simultaneous residue sieve
Fix \(u\in\mathcal D\); write \(P=ut\), \(t\in (N-I)/u\). Its true length is \(|I|/u\ge cN^{1-B}\); all \(p\mid u\) exceed z. To compute \(c_w1_{(\,N-ut,\Pi_w\,)=1}R_z(ut)\), at primes \(\ell\le w\) forbid t residues \(0,\ N/u\pmod\ell\): two if \(\ell\nmid N\), one if \(\ell\mid N\). At \(w<\ell\le z\) forbid only 0. When N is even modulo 2 the roots coincide. Upper/lower adjacent Bonferroni truncations of total squarefree degree \(m,m+1,\ m\asymp C_A\log L\) give the exact model sum up to \(O_A(NL^{-A})\) **after** summing over u as follows. For fixed squarefree v, the \(\nu(v)\le2^{\omega(v)}\) CRT classes each have count \(|I|/(uv)+O(1)\); the total of the \(O(1)\)'s over the truncated v is \(N^{o(1)}\) per u since \(v\le z^{m+1}=N^{o(1)}\). There are ≤\(N^B\) distinct u, hence combined floor error \(N^{B+o(1)}\), enough for fixed \(B<1\). The adjacent main truncation difference and its full-product extension have factorial bound \(\ll_A NL^{-A}\), using \(\sum_{\ell\le z}\nu(\ell)/\ell=O(\log L)\), \(\sum_u1/u=O_{\mathbf a,r}(1)\) and \(c_w\ll\log w\). This avoids summing untruncated O(1) discrepancies at large composite moduli. For the few-mark *upper* just use the preceding proof with the additional zero-only primes, with largest v ≤\(\exp(O_A(L^\vartheta\log L))=N^{o(1)}\).

Thus the full main is exactly \(|I| C_\xi\) times
\[
 c_w\prod_{\ell\le w,\ell\mid N}(1-1/\ell)
     \prod_{\ell\le w,\ell\nmid N}(1-2/\ell)
     \prod_{w<\ell\le z}(1-1/\ell)
 =\left[\prod_{\ell\le w,\ell\mid N}(1-1/\ell)^{-1}
   \prod_{\ell\le w,\ell\nmid N}(1-(\ell-1)^{-2})\right]
   \prod_{\ell\le z}(1-1/\ell).
\]
The bracket is \(\mathfrak S(N)(1+O(L/w))\), uniformly in N by bounding the tail over \(\ell\mid N\) by \(O(L/w)\) and the convergent twin-prime tail by \(O(1/w)\). Mertens gives the other product \((e^{-\gamma_E}+o(1))/\log z\). The finite squarefree/nonunit omissions above do not alter this main.

### 3. Full signed model; the margin as B approaches 1
With the unit condition in place, expand the sieve on n using only \(\ell\le w,\ell\nmid N\), and expand \(R_z(P)\) using only \(\ell\le z,\ell\nmid N\). In both cases use Möbius inclusion-exclusion on divisors. Truncate each at total degree \(m=O_A(\log L)\), chosen large; call the resulting divisors e,v respectively. The aggregate truncation errors are \(O_A(NL^{-A})\) *before* summing main progressions. For example truncate the n restriction first while the P weight is bounded; adjacent Bonferroni error is bounded by the degree m+1 divisor count. When one truncated factor has magnitude ≤τ(n), truncating the second condition costs by Cauchy
\[
 (\sum_{n\ll N}\tau(n)^2)^{1/2}
 \left(\sum_{P\ll N}\tau(P)\!\!\sum_{\substack{v\mid P,\ v\mid\Pi_z\\\omega(v)=m+1}}\!1\right)^{1/2}.
\]
The second sum is \(\ll N L^{O(1)}(2\sum_{\ell\le z}1/\ell)^{m+1}/(m+1)!\), hence still arbitrary-log small after choosing the constant in m. Multiplying by the pointwise bounded \(M\), \(c_w\) does not matter. All e,v and their numbers are \(N^{o(1)}\).

For each retained marker u and v, \((u,v)=1\); if \((e,uv)>1\) the unit residue condition is impossible. Write \(P=uvj\). Then \(\mu(P)=\mu(uv)\mu(j)1_{(j,uv)=1}\). Impose also \((j,N)=1\). The progression \(j\equiv N(uv)^{-1}\pmod e\) is reduced, and character orthogonality with the principal coprimality mask mod uvN gives each interval sum \(\ll_{\delta}(N/(uv))^{3/4}N^\delta\) for any fixed \(\delta>0\) on GRH (the reciprocal-L estimate used in B48 §3.2; all moduli polynomial in N). Summing over all u **with their decreasing interval lengths** costs
\(\sum_{u\le N^B}(N/u)^{3/4}\ll N^{3/4+B/4}\). Choose \(\delta<(1-B)/8\), and e,v count \(N^{o(1)}\); hence the full signed model is power-saving. This version purposely took \(w\) polylogarithmic, so no fixed \(e_0\le N^{.01}\) loss obstructs \(B\) arbitrarily close to one. The conclusion still does **not** extend automatically to \(1-B=o(1)\).

Finally \(\mu(P/u)=(-1)^r\mu(P)\) on squarefree P, so half the unsigned ± half the signed total gives (1). For the polygon patches of C18 the observable is supported on an entirely different, exact small-rank subpopulation. A bounded change of weights on undusted ranks with total weighted mass \(O(N\mathfrak S/L)\) remains invisible to this C17 leading-order estimate even though its markers can geometrically overlap those ranks.
