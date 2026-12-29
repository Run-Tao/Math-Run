# B35：独立高带上的真 prime–multimarked P，精确偶/奇 Ω 计数与微小真实 parity gap（GRH）

2026-12-29｜接 [B20 reflected amplified comparison](../../20-reflected-prime-cramer/B20)、[B33 centered powers](../../33-centered-power-geometry/B33/B33-centered-powers-and-large-factor-positive-GRH-zh.md)、[B34 rough centered residual](../../34-rough-centered-residual/B34/B34-single-small-prime-elimination-GRH-zh.md)。本稿不再只给 unsigned moments：用另一组选中的**不交高 bands**，在原 B34 剩余 y-rough、few-mark physical P 中，证明确切偶数 Ω、或确切奇数 Ω 的真实 prime counterpart 计数与 centered high-power 的正贡献。得到一条诚实的、随 N 缩小的 actual parity-selective lower gap。dominant large prime 意味 D1=0；**不声称**固定比例 parity gap 或 exact k4、Goldbach。

## 1. 参数与真计数对象

原 bands \(\mathcal B_0\)（B33/B34）prime upper ≤exp(L^{ϑ0})，y=exp(L^σ)（σ<δ<ϑ0），U0 表示原少标且 unit 条件。取另一套 B20/B23 合法参数 ϑ0<ϑ1<1/2，0<κ1<min(ϑ1,(1−2ϑ1)/3)，c1>1 固定（可 c1≥2）。新 bands w_i 标准 start \(L^{\kappa_1}\)，相邻 w 倍率 \(8c_1\)，upper c1 w_i≤L^{ϑ1}，每带 p⊥N。**只选择最后 K 个 bands**，K固定且足够大使 B20 amplified comparison 的原 proof 达所定精度；K 可选奇或偶（原 proof 的条件为固定充分大 K），不用说两个 ambient families 全部不交。最后 K bands 各尺度 \(w_i\asymp_{K,c_1}L^{\vartheta_1}\)，min selected prime ≥exp(c_* L^{ϑ1})，故所有选带 primes >max(y,原 bands upper)。若特意要求两套 ambient 家族不交，也可选小的原 ϑ0<1/5 且 κ1>ϑ0，然而没有数学需要。

记所选 bands 为 \(\mathcal P_1,\ldots,\mathcal P_K\)，
\[
 A_T=\left\{\prod_{i=1}^K p_i:p_i\in\mathcal P_i,\ p_i\nmid N\right\},\qquad
 V_i=\sum_{p\in\mathcal P_i,p\nmid N}\frac1p,\quad
 W_i=\sum_{p\in\mathcal P_i,p\nmid N}\frac{\log p}p.
\]
a∈A_T squarefree, a⊥N, a≤exp(O_K(L^{ϑ1}))=N^{o(1)}。I任意中央整数子区间，n,P=N−n≥N/L^C。考虑真双 primes n,h 且 \(P=a h\)，h prime 和 (P,N)=1。因 h≥N/(a L^C)=N^{1-o(1)}≫exp(L^{ϑ1})，a 恰是从 P 中提取每 selected band 的唯一 prime，h 唯一且最大。故没有 divisor multiplicity、没有近边界 prime power 冒充；\(\omega(P)=K+1\) **恰好**，所有这些 P 原 marked bands count 0，且 y-rough。原 few-mark+rough remainder 的合法支撑。

## 2. 精确加权计数（GRH；真实 Λ，不是模型）

任意 nonnegative multiplicative \(\xi(a)=\prod_i\xi_i(p_i)\)，各 ξ_i∈[0,1]。在 B20 actual reflected amplified comparison 的 \(F(P)=\sum_{a h=P,a\in A_T}\xi(a)\gamma(h)\) 中取 \(\gamma(h)=1_{h\ {\rm prime}}\log h/L\)（≤1，实际 h≤N），unit mask、中央 interval 如 B23。于是
\[
 \sum_{\substack{a h=N-n\\a\in A_T,\ h\ {\rm prime},(P,N)=1,n\in I}}
      [\Lambda(n)-\Lambda_w(n)]\xi(a)\log h
 \ll_A NL^{-A}
\]
（选择 B20 目标比 A 大1；取 w=L^B sufficiently large，second family admissible）。这是另一套 band comparison，尚未要求原 Λ prime exactly；proper prime powers n 的 weighted contribution \(N^{1/2+o(1)}\)，因为每 P 本 sector 至多唯一 a,h（或粗 τ(P) 亦可）；所以可在 actual Λ 结果中删去。

