# 第五轮附录：2026 年二点乘法函数突破能否迁移到逐偶数 Goldbach 的反射相关？

日期：2026-12-29（上海）。本附录是独立审查、可证的局部迁移和具体障碍，不是强哥德巴赫猜想的证明。来源均为作者公布的原始论文/正式代码库；未用第三方对预印本的解读作为数学输入。下述两个局部引理只使用经典 Mertens、CRT、Bonferroni 和 Rankin 法，**不依赖这些新预印本的主定理**。

## 1. 需控制的是对角线随目标改变的反射

写 $X$ 为趋向无穷的偶整数，$[f,g]_X=\sum_{2\le n\le X-2}f(n)g(X-n)$，$\Lambda$ 为 von Mangoldt 函数。
此前独立得到的粗数预测器令

$$
B=\exp\left(\frac{\log X}{(\log\log X)^2}\right),\quad
u_B=\prod_{p\le B}(1-1/p),\quad Q_B(n)=u_B^{-1}1_{(n,\prod_{p\le B}p)=1}.
$$

利用 CRT-Bonferroni 与 Bombieri–Vinogradov，任意固定 $A>0$ 有

$$[Q_B,Q_B]_X=[Q_B,\Lambda]_X=\mathfrak S(X)X+O_A(X/\log^A X).$$

（用有限截断奇异乘积时两式主项相同；因 $B$ 超越任意对数幂，可统一替换为完整奇异级数。）于是

$$[\Lambda,\Lambda]_X=\mathfrak S(X)X+[\Lambda-Q_B,\Lambda-Q_B]_X+O_A(X/\log^A X).$$

这条归约参见第四轮粗数预测、局部投影与精确反射主项稿。这里仍缺对最后的有号相关的逐目标控制。即使 $\sum_{n\le x}\mu(n)\mu(n+h)=o_h(x)$ 对每个固定 $h$ 已证明，量词也不允许令 $h=h(x)$，且 $X-n$ 的斜率为负。简单换元不能把移动反射变成固定平移。更进一步，即使获得 $\sum_{n<X}\mu(n)\mu(X-n)=o(X)$，也未自动得到稠密约 $X/\log^2 X$ 的素数对正性；必须同时证明从该估计到真实 $\Lambda$ 或可控小弧的尺度转换。

## 2. 原始文献逐项核验

### 2.1 OpenAI，Ordinary two-point correlations of multiplicative functions，2026-09-24

