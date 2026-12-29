# B49：真实 Fourier 紧频谱可化为 polynomial-rough 有界因子，增长频率的最小素因子尺度双边楔

2026-12-29｜接 [B43 actual Fourier](../../43-centered-fourier-frequency/B43/B43-centered-Fourier-true-high-tail-zh.md)、[B44 joint order/frequency wedge](../../44-fourier-order-wedge/B44/B44-true-infrared-order-frequency-wedge-zh.md)、[B46 near sqrt-log cutoff](../../46-near-square-root-frequency/B46/B46-reparameterized-center-and-near-sqrt-log-frequency-GRH-zh.md)、F3 physical first-six ratio。本文新增**真正 Λ** 的条件单个素因子 upper bound（Henriot uniform linear coefficient 直接检查），将 compact signed frequency 低因子幅度小的部分控制成 O(a NS) 而非只靠定性猜测：紧频谱的实际困难确实可压到 polynomial rough、有界 Ω 的算术扇区。进一步在 surviving growing frequency 约束最小 log-prime 在 \(L/\tau^{1.3}\) 至 \(L/\tau^{.75}\) 之间（误差随 lower τ0 任意小）。全部误差是无条件 actual upper；使用 B46 whole reduction 仍条件于 GRH。**没有**求出 polynomial rough sector 的真 signed main、没有将 B48 的 subpower rough parity 硬代入 polynomial threshold。

## 1. 支持、归一、目标

令 \(N\) 偶、\(L=\log N\)，\(P=N-n\)，中央域 \(n,P≥N/L^C\)，I任意区间。令 \(\mathcal A\) 为任意 actual unit squarefree composites subset（可含 Uη, rough 等任意物理限制）。Normalized \(\tau=tL\)，\(\beta_p=\log p/L\)，
\[
 W_\tau^\sharp(P)=\prod_{p|P}2i\sin(\tau\beta_p/2),\quad
 g_\tau(p)=|2\sin(\tau\beta_p/2)|.
\]
Real P actual, unsigned estimates upper signed integrated errors. Define
\[
 {\cal T}(J;{\cal B}(\tau))=
     L\int_J\sum_{P\in\mathcal A\cap\mathcal B(\tau)}\Lambda(N-P)
          |W_\tau^\sharp(P)|\,\frac{d\tau}{\tau²}.
\]
Here additional physical filter may depend on τ (pointwise nonnegative bounds, unlike B45 signed oscillatory tail).
 
**定理（unconditional）**：
1. For any fixed T≥1, \(0<a≤1/10\) fixed,
\[
 \boxed{{\cal T}((0,T];\,p_{\min}(P)≤N^a)\ll_T a NS+N^{1/2+o(1)}.}\tag{1}
\]
Consequently \(\tau≤T\) compact contribution of actual signed Fourier can be restricted to \(p_{\min}>N^a,\ k≤1/a\), with arbitrarily small NS-scale tolerance by fixed a small. Not asserting prime pair main on this residual, simply controlling all others.
2. For any \(T_0≥10\) sufficiently large fixed, \(T_0≤T_1≤L^{.6}\) (e.g. B46 residual upper \(T_1=L^{1/2+\eta}\), fixed η<.1),
\[
 \boxed{
 {\cal T}([T_0,T_1];\ \log p_{\min}(P)≤L/\tau^{1.3}
       \ {\rm or}\ \log p_{\min}(P)>L/\tau^{.75})
 \ll NS T_0^{-.02}.
 }\tag{2}
\]
Both joint filter bounds **actual** and absolute; no random independence or signed transfer. Proper prime powers treated separately below.

## 2. Uniform fixed-prime conditioning actual upper via corrected Henriot

