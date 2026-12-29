# B13：全 Huang–Li 锐双曲有号剩余量的无条件均方

2026-12-29｜B 线独立接续 B12。此处处理 [B6 §2](../../06-physical-and-hyperbolic/B-hyperbolic-residual/Huang-Li-hyperbolic-residual-zh.md) 的**全 \(\mathcal E_\alpha\)**，而非 B12 单个近平方根素导子层；直接使用除数卷积，不经过原始字符局部分离。结论是对任意固定对数幂的均方小量；不证明逐 \(N\) 的单边界，不证明 Goldbach。其 Goldbach 推论是经典 almost-all 结果的另一条归约，不主张新优先权。

## 1. 结论与精确端点

固定 \(D>0\)，设 \(\alpha_N=\sqrt N/(\log N)^D\)。B6 定义的真实双曲余项是
\[
\mathcal E_\alpha(N)=
 \sum_{\substack{k<(N-1)/\alpha_N\\(k,N)=1}}\!
 \mu(k)\sum_{1\le n<N-\alpha_N k}\Lambda(n)\mu(N-n)
 \left(1_{n\equiv N\pmod k}-\frac1{\varphi(k)}\right)\log\frac{k}{N-n}.
\]
对每个固定 \(A>0\) 有
\[
 \boxed{\sum_{X<N\le2X}|\mathcal E_\alpha(N)|^2\ll_{A,D}\frac{X^3}{(\log X)^A}.} \tag{1}
\]
同法对去对数权的 \(U_\alpha\) 也成立（仅将下面的 \(O(L)\) 权换为 1）；该结论适用于式子定义的所有整数 \(N\)，在偶数目标上才有 B6 的 Goldbach 解释。

写 \(L=\log X,\ell=\log L,K=\lfloor 2X/\alpha_X\rfloor\ll_D\sqrt X L^D\)，\(m=N-n\)。\(\alpha_N\) 对大 \(X\) 单调上升，故 \(k\le K\) 覆盖全部实际模数。令 \(\Lambda_X(t)=\Lambda(t)\) 当 \(1\le t\le\lfloor2X\rfloor\)，否则置零。于是逐 \(N\in(X,2X]\) 精确有
\[
 \mathcal E_\alpha(N)=\sum_{k\le K}\mu(k)1_{(k,N)=1}
 \sum_{\substack{1\le m\le\lfloor2X\rfloor\\m/k>\alpha_N}}
 \Lambda_X(N-m)\mu(m)
 \left(1_{k\mid m}-\frac1{\varphi(k)}\right)\log(k/m). \tag{2}
\]
\(\Lambda_X(N-m)\) 自动强制 \(m\le N-1\)，故真实严格 \(m>\alpha_N k\) 又自动推出原外层 \(k<(N-1)/\alpha_N\)，无额外端点误差。不可把 \(>\) 换成 \(\ge\)，因为等号时 \(\log(k/m)=-\log\alpha_N\) 不为零。

对 \(d\le K\) 定义
\[
 C_d(N)=\sum_{\substack{k\le K\\d\mid k}}\mu(k)
 \sum_{\substack{1\le m\le2X\\m/k>\alpha_N}}\Lambda_X(N-m)\mu(m)
 \left(1_{k\mid m}-\frac1{\varphi(k)}\right)\log(k/m).
\]
Möbius 排容给
\[
 \mathcal E_\alpha(N)=\sum_{\substack{d\le K\\d\mid N}}\mu(d) C_d(N). \tag{3}
\]
目标是先证统一于 \(d\le K\) 的加权均方
\[
 \sum_{X<N\le2X}|C_d(N)|^2
 \ll_{M,D}\frac{X^3}{\varphi(d)^2 L^M}\qquad(M>0\text{ 任意固定}). \tag{4}
\]
再做 (3) 的加权 Cauchy，而不是对所有 \(d\) 无权求和。

## 2. 按 \(k\) 排除共同素因子的统一 Davenport 界

对任意正整数 \(k\le K\)，令 \(h_k(s)=1\) 当且仅当 \(s\) 的所有素因子整除 \(k\)（\(s=1\) 也取 1）。精确点态卷积
\[
 \mu(j)1_{(j,k)=1}=(\mu*h_k)(j).
\]
这是逐素因子检查：当 \(p\nmid k\)，\(h_k(p^a)=0\) 对 \(a\ge1\)，保留 \(\mu(p^a)\)；当 \(p\mid k\)，各 \(h_k(p^a)=1\)，正指数的卷积为 \(1-1=0\)。