Cramer model 计算：w polylog 且 selected primes≫w，e|Π_w ⇒ (a,e)=1。对固定 a，h区间 \(J_a=(N-I)/a\)，长度 \(|I|/a+O(1)\)。h prime≫w。若 e|N-ah 且 (e,N)>1，某 p|e,N 迫使 p|h，矛盾；所以仅 (e,N)=1，且 h≡N a^-1 mod e 是 reduced class。unit h⊥N 可保留，也可先删 h|N 的有限 prime 例外：每 a 至多 O(L) 这种 h，总 N^o 权，超对数小。

展开 \(\Lambda_w=c_w\sum_{e|\Pi_w}\mu(e)1_{e|N-ah}\)，截 e≤N^.01。大 e尾在**全 a、h 的 sum**预处理：坏 n 的 small-prime radical>N^.01 由 B31 §3 fixed σ Rankin 给 N^{1−c+o(1)}；每 n 的 a-divisor 重计≤τ(P)（本 sector 实际唯一），h weight≤L，e tail absolute≤c_w τ(n)，用 fixed divisor moments/Hölder 得任意 log 小。不能在 a 上乘单项任意 log error。

Dirichlet GRH twisted PNT 对 e≤N^.01、h 区间两前缀，一致
\[
 \sum_{\substack{h\in J_a,\ h\ {\rm prime}\\
                  h\equiv N a^{-1}\bmod e}}\log h
     =\frac{|I|}{a\phi(e)}+O((N/a)^{1/2}L^2+1).
\]
proper prime powers h 在 Λ 形式的 PNT 可从误差直接扣，仍此界。a 的数 N^o、e≤N^.01，乘 c_w polylog，总 PNT error≤N^{.51+o(1)}（故任意 log 小），无需 a 固定或区间相对误差。main e 可扩全 Π_w：\(\sum_{e|\Pi_w,e>N^{.01}}1/\phi(e)\ll N^{-c+o(1)}\)（同 Rankin，以 ∏(1+p^s/(p−1)) 的 fixed s≪1/B 绝对矩），乘 \(\sum_{a}\xi(a)/a≤\prod V_i=O_K(1)\) 聚合。

局部系数精确
\[
 c_w\prod_{\substack{p\le w\\p\nmid N}}(1-1/(p-1))
 =\prod_{\substack{p\le w\\p\nmid N}}(1-1/(p-1)^2)
   \prod_{\substack{p\le w\\p|N}}(1-1/p)^{-1}
 =(1+O(L/w))\mathfrak S(N).
\]
p=2 因 N偶在第二乘积；p|N,w外损失由 \(\sum_{p|N,p>w}1/p\ll L/w\)，其余 primes 尾绝对收敛。选充分大 w 可任意 log 余量。于是
\[
 \boxed{\sum_{\substack{n\in I\ {\rm prime},\,P=a h\\
        a\in A_T,\ h\ {\rm prime},(P,N)=1}}
     \log n\,\log h\,\xi(a)
 = |I|\mathfrak S(N)
       \prod_{i=1}^K\sum_{p\in\mathcal P_i,p\nmid N}\frac{\xi_i(p)}p
       +O_A(NL^{-A}).}\tag{1}
\]
uniform 任意 I 与这些 ξ（选定所需固定精度和 K）；短 I 的误差绝对，不冒称相对。公式真正数 n,h primes。取 ξ=1，Mertens \(V_i=\log c_1+o(1)\)（删 p|N 的 harmonic ≤L/min p 超log小），所以整个中央 I 的加 Λ(n) 单权真计数
\[
 \boxed{\sum_{\rm this\ sector}\Lambda(n)
       =(1+o(1))\frac{|I|S(N)}L\prod_i V_i .}\tag{2}
\]
用 log h=L+O(L^{ϑ1}+\ell) 一致，log n=L+O(ℓ) 中央，非负可直接整体除 L。真整数 P 的数量同理为 \((1+o(1))|I|S\prod V_i/L²\) 对 full central 或任何主项压过绝对误差的 I。选 K奇数得到**真实 exact even Ω=K+1**；选 K偶数得到真 exact odd Ω，均在原 U0、y-rough 支撑。两个 K 可不同；不宣称 K=3 或 k4。

## 3. parity-selective centered moment 的真实小尺度下界

