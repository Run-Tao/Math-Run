# B52：真实近半壳层 odd composite cofactor 的净有利中心主项（不强制 h^->e^gap）

2026-12-29｜接 [B50 conditional shell parity](../../50-near-balanced-shell-parity/B50/B50-true-near-balanced-divisor-rough-cofactor-parity-GRH-zh.md)、[B51 strictly favorable rough sector](../../51-favorable-near-half-rough/B51/B51-actual-favorable-near-half-odd-cofactor-GRH-zh.md)，及 A43 exact cofactor center identity。B51 利用极粗糙 \(h^->e^{3g}\) 逐 P 保证 odd composite D1<0；本稿在更深标记但更短 gap 范围，允许 h 的素因子落在 \((y,e^{2g}]\)，故单点 D1 符号可变化。利用真实 signed/unsigned short cofactor ramps 的分别主项，取得 actual odd composite 全扇区的 **净负 signed D1 主项**；不是只挑有利 P。本稿不宣称含 semiprime 的整个壳层有利，更不证明 Goldbach；GRH 仍为实际 comparison 和 signed Cramér 条件。 

## 1. 参数与结果

N偶，L=log N, ℓ=log L，P=N−n。选固定原旧 band ceiling \(\vartheta_0\) 小，另取
\[
 0<\vartheta_0<\rho<\sigma<1/4,\qquad g=L^\sigma,\quad y=\exp(L^\rho),
\]
新 comparison bands ceiling \(\vartheta_1<1/2\) sufficiently close .5, κ small, c fixed large, δ=(ϑ1−κ)log c/log(8c) **满足 \(2\sigma<\delta\)**，且 \(2\vartheta_1+3κ<1\) as B46. 若只研究 pure rough center budget，旧 ϑ0 参数可省，仅需 rho<sigma；使用旧 U0 时 y>exp L^ϑ0 保证所有此 rough P 在 unmarked。新 bands 用于 comparison，不能与旧 U0 混同。取 \(I\) 宏观 central (e.g. [N/L^C,N−N/L^C]), actual squarefree unit P。
\[
 {\cal P}_g=\{p\ {\rm prime},p\nmid N:\quad
        \tfrac12 L-2g\le \log p\le \tfrac12 L-g\},\qquad 
 H_g=\sum_{p∈{\cal P}_g}\frac1p\sim\frac{2g}{L}.
\]
For each p|P write h=P/p; \(\Delta_p(h)=\frac12(\log h-\log p)=\frac12\log P-\log p\in[g-O(\ell),2g]\); p≫e^{2g}, y≫polylog. \(F_t(h)=\sum_{d|h}\mu(d)(t-\log d)_+\).
True two moments (tuple sums):
\[
 \begin{aligned}
 A_g&=\sum_{\substack{n∈I,P⊥N,\mu²(P)=1,P^->y}}\Lambda(n)
                      \sum_{p∈{\cal P}_g,p|P}F_{\Delta_p(h)}(h),\\
 B_g&=\sum_{\substack{n∈I,P⊥N,\mu²(P)=1,P^->y}}\Lambda(n)
                      \sum_{p∈{\cal P}_g,p|P}\mu(h)F_{\Delta_p(h)}(h).
 \end{aligned}
\]
**Theorem (GRH)**:
\[
 \boxed{A_g=|I|S(N)H_g+o(NS H_g),\qquad B_g=o(NS H_g).}\tag{1}
\]
Uniform absolute error on central I; relative macro I. Let \(\mathcal V\) be true physical subset of rough squarefree unit P in I with **at least one** p∈P_g dividing P and corresponding cofactor h odd composite \(\omega(h)\ge3\). No requirement that h has all prime factors >e^g, only rough \(y=e^{L^\rho}\). Then
\[
 \boxed{\sum_{P∈\mathcal V}\Lambda(N-P)D_1(P)
      =-|I|S(N)H_g+o(NS H_g)
      =-(2+o(1))|I|S(N)\,g/L.}\tag{2}
\]
Includes both signs of single-P D1, and genuine net negative center main. Original B29 E=-Λµ(P)D1 on P even Ω yields favorable positive net. If old ϑ0<ρ, actually original U0 physical sector; new comparison uses δ to compensate true unmarked absolute bound. Vanishing \(NS L^{\sigma-1}\) (σ<.25), not fixed fraction NS. B51 gives **strictly** favorable each P at larger σ→.5 but does not establish net D1 on **all** odd composite h with moderate roughness. No inference whole shell favorable: h prime semiprime contributions have positive D1 and can match main.

