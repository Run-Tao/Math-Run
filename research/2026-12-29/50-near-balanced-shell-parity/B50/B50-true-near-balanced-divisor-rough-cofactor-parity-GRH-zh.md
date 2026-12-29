# B50：真实 near-balanced divisor shells 的 rough cofactor 相对 parity equidistribution，包括 p≈√N/L^D 的临界层

2026-12-29｜接 [B48 actual conditional cofactor half-main](../../48-rough-parity-half-main/B48/B48-true-rough-and-localized-cofactor-parity-GRH-zh.md)、B10/B22 真实高 prime 导子层、B46 actual center。这次不要求 marker tuple 的 exponents 总上界是固定 \(B<1/2\)，而允许其 product **逼近 sqrt N 的真实 BV 边界**：\(u\le\sqrt N e^{-g_N}\), \(g_N=o(L)\)，g_N 甚至可为 O(log L)。Unsigned rough count 使用真正 dimension-one sieve fundamental lemma on aggregate conditional cofactor h=P/u，而非把 B48 的 Bonferroni 固定幂余量偷换到临界；signed parity 用 amplified actual compare + GRH model + **固定 u 真 sieve** 的相对少标记上界，按 intended near-shell main 而非全体 N-scale rough mass支付。这样在真实 balanced d 的明确窗口内得到正 even/odd cofactor 各半；不宣称 D1 在所有这些 even cofactors 上有固定符号，不保证恰四个素因子或 Goldbach。

## 1. Main theorem family

N偶，L=log N, ℓ=log L, \(P=N-n\)。I 任意整数区间。固定 r≥1，所有 marker tuples \(u=p_1\cdots p_r\) 的 p_i 是 distinct primes、p_i⊥N，且每 p_i≥\(N^{a_*}\)，\(a_*>0\) fixed；可取 disjoint labeled polynomial exponent boxes，或直接无序 distinct u 每个只计一次。族 \(\mathcal D_N\) 允许依赖 N 的任意条件（near-product shells, ξ geometry 等），唯一 size 要求
\[
   u≤\sqrt N e^{-g_N},\qquad
   g_N=o(L),\quad g_N≥C_0\ell,
\]
其中 C0 稍后选大以留普通 BV margin。非负 uniformly bounded ξ(u); define
\[
 M(P)=\sum_{\substack{u∈\mathcal D_N\\u|P}}\xi(u),\qquad
 H_N=\sum_{u∈\mathcal D_N}\frac{\xi(u)}{\phi(u)}.
\]
r fixed, each actual P≤N has ≤1/a_* marker primes and hence uniformly bounded M(P); u tuple ordering deduplicated via distinct boxes, no repeated factor count error. Assume \(H_N\ge L^{-C_H}\) for some fixed C_H (normal finite shell main; if no such lower bound only absolute error remains).
Rough cutoff \(z\) satisfies fixed \(b>3,\ 0<s<1/2\),
\[
   L^b≤ z≤ \exp(L^s),\qquad z< \exp(g_N/2),
\qquad D_s=\exp(g_N/2),\quad v_N=\frac{\log D_s}{\log z}=\frac{g_N}{2\log z}.
\]
All marker primes polynomial >z. \(R_z(P)=1_{p|P\Rightarrow p>z}\). Unit squarefree P implies R_z(P)=R_z(h) for h=P/u and \(\mu(h)=(-1)^r\mu(P)\). 
Actual unsigned mass and signed counterpart:
\[
 U(I)=\sum_{n∈I,(P,N)=1}\Lambda(n)\mu²(P)R_z(P)M(P),
 \qquad V(I)=\sum_{n∈I,(P,N)=1}\Lambda(n)\mu(P)R_z(P)M(P).
\]
**Theorem:** for fixed s<.5 choose comparison band ceiling \(\vartheta>s\) sufficiently below .5, κ small etc admissible B46 (for s=.5−ε choose η=ε/10). Then:
- unsigned actual (unconditional), with \(V_z=\prod_{q≤z,q\nmid N}(1-1/(q-1))\),
\[
 \boxed{U(I)= |I|H_N V_z(1+O(e^{-v_N}))
         +o(NS H_N/\log z),\qquad
          V_z=(1+o(1))e^{-\gamma_E}S(N)/\log z.}\tag{1}
\]
Here \(e^{-v_N}\) fundamental lemma bound C independent of N, can select v_N fixed sufficiently large for positive lower fraction or v_N→∞ for exact main. Relative only if I macroscopic \(|I|\asymp N\).
- signed actual (GRH due B20/B23),
\[
 \boxed{|V(I)|\ll \frac{NS H_N}{\log z}L^{-\gamma_0},\quad \gamma_0>0\ \text{fixed}.}\tag{2}
\]
All estimates uniform intervals I. 
Consequently true weighted rough cofactor **parity masses** for \(\mu(P/u)=\pm1\) are \(U(I)/2+O(NS H_NL^{-\gamma_0}/\log z)\) each. For v_N→∞ and macro I, actual leading \(\frac12 e^{-\gamma_E}|I|SH_N/\log z\). If v_N is fixed sufficiently large, U positive \(\asymp NS H_N/\log z\), each parity exactly half to relative o(1) of **actual U**, not claiming U asymptotic without v_N growth. Removing proper prime powers n costs \(N^{1/2+o(1)}\) weighted tuple count; true prime n actual. 

