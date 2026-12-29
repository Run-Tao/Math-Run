# F3. A band-free gap estimate for the first and any fixed later prime factor

**Unconditional structural theorem for the actual, absolute B29 centered ramp.** Write \(L=\log N,\ \ell=\log L\); \(N\) is even. For squarefree \(P>1\), order its primes \(p_1<p_2<\cdots\), and write
\[
 R(P)=\sum_{d\mid P}\mu(d)(\tfrac12\log P-\log d)_+ .
\]
Fix an integer \(j\ge2\), independent of \(N\). Uniformly for real \(4\ell\le H\le L/\log2\),
\[
\boxed{\quad
 \sum_{\substack{1\le n<N,\ P=N-n,\ \mu^2(P)=1,\ \omega(P)\ge j\\
                           \log p_j\ge H\log p_1}}
       \Lambda(n)|R(P)|
 \ll_j \frac{N\mathfrak S(N)}{H}
       \left[1+\log^+(L/H)+(1+\log H)^{j-2}\right].
 \quad}\tag{F3.1}
\]
Here \(\log^+s=\max(0,\log s)\). For larger \(H\) the sum is empty. When \(j=2\), the bracket is simply \(O(1+\log^+(L/H))\). In particular whenever \(H/\log\log N\to\infty\) the excluded signed or positive mass is \(o_j(N\mathfrak S(N))\) for **each fixed** \(j\). A concrete choice is \(H=\ell\log(2+\ell)\). A safe consequence at the scale of B29's target: for prescribed fixed \(j\), configurations with at least \(j\) prime factors need only be retained when \(\log p_j<H\log p_1\). This statement does not dispose of the configurations with fewer than \(j\) factors; for fixed \(j\) one can separately apply the corresponding bounded list of smaller-index statements.

There is **no unmarked restriction**, no assumption on the subsequent prime factors, no density hypothesis on primes beyond an elementary upper sieve and Mertens estimates, and no GRH in (F3.1). It applies to the previously retained all-rough positive B29 budget as a subset. Importantly, the conclusion compares *logarithms* of factors, not the factors themselves; it does not equate their sizes and does not prove a fixed-ratio result at \(H=O(1)\).

## Local estimate, uniformly avoiding an extra \(N/\varphi(N)\) loss

We use the elementary two-residue Selberg inequality proved in [B28, §2, (2)](../28-double-sieve-and-two-primes/B28/B28-double-sieve-ramp-and-two-primes-zh.md) and recapitulated in F2: for \(h\le J\), forbid at most two classes at primes \(r\le t=J^{1/800}\) with fewer than \(r\) classes at each. The count is \(\ll J\prod_{r\le t}(1-\nu(r)/r)\). Its proof with \(z=J^{1/100}\) has absolute constants and works at every \(J\to\infty\): \(G(z)\ge\frac12\) of its Euler product by Markov, and the error \(O(z^2\log^{O(1)}J)\) is negligible relative to \(J/\log^2 J\). Thus \(J\) may be \(N^{c_j}\) for any fixed \(c_j>0\), not only \(\sqrt N\).

Let \(J\ge N^{c_j},\ J\le 2N,\ 3\le Q\le t\), \((A,N)=1\). Count \(h\) with all its prime factors \(\ge Q\) and \(N-Ah\) a prime \(>\!t\). If \(r\nmid AN\) the local factor is \(1-2/r\) for \(r<Q\) and \(1-1/r\) otherwise. If \(r\mid N\) the two exclusions coincide, so the relative loss is at most \(r/(r-1)\) for \(r<Q\) and **no loss** for \(r\ge Q\). If \(r\mid A\), ignoring its exclusions costs at most \((r/(r-1))^2\). Since \(N\) is even and \(A\) a unit, the exceptional \(r=2\) is covered by the \(r\mid N\) case. Using \(1-2/r\le(1-1/r)^2\), \(N/\varphi(N)\ll\mathfrak S(N)\) for even \(N\) (ratio follows from the singular-series Euler factors), we get
\[
 \sum_{\substack{h\le J,\,P^-(h)\ge Q\\N-Ah\text{ prime}>t}}\log(N-Ah)
 \ll_j \frac{J\,\mathfrak S(N)}{\log Q}
             \left(\frac A{\varphi(A)}\right)^2. \tag{F3.2}
\]
Indeed the two generic products are \(O(1/\log t)\) and \(O(1/\log Q)\); \(L/\log t\ll_j1\). Include \(h=1\) as rough. For a dyad \(D\le d\le2D,\ D\ge N^{c_j}\), \(Q\le D^{1/800}\), the one-dimensional sieve barring just 0 at \(r<Q\) likewise gives \(\sum_{d\ {\rm rough}}1/d\ll1/\log Q\). Constants do not depend on \(H,Q\) or the chosen divisors.

