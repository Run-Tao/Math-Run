# B44：真实 signed centered Fourier 的 infrared、固定阶紧频谱与 growing Ω/log-frequency 窄楔定位

2026-12-29｜接 [B43 true high-frequency tail](../../43-centered-fourier-frequency/B43/B43-centered-Fourier-true-high-tail-zh.md)。本稿继续控制 actual Λ 的 signed remainder，保留所有 surviving even-signed contributions（不把 favorable terms 扔掉）。先消去 infrared，然后给 compact normalized frequency 上 growing Ω 的统一小尾、fixed Ω 的大频率尾，最后将可能仍大的 joint growing frequency/order 部分限制于明确窄楔。全部 absolute tail estimates 无条件；若用在 B29 原余项仍条件于 GRH。**不提供剩余楔内的 signed cancellation，也不从固定阶 localization 宣称每阶已求值。**

## 1. Normalization 和 actual weighted multiplicative upper input

沿 B43 中央区 n,P=N−n≥N/L^C、I 任意区间，L=log N。令 normalized frequency \(\tau=tL\)（与 divisor function 区分，后者写 d(P)），\(\beta_p=\log p/L\)，
\[
 W_\tau^\sharp(P)=\prod_{p|P}2i\sin(\tau\beta_p/2),\quad
 g_\tau(p)=|2\sin(\tau\beta_p/2)|,\quad
 \frac{dt}{t^2}=L\frac{d\tau}{\tau^2}.
\]
squarefree P>1；sum over composites includes ω(P)≥2. 设 \(\mathcal A\) 为中央 unit, squarefree physical composites \(P\) 的任何子集（I, U0, rough mask, even only 等均可）；全部下述 upper 可扩到 full unit squarefree P。定义正量
\[
 \mathcal T(J;V)=L\int_J\sum_{\substack{P\in\mathcal A\\\omega(P)\in V(\tau)}}\Lambda(N-P)|W_\tau^\sharp(P)|\,\frac{d\tau}{\tau^2}.
\]
这只是 signed Fourier integral 的 error majorant，最终仍保留 \(\Re W^\sharp\) 的真实符号，odd k terms 自动零。

B43 (4) 的 corrected Henriot Theorem5/Corollary1 proof 对任意 nonnegative squarefree multiplicative local weights \(h(p)≤C_0\) 同样成立，固定 C0：
\[
 \sum_{\substack{P\ {\rm central},(P,N)=1\\\mu²(P)=1}}\Lambda(N-P)h(P)
 \ll_{C_0} \frac{NS(N)}{L}\exp\Big(\sum_{p≤N,p\nmid N}h(p)/p\Big)+N^{1/2+o(1)}.
 \tag{1}
\]
用 B43 两线性 forms \(Q_1=n,Q_2=n-N\), \(f_1=1_{P^-(n)>N^{.01}}, f_2=\mu²(P)h(P)1_{(P,N)=1}\)。bad p|N corrected joint local factor=1（f2 zero 或 forbidden CRT），squarefree model无额外 S 次幂。常数只依固定 C0, C 等。proper prime powers n 的数 N^.5+o(1)，\(h(P)≤C_0^{ω(P)}=N^{o(1)}\) uniform，故 error 独立 \(\tau\)。无须 GRH 或 BV。

## 2. Infrared true bound 与 compact Ω-tail

若 \(0<\tau≤1\), 则 \(g_\tau(p)≤\tau\beta_p\)，故对 composite k≥2
\[
 |W^\sharp_\tau(P)|≤\tau^k\prod_{p|P}\beta_p≤\tau² g_0(P),
 \qquad g_0(p)=\beta_p .
\]
对任意 fixed \(\rho≥1\)，(1) 应于 \(h(p)=\rho\beta_p\)；用 Mertens/PNT \(\sum_{p≤N}\beta_p/p=L^{-1}\sum\log p/p=O(1)\)。so
\[
 \sum_{P\in\mathcal A}\Lambda(N-P)\rho^{\omega(P)}|W^\sharp_\tau(P)|
 \ll_\rho \tau²(NS/L+N^{1/2+o(1)}).
 \tag{2}
\]
对 \(0<\epsilon≤1\) 取 ρ=1，归一 integral:
\[
 \boxed{\mathcal T((0,\epsilon];{\rm all})\ll \epsilon NS.}\tag{3}
\]
N^.5 term同样 \(\ll\epsilon N^{.5+o}L=o(\epsilon NS)\)。没有小 τ 发散；关键是 composite k≥2，不能将 prime P 的 k=1 混入。
对 compact \([\epsilon,T]\) 及整个 (0,T], T≥1 fixed，固定任意 \(\rho>1\)，下节的 harmonic bound \(∑g_\tau(p)/p≤2\log \tau+O(1)\) 给 \(\rho^{\omega}\) weighted sum \(O_\rho(NS\tau^{2\rho}/L+N^{.5+o})\)。于是由 \(1_{k≥K}≤\rho^{k-K}\), 结合 (2):
\[
 \boxed{\mathcal T((0,T]; k≥K)\ll_{\rho,T} \rho^{-K}NS.}\tag{4}
\]
K 可以随 N 变，因为 pointwise tilt 不变，常数不依 K。这样 fixed normalized frequency compact 上，所有高 Ω 的 combined true contribution tail 可以任意压小；包括 positive/negative signs，绝无 cherry-pick。

