# B48：真实 rough reflected complements 的相对 parity equidistribution；条件 polynomial factor tuples 的 actual cofactor EVEN/ODD half-main（GRH）

2026-12-29｜接 [B46 near sqrt-log frequency and large bands](../../46-near-square-root-frequency/B46/B46-reparameterized-center-and-near-sqrt-log-frequency-GRH-zh.md)、[B47 signed short ramp](../../47-signed-short-ramp-parity/B47/B47-true-signed-short-ramp-parity-GRH-zh.md)、[B37 polynomial localization](../../37-localized-factor-geometry/B37/B37-polynomial-factor-localized-moments-GRH-zh.md)、B20/B23 real amplified comparison。本文不只给有号 ramp upper：对真正 n prime 所形成的 N−n **rough squarefree** complements，证明偶/奇个数的素因子两类各自有相同正 leading main，且允许条件若干 polynomial-size ordered prime markers 后，剩余 cofactor 的两种 parity 也各一半。其 rough depth 为 \(\exp(L^{1/2-\epsilon})\)，远强于 polylog sieve cutoff；仍不是 polynomial rough depth，不能据此声明恰4素因子、Chen prime+exact P2 或 Goldbach。真实 weighted parity-selective positive asymptotic 在 GRH 下，unsigned main 本身无条件。

## 1. 结论

N偶，L=log N, ℓ=log L, P=N−n，取固定 \(0<\epsilon≤1/4,\ s=1/2-\epsilon\)。允许 rough cutoff
\[
  z=e^{L^s}\quad \text{或更一般}\quad
  e^{L^{s_0}}≤z≤e^{L^s},\quad 0<s_0≤s\ {\rm fixed},\qquad
  R_z(P)=1_{p|P\Rightarrow p>z}.
\]
On unit P, equivalently P avoids p≤z,p∤N; proper prime powers n, P=1 等全域误差单列。定义可选 fixed tuple r≥0:
\[
 \mathcal D=\{u=p_1\cdots p_r:
 p_i\in[N^{a_i},N^{b_i}]\cap\mathbb P,\ p_i\nmid N\},
 \quad 0<a_i<b_i,\quad
 \sum b_i=B<1/2 .
\]
可取 pairwise disjoint 指数 boxes（使 primes distinct and unique labeled tuple），r=0 means u=1 only. 真正 polynomial markers >z 及全部 original bands for large N. \(\xi(u)\) 任意 nonnegative uniformly bounded weight（r fixed；可取 continuous fn of tuple exponents）；signed formula 对 bounded complex weights 亦成立。令
\[
 M(P)=\sum_{\substack{u∈\mathcal D\\u|P}}\xi(u),\quad
 a(p)=\frac{p-1}{p²-p-1},\ a(u)=\prod_{p|u}a(p),\quad
 C_\xi(N)=\sum_{u∈\mathcal D}\xi(u)a(u).
\]
每 P 的 tuple count ≤fixed constant，因为每 p≥\(N^{a_*},a_*=\min a_i>0\)，P≤N 最多 1/a_* 这样的 distinct primes。没有增长 τ(P) 因子；对 arbitrary ξ(u) 可作为 γ(h) 的 bounded multiplier。\(C_\xi(N)\ll_{\mathbf a,\mathbf b,r}1\) by Mertens reciprocal sums. For fixed continuous nonnegative \(\xi(\beta)\) on ordered boxes not identically zero,
\[
 C_\xi(N)\longrightarrow
 \int_{\prod [a_i,b_i]}\xi(\boldsymbol\beta)\prod_{i=1}^r\frac{d\beta_i}{\beta_i}>0 .
\]
Mertens for polynomial slices, a(p)=1/p+O(1/p²), p|N deletion ≤L/N^{a_*} harmless. r=0 \(\xi(1)=1,C_\xi=1\).

