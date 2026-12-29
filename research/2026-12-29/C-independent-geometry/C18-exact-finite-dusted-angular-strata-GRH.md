# C18. A genuine fixed-target angular law on an exactly finite, subpower-dusted boundary stratum

**Conditional input.** This is a corollary of the *manuscript's* B19/B20 reflected, unit, amplified true-prime–Cramér comparison under Dirichlet GRH, not an independently published reflected correlation theorem. All other steps are proved below under GRH. A fixed-shift correlation result alone does not give the required moving shift −N. No priority claim. Unlike C17's bulk marker assertion, this reaches the actual rare NS/L **log-weighted** scale and fixes the *exact* number of prime factors, but necessarily carries K extra small prime factors.

Take any fixed central interval \(I\subset[cN,(1-c)N]\) of length \(\ge c'N\) (endpoints may depend on the even N), and L=log N. Fix k≥1 and a point \(0<x_1^*<\cdots<x_k^*\) with \(\sum x_i^*=1\) if k≥2. For k=1 use the atom \(x_1^*=1\). Given any fixed D>0 let \(B_N\) be the patch of the ordered simplex defined by \(|x_i-x_i^*|\le L^{-D}\) for 1≤i<k (k=1: the whole single atom). Write \(d\mu_k=dx_1\cdots dx_{k-1}/\prod_i x_i\) in this ordered simplex, \(\mu_1=1\), so \(\mu_k(B_N)\asymp_{k,x^*}L^{-D(k-1)}\). Fixed boxes whose closure is compact in the strict chamber also work.

Choose a fixed target precision \(A>D(k-1)+5\) in B20. Choose admissible B20/B19 parameters/bands accordingly, in particular \(K=K_0(A,\ldots)\) fixed split amplifier bands \(\mathcal B_1,\ldots,\mathcal B_K\), with all their primes prime to N, lower bound ≥\(\exp(L^\kappa)\), upper bound ≤\(\exp(L^\vartheta)\) for \(0<\kappa<\vartheta,\ 2\vartheta+3\kappa<1\) (or any admissible separated B46 choice). Each \(V_i=\sum_{\ell\in\mathcal B_i}1/\ell\asymp1\). Constants may depend on these fixed choices; K is not claimed to be one, or optimized. Choose \(w=L^{B_*}\) within B20's allowed range, with \(B_*>2\) as large as its input needs. Every band prime exceeds w once N is large.

For \(p\in I\) prime set \(P=N-p\). Require that P have exactly \(K+k\) **distinct** prime factors, with precisely one \(r_i\in\mathcal B_i\) from each band and remaining primes \(q_1<\cdots<q_k\); set \(a=\prod r_i,\ h=\prod q_j,\ x_j=\log q_j/\log h\). Require \((P,N)=1,\ x\in B_N\) and \(q_1\ge N^b\) with \(b>0\) a fixed number smaller than \(\min_i x_i^*/2\). For k=1 take e.g. b=1/3. The lower bound is redundant on a genuinely central product of the specified shape for large N but makes the decomposition unambiguous. Then
\[
 \sum_{\text{these actual }p}\log p
 = (1+o(1))\, |I|\frac{\mathfrak S(N)}{L}
          \left(\prod_{i=1}^K V_i\right)\mu_k(B_N).
 \tag{1}
\]
The unweighted count is (1) divided by L with relative \(1+O(1/L)\). Shrinking dust windows are **not** required. K can depend on the requested polynomial logarithmic resolution D, hence (1) does not claim a single fixed K working for all D simultaneously. For fixed angular boxes, the population size is \(\asymp N\mathfrak S(N)/L^2\).

Examples: k=1 forces exactly one genuine prime of size \(N^{1-o(1)}\) plus exactly K small dust primes. For k=3, any fixed strictly ordered balanced shape (e.g. .30,.33,.37) is realized, including a specified pair whose exponent sum is .63 or .70. The sum-1 coordinates are normalized by log h, so remain accurately localized even at a resolution finer than \(\log a/L\).

### 1. B20 applies directly, before erasing any occupancy configurations
Set \(\mathcal A=\{\prod_{i=1}^K r_i:r_i\in\mathcal B_i\}\) without harmonic weights in the count. Let \(\gamma(h)\) be the indicator of a product of **exactly** k distinct macroscopic primes with these ordered normalized coordinates and coprime to N, with \(\gamma=0\) otherwise. This is a bounded arbitrary cofactor weight, even when the test/patch depends on N. Put
\[
 F(P)=\sum_{ah=P,\,a\in\mathcal A}\gamma(h).
\]
There is at most one contributing factorization: the k macroscopic factors exceed every band prime and a has exactly one factor in each disjoint band. Thus F is the indicator of the required event on \(P\in N-I\), and \((n,N)=1\) on its support when \(n=N-P\). With per-band weight \(\xi(r)=1\), **B20's own theorem**, not merely its aggregate unmarked-error bound, gives
\[
 \sum_{n\in I}\Lambda(n) F(N-n)
  =\sum_{n\in I}\Lambda_w(n)F(N-n)+O_A(NL^{-A}),
 \quad \Lambda_w(n)=c_w1_{(n,\prod_{\ell\le w}\ell)=1},
 \quad c_w=\prod_{\ell\le w}(1-1/\ell)^{-1}.
 \tag{2}
\]
Replacing genuine-prime Λ by \((\log n)1_{\mathbb P}(n)\) costs \(O(\sqrt N L^2)\). Crucially, no relatively crude bound for a *few-occupied-band* leftover appears here: we only need the original amplified count.

### 2. The model density on a shrinking angular patch
We justify its evaluation at accuracy \(o(N\mathfrak S\mu_k(B_N)/L)\) — not just with an o(N) estimate. All a comprise K fixed subpower primes, so \(\log a\le K L^\vartheta=o(L),\ \#\mathcal A=N^{o(1)}\), and \(\sum_a1/a=\prod V_i\asymp_K1\). On support the macro q's avoid **all** primes ≤w, and a is also prime to those primes. In expanding the presieve indicator it suffices to use
\(\Pi=\prod_{\ell\le w,\;\ell\nmid N}\ell\).
For \(\ell\le w,\ \ell\mid N\), the true unit \(P\) makes \(n=N-P\not\equiv0(\ell)\); in fact the macro/micro factor bounds ensure this already for \(\ell\le w\). Thus c_w is unchanged (it includes all primes).

Truncate the coefficient sum \(\sum_{e\mid n,\ e\mid\Pi}\mu(e)\) at \(\omega(e)\le m=\lceil C_A\log L\rceil\). The model sum over all n has absolute omitted error \(\le c_w N\sum_{j>m}(\sum_{\ell\le w}1/\ell)^j/j!\ll_A NL^{-A}\), using \(0\le F\le1\) and integer multiples. The retained e have size and number ≤\(\exp(O_A((\log L)^2))=N^{o(1)}\). For each e and a, the congruence on h is simply \(h\equiv N a^{-1}(e)\), a single reduced class.

Here are uniform finite-box details for the angular interval shrinking with N. Mesh every macro factor on \([N^b,2N]\) in multiplicative intervals of ratio \(1+\tau,\ \tau=L^{-T}\), where T is a fixed large constant in terms of D,k. The number of cells in k variables is \(L^{O_{T,k}(1)}\). For each a take an inner union contained in, and an outer union covering, the real support \(h\in (N-I)/a,\ x\in B_N\). Because normalized coordinates have fixed separation, all intervals in a contributing cell are disjoint for large N; real point order coincides with the labels, so there is no k! multiplier or repeated-root ambiguity. For k=1 just use the radial restriction. Only cells with product of upper endpoints ≤\(2N/a\) need occur. Across a nonempty cell \(|\Delta \log h|\ll_k\tau,\ |\Delta x_i|\ll_{k,b}\tau/L\); the macro lower bound \(N^b\) stays inactive near all angular patches for large N.

For each such cell of sides \([Y_i,(1+\tau)Y_i]\), count ordered prime tuples whose product is \(N a^{-1}\pmod e\). Character orthogonality and GRH for every nonprincipal character mod e show the nonprincipal error is
\[
 O_k\!\left(\sqrt{\prod_i Y_i}\,L^{O(k)}\right)\ll_k\sqrt{N/a}\,L^{O(k)}.
\]
Indeed each one-dimensional nonprincipal prime sum is \(O(\sqrt{Y_i}L^{O(1)})\) by endpoint subtraction and partial summation; no primes in these macro intervals divide e. There is no factor φ(e) after the normalized character sum. The total over all a,e,cells is \(N^{1/2+o(1)}\). To impose \(q_i\nmid N\), one may first include them in both the true and model counts: the number of actual central n with \(r\mid N,\ r\ge N^b,\ r\mid N-n\) is \(O(N^{1-b}L)\), after multiplying c_w still power-saving. Equivalently exclude each such prime from the cell character sums, costing at most \(O(L)\) per dimension in the nonprincipal bound and a power-negligible fraction in the principal prime measures. All band factors already avoid N. Both inner and outer models remain positive for the bracketing.

The principal term of a cell is \(1/\varphi(e)\) times its product of ordinary prime counts. Uniform ordinary PNT on the above intervals gives relative \(1+O_M(L^{-M})\) to \(\prod_i\int_{Y_i}^{(1+\tau)Y_i}dt_i/\log t_i\) for any fixed M. These relative errors are harmless in the presieve expansion, since \(\sum_{e\mid\Pi}1/\varphi(e)\ll\log(2w)\) and \(c_w\ll\log(2w)\). The sum of integrals on the outer cells is \(O_{k,b}(N/a)\); much sharper bounds follow immediately below. Extend the e coefficient to its full Euler product with a second factorial tail using \(\sum_{\ell\le w}1/(\ell-1)=O(\log\log(3w))\). Its constant is
\[
 c_w\prod_{\ell\le w,\;\ell\nmid N}\!\!\left(1-\frac1{\ell-1}\right)
 =\mathfrak S(N)(1+O(L/w))
\]
uniformly for even N: factors at \(\ell\mid N\) are \((1-1/\ell)^{-1}\); elsewhere (odd \(\ell\)) they are \(1-1/(\ell-1)^2\); omitted divisors \(\ell\mid N,\ell>w\) contribute \(O(L/w)\) in logarithm and the other tail \(O(1/w)\). In particular the Euler multiplier is the same for every a and cell.

For the actual integrals, put \(h=\prod t_i,\ x_i=\log t_i/\log h\). The product measure becomes **exactly**
\[
 \prod_i dt_i/\log t_i=\frac{dh}{\log h}\,\frac{dx_1\cdots dx_{k-1}}{\prod_i x_i}.
\]
Hence the unrounded support has mass
\[
 \mu_k(B_N)\int_{(N-I)/a}\frac{dh}{\log h}
   =(1+o(1))\mu_k(B_N)\frac{|I|}{aL}
\]
uniformly in a, since \(\log h=L+O(KL^\vartheta+1)\). For either union the radial endpoint perturbation \(O(\tau N/a)\) costs relative \(O_{c',k}(\tau)\). The patch shape expands/contracts by \(O(\tau/L)\) per coordinate, a relative \(O_{k,b}((\tau/L)L^D)\) change in its mass, since \(\prod x_i^{-1}\) is bounded and bounded away from zero here. Pick \(T>D+2\) and sum \(1/a\). Consequently both inner and outer models have the same main in (1). This argument evaluates the unions first with the *single positive* truncated Euler main, and controls analytic errors with explicit log/power headroom; it does not try to use signed monotonicity on individual e terms. Combining with (2) proves (1).

### 3. Why this new angle information does not already select the pure prime
There really are finite, genuine P with the specified macroscopic exponents at fixed N, with polynomially fine angular resolution if desired. But the multiplier a is not 1: all observations in this theorem have K small factors. If \(F_t(P)=\sum_{d\mid P}\mu(d)(t-\log d)_+\), then at any t
\[
 |F_t(P)|=|F_t(P/r_1)-F_{t-\log r_1}(P/r_1)|
       \le 2^{K+k-1}\log r_1=o(L)
\]
on these fixed-rank strata. Thus the actual raw normalized centered ramp is asymptotically blind to these samples even when the *deflated* cofactor \(h\)'s centered ramp is nonzero. The missing step is a justified transfer between a product of K subpower primes and the **undusted** slice a=1 at the NS/L scale; almost all small-amplifier comparisons provide no such extrapolation. No statement here gives a binary Goldbach pair for this prescribed N.