## 3. Elementary harmonic estimate for all τ≥1, universal wedges

对 τ≥1：
- 若 τ≤L，分 \(p≤\exp(L/\tau)\)（g≤τlogp/L，贡献 \(O(1)\) from \(\sum_{p≤x}\log p/p\ll\log x\)）与其余 p≤N。后段 g≤2，Mertens harmonic ≤\(2(\log L-\log(L/\tau))+O(1)=2\log\tau+O(1)\)（若 cutoff exp(L/τ)≤2 亦 O(1) harmless）。
- 若 τ>L，total ≤2ℓ+O(1)≤2logτ+O(1)。

所以 uniformly all τ≥1,
\[
 \sum_{p≤N}\frac{g_\tau(p)}p≤2\log\tau+O(1).
\]
对任意 fixed ρ>0，用 (1) for \(h(p)=\rho g_\tau(p)\le2\rho\) 得 true tilted sum
\[
 \boxed{\sum_{P\in\mathcal A}\Lambda(N-P)\rho^{\omega(P)}|W^\sharp_\tau(P)|
 \ll_\rho NS\,\tau^{2\rho}/L+N^{1/2+o(1)}.}\tag{5}
\]
各 dyadic frequency block \(\tau∈[T,2T]\), T≥1，积分 factor L∫ dτ/τ²≪L/T。若限制 low orders \(k≤c\log\tau\), choose 0<ρ<1:
\(1_{k≤c\log\tau}≤\rho^{k-c\log\tau}\). 若 high orders \(k≥b\log\tau\), choose ρ>1, \(1_{k≥b\log\tau}≤\rho^{k-b\log\tau}\). 通式 dyadic main exponents
\[
 2\rho-1-c\log\rho\quad(\rho<1),\qquad
 2\rho-1-b\log\rho\quad(\rho>1).
 \tag{6}
\]
因为 \(\tau\asymp T\)，τ power可用 T power with fixed constant。prime-power remainder 同时乘 \(N^{1/2+o(1)}L T^{-1-c\log\rho}\) 或 \(N^{1/2+o(1)}L T^{-1-b\log\rho}\)；以下皆 negative exponents 并可积分到∞。

取 coarse \(c=1/10,\rho=1/4\)，main exponent \(-1/2+(1/10)\log4<-0.36\) by log4<1.4；prime-power exponent <−.86。取 \(b=8,\rho=2\)，main \(3-8\log2<-2.5\) by log2>.69，prime-power exponent <−6.52。sum dyadic over T≥T0≥1 gives
\[
 \boxed{\mathcal T([T_0,\infty);\, k\le .1\log\tau\ {\rm or}\ k\ge 8\log\tau)
 \ll NS\,T_0^{-.36}.}\tag{7}
\]
若任何 threshold noninteger，indicator definition unchanged；e.g. low-order k=2 条件在 τ large enough才生效，small T0 bound 仍成立。真正全 prime powers error 不超过 N^.5+o L times corresponding decreasing powers，absorbed uniformly T0≥1。任意 fixed finite K 还直接由 (5) ρ=1/4 得
\[
 \boxed{\mathcal T([T,\infty);\,k≤K)\ll 4^K NS T^{-1/2},\quad T≥1.}\tag{8}
\]
这说明任何固定阶真实 signed contribution 可以截到 ε≤τ≤T，infrared/far-tail errors 可任意小；中间仍是未求值的 true prime correlation，不声称 now asymptotic per order。

## 4. B43 surviving normalized range 的 sharpened wedge