**定理。** Uniform arbitrary I⊂[1,N−1] integer interval, in stated z range, for some fixed \(\gamma_\epsilon>0\):
\[
 \begin{aligned}
 U_\xi(I,z)&:=\sum_{n∈I,(P,N)=1}\Lambda(n)\mu²(P)R_z(P)M(P)\\
 & = |I| A_0(N) C_\xi(N) \prod_{\substack{p≤z\\p\nmid N}}(1-a(p))
       +O_A(NL^{-A}) \\
 & = \frac{e^{-\gamma_E}|I|S(N)}{\log z}C_\xi(N)
       +o\!\left(\frac{NS(N)}{\log z}\right)
        \qquad\text{(unconditional)}, \tag{1}\\
 V_\xi(I,z)&:=\sum_{n∈I,(P,N)=1}\Lambda(n)\mu(P)R_z(P)M(P)
       \ll_\epsilon \frac{NS(N)}{\log z} L^{-\gamma_\epsilon}
         \qquad\text{(GRH)}. \tag{2}
 \end{aligned}
\]
\(A_0(N)=\prod_{p\nmid N}(1-1/[p(p-1)])\) as B31/B42. In first error arbitrary A choose fixed BV Bonferroni parameters accordingly, no GRH needed. \(\gamma_\epsilon=\epsilon/2\) safe for (2) via explicit parameters below. 
Actual cofactor parity-weighted masses:
\[
 \boxed{
 \sum_{\substack{n∈I,(P,N)=1\\\mu²(P)=1}}\Lambda(n)R_z(P)
       \sum_{\substack{u∈\mathcal D,u|P\\\mu(P/u)=\pm1}}\xi(u)
 = \frac{e^{-\gamma_E}|I|S(N)}{2\log z} C_\xi(N)
       +o(NS(N)/\log z).
 }\tag{3}
\]
Reason exact \(\mu(P/u)=(-1)^r\mu(P)\) on squarefree P (all u distinct prime product); each parity indicator \( [1\pm(-1)^r\mu(P)]/2\). This is relative asymptotic in macroscopic I and positive limiting Cξ; for short I **only absolute uniform error** o(NS/log z), not per-short relative. Replacing Λ(n) by log n on actual primes only changes N^{1/2+o(1)}, and unit restriction excludes only N^{o(1)} prime powers n. So (3) gives actual \( \asymp |I|S/(L\log z)\) positive count (or weighted tuple count) each parity on macroscopic central I. r=0 even gives actual rough composite with at least2 distinct factors; r≥1 even cofactor P/u≥\(N^{1-B}/L^C>1\) central has at least2, thus total Ω(P)≥r+2 with **specific parity**. r=2 gives even total Ω≥4 positive natural rough mass. Odd cofactor may be prime or odd ≥3 factors; not prime detection.

## 2. Unsigned actual ordinary BV and exact local constant

Use \(\mu²(P)=\sum_{j²|P}\mu(j)\), truncate j≤J_s=L^{B_j} with B_j sufficient. The rough indicator \(R_z(P)\) on unit P equals \(1_{(P,\Pi_z)=1}\), Π_z=∏_{p≤z,p∤N}p. Even Bonferroni degree m=2⌈C_m ℓ⌉ gives signed polynomial
\(B_m(P)=\sum_{v|P,v|\Pi_z,\omega(v)≤m}\mu(v)\),
pointwise adjacent error ≤sum over omitted v degree m+1. \(M(P)\) bounded fixed, Λ≤L, \(\mu²≤1\); actual weighted tail ≪\(N L^{O(1)}H_z^{m+1}/(m+1)!\) using \(\sum_{p|\Pi_z}1/p=H_z=O(\ell)\) and count \(P≤N,v|P\le N/v\). Choose C_m large ⇒ arbitrary log small. |B_m(P)|≤τ(P) when subsequently replacing μ² by truncated j; large j count weighted by \(\tau(P)\) via \(\sum_{P≤N,j²|P}\tau(P)\ll\tau(j²)NL/j²\) makes aggregate j-tail arbitrary log small for B_j large. 
All \(v≤z^m=\exp(O(\ell L^s))=N^{o(1)}\), their number also N^o. For fixed polynomial u, (u,v)=1 since p|u>z. lcm \(l=[u,v,j²]\)≤\(N^{B+o(1)}\) with B fixed <.5. All l⊥N; n≡N mod l reduced. Removing explicit unit condition from actual n leaves only prime powers p|N, N^o weighted by bounded tuple and τ moment, negligible. Ordinary maximal BV at this fixed power margin and arbitrary endpoints:
- Given l, u,v,j choices ≤τ(l)^3 (u uniquely labeled disjoint boxes); ξ bounded. weighted BV standard threshold \(\tau(l)^3≤L^C\); tail using trivial \(E(l)\ll NL/l\) and moments ∑τ(l)^6/l polylog, choose C large.
- Hence actual main
\[
 |I|\sum_{u∈\mathcal D}\xi(u)
       \sum_{v|\Pi_z,\omega(v)≤m}\mu(v)
       \sum_{j≤J_s,(j,N)=1}\mu(j)/\phi([u,v,j²]) .
\]
No individual p/u small error relative N/u asserted: this is **aggregate** BV.

