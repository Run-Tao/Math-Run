# C9. Fixed-center dichotomy: actual Goldbach anchors or a dispersed family of rich prime dilations

We keep precisely the hypotheses, prime constellation, and symbols of [C8](./C8-fixed-center-near-diagonal.md). In particular \(N\) is a **prescribed** sufficiently large even integer, not averaged. Write \(g=(u,d_+,d_-)\), \(L=\log N\), \(M=\kappa(N)N/L^6\), and let \(\mathcal G\) denote the full displacement box. Constants below may depend on the fixed exponent slack. This is a deduction from C8 and the elementary upper sieve, not a claim to transcend the parity barrier.

### Result

There exist constants \(c,\eta>0\), with \(1/8+\eta<1/2-\eta\), and at least \(c|\mathcal G|\) cells \(g\), **each** satisfying at least one alternative:
1. **Actual prime root:** there are at least \(cM\) representations \(N=p+m\) with *both* \(p,m\) prime, retaining all the genuine satellites of C8.
2. **Rich dilation fibers:** there is a set \(R_g\) of primes
\[
 N^{1/8+\eta}\le r\le N^{1/2-\eta},\qquad \sum_{r\in R_g}\frac1r\ge c,
\]
such that for **every** \(r\in R_g\) at least \(cM/r\) distinct primes \(t>r\) give \(m=rt,\ p=N-rt\) prime and retain every satellite. Explicitly,
\[
       t,\ N-rt,\ N-rt-u,\ N-rt+u,\ rt-u+d_+,\ rt+u+d_-
       \quad\hbox{are all prime}.
\]
This is reciprocal mass bounded below by a constant, not merely the existence of a divisor for each witness. It gives at least \(cN^{1/8+\eta}\) different genuine prime dilation coefficients in each such cell. Since \(m\ge N/L^4\), \(t/r\ge N^{2\eta}/L^4\): these factorizations avoid both the original roughness threshold and near-square balanced products.

Globally either a positive fraction of the full box has alternative 1, or a set \(R\) of primes in the same range with \(\sum_{r\in R}1/r\ge c'\) each has at least \(c'|\mathcal G|\) distinct good cells with \(\gg M/r\) witnesses. In particular the second conclusion **necessarily** holds at every hypothetical even counterexample to Goldbach; the density may not be concentrated on a few isolated factor primes.

### Proof

For the six roots in the original variable \(m\) use
\[
 A_g=(0,\ N,\ N-u,\ N+u,\ u-d_+,\ -u-d_-).
\]
At root 0 the condition is that \(m\) is rough prime-or-semiprime; the other five roots index true prime forms. All six are different as integers since \(h\le N^{1/2}\ll U\ll N\) with fixed power gaps. Put
\[
 V_g=\prod_{\{i,j\}\ne\{0,N\}}\kappa(|a_i-a_j|),
\]
where unordered pairs of roots are indexed by their values. From C8 §§B–C, \(\mathbb E_g V_g^b\ll_{b,\varepsilon}1\) for each fixed \(b\), and at least \(\delta |\mathcal G|\) cells have \(\#\{\text{C8 roots}\}\ge c_0 M\). Choose \(B\) large enough that \(V_g>B\) occupies at most \(\delta/2\) of the box. Retain precisely those rich cells with \(V_g\le B\). Notice this step is **necessary**: the singular factor of a single arbitrary cell need not be \(O(\kappa(N))\).

For such a cell, decompose its count as \(G_g+\sum_r K_{r,g}\), where \(G_g\) counts true prime roots and \(K_{r,g}\) counts squarefree semiprimes \(m=rt\) with \(r<t\) prime and \(r\) the smaller factor. There is no double counting and all relevant \(r\) are in \([N^{1/8},\sqrt N]\). We claim uniformly in **every such prime \(r\)** that
\[
                         K_{r,g}\le C M/r. \tag{1}
\]
Put \(Y=N/r\ge\sqrt N\), and sieve \(1\le t\le Y\) with the six forms \(t\) and the five signed forms \(rt-a,\ a\in A_g\setminus\{0\}\). All true prime values counted are at least \(\min(N^{1/8},N/(2L^4))\); this covers the possibly much smaller prime \(t\), since \(t>r\ge N^{1/8}\). Use a sieve cutoff \(Y^\xi\), \(\xi<1/8\) chosen sufficiently small for dimension six. For primes \(\ell\ne r\), multiplication by \(r\) induces a bijection of residue classes, so the union of forbidden roots is exactly \(r^{-1}A_g\bmod\ell\), with **identical** root deficit to the original grid, no discriminant in \(r\). In fact \(\ell=r\) is never needed since \(Y^\xi<N^{1/8}\le r\). Even if included explicitly, either one constant \(a\) vanishes mod \(r\), in which case the whole sieve class is forbidden (and the relevant macroscopic prime value cannot equal \(r\)), or exactly the residue \(t=0\) is forbidden, increasing the normalized product by at most \((1-1/r)^{-5}=O(1)\) versus a regular six-tuple factor. Thus no disjointness hypothesis \(r\nmid\Delta_g\) is required. The elementary upper sieve from [C7 §3](./C7-fixed-Chen-anchor-prime-stars.md) gives
\[
 K_{r,g}\ll Y(\log Y)^{-6}\kappa(N)V_g
       \ll_B \kappa(N) N/(rL^6).
\]
It has a negligible uniform \(Y^{1/5+o(1)}\) remainder. This proves (1) including all local exceptions.

If \(G_g\ge c_0M/2\) we have alternative 1. Otherwise \(\sum_r K_{r,g}\ge c_0 M/2\). For \(r\) in the two endpoint strips \([N^{1/8},N^{1/8+\eta})\) and \((N^{1/2-\eta},N^{1/2}]\), the sum of \(1/r\) over primes tends by Mertens' theorem to
\[
 \log\!\left(\frac{1/8+\eta}{1/8}\right)
 +\log\!\left(\frac{1/2}{1/2-\eta}\right).
\]
Choose fixed \(\eta>0\) small so this is \(<c_0/(8C)\). Uniform (1) makes the loss at most \(c_0 M/4\) for large \(N\). Over the whole original range the harmonic mass is \(\log4+o(1)\). Hence for a sufficiently small fixed \(\tau>0\) the interior primes with \(K_{r,g}<\tau M/r\) account for at most \(c_0 M/8\). The remaining \(R_g\) carry at least \(c_0M/8\) roots; (1) forces \(\sum_{r\in R_g}1/r\ge c_0/(8C)\). This proves the local alternative.

If at least half the retained cells exhibit alternative 1, the global first conclusion follows. Otherwise write \(z_r\) for the proportion of **all** cells which are in the second subfamily and contain \(r\) in \(R_g\). Double counting with weight \(1/r\) gives \(\sum_r z_r/r\gg 1\), while \(0\le z_r\le1,\ \sum_r1/r=O(1)\) over the interior band. A sufficiently small constant threshold therefore leaves a set with both \(z_r\gg1\) and harmonic mass \(\gg1\), proving the transposed conclusion.

### What is not proved

The points \(r\) furnished by alternative 2 grow as powers of \(N\); the coefficient \(r=1\) is not a limiting member of this band. No method here forces alternatives 1 and 2 to overlap or converts a semiprime into a prime. Even an extensive dispersed family of actual factorizations at a fixed \(N\) remains compatible with no representation \(N=p+q\). No originality or priority claim. See [finite verifier](./verify_C9.js) and [actual receipt](./C9-receipt.json).
