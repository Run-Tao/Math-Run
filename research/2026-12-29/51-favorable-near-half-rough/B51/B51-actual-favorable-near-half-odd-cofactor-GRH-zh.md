# B51：真实正向中心余项扇区，近半 marker + odd rough composite cofactor 的精确负 D1 主项（GRH）

2026-12-29｜接 [B50 near-balanced shell](../../50-near-balanced-shell-parity/B50/B50-true-near-balanced-divisor-rough-cofactor-parity-GRH-zh.md)、[B48 rough parity](../../48-rough-parity-half-main/B48/B48-true-rough-and-localized-cofactor-parity-GRH-zh.md)、B36 favorable subpower shape，采用 A43 提出的 exact near-half prime marker center-complement identity；C17 independent geometry 的 marked unsigned transfer 思想在此**对 shrinking shell 重新证明**，不借未复核的固定-box theorem。本文给一个新的真正有利实际 sector，精确 signed \(\sim-e^{-\gamma_E}NS L^{\sigma-1}\) 的 center \(D_1\) 主项，因 B29 E 前的负号为正。不是仅 unsigned parity examples，且 marker 唯一、没有重复预算。选择较大比较 bands 与较小原 U0 bands，使 sector 真位于原 B29 unmarked 残余内。量级仍为 vanishing fraction，不能独立推出 Goldbach 或精确 k4。他处真实 semiprime/negative sector 未支付，不声称全 shell 有利。

## 1. 参数与结论

N偶，L=log N, ℓ=log L。固定 \(0<\vartheta_0<\sigma<\vartheta_1<1/2\)，old \(\vartheta_0\)-band U0 是想研究的 B29 原 physical unmarked（可用 B46 的 near-limit \(\vartheta_0<.5\)）；选另一套合法比较 bands ceiling \(\vartheta_1\) with κ small and \(2\vartheta_1+3\kappa<1\)，c fixed large，所有参数如 B46。不能把这两个 marked indicators 当同一个。取
\[
 g=L^\sigma,\quad z=e^{3g},\quad
 {\cal P}_g=\{p\ {\rm prime},p\nmid N:
   \tfrac12L-2g\le\log p\le\tfrac12L-g\}.
\]
p 接近 sqrt \(N^{1/2-o(1)}\)，处在 near-divisor subpower log shell；\(z=e^{3L^\sigma}\ll e^{L^{\vartheta_1}}\) 子带上方 still many bands。Polylog central I, e.g. \([N/L^C,N-N/L^C]\), \(|I|\asymp N\)。设 actual \(P=N-n=ph\) squarefree unit。
真正 favorable sector \(\mathcal V_g(I)\):
- \(p∈{\cal P}_g,\ p|P\),
- h squarefree, \(h^->z\),
- \(\omega(h)\ge3\) odd (exclude h prime),
- central n,P, P⊥N.
Then:
\[
 \boxed{\sum_{P∈{\cal V}_g(I)}\Lambda(N-P)D_1(P)
     =-(e^{-\gamma_E}+o(1))\,|I|\mathfrak S(N)\,\frac{g}{L}.}\tag{1}
\]
where \(D_1(P)=\sum_{d|P}\mu(d)(\frac12\log P-\log d)_+\) exactly. This is GRH via B20/B23 and marked model; no GRH in algebra or simple upper sieve. \(\Lambda\) proper powers negligible; yields real prime n on macro I true. All P in sector have even Ω≥4, but no fixed upper Ω. Old U0 bands \(\vartheta_0\): \(P^->z=e^{3 L^\sigma}\gg\exp(L^{\vartheta_0})\), so none of old bands occupied; not removing this sector by old marked comparison. New comparison bands can mark primes >z, needed to prove actual positive mass. For each fixed \(\vartheta_0<.5\), choose σ arbitrarily close .5 (but < fixed \(\vartheta_1<.5\), all constants fixed); hence favorable actual scale as close \(NS L^{-1/2}\) as desired (slightly lower). Does not give fixed order-one NS fraction.

## 2. Exact geometry, parity, uniqueness