For absolute j extension, squarefree u,v,j and u⊥v:
\[
 \frac1{\phi([u,v,j²])}=
 \frac{\phi((j,u))\phi((j,v))}
      {j\phi(j)\phi(u)\phi(v)}.
\]
For r fixed polynomial boxes,
\(\sum_{u∈\mathcal D}|\xi(u)|\phi((j,u))/\phi(u)\ll (1+\omega(j))^r\): for each box sum over p∤j of \(1/(p-1)\ll1\) by Mertens, p|j factor1; multiply. Also
\(\sum_{v|\Pi_z}\phi((j,v))/\phi(v)\le2^{\omega(j)} L^{O(1)}\) (finite Euler factors 1+1/(p-1) for p∤j, 2 for p|j). Thus all extended j absolute tail bounded by polylog times \(\sum_{j>J_s}\mu²(j) (1+\omega(j))^r 2^{\omega(j)}/(j\phi(j))\); converges with j^{1/2} Rankin and gives \(J_s^{-1/2}\) times fixed constant. B_j large arbitrary log error. Exact Euler for forced squarefree c=[u,v]:
\[
 \sum_{(j,N)=1}\frac{\mu(j)}{\phi([j²,c])}=A_0(N)a(c)=A_0a(u)a(v).
\]
Indeed at p∤N not dividing c, factor 1−1/[p(p−1)]; at p|c factor \(1/(p−1)-1/[p(p−1)]=1/p\); ratio a(p). Thus unsigned main \( |I| A_0 C_\xi(N)\sum_{\omega(v)≤m}\mu(v)a(v)\).
Extend v to full Euler product with factorial tail using \(\sum_{p≤z} a(p)=O(\ell)\), times \(C_\xi(N)\ll1\). Yields first line (1) unconditionally.
 
### exact e^-γ_E S ratio, uniform p|N

B31/B42 Euler \(H_N^a(0)=\prod_{p|N}(1-1/p)^{-1}\prod_{p\nmid N}(1-a(p))/(1-1/p)\), \(A_0 H_N^a=S(N)\). Consequently
\[
 A_0\prod_{p≤z,p\nmid N}(1-a(p))
 =\frac{S(N)\prod_{p≤z}(1-1/p)}
 {\displaystyle\prod_{p>z,p|N}(1-1/p)^{-1}
  \prod_{p>z,p\nmid N}\frac{1-a(p)}{1-1/p}}.
 \tag{4}
\]
First tail denominator \(1+O(L/z)\) because p|N,p>z ⇒ reciprocal sum ≤L/z and log factors likewise; second \(1+O(1/z)\) since ratio \(1+O(p^{-2})\) absolute, valid p>z→∞. This includes p|N>N^a or >z uniformly; no assumption N primorial. p=2 divides N, so a defined only p≥3 in relevant factors. Classical Mertens \(\prod_{p≤z}(1-1/p)=e^{-\gamma_E}/\log z(1+o(1))\) uniform z≥exp(L^{s0})→∞. Since \(\log z≤L^s\) and S≥const, error in (1) choose A large to be o(NS/log z). This proves exact local main.

## 3. Signed model and amplifier actual marked comparison

Choose new B46 admissible η=\epsilon/10, ϑ=.5−η/4,\(\kappa=\eta/16\), c large, r_band=\(\log c/\log(8c)\ge1-\epsilon/160\), δ=r_band(ϑ−κ). K0 fixed sufficient; all band primes ≤exp(L^ϑ)≪polynomial marker primes \(N^{a_i}\). z≤exp(L^s) within this envelope s<ϑ. True exact occupied-set support \(\mathcal U_\eta=\{\varpi(P)<K_0\}\). Work initially polylog central I, B20/B23 amplified comparison in B46 valid with these params.

### 3.1 exact marked factorization