For r≥2 and even cofactor h, actual total Ω(P)≥r+2 and known parity (r mod2). But rough z subpower/ polylog, h can have many factors. This does not force exactly r+2 or fixed D1 sign.

## 2. Unconditional unsigned fundamental lemma aggregate

This argument allows u=N^{1/2-o(1)} at actual BV cutoff. Ignore squarefree mask temporarily and view finite positive sequence indexed by pairs (u,h) with \(u∈\mathcal D_N\), h=P/u ∈positive integers, n=N−uh∈I, (P,N)=1, weight \(\xi(u)\Lambda(n)\). This can be enumerated as an ordinary finite weighted sieve sequence; bounded multiple u allowable intentional tuple weight. Since all p|u>z, actual rough P condition just rough h. Let q range q≤z,q⊥N (q≥3) and E_q={q|h}. Then for squarefree d from these primes, \((d,u)=1\), true AP reduced \(n≡N\pmod{ud}\).
 
For d≤D_s, moduli ud≤√N \(e^{-g_N/2}\). Choose C0≥2B_{BV}, where B_{BV} from standard maximal BV at target accuracy \(O_A(NL^{-A})\) with A>C_H+s+10 and later γ. Then ud≤√N/L^{B_BV}. Since \(D_s=e^{o(L)}\), all primes p|u≥N^{a_*} exceed every aux d prime; factorization ud uniquely separates u (large primes) and d. Even if u labeled, fixed distinct boxes or dedup ensure bounded multiplicity. For all d, total remainder after sum over u:
\[
 X_d=|I|\frac{H_N}{\phi(d)}+r_d,\qquad
 \sum_{d≤D_s,\mu²(d)=1,d|Π_z}|r_d|\ll_A N L^{-A}.
\]
Indeed unremoved |E| sum precisely aggregate over uniquely identifiable modulus ud and bounded ξ(u), use maximal BV on arbitrary interval. Actual unit exclusion n not coprime N only possible p^j,p|N; when summed all d,u contributing divide P/u, weighted count≤fixed tuple bound×τ(P), so aggregate N^o total, absorbed. No treating actual AP precision for each large u as relative main; whole family only.

