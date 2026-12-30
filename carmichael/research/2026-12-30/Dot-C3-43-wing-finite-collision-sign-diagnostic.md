# Dot-C3-43 — Finite diagnostics at the new sparse boundary

30 December 2026. Reproducible finite integer calculations, independently reviewed. These results are **not** an asymptotic estimate, a proof of a positive \(\eta\), or a count of Carmichael numbers.

## Enumerated set

Take \(A=T^4,B=C=T^5,M=T^7,H=T^6,K=T^3\). Enumerate integers \(a\in[A,2A),k\in[K,2K),h\in[H,2H)\) with \(m=ak-h\in[M,2M)\). Put \(t=1+a^2k\). Since \((a,t)=1\), any solution of \(h\mid ts+a\) has \((h,t)=1\); form the residue \(s\equiv-a\bar t\bmod h\) and enumerate \(s\in[2B,4B)\) in that class. Form \(q=(ts+a)/h-as\), retaining \(q\in[B^2,4B^2)\), \((a,q)=(s,q)=1\) and \(\Delta=s^2-4q>0\).

The resulting \(W\) is a finite positive-discriminant relaxed sample in one specified family of dyadic intervals, not an enumeration of all normalized solutions up to a sharp cutoff \(X\). At a positive perfect-square discriminant \(j^2\), reconstruct \(b=(s-j)/2,c=(s+j)/2\) when integral. The full-box column further requires \(B\le b<c<2B\), \(a<b\), and pairwise coprimality. **It does not test primality of \(am+1,bm+1,cm+1\).** In particular the full-box count is not a Carmichael count.

Record the multiplicity \(w(D)=\#\{\Delta=D\}\) in the restricted finite sample, its exact distinct-energy \(\sum_D w(D)^2\), and the number of squares.

| \(T\) | raw \(W\) | distinct \(D\) | max \(w(D)\) | \(\sum w^2\) | squares | full-box tuples (no primality) |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 42 | 42 | 1 | 42 | 2 | 0 |
| 3 | 8,746 | 8,395 | 5 | 9,496 | 27 | 5 |
| 4 | 272,629 | 251,615 | 5 | 317,913 | 199 | 59 |
| 5 | 3,874,777 | 3,437,833 | 7 | 4,854,467 | 1,033 | 382 |

The ratio \(\sum w^2/(M^2C)\) in these four particular samples is approximately \(8.01\cdot10^{-5},8.17\cdot10^{-6},1.16\cdot10^{-6},2.55\cdot10^{-7}\). The observed collision energy is relatively small, but four finite samples cannot justify a uniform exponent.

## Signed character diagnostic

For each \(P\) below, form the finite probe pool of odd primes \([P,2P)\). A row contributes \(\chi_p(\Delta)\) at \(p\), except that we set it to zero when \(p\mid h\) (equivalently use \(\chi_p(h^2\Delta)\)). For distinct probes form the integer off-diagonal signed sum and take its absolute value, averaging these absolute values over the unordered pairs. The numerical values of the means and normalized means in the table are rounded displays of exact integer-pair statistics.

| \(T\) | \(P\) | number of probes | mean absolute sum | maximum absolute sum | mean / \(W\) |
|---:|---:|---:|---:|---:|---:|
| 2 | 4 | 2 | 4 | 4 | 0.0952381 |
| 2 | 8 | 2 | 1 | 1 | 0.0238095 |
| 2 | 16 | 5 | 3.4 | 6 | 0.0809524 |
| 3 | 9 | 3 | 30.3333 | 48 | 0.00346825 |
| 3 | 27 | 7 | 63.8095 | 196 | 0.00729585 |
| 3 | 81 | 15 | 69.4571 | 377 | 0.00794159 |
| 4 | 16 | 5 | 434.6 | 749 | 0.00159411 |
| 4 | 64 | 13 | 396.474 | 1,568 | 0.00145426 |
| 4 | 256 | 43 | 401.282 | 1,954 | 0.00147190 |
| 5 | 25 | 6 | 1,658.27 | 4,418 | 0.000427964 |
| 5 | 125 | 23 | 1,693.27 | 8,095 | 0.000436998 |

At \(T=5\), \(\sqrt{W}\approx1968\); the observed means are comparable in numerical scale. This is a finite diagnostic compatible with substantial cancellation, not statistical independence, an asymptotic signed estimate, or the uniform hypothesis of [C3-40](Dot-C3-40-wing-parametric-extended-transfer.md). The sample uses restricted cutoffs and only positive discriminants.

## Reproduction and review

Compile [C3-Wing-Finite-Diagnostic.cpp](C3-Wing-Finite-Diagnostic.cpp) with a C++17 compiler:
```sh
g++ -O3 -std=c++17 C3-Wing-Finite-Diagnostic.cpp -o wing
./wing 2
./wing 3
./wing 4
./wing 5 125
```
The optional second argument caps the maximum tested \(P\), not the enumerated integer set. The last run used about 78 seconds in the current cloud environment. No use is made of files or network data.

The inversion progression, all bounds and gcd filters, square reconstruction, and Legendre-symbol aggregation were independently audited. A separate brute-force loop fixing \(a,k,s\) and testing every \(h\) in the interval reproduced the \(T=2\) counts; another direct symmetric-congruence enumeration reproduced the \(T=2,3\) full-box counts. Root reran all four samples after adding exact sorted-multiplicity energy counting. The T=2,3 energy values were independently reproduced using a separate Python Counter implementation and built-in modular inversion. These tests validate only this finite enumeration and its statistics; they are not a proof of the desired infinite estimate.