Let prime \(p\le N^{1/10}\), p⊥N. For any squarefree multiplicative g(q) with \(0≤g(q)≤C_0\) fixed, \(P=p h\) on squarefree P ⇒\((h,pN)=1\), \(|g(P)|=g(p)g(h)\). We need 
\[
 \boxed{
 \sum_{\substack{n\in I,\ n\text{ prime}\\ P=p h,\mu²(P)=1,(P,N)=1}}
   \log n\ g(h)
 \ll_{C_0}\frac{NS(N)}{pL}
       \exp\left(\sum_{q≤N,q\nmid pN}g(q)/q\right).
 }\tag{3}
\]
Proof via actual linear forms, corrected Henriot 2012 Theorem5/Corollary1 plus 2014 Erratum (full original links in B43; not using any lower-bound hypothesis). Write h variable central \(h\in[N/(pL^C),N/p]\) and actual n=N−p h prime, n≥N/L^C. Forms \(Q_1(X)=N-pX,Q_2(X)=X\), both primitive (p⊥N), leading coefficient of product −p and squarefree discriminant \(D^*=N²\), coefficient norm O(N) (p<N). Use
\[
  f_1(n)=1_{P^-(n)>N^{1/100}},\qquad
  f_2(h)=\mu²(h)1_{(h,pN)=1}g(h)
\]
nonnegative multiplicative fixed-growth class: \(f_2(q^j)=0,j≥2\), \(f_2(q)≤C_0\), \(g(h)≤C_0^{\omega(h)}=O_{\varepsilon,C_0}(h^\varepsilon)\). \(F=f_1 f_2\) has required submultiplicativity across coprime tuples, equality. No f2 lower bound needed. h dyadic intervals x≈h≥\(N^{.9}/L^C\), y∼x, coefficient hypothesis \(x>C\|Q\|^{\delta_H}\) with δ_H=1/2, α_H=1/2, ε_H fixed small of Henriot; uniform p. Covers h up to N/p by dyadic blocks, can positively enlarge to full intervals with |Q1| (nprime positive in actual target); Q1 cannot be zero at integer h since p⊥N. Sum x over dyadic blocks O(N/p), log x≍L uniform p≤N^.1. f1(n)=1 for actual central prime n>N^.01.

Local densities for q>2:
- if q∤pN, both roots distinct ⇒ρ=2;
- q|N, q≠p, roots coincide at h≡0, ρ=1;
- q=p, Q1=N unit no root, Q2 unique h≡0 ⇒ρ=1.
Thus \(\prod_{2<q≤x}(1-\rho(q)/q)\ll S(N)b(p)/L²\), \(b(p)=(p-1)/(p-2)≤2\) because p≥3 (N even, p⊥N). Missing bad q>x only makes this upper conservative.
Corrected ∆ at bad primes dividing leading coefficient×discriminant p N²: if q|N, f2(q^j)=0 and first-form forced q with no second-form factor violates corrected CRT (0.1); if q=p, f2 forced factor zero, while f1 forced q impossible since Q1≡N mod p; hence only no-bad-factor term contributes1 (if using older upper version, at worst O(1) from p and from large q|N>N^.01 finite as B43, but corrected version exact). This verifies no \(\Delta\) growth from product N and coefficient p. Good-prime Euler upper from Cor1 factors after relaxing coprime tuples as B43:
\(\exp(\sum_{q≤N/p}f_1(q)/q+\sum g(q)/q+O_{C_0}(1))\).
f1 harmonic over q>N^.01 is O(1); higher prime powers f1≤1 give O(1) as q^-2, f2 squarefree. Roots of linear forms mod q^j good count1. Thus sum f1(n)f2(h) ≤O((N/p)S/L² exp(sum g/q)), multiply true log n≤L, (3). This is genuine actual prime bound for conditioning p, not probability assumption on divisibility.