## 2. Exact identity (including exceptional h prime)

For general squarefree \(P=p h>1\), \((p,h)=1\), \(h>1\), let c=.5 logP, B=logh=c+Δ. If \(\omega(h)≥2\), complement identity \(F_{B-u}(h)=\mu(h)F_u(h)\) via affine sum0, so
\[
 D_1(P)=F_c(h)-F_\Delta(h)=(\mu(h)-1)F_\Delta(h).
\]
If h is prime (thus P semiprime), D1=logp, \(F_\Delta(h)=\Delta\) because \(0≤\Delta<\log h\), and µ(h)=−1. Unified exact identity:
\[
 \boxed{D_1(P)=(\mu(h)-1)F_\Delta(h)+\log h\,1_{h\ {\rm prime}}.}\tag{3}
\]
It is vital not to omit semiprime correction. For odd composite h, P even Ω≥4, D1=−2F_Δ(h) without sign assumption on F_Δ. For even h, P odd composite and D1=0. Our tuple-level signed odd-composite sum \(=-A_g+B_g+2\sum_{p,h\ prime}\Lambda F_\Delta(h)\). Last small since FΔ≈g not log h. Distinct physical P duplicates will be accounted separately.

## 3. Marked comparison for actual variable gap

Use new B46/B20/B23 comparison bands with ceiling ϑ1, δ etc. Selected small band prime product \(a\), write P=a h′, \(\rho_T(h′)\) standard amplified factor (B21). All p_g marker primes polynomial≫a primes ⇒ p|P iff p|h′, multiplicity ≤2 (three p product>N). h=P/p=a(h′/p), squarefree with p∤h on true support. Split divisor \(d=d_a d_h\) of h, \(d_a|a,d_h|h′/p\). The variable gap ramp v is exactly
\[
 v=\frac12\log a+\frac12\log(h′/p)-\frac12\log p
                              -\log d_a-\log d_h.
\]
All v bounded \(|v|\ll L\) (even if ramp zero), extend \(W_L(v)=\psi(v/L)v_+\). Fourier representation \(\int_{|u|≤N^5}\widehat W_L(u)e^{iuv}du\)+O(N^-5), total L1 O(L) as B46 (W1 derivative BV). This handles true variable \(\Delta_p(h)\) exactly, not replacing by constant .5L−log p. 
For each selected d_a subset (≤2^K0), prime-side \(\mu(d_a)(a^{1/2}/d_a)^{iu}R_y(a)\) multiplicative bounded; add \(\mu(a)\) for B_g. h′ cofactor γ includes:
\[
 \rho_T(h′)\mu²(h′)R_y(h′)1_{(h′,N)=1}
 \sum_{\substack{p∈{\cal P}_g\\p|h′,\,p∤h′/p}}
   \Bigl(\frac{(h′/p)^{1/2}}{p^{1/2}}\Bigr)^{iu}
 \sum_{d_h|h′/p}\mu(d_h)d_h^{-iu}
\]
and optional \(\mu(h′/p)\) for B_g. ξ/γ powers are unit modulus except masks. \(|\gamma|\ll\tau(h′)\); cap at L^D and divide, tail ≤τ(P)^2/L^D times bounded p multiplicity and Λ/Λ_w≤O(L), fixed divisor moments. Multiply Fourier L1, fixed K0 config count polyℓ, choose D and B20 log accuracy sufficiently strong. µ²(P) on good band-square support factors through a,h′; bad band square count N/f+N^o, τ² moment upper and |F|≤Lτ(P) give negligible Cauchy. Original p square overlap handled in γ. This is signed/unsigned **actual marked comparison**:
\[
  \sum_{\mathrm{marked,\ unit}}(\Lambda-\Lambda_w)(n)
     \mu²(P)R_y(P)\sum_{p∈{\cal P}_g,p|P} (1\ \text{or}\ \mu(h))F_{\Delta_p(h)}(h)
  \ll_A NL^{-A}.
 \tag{4}
\]
All polylog central I uniformly. It uses B20/B23 under exact admissible bands, not replacing p marker with amplifier prime, p lies wholly in arbitrary h′ γ.

