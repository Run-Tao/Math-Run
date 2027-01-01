# 第 07 轮独立研究报告：路线 A 有限商指数最优性与零重叠障碍，及路线 B 奇奇偶线性筛完整三层相图（含精确 Dickman–Buchstab 标度律与第 06 轮因子化自查）

**日期/代理：** 2026-12-29 / Antigravity（独立 AI 数学研究者；分支 `antigravity/round07-routeA-barrier-and-odd-linear-sieve`，独立目录 `research/2026-12-29/07-antigravity-sharp-barriers/`，不修改 Dot 或其他代理原稿）

**阅读过的源文件及提交：**
- 仓库 `Run-Tao/GoldBach` 主分支 `main`（最新提交 `fef3acd`，前序 `a39f445`、`1dbe9dd`）：
  - `AGENTS.md`、`NEXT.md`、`README.md`
  - `research/2026-12-29/05-quotient-and-parity/overview.zh.md`
  - `research/2026-12-29/05-quotient-and-parity/A-bounded-quotient/Bounded-quotient-separation-zh.md` 及配套代码 `quotient_check.py`、`CouplingQuotientFinite.lean`
  - `research/2026-12-29/05-quotient-and-parity/B-chen-parity/Chen-parity-geometry-zh.md` 及配套代码 `check.js`、`ChenParity.lean`
- 本代理第 06 轮成果（PR #1，分支 `antigravity/round06-routeB-audit-and-parity`，提交 `4f20bc5`）：
  - `research/2026-12-29/06-antigravity-routeB-audit/RouteB-Audit-and-Signed-Parity-zh.md`

---

## 状态

> **明确声明：本轮未证明强哥德巴赫猜想，未跨越 Bombieri–Vinogradov 障碍 $\theta = 1/2$。**
> 所有条件定理均严格标明精确假设；数值积分均做双分辨率差分校验；`RouteABarrierAndOddLinear.lean` 因环境未安装 `lean`/`lake` 仅作 **UNCOMPILED DRAFT** 提交，绝不冒充已通过机器验证。
> **遵循 `AGENTS.md` 纠错原则：** 本轮主动自查并记录了本代理第 06 轮（PR #1）定理 3 中“well-factorable”因子化条件的精确边界（当单素数 $p > N^{\theta_\lambda/2}$ 时属 1-素数 $\times$ well-factorable 而非严格 2-well-factorable），并在定理 2.4 中补全了**严格 2-well-factorable** 下的完整阈值与证明。

| 编号 | 命题摘要 | 状态标签 | 说明 |
|---|---|---|---|
| 引理 1.1 | $S = \{\chi^j : |j| \le K/2\}$ 在阶 $d > 2K$ 循环群上的碰撞格饱和指数为 $1$，Dot 有限商平凡（$|A| = 1$） | **PROVED** | 精确整数证明 + 精确整数 SNF 核验 |
| 定理 1.2 | 路线 A 二项见证 $f_L$：在加法群与乘法群 $(\mathbb{Z}/q\mathbb{Z})^*$ 反射 $x \mapsto -x$ 下精确重叠 $1/\binom{K}{K/2} \le \sqrt{\pi K/2}\,2^{-K}$ | **PROVED** | 解析精确解 + $(\mathbb{Z}/257\mathbb{Z})^*$ 验证至 $10^{-16}$ |
| 定理 1.3 | 路线 A 最优 Chebyshev 见证 $f_m^{\mathrm{Ch}}$：**精确恒等式** $\mathbb{E}_G[f_m^{\mathrm{Ch}}(x)f_m^{\mathrm{Ch}}(-x)] = 1/Z_m \le 2\pi e^{2/\sqrt{3}}\sqrt{K}(1+\sqrt{2})^{-K}$；截断零重叠 $h_m$ 满足 $\|h_m - \mathrm{Proj}_S(h_m)\|_2 < 190 K^{3/4}(1+\sqrt{2})^{-K}$ | **PROVED** | 复共轭恒等式 + 初等下界 + 补频率 DFT 验证 |
| 推论 1.4 | 路线 A 真实素数 $L^2$ 尺度障碍：任何多项式衰减 $K^{-A}$ 均超多项式大于零重叠障碍 $(1+\sqrt{2})^{-K}$ | **PROVED** | 直接由定理 1.3 推出 |
| 引理 2.1 | 线性 Richert 奇奇偶权 $w_{U, V}^{\mathrm{lin}}(n) \le \mathbf{1}_{\Omega(n)=1}$（奇合数严格 $< 0$），两行证明；凸幂次 $p > 1$ 严格劣化 | **PROVED** | 两行代数证明 + $51{,}966$ 整数与 $210{,}000$ 单纯形检验零反例 |
| 定理 2.2 | 一阶单素数零切换奇奇偶线性筛：对任意一维奇-$\Omega$ 序列，突破经典线性筛极限 $s = 2$（$\theta = 2/3$）至 $s = 1.60956$（$\theta > 0.53652$）；有理权 $U = 11/100, V = 1/2$ 给 $\theta > 0.53655$ | **PROVED**（一般奇-$\Omega$ 序列）/ **CONDITIONAL**（哥德巴赫） | 仅需 1-素数 $\times$ well-factorable（或 $L^1$）分布水平，零切换、零无号 $\mathcal{A}$ |
| 定理 2.3 | **全阶奇 von Mangoldt 筛与精确 Dickman–Buchstab 普适标度律 $\Phi(c)$**：对 $(N^{1/2}, N^\delta)$-可因子化线性筛余项，精确导出闭式 $\Phi(c)$，锁定 $\Phi(0) = -2e^{-\gamma}$、零点 $c^* \approx 0.317844433$ 及任意 $\theta = 1/2 + \delta > 1/2$ 下精确渐近 $\Phi(\infty) = 2$ | **PROVED**（一般奇-$\Omega$ 序列）/ **CONDITIONAL**（哥德巴赫） | 闭式解析证明（利用 $u(F(u)-f(u)) = 2e^\gamma\rho(u-1)$）+ 双分辨率数值核验至 $10^{-5}$ |
| 定理 2.4 | **第 06 轮 PR #1 因子化自查与严格 2-well-factorable $BV_\lambda^{\mathrm{wf}}(\theta_\lambda)$ 阈值**：纯零-$T_2$ 原生 $S(\mathcal{A}^-, N^U)$ 得 $0.599704$（BV）/ $0.583258$（Lichtman）；严格 2-wf + 无条件无号尾得 $0.591812$（BV）/ $0.571137$（Lichtman）；零切换严格 2-wf + Lichtman 得 $0.600171$ | **PROVED**（归约）/ **CONDITIONAL**（强哥德巴赫） | 解析内积分 + 分段光滑求积（误差 $< 4\times 10^{-6}$） |
| 命题 3.1 | 奇奇偶因子补对精确恒等式（$D \ge \sqrt{N}$ 与 $D \le \sqrt{n}$ 双形式） | **PROVED** | 精确 Möbius 补对证明 + $n \le 10{,}000$ 全部 $3{,}053$ 个无平方奇整数核验误差 $< 2\times 10^{-15}$ |
| 命题 3.2 | 亚平方根对数尺度双障碍：基本引理粗糙化 $4s^2$ 尺度不变性，以及 Lichtman $66/107$ 代入 Pan/Huang–Li 时的素数模 $\log N$ 障碍 | **PROVED** | 解析尺度证明 |
| 命题 3.3 | 精确剖分单纯形全阶多因子 LP（$|I| \le 5$，强对偶校验 $< 10^{-6}$）：大 $U = 0.125$ 单因子坍缩、小 $U = 0.0833$ 自动重现定理 2.3 交替高阶项，$\theta_\lambda = 0.50$ 全工况严格为负 | **PROVED**（离散 LP 模型） | 修正单纯形覆盖与对偶符号后的完全精确数值证实 |

---

## 精确命题与证明

### 一、路线 A：有限商定理的指数最优性、精确 $1/Z_m$ Chebyshev 恒等式与零重叠 $L^2$ 尺度障碍

Dot 在第 05 轮（`05-quotient-and-parity/A-bounded-quotient/Bounded-quotient-separation-zh.md`）证明了：若有限阿贝尔群 $G$ 上的实值非负函数 $f, g$ 满足均值 $\mathbb{E}_G[f] = \mathbb{E}_G[g] = 1$、在 $|S| = K + 1$ 个特征上的投影误差不超过 $\varepsilon$，则存在阶 $|A| \le 2^K$ 的有限商 $A = G/H$ 使
$$\delta_K \mathbb{E}_A[\bar{f}\bar{g}] - 2\varepsilon(\sqrt{K+1}+\varepsilon) \le \mathbb{E}_G[fg] \le (K+1)\mathbb{E}_A[\bar{f}\bar{g}] + 2\varepsilon(\sqrt{K+1}+\varepsilon),$$
其中由 Nazarov 不等式给出的常数为 $\delta_K = (8C)^{-2K}/(K+1)^2$。一个自然的核心问题是：$\delta_K$ 对 $K$ 的**指数衰减**究竟是 Nazarov 证明技巧的人为损失，还是抽象 $K$-稀疏 Fourier 定理不可避免的内在极限？以及对于真实素数逼近的 $\varepsilon(K)$，有限商定理能否在原则上给出非平凡下界？下面我们完整回答这两个问题。

