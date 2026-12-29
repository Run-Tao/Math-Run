# Matched targets with a provably linear discrepancy for the genuine prime pair count

This optional variation of the whole-plane construction strengthens its comparison with genuinely known prime-pair correlations. It uses the classical Siegel–Walfisz theorem for moduli of logarithmic size (also a consequence of [Thorner–Zaman, §1.2](https://arxiv.org/abs/2108.10878)). It does **not** assert a lower bound for every even integer or for every power of two.

## Good targets exist unconditionally

For all sufficiently large \(U\) there exists \(N\in[U/2,3U/4]\), with \(4\mid N\), such that
\[
  (\vartheta_0*\vartheta_0)(N)\ge cU,\qquad
  \sum_{\ell\mid N,\ \ell>2\text{ prime}}\frac1\ell\le C
  \tag{1}
\]
for absolute \(c,C>0\). Use independent prime random variables \(p,r\) from the interval \([U/4,3U/8]\), respectively in classes 1,3 modulo 4, sampled proportional to \(\log p,\log r\). Each normalizer is asymptotic to \(U/16\) by the fixed-modulus PNT (interval length \(U/8\) divided by \(\varphi(4)=2\)). For any odd prime \(\ell\le(\log U)^2\) and any selected \(p\), the simultaneous conditions \(r\equiv3\pmod4,\ r\equiv-p\pmod\ell\) describe one reduced class modulo \(4\ell\); here \(\ell<p\). Siegel–Walfisz, taking a fixed sufficiently large log-saving power, gives uniformly
\(\Pr(\ell\mid p+r\mid p)\ll1/\ell\). The numerator is \(O(U/\varphi(4\ell))\) since the uniform absolute error \(O(U/\log^4 U)\) is smaller than the main scale for these moduli. For larger \(\ell\) the trivial integer count gives
\[
  \Pr(\ell\mid p+r\mid p)\ll(\log U)(1/\ell+1/U).
\]
Consequently
\[
 \mathbb E\sum_{\ell\mid p+r,\ell>2}\ell^{-1}
 \ll \sum_{\ell\le(\log U)^2}\ell^{-2}
 +(\log U)\sum_{n>(\log U)^2}n^{-2}
 +(\log U)U^{-1}\sum_{n\le U}n^{-1}\ll1 .
\]
Markov retains at least half the total weighted pair mass with the divisor sum bounded by an absolute constant \(C\). That retained mass is \(\gg U^2\), distributed over at most \(U\) even integers \(N=p+r\) divisible by 4. One has (1).

## Substitution into the whole-plane model

Keep deterministic powers-of-two stage boundaries \(L,U=L^{j+4}\). For finitely small stages use any previously chosen target; for each sufficiently large stage take \(N=N_j\) as in (1). Carry out the paired-orbit construction on \(L<n<N-L\), use the upper zero guard \([N-L,N]\), and leave the tail \(N<n\le U\) intact before moment repair. The midpoint \(N/2>2\) is composite. Every resulting target has no support representation.

The one ingredient that earlier used \(N\) a power of two was the uniform upper sieve. For any even \(N\), the local pair sieve has one forbidden class at odd \(\ell\mid N\), instead of two. Relative to a power-of-two target its product is multiplied by at most
\[
 \prod_{\ell\mid N,\ell>2}\frac{\ell-1}{\ell-2}
 \le \exp\left(3\sum_{\ell\mid N,\ell>2}1/\ell\right)\le e^{3C}.
\]
Other CRT, Bonferroni-tail and endpoint estimates are unchanged, uniformly by (1). Thus all prefix and shifted-cell prime-pair sparsity estimates are retained with an absolute constant. For cells crossing \(N\), the restriction \(n\le N\) only reduces the actual pair count; the same CRT bound on the full shifted interval remains an upper bound. Stage boundaries remain dyadic. Crossing \(N/2\) merely invokes both ordered representative sides of the variation bound. The guard is at size comparable to \(U\) and intersects at most a bounded number of cells, so the moment corrections and all subsequent estimates are unchanged.

Under this selection the model therefore has all the properties in the whole-plane note, while additionally
\[
  (\Lambda*\Lambda)(N_j)-(W*W)(N_j)
    \ge c' N_j-O(\sqrt{N_j}\log N_j)\gg N_j
\]
on an infinite sequence, **unconditionally**. The large genuine true-pair lower bound is obtained by choosing the targets, not by a uniform Goldbach lower bound. This directly quantifies the information lost in treating the entire remainder and prime-specific constraints as immaterial.

## A rigidity contrast for the usual degree-one local factors

The whole-plane model permits the nonrational local factor \(\exp(c_p z)/(1-z)\). In contrast, suppose local factors are constrained to genuine degree-one factors \((1-a_p p^{-s})^{-1}\), with \(a_p\ge0\) and Ramanujan bounds on their Dirichlet coefficients. Since \(a(p^k)=a_p^k\), the latter imply \(a_p\le1\) for every \(p\) by letting \(k\to\infty\) and then \(\epsilon\downarrow0\). If the *entire difference* of logarithmic derivatives agrees in \(\Re s>1\) with
\[
   \sum_{p,k\ge1}(1-a_p^k)\log p\,p^{-ks},
\]
then all its Dirichlet coefficients are nonnegative. Landau's theorem on Dirichlet series with nonnegative coefficients says a finite real abscissa of convergence is a singularity there. An entire continuation thus forces convergence on every real line. But if any \(a_p<1\), the subsequence of terms at \(p^k\) fails to tend to zero at \(s=0\). Hence every \(a_p=1\). This elementary contrast explains precisely one exclusion mechanism for the countermodel, not a derivation of binary Goldbach positivity.