## 4. Actual new unmarked absolute ramp bound

For each P under new few-mark U1, fixed allowed configuration forbidden Π with harmonic δℓ+O(1) and all p∈Π⊥N. Optional extra rough y only shrinks positive bound. For each p in shell, \(|F_{\Delta_p(h)}(h)|\le 2g\sum_{d|h,d≤e^{2g}}1\). On unit P avoiding Π, also d avoids Π, d⊥N, p∤d since p≫e^{2g}. Fix p,d and write j=h/d. Actual n=N−pd j prime central, \(j≤J=N/(pd)=N^{1/2+o(1)}\) (since d≤e^{2g}=N^o and p∼sqrt subpower). Use B28's actual two-root elementary sieve on j:
- prime n root where q∤pd; if q|pd then q∤N, root absent;
- forbid j≡0 for all q|Π, distinct from prime n root because q∤pdN;
- all Π primes exp(L^ϑ1) subpower lie inside sieve range, n central actual prime >sieve bound.
Thus weighted actual prime \(\sum_j \Lambda(N-pd j)\) ≤\(J(pd)/\phi(pd)\ L^{-\delta+o}\ll N/(p\phi(d)) L^{-\delta+o}\) (p/(p−1)≤2). This is already enough, without conditional AP relative error or BV beyond sqrt. Proper prime powers n global N^{1/2+o} with p multiplicity≤2, |F|≤Lτ(P)=N^o counted once; not multiplying an individual N^.5 bound by all p,d. 
Sum all d≤e^{2g}, \(\sum1/\phi(d)\ll g\), multiply2g:
\[
 \sum_{\mathcal U_1}\Lambda\mu²(P)R_y(P)\sum_{p|P,p∈P_g}|F_{\Delta}(h)|
 \ll N H_g g² L^{-\delta+o}+N^{1/2+o}
 =o(NS H_g),
 \tag{5}
\]
since \(2σ<δ\). Config polyℓ count absorbed. No double counting issue (tuple weight is intended here). Thus **actual signed/unsigned U1** negligible at precise harmonic shell scale; unlike an unweighted few-mark count times max ramp, all growing divisors have been included and paid.

Model U1 same estimate simpler: \(\Lambda_w\ll\ell\), j ordinary integer avoiding Π gives count \(J L^{-\delta}\) uniformly, as B28; sum p,d with ∑1/d≪g. Bound same \(NH_g g² L^{-\delta+o}\). Therefore to establish (1) it suffices to compare actual marked/model and compute full signed/unsigned Cramer ramps, without ordinary BV mod pd (could near sqrt×subpower).

## 5. Full Cramér unsigned rough ramp, t varies physically