B43 用原 B28-compatible bands \(ϑ=1/4,κ=.001,c_{\rm band}=8^{1000}\) 将 \(\mathcal U_0\) 的 high Fourier t≥L^−.03 absolute tail 控成 \(NS L^{-.01}\)。因此 surviving normalized τ≤\(L^{.97}\)（本节 harmonic bound自身不需要 marks，但最终 cutoff requires actual U0）。在 **1≤τ≤L^.97** 上，实际 mean 可以用 \(m=4/\pi\) 而非2。设 \(u_0=L/\tau≥L^{.03}\)。至 exp(u0) 的 primes 由小相位 g≤τ logp/L 贡献 O(1)；以上 p∈[exp(u0),N]，B43 (6) 的 uniform ζ zero-free PNT integration by parts（此时 t=τ/L≤1）以及 periodic primitive (5)，给
\[
 \sum_{p≤N}g_\tau(p)/p
 \le O(1)+\int_{u_0}^{L}g(tu)\frac{du}{u}+o(1)
 =m\log\tau+O(1),
 \tag{9}
\]
因为 \(tu_0=1\), periodic residual O(1). 对 τ=1 endpoint 无问题。p|N 删除只会减小。由 (1) 得 (5) 改 \(\tau^{m\rho}\)，(6) 改 \(m\rho-1-c\log\rho\) / \(m\rho-1-b\log\rho\)。严格 admissible choices:
- \(c=1/2,\rho=2/5\)：\(m\rho-1+\frac12\log(5/2)<-.03\) by \(m<1.274,\log(2.5)<.917\), upper \(-.0319\)。
- \(b=23/10,\rho=9/5\)：\(m\rho-1-\frac{23}{10}\log(9/5)<-.05\) by \(\log(1.8)>.587\), upper \(-.0569\)。
log bounds elementary (e.g. atanh log expansion \(2\sum_j((x-1)/(x+1))^{2j+1}/(2j+1)\) with positive geometric tail; 2.5/1.8 both <3). prime-power exponents more negative (<−.54 and <−2.35), uniform. On final incomplete dyadic block ≤L^.97 the same estimate (restrict integral). Summing:
\[
 \boxed{\mathcal T([T_0,L^{.97}];\,
       k≤\tfrac12\log\tau\ {\rm or}\ k≥\tfrac{23}{10}\log\tau)
       \ll NS T_0^{-.03}.}\tag{10}
\]
empty interval when T0>L^.97. This is an **actual joint growing-frequency/order wedge**. No cancellation assumption within it, no sign dropping. Compared with coarse universal (7), wedge now narrow [.5,2.3] because exact mean4/π in admissible range. In particular large surviving τ growing with N can only have log-growing Ω in a controlled range; all larger and smaller orders can be absorbed in arbitrarily small NS-scale tolerance by taking T0 large fixed.

## 5. Combined remainder localization, actual sign preserved

In B43 signed E rewrite (conditional B29), let \(C(P,\tau)=\Re W_\tau^\sharp(P)\). For any fixed ε∈(0,1), T0≥1, ρ>1, K≥2, partition full residual integral into:
1. compact \(\epsilon≤\tau≤T_0,\,k<K\), retaining every true signed C(P,τ);
2. growing frequency \(T_0<\tau≤L^{.97}\), wedge \(\frac12\log\tau<k<2.3\log\tau\), retaining every true signed C(P,τ);
3. all remaining contributions controlled by (3)(4)(10) and B43 high cutoff.

The composite signed term in E then is
\[
 \frac{L}{\pi}\int_{\epsilon}^{T_0}
     \sum_{\mathcal U_0,\,\mu²,\ 2≤k<K}\Lambda C(P,\tau)\frac{d\tau}{\tau²}
 +\frac{L}{\pi}\int_{T_0}^{L^{.97}}
     \sum_{\mathcal U_0,\,\mu²,\ .5\log\tau<k<2.3\log\tau,\ k≥2}
       \Lambda C(P,\tau)\frac{d\tau}{\tau²}
 +O\!\Big(NS[\epsilon+C_{\rho,T_0}\rho^{-K}+T_0^{-.03}+L^{-.01}]\Big).
\]
Distinct even \(k\) can contribute either sign depending t/P; no assumption that semiprime plus all positive high-even D1 falls under NS budget. Prime P's favorable \(+\frac12 G_\Lambda\) stays outside; odd composite real W exactly0. Choose fixed ε tiny,T0 large then K large; error as small multiple of NS as desired for sufficiently large N. Surviving compact true finite Ω and genuine growing wedge remain actual arithmetic unknown: this is a localization theorem, **not a proof of pointwise Goldbach nor a full signed bound**.

This also shows fixed k modeled average integrals have a principled tail scale in the actual setting, useful for future comparison to F4 integrals; no claim F4 expected-model positivity is established from (10). Further progress must exploit true Λ correlation within the wedge or genuine signed main term, not remove unfavorable terms alone.

## 6. exact finite arithmetic

[verify-B44.mjs](verify-B44.mjs), [verification.json](verification.json): four rational inequality checks for coarse and sharp wedges, using stated elementary log bounds. Actual V8 passes. No numerical integral or Lean run; analytic upper bound rests on B43's literature-verified corrected Henriot plus elementary harmonic/PNT estimates.
