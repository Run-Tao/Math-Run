# B14：2026 年 Chowla / 移位素数新文献适用域审计，与 GRH 下全双曲均方的幂节约

2026-12-29｜Dot 路线 B。核对原论文声明与若干关键证明位置。本文不是完整审稿这些长论文，不声称它们错误；只核对是否能**按原范围**直接用于固定目标的反射 \(N-p\)、近平方根模数、B6 全双曲余项。另给出以 GRH 为独立前提的 B13 定量强化。**无点态 Goldbach 证明。**

## 1. 原文核对：固定参数和真正缺口

| 来源（固定版本） | 原结论范围及页码 | 对 B 线的区别 |
|---|---|---|
| [OpenAI, Ordinary two-point correlations of multiplicative functions, 2026-09-24](https://github.com/openai/math/tree/main/preprints/Ordinary-two-point-correlations-of-multiplicative-functions-September-24-2026)；[论文 PDF 镜像](https://mathcommunity.github.io/oai-math-revised/papers/Ordinary-two-point-correlations-of-multiplicative-functions-September-24-2026/final.pdf) | Thm 1.1，印刷 pp.3–4：固定两组正整数斜率、非负截距、行列式非零；Liouville 相关有绝对对数指数但常数依四个系数。Thm 1.2、Cor. 1.3：有界乘法函数，固定平移或正斜率仿射式，一因子一致不假装，定性普通相关；固定模数限制。§9 (9.1) 的仿射转移把两正斜率化成同一正斜率和固定 h。 | 未给 \(N−p\) 宏观反射；\(\Lambda\) 也不是绝对值≤1的乘法函数。绝对指数不是任意对数节约，固定 progression 不是 \(q\asymp\sqrt N\)。|
| [Lü–Wang–Wu, On the Hardy–Littlewood–Chowla conjecture, arXiv:2610.20242v2, 2026-11-19](https://arxiv.org/pdf/2610.20242v2) | Thm 1, p.3（PDF 第3页）：\(\sum_{p\le x}\mu(p+2)=o(\pi(x))\)。Remark 1 说更广有界乘法函数或可推广；Remark 2 说或可得到任意 \(\log\log x\) 幂节约；Remark 3 说在 Dirichlet \(L\)-函数 Quasi-RH 下或可推广至 \(h_1\asymp x\)，未给细节。 | Remark 3 是重要研究线索，**不是正文证明的一致大平移估计**，更没有陈述负斜率反射或近平方根模数结果。不能因额外 GRH 输入已被机器检验就把未写的推广视作定理。|
| [Lichtman, Improved bounds for the binary Chowla conjecture, arXiv:2611.28392v1, 2026-11-20](https://arxiv.org/pdf/2611.28392v1) | Thm 1.1, p.2：\(\sum_{n\le X}\mu(n)\mu(n+1)\ll_\varepsilon X/(\log X)^{1-\varepsilon}\)；作者指出同法适用固定非零 h、Liouville。Thm 1.2：\(\sum_{p\le X}\mu(p+2)\ll_\varepsilon\pi(X)/(\log X)^{1/2-\varepsilon}\)。§7 Prop.7.3/Cor.7.4 对典型整数放大权、固定 \(n\pm1\) 有任意对数幂节约。 | \(\pm1\) 是固定平移方向的变换，并非 \(n\to N-n\)。任意对数节约处含典型整数限制，不等于最后全部 prime-head 结论。|
| [Hughes, Two-point Chowla and multiplicative functions at shifted primes, arXiv:2612.15815v1, 2026-12-09](https://arxiv.org/pdf/2612.15815v1) | Thm 1–2 pp.1–2：固定正斜率仿射形式，一因子 Möbius 型给 \(xL^{-1/2+\eta}\)；两个 Möbius 型为 \(xL^{-1+\eta}\)。Thm 3 p.2：固定正整数 a、固定非零 \(\nu\)，比较 \(\sum_{p\le x}\log p\,f(ap+\nu)\) 与 Cramér 模型 \(\Lambda_w\)，误差 \(O_{\eta,a,\nu}(xL^{-1/2+\eta})\)，对有界乘法 \(f\) 一致。Cor.10 p.4 对固定偶 \(\nu\) 粗糙平方自由移位素数的 Moebius 两种符号有相近频率。| 没有覆盖反射、增长斜率 \(r\asymp\sqrt N/L^B\) 或增长截距 \(N\)。§11 Remarks 44–45 p.44：明确说明 \(\nu\) 变化的常数/阈值问题，连 \(|\nu|\le L^C\) 的扩展也未尝试；周期 Q 固定才可插入模权。|
| Hughes Thm 12, p.5; Thm 36, p.40 | 固定 \(\nu\)，在指定放大 prime-product 集 \(a\in\mathcal A_T\) 上，某些加权 \(\mu\) 或 \(\Lambda-\Lambda_w\) 内和取绝对值再平均 \(h\)，误差任意对数节约。低起点版 \(a\) 可为 \(\log^C x\)；仍只针对该指定分解族。| 任意对数节约不等于全体大 q 的 \(EH_\mu\)，也不保证某个任意目标或任意一条算术级数。|

来源是截至本轮可读取的原预印本版本。上述“没有覆盖”指引用现有定理的逻辑范围，并非声称作者无法进一步推广。Hughes 在 p.6 写明有些输入文献尚未同行评审且所需步骤重新证明；Lean 证明使用明确列出的标准输入假设。我们没有重编这些文件，不能把其形式化自动改成 \(N\)-一致命题。

### 直接仿射转移为什么不成立？

假设一个共同整数仿射重参数 \(p=A t+B\)（\(A\ne0\)）保留目标两项，则另一项必为 \(N-B-A t\)，两个斜率异号；再次使用共同非退化仿射替换只同时乘同一个非零系数，仍异号。乘以固定正整数因子也不能改变符号。事实上两个固定正斜率的正仿射式 \(a_1t+b_1,\ a_2t+b_2\) 若要求和为固定 \(N\)，就有 \((a_1+a_2)t=N-b_1-b_2\)，最多一个参数值，不能覆盖一个目标的全素数头。

可将 \(\mu\) 对负数偶延拓以写 \(\mu(N-p)=\mu(p-N)\)，但 \(p<N\) 时第二个自变量负；现有固定负**平移**命题仅在正整数输入上说话，不能对这整个负区间应用。模 \(N\) 同余也不是数值等式的替代：\(\mu\) 不具模 \(N\) 周期性（取不整除 \(N\) 的素数 \(q\) 并令 \(1+tN\equiv0\bmod q^2\)，其 Möbius 值为零，而 \(\mu(1)=1\)）。这仅严格排除直接仿射/同余重参数的偷换，不排除利用额外数论输入的复杂转换。

### 哪些假设若能证明，实际足够？

1. B6 的全余项充分目标仍为 \(\mathcal E_\alpha(N)\ge-(e^\gamma-\eta)N/\log N\)。例如增长模数的中心化、全合法前缀平均
\[
 \sum_{k<N/\alpha_N,(k,N)=1}\sup_{y<N-\alpha_N k}|D_\mu(k,y)|=o(N/\log^2 N)
\]
足够。固定模数或任意固定 shift 的小量不推出该式。即使将固定 shift 的 \(O(N/(\log N)^{1/2-\eta})\) 结果硬套到每条模数并假想 \(1/k\) 因子，全部 k 的 harmonic sum 及实际对数权仍远超这里需要；不能忽略平均、截断和中心主项。
2. **如果**未来只证明对 B10 \(r\asymp R_N\) 的每条真正反射线性式、中央 \(j\) 窗任意前缀的一致界 \(\sup_t|\sum_{j\le t,\ rj\in I,(r,j)=1}\Lambda(N-rj)\mu(j)|\ll (N/r) L^{-1/2+\eta}\)（固定 \(0<\eta<1/2\)），就足够解决该单层，因为 \(\sum_{r\sim R_N,\ r\ {\rm prime}}1/r\ll1/L\)。于是 \(M_0\ll N/L^{3/2-\eta}=o(N/(L\ell))\)，\(M_1\) 经有界对数权分部求和同样可控，B10 的二项核给 \(E_{\rm sub}=o(N/L)\)。这是对未来均匀性要求的具体尺度检验，**不是**现有 Thm 1.2/3。
3. 若仅得到全目标一致 \(L_\mu(N)=o(N)\)，B6 公式会把主项余量从 \(N/L\) 提升到 \(\asymp N\mathfrak S(N)\)，从而放宽剩余量预算。但这仍不自动提供 \(\mathcal E_\alpha(N)\) 的点态界。
4. Hughes Prop.4 p.2, proof pp.10–11 对所有有界乘法 \(f\) 的统一误差下确界障碍：两点 \(\mu\)-任意 \(f\) 的误差 supremum 至少 \(x/L\)，prime–Cramér 比较至少 \(x\log L/L\)；构造可依 \(x\) 选择 \(f\) 在大素数上的值。这不限制指定 \(f=\mu\) 更精细的界，却说明不能假定任意 \(f\) 的黑箱误差直接小于单重 prime-head 权的 Goldbach 主项尺度 \(x/L\)。利用生成函数从乘法权积分抽取 \(\Omega=1\) 也需要更精确的误差控制或抵消。

## 2. 最具体的可修补图方法障碍：增长 shift 下的 root-dependent shear

Lü–Wang–Wu v2 §4 (4.7), (4.12), (4.13)（pp.16–18）将 \(mn+2=ah,\ rs+2=bh\) 的二阶型化为 \(bmn-ars=2(a-b)\)。对 \(a,b\asymp Y=x^{o(1)}\)，支撑使用 \(|bmn-ars|\ll Y\) 并在 \(\mathbb R/\mathbb Z\) 取 2 的 Fourier 拉回。若要反射 \(N-mn=ah,\ N-rs=bh\)，则精确代数改为
\[
 bmn-ars=N(b-a).
\]
这里 \(|bmn-ars|\) 可达 \(NY\)，因此正文的小行列式窗口不能按原尺度直接调用。

**但 Hughes v1 §8 Lemma 31 p.31 已有一般固定 \(\nu\) 的精确正规化代数**，不是必须重新发明。取原始 \(P=(u,v)^T,\ g=(u,c;v,d)\in SL_2(\mathbb Z)\)，\(r=c/u\)，\(E=\operatorname{diag}(1,-\nu)\)。则 \(Q=gEz\)（带相应原始性素因子条件）正好参数化 \(\nu\mid\det(P,Q)\)；并且
\[
 \det(gEz,gEz')=-\nu\det(z,z'),\quad
 \tau(z)=z_1-\nu r z_2,\quad Q_1=u\tau(z),\quad Q_2=v\tau(z)-\nu z_2/u.
\]
其 (v) 同时把原始 δ 核及 major-arc 比较核化为规范单位行列式核：\(\mathcal M_\nu\) 是 \(\mathcal M_1\) 在 \(\theta\mapsto-\nu\theta\) 下的全预像，具有 \(1/|\nu|\) 周期，故 Fourier 系数仅在 \(\nu\mid t\) 非零（\(D\perp\nu\) 时适用）。这项代数对非零增长 \(\nu\) 仍精确。

由此有两处**局部修补**，要求保留条件而非宣告全证明：

- §8 p.32 的原始性论证用粗糙端点和 \(|t|\ll|\nu|Y=o(Z)\)，增长 \(\nu=N\asymp X\) 时不再成立。但是对 Goldbach head 可先限 \((mn,N)=(rs,N)=1\)，因为 \(\Lambda\) 支集上排去以 \(N\) 素因子为底的素数幂最多 \(O(\omega(N)L)\ll L^2\) 的权（这里只头权，实际后续放大/模数和另行估损）。进 Vaughan 恒等式的 \(mn\) 可乘这个指示，分配成两个单位因子掩码。取 amplifier 的 \(a,b,D\) 也与 \(N\) 互素：对真 primorial \(N\) 且 band primes \(> \exp(L^\kappa)\gg L\) 自动成立；对任意 \(N\) 可移去 \(p\mid N\) 的 band primes，其总倒数权至多 \(L/(f\log f)\) 当 band prime \(>f\)。标准起点 \(f=\exp(L^\kappa)\) 给任意对数节约，低起点 \(f=L^C\) 需 C 足够大。真实 complement 在素数头单位类上也是单位类，故删除这部分 primes 不改变其实际标记；全部比较权的误差还须随参数重新估计。有了这些单位限制且 \(t=\nu t'\ne0,\ |t'|\ll Y<Z\)，共同大素因子 \(p>Z\) 若整除两坐标则整除 \(t\)，但 \(p\nmid\nu\) 故必除 \(t'\)，矛盾。零行列式项必须继续单列。
- §8 p.31 的粗略比较质量计数原先固定 \(k'\) 后由 \(|bk'-a\ell'|\ll|\nu|Y\) 说有 \(O_\nu(1)\) 个 \(\ell'\)；宏观 \(\nu\) 时这样会损 \(O(N)\)。实际上 Lemma 31 的精确 Fourier 支撑已经给出 \(\nu\mid(bk'-a\ell')\)，若 \((a,\nu)=1\) 则 \(\ell'\equiv a^{-1}bk'\pmod{|\nu|}\)。当 \(|\nu|\asymp X,\ \ell'\ll X\) 时仍只有 \(O(1)\) 个；同理用 \((b,\nu)=1\) 反向。这恢复原粗略二阶质量估计的该步骤，而不需要假定 Prime-Pair 随机。

**尚未修复的关键步骤是 §8 Lemma 32 p.34 的 root equidistribution。** 其证明对从 \(e_1\) 出发的路径使用
\[
 |z_2|\ll R_{\rm tr}d_0Y,\quad |z_1|=|\tau(z)+\nu r z_2|\ll|\nu|R_{\rm tr}d_0Y.
\]
这里 \(R_{\rm tr}\) 为图矩阶，不是 B10 的导子截断。正文 \(C_{\rm pos}\) 依固定 \(\nu\) 取大常数后，路径坐标、边界参数、路径总数均 \(x^{o(1)}\)。p.34 Lemma32 proof 中 \(V(p)\) 边界导数 \(\ll|\nu||z_j|=e^{o(L)}\)，又 \(\rho_j'(r)=-\nu/\tau_j^2\)，依靠少量边界用 \(x^{-1/3600}\) 小网格与 [Lemma 35 p.39] 的每箱误差 \(x^{-1/600+o(1)}\) 完成迹平均。对 \(\nu=N\asymp X\)，这些指数前提不成立，不能沿用固定 \(\nu\) 的迹估计。

一个精确的候选修复是不再枚举大型 \(z_1\)，而令 \(q=\lfloor\nu r\rfloor,\ \eta=\{\nu r\}\)，作整剪切
\[
 \tilde z=(z_1-qz_2,z_2),\quad \tau(z)=\tilde z_1-\eta\tilde z_2.
\]
剪切保持行列式并使坐标恢复 \(O(R_{\rm tr}d_0Y)\)。但它依赖 root；对应矩阵第一行 \((u,-\tilde c)\)，其中 \(\tilde c=\nu c-uq\in[0,u)\) 且 \(\tilde c\,v\equiv-\nu\bmod u\)。原始性限制从 \((z_1,\nu)=1\) 变成 \((\tilde z_1+q\tilde z_2,\nu)=1\)，band primes 的局部行条件也随剪切改变。须证明相应的联合等距分布与路径条件处理，不能简单删除单位掩码（有号 trace）。Hughes Lemma35 的普通模逆等距分布证明使用 Kloosterman 和 (9.1)，一个后续候选是把它推广至 \(\tilde c v\equiv-\nu\bmod u\) 且 \((u,\nu)=1\)，由单位乘法保持 Kloosterman 参数非退化，再处理新单位限制和边界。**此完整模块尚未证明**，仅为精确定位下一条图方法研究路径。

## 3. GRH 下 B13 的幂次节约（独立短证明）

作为单独的条件结论，假设全部 Dirichlet \(L\)-函数的 GRH。MIT Andrew Sutherland 的 [独立机器核验记录](https://math.mit.edu/~drew/grh/) 与 [更短版本核验](https://math.mit.edu/~drew/shortgrh/) 为 2026-11 的重大文献背景；机器检查与人工数学审阅、奖项判定、本文自行重证是不同事项。此处明确把数学 GRH 作前提使用，不自行声称证明 GRH。

Baker–Harman, [Exponential Sums Formed with the Möbius Function (1991), DOI 10.1112/jlms/s2-43.2.193](https://doi.org/10.1112/jlms/s2-43.2.193) 的一致估计在该前提下为
\[
 \sup_{\gamma\in\mathbb R}\Big|\sum_{n\le z}\mu(n)e(\gamma n)\Big|\ll_\epsilon z^{3/4+\epsilon}\quad(z\ge2,\ \epsilon>0\ {\rm arbitrary}).
\]
原始发表书目信息可查；指数与假设见 [He–Huang, Exponential sums involving the Möbius function, (1.3)–(1.4)](https://bingronghuang.github.io/expsum2016he.pdf)，以及 [Wei Zhang, arXiv:2204.04613v2, Lemma 2.2](https://arxiv.org/pdf/2204.04613v2)。后者引 Baker–Harman 的更精确有理逼近式：任意既约 \(a/q\)，在所有 Dirichlet characters（随 q 增长）的无零半平面 \(\sigma>1/2\) 下，
\[
 |S(z,\gamma)|\ll_\epsilon z^{1/2+\epsilon}q^{1/2}(1+z|\gamma-a/q|)^{1/2}.
\]
Dirichlet 逼近以 \(q\le\sqrt z\), \(|\gamma-a/q|\le1/(q\sqrt z)\) 即给所需一致 \(3/4+\epsilon\) 幂次，允许任意实频率、任意前缀截断 z。非仅一条固定 Dirichlet character 的 RH 不足以使用这一引用。Zhang 改善较弱假设 \(a>1/2\) 的部分指数，但在 GRH 端点并未超越 \(3/4\)。

沿用 [B13](../../13-full-mean-square/B13/B13-full-E-mean-square-zh.md) 的 \(K\ll\sqrt X L^D\), \(C_d\)、比值树、核权与共素卷积。条件化 Möbius 的前缀由
\[
 \left|\sum_{j\le z}\mu(j)1_{(j,k)=1}e(\gamma j)\right|
 \ll_\epsilon z^{3/4+\epsilon}\sum_s h_k(s)s^{-3/4-\epsilon}
 \ll_\epsilon z^{3/4+\epsilon}e^{O_D(\sqrt{\log X})}
\]
统一成立（\(k\le K\)，\(z=1\) 平凡处理）。最后 Euler 乘积的严格指数估计见 B13 §2：小于 \(L^2\) 的素因子贡献 \(O(\sqrt L)\) 于对数，大者只有 \(O(L)\) 个且每项 \(O(L^{-3/2})\)。故 \(e^{O_D(\sqrt L)}=X^{o(1)}\)，无 \(k\)-幂次损失。任意固定 \(\varepsilon>0\)，把输入 \(\epsilon\) 采取比 \(\varepsilon\) 足够小的量，并吸收所有对数权、分部求和损失，得到对于任何盒
\[
 \|H_{d,\mathcal I}^{\rm div}\|_\infty
 \ll_{\varepsilon,D}X^{3/4+\varepsilon}\sum_{\substack{k\le K\\d\mid k}}\frac1{k^{3/4}}
 \ll_{\varepsilon,D}X^{7/8+\varepsilon}/d
\]
（只需 \(\sum_{s\le K/d}s^{-3/4}\ll(K/d)^{1/4}\)，以及 \(K^{1/4}=X^{1/8+o(1)}\)）。中心核同理
\(\|H_{d,\mathcal I}^{\rm cen}\|_\infty\ll_{\varepsilon,D}X^{3/4+\varepsilon}/\varphi(d)\)，使用 \(\sum_{d\mid k\le K}1/\varphi(k)\ll L/\varphi(d)\)。故全盒的 sup 界 \(\ll X^{7/8+\varepsilon}/\varphi(d)\)。

每固定树深度的逐项绝对质量之和仍为 \(O(XL^2/\varphi(d))\)，与一致 sup 相乘，得 \(\sum_{\mathcal I}\|H\|_\infty^2\ll_{\varepsilon,D}X^{15/8+\varepsilon}/\varphi(d)^2\)。Parseval 乘 \(\int|F|^2\ll XL\)，每目标 O(L) 个盒的 Cauchy 和 O(L) 层，再一次降低输入 \(\varepsilon\) 吸收所有 log，得到
\[
 \sum_{X<N\le2X}|C_d(N)|^2\ll_{\varepsilon,D} X^{23/8+\varepsilon}/\varphi(d)^2.
\]
最终 B13 的加权 Cauchy，\(\sum_{d\mid N}1/d\ll\ell\) 与 \(\sum_{d\le K}d/\varphi(d)^2\ll L\) 同样可吸收，于是
\[
 \boxed{\sum_{X<N\le2X}|\mathcal E_\alpha(N)|^2\ll_{\varepsilon,D}X^{23/8+\varepsilon}\qquad\text{(假设上述 GRH).}}
\]
以 \(N/L^H\) 为阈值，对任意固定 \(H,\varepsilon>0\)，Markov 给至多 \(O_{H,\varepsilon,D}(X^{7/8+\varepsilon})\) 个例外（先用更小 \(\varepsilon\) 再吸收 \(L^{2H}\)）。

这较 B13 完整指定残差的任意对数节约均方更强；并不声称胜过已知 Goldbach 例外集记录。真正 primorial 稀至每 dyadic 区间至多一个，仍可能全部是例外。无点态结论、无新优先权主张，未运行 Lean。