For each T K0 selected bands use Lemma14/B21 \(a\in\mathcal A_T,\ a h=P,\rho_T(h)\) amplifier; all a-sum≤1, equality to marked indicator absent bad band-square primes. On squarefree P, \((a,h)=1\), µ(P)=µ(a)µ(h). Rough mask exactly \(R_z(ah)=R_z(a)R_z(h)\) (regardless gcd). Every tuple prime p_i is polynomially large >all a's primes, hence \(u|P\iff u|h\), M(P)=M(h) on this factorization. Thus signed target marked weights
\[
  \xi_T(a)=\mu(a)R_z(a)\quad\text{multiplicative per band prime and bounded1},\qquad
  \gamma(h)=\mu(h)R_z(h)M(h)\rho_T(h)
                   1_{(h,N)=1}
\]
bounded fixed constant (divide by that to apply B20, not cap depending N). Here ξ_T is auxiliary marked weight distinct from tuple weight ξ(u). If selected band lies below z, ξ_T simply zero on those primes, legitimate arbitrary bounded weights. Bad squared band primes count ≤N/f+N^o, actual µ(P)=0 but expanded h/a product potentially nonzero, so bound absolute ≤const L per P via \(\sum_a\rho_T(h)≤1\), times polyℓ T count; since f=exp L^κ error arbitrary log small. Thus actual amplified prime−Cramér difference on marked:
\(\sum_{P\notin\mathcal U_\eta,(P,N)=1}(\Lambda-\Lambda_w)(n)\mu(P)R_z(P)M(P)\ll_A NL^{-A}\).
No squarefree expansion in signed measure: µ(P) itself zero on nonsquarefree. This is genuine true prime comparison, not an assumption of parity independence.

### 3.2 signed Cramér full and Uη, deduplicated avoidance

Model \(\Lambda_w(n)=c_w\sum_{e_0|n,e_0|\Pi_w}\mu(e_0)\) on unit n with Π_w primes≤w excluding p|N, cutoff e0≤N^.01. To estimate full R_z or Uη∩R_z, expand exact occupied set indicator Uη into finite signed sum of avoidance conditions (B26), then multiply R_z; each union Π must be **deduplicated** (may overlap z), \(1_{(P,\Pi_1)=1}1_{(P,\Pi_2)=1}=1_{(P,\Pi_1\Pi_2)=1}\) with product over union. Such Π primes ≤exp(L^ϑ), all ⊥N. Again even Bonferroni m=O_A(ℓ); omission absolute weighted bounded M and c_w≪ℓ, integer count ≤N/v yields arbitrary log small factorial. v and #truncated v both \(N^{o(1)}\) since \(mL^\vartheta=o(L)\). If r=0 same with u=1. p|u all polynomial, v disjoint.

For fixed u∈D,v from expansion, set \(l=uv=[u,v]≤N^{B+o}\), P=l j. Squarefree requirement µ(P) implies µ(P)=µ(l)µ(j) on (j,l)=1. If gcd(e0,l)>1, e0|n=N−lj impossible since l⊥N; else j≡Nl^-1(e0) reduced, j⊥lN. Standard orthogonality modulo e0, insert \(\chi_{0,lN}\), GRH reciprocal L/Perron σ=.75 bound prefix intervals by \((N/l)^{3/4}N^{.01}\) B17/B46. Modulus≤e0 l N≤N^{1.01+B+o}<N^{1.51+o}, height polynomial. No extra φ multiplication: normalized character average. Weight µ(l)ξ(u) constant bounded. Therefore aggregate u contribution before e0,v at most
\[
 \sum_{u∈\mathcal D}(N/u)^{3/4}
 ≤\sum_{u≤N^B}(N/u)^{3/4}
 \ll N^{3/4+B/4}.
\]
e0 count≤N^.01, GRH small N^.01, v count N^o, c_w/polyℓ, total \(N^{.77+B/4+o}\) power-saving (B<.5 ⇒ exponent<.895). For r=0 B=0, same N^.77+o. This is actual **tuple aggregate** model power bound, not each tuple error multiplied by full N^B.
Large e0 tail before expanding v: if some e0>N^.01 divides n and Π_w, n huge w-smooth part, Rankin \(N L^{-A}\) any fixed A (B20). |B_m(P)|≤τ(P), M(P) bounded, total tail bound via c_wτ(n)τ(P) and fixed divisor-moment Hölder; never sum per-v log tails over N^o v. Thus both full and Uη signed Λ_w model \(O_A(NL^{-A})\), hence marked model similarly. Combining with §3.1:
\[
 \sum_{P\notin\mathcal U_\eta}\Lambda(n)\mu(P)R_z(P)M(P)\ll_A NL^{-A}.
 \tag{5}
\]
All params same for all I,z and bounded ξ. Actual endpoint \(n,P≤N/L^C\) can discard using Λ≤L, bounded tuple M, cost NL^{1-C}; proper powers and nonunit negligible.

## 4. True few-mark rough mass is relatively negligible