Proper prime powers n counted **globally before outer p sum**: there are N^.5+o(1), each \(|W_\tau(P)|≤2^{\omega(P)}≤d(P)=N^{o(1)}\), number of candidate p|P at most ω(P)≤O(L). Thus aggregate proper-powers error \(N^{1/2+o(1)}\) independent τ. For τ≤1 and composite k≥2, \(|W_\tau|\le\tau²\) (β_p≤1), so their contribution integrates near0 with same N^.5+o times polynomial L; no artificial τ^-2 divergence. For all τ≥1 integrate factor L/T0, negligible versus NS T0^-.02 even if T0 polylog. 

## 3. Compact frequencies: eliminate any small polynomial factor

Fix T≥1. First \(1≤\tau≤T\). \(\sum_{q≤N}g_\tau(q)/q≤(\tau/L)\sum_{q≤N}\log q/q\ll T\), by gτ(q)≤τβ_q, Mertens. Apply (3) with g=gτ on h, then multiply by gτ(p). True prime n, union bound any p≤N^a (subset \(\mathcal A\) may drop any extra conditions positively):
\[
 \begin{aligned}
 \sum_{\substack{P\in\mathcal A\\p_{\min}≤N^a}}\Lambda(N-P)|W_\tau^\sharp(P)|
 &\ll_T \frac{NS}{L}\sum_{p≤N^a}\frac{g_\tau(p)}p+N^{1/2+o(1)}\\
 &\ll_T a\,\frac{NS}{L}+N^{1/2+o(1)}
 \end{aligned}
\]
since \(\sum_{p≤N^a}\log p/p\ll aL\) (a fixed positive). 
For \(0<\tau≤1\), on k≥2 and P=p h, h>1; 
\(g_\tau(p)\prod_{q|h}g_\tau(q)≤\tau^k\beta_p\prod_{q|h}\beta_q≤\tau²\beta_p \prod_{q|h}\beta_q\) (β_q≤1). Apply (3) with g(q)=β_q, \(\sum g/q=O(1)\), multiply τ² β_p, sum p≤N^a:
\[
 \sum_{P\in\mathcal A,p_{\min}≤N^a}\Lambda|W_\tau^\sharp|
   \ll \tau²(a NS/L+N^{1/2+o(1)}).
\]
This retains k≥2 composite support; prime P k=1 invalid τ² factor and already separate favorable half main. Multiply normalized \(L\int d\tau/\tau²\): for (0,1] cancel τ², for [1,T] integral bounded. Get (1), proper-power N^.5+o times L absorbed. a fixed (can take arbitrarily tiny after T fixed); constants in main uniform for 0<a≤.1 (Mertens and Henriot margins uniform). Stronger than merely truncating Ω by moment bounds: compact actual remaining has **all** prime exponents ≥a, \(\omega(P)≤1/a\). But actual Λ signed distribution of polynomial rough complements unknown; B48 subpower proof cannot be applied there.

## 4. Growing τ: small-min and large-min discarded

Take τ≥T0 sufficiently large (e.g. T0≥10 ⇒ τ^-1.3≤.1). Upper T1≤L^.6. B44 harmonic estimate, independent of band masks:
\[
 \sum_{q≤N}g_\tau(q)/q≤m\log\tau+O(1),\qquad m=4/\pi .
 \tag{4}
\]
Indeed split q≤exp(L/τ) (small phase O(1)), then classical ζ-PNT and bounded periodic primitive of \(2|\sin(v/2)|\), log q≥L^.4, t=τ/L≤1, integration harmonic error O(1), mean m logτ. Uniform τ in range.

### 4.1 too-small minimum

If \(p_{\min}≤\exp(L/\tau^{13/10})=N^{\tau^{-13/10}}\), apply (3) for p≤that cutoff (≤N^.1) with gτ and (4); factor
\[
 \sum_{p≤\exp(L/\tau^{13/10})}\frac{g_\tau(p)}p
 \le\frac{\tau}{L}\sum_{p≤\exp(L/\tau^{13/10})}\frac{\log p}p
 \ll\tau^{-3/10}.
\]
The bound uniform even if cutoff small (if empty no contribution), actual τ≤L^.6 gives log cutoff≥L^.22→∞. Hence actual weighted amplitude ≤\(NS/L\cdot\tau^{m-.3}+N^{1/2+o}\). Integrate normalized \(L\int_{T_0}^{T_1}d\tau/\tau²\), main ≤\(\frac{NS}{1.3-m} T_0^{m-1.3}\ll NS T_0^{-.02}\) since \(m<1.274<1.3\). No cancellation assumption, conditioning actual prime p is rigorous.