The sieve multiplicative density g(q)=1/(q−1) for allowed q, zero otherwise. The fundamental lemma under product condition \(V(w)/V(z)\ll(\log z/\log w)^1\) follows here by Mertens for all q≥3, omitted q|N only lowers product upward ratio. Explicit source: Terence Tao, [254A Notes 4 §Fundamental lemma, Lemma 17 and Corollary 19](https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/#more-8231), with the product condition (22), conventional squarefree combinatorial weights bounded by1. Its dimension-one bound gives relative \(O(e^{-v_N})\), uniformly in sieve parameter v_N≥1. This is the **fundamental lemma** (does not use an optimal linear sieve lower constant or faulty fixed-varying-s theorem); can also use standard beta-sieve fundamental lemma in Halberstam–Richert. Thus
\[
 \sum_{\substack{n∈I,(P,N)=1}}\Lambda(n)R_z(P)M(P)
 =|I|H_N V_z(1+O(e^{-v_N}))+O_A(NL^{-A}).
\]
This is raw rough count before squarefree. 
Local V_z ratio exact:
\(\prod_{2<q≤z}(1-1/(q-1))=\prod_{2<q≤z}(1-1/q)\prod_{2<q≤z}(1-1/(q-1)^2)\).
Delete q|N (p>2) multiply \(\prod_{q≤z,q|N,q>2}(q-1)/(q-2)\). Since z≥L^b with b>3, missing q|N>z reciprocal mass ≤L/z→0, product tail C2 O(1/z); Mertens gives \(V_z\sim e^{-\gamma_E} S(N)/\log z\) uniformly z. Matches B48 sqfree local main asymptotically; here no j² expansion needed.
 
**Squarefree correction:** If q²|h and h rough, q>z. For each u, h≤N/u, count by floor ≤N/(u q²); sum q>z, weight Λ≤L, ξ, yields \(\ll NL H_N/z\) (since 1/u≤1/φu). If overlap p_i|h, count ≤N/(u p_i), sum r fixed, error \(NL H_N N^{-a_*}\). u itself squarefree by definition. Relative to \(NS H_N/\log z\) both negligible uniformly z≥L^b with b>3 (ratio \(L\log z/z\to0\), other power). No false per-prime +1 multiplication; floor of full h interval anchored0 suffices. Thus (1), all actual squarefree.

## 3. Signed true parity at shrinking modulus shell, GRH

This largely follows B48 but the **relative error must include H_N**, possibly tiny log-shrinking shell. r polynomial tuple count M bounded positive; marker primes >all selected subpower bands.

### 3.1 Marked comparator and signed Cramer model

Take B46/B20/B23 admissible large bands (for s<.5 choose s<ϑ<.5, κ>0 small, \(2ϑ+3κ<1\), c large). Choose K0,w fixed appropriately, f=e^{L^κ}. On marked P=a h' (h' is amplifier cofactor, not same as h=P/u), the target signed weight \(\mu(P)R_z(P)M(P)\) factors:
\[
  \xi_T(a)=\mu(a)R_z(a),\quad
  \gamma_T(h')=\mu(h')R_z(h')M(h')\rho_T(h')
                              1_{(h',N)=1}.
\]
Indeed all marker primes p_i are polynomial >band primes, so u|P iff u|h', M(P)=M(h'), including near-half definition which depends on u and N but not on which a was used. Rough mask multiplicative for a,h'; μ factorization exactly on coprime good squarefree support. Bad band square errors ≤(N/f+N^o)L times bounded M and polyℓ T, negligible, as B48. Thus actual marked Λ−Λ_w compare O_A(NL^-A) using B20/B23 in central n,P≥N/L^C.

Signed Cramer full rough and U0 rough: exact occupied-set expansion and Bonferroni on union of z-avoidance and missing bands (deduplicated), v≤exp(O(ℓ L^ϑ)) with v count N^o; all v primes subpower, disjoint marker u. Factor P=l j with l=u v ≤N^{1/2+o}, μ(P)=μ(l)μ(j) on (j,lN)=1. Cramer e0≤N^.01 and j residue N l^-1 mod e0 if coprime, otherwise no terms. GRH twisted μ sum on j ≤(N/l)^.75 N^.01 (B17/B46). Sum over marker u≤√N \( \ll N^{.875}\), since l≥u; v count N^o and e0 count N^.01, total N^.895+o; ξ bounded. Large-e0 smooth tail **before expanding** v, |B_m(P)|≤τ(P), M bounded, Rankin and τ(n),τ(P) fixed moments give arbitrary log small. Bonferroni omitted degree factorial aggregate since all harmonic O(ℓ); actual Λ_w≤O(ℓ). Hence full and U0 signed Cramer O_A(NL^-A), marked model too, true marked signed sum O_A(NL^-A). H_N≥L^-C_H and log z≤L^s allow absorb these errors relative to expected shell main by A large. No uniform pointwise AP claims multiplied by #large u improperly.

### 3.2 true U0 rough mass **fixed-u conditioned sieve**, relative to shell

For each allowed occupied config |T′|<K0, choose high forbidden band product Π^> of primes >exp(L^s), disjoint from small q≤z. Harmonic δ_>ℓ+O(1) with δ_>=r_band(ϑ−s)>0. Now fix **one u** (all primes polynomial >all forbidden); h=P/u length J=N/u≥√N, and actual n=N−u h central prime. Uniform B28 elementary two-linear form upper sieve at z_sieve=J^.01, primes y=z_sieve^{1/8} contain all rough and forbidden primes because exp(L^ϑ)=N^o. Baseline one root n for q∤u; if q|u (q⊥N) root absent. Second root h≡0 for q≤z q⊥N and Π^>, both disjoint u,N and q>2, distinct from n-root. Thus product
\[
 \ll L^{-1}\frac{u}{\phi(u)}
        \prod_{q≤z,q\nmid N}(1-1/(q-1))
        \prod_{q|\Pi^>}(1-1/(q-1))
 \ll \frac{u}{\phi(u)}\frac{S}{L\log z}L^{-\delta_>}.
\]
Upper sieve count ≪J times product, weighted Λ≤L gives
\[
 \sum_{h:\ n=N-u h\ \rm central\ prime,\ h\ avoids\ both} \Lambda(n)
 \ll \frac{NS}{\phi(u)\log z}L^{-\delta_>}.
\]
This correct \(\phi(u)\) relative factor is vital because H_N may only \(L^{-1+\lambda}\) in near-shell, can't use global U0 mass bound times max M. Sum ξ(u) exactly H_N, polyℓ allowed configurations; true proper powers n total N^{1/2+o} ×bounded #u per P (not sum per-u error). Therefore
\[
  \sum_{\mathcal U_\eta(I)}\Lambda(n)R_z(P)M(P)
  \ll NS H_N/\log z\ L^{-\delta_>+o(1)}.
\]
This upper absolute controls signed parity on U0 to relative log saving. Endpoint outer costs NL^{1-C} times bounded M; C large given C_H,s. Combining with true marked comparison proves (2), choose fixed γ0<δ_> (e.g. δ_>/2). Unit prime-power corrections negligible. GRH required exactly for actual compare and signed model, not for this fixed-u upper sieve or unsigned main.

## 4. Concrete near-half shells and critical prime marker

**Fixed λ with subpower log-gap.** 任意 \(0<\lambda<1/2\) fixed, choose s<λ, e.g. s=λ/2, ϑ>s admissible (can use B46 larger parameters; no need ϑ<λ thanks fundamental lemma for unsigned rather than Bonferroni over all band primes). Consider
\[
 \tfrac12 L-c_2 L^\lambda≤\log u≤\tfrac12L-c_1L^\lambda,\quad 0<c_1<c_2,
\]
marker r disjoint polynomial exponent boxes crossing hyperplane sum β=.5, with ξ≥0 continuous supported interior and positive on a patch of that hyperplane. Set g_N=c1 L^\lambda, z=e^{L^s}; then v_N→∞, BV margins. Harmonic H_N \(\sim C_{\rm shell} L^{\lambda-1}>0\). Proof: fix other r−1 primes in compact patch of boxes such that \(\beta_r^*=\frac12-\sum_{i<r}\beta_i\in(a_r,b_r)\), away edges (choose compact subset support as needed). For last prime, interval \(\log p_r/L \in [\beta_r^*-c_2 L^{\lambda-1},\beta_r^*-c_1 L^{\lambda-1}]\), PNT reciprocal Mertens with exponential error (p_r≥N^{a_*}) uniform gives sum \(\sim (c_2-c_1)L^{\lambda-1}/\beta_r^*\); weighted continuous ξ evaluated at boundary up to o(1), 1/φ ≈1/p. Summing remaining primes by harmonic Riemann integration:
\[
 C_{\rm shell}=(c_2-c_1)\int
        \xi(\beta_1,\ldots,\beta_{r-1},\beta_r^*)
        \frac1{\beta_r^*}\prod_{i<r}\frac{d\beta_i}{\beta_i}.
\]
Assume ξ support in such patch; if more general crossing boxes can partition interior then edge boundary small. r=1 β*=.5 via same PNT. Primes p_i|N omitted negligible (reciprocal L/N^{a_*}). Thus actual rough cofactor parity half-main scale \(NS L^{\lambda-1}/\log z\) (signed V relative tiny), **genuinely shrinking near-half shell**, not fixed B<.5 of B48. For r=2, even cofactor gives actual P even squarefree with Ω≥4 and explicit divisor u near sqrt. Not fixed Ω=4 nor D1 sign; parity localized, no model.

**Critical log-balanced prime marker**, new useful refinement relative B22. Pick fixed b>3, z=L^b, p∈[R,2R] prime⊥N with R=\(\sqrt N/L^{D}\). Marker family r=1, H_N=\(\sum 1/(p-1)\sim2\log2/L\). g_N=Dℓ−log2; \(D_s=e^{g_N/2}\), v_N~D/(2b) fixed choose D sufficiently large to meet BV and fundamental lemma \(O(e^{-v_N})<1/2\). Then actual squarefree rough cofactor unsigned \(U(I)\asymp NS/(L\log z)\asymp NS/(L\ell)\) for macro I, both \(\mu(P/p)=±1\) halves of actual U to relative o(1) from (2). This is genuine positive parity balance **right in prime marker B10/B22 log scale**; (1) for fixed D upper/lower not exact main, honest. 
Alternatively take \(D=D_N=\log\ell\to∞\) (so \(R=\sqrt N\exp(-\ell\log\ell)\)), g_N=D_Nℓ−log2=o(L), still H_N∼2log2/L, \(v_N\to∞\). Ordinary BV fixed arbitrary log margin now eventually available and fundamental lemma uniform (2), no diagonal choice of hidden error. For z=L^b same, exact main:
\[
 \sum_{n∈I}\Lambda(n)\sum_{\substack{p\sim R,p|P,p\nmid N\\
                 \mu²(P)=1,R_z(P),\mu(P/p)=\pm1}}
 1
 \sim\frac{e^{-\gamma_E}|I|S(N)\log2}{L\,b\,\ell}\quad(|I|\asymp N).
\]
Near-sqrt log gap \(\ell\log\ell\) (far smaller than fixed L^λ). Coefficients/w choice independent of D_N growth; only actual BV max modulus pD_s≤√N e^{-g_N/2}, and Cramer u size≤√N. Note B22 particular fixed D signed layer different weight; here whole exact rough class relative parity with lower count. Does not settle high-frequency sign of total D1 because cofactor h may have many large primes and these weighted masses scale NS/(Lℓ), not enough to force Goldbach or even exact P2.

## 5. Verification

[verify-B50.mjs](verify-B50.mjs), [verification.json](verification.json): 272 exact cofactor sign/projection arithmetic checks and 512 exact finite large-marker vs small-aux factor splitting uniqueness checks. Actual sieve/BV/GRH arguments above independent, no Lean run in this branch.