For \(P=p h\) define \(c_P=\frac12\log P,\ a=\log p,\ \Delta=c_P-a\).
Central \(\log P=L+O(\ell)\), so 
\[
  g-O(\ell)\le\Delta\le 2g,\quad B=\log h=2c_P-a=c_P+\Delta.
\]
If h squarefree k_h≥2, then full affine sum \(\sum_{d|h}\mu(d)(u-\log d)=0\), and exact complement
\[
  F_{B-u}(h)=\mu(h)F_u(h),\qquad
 F_u(h)=\sum_{d|h}\mu(d)(u-\log d)_+.
\]
Indeed change d to h/d and use \(x_+-(-x)_+=x\). Since p∤h, splitting d|P by presence of p:
\[
 D_1(P)=F_{c_P}(h)-F_{c_P-a}(h)
       =(\mu(h)-1)F_\Delta(h).
\]
Odd composite h ⇒ µ(h)=−1. Rough h^->z means every nontrivial divisor log≥3g>Δ (g eventually≫ℓ), hence \(F_\Delta(h)=\Delta\). Thus in sector \(D_1(P)=-2\Delta<0\) **for all odd Ω(h)≥3**, regardless of extra factors/log sizes. h prime k_h=1 fails affine identity; D1(P)=log p>0, must handle separately. 
Marker unique on this actual favorable sector: if two distinct p,p′∈P_g divide squarefree P, product≥\(N e^{-4g}\). Then rest P/(pp′)≤e^{4g}. But total Ω(P) even≥4, all factors including remaining ones >e^{3g}, so at least two extra factors product>e^{6g}, contradiction. Thus sums over qualifying (p,h) equal sector sum without overcount. For proving parity mass on all rough h (even or odd), can retain tuple counts; each P has at most2 shell markers as p^3>N for large N, sufficient boundedness. p itself polynomial≫z. Prime h case also unique in central, but only upper needed.

## 3. Actual half-main in this shell: marked comparison and unsigned Cramér (no BV through g-gap)

For nonnegative bounded ξ(p) on \({\cal P}_g\), define \(M(P)=\sum_{p∈{\cal P}_g,p|P}\xi(p)\), \(H_\xi=\sum_{p∈{\cal P}_g}\xi(p)/p\).
We will use ξ=1 or \(\xi(p)=(\frac12L-\log p)/g∈[1,2]\); either \(H_\xi\asymp g/L\). For these weights,
\[
 \begin{aligned}
  U_\xi &=\sum_{n∈I,(P,N)=1}\Lambda(n)\mu²(P)R_z(P)M(P)
    =(e^{-\gamma_E}+o(1))\frac{|I|S(N)}{\log z}\,H_\xi,\\
  V_\xi &=\sum \Lambda(n)\mu(P)R_z(P)M(P)=o(NS H_\xi/\log z).
 \tag{2}
 \end{aligned}
\]
Here \(R_z(P)=1_{P^->z}\), same as h rough because p≫z. Then odd h means even P (µ(P)=+1); half-main. This new parameter **does not** need unsigned ordinary BV on p v moduli, since v rough cutoff comparable to p's log gap g; standard BV would fail if \(\log v\approx3g\omega(v)\). Use actual marked compare and model both signed/unsigned. 

### 3.1 Marked prime−Cramér on new ϑ1 bands

All p markers polynomial >band primes. Thus on selected a small-band product, P=a h′, \(M(P)=M(h′)\) bounded≤2 sup ξ. R_z factor \(R_z(a)R_z(h′)\), legal multiplicative on a and arbitrary bounded on h′. Signed weight \(\mu(P)R_z(P)M(P)\) similarly factored for coprime a,h′, unsigned \(\mu²\) factored there. Bad band squares count N/f+N^o; each Λ weight≤L and M bounded and amplifier reconstruction sum≤1; multiply polyℓ choices T negligible. B46 derives B20/B23 amplifier for every fixed admissible ceiling ϑ1<.5. Hence for both signed/unsigned rough weights in (2), marked actual minus marked Λ_w ≪_A NL^-A. Unit condition absorbed into γ(h′); count n on non-unit case p^a with p|N N^o, negligible. New K0,w=L^{B_*} sufficiently large fixed, w≪z. 

### 3.2 Unsigned Cramér total, exact CRT and constant; relative shrinking shell

Use model \(\Lambda_w(n)=c_w 1_{(n,\prod_{q≤w}q)=1}\), \(c_w=\prod_{q≤w}(1-1/q)^{-1}\). For unit P, h rough z>w and marker p∤N, p>w; on h rough if q|N,q≤w, then h⊥q and p⊥q, n=N−ph nonzero mod q. Hence expand Cramér using e0 factors only q≤w,q∤N (exact on support). 
If h>N^0? h≥N^{.5+o(1)} central, so interval J_p length |I|/p. \(\mu²(ph), (ph,N)=1\) may temporarily omit for h rough and p∤N: h nonsqfree q>z, q²|h gives count ≤N/p ∑_{q>z}1/q²; p|h overlap ≤N/p²; h shares q|N only q>z, count ≤N/p ∑_{q|N,q>z}1/q≤N L/(p z). Multiply model weight ≤O(ℓ), sum p harmonic Hξ; all negligible relative NS Hξ/log z (z exp subpower, p polynomial). Good.
 