在本 sector h>√P，a<√P，全部带素因子小，因此 centered \(\mathscr D_m(P)=\sum_{d|P}\mu(d)(c-\log d)_+^m\)（c=logP/2）只含 d|a。各 d|a 有 logd=o(L)；表达恰为 K 重 finite difference 的普通多项式，而非截 polynomial crossing：
* m<K 则 \(\mathscr D_m(P)=0\)，特别 K≥2 时 D1=0（dominant-prime sector 原 B27/B29 不贡献 favorable D1，必须诚实保留）。
* 任意固定整数 m≥K，
\[
 \mathscr D_m(P)=(m)_K
 \int_0^{\log p_1}\!\cdots\!\int_0^{\log p_K}
         \left(c-\sum_i t_i\right)^{m-K}d\mathbf t
 =(1+o(1))(m)_K (L/2)^{m-K}\prod_i\log p_i ,
\]
其中 (m)_K=m(m−1)…(m−K+1)，相对误差 \(O_m((\log a+\ell)/L)=o(1)\) 一致全部 P（m=K 时 integrand constant，恰等式）。取 (1) 中 \(\xi_i(p)=\log p/(c_1 w_i)\in[0,1]\)，应用 weighted count；再 undo normalizations \(\prod_i(c_1 w_i)\)。\(W_i=(c_1-1+o(1))w_i\) 由 weighted Mertens \(\sum_{p≤x}\log p/p=\log x+O(1)\)，删 p|N 的贡献 \(\ll L/\min p\) 超log小。故在 full central I，
\[
 \boxed{ \sum_{\rm this\ sector}\Lambda(n)\mathscr D_m(P)
 = (1+o(1))(m)_K\, 2^{-(m-K)}
      |I|S(N)L^{m-K-1}\prod_{i=1}^K W_i
 \asymp_{m,K,c_1} NS L^{m-1-K(1-\vartheta_1)} .}\tag{3}
\]
其中各 w_i≈常数×L^{ϑ1}，随 N floor 可在固定常数内振动，保留精确 \(\prod W_i\) constant。此权比 B33 total unsigned \(mNS(L/2)^{m-1}\) 小 log 幂 \(L^{-K(1-\vartheta_1)}\)，不能把其正数按总尺度比例理解。

记 B34 真剩余支撑（原 U0, y-rough），\(M_m^+=\sum\Lambda\mu²\mathscr D_m\)，\(M_m^-=\sum\Lambda\mu(P)\mathscr D_m\)。取 K 奇数、m 偶数且 m≥K+1。由 B33 exact even parity identity \(M_m^++M_m^-=\sum\Lambda T_m(P)\)。对 squarefree even r，\(T_m(P)\) 为 full centered polynomial finite diff，r>m 时0，r≤m 时非负（coefficient of z^m in \(\prod_{p|P}(e^{z\log p/2}-e^{-z\log p/2})\) times m!，所有匹配偶次 coefficient非负）。对 odd r，T_m=0。上述 sector even Ω=K+1≤m，T_m=2D_m，所以由 (3) 给**真正 parity-selective gap**：
\[
 \boxed{
 M_m^-\ge -M_m^+
      + c_{m,K}\,N S(N)L^{m-1-K(1-\vartheta_1)}
      \quad(c_{m,K}>0,\ N\ {\rm sufficiently\ large}). }\tag{4}
\]
full central I；仅正上界的外 sector 未删而利用 T_m≥0。即 \(M_m^-\ge -(1-\delta_N)M_m^+\)，\(\delta_N\gg L^{-K(1-\vartheta_1)}\to0\)（B33/B34 给 M_m^+ 真主项）。这是一个 actual arithmetic 的非空 parity gap，仍**不是固定 δ>0**；不意味着 D1 有利项，不证明 Goldbach。奇数 r 的同样结果（偶 K、奇 m≥K+1）用 \(M_m^+-M_m^-\) 的相匹配 parity selection，可得另一边小尺度 gap。

## 4. 精确有限核验

[verify-B35.mjs](verify-B35.mjs)、[verification.json](verification.json) 保存实际执行的 V8：77 个 local singular product equality、310 个 canonical factorization uniqueness、3400 个 dominant polynomial finite-difference bounds、4800 个 centered parity identity；全通过。无Lean运行，有限数值不证明 GRH、B20 或解析渐近。

本稿重要性在于真实 exact bounded even/odd Ω 已在**原本被留下的 rough subset** 中正计数，并带 explicit weighted parity gap；它仍处于 dominant-prime、subpower-small-factor 的较低尺度。下一步需要 polynomial-factor localization 与真实 mixed parity correlation，或新的独立结构，才能把 gap 提升为固定比例、最终触及 D1 单侧预算。