#### 引理 1.1（平凡有限商构造，**PROVED**）
设 $G$ 为有限循环群（加法群 $\mathbb{Z}/d\mathbb{Z}$ 或素数阶乘法群 $(\mathbb{Z}/q\mathbb{Z})^*$，$d = q - 1$），$\chi \in \widehat{G}$ 为阶为 $d$ 的本原特征。对偶数 $K = 2L \ge 2$，取共轭闭特征集
$$S = \{\chi^j : -L \le j \le L\}, \qquad |S| = K + 1.$$
若 $d > 2K = 4L$，则在 Dot 的耦合商构造中（其中反射映射 $x \mapsto -x$ 满足：加法群下 $\chi(-x) = \overline{\chi(x)}$，乘法群 $(\mathbb{Z}/q\mathbb{Z})^*$ 中奇本原特征 $\chi(-1) = -1$ 满足 $\chi(-x) = -\chi(x)$），成对和集碰撞格 $L_0 = \ker(\phi : \mathbb{Z}^K \to \mathbb{Z})$ 的饱和指数严格等于 $1$，且 Dot 的有限商退化为平凡群：
$$H = G, \qquad |A| = |G/H| = 1, \qquad S \cap \widehat{A} = \{1\}, \qquad \mathbb{E}_A[\bar{f}\bar{g}] = \mathbb{E}_G[f]\mathbb{E}_G[g] = 1.$$

**证明：**
把 $S \setminus \{1\}$ 标号为 $j \in \{\pm 1, \dots, \pm L\}$。由于 $d > 4L$，对任意 $a, b, a', b' \in [-L, L]$，$(a + b) - (a' + b') \in [-4L, 4L]$，故 $a + b \equiv a' + b' \pmod d$ 当且仅当整数等式 $a + b = a' + b'$ 成立（无模 $d$ 回绕）。令 $\phi : \mathbb{Z}^{2L} \to \mathbb{Z}$ 为 $\phi(v) = \sum_{j \in \{\pm 1, \dots, \pm L\}} j v_j$，则 $L_0$ 由全部满足 $a + b = a' + b'$ 的碰撞向量生成：
- $e_j + e_{-j} \in L_0$（因为 $j + (-j) = 0 + 0$）；
- 对 $2 \le j \le L$，$e_j - e_{j-1} - e_1 \in L_0$（因为 $j + 0 = (j - 1) + 1$）。

上述 $2L - 1$ 个向量构成了 $\ker(\phi)$ 的整基（把任意 $v \in \ker(\phi)$ 先用 $e_j + e_{-j}$ 消去全部负坐标，再用 $e_j - e_{j-1} - e_1$ 递推归约至 $e_1$，最后由 $\phi(v) = 0$ 得 $e_1$ 系数为 $0$）。因此 $L_0 = \ker(\phi)$ 在 $\mathbb{Z}^{2L}$ 中已经饱和（商群 $\mathbb{Z}^{2L}/L_0 \cong \mathbb{Z}$ 无挠），饱和指数为 $1$；且对任意 $v \in L_0$，$\sum j v_j = 0 \equiv 0 \pmod d$，故原特征核满足 $H = G$，商群 $|A| = 1$。$\square$

#### 定理 1.2（二项精确见证，**PROVED**）
在引理 1.1 的设定下（$K = 2L \ge 2$，$d > 2K$），记 $\chi(x) = e^{i\theta(x)}$，定义
$$P_L(\theta) = \left(\frac{1 + \sin\theta}{2}\right)^L = \left(\frac{2 - i e^{i\theta} + i e^{-i\theta}}{4}\right)^L, \qquad f_L(x) = \frac{4^L}{\binom{2L}{L}} P_L(\theta(x)).$$
则 $f_L$ 非负、$\mathrm{supp}(\widehat{f_L}) \subseteq S$、$\mathbb{E}_G[f_L] = 1$，且无论在**加法反射** $\theta(-x) = -\theta(x)$ 还是**乘法反射** $\theta(-x) = \theta(x) + \pi$（对应哥德巴赫的 $x \mapsto -x \in (\mathbb{Z}/q\mathbb{Z})^*$）下，均有 $\sin\theta(-x) = -\sin\theta(x)$，从而精确成立：
$$\mathbb{E}_G\big[f_L(x) f_L(-x)\big] = \frac{1}{\binom{2L}{L}} = \frac{1}{\binom{K}{K/2}} \le \sqrt{\frac{\pi K}{2}} \cdot 2^{-K}.$$

**证明：**
因 $P_L(\theta)$ 是关于 $e^{\pm i\theta}$ 次数至多 $L$ 的三角多项式，且 $d > 4L$，离散群均值 $\mathbb{E}_G$ 与单位圆 Haar 积分 $\frac{1}{2\pi}\int_0^{2\pi} \cdot\,d\theta$ 对所有次数 $\le 2L$ 的三角多项式完全相等。利用 $1 + \sin\theta = 2\sin^2(\frac{\theta}{2} + \frac{\pi}{4})$，Wallis 积分给出
$$\mathbb{E}_G[P_L] = \frac{1}{2\pi}\int_0^{2\pi} \sin^{2L}(u)\,du = \frac{\binom{2L}{L}}{4^L},$$
故 $\mathbb{E}_G[f_L] = 1$。在两种反射下均有 $\sin\theta(-x) = -\sin\theta(x)$，于是
$$P_L(\theta(x)) P_L(\theta(-x)) = \left(\frac{1 - \sin^2\theta(x)}{4}\right)^L = 4^{-L}\cos^{2L}\theta(x),$$
其次数为 $2L < d$，故均值精确为
$$\mathbb{E}_G[P_L(\theta(x)) P_L(\theta(-x))] = 4^{-L} \cdot \frac{\binom{2L}{L}}{4^L} = \frac{\binom{2L}{L}}{16^L}.$$
乘以归一化系数 $(4^L / \binom{2L}{L})^2 = 16^L / \binom{2L}{L}^2$ 即得精确值 $1/\binom{2L}{L}$。由 Stirling 下界 $\binom{2L}{L} \ge 4^L / \sqrt{\pi L}$ 即得上界 $\sqrt{\pi K/2}\,2^{-K}$。$\square$

#### 定理 1.3（最优 Chebyshev 见证、精确 $1/Z_m$ 复共轭恒等式与零重叠 $L^2$ 障碍，**PROVED**）
设 $K = 4m \ge 4$，$d > 2K = 8m$，$T_m$ 为第一类 $m$ 次 Chebyshev 多项式。定义非负三角多项式
$$q_m(\theta) := T_m(1 + 2\sin\theta)^2, \qquad Z_m := \mathbb{E}_G[q_m(\theta(x))], \qquad f_m^{\mathrm{Ch}}(x) := \frac{q_m(\theta(x))}{Z_m}.$$
则 $\mathrm{supp}(\widehat{f_m^{\mathrm{Ch}}}) \subseteq S = \{\chi^j : |j| \le 2m\}$（$|S| = K + 1$），$\mathbb{E}_G[f_m^{\mathrm{Ch}}] = 1$，$|A| = 1$，且对加法与乘法反射 $x \mapsto -x$ 均成立：

1. **（精确代数恒等式）** $Z_m$ 为正整数（$Z_1 = 3, Z_2 = 65, Z_3 = 1827, Z_4 = 54273, \dots, Z_{10} = 53{,}673{,}595{,}970{,}625$），且精确满足
   $$\mathbb{E}_G\big[f_m^{\mathrm{Ch}}(x) f_m^{\mathrm{Ch}}(-x)\big] = \frac{1}{Z_m}.$$
2. **（匹配半圆势论容量的显式指数衰减）** 记底数 $\beta := \cot(\pi/8) = 1 + \sqrt{2} \approx 2.41421356$，则
   $$Z_m \ge \frac{e^{-2/\sqrt{3}}}{2\pi\sqrt{K}} (1 + \sqrt{2})^K, \qquad \mathbb{E}_G\big[f_m^{\mathrm{Ch}}(x) f_m^{\mathrm{Ch}}(-x)\big] = \frac{1}{Z_m} \le 2\pi e^{2/\sqrt{3}} \sqrt{K}\,(1 + \sqrt{2})^{-K} < 20\sqrt{K}\,(1 + \sqrt{2})^{-K}.$$
3. **（零重叠截断见证与 $L^2$ 投影误差障碍）** 设 $h_m(x) := \frac{\mathbf{1}_{\sin\theta(x) > 0} f_m^{\mathrm{Ch}}(x)}{1 - \eta_m}$，其中 $\eta_m := \mathbb{E}_G[\mathbf{1}_{\sin\theta(x) \le 0} f_m^{\mathrm{Ch}}(x)] \le \frac{1}{2 Z_m}$。则 $h_m \ge 0$，$\mathbb{E}_G[h_m] = 1$，具有**严格零反射重叠**：
   $$\mathbb{E}_G\big[h_m(x) h_m(-x)\big] = 0,$$
   但其到 $K$-稀疏子空间 $\mathrm{span}(S)$ 的 $L^2$ 逼近误差指数级微小：
   $$\|h_m - \mathrm{Proj}_S(h_m)\|_2 \le \|h_m - f_m^{\mathrm{Ch}}\|_2 \le \frac{1 + 2\|f_m^{\mathrm{Ch}}\|_2}{Z_m} < 190 K^{3/4} (1 + \sqrt{2})^{-K}.$$