R_z(h) expand Bonferroni over all primes ≤z (including q|N; on support prior unit removal correct). m=O_A(ℓ) even. Omission absolute weighted by Λ_w and bounded M, integer counts N/v etc, factorial of H=O(ℓ) arbitrary log small. v product \(≤z^m=\exp(O(\ell L^\sigma))=N^{o(1)}\), count also N^o. |\(\sum_{v|h}\mu(v)\)|≤τ(h)≤τ(P) (partial trunc). Expand e0≤N^.01 squarefree w-smooth. Large e0 tail before v expansion, c_wτ(n)τ(P) and M bounded, actual integer count w-smooth-part huge by Rankin exp−cL^κ or stronger, Hölder fixed divisor moments ⇒ arbitrary log small, no multiply subpower many v tail. 
For fixed p, v|h, e0|N−ph, p∤e0 (p≫w), e0⊥N, if (v,e0)>1 impossible. Else CRT yields unique h class modulo v e0, count \(|I|/(p v e0)+O(1)\) since h interval n∈I. Total p count N^{1/2+o}, e0≤N^.01, v N^o, c_w polylog => floor error N^.51+o. Weight ξ bounded. Extend e0 to full by absolute \(\sum_{e0>N^.01}1/e0\) Rankin over w-smooth squarefree, beats log; main times Hξ. Extend v Bonferroni to all by factorial \((\sum_{q≤z}1/q)^{m+1}/(m+1)!\), and full e0 reciprocal product O(ℓ). Coprime v,e0 exact ⇒ finite local product:
\[
 c_w\prod_{q≤w,q\nmid N}(1-2/q)
       \prod_{q≤w,q|N}(1-1/q)
       \prod_{w<q≤z}(1-1/q)
 =
 \prod_{q≤w,q\nmid N}(1-1/(q-1))
       \prod_{w<q≤z}(1-1/q).
\]
No 2 root at q|N; no q=2 extra because N even; h rough includes q=2 if z>2. 
Relative to full \(V_z=\prod_{q≤z,q\nmid N}(1-1/(q-1))\sim e^{-\gamma_E}S/\log z\), factor ratio for q>w,q⊥N is \((1-1/q)/(1-1/(q-1))=1+O(1/q²)\), and for q|N>w remaining factor \((1-1/q)\), product tail \(1+O(L/w)\) (w=L^{B_*} large); q>z not relevant to full V_z except same uniform local tail as B48. Therefore unsigned Cramér full rough mass \(=(e^{-\gamma_E}+o(1))|I|S H_\xi/\log z\). Relative scale \(NS H_\xi/\log z\asymp NS/L\) (H≈g/L, log z=3g), all absolute arbitrary log errors negligible. This is explicit proof for shrinking shell, no assertion individual p AP relative from BV.

### 3.3 Signed Cramér and true/model U1 relative error

Signed full and U1 signed Cramér as B50, with h rough mask as above and exact U1 occupied-set expansion deduplicated union. Bonferroni aux v≤exp(O(ℓ L^ϑ1))=N^o, p≫all, l=pv, P=l j. \(\mu(P)=\mu(l)\mu(j)\) for squarefree and (j,lN)=1; orthogonal χ mod e0 using GRH reciprocal L bound σ=.75, uniform prefixes \((N/l)^{3/4}N^{.01}\). p aggregate ≤\(\sum_{p≤\sqrt N}(N/p)^{3/4}\ll N^{.875}\), e0≤N^.01 and v count N^o, model signed N^.895+o. Tail e0 before expanding v as above; exact union masks dedup, Bonferroni factorial. This gives signed full and marked model O_A(NL^-A).

