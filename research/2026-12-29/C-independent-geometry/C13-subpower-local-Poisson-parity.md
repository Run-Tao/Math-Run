# C13. Local Poisson counts, independently of complement parity, in the subpower regime

**Status and dependencies.** The unsigned theorem is unconditional. The signed extension depends on the *manuscript's* GRH amplified prime-vs-Cramér comparison at the moving reflection N−p (B19/B20/B23 with B46 parameters), through the proof of B48. This note does not independently prove those analytic inputs; a fixed-shift correlation theorem alone is not a substitute. See B48, commit e4e1d28af3390e37ee7e367ae58f224e3c2c7e2f, especially §§2–4. This is a finite-dimensional law on a specified sparse support, not a Poisson law for all prime factors of all integers.

Fix \(0<\epsilon\le1/4,\ s=1/2-\epsilon,\ L=\log N,\ z=\exp(L^s)\), with N even. Let I be a macroscopic interval in \([cN,(1-c)N]\) of length at least c'N for fixed c,c'>0. Fix finitely many disjoint bands
\[
 \mathcal S_i=\{z^{a_i}<\ell\le z^{b_i}:\ell\text{ prime},\ \ell\nmid N\},\quad
 0<a_i<b_i\le1,\quad \lambda_i=\log(b_i/a_i)>0.
\]
Write S for their union. Select actual p prime in I for which \(P=N-p\) is squarefree, coprime to N, and **every** prime divisor ≤z is in S. On this population under the uniform distribution on the selected true primes,
\[
 (\omega_{\mathcal S_1}(P),\ldots,\omega_{\mathcal S_t}(P),\mu(P))
 \ \overset{\rm TV}{\longrightarrow}\
 \bigotimes_{i=1}^t {\rm Pois}(\lambda_i)\ \otimes\ {\rm Unif}\{-1,+1\}.
\]
In particular, *every* fixed count vector and either parity occurs with the indicated positive relative mass. The same result holds for log-p weighting. The actual count of the full population is asymptotic to
\[
 |I|e^{-\gamma_E}\mathfrak S(N)\exp(\textstyle\sum_i\lambda_i)/(L\log z)
\]
with B48's singular series normalization. Factor **positions** as a continuum process are not claimed to converge in TV. At fixed polynomial cutoffs one should not even expect equally frequent parities; cf. C14.

### 1. Uniform complex local weights: unconditional unsigned law
For \(|w_i|=1\) define the multiplicative weight \(f_{\mathbf w}(P)\) to be zero if P contains a forbidden prime ≤z, otherwise \(\prod_i w_i^{\omega_{\mathcal S_i}(P)}\) on the unit support. It has the exact expansion
\[
 f_{\mathbf w}(P)=\sum_{\substack{v\mid P\\v\mid\Pi_z}}g(v),\qquad
 g(\ell)=-1\ \text{off S},\quad g(\ell)=w_i-1\ \text{on }\mathcal S_i,
\]
with \(g(v)=\prod_{\ell\mid v}g(\ell)\), \(\Pi_z=\prod_{\ell\le z,\,\ell\nmid N}\ell\). All following unsigned estimates also work with every \(w_i=2\). In both cases \(|g(v)|\le2^{\omega(v)}\). With \(m=\lceil C_A\log L\rceil\), deleting terms with \(\omega(v)>m\) in the true \(\Lambda(n)\mu^2(P)\) sum has absolute cost
\[
 \ll NL\sum_{j>m}\frac{(2\sum_{\ell\le z}1/\ell)^j}{j!}\ll_A NL^{-A},
\]
by counting integer multiples and choosing sufficiently large \(C_A\). The retained absolute value is at most \(3^{\omega(P)}\le\tau(P)^2\). Proper prime powers n, or actual n sharing a divisor with N, cost \(N^{1/2+o(1)}\) even for weights \(w_i=2\). The true logarithmic weight can therefore be used throughout.