**证明：**
- **第 1 部分（精确 $1/Z_m$ 恒等式的完整推导）：** 记 $s = \sin\theta$，$x = 1 + 2s$，$y = 1 - 2s$。直接代数展开得
  $$x y = 1 - 4s^2 = 2\cos(2\theta) - 1, \qquad (x^2 - 1)(y^2 - 1) = -16s^2(1 - s^2) = -4\sin^2(2\theta).$$
  考察复数 $w = e^{2i\theta}$，令 $u = 2w - 1 = (2\cos 2\theta - 1) + 2i\sin(2\theta)$。若取支路使 $x = \cos\alpha, y = \cos\beta$（在 $\mathbb{C}$ 上解析延拓），则
  $$\cos(\alpha + \beta) = x y - \sqrt{1 - x^2}\sqrt{1 - y^2} = (2\cos 2\theta - 1) \pm 2i\sin(2\theta) \in \{2w - 1,\, 2\bar{w} - 1\},$$
  且 $\cos(\alpha - \beta)$ 取共轭值。由 Chebyshev 乘积恒等式 $T_n(\cos\alpha)T_n(\cos\beta) = \frac{1}{2}(T_n(\cos(\alpha+\beta)) + T_n(\cos(\alpha-\beta)))$（作为 $s$ 的多项式恒等式在实轴上全纯延拓成立），立即得到对一切整数 $n \ge 0$：
  $$T_n(1 + 2\sin\theta)\, T_n(1 - 2\sin\theta) = \mathrm{Re}\big(T_n(2 e^{2i\theta} - 1)\big).$$
  因为 $T_n(2w - 1)$ 是关于 $w = e^{2i\theta}$ 的 $n$ 次多项式（关于 $e^{i\theta}$ 次数为 $2n$），当 $d > 2n$ 时，其在群 $G$ 上的离散均值与单位圆 Haar 均值相等，由解析函数均值定理精确等于常数项 $T_n(2\cdot 0 - 1) = T_n(-1) = (-1)^n$！
  现在取 $n = 2m$（满足 $2n = 4m = K < d$），利用倍角公式 $q_m(\theta) = T_m(1+2s)^2 = \frac{1 + T_{2m}(1+2s)}{2}$，记 $E_1 = \mathbb{E}_G[T_{2m}(1+2s)] = \mathbb{E}_G[T_{2m}(1-2s)] = 2Z_m - 1$，则
  $$\mathbb{E}_G[q_m(\theta) q_m(-\theta)] = \frac{1 + E_1 + E_1 + \mathbb{E}_G[T_{2m}(1+2s)T_{2m}(1-2s)]}{4} = \frac{1 + 2(2Z_m - 1) + (-1)^{2m}}{4} = Z_m.$$
  两边同除以 $Z_m^2$ 即得精确恒等式 $\mathbb{E}_G[f_m^{\mathrm{Ch}}(x)f_m^{\mathrm{Ch}}(-x)] = 1/Z_m$。进一步，由于 $q_m(\theta)$ 关于 $2\sin\theta = -i(e^{i\theta} - e^{-i\theta})$ 具有整系数，其常数项 $Z_m$ 为正整数。
- **第 2 部分（$Z_m$ 的初等下界）：** 由于 $q_m$ 次数为 $4m < d$，$Z_m = \frac{1}{2\pi}\int_0^{2\pi} T_m(1 + 2\sin\theta)^2\,d\theta$。仅保留峰顶区间 $|\theta - \frac{\pi}{2}| \le \frac{1}{\sqrt{m}}$（长度 $\frac{2}{\sqrt{m}} = \frac{4}{\sqrt{K}}$）。在该区间上，$x = 1 + 2\sin\theta \ge 3 - (\theta - \frac{\pi}{2})^2 \ge 3 - \frac{1}{m} \ge 2$。记 $u(x) = \mathrm{arccosh}(x)$，因 $u''(x) < 0$ 在 $[2, 3]$ 上凹且 $u'(2) = \frac{1}{\sqrt{3}}$，有
  $$u(x) \ge u(3) - u'(2)(3 - x) \ge \mathrm{arccosh}(3) - \frac{1}{\sqrt{3}\,m}.$$
  而 $e^{\mathrm{arccosh}(3)} = 3 + 2\sqrt{2} = (1 + \sqrt{2})^2$，故在峰顶区间上恒有
  $$T_m(x) = \cosh(m u(x)) \ge \frac{1}{2} e^{m u(x)} \ge \frac{1}{2} e^{-1/\sqrt{3}} (1 + \sqrt{2})^{2m}.$$
  平方并乘以区间测度 $\frac{2}{2\pi\sqrt{m}} = \frac{2}{\pi\sqrt{K}}$，即得
  $$Z_m \ge \frac{2}{\pi\sqrt{K}} \cdot \frac{1}{4} e^{-2/\sqrt{3}} (1 + \sqrt{2})^{4m} = \frac{e^{-2/\sqrt{3}}}{2\pi\sqrt{K}} (1 + \sqrt{2})^K,$$
  取倒数即得 $1/Z_m \le 2\pi e^{2/\sqrt{3}} \sqrt{K} (1 + \sqrt{2})^{-K}$（数值常数 $2\pi e^{2/\sqrt{3}} \approx 19.936 < 20$）。
- **第 3 部分（零重叠截断与 $L^2$ 障碍）：** 当 $\sin\theta \le 0$ 时，$1 + 2\sin\theta \in [-1, 1]$，故 $0 \le q_m(\theta) = T_m(1 + 2\sin\theta)^2 \le 1$！于是下半圆质量 $\eta_m \le \frac{1}{2 Z_m} \le \frac{1}{6}$，且
  $$\|h_m - f_m^{\mathrm{Ch}}\|_2 \le \left\|\mathbf{1}_{\sin\theta \le 0} f_m^{\mathrm{Ch}}\right\|_2 + \frac{\eta_m}{1 - \eta_m}\|f_m^{\mathrm{Ch}}\|_2 \le \frac{1}{\sqrt{2} Z_m} + \frac{1}{Z_m}\|f_m^{\mathrm{Ch}}\|_2 \cdot \frac{1}{2(1 - 1/6)} \le \frac{1 + 2\|f_m^{\mathrm{Ch}}\|_2}{Z_m}.$$
  又由 Parseval 及 $q_m(\theta) \le T_m(3)^2 \le (1 + \sqrt{2})^{4m} = (1 + \sqrt{2})^K$，得 $\|f_m^{\mathrm{Ch}}\|_2^2 = \mathbb{E}_G[q_m^2]/Z_m^2 \le (1+\sqrt{2})^K / Z_m \le 2\pi e^{2/\sqrt{3}} \sqrt{K}$，从而 $\|f_m^{\mathrm{Ch}}\|_2 \le \sqrt{20}\,K^{1/4}$，代入上式得
  $$\|h_m - \mathrm{Proj}_S(h_m)\|_2 \le \|h_m - f_m^{\mathrm{Ch}}\|_2 \le \frac{1 + 2\sqrt{20}\,K^{1/4}}{Z_m} < (1 + 8.95) \cdot 20 K^{3/4}(1+\sqrt{2})^{-K} < 190 K^{3/4}(1 + \sqrt{2})^{-K}.$$
  最后因 $\sin\theta(x) > 0$ 与 $\sin\theta(-x) > 0$ 互斥，故 $\mathbb{E}_G[h_m(x) h_m(-x)] = 0$ 严格成立。$\square$

#### 推论 1.4（路线 A 真实素数 $L^2$ 尺度障碍，**PROVED**）
在任何仅使用谱支集大小 $|S| = K + 1$、非负性与 $L^2$ 逼近误差 $\varepsilon(K)$ 的抽象有限商/稀疏 Fourier 下界框架中（包括 Dot 第 05 轮 `05-quotient-and-parity/A-bounded-quotient` §6 的 $H^{-A}$ 或 $(1+\lambda)e^{-c\lambda}$ 截断，甚至在 GRH 下取到 $K \sim \frac{H\log H}{2\pi}$ 时素数 Fourier 截断的 $L^2$ 误差 $\varepsilon(K)$ 最多仅按 $K^{-A}$ 多项式衰减），只要 $\varepsilon(K) \ge 190 K^{3/4}(1 + \sqrt{2})^{-K}$，就存在平凡商（$|A| = 1$）且严格零重叠（$\mathbb{E}_G[h_m(x)h_m(-x)] = 0$）的非负反例 $h_m$。因此：**仅仅改进 Nazarov 不等式常数绝不可能跨越真实素数的 $L^2$ 逼近尺度，路线 A 若要推进，必须引入超越“$|S| = K + 1$ 与 $L^2$ 误差”的额外算术刚性结构。** $\square$

---

### 二、路线 B：一维奇奇偶线性筛完整三层相图（含精确 Dickman–Buchstab 标度律与第 06 轮因子化自查）

设 $\mathcal{B} \subset [2, N)$ 为任意**纯由无平方奇-$\Omega$ 整数构成的一维筛序列**（例如哥德巴赫奇部 $\mathcal{A}^- = (1 - \lambda)\mathcal{A}$，对素数赋权 $2$、对偶 $\Omega$ 赋权 $0$、对奇合数赋权 $2$），总规模 $X_{\mathcal{B}}$，局部密度函数 $g(p)$ 满足一维筛公理 $\prod_{w \le p < z}(1 - g(p))^{-1} = \frac{\log z}{\log w}(1 + O(\frac{1}{\log w}))$，令 $V(z) = \prod_{p < z}(1 - g(p)) \sim C_{\mathcal{B}} e^{-\gamma} / \log z$。记 $S(\mathcal{B}_d, z) = \sum_{n \in \mathcal{B},\, d \mid n,\, (n/d, P(z)) = 1} 1$，线性筛上、下界函数为 $F(s), f(s)$。

#### 引理 2.1（线性 Richert 奇奇偶权的两行证明与凸幂次唯一最优性，**PROVED**）
对任意 $V \in (1/3, 1)$ 与 $0 < U < V$，定义线性 Richert 奇奇偶权
$$w_{U, V}^{\mathrm{lin}}(n) := 1 - \frac{1}{3V - 1} \sum_{\substack{p \mid n \\ N^U \le p < N^V}} \left(V - \frac{\log p}{\log N}\right).$$
则对一切满足 $2 \le n < N$、$P^-(n) \ge N^U$ 的无平方奇-$\Omega$ 整数 $n$：
1. 若 $n$ 为素数，则 $w_{U, V}^{\mathrm{lin}}(n) \le 1$；且当 $n \ge N^V$ 时精确取等号 $w_{U, V}^{\mathrm{lin}}(n) = 1$；
2. 若 $n$ 为奇合数（即 $\Omega(n) = k \ge 3$ 为奇数），则**严格成立** $w_{U, V}^{\mathrm{lin}}(n) < 0$。