### 4.2 too-large minimum

If \(p_{\min}>\exp(L/\tau^{3/4})\), define nonnegative multiplicative g with prime values \(g_\tau(q)1_{\log q>L/\tau^{3/4}}\), zero on prime powers (sqfree) and q|N. B43 full actual upper (no need conditioning p) gives \(NS/L\exp(\sum g/p)\). Since log lower q≥\(L^{1-.75*.6}=L^.55\), t=τ/L and \(t\log q\ge\tau^{1/4}\ge1\), uniform PNT and bounded primitive (B43 Lemma) yield
\[
 \sum_{q≤N,\log q>L/\tau^{3/4}} g_\tau(q)/q
   =\tfrac34 m\log\tau+O(1).
\]
Thus amplitude bound ≪\(NS/L\cdot\tau^{.75m}+N^{1/2+o}\). Integral ≤\(NS(1-.75m)^{-1}T_0^{.75m-1}\ll NS T_0^{-.04}\) since .75m<.956. Combine with §4.1 and global proper-powers error, get (2). 
Exact arithmetic check using \(m<637/500\): \(m-13/10<-13/500=-.026<-.02\) and \(.75m-1<-89/2000=-.0445<-.04\); verifier confirms.

## 5. Combined low-frequency actual challenge

Under B46 choose near-limit bands given η and take τ≤L^{.5+η}. Its high tail beyond that cutoff is signed integrated on each fixed physical subset and o(NS); B44 IR/outer k wedge negligible in absolute integral, holds all subsets. F3 log-factor ratio deletion on fixed physical subset can combine using B46 same-subset high tail (full signed center integral negligible on F3 gap); as B45 caveat, remove entire compact+growing low-frequency joint integral on gap sector, not falsely conclude each partial integral separately negligible.
Now for fixed large T0,T and fixed small a, within arbitrarily small constant NS-scale errors, genuine remaining physical/Fourier contributions can be arranged as:
- compact \(\tau∈[0,T_0]\): all factors \(p>N^a\), Ω(P)≤1/a bounded. Optionally further B44 compact Ω-tail; actual signed main over these polynomial rough numbers unknown.
- growing \(\tau∈[T_0,L^{.5+\eta}]\): \(\frac12\log \tau<\omega(P)<2.3\log\tau\) and the phase-relevant smallest factor
\[
 \boxed{\frac L{\tau^{1.3}}<\log p_{\min}(P)≤\frac L{\tau^{.75}}.}
\]
Additional F3 condition for k≥6: \(\log p_6<\ell\log(2+\ell)\log p_1\) after same physical-subset full signed-gap removal. Thus genuine surviving prime-factor logs localize with frequency; no assumption of oscillation independence. Keep \(\Re W_\tau^\sharp(P)\) with all signs. True prime P favorable half main separate, semiprime and even≥4 actual sign unknown. 
B48 parity equidistribution is to **subpower** rough cutoff \(e^{L^{.5-\epsilon}}\) and fixed polynomial tuple markers of total exponent<.5, not all polynomial rough prime factors. Compact sector of (1) would require that stronger distribution or a comparable true signed main at polynomial factor scale. This is precisely the remaining obstacle, not evidence that Goldbach proven.

## 6. exact finite check

[verify-B49.mjs](verify-B49.mjs), [verification.json](verification.json): actual V8 two exact rational exponent inequalities. No Lean execution, no numerical phase independence used.