B48 §2 with no polynomial markers applies with these coefficients: truncate the squarefree expansion \(j^2\mid P\) at \(j\le L^{C'_A}\), using the \(\tau(P)^2\) majorant and usual fixed divisor moments to bound the weighted tail. More explicitly the error summed over \(j>J\) is \(\ll NL^{O(1)}\sum_{j>J}\tau(j^2)^2/j^2\). All resulting moduli \([v,j^2]\le z^m L^{2C'_A}=N^{o(1)}\); weights for a modulus are bounded by a fixed power of its divisor function, allowing ordinary maximal BV with the customary divisor-weight split. Extending the Euler sum in j absolutely uses \(\sum_{v\mid\Pi_z}|g(v)|\phi((j,v))/\phi(v)\ll3^{\omega(j)}L^{O(1)}\). Extending the final v sum uses the same factorial tail with \(a(\ell)=(\ell-1)/(\ell^2-\ell-1)=1/\ell+O(1/\ell^2)\). B48's elementary squarefree Euler computation then gives, uniformly in the phases,
\[
 U(\mathbf w)=|I|B_N\prod_i\prod_{\ell\in\mathcal S_i}(1+h_\ell w_i)+O_A(NL^{-A}),
 \qquad h_\ell=\frac{a(\ell)}{1-a(\ell)}=\frac{\ell-1}{\ell(\ell-2)},\quad
 B_N=A_0(N)\prod_{\ell\le z,\ell\nmid N}(1-a(\ell)).
\]
Here \(A_0(N)=\prod_{\ell\nmid N}(1-1/[\ell(\ell-1)])\) and \(B_N\sim e^{-\gamma_E}\mathfrak S(N)/\log z\), uniformly in even N by the Euler identity in B48 §2. Since N is even, no denominator \(\ell-2\) at \(\ell=2\) arises. For every fixed A the product over each band is \(\exp(\lambda_i w_i)+O_A(L^{-A})\), uniformly on the unit circles and at w=2: \(\sum_{\ell\in\mathcal S_i}h_\ell=\lambda_i+O_A(L^{-A})\) by classical PNT with error and partial summation at \(z^{a_i}\), contributions of primes dividing N \(O(L/z^{a_i})\); and the square error is \(O(z^{-a_i})\).

### 2. Signed law: what changes in B48
The claim needed for all \(|w_i|=1\) is
\[
 |V(\mathbf w)|:=|\sum_{n\in I,(P,N)=1}\Lambda(n)\mu(P)f_{\mathbf w}(P)|
 \ll_\epsilon N\mathfrak S(N)(\log z)^{-1}L^{-\epsilon/2}.
\]
Here is the explicit modified use of B48, rather than deriving this incorrectly from the unweighted half-main alone.

* For a marked amplified \(P=ah\) with coprime factors, use \(\xi(a)=\mu(a)f_{\mathbf w}(a)\), which is a product of bounded phases over selected primes, and \(\gamma(h)=\mu(h)f_{\mathbf w}(h)\rho_T(h)1_{(h,N)=1}\). The weights have magnitude at most one. Overlap of S with amplifier bands causes no problem: the factorization is within the **actual** marked cells, before any averaging. If a band prime occurs twice, use B48's bad-square bound \(\ll NL^{O(1)}/\exp(L^\kappa)\), summed over all such bounded amplifier factors. Thus the marked actual–model comparison is \(O_A(NL^{-A})\) by B20/B23/B46 under the stated input.
* Signed Cramér full and few-mark model: expand B48's occupied-set condition as the same short linear combination of products of avoidance masks. Combine each such mask with \(f_{\mathbf w}\), prime by prime: banned in either mask means local weight **zero**, regardless of a band marker in the other; allowed on \(\mathcal S_i\) means weight \(w_i\); all others neutral. Expand the resulting union only once using coefficients g as above. All involved primes \(\le\exp(L^\vartheta)\), \(\sum1/\ell=O(\log L)\); truncate total degree m at \(O_A(\log L)\). Cramér weights before truncation are pointwise \(O(L^{O(1)})\), and the number of occupied-set expansions is \((\log L)^{O(1)}\) as in B48 §3.2, so the absolute factorial bound still yields arbitrary log savings. Convert the Cramér prime model to its truncated progression expansion \(e_0\le N^{.01}\) only *after* this aggregate truncation; the large-\(e_0\) loss is bounded by the same smooth tail, with \(\tau(P)^2\) in place of \(\tau(P)\), using Hölder/divisor moments as in B48. Now all v have \(v\le\exp(O_A(L^\vartheta\log L))=N^{o(1)}\) and \(|g(v)|\le2^m=L^{O_A(1)}\). For fixed v,e₀ the twisted μ estimate from B48 §3.2 therefore gives \((N/v)^{3/4}N^{.01}\); summing the \(N^{.01}\) e₀'s and \(N^{o(1)}\) v's yields \(N^{.77+o(1)}\) total. No \(N^{o(1)}\) multiplicity is applied to an error known only to arbitrary log saving.
* True few-mark support uses \(|f_{\mathbf w}|\le1_{P\text{ avoids }\Pi_z\setminus S}\). The high forbidden primes in B48 §4 are all above z, hence their fixed log-power gain \(L^{-\delta_>+o(1)}\) is untouched. In the true upper sieve the low avoidance Euler product differs from B48 by at most \(\prod_{\ell\in S}(1-1/(\ell-1))^{-1}=O_{\mathcal S}(1)\), since its logarithm is bounded by the fixed sum of the band harmonic masses. This proves the asserted relative saving just as in B48 §4.
* Proper prime powers can again be dropped. All estimates are uniform in finitely many unit phases.

