# D11：真实全阶 rough 中心冲量的 \(L^1\) Hölder 稳定性

**定理（无条件，逐个偶 \(N\)）。** 用 D9、D10 记号，\(y=\exp((\log N)^\sigma)\)，固定 \(\sigma\in(0,1)\)、\(\eta\in(0,1/2)\)。对任意 \(s,t\in[\eta,1-\eta]\)，含所有因子阶数（不只偶数），
\[
 \sum_{\substack{1<P<N,\ \mu^2(P)=1,\ P^->y,\ \omega(P)\ge2}}
 \Lambda(N-P)|R_{\omega(P),s}(\log p)-R_{\omega(P),t}(\log p)|
 \ll_{\eta,\sigma} N\mathfrak S(N)|s-t|^{1/16}+O_A(NL^{-A}).\tag{1}
\]
这里 \(s,t\) 可随 \(N\) 变化。这是**绝对一阶位移控制**，不是只控制平方，也不需 \(|s-t|L=o(\log y)\)。中心真实对数阈值直接移 \(H=o(L)\) 也只费 \(o(NS)\)，见末节。可在上述 rough 支撑任意取子集，不能擅自把非中心 F2 小因子删除视为既证。尚未控制有符号预算的数值下界，不能由稳定性推导 Goldbach。

## 1. 紧阈值全阶的加权 Fourier

记 \(r=\sum a_i\), \(h=2s-1\)。对任意 \(k\ge2\)，截断线性函数的 affine part 在 k 重差分下为零，F5 的 Fourier 推导给
\[
 R_{k,s}(a)=-\frac{2^{k-1}}{\pi}\Re\int_0^\infty
             i^k e^{ih r\tau}\prod_i\sin(\tau a_i)\,\frac{d\tau}{\tau^2}.
\]
与 [D10](D10-uniform-absolute-factor-order-tail.zh.md) 一样设
\(A_{k,\beta,s}=\int |R_{k,s}|^2\sum_i x_i^{-\beta}d\mu_k\)。径向 lift 常数 \(1/[k!\Gamma(2-\beta)]\)。用 \(\Re z\Re w=\frac12\Re(z\overline w+zw)\)，平方的两项分别添相位 \(c=h(\tau-\upsilon)\) 或 \(h(\tau+\upsilon)\)。设
\[
 J_c=\int_0^\infty e^{-x+icx}\sin(\tau x)\sin(\upsilon x)\,dx/x,\qquad
 J_{\beta,c}=\int_0^\infty e^{-x+icx}\sin(\tau x)\sin(\upsilon x)\,dx/x^{1+\beta}.
\]
固定 k 的绝对 Fubini 与 D10 完全相同（相位的模为1）。普通坐标**在 x 已积分之后**才取绝对。记 \(\ell_{\epsilon_1,\epsilon_2}=c+\epsilon_1\tau+\epsilon_2\upsilon\)。
\[
 4J_c=\log(1-i\ell_{++})+\log(1-i\ell_{--})
            -\log(1-i\ell_{+-})-\log(1-i\ell_{-+}).
\]
各 logarithm 分别用主支（实部为1的数）；不是随意取商后丢 \(2\pi i\)。虚部绝对值≤\(2\pi\)。D10 的 Cauchy 给 \(|J_{\beta,c}|\le C_\beta(\tau\upsilon)^{\beta/2}\)，零端有同样的改进。对每个固定 \(1<\beta<2,\ b>1/2,\ \beta+2b<3\)，我们证明
\[
 \sup_{\eta\le s\le1-\eta}\sum_{k\ge2} b^k A_{k,\beta,s}<\infty.\tag{2}
\]
合并正上界后，只需对两种 c 检验 \(\iint |J_{\beta,c}|(e^{4b|J_c|}-1)\,d\tau d\upsilon/(\tau^2\upsilon^2)<\infty\) 且 uniform。这里从 k=2 开，故须保留减1。