As in F2, impose \(n,P\ge N/L^{20}\) at a total error \(O(NL^{-6})\) by \(\Lambda\le L,\ |R|\le L\tau(P)\), Cauchy and the second divisor moment. Nonprime prime powers \(n\) and \((P,N)>1\) can be discarded at \(N^{1/2+o(1)}\) because the latter force the prime base of \(n\) to divide \(N\). These errors are absorbed uniformly even at maximal \(H\). A central prime \(n\) exceeds every sieve threshold \(J^{1/800}\).

## Small-to-moderate \(p_j\): shifted tents, not a wide joint window

Fix \(c=1/(10000j)\), \(Z=N^c\). First take \(p_j\le Z\). Partition the central \(P\)-range into dyads \((X,2X]\), with a possibly truncated bottom or top interval, \(X\gg N/L^{20}\) up to a fixed factor; the sum of all these \(X\)'s is \(O(N)\). This avoids an artificial extra \(\ell\) in each tent width. Partition \(p_j\) into bins \(B\le\log p_j<2B\), \(B\) powers of 2. For nonempty bins \(2B\ge H\log2\), \(B\le cL\), \(Q=\exp B\ge2^{H/2}\ge L^{2\log 2}\). Thus the number of bins is \(O(1+\log^+(L/H))\).

Factor \(P=u m\), \(u=p_1\cdots p_j\). Every prime of \(m\) is \(>p_j\). Let \(a=\log p_1,b=\log p_2\). For every \(s\mid p_3\cdots p_j\) and \(d\mid m\) the four divisors \(sd,sp_1d,sp_2d,sp_1p_2d\) give the same F2 tent \(K_{a,b}(\tfrac12\log P-\log(sd))\) with coefficient \(\mu(s)\mu(d)\). Here an empty product is 1. Dropping the signs gives at most \(2^{j-2}\) translated families of nonnegative tents, each bounded in height by \(\log p_1\). For each **fixed translation** \(s\), the allowable \(d\)'s lie in
\[
    \sqrt X/(s p_1p_2)\ \le d\le\ \sqrt{2X}/s.
\]
The number of containing dyads is \(O(1+\log p_2)\), independent of the size of \(s\). Covering their union by its convex hull would lose this crucial small-width factor. All these \(d\)'s are \(\ge N^{.49}\) eventually, even at the largest translation, since \(u\le Z^j=N^{1/10000}\). Set \(A=ud,\ J=2X/A\). Then \(J\gg N^{.49}\), and \(Q\le Z\) is below both the \(d\)- and \(h\)-sieve prime thresholds. In extending eligible \(d\)'s we keep \(d\) \(Q\)-rough, and \((ud,N)=1\). On this extension
\[
  \frac{A}{\varphi(A)}\ll_j1.
\]
The \(j\) prefix primes cost at most \(2^j\); for primes dividing \(d\), \(\sum_{r\mid d}1/r\le(\log d)/(Q\log Q)=O(1)\) uniformly because \(Q\ge L^{2\log2}\).

After writing \(m=dh\), apply (F3.2) to \(h\) with \(J=2X/(ud)\). Next apply the one-residue sieve to \(d\). The total above the fixed prefix, at fixed \(s\), is at most
\[
 \ll_j \frac{X\mathfrak S(N)}{p_1\cdots p_j}
              \frac{\log p_1(1+\log p_2)}{B^2}. \tag{F3.3}
\]
These are two sequential upper estimates on genuine integer variables, not independent probabilistic events.