引用经典 [Davenport 一致指数和；Green–Tao, Quadratic Uniformity of the Möbius Function, (1.3) 与 Appendix A](https://www.numdam.org/item/10.5802/aif.2401.pdf)。对每个 \(A>0\)，有
\[
 \sup_{\gamma\in\mathbb R}\Big|\sum_{b\le z}\mu(b)e(\gamma b)\Big|\ll_A z/(\log z)^A.
\]
证明所需统一的条件化版本：若 \(X^{1/3}\le z\le2X\)，则
\[
 \sup_{\gamma}\left|\sum_{j\le z}\mu(j)1_{(j,k)=1}e(\gamma j)\right|\ll_{A,D} z L^{-A}. \tag{5}
\]
展开 \(\sum_{s\le z}h_k(s)\sum_{b\le z/s}\mu(b)e(\gamma sb)\)。对 \(s\le\sqrt z\)，\(\log(z/s)\ge L/6\)，用 Davenport 得 \(\ll z L^{-A-2}\sum_{s\le\sqrt z}h_k(s)/s\)。该和至多 \(\prod_{p\mid k}(1-1/p)^{-1}\ll\ell\)：对 \(p\le L\) 使用 Mertens，\(p>L\) 的素因子个数 \(O(L/\ell)\)，因此额外乘积有界。

对 \(s>\sqrt z\) 使用平凡内和与 Rankin：
\[
 z\sum_{s>\sqrt z}\frac{h_k(s)}s\le z^{1-1/8}\sum_s\frac{h_k(s)}{s^{3/4}}.
\]
后级数为 \(\prod_{p\mid k}(1-p^{-3/4})^{-1}\le\exp(O_D(\sqrt L))\)：对 \(p\le L^2\) 用 \(\sum_{2\le j\le L^2}j^{-3/4}=O(\sqrt L)\)；对 \(p>L^2\) 仅 \(O_D(L)\) 个、每个贡献 \(O(L^{-3/2})\)。因此尾为 \(z\exp(-L/24+O_D(\sqrt L))=O_{A,D}(z L^{-A})\)，得 (5)。这里取固定 \(1/4\) Rankin 指数足够，因为 \(z\) 已是 \(X\) 的固定幂次，而 \(k\le\sqrt X L^D\)。

于是对 \(z\le2X/k\) 的任意前缀都一致有
\[
 \sup_\gamma\left|\sum_{j\le z}\mu(j)1_{(j,k)=1}e(\gamma j)\right|
 \ll_{A,D}(X/k)L^{-A}. \tag{6}
\]
若 \(z<X^{1/3}\)，直接估 \(z\)，因 \(X/k\gg_D \sqrt X/L^D\)，对任意固定 \(A\) 可吸收；其他 \(z\) 用 (5)。任意整数区间以两个前缀之差控制。若再乘 \(\log j\)，其上确界与总变差至多 \(O(L)\)，Abel 分部求和并提高 \(A\) 的输入指数即可仍取得任意对数幂节约。整个过程保留 \((j,k)=1\)，并未假设大模相关随机性。

## 3. 统一的有理比值分箱与固定 \(d\) 核

对所有可能值
\[
 \mathcal V=\{m/k:1\le m\le\lfloor2X\rfloor,\ 1\le k\le K\}
\]
先去重、按数值升序排列。至多 \(2XK\) 个，故完整二叉区间树（padding 到二的幂长度）深度 \(O_D(L)\)。实际 \(m/k>\alpha_N\) 对应严格后缀；每个 \(N\) 的后缀精确由 \(O_D(L)\) 个不相交完整树节点组成（在边缘路径旁至多常数个每层节点）。\(\mathcal V\) 中相同比值只出现一次，所有落到该比值的 pairs 始终随同一个节点。故严格端点，包括存在恰等 \(\alpha_N\) 的有理比值，得到精确处理。

固定一个树节点 \(\mathcal I\subset\mathcal V\) 以及 \(d\le K\)。令 \(a,b\) 为该节点的最小、最大实际比值；padding 部分不参与。相应 pair 集由 \(a\le m/k\le b\) 描述，给定 \(k\) 时 \(m\) 在一个连续整数区间内。定义
\[
\begin{aligned}
 H^{\rm div}_{d,\mathcal I}(\beta)&=\sum_{\substack{k\le K,d\mid k;\ j\ge1,\,kj\le2X\\ j\in\mathcal I}}\mu^2(k)\mu(j)1_{(k,j)=1}(-\log j)e(\beta kj),\\
 H^{\rm cen}_{d,\mathcal I}(\beta)&=\sum_{\substack{k\le K,d\mid k;\ 1\le m\le2X\\m/k\in\mathcal I}}\frac{\mu(k)}{\varphi(k)}\mu(m)\log(k/m)e(\beta m),\\
 H_{d,\mathcal I}&=H^{\rm div}_{d,\mathcal I}-H^{\rm cen}_{d,\mathcal I}.
\end{aligned}
\]
第一项用的是逐点恒等式 \(\mu(k)\mu(kj)=\mu^2(k)\mu(j)1_{(k,j)=1}\)。设 \(F(\beta)=\sum_{1\le n\le2X}\Lambda(n)e(\beta n)\)，
\(c_{d,\mathcal I}(N)=\int_0^1F(\beta)H_{d,\mathcal I}(\beta)e(-N\beta)d\beta\)。由于全部真后缀是所选节点的精确不交并，\(C_d(N)=\sum_{\mathcal I\in\mathcal C(N)}c_{d,\mathcal I}(N)\)；没有模数或中央项的缺落。

**Divisor 部 Fourier 一致界。** 给定 \(k\)，合法 \(j\) 在 \([a,b]\cap[1,2X/k]\) 的整数区间。用 (6) 及 \(-\log j\) 分部求和，\(\gamma=\beta k\)，得到单个 \(k\) 的一致 \(\ll_A (X/k)L^{-A}\)。对 \(d\mid k\) 累加，\(\sum_{k\le K,d\mid k}1/k\le (1+\log K)/d\)，提高 Davenport 输入指数吸收该额外对数，则
\[
 \|H^{\rm div}_{d,\mathcal I}\|_\infty\ll_{A,D} X L^{-A}/d.
\]

**Centre 部 Fourier 一致界。** 给定 \(k\)，合法 \(m\) 在 \([ka,kb]\cap[1,2X]\) 的整数区间，使用普通 Davenport 的前缀差、短前缀平凡界及 \(\log(k/m)\) 分部求和（上确界与变差均 \(O_D(L)\)）。单个 \(k\) 的界 \(\ll_A (X/\varphi(k))L^{-A}\)。利用 \(\varphi(ds)\ge\varphi(d)\varphi(s)\)，以及
\[
 \sum_{s\le Y}\frac1{\varphi(s)}\ll1+\log Y
\]
（由 \(s/\varphi(s)=\sum_{v\mid s}\mu^2(v)/\varphi(v)\) 及 \(\prod_p(1+1/[p(p-1)])<\infty\)），得到
\[
 \sum_{k\le K,d\mid k}\frac1{\varphi(k)}\ll_D L/\varphi(d).
\]
故提高输入指数后
\[
 \|H^{\rm cen}_{d,\mathcal I}\|_\infty\ll_{A,D} X L^{-A}/\varphi(d),\quad
 \|H_{d,\mathcal I}\|_\infty\ll_{A,D} X L^{-A}/\varphi(d). \tag{7}
\]

**不能乘上全部节点数。** 定义 \(b_{d,\mathcal I}\) 为该节点中两个核逐项的绝对质量之和；则 \(\|H_{d,\mathcal I}\|_\infty\le b_{d,\mathcal I}\)。固定树深度时，一个 \(k,m\) 或 \(k,j\) pair 只归入一个节点。在所有可能 pairs 上使用 \(\log(k/m),\log j=O_D(L)\)，分别得
\[
\begin{aligned}
 \sum_{\mathcal I} b^{\rm div}_{d,\mathcal I}&\ll_D L\sum_{k\le K,d\mid k} X/k\ll_D XL^2/d,\\
 \sum_{\mathcal I} b^{\rm cen}_{d,\mathcal I}&\ll_D XL\sum_{k\le K,d\mid k}1/\varphi(k)\ll_D XL^2/\varphi(d).
\end{aligned}
\]
将平凡质量界和一致 Davenport 界 (7) 相乘，得到每固定树深度
\[
 \sum_{\mathcal I}\|H_{d,\mathcal I}\|_\infty^2\ll_{A,D}X^2 L^{2-A}/\varphi(d)^2 . \tag{8}
\]
这一步避免指数数量的短比值盒的支撑数损失。

**Parseval 与变区间损失。** \(\int_0^1|F|^2=\sum_{n\le2X}\Lambda(n)^2\ll XL\)。故每深度由 (8) 得卷积系数总平方 \(\ll_{A,D}X^3L^{3-A}/\varphi(d)^2\)。每个目标只选 \(O_D(L)\) 个节点，Cauchy 损失 \(O_D(L)\)；树深度总数亦 \(O_D(L)\)。因此
\[
 \sum_{X<N\le2X}|C_d(N)|^2
 \ll_{A,D} X^3L^{5-A}/\varphi(d)^2.
\]
提高 \(A\) 确即 (4)，且一致于 \(d\le K\)。

## 4. \(N\) 依赖的共素掩码与最终均方

从 (3) 作加权 Cauchy：
\[
 |\mathcal E_\alpha(N)|^2\le
 \left(\sum_{d\mid N}\frac1d\right)
 \left(\sum_{\substack{d\mid N\\d\le K}}d|C_d(N)|^2\right).
\]
因 \(\sum_{d\mid N}1/d\le\prod_{p\mid N}(1-1/p)^{-1}\ll\ell\)（同 §2 对小/大素因子拆分），于是
\[
 \sum_{X<N\le2X}|\mathcal E_\alpha(N)|^2
 \ll_{M,D}\ell X^3L^{-M}\sum_{d\le K}\frac{d}{\varphi(d)^2}.
\]
右侧在交换 \(d,N\) 之后只扩大非负求和域，未对有号余项删除 \((k,N)=1\)。最后的和仅为对数幂：定义平方自由支撑的非负乘法函数 \(g\)，\(g(p)=(p/(p-1))^2-1=O(1/p)\)，则
\[
 (d/\varphi(d))^2=\sum_{s\mid d}g(s),\quad
 \sum_{d\le K}\frac{d}{\varphi(d)^2}
 =\sum_{s\le K}\frac{g(s)}s\sum_{m\le K/s}\frac1m
 \le (1+\log K)\prod_p(1+g(p)/p)\ll_D L.
\]
提高 (4) 的 \(M\) 吸收 \(\ell L\)，即证 (1)。

## 5. 真实结论、例外集及范围

由 Markov/Chebyshev，对任意固定 \(T,H>0\)，
\[
 \#\{X<N\le2X:|\mathcal E_\alpha(N)|>N/(\log N)^H\}\ll_{T,H,D}X/(\log X)^T.
\]
因此 B6 的单边充分条件在任何固定 \(H>1\) 时对几乎所有偶数成立（\(D\) 须按 B6 主项误差要求选足够大）。这次控制的是完整双曲余项，而非仅平均所有小/高原始导子之一；也没有由此断言各个单独字符分块均小（分块之间可能抵消）。

此外，若使用已审 B6 的主项分解
\(G_\Lambda(N)=\mathfrak S(N)(N-L_\mu(N))+\mathcal E_\alpha(N)+O_{A_0}(N/L_N^{A_0})\)，则 \(L_\mu(N)=\sum_{n<N}\Lambda(n)\mu(N-n)\) 自身就是普通卷积，Davenport+Parseval 给同样任意对数节约的均方。故结合 \(\mathfrak S(N)\ll\ell\)、取足够大的 \(A_0\) 及相应固定 \(D\)，恢复经典 almost-all Goldbach 加权渐近
\[
 \sum_{X<N\le2X,\,2\mid N}|G_\Lambda(N)-\mathfrak S(N)N|^2\ll_A X^3/L^A.
\]
这里最后式使用 B6 的已审归约，不另称为新定理；经典几乎所有偶数的结果早已存在。本轮独立价值是直接识别并控制路线 B 的**完整指定剩余量**的均方，含原文遗漏的严格双曲截断。

对 \(P_y\le L^C\) 的小 primorial 倍数集合，目标数 \(\asymp X/P_y\)，异常相对比例仍有任意对数节约（选 \(T\) 大于 \(C\) 和所需节约幂）。但是这类平均完全不能排除 B9 的真正 \(N=P_y\) 或其他稀疏目标序列：dyadic 区间内的真实 primorial 至多一个，任意固定的 \(X/L^T\) 例外预算都容得下所有它们。特别地，未证明任何指定大偶数的点态负尾，不推出全 Goldbach。

## 6. 独立有限复验

同目录 [verify-B13.mjs](verify-B13.mjs) 实际在 V8 运行，输出 [verification.json](verification.json)。在 \(X=256\)、\(m\le512,k\le75\) 的诊断中：

- 2477 次共素限制 Möbius 卷积及 \(\mu(k)\mu(kj)\) 乘法逐点整数核验均通过。
- 23546 个不同有理比值按精确小整数交叉比较排序，严格后缀分解成不交区间，3175 次分箱系数计算。
- 14 个不同目标，各用 \(\alpha_N\) 与整数 \(\alpha=7\)（专门测试恰处超曲线边界）共 28 组。原始 \(\mathcal E_\alpha\) 与完整排容、dyadic 分箱卷积重组的最大绝对差 \(\le8\cdot10^{-13}\)；若错误去掉共素掩码，最大差约 1115.338；若用弱不等号代替严格双曲截断，最大差约 122.974。
- 加权 Cauchy 有限核验均通过。所有 \(\mu,\varphi\) 和分箱数值为精确小整数，日志权与最终求和用浮点。未运行 Lean，不宣称机器形式验证。

有限检查不替代证明，也不作为例外集数值上界。