- 有界方盒中 \(|J_c|+|J_{\beta,c}|\ll_{\eta,\beta}\tau\upsilon\)，可积（上界可依方盒大小）。
- 两变量可交换（差相位交换时 \(c\mapsto-c\) 取共轭）。若 \(\tau\ge C_\eta\max(1,\upsilon)\)，用 \(|h|\le1-2\eta\)，得 \(|c\pm\tau|\ge2\eta\tau-\upsilon\)。将四个 log 按 \(\pm\upsilon\) 成对相减，沿线段的导数 \(\ll_\eta 1/\tau\)，故 \(|J_c|\ll_\eta \upsilon/\tau\)。当 \(\upsilon\ge1\)，上界被积式 \(\ll_\eta\tau^{\beta/2-3}\upsilon^{\beta/2-1}\)；先积 \(\tau\) 后为 \(O_\eta(\upsilon^{\beta-3})\) 可积。\(\upsilon<1\) 用 \(|J_{\beta,c}|\ll_\beta \upsilon\tau^{\beta/2}\)，消除零端。
- 剩余 \(\tau\asymp_\eta\upsilon,\tau\ge1\)（有限过渡区归入第一种）。每个 \(\ell\) 形如 \(A\tau+B\upsilon\)，\(|B|\ge2\eta\)。写 \(D_\pm\) 为相应两个 \(|1-i\ell|\) 的乘积。因虚部有界，\(e^{4b|J_c|}\ll_b (D_+/D_-)^b+(D_-/D_+)^b\)。任一分子 \(\ll_\eta\tau^2\)，而两个分母积的负 b 次幂在 \(\upsilon\) 上 integral 统一有界：Cauchy 与 \(\int_\mathbb R(1+(A\tau+B\upsilon)^2)^{-b}d\upsilon\ll_b 1/\eta\)，用 \(2b>1\)。故对角贡献 \(\ll_{\eta,b,\beta}\int_1^\infty\tau^{\beta+2b-4}d\tau<\infty\)。此证明允许两条共振线重合，不依赖分离距离。

这证 (2)，没有将非中心的核误替换成中心正核；奇数阶亦覆盖。

## 2. 与 F7 等距插值

取 \(\beta=8/5,\ b=69/100,\ \theta=7/8,\ \alpha=\beta\theta=7/5\)。有 \(b>1/2,\ \beta+2b<3,\ \alpha b^\theta>1\)；末式等价 \(7^8 69^7>5^8 100^7\)。令 \(\Delta_k=R_{k,s}-R_{k,t}\)。[F7](../F-independent-audit/F7-angular-bridge-isometry.md) 给 \(\sum_{k\ge2}\int|\Delta_k|^2d\mu_k\le|s-t|\)（实际上还可减去素数阶的 \((s-t)^2\)）。(2) 与平方三角不等式给 \(\sum b^k\int|\Delta_k|^2 x_{\min}^{-\beta}\ll_\eta1\)。在所有阶的直和测度上 Hölder：
\[
 \sum b^{\theta k}\int |\Delta_k|^2x_{\min}^{-\alpha}d\mu_k
 \le |s-t|^{1-\theta}\,O_\eta(1).
\]
第二次 Cauchy、D10's \(\int x_{\min}^{\alpha}\le\alpha^{-(k-1)}\) 给
\[
 \sum_{k\ge2}\int|\Delta_k|d\mu_k
 \le O_\eta(1)|s-t|^{(1-\theta)/2}
 \left(\sum_{k\ge2} b^{-\theta k}\alpha^{-(k-1)}\right)^{1/2}
 \ll_\eta |s-t|^{1/16}.\tag{3}
\]
未取端点 \(s=0,1\)；\(\eta\) 的依赖不可随意省略。

## 3. 真实转移、固定对数位移

用 [D9](D9-all-orders-real-angular-energy.zh.md) 与 D10 §3 的 uniform arithmetic boxes：本次非负、度数一的权为 \(W_k=|\Delta_k|\)，包括奇阶。全阶 \(\omega>C_A\ell\) 的真实整数尾由相同的 \(L^2 4^\omega\) majorant 支付；保留阶的盒内 oscillation \(\ll2^kk e^{-\ell^3}\)、weight \(\ll2^k L\)。全有序元组除 \(k!\)，ordinary PNT 与一次正 radial integral 如 D10，而 (3) 统一控制全部正角度质量。D9 §4 的无条件矩形 BV 只使用格中真素数的计数，故对本权可用。得到 (1)。

若直接用 \(F_{\log P/2+H}(P)-F_{\log P/2}(P)\)，其中 \(F_z(P)=\sum_{d|P}\mu(d)(z-\log d)_+\)，先删 \(P<\sqrt N\)，总代价 \(\le N^{1/2+o(1)}\)（\(|H|\le L/8\)，\(2^{\omega(P)}=N^{o(1)}\)）。余 \(r=\log P\) 满足 \(r\ge L/2\)，实际角阈值 \(\frac12+H/r\in[1/4,3/4]\)；不将 \(r\) 暗换成 L。这个物理函数对盒内各对数 Lipschitz 仍 \(\ll2^k k\)，只需在普通主积分中对每个 r 用 (3) 并估 \(|H|/r\ll |H|/L\)，于是
\[
 \sum_{\rm rough\,sqfree\,composite}\Lambda\,
       |F_{\log P/2+H}-F_{\log P/2}|
 \ll_\sigma NS (|H|/L)^{1/16}+O_A(NL^{-A}).
\]
所以可先删原中心的小因子，再对 rough 中心做宏观归一宽度趋零的平滑，误差在**每个目标**为 \(o(NS)\)。这允许固定精度下取固定相对平滑宽度；它不是所剩低阶预算的符号定理，更不是高斯过程假设。
