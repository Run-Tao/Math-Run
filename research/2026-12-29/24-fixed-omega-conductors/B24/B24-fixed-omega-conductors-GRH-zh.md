# B24：每个固定 \(\omega(r)\) 的复合原始导子层消去（GRH）

2026-12-29｜接 [B23 全 prime 原始导子](../../23-all-prime-conductors/B23/B23-all-prime-conductors-GRH-zh.md) 与 B9 原始导子分解。把有界加性 prime marker 推广到每个**固定**素因子个数的 squarefree conductor，特别包括真实二素数、三素数等复合导子子和。关键是把有号乘积 \(f_r(P)\) 精确展开为短除数 d|P 与独立 q 的权，marked \(P=ah\) 时 d 的 a 部分仅有限 band subset，再用 Perron 分离真实 product cutoff。保留 GRH 条件；不宣称全部复合导子、强 Goldbach 或已知结果优先权。

## 1. 定理和原式

N 为任意趋大偶数，\(L=\log N,\ell=\log L,\ P=N-n\)。保留 B9 的真实原始导子形式、\(R_{\rm low}=\sqrt N\exp[-C_A\ell^2/\log\ell]\)、\(K_{\rm mod}\le\sqrt N L^{O(1)}\)（B9 的真实锐/其指定 smoothing）。对每个**固定整数 \(k\ge1\)**，令 \(E_{[k]}\) 是其中 squarefree \(r\perp N,\ r>1,\ \omega(r)=k\) 的原始导子子和，按 B9 同样处理非单位等修正。则 GRH（全 Dirichlet L）下
\[
 \boxed{E_{[k]}=o_k(N\mathfrak S(N)).}\tag{1}
\]
因此任意预先固定 \(K_1\) 的 \(1\le\omega(r)\le K_1\) 总和也为 \(o_{K_1}(N\mathfrak S(N))\)。\(k=1\) 是 B23（本证明亦涵盖），k≥2 是新增实际复合层。这里 \(\omega=\Omega\) 因 r 为 squarefree。不声称对 k→∞ 的一致估计。

由 B9 的任意低导子 subset 定理，固定 k 的 low r 主项为
\[
 E_{\mathrm{low},[k]}=-\mathfrak S(N)\sum_{n<N}\Lambda(n)\mu(P)F_{k,R_{\rm low}}(P)
 +O_A(NL^{-A}),\quad F_{k,R}(P)=\sum_{\substack{r\le R,\ r\perp N\\\mu^2(r)=1,\ \omega(r)=k}} f_r(P).
\]
其中 \(p\mid r\Rightarrow p\ge3\)（N 偶），原 f_r 为 CRT 局部乘积，设
\[
 c(p)=1/(p-2),\qquad b(p)=1+c(p)=(p-1)/(p-2),
 \qquad f_p(P)=c(p)-b(p)1_{p|P}.
\]
对 squarefree t 把 b,c 乘法延拓，空积1。目标是对真实 F_{k,R} 得 \(\sum\Lambda(n)\mu(P)F_{k,R}(P)=o_k(N)\)。B23 已将放大 prime–Cramer 比较 B20 延伸到 \(I\subset[N/L^C,N-N/L^C]\) 的固定 polylogarithmic 端点距离；本稿直接使用该扩展，不仅固定比例中心区。

## 2. 精确有限 d,q 展开与点态/高矩