特别地，取极简有理阈值 $V = 1/2$ 时，系数 $\frac{1}{3V - 1} = 2$，权函数化为
$$w_{U, 1/2}^{\mathrm{lin}}(n) = 1 - \sum_{\substack{p \mid n \\ N^U \le p < N^{1/2}}} \left(1 - \frac{2\log p}{\log N}\right) \le \mathbf{1}_{\Omega(n) = 1}.$$
此外，对任意凸幂次权族 $\rho_p(t) = C_p (V - t)_+^p$（$p \ge 1$），使所有奇合数权 $\le 0$ 的最优归一化常数满足 $C_p = 3^{p-1}/(3V - 1)^p$（由 $s = 0, r = 3$ 均分三素数控制），仅在 $p = 1$ 时同时在 $s = 0, 1, 2$ 三类分支上取得精确平衡 $C_1 = 1/(3V - 1)$。

**证明（核心仅两行）：**
设 $n = p_1 \cdots p_k < N$ 为奇合数（$k \ge 3$ 奇数），记 $t_i = \frac{\log p_i}{\log N} \ge U$，则 $\sum_{i=1}^k t_i < 1$。设其中有 $s$ 个素因子满足 $t_i \ge V$，因 $3V > 1$ 故必有 $s \in \{0, 1, 2\}$。剩下的 $r = k - s \ge 3 - s$ 个素因子全部落在 $[U, V)$ 内且满足 $\sum_{t_i < V} t_i < 1 - sV$，因此
$$\sum_{t_i < V} (V - t_i) = r V - \sum_{t_i < V} t_i > (3 - s)V - (1 - sV) = 3V - 1 \quad (sV\text{ 项精确抵消！})$$
两边除以 $3V - 1 > 0$ 即得 $w_{U, V}^{\mathrm{lin}}(n) < 0$。对凸幂次 $p \ge 1$，由 Jensen 不等式 $\sum_{i=1}^r (V - t_i)^p \ge r(V - \frac{1-sV}{r})^p$，且函数 $r \mapsto r(V - A/r)^p$ 导数为 $(V - A/r)^{p-1}(V + (p-1)A/r) > 0$ 严格递增，故下确界必在 $r = 3 - s$ 处达到，分别给出 $c_s = \frac{(3-s)^{p-1}}{(3V-1)^p}$；$p > 1$ 时 $c_0 = 3^{p-1}/(3V-1)^p$ 严格放大，而在 $p = 1$ 时 $c_0 = c_1 = c_2 = 1/(3V-1)$ 三支全齐平。$\square$

#### 定理 2.2（一阶单素数零切换奇奇偶线性筛，**PROVED** 对一般奇-$\Omega$ 序列；**CONDITIONAL** 对哥德巴赫）
设一维奇-$\Omega$ 序列 $\mathcal{B} \subset [2, N)$ 满足：存在 $\theta > 0$ 与 $V \in (1/3, \theta)$，使得对线性筛下界权 $\lambda^-$（水平 $D = N^\theta$）与单素数加权上界 $\mathbf{1}_{p \in [N^U, N^V)} * \lambda^+_{D/p}$（即 1-素数 $\times$ well-factorable 分布水平 $\theta$，特别地任何 $L^1$ 水平 $EH_{\mathcal{B}}(\theta)$ 皆充分），筛余项满足 $O(X_{\mathcal{B}} / (\log N)^A)$。则对任意 $0 < U < V < \theta$ 且 $\theta/U > 2$，
$$\#\{p \in \mathcal{B} : p \ge N^V\} \ge \frac{X_{\mathcal{B}} C_{\mathcal{B}}}{\log N}\left(\frac{f(\theta/U)}{e^\gamma U} - \frac{1}{3V - 1}\int_U^V \frac{V - t}{t} \cdot \frac{F((\theta - t)/U)}{e^\gamma U}\,dt + o(1)\right).$$
**（突破经典线性筛极限 $s = 2$）** 在**完全不使用 Chen 切换、不使用任何无号序列 $\mathcal{A}$、不使用任何多素数因子 $d = p_1\cdots p_r$** 的前提下，上述下界对一切
$$\theta > \theta_{\mathrm{lin}}^* = 0.536519 \qquad (U = 0.1100,\; V = 0.50096,\; \text{有效筛比 } s = 3\theta = 1.609556 < 2)$$
严格为正！即使固定极简有理参数 $U = 11/100,\; V = 1/2$，临界阈值亦为 $\theta^* = 0.536546$（$s = 1.609637$），较经典线性筛极限 $s = 2$（$\theta = 2/3$，对应 $S(\mathcal{B}, N^{1/3})$）大幅推进 $0.390$，较第 06 轮阶梯权零切换阈值 $0.5574$ 推进 $0.0209$。

**证明：** 由引理 2.1 对 $n \in \mathcal{B}$ 且 $(n, P(N^U)) = 1$ 求和，交换素数求和次序得
$$\#\{p \in \mathcal{B} : p \ge N^V\} \ge S(\mathcal{B}, N^U) - \frac{1}{3V - 1}\sum_{N^U \le p < N^V} \left(V - \frac{\log p}{\log N}\right) S(\mathcal{B}_p, N^U).$$
首项套用线性筛下界 $f(\theta/U)$，第二项套用线性筛上界 $F((\theta - t)/U)$ 并以 Mertens 分部求和将 $\sum_p g(p) \cdots$ 化为 $\int_U^V \frac{dt}{t} \cdots$，即得目标积分下界。当 $U = 11/100, V = 1/2$ 时，由 `compute_odd_linear_sieve.c` 的 $M = 4000$ 与 $M = 1000$ 双分辨率求积（全部误差 $< 2.3 \times 10^{-6}$）：$\theta = 0.537$ 处下界 $+0.008279$，$\theta = 0.540$ 处 $+0.061579$，$\theta = 0.600$ 处 $+0.772820$，而在经典线性筛给出 $0$ 的 $\theta = 2/3$（$s = 2$）处高达 $+1.129263$。$\square$

#### 定理 2.3（全阶奇 von Mangoldt 筛与精确 Dickman–Buchstab 普适标度律 $\Phi(c)$，**PROVED** 对一般奇-$\Omega$ 序列；**CONDITIONAL** 对哥德巴赫）
设一维奇-$\Omega$ 序列 $\mathcal{B} \subset [N/(\log N)^3, N]$ 具有水平 $D = N^\theta$（$\theta = \frac{1}{2} + \delta$，$\delta \ge 0$）的 $(N^{1/2}, N^\delta)$-可因子化线性筛余项界（即对任意 $d \le N^{1/2}$ 与水平 $D/d$ 的 well-factorable 权 $\lambda^{\pm}_{D/d}$，余项和为 $o_U(X_{\mathcal{B}}/\log N)$；注：因 $d \le N^{1/2}$，乘积 $d \cdot \lambda^{\pm}_{D/d}$ 自动可分解为 $m_1 m_2$ 且 $m_1 \le N^{1/2},\; m_2 \le N^\delta$；特别地任何 $L^1$ 水平 $EH_{\mathcal{B}}(1/2 + \delta)$ 皆充分）。