For U1 (few marks of higher bands ϑ1), every allowed set missing all other bands; restrict missing primes above cutoff z (so disjoint from all rough primes≤z). Their harmonic \(H_>\ge \delta_>\ell+O(1)\), \(\delta_>=r_1(\vartheta_1-\sigma)>0\), \(r_1=\log c_1/\log(8c_1)\), by clipped geometric log bands and loglog z=σℓ+log3. p marker >all missing primes. Fixed p actual prime n= N−ph central, h≤N/p≥N^.5: use B50 two-root upper sieve h avoids q≤z,q⊥N and high missing Π. Product \(\ll (1/L)S/\log z ×L^{-\delta_>}\) (p leading divides n-form slope but p not a sieve prime; inverse p/φp ≤2 irrelevant). Weight Λ≤L, count ≪NS/(p log z)L^-δ>, sum ξ/p gives \(NS H_\xi/\log z L^{-\delta_>+o}\). Proper prime powers n total N^.5+o (p per P≤2) negligible. 
Model U1 rough mass: ordinary integer one-root sieve on h avoids all primes≤z and above-z missing, no constraint n needed for upper; elementary B28 sieve with h length ≍N/p and all subpower forbidden primes gives count \(\ll(N/p)/\log z\,L^{-\delta_>}\), times c_w≪ℓ, sum Hξ, polyℓ configurations ⇒ \(NS H_\xi/\log z L^{-\delta_>+o}\). 
Thus signed marked compare+model and true U1 negligible imply (2) signed. Unsigned marked compare plus model U1 negligible and true U1 negligible imply actual unsigned full leading Cramer (2). This is independent of squared cofactor high Ω or rough parity guess; no ordinary BV needed crossing gap. It correctly handles **shrinking Hξ** because unmarked estimates weighted fixed p and harmonic Hξ rather than global U bound. Marked comparison absolute NL^-A relative to expected NS/L sufficient. GRH comes in B20/B23 and signed model.

## 4. Exclude prime cofactor and compute signed D1

For fixed p, h prime and n=N−ph prime both central/ h∼N/p up to polylog. Ordinary two-linear-form upper sieve (B27/B32/B49) with h length J=N/p and n coefficient p, p∤N. Both primes≫J^.001, local product \(\ll S(Np)/L²\ll S(N)/L²\), J=n/p, Λ≤L:
\[
  \sum_{h\ {\rm prime},\,N-ph\ {\rm prime}\in I}\Lambda(N-ph)
  \ll NS/(p L).
\]
Proper prime powers n negligible globally. Sum over shell with bounded ξ gives \(O(NS H_\xi/L)\), compared to odd rough h mass \(\asymp NS H_\xi/(3g)\), ratio \(g/L=o(1)\). Thus odd cofactor half-main in (2) mostly true h odd **composite ≥3**. No need assert how prime+prime+prime coefficient distributes.

Use \(\xi(p)=(\frac12 L-\log p)/g\)∈[1,2]. By ordinary PNT over log shell (uniform p near exponential \(\exp(L/2-o(L))\), enough to handle shrinking relative log-width g/L):
\[
 H_\xi \sim \frac1g\int_g^{2g}\frac{u\,du}{L/2-u}
 \sim \frac{3g}{L}.
\]
Delete p|N loses reciprocal≤L/e^{L/2-2g}, negligible. For odd h rough composite, \(\Delta=g\xi(p)+O(\ell)\). Since ξ≥1, odd rough mass (unweighted) ≪NS Hξ/log z=NS/L, this O(ℓ) correction cost ≪NS ℓ/L=o(NS g/L). No replacement of \(P\) log by L outside central or when gap small; here g≫ℓ. 
On odd h squarefree composite, \(\mu(P)=+1\). Half-main of (2) and h-prime removal:
\[
 \sum_{P∈{\cal V}_g(I)}\Lambda(N-P)\Delta
   =(\tfrac12 e^{-\gamma_E}+o(1))
      \frac{|I|S g}{3g}\frac{3g}{L}
   =(\tfrac12e^{-\gamma_E}+o(1))|I|S\,g/L.
\]
Uniqueness of p from §2 means true physical sum, not weighted tuple double counting. Multiply D1=-2Δ: exact leading (1). 
**Sign and limitation.** This sector is favorable in original E=-Σ Λ µ(P)D1 since µ(P)=+1 and D1<0, original U0 (all factors >z). But the competing semiprime hprime in same shell yields positive D1≈L/2; although hprime *count* is negligible vs rough odd-composite count, its D1 per integer larger by L/g. Upper hprime weighted D1 budget can still be \(O(NS g/L)\), same scale as favorable (1). Do not discard that opposite contribution based on count, do not claim full signed shell cancellation. Also total favorable NS g/L=o(NS) for σ<.5, so by itself far from Goldbach pointwise NS-scale budget. It improves earlier B36 vanishing positive-sector order using genuine odd cofactor rough parity at near-half shell. Main even ≥4 may include many factors; no exact k4.

## 5. finite exact verification

[verify-B51.mjs](verify-B51.mjs), [verification.json](verification.json): actual V8 1920 exact integer-log centered D1=-2g instances with odd≥3 rough cofactor, 100 exact second-marker incompatibility inequalities. No Lean run in this branch. Analytic model/actual prime asymptotic not inferred from finite checks.
