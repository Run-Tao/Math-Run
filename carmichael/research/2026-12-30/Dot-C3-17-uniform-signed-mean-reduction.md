# Dot-C3-17 — A uniform sufficient signed-mean criterion for the exponent 1/3

2026-12-30. **Proved reduction, unproved analytic hypothesis.** Independently reviewed by two mathematical audit agents and checked by the coordinating agent. This is not a proof of the endpoint and does not improve the currently internally audited candidate exponent \(58/169\).

The reduction eliminates the need to extend the affine-lattice estimate to the endpoint. It isolates one signed-probe estimate over the complete congruence candidate set in every relevant dyadic box.

## 1. Candidate count without a completion error

Use the notation and full integer parametrization of [C3-14](Dot-C3-14-uniform-square-sieve-58-over-169.md): \(A\le B\le C,\ M^3ABC\le X,\ H=AM/B,\ K=M/A\), and
\[
h=ak-m,\quad t=1+ka^2,\quad s=b+c,\quad
h(bc+as)=ts+a.
\]
Consider all integer candidates in the box \(a\asymp A,\ 1\le k\ll K,\ h\asymp H,\ s\in J\subset[C,4C]\), with \((t,h)=1\) and \(h\mid ts+a\). Put
\[
G=h^2s^2+4h(ah-t)s-4ah.
\]
Every full pairwise-coprime ordered tuple \(a<b<c\) gives one candidate with \(G=h^2(c-b)^2>0\); for each candidate \(m=ak-h\), \(bc=(ts+a)/h-as\), and the ordered pair \(b<c\) is uniquely determined if it exists.

Fixing \(a,k,s\), the positive integer \(ts+a\) has \(O_\varepsilon(X^\varepsilon)\) divisors (all variables are polynomially bounded in \(X\)). Hence the count of **all** congruence candidates, with no square requirement, is
\[
W\ll_\varepsilon X^\varepsilon AKC=X^\varepsilon MC.
\]
This direct argument is uniform and does not introduce a \(KH^{3/2}\) completion term into the diagonal. Counts are over tuples, so repeated values of \(G\) retain their multiplicities.

## 2. The precise remaining estimate

For a common pool \(\mathcal P\) of odd primes \(\ell\asymp P\), let \(R=|\mathcal P|\). Define
\[
S(P)=\frac{1}{R^2}\sum_{\substack{\ell,r\in\mathcal P\\\ell\ne r}}
\left|\sum_{\substack{(a,k,s,h)\ {\rm candidates}\\(\ell r,2h)=1}}
 \chi_{\ell r}(G)\right|.
\]
Here \(\chi_{\ell r}\) is the product of Legendre symbols, including zero at nonunits. The inner sum is signed over all \(h,k,a,s\); only after forming this sum is its absolute value taken.

For \(P\gg(\log X)^3\), \(R\gg P/\log P\). For any candidate with \(G>0\) a square, all but \(O(\log X/\log P)\) probes give value 1 in the sum
\(\sum_{\ell\in\mathcal P}1_{(\ell,2h)=1}\chi_\ell(G)\); the exceptions divide \(2hG\). The squared sum is therefore \(\gg R^2\). Include all candidates in its nonnegative second moment, including negative and zero \(G\). Expanding gives
\[
N\ll_\varepsilon X^\varepsilon MC/P+S(P).
\tag{1}
\]
No restriction to an arbitrary subset of candidates is implied by an estimate for the whole candidate sum.

The following is a sufficient uniform analytic hypothesis, **not established here**:
\[
\boxed{S(P)\ll_\varepsilon X^\varepsilon MC/\sqrt P.}
\tag{2}
\]
It suffices to have (2) for one prime-pool scale comparable to
\[
P=\max\big((\log X)^3,(MC/X^{1/3})^2\big)
\tag{3}
\]
in each live box. The constants must be uniform over boxes. In particular, a bound on separate \(h,k\) sums before taking absolute values is not the required joint cancellation.

## 3. Exact, global compatibility of probe size

Write \(\alpha,\beta,\gamma,\mu\) for the base-\(X\) logarithms of \(A,B,C,M\), and set
\[
V_0=\alpha+\beta+\gamma+3\mu,\quad
B_1=\beta+\mu,\quad B_2=\alpha-\beta+2\mu,\quad
F=\gamma+\mu,
\]
\[
U=2\alpha+2\mu/3,\qquad V=\alpha+(\beta+\gamma)/3+2\mu/3.
\]
Take \(\tau=1/3\). By the existing divisor and third-moment bounds used in C3-14, any box not already controlled satisfies \(0\le\alpha\le\beta\le\gamma,\ \mu\ge0,\ V_0\le1,\ B_1,B_2\ge\tau\), and either \(U\ge\tau\) or \(V\ge\tau\). The \(BC\)-branch and \(M\ge BC\) case are already bounded at the endpoint. If \(F\le\tau\), the raw candidate count alone suffices.

The exact identities
\[
5F-2\alpha=5V_0-6B_1-B_2-3U,\qquad
2F-\alpha=3V_0-3B_1-B_2-3V
\tag{4}
\]
give respectively \(F-\tau\le2\alpha/5\) and \(F-\tau\le\alpha/2\). Thus in either branch \(2(F-\tau)\le\alpha\), so the power in (3) is at most \(A\).

For completeness, the polylogarithmic lower boundary is harmless. From \(V_0\ge\alpha+2B_1+\mu\), we have \(\alpha+\mu\le1/3\). If \(U\ge1/3\), combining \(6\alpha+2\mu\ge1\) with that inequality gives \(\alpha\ge1/12\). If \(V\ge1/3\), then \(3V-V_0=2\alpha-\mu\ge0\); also \(B_1+B_2=\alpha+3\mu\ge2/3\), giving \(\alpha\ge2/21\). Consequently \(A\) is a positive power of \(X\) throughout the live branches. The identity
\(\mu-\beta=2B_1+B_2-V_0+\gamma-\beta\ge0\)
also gives \(H\ge A\). Constant-factor adjustment of the prime-pool scale at \(P\asymp A\) does not change exponents.

By (1)–(3), both terms are then \(O_\varepsilon(X^{1/3+\varepsilon})\) in every live box. Summation over dyadic boxes (with an arbitrarily small epsilon allowance for logarithmic factors) proves the implication
\[
\text{uniform estimate (2) at scale (3)}
\quad\Longrightarrow\quad
C_3(X)\ll_\varepsilon X^{1/3+\varepsilon}.
\]

## 4. Status and meaning

The divisor bound, square-sieve reduction, exact identities, and endpoint probe-scale conditions have passed independent internal audit. The remaining hypothesis is explicitly a new signed mean-value estimate; neither the separate-modulus Weil bounds nor the existing affine lattice method proves it. No unconditional endpoint, new global exponent, or verified recursion follows at present. This criterion is a uniform target rather than an assumed numerical sequence.