This avoids hidden squarefree-local mismatch: remove squarefree and unit condition on h **by absolute estimates on its actual rough support** *before* unsigned model arithmetic. 
For fixed p shell, h in central interval J≈N/p≥N^{.5+o}. h rough y≫w, p≫y. Nonsquarefree q²|h must q>y, count ≤J∑_{q>y}1/q²≪J/y. Overlap p|h ≤J/p. If h not unit N but rough, must q|N with q>y, count ≤J L/y. Because \(|F_\Delta(h)|≤L\tau(h)\), \(\sum_{h≤J}\tau(h)^2\ll JL³\), Cauchy and Λ_w≪ℓ give total over p \(NH_g L^{O(1)}(y^{-1/2}+N^{-c})\), arbitrary log negligible relative NS H_g; similarly actual model p|N already excluded. This handles actual \(\mu²(P)\) target (h squarefree and p∤h). No assertion wrong local squarefree Euler for w-truncated model: square corrections discarded with genuine roughness bound.

Now on rough h, every d|h is y-rough and d≤exp(2g). Restrict d to primes>y in divisor ramp **before** rough expansion. Cramér \(e_0|\Pi_w\) may restrict e0⊥N because on h rough and p⊥N,\(q|N,q≤w<y\) cannot divide n. Model with those e0 equals full Λ_w on actual rough support; off-rough can use restricted nonnegative model to justify replacing R_y by Bonferroni. 
Expand R_y by even Bonferroni degree m=O_A(ℓ) over all q≤y. v product/count≤exp(O(ℓ L^\rho))=N^o, omitted factorial bound with τ(h) and L weight as B48, since H_y=O(ℓ); all p multiplicity≤2. Uniform log accuracy. Truncate e0≤N^.01. Large e0 tail with v polynomial before expanding v: |B_m(h)|≤τ(h), |F|≤Lτ(h), weight bounded p multiplicity, \(\tau(n)1_{w\text{-smooth part}>N^.01}\), use B20 Rankin + Hölder actual ordinary τ moments ⇒ arbitrary log negligible. 
 
For fixed p,d,v,e0, d⊥v e0 since d y-rough, e0 primes≤w<y. If (v,e0)>1 then impossible (e0⊥N,p), otherwise CRT unique h class modulo \(d v e_0\). True variable weight \(W_d(h)=(\Delta_p(h)-\log d)_+\) is monotone in h, sup+variation O(g); weighted integer interval in that class = \(\frac1{d v e_0}\int_{J_p}W_d(x)dx+O(g)\) (elementary Abel with interval count error ≤1), where J_p real interval determined by n∈I, length |I|/p+O(1) harmless. Total p count N^.5+o, d≤exp(2g)=N^o, v N^o, e0 N^.01, model factors polylogs, floor errors N^.51+o. Extend e0 main to full w-smooth by reciprocal Rankin tail; v by factorial absolute tail; multiply ∑_{d≤e^{2g}}2g/d≪g² and H_p and polylogs, arbitrary log negligible. 
Euler after CRT exactly same as B51 but y in place z:
\[
 V^{C}_y
 = c_w\prod_{q≤w,q\nmid N}(1-2/q)
       \prod_{q≤w,q|N}(1-1/q)
       \prod_{w<q≤y}(1-1/q)
 \sim e^{-\gamma_E}S(N)/\log y.
\]
q=2|N avoids two-root singularity. Ratio to ordinary rough V_y uniform O(L/w) + O(1/w), p|N>y tail O(L/y). That local product is for **rough h without squarefree** (removed with exponentially small true model error), not falsely using ideal a(q) for q>w. 
Remaining rough Möbius ramp
\[
 T_y(t)=\sum_{\substack{d≤e^t\\P^-(d)>y}}\frac{\mu(d)}{d}(t-\log d)
 =\sum_{\substack{v≤e^t\\q|v\Rightarrow q≤y}}\frac1v
             T_1^*(e^t/v),
 \quad T_1^*(x)=\sum_{m≤x}\mu(m)m^{-1}\log(x/m).
\]
This convolution is exact from \(\zeta(1+s)^{-1}\prod_{q≤y}(1-q^{-1-s})^{-1}\), no p|N restriction after negligible unit removal. \(T_1^*(x)=1+O(e^{-c\sqrt{\log x}})\) globally bounded (B42 classical ζ zero-free). \(H_y(0)=\prod_{q≤y}(1-1/q)^{-1}\sim e^{\gamma_E}\log y\). For Rankin exponent \(1/(2\log y)\), normalized smooth coefficients absolute moment
\[
 \prod_{q≤y}(1-q^{-1+1/(2\log y)})^{-1}\le L^{O(1)}
\]
(Mertens, exponent at p≤y gives p^{1/(2log y)}≤√e). Tail v>e^{t/2} ≤\(L^{O(1)}\exp[-t/(4\log y)]\). Here actual t=Δ_p(x)≥g−O(ell) and \(\log y=L^\rho,\rho<σ\), so exponent superlog. For v≤e^{t/2}, T_base≈1 arbitrary log accuracy. Thus
\[
   T_y(t)=H_y(0)+O_A(L^{-A})\quad\text{uniform for all }t∈[g-C\ell,2g].
\]
True variable Δ inside integral, do not replace it by midpoint. Product \(V_y^C T_y(t)=(1+o(1))S(N)\) uniform across p,h. Hence full model unsigned \(\sum_p\int_{J_p} (1+o)S\,dx=(1+o)|I|S H_g\), with true squarefree+unit correction negligible, throughout (1)'s precision. 