### 3. Finite count vector, joint parity and a two-sign ramp application
Obtain the log-weighted generating function for each parity by \((U(\mathbf w)\pm V(\mathbf w))/2\). At \(\mathbf w=\mathbf1\), the full population has mass \((1+o(1))|I|B_N\exp(\sum\lambda_i)\). After normalizing by this full mass the Fourier coefficient for vector \(\mathbf k\in\mathbb Z_{\ge0}^t\) and either sign differs from
\(\tfrac12\prod_i e^{-\lambda_i}\lambda_i^{k_i}/k_i!\) by \(O(L^{-\epsilon/2})\), uniformly in \(\mathbf k\), using the unit-torus inversion formula and the estimates with exact \(B_N\). This normalization does not require a power error in the Mertens expression for \(B_N\). For TV restrict \(\sum k_i\le2\log L\): \(O((\log L+1)^t)\) coefficients. Both the true and limiting tail probabilities are \(O(2^{-2\log L})\) by Markov with w=2 from §1. Hence TV error \(O(L^{-\epsilon/3})\) for all sufficiently large N at fixed parameters. On I, \(\log p=L+O_c(1)\), so unweighted sampling changes the normalized law in TV by O(1/L).

For a concrete consequence let \(F_t(P)=\sum_{d\mid P}\mu(d)(t-\log d)_+\), \(T=\log z\). For each fixed \(Z\ge2\), each \(\sigma,\tau\in\{+1,-1\}\), actual p in I with
\[
   \sigma F_{T/16}(P)\ge ZT,\qquad \mu(P)=\tau,\qquad \mu^2(P)=1
\]
number at least \(c\exp[-C\log(2Z)\log\log(3Z)]\,|I|\mathfrak S(N)/(L\log z)\) once N is sufficiently large depending on Z and the fixed parameters. Indeed use one allowed band of prime factors around \(z^a\), exactly k of them, no other factors ≤z. Write \(k=2j+1,\ a=(1/16)/(j+1/4)\), allow relative halfwidth \(1/(100k)\) in the exponent. Below \(T/16\) the divisor subsets are exactly those with ≤j markers. C11's elementary formula equals
\[
 \frac{F_{T/16}(P)}T=(-1)^j\binom{k-1}{j}
   \left[\frac1{16}-\frac{j}{k-1}\sum_{\ell\in S\cap\{p:p\mid P\}}\frac{\log\ell}{T}\right].
\]
The bracket is within \(a/200\) of \(-a/4\); choose the appropriate k mod 4 and k=O(log(2Z)) so the magnitude exceeds Z. Here \(\lambda\asymp1/k\), and the *unconditional* local-count coefficient (relative to \(|I|B_N\)) equals \(\lambda^k/k!\ge e^{-Ck\log(2k)}\), half of it on each parity by §2. All choices are made at fixed Z before sending N to infinity. This does not cap the number of factors above z and cannot show Goldbach.