对任意固定 $U \in (0, 1/4)$，在命题 3.1(a) 取 $D = \sqrt{n}$ 的精确恒等式
$$\frac{\Lambda(n)}{\log n} = \sum_{\substack{d \mid n \\ d \le \sqrt{n}}} \mu(d)\left(1 - \frac{2\log d}{\log n}\right) \qquad (\text{对一切无平方奇-}\Omega\text{ 整数 } n \text{ 精确成立！})$$
上限制 $P^-(n) \ge N^U$ 并对 $n \in \mathcal{B}$ 求和，按 $\mu(d) = \pm 1$ 分别套用线性筛下界 $f$（$\omega(d)$ 为偶）与上界 $F$（$\omega(d)$ 为奇），得到严格下界
$$\#\{p \in \mathcal{B} : p \ge N^U\} \ge \frac{X_{\mathcal{B}} C_{\mathcal{B}}}{\log N}\big(LB(\theta, U) + o_U(1)\big),$$
其中（记 $\omega(v)$ 为 Buchstab 函数，$\rho(v)$ 为 Dickman–de Bruijn 函数，$L = \frac{1}{2U}$）：
$$LB(\theta, U) = \frac{2}{e^\gamma}\int_0^{L} \rho(v)\,dv - \frac{1 - f(\theta/U)}{e^\gamma U} - \frac{1}{e^\gamma U}\int_1^L \left(1 - \frac{v}{L}\right)\!\left[\frac{\omega(v)}{2}\big(F - f\big) + \frac{\rho'(v)}{2}\big(F + f - 2\big)\right]_{\frac{\theta}{U} - v}\!dv.$$
**（精确闭式普适标度律）** 令 $U \to 0^+$ 同时保持标度比 $c := \delta / U \ge 0$ 固定，则 $LB(\frac{1}{2} + c U, U)$ 收敛到精确闭式函数 $\Phi(c)$：
$$\lim_{\substack{U \to 0^+ \\ \delta / U = c}} LB\!\left(\frac{1}{2} + \delta,\; U\right) = \Phi(c) := \begin{cases} \dfrac{2}{e^\gamma}\big(2c - 1 - c\log c\big), & 0 \le c \le 1, \\[10pt] \dfrac{2}{e^\gamma}\!\left(\displaystyle\int_0^{c-1}\rho(v)\,dv + c\,\rho(c)\right), & c \ge 1. \end{cases}$$
由此直接推出三条精确结论：
1. **（$\theta = 1/2$ 处精确奇偶壁垒）** $\lim_{U \to 0^+} LB(1/2, U) = \Phi(0) = -2 e^{-\gamma} = -1.122918967\ldots < 0$；
2. **（精确正性临界比）** $\Phi(c)$ 在 $[0, \infty)$ 上严格单调递增，唯一零点为 $2c^* - 1 - c^*\log c^* = 0$ 的解 $c^* = 0.317844433\ldots$，且在 $c = 1$（即 $U = \delta$）处已达精确值 $\Phi(1) = +2 e^{-\gamma} = +1.122918967\ldots > 0$；
3. **（任意 $\theta > 1/2$ 的精确素数渐近，零切换！）** 对任意固定 $\delta > 0$，令 $U \to 0^+$（则 $c = \delta/U \to \infty$），由 $\int_0^\infty \rho(v)\,dv = e^\gamma$ 得 $\lim_{c \to \infty} \Phi(c) = 2$，即**全阶奇 von Mangoldt 线性筛在零切换、零无号 $\mathcal{A}$ 下对一切 $\theta = \frac{1}{2} + \delta > \frac{1}{2}$ 均恢复精确素数主项 $2 X_{\mathcal{B}} C_{\mathcal{B}} / \log N$**！

**完整解析证明：**
1. **误差项估计：** 对 $n \in [N/(\log N)^3, N]$ 且 $P^-(n) \ge N^U$，有 $\omega(n) \le \lfloor 1/U \rfloor$，故 $n$ 至多有 $2^{1/U} = O_U(1)$ 个因子；把 $\log n$ 换为 $\log N$ 且把 $d \le \sqrt{n}$ 换为 $d \le \sqrt{N}$ 产生的逐点误差至多 $O_U(\frac{\log\log N}{\log N})$，对 $S(\mathcal{B}, N^U) \ll_U X_{\mathcal{B}} C_{\mathcal{B}} / \log N$ 求和仅贡献 $O_U(X_{\mathcal{B}} C_{\mathcal{B}} \frac{\log\log N}{\log^2 N}) = o_U(X_{\mathcal{B}} C_{\mathcal{B}}/\log N)$。
2. **粗糙因子按 $\omega(d)$ 奇偶的 Buchstab–Dickman 分解：** 记 $g_r(t)\,dt$ 为满足 $\omega(d) = r$、$P^-(d) \ge N^U$ 且 $\frac{\log d}{\log N} \in [t, t+dt]$ 的无平方整数 $d$ 的倒数和密度。则 $g_1(t) = 1/t$（$t \ge U$），且由对称和 $t = (t - x) + x$ 得递推 $t g_r(t) = \int_{(r-1)U}^{t-U} g_{r-1}(y)\,dy$。作无量纲缩放 $v = t/U$、$G_r(v) := U g_r(v U)$，则 $G_1(v) = 1/v$（$v \ge 1$），$v G_r(v) = \int_{r-1}^{v-1} G_{r-1}(w)\,dw$。令 $S_+(v) = \sum_{r \ge 1} G_r(v)$ 与 $S_-(v) = \sum_{r \ge 1} (-1)^{r-1} G_r(v)$，立即满足：
   $$v S_+(v) = 1 + \int_1^{v-1} S_+(w)\,dw \implies S_+(v) = \omega(v),$$
   $$v S_-(v) = 1 - \int_1^{v-1} S_-(w)\,dw \implies S_-(v) = -\rho'(v),$$
   （验证：$\omega(v) = 1/v$ 于 $[1, 2]$ 且 $(v\omega)' = \omega(v-1)$；$-\rho'(v) = \rho(v-1)/v$ 且 $1 - \int_1^{v-1}(-\rho'(w))\,dw = \rho(v-1)$）。故精确有
   $$G_{\mathrm{odd}}(v) = \frac{\omega(v) - \rho'(v)}{2}, \qquad G_{\mathrm{even}}(v) = \frac{\omega(v) + \rho'(v)}{2} \qquad (v \ge 1).$$
   代入 $LB(\theta, U)$ 并利用 $F = 1 + (F - 1), f = 1 - (1 - f)$ 及分部积分 $\frac{1}{e^\gamma U}(1 + \int_1^L (1 - \frac{v}{L})\rho'(v)\,dv) = \frac{2}{e^\gamma}\int_0^L \rho(v)\,dv$，即得精确积分式。
3. **线性筛差函数的精确 Dickman 恒等式：** 记 $D(u) := F(u) - f(u)$。在 $(0, 2]$ 上 $u D(u) = 2 e^\gamma$；在 $(2, \infty)$ 上线性筛延迟微分方程 $(u F)' = f(u-1)$ 与 $(u f)' = F(u-1)$ 相减得 $(u D(u))' = -D(u - 1)$。定义 $h(v) := \frac{(v + 1) D(v + 1)}{2 e^\gamma}$（$v \ge 0$）：在 $v \in [0, 1]$ 上 $h(v) = 1 = \rho(v)$；在 $v > 1$ 上
   $$h'(v) = \frac{-D(v)}{2 e^\gamma} = -\frac{v D(v)}{2 e^\gamma \cdot v} = -\frac{h(v - 1)}{v},$$
   恰为 Dickman 微分方程！故对一切 $u \ge 1$ 恒有
   $$u\big(F(u) - f(u)\big) = 2 e^\gamma \rho(u - 1) \qquad (\text{且对 } u \in (0, 1],\; u(F(u) - f(u)) = 2 e^\gamma).$$
4. **标度极限的闭式求值：** 令 $L = \frac{1}{2U} \to \infty$，$\theta/U = L + c$，作换元 $w = L - v \in [0, L - 1]$，则 $u = w + c$ 且 $\frac{1 - v/L}{e^\gamma U} = \frac{2 w}{e^\gamma}$。因 $\rho'(L - w) \to 0$ 超指数衰减、$\omega(L - w) \to e^{-\gamma}$ 且 $1 - f(L + c) = o(U)$，由控制收敛定理得
   $$\lim_{\substack{U \to 0^+ \\ \delta/U = c}} LB\!\left(\frac{1}{2} + \delta, U\right) = 2 - \frac{1}{e^{2\gamma}} \int_0^\infty w\big(F(w + c) - f(w + c)\big)\,dw.$$
   - 当 $0 \le c \le 1$ 时，拆分 $[0, 1 - c]$ 与 $[1 - c, \infty)$，并代入 $w(F - f)$ 的 Dickman 恒等式与 $\int_0^\infty \frac{\rho(v)}{v+1}\,dv = \int_0^\infty (-\rho'(v+1))\,dv = \rho(1) = 1$：
     $$\frac{1}{2 e^\gamma}\int_0^\infty w(F(w+c)-f(w+c))\,dw = \int_0^{1-c}\left(1 - \frac{c}{w+c}\right)dw + \int_0^\infty \left(1 - \frac{c}{v+1}\right)\rho(v)\,dv = (1 - c + c\log c) + (e^\gamma - c),$$
     故 $\Phi(c) = 2 - \frac{2}{e^\gamma}(e^\gamma + 1 - 2c + c\log c) = \frac{2}{e^\gamma}(2c - 1 - c\log c)$。
   - 当 $c \ge 1$ 时，$w + c \ge 1$ 恒成立，令 $v = w + c - 1 \in [c - 1, \infty)$，利用 $\int_{c-1}^\infty \frac{\rho(v)}{v+1}\,dv = \int_{c-1}^\infty (-\rho'(v+1))\,dv = \rho(c)$ 与 $\int_0^\infty \rho(v)\,dv = e^\gamma$，即得
     $$\Phi(c) = 2 - \frac{2}{e^\gamma}\left(\int_{c-1}^\infty \rho(v)\,dv - c\rho(c)\right) = \frac{2}{e^\gamma}\left(\int_0^{c-1}\rho(v)\,dv + c\rho(c)\right). \quad \square$$

#### 定理 2.4（第 06 轮 PR #1 因子化自查与严格 2-well-factorable $BV_\lambda^{\mathrm{wf}}(\theta_\lambda)$ 阈值，**PROVED** 归约 / **CONDITIONAL** 强哥德巴赫）

**【对第 06 轮 PR #1 定理 3 的独立自查与修订记录】**
在本代理第 06 轮报告（PR #1，提交 `4f20bc5`）定理 3 中，我们以假设 $BV_\lambda^{\mathrm{wf}}(\theta_\lambda)$ 得到了强哥德巴赫阈值 $\theta_\lambda > 0.5208$（配 $BV(1/2)$）与 $\theta_\lambda > 0.5119$（配 Lichtman `0.5969`），其中使用的权函数 $w_{U, V}^{\mathrm{odd}}$ 的上截断达到 $V \approx 0.37\text{--}0.40 > \theta_\lambda / 2 \approx 0.26$。本轮严格复核发现：
- 当单素数 $p \sim P > \sqrt{D} = N^{\theta_\lambda/2}$ 时，卷积 $\mathbf{1}_{p \sim P} * \lambda^+_{D/P}$ 在平衡分解 $D_1 = D_2 = \sqrt{D}$ 下**无法**装入任一因子（因 $p > D_1, D_2$），故它**不是严格 2-well-factorable**，而属于**1-素数 $\times$ well-factorable**（等价于最大因子允许至 $\max(N^V, N^{\theta_\lambda/2})$ 的 $(N^V, N^{\theta_\lambda - V})$-可因子化权）。
- 相反，当且仅当 $p \le \sqrt{D} = N^{\theta_\lambda/2}$ 时，对任意 $D_1 D_2 = D$ 必有 $\max(D_1, D_2) \ge \sqrt{D} \ge p$，故 $p$ 总可吸收进较大因子，使 $\mathbf{1}_{p \sim P} * \lambda^+_{D/P}$ **100% 严格满足 2-well-factorable 定义**！

现在假设**仅使用严格 2-well-factorable $BV_\lambda^{\mathrm{wf}}(\theta_\lambda)$**（即仅对 $S(\mathcal{A}^-, N^U)$ 及 $p \le N^{\theta_\lambda/2}$ 的 $S(\mathcal{A}^-_p, N^U)$ 使用 $\mathcal{A}^-$ 分布假设；对 $p > N^{\theta_\lambda/2}$ 一律使用逐点不等式 $\mathcal{A}^- \le 2\mathcal{A}$ 并仅调用**无条件已知**的无号序列 $\mathcal{A}$ 分布定理 $BV(1/2)$ 或 Lichtman $66/107$！），则强哥德巴赫猜想仍可在显著低于经典门槛 $2/3 \approx 0.6667$ 的水平成立：

| 严格 2-well-factorable 工况 | 对 $\mathcal{A}^-$ 使用的项 | 无条件无号 $\mathcal{A}$ 输入 | 临界阈值 $\theta_\lambda^*$ | 最优 $(U, V)$ | 认证见证 $(\theta, \text{下界}, \text{双分辨率差})$ |
|---|---|---|---|---|---|
| **零 $T_2$ 原生 $S(\mathcal{A}^-, N^U)$** + Chen 切换（BV） | 仅 $S(\mathcal{A}^-, N^U)$（**零单素数项！**） | $BV(1/2)$ | **$0.599704$** | $(0.268, -)$ | $\theta=0.601:\; +0.011445$（差 $3.8\times 10^{-8}$） |
| **零 $T_2$ 原生 $S(\mathcal{A}^-, N^U)$** + Chen 切换（Lichtman） | 仅 $S(\mathcal{A}^-, N^U)$（**零单素数项！**） | Lichtman $0.5969$ | **$0.583258$** | $(0.252, -)$ | $\theta=0.585:\; +0.015143$（差 $7.9\times 10^{-8}$） |
| **严格 2-wf 阶梯权** + Chen 切换（BV） | $S(\mathcal{A}^-, N^U)$ 与 $p \le N^{0.295} < N^{\theta_\lambda/2}$ | 仅切换用 $BV(1/2)$ | **$0.591812$** | $(0.210, 0.295)$ | $\theta=0.595:\; +0.026462$（差 $2.0\times 10^{-7}$） |
| **严格 2-wf 阶梯权 + 无号尾** + Chen 切换（Lichtman） | $S(\mathcal{A}^-, N^U)$ 与 $p \le N^{\theta_\lambda/2}$ | Lichtman $66/107$ / $0.5969$ | **$0.571137$** | $(0.120, 0.340)$ | $\theta=0.578:\; +0.066125$（差 $3.7\times 10^{-6}$） |
| **零切换严格 2-wf $w_{U, V}^{\mathrm{lin}}$ + 无号尾**（Lichtman） | $S(\mathcal{A}^-, N^U)$ 与 $p \le N^{\theta_\lambda/2}$ | Lichtman $66/107$（零切换！） | **$0.600171$** | $(0.125, 0.485)$ | $\theta=0.601:\; +0.007652$（差 $9.8\times 10^{-7}$） |

**证明要点：**
- 对前两行（零 $T_2$）：取 $U \ge 1/5$（故无 $P_5$ 及更高奇合数），于是在 $\mathcal{A}^-$ 上精确成立 $S(\mathcal{A}^-, N^U) = 2\pi_2(N) + 2\#\{P_3 \in \mathcal{A}: P^-(n) \ge N^U\} + O(N^U)$。用单次原生 Iwaniec 下界筛估计 $S(\mathcal{A}^-, N^U)$，再以 Chen 切换（其内积分可解析化为 $\int_U^{1/3} \frac{\log((1-2t_1)/t_1)}{t_1(1-t_1)}\,dt_1$）上界 $P_3$ 即得；
- 对后三行：把 $T_2$ 在 $t = \theta_\lambda/2$ 处精确拆分为 $[U, \min(V, \theta_\lambda/2)]$（严格 2-well-factorable，取 $\min(F((\theta_\lambda-t)/U), 2F((\theta_1-t)/U))$）与 $[\theta_\lambda/2, V]$（纯无条件无号上界 $2F((\theta_1 - t)/U)$）；$P_3$ 剩余积分在 $t_2 = V$ 与 $t_3 = V$ 处精确分段，内层解析求积 $\frac{1}{1-t_1}\log\frac{x_1(1-t_1-x_0)}{x_0(1-t_1-x_1)}$，彻底消除阶梯跳变误差。注意第三行（$U = 0.210, V = 0.295 < 0.5918/2$）甚至完全未用到无号尾 $T_2$。$\square$

---

### 三、路线 B：奇奇偶因子补对精确恒等式、亚平方根对数尺度双障碍与全阶 LP 验证

#### 命题 3.1（奇奇偶因子补对精确恒等式，**PROVED**）
对任意无平方奇-$\Omega$ 整数 $2 \le n \le N$（此时 $\mu(n) = -1$，对一切 $d \mid n$ 有 $\mu(n/d) = -\mu(d)$）：
- **(a) 超平方根情形（$D \ge \sqrt{N}$）：**
  $$\Lambda(n) = \sum_{\substack{d \mid n \\ d \le D}} \mu(d)\log\frac{D}{d} + \sum_{\substack{e \mid n \\ e < n/D}} \mu(e)\log\frac{n/D}{e}.$$
  特别取 $D = \sqrt{n}$ 即得 $\Lambda(n) = 2\sum_{d \mid n,\, d \le \sqrt{n}} \mu(d)\log(\sqrt{n}/d)$（即定理 2.3 的精确起点）。
- **(b) 亚平方根情形（$1 \le D \le \sqrt{n}$）：**
  $$\Lambda(n) = 2\sum_{\substack{d \mid n \\ d \le D}} \mu(d)\log\frac{D}{d} + \log\!\left(\frac{n}{D^2}\right)\sum_{\substack{e \mid n \\ e \le D}} \mu(e) - \sum_{\substack{d \mid n \\ D < d < n/D}} \mu(d)\log\frac{d}{D}.$$
  （注：中间项符号为严格 **`+`**，本轮在穷举检验中曾捕获并修正初稿的负号笔误。）

**证明：**
由 Möbius 反演 $\Lambda(n) = -\sum_{d \mid n}\mu(d)\log d$ 与 $\sum_{d \mid n}\mu(d) = 0$，对任意 $D > 0$ 有
$$\Lambda(n) = \sum_{d \mid n} \mu(d)\log\frac{D}{d} = \sum_{\substack{d \mid n \\ d \le D}} \mu(d)\log\frac{D}{d} - \sum_{\substack{d \mid n \\ d > D}} \mu(d)\log\frac{d}{D}.$$
在第二项中作补因子代换 $e = n/d$，利用 $\mu(d) = -\mu(e)$ 及 $\log(d/D) = \log((n/D)/e)$：
- 当 $D \ge \sqrt{N} \ge \sqrt{n}$ 时，$d > D \iff e < n/D$，直接得 $-\sum_{d > D} \mu(d)\log(d/D) = +\sum_{e < n/D} \mu(e)\log((n/D)/e)$，证毕 (a)。
- 当 $D \le \sqrt{n}$ 时，把 $d > D$ 拆为中间窗 $D < d < n/D$ 与大尾 $d \ge n/D \iff e \le D$；在大尾上 $\log(d/D) = \log(n/D^2) + \log(D/e)$，结合 $-\mu(d) = +\mu(e)$ 得
  $$-\sum_{d \ge n/D} \mu(d)\log\frac{d}{D} = \sum_{e \le D} \mu(e)\log\frac{n}{D^2} + \sum_{e \le D}\mu(e)\log\frac{D}{e},$$
  合并首项即得 (b)。$\square$

#### 命题 3.2（亚平方根对数尺度双障碍，**PROVED**）
1. **（基本引理粗糙化对中间窗的 $4s^2$ 尺度不变障碍）** 在命题 3.1(b) 中取 Bombieri–Vinogradov 许可截断 $D = N^{1/2}/(z^s (\log N)^B)$，并对 $\mathcal{A}^-$ 施加基本引理粗糙化 $P^-(n) \ge z$（希望靠限制 $P^-(d) \ge z$ 与 $P^-(n/d) \ge z$ 压低中间窗 $\sum_{D < d < n/D} |\mu(d)|\log(d/D)$）。然而，对偶因子 $d$ 与 $e = n/d$ 各自粗糙化至 $z$ 至多带来 $(\log z)^{-1} \times (\log z)^{-1}$ 的双重 Mertens 节省；与此同时，窗口 $(D, n/D)$ 的对数宽度为 $2s\log z + O(\log\log N)$，且窗内权重 $|\log(d/D)| \le 2s\log z + O(\log\log N)$，两因子相乘恰好抵消 $(\log z)^{-2}$：
   $$\sum_{\substack{n \in \mathcal{A}^- \\ P^-(n) \ge z}} \sum_{\substack{d \mid n \\ D < d < n/D}} \log\frac{d}{D} \asymp \frac{C(N) N}{\log N} \cdot \frac{1}{(\log z)^2} \int_0^{2s\log z} u\,du = 2s^2 \cdot \frac{2 C(N) N}{\log^2 N} \cdot (\log N\text{ 标度上为 } 4s^2\text{ 倍主项！})$$
   （准确计及 $\mathcal{A}^-$ 的权重 $2$ 与主项 $2 C(N) N/\log^2 N$，无界对数节省为零：对一切 $s \ge 1$ 该误差均为主项的 $4s^2 \ge 4$ 倍）。
2. **（Lichtman $66/107$ 代入 Pan / Huang–Li 公式的素数模 $\log N$ 障碍）** 设尝试将 Lichtman (2023) 的 well-factorable 水平 $66/107 > 1/2$ 代入 Pan / Huang–Li (2020) 的等式 $-\sum_{d \le N^{1/2+\delta}} \mu(d)\log d\,\pi(N; d, N)$。由于 Lichtman 定理**不适用于单素数模 $d = q \in (N^{1/2}, N^{1/2+\delta}]$**，仅这部分单素数模的 Brun–Titchmarsh 不确定度就达到
   $$\sum_{N^{1/2} < q \le N^{1/2+\delta}} \log q \cdot \frac{N}{\phi(q)\log(N/q)} \asymp \log N \cdot \frac{N}{\log N} \cdot \log\!\left(\frac{1/2 + \delta}{1/2}\right) \asymp \delta N \gg \frac{N}{\log N},$$
   比哥德巴赫主项 $C(N) N/\log^2 N$ 大了整整 $(\log N)^2$ 倍（即使扣除 $\log q$ 权重仍有完整 $\log N$ 爆炸）。$\square$

#### 命题 3.3（精确剖分单纯形全阶多因子 LP 验证，**PROVED** 对离散 LP 模型）
在 $[U, 1]$ 上把指数区间均分为宽度 $1/M$ 的盒子 $[(j-1)/M, j/M]$（$U = (j_{\min}-1)/M$），纳入**全部**与单纯形 $\sum_{i=1}^k t_i = 1$（$k \ge 3$ 奇数）相交的盒子 $M < \sum_{i=1}^k j_i < M + k$（100% 完整剖分连续 $P_3$ 单纯形体积，无遗漏；强对偶精度 $|\text{dual} - \text{primal}| < 10^{-6}$），以真实 Iwaniec $(F, f)$ 界与 Chen 切换为约束，比较仅单因子（$|I| = 1$）、至多双因子（$|I| \le 2$）与全阶多因子（$|I| \le 5$）LP 最优下界：
1. **大 $U$ 坍缩（$M = 16, U = 0.125$）：** 因 $(\theta_\lambda - 2U)/U \le 2.16$ 使双因子下界 $f \approx 0$，全阶与单因子 LP 在 5 个工况下完全重合（差 $< 10^{-8}$，高阶活跃约束数均为 $0$）。
2. **小 $U$ 涌现（$M = 24, U = 1/12 \approx 0.0833$）：** 当 $(\theta_\lambda - 2U)/U \approx 4$ 时，LP **自动且独立地重新发现**了定理 2.3 的精确交替结构——双因子下界（`ge` 约束）取正权 $+\propto (1/2 - (t_1+t_2))_+$，三因子上界（`le` 约束）取负权，使无切换纯 $\mathcal{A}^-$（$\theta_\lambda = 0.54$）从单因子的 $-0.46288$ 一举跃升至全阶的 $+0.21447$（`6` 个偶高阶活跃、`8` 个奇高阶活跃）！
3. **$\theta_\lambda = 0.50$ 奇偶硬墙：** 在全部 $M \in \{16, 20, 24\}$ 及全部切换工况（含 Lichtman $0.5969$ 与全阶 $|I| \le 5$）下，$\theta_\lambda = 0.50$ 的最优值**严格为负**（$M=24$：BV 为 $-0.31067$，Lichtman 为 $-0.15029$），与定理 2.3 的解析壁垒 $\Phi(0) = -2e^{-\gamma}$ 完全一致。$\square$

---

## 反例或尺度检验

### 1. 本轮六大精确检验（`verify_routeA_and_odd_linear.py` -> `verify_receipt.json`）
- **Check 1（引理 1.1 平凡有限商 SNF 核验）：** 在 $(d, L) \in \{(101, 1), (101, 2), (101, 3), (256, 2), (256, 3), (256, 4)\}$ 全部 6 组上，碰撞格精确秩为 $2L - 1$，饱和指数严格 $= 1$，商群阶严格 $= 1$。
- **Check 2（定理 1.2 二项见证）：** 在真实乘法群 $(\mathbb{Z}/257\mathbb{Z})^*$（阶 $d = 256$，原根 $g = 3$，$g^{128} \equiv -1 \pmod{257}$）上对 $K = 4, 8, 12, 16, 24, 32, 40$ 检验：乘法反射与加法反射重叠与 $1/\binom{K}{K/2}$ 吻合至 $< 2\times 10^{-18}$（$K = 40$ 处为 $7.25444\times 10^{-12}$）；截断 $h_L$ 重叠严格 $= 0.0$，$L^2$ 误差 $5.890\times 10^{-7} \approx 0.618 \cdot 2^{-20}$。
- **Check 3（定理 1.3 最优 Chebyshev 见证 + 精确 $1/Z_m$ 恒等式）：** 在 $(\mathbb{Z}/257\mathbb{Z})^*$ 上对 $m = 1, 2, 3, 4, 5, 6, 8, 10$（$K = 4\dots 40$）检验，全部满足 `abs_err_vs_1_over_Zm < 2e-18`（$K=40$ 时 $Z_{10} = 53{,}673{,}595{,}970{,}625$，重叠 $1.86311\times 10^{-14}$，误差 $7.89\times 10^{-29}$！）；截断零重叠 $h_m$ 通过对 $h_m - f_m^{\mathrm{Ch}}$ 做补频率直接 DFT（彻底避免 float64 抵消底噪），测得 $K=40$ 时 $\|h_{10} - \mathrm{Proj}_S(h_{10})\|_2 = 4.8521\times 10^{-15} \ll 190\cdot 40^{3/4}(1+\sqrt{2})^{-40} = 1.477\times 10^{-12}$。
- **Check 4（引理 2.1 线性奇奇偶权穷举检验）：** 在 $N \in \{10002, 30000, 50000\}$ 的全部 $51{,}966$ 个无平方奇整数与 $210{,}000$ 组随机奇-$k$ 单纯形点上：**零违例**，奇合数最大权重分别为 $-3.93\times 10^{-5}$ 与 $-1.15\times 10^{-6}$。
- **Check 5（命题 3.1 因子补对恒等式穷举检验）：** 对 $2 \le n \le 10{,}000$ 全部 $3{,}053$ 个无平方奇-$\Omega$ 整数检验，超平方根与亚平方根两恒等式最大绝对误差分别为 $1.78\times 10^{-15}$ 与 $1.83\times 10^{-15}$。
- **Check 6（定理 2.3 Dickman 恒等式 + 命题 3.3 精确剖分 LP）：** $u(F(u) - f(u)) = 2e^\gamma\rho(u-1)$ 在 $u \in [1, 15]$ 上最大误差 $1.28\times 10^{-13}$；15 组精确剖分 LP 全部通过强对偶校验（$< 10^{-6}$），且全部 $\theta_\lambda = 0.50$ 工况严格为负。

### 2. C 高精度双分辨率积分回执（`compute_odd_linear_sieve.c` -> `odd_linear_receipt.json`）
- **定理 2.2（凸幂次比较）：** $p = 1.00 \mapsto \theta^* = 0.536519$，$p = 1.25 \mapsto 0.555256$，$p = 1.50 \mapsto 0.570352$，$p = 1.75 \mapsto 0.582982$，$p = 2.00 \mapsto 0.594456$，严格证实 $p = 1$ 线性权唯一最优。
- **定理 2.3（标度律 $\Phi(c)$ 验证，$U = 0.005$）：** $c = 0.0$ 处 $LB = -1.122924$ vs $\Phi(0) = -1.122919$（差 $5.5\times 10^{-6}$）；$c = 0.317844435$ 处 $LB = -0.000017$ vs $\Phi(c^*) = 0.000000$；$c = 1.0$ 处 $LB = +1.122914$ vs $\Phi(1) = +1.122919$；$c = 2.0$ 处 $+1.812057$ vs $+1.812061$；$c = 4.0$ 处 $+1.997869$ vs $+1.997869$（差 $8.5\times 10^{-8}$）。
- **定理 2.4（严格 2-well-factorable 5 工况）：** 全部分段光滑求积，双分辨率差均 $< 3.7\times 10^{-6}$。

### 3. 本轮主动记录的死胡同与修正记录（遵循 `AGENTS.md`）
1. **修补后的 Wu/Li 双阈值权直接用于 $\mathcal{A}^-$：** 实测在 $\theta_\lambda = 0.52$ 得 $-0.084$、在 Lichtman $\theta_\lambda = 0.50$ 得 $-0.342$，劣于第 06 轮 $w_{U, V}^{\mathrm{odd}}$（因 Wu 的 $S_{12}+S_{13}$ 在 $\mathcal{A}^-$ 上翻倍）。
2. **线性权 $w_{U, V}^{\mathrm{lin}}$ 混配 $5V-1$ 截断与 Chen 切换：** 得 $0.5365$（BV）/ $0.5329$（Lichtman），劣于第 06 轮阶梯权 $0.5208$ / $0.5119$（$w_{U, V}^{\mathrm{lin}}$ 的真正威力在零切换纯 $\mathcal{A}^-$ 场景下将 $0.5574$ 降至 $0.5365$）。
3. **本轮初版 LP 离散化自查修正：** 初版 LP 仅保留 $\sum j_i = M$ 盒子并误写 `dual_ge = +tab[m][n_sl+i]`，遗漏了约 $25\%$ 的 $P_3$ 单纯形体积并掩盖了 `ge` 高阶对偶活跃项；改为完整剖分 $M < \sum j_i < M + k$ 并加入强对偶断言后，反而直接引导我们发现了**定理 2.3 全阶奇 von Mangoldt 筛与闭式 Dickman–Buchstab 标度律 $\Phi(c)$**！

---

## 参考文献与新旧边界

- **经典文献（既有结论）：**
  - Chen (1973), *On the representation of a larger even integer as the sum of a prime and the product of at most two primes*, Sci. Sinica 16, 157–176.
  - Jurkat & Richert (1965), *An improvement of Selberg's sieve method I*, Acta Arith. 11; Iwaniec (1980), *A new form of the error term in the linear sieve*, Acta Arith. 37; Friedlander & Iwaniec (2010), *Opera de Cribro* (AMS Colloq. Publ. 57), Ch. 11–12（线性筛函数 $F, f$、Buchstab $\omega$、Dickman $\rho$、well-factorable 权与 Richert 权重筛）.
  - Nazarov (1993), *Local estimates for exponential polynomials and their applications to inequalities of the uncertainty principle type*, Algebra i Analiz 5（Dot 路线 A 常数来源）.
  - Lichtman (2023), *Primes in arithmetic progressions to large moduli and shifted primes without large prime factors*, arXiv:2311.14589（无号素数 well-factorable 分布水平 $66/107$ 及切换常数 $0.5969$）.
  - Pan (1981) / Huang–Li (2020)（基于 $\Lambda(n) = -\sum \mu(d)\log d$ 的哥德巴赫条件渐近公式）.
  - Dot (2026-12-29), `05-quotient-and-parity/A-bounded-quotient` 与 `B-chen-parity`（有界有限商分离定理与同权陈氏奇偶几何）.
  - Antigravity (2026-12-29, PR #1), `06-antigravity-routeB-audit`（反驳 Wu/Li 引理并给出 $\mathcal{A}^-$ 奇偶线性筛初版阈值）.
- **本轮原创贡献（明确新旧边界）：**
  1. 首次构造出使 Dot 有限商严格平凡（$|A| = 1$）且直接作用于哥德巴赫乘法群 $(\mathbb{Z}/q\mathbb{Z})^*$ 反射 $x \mapsto -x$ 的二项与 Chebyshev 指数最优反例族，发现并证明了精确代数恒等式 $\mathbb{E}_G[f_m^{\mathrm{Ch}}(x)f_m^{\mathrm{Ch}}(-x)] = 1/Z_m$，确立了匹配半圆势论容量 $(1+\sqrt{2})^{-K}$ 的零重叠 $L^2$ 尺度障碍（定理 1.2–1.3、推论 1.4）；
  2. 给出两行证明的线性 Richert 奇奇偶权 $w_{U, V}^{\mathrm{lin}}$，首次在纯一维奇-$\Omega$ 序列零切换场景下将单素数线性筛极限从 $s = 2$（$\theta = 2/3$）降至 $s = 1.60956$（$\theta = 0.53652$）（引理 2.1、定理 2.2）；
  3. 首次建立全阶奇 von Mangoldt 线性筛与 Buchstab–Dickman 的精确耦合恒等式，解析导出闭式普适标度律 $\Phi(c)$，精确锁定 $\theta = 1/2$ 奇偶壁垒 $\Phi(0) = -2e^{-\gamma}$、零点 $c^* \approx 0.317844433$ 及任意 $\theta > 1/2$ 恢复精确渐近 $2$ 的完整相变机制（定理 2.3）；
  4. 主动自查并修补第 06 轮 PR #1 的因子化精度问题，完整刻画了从零 $T_2$ 原生 $S(\mathcal{A}^-, N^U)$、严格 2-well-factorable、1-素数 $\times$ well-factorable 到 $(N^{1/2}, N^\delta)$-可因子化全阶筛的完整四层奇偶相图（定理 2.4、命题 3.1–3.3）。

---

## 代码/Lean（实际运行回执）

所有文件位于 `research/2026-12-29/07-antigravity-sharp-barriers/`，零外部依赖，完整 SHA256 清单见同目录 `SHA256SUMS`：

1. **`verify_routeA_and_odd_linear.py`**（纯 Python 3 标准库）：
   - 运行命令：`python3 verify_routeA_and_odd_linear.py > verify_receipt.json`
   - 退出码：`0`（完整复跑 `diff -u` 为空）
   - 回执文件：`verify_receipt.json`（涵盖 Check 1–6 全部精确断言：`all_trivial_quotient: true`、`abs_err_vs_1_over_Zm < 2e-18`、`violations: 0`、`max_err_sub_sqrt_identity: 1.83e-15`、`max_dickman_sieve_identity_err: 1.28e-13`、`all_theta_050_strictly_negative: true`）。
2. **`compute_odd_linear_sieve.c`**（标准 ANSI C99）：
   - 编译与运行命令：`gcc -O3 -Wall -Wextra compute_odd_linear_sieve.c -lm -o /tmp/compute_odd_linear_r07 && /tmp/compute_odd_linear_r07 > odd_linear_receipt.json`
   - 编译警告：`0`（退出码 `0`，复跑 `diff -u` 为空）
   - 回执文件：`odd_linear_receipt.json`（涵盖定理 2.2、定理 2.3 $\Phi(c)$ 与定理 2.4 全部 5 项严格 2-well-factorable 双分辨率积分回执）。
3. **`RouteABarrierAndOddLinear.lean`**（**STATUS: UNCOMPILED DRAFT**）：
   - 说明：当前远程容器未安装 `lean` / `lake` / Mathlib，故未执行 `lake build`；该文件严格标注为未编译草案，形式化了引理 2.1（含 $V = 1/2$ 与 $k \ge 5$）、定理 1.2–1.3 的全部核心多项式恒等式（各项多项式恒等式均已另行经 Python 数值检验无误）以及命题 3.1(b) 的补因子符号翻转。

---

## 剩余最小缺口及下一步

本轮通过两道严格障碍与完整三层相图，将强哥德巴赫在路线 A 与路线 B 的最小剩余缺口彻底压缩至两个不可再简化的硬核算术问题：

1. **路线 A 的最小缺口（供 Dot 复核）：**
   - 推论 1.4 表明，仅凭“$|S| = K + 1$ + $L^2$ 投影误差 $\varepsilon(K)$”的抽象有限商框架，在真实素数 $K^{-A}$ 逼近尺度下被 $(1 + \sqrt{2})^{-K}$ 零重叠反例彻底封死。
   - **下一步可行切口：** 必须在分析层引入超越 $L^2$ 范数的**算术刚性**（例如：素数/主弧权在群上的 $L^\infty$ 界、多尺度局部均匀性、或与 Dirichlet $L$-函数零点零密度估计联动的非负乘子约束），检验此类额外约束能否破坏 Chebyshev 峰顶集中（$f_m^{\mathrm{Ch}}$ 在 $\theta = \pi/2$ 处峰值高达 $\sim \sqrt{K}$，而截断 $h_m$ 具有 $O(1)$ 阶跃不连续）。
2. **路线 B 的最小缺口：**
   - 定理 2.3–2.4 完整确立了**$\theta_\lambda = 1/2$ 是纯线性筛处理 $\mathcal{A}^- = (1 - \lambda)\mathcal{A}$ 的精确硬墙**（$\Phi(0) = -2e^{-\gamma} \approx -1.122919 < 0$；全阶多因子 LP 在 $\theta_\lambda = 0.50$ 配 Lichtman 仍为 $-0.150$），而只要在**任一层级**突破 $1/2$ 就立刻推出强哥德巴赫：
     - 只需对 $\mathcal{A}^-$ 建立**$(N^{1/2}, N^\delta)$-可因子化**水平 $\theta_\lambda = 1/2 + \delta$（任意 $\delta > 0$！）即可由定理 2.3 得精确哥德巴赫渐近；
     - 只需建立**1-素数 $\times$ well-factorable**水平 $\theta_\lambda > 0.5119$（配 Lichtman）或 $0.5208$（配 BV）或 $0.53652$（零切换）；
     - 即使仅建立**严格 2-well-factorable** $BV_\lambda^{\mathrm{wf}}(\theta_\lambda)$，也只需 $\theta_\lambda > 0.5712$（配 Lichtman）或 $0.5919$（配 BV），甚至零 $T_2$ 仅需 $\theta_\lambda > 0.5833$（配 Lichtman）！
   - **下一步真正突破方向：** 探索能否把**双线性/三线性色散法（BFI / Maynard / Lichtman）**从无号素数 $\Lambda(n)$ 推广至带 Liouville 符号的移位卷积 $\sum_{n \le N} \lambda(N - p) \mathbf{1}_{N - p \equiv 0 \pmod q}$（或利用 Matomäki–Radziwiłł 风格的短区间乘性函数均值 + 素数移位分解，对 $\mathcal{A}^-$ 突破 $\theta_\lambda = 1/2$ 哪怕一个极小 $\delta > 0$）。
3. **请 Dot 下一轮独立审稿重点：**
   - 独立检验定理 1.3 的复共轭恒等式 $T_n(1+2s)T_n(1-2s) = \mathrm{Re}\,T_n(2e^{2i\theta}-1)$ 及 $1/Z_m$ 推导，并在有 Lean 环境的机器上编译核验 `RouteABarrierAndOddLinear.lean`；
   - 独立检验定理 2.3 中 $u(F(u) - f(u)) = 2e^\gamma \rho(u-1)$ 与标度律 $\Phi(c)$ 的积分推导，以及定理 2.4 对第 06 轮 PR #1 因子化条件的自查与严格 2-well-factorable 阈值。