局部乘积给**精确**展开（d,q 均 squarefree、互素、与 N 互素）：
\[
 F_{k,R}(P)=\sum_{\substack{d|P,\ d\le R\\d\perp N,\mu^2(d)=1,\omega(d)\le k}}
 \mu(d)b(d)\sum_{\substack{q\le R/d,\ (q,dN)=1\\\mu^2(q)=1,\omega(q)=k-\omega(d)}}c(q).
 \tag{2}
\]
d 表示选负的 \(b(p)1_{p|P}\) 因子，q=r/d 表示选 \(c(p)\) 因子；所有 < 或 ≤ 只需按 R 真实整数截断。若 r=1 则 k=0 不在本文。每 p≥3 有 \(b(p)\le2\)，\(c(p)>0\)，且
\(\sum_{p\le R,p\perp N}c(p)\ll\ell\) 由 \(c(p)=1/p+O(p^{-2})\)（p=3 单列）和 Mertens。因此对固定 k，
\[
 |F_{k,R}(P)|\le\sum_{\substack{r\le R,\mu^2(r)=1\\\omega(r)=k}}|f_r(P)|
 \le \frac{(\sum_{p\le R,p\perp N}|f_p(P)|)^k}{k!}
 \ll_k (1+\ell+\omega(P))^k. \tag{3}
\]
这不是假设 \(\omega(P)\) 有界。我们真正需的加权固定高矩为
\[
 \sum_{\substack{n<N\\(n,N)=1}}(\Lambda(n)+\Lambda_w(n))(1+\ell+\omega(P))^{2k}
 \ll_k N(1+\ell)^{2k+1},\quad w=L^{B_*}.\tag{4}
\]
证明：真素数 n 时，P 中大于 \(N^{1/(4k)}\) 的 distinct primes 至多4k。余下素数的 \(m\) 阶矩（\(m\le2k\)）展开有界固定组合数的 distinct j-tuples, j≤m（重复 prime 合并），相应 d 为 ≤\(N^{m/(4k)}\le\sqrt N\) 的 squarefree product。在 unit 支撑 d⊥N，d|P 是 n≡N mod d 的约化类，用 BT 及首端 log 权给 ≤\(N/\varphi(d)\) 常数可固定；再由 \(\sum_{p≤N^{1/(4k)},p\perp N}1/(p-1)\ll\ell\) 得该矩 \(O_k(N\ell^{2k})\)。大 prime 个数常数，吸收同界。prime powers 个数 O(√N L)、\(\Lambda\le L,\ \omega(P)\ll L\)，误差幂小。对 Cramer 的普通整数矩，用 \(\#\{P\le N:d|P\}\le N/d\)（d>N 则0）和固定 factorial moment 扩展也得 \(N\ell^{2k}\)；乘 \(\Lambda_w\le c_w\ll\ell\) 即 (4)。这里不宣称 k 增长时隐常数均匀。

取 polylogarithmic 中心端点距离 \(N/L^C\)，\(C>k+4\) 固定。外边缘的 \(\Lambda(n)|F|\ll_k L^{k+1}\)，计 \(O(N/L^C)\) 即 \(o(N)\)；非单位 Λ 样本只为 p^j,p|N、总 Λ 权 O(L²)，再乘 \(F\ll L^k\) 幂小。故仅在中心区、unit n,P 下证明来消去。B23 的扩展对任意这种固定 C 有效。

## 3. marked prime–Cramér discrepancy：有限 band subset、Perron 与 cap

用 B21 的 standard bands（删 primes p|N 如 B16），f=e^{L^\kappa}、\(w=L^{B_*}\ll f\)，\(\mathcal F_T,\rho_T\) 仍原 Lemma14 定义。
对 at least K0 marked bands，在坏 band square P 外，\(\mu(P)\mathcal F_T(P)=\sum_{a h=P}\mu(a)\mu(h)\rho_T(h)\)，且 \((a,h)=1\)。在每这样的 P、a,h，把 (2) 的每个 d 精确分为 \(d=d_a d_h\)，\(d_a\mid a,\ d_h\mid h\)，二者互素（即使 h 有平方因素，d_h 仍是 squarefree）。选择每 band 的 a prime 是否属于 \(d_a\) 仅 \(2^{K_0}\) 个 subset，d_h 保持 arbitrary divisor of h。\(d_a\) 所有 prime≥f。

**删除 \((q,d_a)=1\) 的小误差。** 原 q⊥d_a d_h，需要让剩余 q 和 d_h 的权不再依 a。固定 \(d_a,d_h\) 后，在其 q 内解除 q⊥d_a，但仍保 gcd(q,d_hN)=1、q squarefree、\(\omega(q)=j=k-\omega(d_a)-\omega(d_h)\ge0\)、product threshold。若 j=0 无误差。j≥1 的新增 q 含某个 p|d_a，绝对 c 权至多
\[
 \sum_{p\mid d_a} c(p)\sum_{\substack{q'\le R,\mu^2(q')=1\\\omega(q')=j-1}}c(q')
 \ll_{k,K_0} f^{-1}(1+\ell)^{j-1}.
\]
因为 \(c(p)\ll1/f,\#p|d_a\le K_0\)，余下和 ≤ \((\sum c(p))^{j-1}/(j-1)!\)，放宽 q′ 与 p 的互素及 product threshold 只会高估。再对 \(d_h|h,\omega(d_h)\le k\) 遍历至多 \(O_k((1+\omega(h))^k)\) 个，\(b(d)\le2^k\)，得对每 a,h 的总 pointwise 误差 \(\ll_{k,K_0} f^{-1}(1+\ell)^k(1+\omega(P))^k\)。即使粗取 \(L^{2k}/f\)，乘 Λ≤L 或 \(c_w\ll\ell\)、全 n 数≤N、\(\sum_a\rho_T\le1\) 与 \((\log L)^{O(K_0)}\) 个 T，仍小于任意 \(N L^{-D}\)。这一删除只对**低 r weight 展开**中的 q∩d_a 碰撞，非错误把 d,q 互素全部省略；q⊥d_h 仍保留。

**精确 product threshold 的 Fourier 分离。** 限定 d_h≤R、q≤R（原有效项必如此），\(d_a\le e^{K_0 L^\vartheta}=N^{o(1)}\)。取 \(R'=\lfloor R\rfloor+1/2\)，令 \(z=d_ad_h q\) 为正整数，至多 \(N^{1+o(1)}\)。截断 Mellin/Perron
\[
 1_{z\le R}
 =\frac1{2\pi}\int_{|t|\le N^5}z^{-it}\frac{(R')^{it}-(1/2)^{it}}{it}\,dt
 +O(N^{-3}).\tag{5}
\]
完整 log-interval indicator 的两端点半整数；最近整数与 \(\log R'\) 距离≫1/N，远离 R' 时至少更大，1/2 端一致，截断尾由分部积分得该统一绝对误差。核 L1 \(\ll L+\log L=O(L)\)：在 \(|t|\le 1/L\) 用 \(\log(2R')=O(L)\)，其余用2/|t|。**所有 k,d_h,q,a 候选**均在上述高度有效；包括由于解除小碰撞而新增的候选，截断正确反映 \(\le R\) 而非误换固定 product 范围。

固定 band subset I_a（指定 d_a), m=k−|I_a|，若 m<0 则该 subset 无项。d_a 端的因子
\(\mu(a)\mu(d_a)b(d_a)d_a^{-it}\) 只依 a，可作为逐 band 的乘性 prime weights（在 I_a 中 prime 权额外乘 \(-b(p)p^{-it}\)，除统一常数 \(2^{|I_a|}\) 保持 |\(\xi(a)\)|≤1，回乘固定常数）。
h 端的剩余和定义为
\[
 H_{m,t}(h)=
 \sum_{\substack{d_h|h,\ d_h\le R,\mu^2(d_h)=1\\(d_h,N)=1,\ \omega(d_h)\le m}}
     \mu(d_h)b(d_h)d_h^{-it}
 \sum_{\substack{q\le R,\ \mu^2(q)=1\\(q,d_hN)=1,\ \omega(q)=m-\omega(d_h)}}
        c(q)q^{-it}.
\]
对所有实 t 有 uniform
\[
 |H_{m,t}(h)|\ll_k (1+\ell+\omega(h))^k.
 \tag{6}
\]
证明按 d_h 的 j 个 prime 枚举 ≤\(\binom{\omega(h)}j\)，b≤2^k，q sum 的 c 权≤\((\sum c(p))^{m-j}/(m-j)!\)，有限 j 求和。h 可含任何允许的 prime power，无需将 m 当随机。故可以取 capped cofactor
\(\gamma_t(h)=\mu(h)\rho_T(h)H_{m,t}(h)1_{|H_{m,t}|\le L^4}/L^4\)，必要时令域外0，合法 \(|\gamma_t|\le1\)。尾（对每个 t）用
\(|H|1_{|H|>L^4}\le |H|^2/L^4\)，\(\omega(h)\le\omega(P)\)，\(\sum_{a|P}\rho_T(P/a)\le1\)；乘 \(\Lambda+\Lambda_w\) 的绝对质量由 (4) 给 \(\ll_k N L^{-4}(1+\ell)^{2k+1}\)。即使乘 (5) 的 L1 O(L)、2^K0 subsets 和 \(\ell^{O(K_0)}\) 个 T，仍 \(o(N)\)。该尾界是**对每 t** 一致的，不是从某一个 Fourier mode 假定 cap 普遍有效。

对于无 band square 的 P，原 \(\mu(P)\mathcal F_T(P)\) 每 a,h 等于 \(\mu(a)\mu(h)\rho_T(h)\) 的 sum，d 分裂上述正确；有 band square 的 P 可先在原 marked 值与展开值各自付误差（两边每 P 权至多 \(L^{O(k)}\) 加 \(\sum\rho_T\le1\)，(5) L1 只加 O(L)；square count \(N/f+N^{o(1)}\) 仍任意 log 小）。Perron 点误差乘每 a,h 的 absolute candidate mass \(O_k(L^{2k})\) 后亦幂小（n 权≤L，总和≤N L^{O(k)}）。

于是对每个 T、band subset、t，capped 乘积直接调用已延伸的 B20（B23 §2） arbitrary log saving prime−Cramer；乘 \(L^4 2^{K_0}\)、Perron L1 与 T 数，再选 B20 的输入 D 大（例如 >10），全部保留 \(o_k(N)\)。综上得到
\[
 \sum_{\substack{n\in I,(n,N)=1}}(\Lambda-\Lambda_w)(n)
       \mu(P)F_{k,R}(P)1_{\varpi(P)\ge K_0}=o_k(N).\tag{7}
\]
这是小 (固定 k) 复合层的真实有号 multiplier 已成功拆入放大，而不是将 d|P 权误当乘性 f。

few marks \(\varpi(P)<K_0\)：B21 (3) 的正质量 \(O(NL^{-\gamma})\) 仍成立（端点区间 variable 如 B23）。由 (3),(4) Cauchy，little-mark 绝对 weighted \(\ll_k N L^{-\gamma/2}(1+\ell)^{k+1}=o_k(N)\)。故 (7) 解除标记后仍为 \(o_k(N)\)。这一步的每 fixed k 高矩必要；不得对 growing k 的权假装仍有同一精度。

## 4. 全 Cramér 低复合导子签名消去

用 (2) 先对 d|P 展开，有限 q 和
\[
 W(d)=\sum_{\substack{q\le R/d,\mu^2(q)=1\\(q,dN)=1,\omega(q)=k-\omega(d)}}c(q),
 \qquad |W(d)|\ll_k (1+\ell)^k
\]
只依 d,N。且 d squarefree, \(\mu(P)=\mu(d)\mu(j)\) 若 \(P=dj,(j,d)=1\)，否则0。所以
\[
 \sum_{\substack{n\in I\\(n,N)=1}}\Lambda_w(n)\mu(P)F_{k,R}(P)
 =\sum_{\substack{d\le R,\ (d,N)=1\\\mu^2(d)=1,\omega(d)\le k}}
 b(d) W(d)\sum_{\substack{j:dj\in N-I\\(j,dN)=1}}\Lambda_w(N-dj)\mu(j).
 \tag{8}
\]
此处 (2) 中的 μ(d) 与 μ(P)=μ(d)μ(j) 相消；d=1 时也成立。q 和仍保 q⊥d，未使用 marked 删除的误差。 
先在 (8) 左侧截 Cramer expansion 的 e≤\(E=N^{1/100}\)，尾回到物理 P 用 (3) 的 worst-case \(O_k(L^k)\)，故 absolute tail
\( \ll_k N c_w L^k\sum_{e>E,e|\Pi_w}1/e\ll_{k,A} N L^{-A}\)（Rankin，见 B20/B22），无 d layer 额外倍数。
对 e≤E，e⊥N。若 \((e,d)>1\)，因 e|n, d|P=N−n，公共 prime 整除 N，与 d⊥N 矛盾，故无项。否则 j≡N d^{-1} mod e 为单位类，展开模 e 的角色，再乘 \(\chi_{0,dN}\) 强制 j⊥dN。仍 normalized \(1/\varphi(e)\) 平均，角色模 \(edN\le N^{1.51}\)。B17 §4.1 GRH uniform reciprocal/Perron，\(\sigma=3/4\) 和任意小 conductor exponent 给每角色 j sum \(\ll (N/d)^{3/4}N^{1/100}\)（任意子区间，因 d≤R≤√N）。乘 normalized character average 无额外损失。再 \(|b(d)W(d)|\ll_k(1+\ell)^k\)，遍历 e≤N^.01、d≤R（平凡扩到全整数）：
\[
 \ll_k c_w (1+\ell)^k N^{.02} \sum_{d\le R} (N/d)^{3/4}
 \ll_k N^{.895+o(1)}.
\]
这证明 signed Cramér (8) 是任意强 log saving。与 §3 comparison 合用，真实 \(\Lambda\mu F_{k,R}\) 在单位中心区 \(o_k(N)\)；外端/非单位已由 §2 排除，故全域同。B9 低导子 theorem 于是给 \(E_{\rm low,[k]}=o_k(N\mathfrak S(N))\)。

## 5. 高导子固定 k 的绝对和

按 B9 §3 的真实 high bound，对每 squarefree r 的真 prime n 的 \(\sum_n\log n\,|f_r(P)|\ll N2^{\omega(r)}/\phi(r)\) 统一。固定 \(\omega(r)=k\) 时 \(2^k\) 为常数，\(\frac r{\phi(r)}\le(3/2)^k\)（p≥3）。在任一 dyadic \(U<r\le2U\)（\(U\ge R_{\rm low}/2=N^{1/2-o(1)}\)），令 p 为 r 的唯一最大 prime，\(a=r/p\) 恰 k−1 distinct primes，p≥\(U^{1/k}\)。每 a，p 约在 \(U/a\sim2U/a\)，若非空则 \(2U/a\ge U^{1/k}\)，PNT 上界给至多 \(O_k(U/(aL))\) primes p。放宽 a 的其他条件，\(\sum_{a\le2U,\omega(a)=k-1,\mu^2(a)=1}1/a\ll_k(1+\ell)^{k-1}\)，于是
\[
 \sum_{\substack{U<r\le2U,\mu^2(r)=1\\\omega(r)=k}}\frac1r
 \ll_k (1+\ell)^{k-1}/L.
\]
高窗口 dyadic 数 \(O(1+\ell^2/\log\ell)\)，则 total absolute contribution from prime n \(\ll_k N\mathfrak S(N)(1+\ell)^{k-1}(1+\ell^2/\log\ell)/L=o_k(N\mathfrak S(N))\)。prime powers n 按 (3) 类似的 pointwise \(L^{O(k)}\) absolute sum over all r of fixed k（即使 high），乘 \(O(\sqrt N L^2)\) 亦幂小；或用 B9 原界。原 B9 kernel 总 absolute bound \(O(\mathfrak S(rN))\) 已与 local factor 归一化消去为 \(\mathfrak S(N)\)，没有漏 \(\mathfrak S(rN)\) 或 extra \(\log N\)。
与 low 结果合并即 (1)。若 k 的集合为任意预给固定有限范围，逐 k 加总；参数 K0,Cb 等可一次取足够大固定值。

## 6. growing \(\omega\) 的尾：为什么不能偷换成已获全 E 控制

本证明中的固定高矩、\(L^4\) cap 的权依赖 k、few-mark \(\ell^{O(k)}\) 成本、high r 的 \(\ell^{k-1}\) 因素、B20 放大参数常数、有限 q-sum 权和皆显式只用于固定 k。即便按 diagonal argument 为某个不指定的非常慢 \(K_1(N)\to\infty\) 可以取固定 k 结论的统一阈值，也**不**控制余下 \(\omega(r)>K_1(N)\) 的贡献。

有一个实际系数级反例说明不能从“固定 k 逐层趋小”推断绝对尾小。取 primes
\[
 L<p\le \exp(L/(4\ell)),\quad p\nmid N,\qquad
 H=\sum_p1/p=\ell-2\log\ell+O(1).
\]
Mertens 给这个 H，去掉 p|N 的损失≤\(O(1/\ell)\)（≤L/\ell 个 p>L，每个≤1/L）。取 \(k_N=\lfloor H\rfloor\sim\ell\)，每 k_N 个这样的 primes 的乘积 ≤\(\exp(k_N L/(4\ell))\le N^{1/4+o(1)}<R_{\rm low}\)。任意有序 k_N 元组总 harmonic weight \(H^{k_N}\)，有重复 prime 的部分≤\(\binom{k_N}{2}H^{k_N-2}\sum_{p>L}p^{-2}\ll H^{k_N}/L\)。因此不同 primes 的 unordered squarefree products r 满足
\[
 \sum_{\substack{r\le R_{\rm low},\,r\perp N,\mu^2(r)=1\\
          p|r\Rightarrow p\in(L,e^{L/(4\ell)}],\ \omega(r)=k_N}}
 1/r=(1+o(1))\,H^{k_N}/k_N!\asymp e^H/\sqrt H\asymp L/\ell^{5/2}.
\]
对任何中央真素数 P∼N，这些 r 都不含 P 的 prime，故相应实际 coefficient \(f_r(P)=\prod_{p|r}1/(p-2)\ge1/r>0\)。换言之 growing \(\omega\sim\ell\) 层在**某些**真实物理 P 的绝对 coefficient 甚至 positive coefficient 已有 \(L/\ell^{5/2}\to\infty\) 的质量，并非点态小尾；B9 的 absolute envelope \(2^{\omega(r)}/\varphi(r)\) 还更大。此例**不**声称 Λ(N−P) 在这些 P 上非零、不证明全尾有号和大或证明 Goldbach 反例，只严谨展示绝对预算无法免费把 growing-k 层删掉。

所以本稿完成的是每个指定 fixed k 的真实原始导子层（包括 composite），而剩余 genuine many-prime conductor 仍需新 cancellation 或不同归约。正是这里不能把固定 k 的结论无限求和。

## 7. 实际有限核验

[verify-B24.mjs](verify-B24.mjs) 与 [verification.json](verification.json) 记录 V8 的精确 BigInt 检验：14063个局部 \(f_r\) 展开（共同整数公分母）、3327个固定 k 导子子和（k=1,2,3）、25364个 marked \(d_a d_h\) 分裂与真实 product bound、1386个 shared e,d 和 N 单位时无解的检查。全部通过。仅核代数恒等式与分裂条件，不替代加权高矩、GRH 或解析估计。未运行 Lean。