## 6. Full signed Cramér model

With µ(h) present, keep p⊥hN explicit. Rough y and U1 if needed via exact occupied-set union masks as in B48/B51; overlapping prime sets dedup before Bonferroni. d≤e^{2g}=N^o, aux products v=N^o with primes≤exp L^ϑ1, both squarefree. Fix p,d,v and l=[d,v]≤N^o; require l⊥pN. h=l j, µ(h)µ(d)=µ(l)µ(d)µ(j) on (j,l p N)=1. e0|n, modulus e0⊥N, p≫w. If (e0,l)>1 no solutions; else j≡N(pl)^{-1}(e0), normalized χ orthogonality and \(\chi_{0,lpN}\). GRH B17 uniform prefix bound \((N/(p l))^{3/4}N^{.01}\) (conductor polynomial, same over interval, p shell ~sqrt). Actual variable ramp \((\Delta_p(lj)-\log d)_+\) monotone and BV O(g), Abel. 
Aggregate d,v count N^o; p aggregate \(\sum_{p≤\sqrt N}(N/p)^{.75}\ll N^{.875}\); e0≤N^.01 and GRH N^.01, all log factors, gives \(N^{.895+o}\). Rough/occupancy Bonf omitted errors and large e0 tails controlled before expansion using |F|≤Lτ(h), |B_m|≤τ(P), τ moments; no per-v log tail multiplied by subpower many v. Thus full and U1 signed model arbitrary log negligible. For target B_g only full model and marked compare+U bounds needed; U proof separately available. 
 
By (4),(5), full model unsigned and signed determine true A_g and B_g, proving (1). Throughout the expected mass \(NS H_g\asymp NS g/L\) polynomial-log scale, absolute arbitrary log errors and square/error tails adequately small. No unproved AP error for pd near sqrt inserted.

## 7. Odd composite signed center aggregate, duplicate correction

True prime h cofactor upper: for each p shell n=N−p h prime and h prime, elementary two-linear-form upper sieve with h length J=N/p, both primes central≫sieve range, local product \(\ll S(Np)/L²\), hence weighted Λ count \(\ll NS/(pL)\), proper prime powers n summed globally negligible. Since p∤N, S(Np)≤2S absorbed. F_Δ(h)=Δ≤2g if h prime, so contribution \(\sum \Lambda F_\Delta(h)1_{h\ prime} \ll NS H_g g/L=o(NS H_g)\). Using exact (3), **odd composite tuple weighted D1 sum**:
\[
  \sum_{p\in P_g,\ h\ odd\ composite,\;ph\ {\rm actual\ rough\ sqfree}}
      \Lambda D_1(ph)
  =-A_g+B_g+2\sum_{h\ prime}\Lambda F_\Delta(h)
  =-|I|S H_g+o(NS H_g).
\]
All μ²/R_y/unit masks retained. No uniform sign of each odd h F_Δ assumed (can be negative for many small factors).
 