[作者原始 TeX，定量部分 §Prime supplies and the quantitative target](https://raw.githubusercontent.com/openai/math/main/preprints/Ordinary-two-point-correlations-of-multiplicative-functions-September-24-2026/build/quantitative/01-setup.tex)；[原始 Lean 范围文档](https://github.com/openai/math/blob/main/lean/docs/007.md)。

在 Proposition q:progression，先固定 $h,l\ge1$；其正移位相关

$$F(x)=x^{-1}\sum_{1\le n\le x,\ n\equiv b\pmod l}\lambda(n)\lambda(n+h)\ll_{h,l}(\log x)^{-c}$$

具有绝对 $c>0$，但常数和启动阈值可依赖固定 $h,l$。固定仿射形式的推广不能隐去形式的系数与常数项。

定量证明 q:parameters、q:bins、q:centered-average、q:full-divisibility 的 dilation 结构很关键：选择中心化因子 $d$、补充因子 $q$，将 $\log(dq)$ 落入宽度 $\eta=e^{-J}$ 的箱，$T_j=xe^{j\eta}$。图中出现 $\lambda(n)\lambda(n+hqd)$；完全整除项令 $n=qdm$，恰由 $\lambda(qd)^2=1$ 恢复原有固定 $h$ 问题，截止点变为 $T_j/(qd)=x(1+O(\eta))$。因 $\log(dq)=O((\log x)^{1/A})$，这里边长 $hqd=x^{o(1)}$。

对反射确有完全合法的代数恒等式：

$$\lambda(qdm)\lambda(qd(X-m))=\lambda(m)\lambda(X-m).$$

然而它需要 $\lambda(n)\lambda(Xqd-n)$，不是原图的平移边。边距 $Xqd-2n$ 在一般内部区间为截止点同阶。若将第二项镜像为另一变量 $T_j-n$，只把偏移变成 $Xqd-T_j=O(\eta T_j)$，仍不能以现有宽度保证为 $X^{o(1)}$。若要求每箱误差 $\eta T_j\le X^{o(1)}$，须将 $\eta$ 压至 $X^{-1+o(1)}$，箱数变为 $X^{1-o(1)}$ 量级，原证明不能直接控制。这里是**表达式几何和定量参数双重断裂**，不是质疑已公布的正移位定理。

### 2.2 Lü–Wang–Wu，On the Hardy–Littlewood–Chowla Conjecture

[arXiv:2610.20242v2，2026-11-19 版](https://arxiv.org/html/2610.20242v2)。主定理针对固定移位 2 的素数加 Möbius 相关 $\sum_{p\le x}\mu(p+2)=o(\pi(x))$；Remark 1 的可能推广不是已证明的移动反射结论。

§4 (4.12) 的共余商条件是

$$\frac{mn+2}{a}=\frac{rs+2}{b}\quad\Longleftrightarrow\quad t=bmn-ars=2(a-b).$$

$a,b$ 落在同一乘积箱 $[Y,4Y]$，该 $t$ 为 $O(Y)$。于是 (4.13)–(4.14) 加入紧支撑函数 $\psi_{-2}(t/Y)$，保留原始条件。§4.7 (4.51) 的行内计数使用 $|bk-al|<16Y$：固定 $k,a,b$，仅 $O(1)$ 个整数 $l$ 满足。

反射问题对应的等式是

$$\frac{X-mn}{a}=\frac{X-rs}{b}\in\mathbb N
\quad\Longrightarrow\quad t=bmn-ars=X(b-a).$$

这里要求两个被除数正、且余商整数；反方向须再保留原有整除条件。原箱 $Y=X^{o(1)}$ 时，任何 $a\ne b$ 均有 $|t|\ge X\gg Y$，原紧支撑函数将所有有效非对角线项抹掉。改宽至 $XY$ 以后，同一个初等行计数成为 $O(X)$ 的上界，不再有原先 $O(1)$ 的均匀控制。它不是可忽略的常数调整。

### 2.3 Jared Duker Lichtman，Improved bounds for the binary Chowla conjecture

[arXiv:2611.28392v1](https://arxiv.org/html/2611.28392v1)。Theorem 1.1 对相邻二点 Möbius 给出 $\ll_\epsilon x/(\log x)^{1-\epsilon}$；Theorem 1.2 对固定移位素数有节省。适用于任一固定移位的说明，不足以给出 $X-n$ 随 $X$ 的一致估计。

§6.1–6.2 设置 $M_1,M_2\ge x^\delta$、$x/4\le M_1M_2\le3x$、$0<\alpha<\beta<1/2$，选素数乘积尺度满足 $\log Y=O((\log x)^\beta)$，且 $Y=o(z)$（$z$ 为粗糙阈值）。(6.11) 的平方展开出现共余商 $(mn+1)/a=(rs+1)/b$，继而 (6.14)–(6.18) 对 $t=bmn-ars$ 使用 $O(Y)$ 的截断。改为 $X-n$ 引发上节的同一断裂。

§9 (9.6) 令 $v=(bdm,s)^T$、$v'=(adr,n)^T$，满足

$$\det(v,v')/d=t.$$

原文因 $0<|t|\ll Y=o(z)$、$m,r$ 为 $z$-rough、$(bd,s)=(ad,n)=1$，推得两个端点 primitive：若素数 $p$ 同时整除 $bdm,s$，则 $p>z$ 且 $p\mid t$，矛盾。反射下 $t=X(b-a)$，$p$ 可以整除 $X$，上述反证不再成立。限制模 $X$ 单位并使选素数不整除 $X$ 可以去除这一类坏素因子，但需重新做实际权重账，并且仍未恢复小行列式。

更明确地，Proposition 10.2（Averaging over primitive vectors）用支持内的小行列式证明相对路径 $|w_j|\ll RDY$，于是配置总权以及所有沿路素数的乘积为 $x^{o(1)}$，再用 Corollary 10.1 的盒均匀性误差 $S^5\min(DYM_1,M_2)^{-1/1000}$ 吸收它。将 $t$ 替换成 $X(b-a)$ 后，相对向量的行列式坐标本身为 $dX(b-a)$，非对角线已达目标尺度。原计数界不能原样沿用。另 §6 Lemma 6.2 原本从 $d\mid\ell q-1$ 推 $(d,\ell)=1$；反射同余仅能推出 $(d,\ell)\mid X$，亦需另做坏因子拆分。

### 2.4 Scott D. Hughes，Two-point Chowla and multiplicative functions at shifted primes

[arXiv:2612.15815v1](https://arxiv.org/html/2612.15815v1)。其定理明确要求固定仿射形式且一次项系数为正；给任意固定 $\eta>0$ 的对数节省。移位素数结论的移位 $\nu$ 固定非零。作者在文末明确常数和启动阈值依赖 $\nu$，未宣称甚至对 $|\nu|\le(\log x)^C$ 的一致性。其形式化说明列举外部解析输入（如 Ford 型估计、Vinogradov–Korobov 零点自由区、BV 等）；不能把该形式化误写为所有这些输入都在同一工程从定义重新形式证明。

该论文尤其值得看，因为其 Theorem 24 对抽象张量/图模型有统一性，§8 Lemma 31 已引入一个与我们想法相同的定行列式格：

$$E=\mathrm{diag}(1,-\nu),\quad g\in\mathrm{SL}_2(\mathbb Z),\quad \det(gEz,gEz')=-\nu\det(z,z').$$

因此直接说“用指数为 $\nu$ 的子格除掉大常数”并不是完成新证明。原文 (8.5) 后的实根路径定位正依赖 $|z_1|\ll |\nu|Rd_0Y$（常数 $C_{\rm pos}$ 依赖 $\nu$），再枚举相对向量和相位。若 $\nu=X$，这不再提供 subpower 的路径配置界。更直接的断裂是 §8 Major arcs 段：弧的分母 $q\ll|\nu|L^{A_0}$，需要各弧不交且 $q<\mathfrak f$ 以保证所选素数为单位，随后通过模 $q$ 字符展开（总系数质量至多 $q^6$）。当 $\nu$ 取 $X$ 时， $L=\log x$，$\mathfrak f$ 与 $Y$ 原本都为 subpower，这些要求不能沿用。Abstract Theorem 24 并不是此处缺失的 arithmetic-transfer theorem。

## 3. 一个真实可修复的局部引理：大移动移位的坏因子 Rankin 尾

Hughes §3（Lemma 22 的应用）把短除子 $y=y_0y_1$ 拆成仅含 $\mathfrak a\nu$ 素因子的 $y_0$ 与其余互素部分，选 $Y_0=L^{2A+10}$，并用
$\sum_{y_0>Y_0,\ P^+(y_0)\text{仅来自 }\mathfrak a\nu}\tau_4(y_0)/y_0\ll_{\mathfrak a,\nu}Y_0^{-1/2}$。原 Rankin 常数不能不加检查地用于移动 $\nu=X$：例如 $X$ 为所有小素数的 primorial 时，对应 $\prod_{p\mid X}(1-p^{-1/2})^{-4}$ 随 $X$ 无界。以下替代是可证的。

**引理 1（移动整数坏因子的一致尾）.** 记 $L=\log X,\ \ell=\log L$。任取常数 $C>0$，令 $Y_0=\exp(C\ell^2)$。一致地对 $X$（或对 $|\mathfrak a\nu|\le X^K$、固定 $K$）有

$$\sum_{\substack{d>Y_0\\p\mid d\Rightarrow p\mid X}}\frac{\tau_4(d)}d
\ll_C L^{-C}\ell^{O(1)}.$$

证明：取 $\delta=1/\ell$，对充分大 $X$ 有 $\delta\le1/2$。Rankin 给上界

$$Y_0^{-\delta}\prod_{p\mid X}(1-p^{-1+\delta})^{-4}.$$

对 $p\le L^2$，$p^\delta\le e^2$；对 $p>L^2$，总共至多 $L/\log 2$ 个（实际上更少），且每项 $p^{-1+\delta}\le e^2/L^2$。因此
$\sum_{p\mid X}p^{-1+\delta}\ll\log\ell+1$，由 Mertens 与 $-\log(1-r)\ll r$（此处 $r\le2^{-1/2}$）得到欧拉乘积 $\ell^{O(1)}$；$Y_0^{-\delta}=L^{-C}$。同证 $|\mathfrak a\nu|\le X^K$。

这可去除 subpower 大坏因子，却不能直接恢复原文积分：原 Lemma 22 应用把固定 $y_0$ 的形分成至多 $\mathfrak a Y_0$ 个形式，并取 $R_0=Y_0^9 L^{3A+3C_2}\le \mathfrak f^{1/10}$。新 $Y_0$ 超越所有固定对数幂；该处原本 $\mathfrak f$ 选择为固定对数幂，因而直接替换超出原预算。这是明确的局部改进而非完整相关定理。

## 4. 严格迁移的另一部分：移动反射的短除子加权“双侧缺失活跃素数”估计

这条引理吸收 Lichtman 的典型/例外数思想，但证明不调用其新深层定理。对 $X$ 一致（无需固定平移），针对完全可测的例外部分。

**引理 2（双侧少活跃带一致上界）.** 固定 $0<\alpha<\beta<1/2$、整数 $K\ge1$、$0<\theta<1/2$。令 $L=\log X$，$J=\lfloor(\beta-\alpha)\log L/\log 2\rfloor$，取互不相交的素数带
$$\mathcal P_i=\{p:e^{2^iL^\alpha}<p\le e^{2^{i+1}L^\alpha}\},\quad 0\le i<J.$$
记 $n$ 的活跃带数为 $c(n)=\#\{i:\exists\,p\in\mathcal P_i,\ p\mid n\}$。任意 $d,e\le D\le X^\theta$，$g=(d,e)$，设
$$E_{d,e}(X)=\#\{2\le n\le X-2:d\mid n,\ e\mid X-n,\ c(n)<K,\ c(X-n)<K\}.$$
若 $g\nmid X$，该数为零。否则一致地有

$$E_{d,e}(X)\ll_{\alpha,\beta,K,\theta}
\frac{Xg}{de}\,L^{-2(\beta-\alpha)}(\log L)^{2K}+X^{o(1)}.$$

**证明：**

1. CRT。两短除子条件兼容当且仅当 $g\mid X$，这时 $n$ 位于一个模 $q=de/g$ 的剩余类内。参数 $t$ 在一个长度 $T=X/q+O(1)$ 的连续整数区间内，$T\gg X^{1-2\theta}$。对 $X$ 的两端少数整数的排除只改变这里的 $O(1)$。

2. 若每侧的活跃带数均小于 $K$，取两个分别至多 $K-1$ 个带的列表，移除其并集。至多 $2K-2$ 个带被移除；所有剩余带内素数均不整除 $n$ 或 $X-n$。这样的两列表共有 $O_K(J^{2K})$ 种（用较松但方便的界）。

3. 在剩余带中，仅考虑不整除 $Xde$ 的素数，得到筛素数集 $\mathcal P$。对每个 $p$，因 $p\nmid qX$，$p\mid n$、$p\mid X-n$ 在 $t\bmod p$ 中对应两个不同的禁止类。删去的目标与短除子素数因子的倒数和很小：
$$\sum_{p\mid Xde,\ p>e^{L^\alpha}}\frac1p
\le\frac{\log(Xde)}{L^\alpha e^{L^\alpha}}=o(1).$$
每条完整带用 Mertens 得 $\sum_{p\in\mathcal P_i}1/p=\log2+o(1)$（可用常见带 $O(1/\log y)$ 的 Mertens 形式，或对总体端点直接求和）。整个带并集的倒数和为 $(\beta-\alpha)\log L+O(1)$；删掉固定数带不改变该主阶。因此
$$\prod_{p\in\mathcal P}(1-2/p)\ll_K L^{-2(\beta-\alpha)},\qquad
H=\sum_{p\in\mathcal P}2/p=O(\log L).$$

4. 不需深层筛。Bonferroni 用偶数截断阶 $m$（在 $C_A\log L$ 附近取偶数），对每个 squarefree $r$（含筛集素数、$\omega(r)\le m$），同时满足每个禁止条件的 $t$ 数为
$$T\,2^{\omega(r)}/r+O(2^{\omega(r)}).$$
因为 $r\le\exp(mL^\beta)=X^{o(1)}$，全部 CRT 余项绝对和至多 $2^m\exp(mL^\beta)=X^{o(1)}$。主项有限积与截断量之差的绝对值至多 $T\,e_{m+1}((2/p)_{p\in\mathcal P})\le T H^{m+1}/(m+1)!$，由 $m!$ 阶乘下界，取常数 $C_A$ 充分大即 $\ll_A TL^{-A}$。这里用的是非负禁止事件的标准相邻奇偶 Bonferroni 界；有限独立模型也满足该界。取 $A>2(\beta-\alpha)$ 后，每份列表的筛计数至多 $O(TL^{-2(\beta-\alpha)})+X^{o(1)}$。累加列表即结论。所有 $o(1)$ 指数一致于短除子与列表。

**短除子权推论。** 任意系数 $\alpha_d,\beta_e$、$d,e\le D$，定义 $W=\max(1,|\alpha_d|,|\beta_e|)$ 及
$$H_D=\sum_{d,e\le D}\frac{|\alpha_d\beta_e|(d,e)}{de}.$$
在上述例外集上，两短除子权相关（连同任意绝对值不超过 1 的因子，例如 $\mu(n)\mu(X-n)$）的绝对值至多
$$\ll X L^{-2(\beta-\alpha)}(\log L)^{2K}H_D
+W^2D^2 X^{o(1)}.$$
因为绝对展开逐项适用引理。特别地，若 $D=\exp((\log\log X)^C)$，权如 $\mu(d),\mu(d)\log d$，则 $W,H_D$ 为 $\log\log X$ 的固定次幂。证：$d=ga,e=gb$ 且 $(a,b)=1$，去掉互素限制即可用 $\sum_{g\le D}g^{-1}(\sum_{a\le D/g}a^{-1})^2\ll(1+\log D)^3$。令 $\beta-\alpha$ 任意逼近 $1/2$，此类权的双例外项得到 $\ll_\epsilon X L^{-1+\epsilon}$ 的真正逐目标上界。

**限制。** 此结果只是稀疏例外的上界，没有证明至少一侧典型时的有号消去，更不能把该例外集从真实 Goldbach 主项删除。事实上大于 $e^{L^\beta}$ 的真实素数没有任何活跃带。第四轮快阈值 $B=e^{L/\ell^2}$ 更高，$B$-rough 候选整个都没有活跃带，因而这套图的活跃权在整个 residual 载体上为空。换用第四轮已证明同样主项性质的慢阈值 $B=e^{\ell^3}$，可让部分粗合数拥有活跃带，然而第 2 节的大行列式仍在。若要用典型/例外转移，需研究活跃带缺失的真实素数与合数之间的非循环比较；$\ll X/\log^{1-\epsilon}X$ 的无权规模比素数对计数 $X/\log^2 X$ 大，不能当作所需误差。

## 5. 除以 $X$ 的指数格：严谨几何障碍与所需新定理

反射下的有效边满足 $\det(v,v')=d X(b-a)$。若端点两坐标皆为模 $X$ 单位，令
$$\ell\equiv v_2v_1^{-1}\pmod X,\qquad \mathcal L_\ell=\{(u,v)\in\mathbb Z^2:v\equiv\ell u\pmod X\}.$$
由 $X\mid\det(v,v')$，两端点确在同一个 $\mathcal L_\ell$。它的基矩阵可取 $\bigl(\begin{smallmatrix}1&0\\\ell&X\end{smallmatrix}\bigr)$，指数恰为 $X$；在坐标 $(u,k)$，$k=(v-\ell u)/X$，行列式确缩为 $d(b-a)$。这是纯代数可行性。

然而原 Lichtman (9.7) 的盒形，在固定内部尺度取
$$\mathcal B=[DYM_1,16DYM_1]\times[M_2,2M_2],\quad M_i\ge X^\delta,\ M_1M_2\asymp X,\ DY=X^{o(1)},$$
其中 $\delta>0$ 固定。对充分大 $X$，全盒任意坐标严格位于 $[2,X-1]$，且 $u+v<X$，因为 $M_i\ll X^{1-\delta}$。这一盒的面积为 $15DYM_1M_2\asymp DY X$，朴素按指数 $X$ 除会预期 $DY$ 量级的格点。但下列是**完全严格**的反例：

- $\ell=1$：同余迫使 $v=u$（差的绝对值小于 $X$），故所有可能点均非 primitive（$u\ge2$）；如两坐标区间不重叠，甚至无点。即使额外要求两坐标皆为模 $X$ 单位，primitive 点仍为空。
- $\ell=X-1$：同余迫使 $u+v$ 为 $X$ 的倍数；但 $0<u+v<X$，故完全没有点。

此外，在新坐标中，固定 $u$ 的 $k$ 区间长度 $M_2/X=O(X^{-\delta})$；不是原定行列式图所用的两个边都很长的盒。因而不能把原 primitive-vector 均匀性公式直接套在每个指数 $X$ 子格中。

**这些反例只排除对所有 slope 无条件相同密度的公式；不排除某个平均 slope 定理。** 真实边的 slope 带有选素数列表、粗数、系数、共余商整除、目标互素等约束。尤其若 $X$ 是偶数，单位条件也改变局部密度。可行研究方向是证明在这些真实权重下的加权格点/路径均匀性，而非假设每一个 slope 随机均匀。有价值的下一步应明确估计：
1. 有效内部双线性边在 slope $\ell$ 上的真实权质量；
2. 具有细长/各向异性形状的 $\mathcal L_\ell$ 中 primitive 根点及相位的加权均匀性，适配共余商和活跃素数标签；
3. 高阶相对路径的误差总和（需吸收 $X^{o(1)}$ 标签质量，最好达任意对数幂或小幂节省，并保留主弧的目标奇异因子）。
此处才是新的可检验数学任务。现有抽象张量算子谱界并不自动给出上述算术转移，单个极端 slope 也不能作为平均定理不可能的证据。

## 6. RH/GRH 的 2026 年 12 月依赖标签

以下确认的是原始公开项目所公布的状态，不代表本次任务已独立从源重编所有庞大证明：

- [Alpöge 原公告](https://alpo.ge/remark.pdf)（2026-11-20）以及 [Lean 社区维护的 RH/GRH 工程](https://github.com/leanprover-community/riemann-hypothesis)；工程 README 列出精确 RH、Dirichlet GRH 目标，并说明 Comparator 检查指定声明、三项公认基础公理 propext/Quot.sound/Classical.choice 的依赖与 Lean、nanoda 两内核认可。保留初版源码分支及可读化版本。
- [Google DeepMind FormalConjectures 的 RH/GRH 声明](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/Millennium/RiemannHypothesis.lean) 已标记为 research solved，并链接外部机检证明及精确陈述间的 bridge；题目库内的 sorry 是问题占位，不能当作所链接外部证明具有 sorry 的证据。
- [OpenAI 2026-12-11 ERH 原论文](https://github.com/openai/math/tree/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026) 和 [Lean 范围文档](https://github.com/openai/math/blob/main/lean/docs/384.md)，公布全数域 Dedekind zeta 的临界线结论，并包含经典 RH 与 primitive Dirichlet GRH 等精确定理。应区分公开形式证明状态与本研究自己的核验、完整人类数学同行评审。

对本附录的两个引理而言，它们完全无须 RH/GRH，也无须依赖 2026 年这些新相关定理。即使接受公开机检的 RH/GRH 后，Goldbach 仍要求控制逐目标两素数的加法相关（或等价的负小弧谱尾）而非单个 \(L\)-函数零点位置。把原来所有 RH 条件标注为已公布可机检来源，仍不意味着双零点相位相消本身成为已证明事实。

## 7. 结论与创新性定位

- 可无条件得到两条局部、逐目标一致的估计：移动目标坏素因子 Rankin 尾、短除子加权双例外筛。二者为已知技术在移动反射问题中的具体推导；未主张文献首次出现。
- 2026 年的新二点乘法相关工作使研究重点值得转移到“真正有信息的相关结构”；但目前它们原文的固定移位、小行列式、相对路径枚举与算术转移不能直接用于 Goldbach。
- 这个断裂是可测量的：$t=O(Y)$ 变为 $t=X(b-a)$；指数格虽除去了行列式大因子，却没有保留长盒均匀性。应研究实际 slope 加权的新算术转移，不应只重命名原图或增大核截断。
- 当前未证明强 Goldbach，亦未证明足以替代第四轮 residual 负尾的对数幂节省。没有用猜想、随机性或假设独立当作引理。