Although unmarked parity generally unknown, **this rough sparse mass has a relative gap** because selected bands extend past z. With new B46 parameters δ≈.5 and s=.5−ε, δ>s strictly, so already crude few-mark mass \(N L^{-\delta+o}\) times bounded M is \(o(NS/\log z)\) since \(\log z≤L^s\). Strengthen exponent via **high forbidden primes**:
For allowed config T′ (<K0 occupied), let Π^> contain all its forbidden primes >exp(L^s), hence disjoint from Π_z for every z in range. Ordinary harmonic \(\sum_{p|\Pi^>}1/p=\delta_>\ell+O(1)\), \(\delta_>=r_{\rm band}(\vartheta-s)=r_{\rm band}39\epsilon/40\) by periodic log bands, remove allowed <K0/large p|N O(1). Real n prime in central, P avoids both Π_z and Π^>. B28 elementary two-linear-form sieve with coefficient d=1 on P interval ≤N, first root \(N-P≡0\) for n prime, second \(P≡0\) for p in Π_z or Π^> (these p⊥N, p>2, roots distinct). Choose sieve primes≤N^.00125; all second-root primes N^o below it, nprime>N^.00125. Baseline single root factor \(\ll1/L\), second-root factor \(\prod_{p≤z,p\nmid N}(1-1/(p-1))\prod_{p|\Pi^>}(1-1/(p-1))\).
First product \(\ll S(N)/\log z\) by
\(\prod_{2<p≤z}(1-1/(p-1))=\prod_{2<p≤z}(1-1/p)\prod_{2<p≤z}(1-1/(p-1)^2)\) and deleting p|N factors yields ≤\(\prod_{p|N,p>2}(p-1)/(p-2)\) (positive), exactly S up to universal constant. High product \(\ll L^{-\delta_>}\).
B28 sieve therefore actual n prime **count** \(\ll NS/(L\log z)L^{-\delta_>}\), after Λ≤L, fixed M bound and all configs polyℓ:
\[
 \sum_{P∈\mathcal U_\eta(I)} \Lambda(n)R_z(P)|M(P)|
 \ll \frac{NS}{\log z}L^{-\delta_>+o(1)}.
 \tag{6}
\]
proper prime powers n count N^.5+o negligible and same endpoint bound. Since \(\delta_>=r_{\rm band}39\epsilon/40>.9\epsilon\), obtain \(O(NS/\log z\,L^{-\epsilon/2})\) after absorbing L^o. Importantly this **true positive upper** applies to all Uη parity signs, so no cancellation claim in it; relative to actual rough main it is small. Thus (5)+(6) prove (2), signed parity uniform. If tuple ξ complex use modulus count upper, same.

## 5. Consequences, genuine parity gain and limitation

For r=0 this is actual reflected \(\Lambda\)-weighted parity equidistribution among squarefree complements avoiding primes up to \(\exp(L^{1/2-\epsilon})\), each parity mass \((e^{-\gamma_E}/2)|I|S/\log z\) on central macro I. This strongly contrasts with pure parity models at a **smaller** rough cutoff: true prime correlation under GRH is now balanced at quantified almost-prime depth. It does not rule out no prime P, because odd cofactor sector may consist entirely of ≥3 factors and even sector ≥2. Not an unconditional Chen parity result.
For r polynomial tuple, both actual parity masses of remaining rough cofactor at same main scale: e.g. r=2 specified disjoint polynomial factors in boxes with b1+b2<.5, even cofactor yields true Ω(P) even ≥4, at a leading \(NS/\log z\) log-scale weighted mass; odd cofactor gives odd Ω(P)≥3. This is actual parity-specific strengthening of B37/B38 localized **unsigned** constraints (those different cutoff/weights not assumed interchangeable); doesn't force exactly Ω=4 because rough z still subpower and there is no upper constant bound on Ω(P/u). With B46 frequencies, genuine positive parity mass now available for new geometric tests; to force actual Goldbach would need reach polynomial roughness \(z>N^{1/3}\) with adequate cofactor parity (or stronger other correlation). Neither B20 bands up to exp(L^.5) nor B48 relative mass proof extends to that range. No claim of new priority or full solution.

## 6. finite arithmetic

[verify-B48.mjs](verify-B48.mjs), [verification.json](verification.json): actual V8 exact 16 local squarefree/rough Euler arithmetic checks (8 primes) and 91 cofactor parity checks. This finite algebra does not prove BV/GRH asymptotic or primality correlations; no Lean run by this branch.