Need convert tuple sum to physical P sum. Every P can have at most2 shell p since p^3>N. If two p1,p2 shell divide P, write \(P=p_1p_2w_0\) with \(w_0≤e^{4g}\) (product p1p2≥N e^{-4g}). On relevant even Ω P (odd h≥3), D1(P) computed with marker p1 as \(-2F_{\Delta_1}(p_2w_0)\); since log p2≫Δ1≤2g, any divisor containing p2 has zero weight, so \(F_{\Delta_1}(p_2w_0)=F_{\Delta_1}(w_0)\). Bound \(|D_1(P)|≤4g\tau(w_0)\). 
Fix p1,w0 (coprime to each other &N, w0≤e^{4g}), cofactor variable p2 prime; actual n=N−p1 w0 p2 also prime. Enlarge true interval p2≤J=N/(p1 w0), length \(J=N^{1/2+o(1)}\). Elementary two-linear-form upper sieve (D8/B27/B28) on p2:
- q∤p1 w0,N distinct roots p2=0 and n=0;
- q|p1w0, q⊥N, no n-root; p2 root only;
- q|N but q∤p1w0, two coincide; p=2 handled one root.
Both primes p2 and n central≫sieve primes, sieve product \(\ll S(Np_1w_0)/L²\). \(S(Np_1w_0)\ll S(N)w_0/\phi(w_0)\) because p1 huge and ratio \((q-1)/(q-2)/(q/(q-1))=1+1/[q(q-2)]\) over odd q has bounded full product. Multiply Λ≤L gives fixed p1,w0 weighted count ≪\(NS/(p_1\phi(w_0)L)\). Proper power n global and duplicate count≤2, negligible. 
Summing |D1|:
\[
  \sum_{\rm duplicated\ P}\Lambda|D_1(P)|
  \ll \frac{NS H_g g}{L}
        \sum_{w_0≤e^{4g}}\frac{\tau(w_0)}{\phi(w_0)}
  \ll NS H_g\,g^3\,L^{-1+o(1)}
  =o(NS H_g).
\]
Use w0/φ(w0)≤O(ell), τ harmonic sum O((log e^{4g})²)=O(g²); \(3σ-1<0\). Any order-two counting factor absolute constant. Thus remove duplicate cost and get distinct P signed main (2). This is **actual signed** net favorable subset in old U0 when y>its bands; not just half-cofactor mass.

**Semiprime caveat:** Total p-shell D1 has also \(\sum_{p,h prime} \Lambda\log h\) from (3), which can be order NS H_g, despite small hprime correction with F_Δ. We do not know that main for fixed N. Hence cannot conclude entire shell favorable or use (2) as enough NS budget. B51 rough strict sign sector (higher σ) and present broader signed net sector can coexist; for common smaller σ, strict rough \(h^->e^{3g}\) sector included, its known coefficient e^-γ differs, so additional moderately rough odd composite h sector also net favorable by subtracting the two **actual physical** sums, both vanishing relative NS. This is qualitative sign-cancellation information, not fixed fraction or Goldbach.

## 8. finite verification

[verify-B52.mjs](verify-B52.mjs), [verification.json](verification.json): actual V8 2048 exact centered cofactor identities including prime h correction, 1000 exact duplicate large-marker invisibility in small F_gap. Fourier/CRT/BV/GRH/Rankin proofs above independent, no Lean execution or numerical asymptotic inference.