The prefix sum in (F3.3) costs \(\ll_j B^2/H\) per bin. Indeed \(\sum_{p_j\text{ in bin}}1/p_j\ll1\); dropping all ordering constraints on \(p_1\) **after** using \(p_1\le\exp(2B/H)\) costs at most \(\sum_{p_1}\log p_1/p_1\ll B/H\) (if the range is empty there is no contribution). If \(j=2\), \(1+\log p_2\ll B\). If \(j\ge3\), retain the ordering of the intermediate factors and note
\[
 \sum_{p_2<\cdots<p_{j-1}\le \exp(2B)}
           \frac{1+\log p_2}{p_2\cdots p_{j-1}}\ll_j B. \tag{F3.4}
\]
This follows by iteratively using \(\sum_{p\le D}\log p/p\ll \log D\), starting at the **smallest** intermediate prime; \(1+\log p_2\ll\log p_2\). Treating all intermediate sums independently without their ordering would incorrectly cost powers of \(\ell\). Summing translations, then bins and target dyads, gives \(\ll_j N\mathfrak S(N)(1+\log^+(L/H))/H\).

## Large \(p_j\): expose only \(j-1\) prefix factors and keep the rough hyperbola long

For \(p_j>Z\), let \(u=p_1\cdots p_{j-1}\), \(m=P/u\). The entire cofactor \(m\) is \(Z\)-rough and \(m\ge p_j>Z\), so \(u\le N^{1-c}\). By the bounded first difference of the ramp and the squarefree hypothesis,
\[
 |R(P)|\le(\log p_1)\tau(P/p_1)=2^{j-2}(\log p_1)\tau(m).
\]
Use \(\tau(m)\le 2\sum_{d\mid m,d\le\sqrt m}1\), hence let \(d\le\sqrt{N/u}\), \(h=m/d\). With \(A=ud\), \(J=N/A\ge N^{c/2}\). One must **not** use all the \(Z\)-rough exclusions for \(h\) if \(J\) can be this short: use \(Q=N^{c/3200}<J^{1/800}\) in (F3.2) instead. Still \(\log Q\asymp_j L\). The \(j-1\) prefix primes and \(Z\)-rough \(d\) give \(A/\varphi(A)\ll_j1\). The harmonic \(d\) sum is \(O_j(1)\) since
\[
 \sum_{d\le\sqrt N,P^-(d)>Z}1/d
 \le\prod_{Z<r\le\sqrt N}(1-1/r)^{-1}\ll L/\log Z=O_j(1).
\]
This yields a cost at most \(\ll_j N\mathfrak S(N)(\log p_1)/(uL)\) per prefix. Put \(T=L/H\). We have \(p_1\le\exp T\) and \(p_i\ge p_1\) for all the intermediate primes. By Mertens, after dropping their mutual ordering, their total harmonic cost is at most \(\ll_j(1+\log(L/\log p_1))^{j-2}\). Thus the needed prefix sum is at most
\[
 \sum_{p_1\le e^T}\frac{\log p_1}{p_1}
             (1+\log(L/\log p_1))^{j-2}
 \ll_j T(1+\log H)^{j-2}.
\]
For a uniform proof, split \(T2^{-i-1}<\log p_1\le T2^{-i}\). Its first moment is \(O(T2^{-i})\) when nonempty and the remaining factor \(O_j((1+\log H+i)^{j-2})\), summable after the geometric weight. The displayed large-branch contribution is the second term in (F3.1). This completes the argument.

## Status and independent checks

For instance the \(j=6\) statement applies to the **entire** high-even positive ramp in B29, not just to six-factor numbers: at main scale its sixth-smallest prime cannot be separated in log size from the smallest by \(\ell\log(2+\ell)\) or more. This leaves many plausible configurations, including six comparable primes. Nothing here bounds their remaining mass below the required threshold and no novelty/priority is claimed without literature comparison.

The companion `verify-F3.mjs` works with integer ratios obtained by exponentiating twice the true real-log ramps. It checks translated supports, heights, and exact reconstruction for all tested \(j=2,\dots,7\), as well as actual prime-modulus counts against the refined local majorant with only one \(N/\varphi(N)\) factor. `AuditF3.lean` checks finite differences commuting/peeling two coordinates and a support consequence over arbitrary lists of integer-coordinate shifts. The real-analytic/sieve assertions are proved above, not verified by Lean. Actual receipts are in `verification-F3.json`.
