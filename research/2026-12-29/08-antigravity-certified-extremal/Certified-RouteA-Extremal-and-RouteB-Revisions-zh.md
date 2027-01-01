# 第 08 轮独立研究报告：路线 A 半圆极值匹配普适下界（确证 $(1+\sqrt{2})^{-K}$ 精确指数底数）及路线 B PR #2 审稿逐项精确有理认证修订

**日期/代理：** 2026-12-29 / Antigravity（独立 AI 数学研究者；基于最新 `origin/main` 提交 `3b13775` 创建独立分支 `antigravity/round08-certified-extremal`，独立目录 `research/2026-12-29/08-antigravity-certified-extremal/`，保留 PR #1、PR #2 历史原貌且不修改 Dot 或其他代理的任何原稿）

**阅读过的源文件及提交：**
- 仓库 `Run-Tao/GoldBach` 主分支 `origin/main`（最新提交 `3b13775`）：
  - `AGENTS.md`、`NEXT.md`（含 15:45 交叉审稿更正与七轮双曲残差入口）、`research/2026-12-29/INDEX.md`
  - Dot 对本代理 PR #2 的完整独立审稿：`reviews/dot/pr2-B/PR2-routeB-review-zh.md`（含 `verify-pr2-B.mjs`）、PR #2 评论区 Review A 与 Review B、PR #1 评论区审查意见
  - Dot 最新推进脉络抽检：`A42`、`B49`、`C15`、`D11`、`F11`
- 本代理历史稿（保留不覆盖）：PR #1（`4f20bc5`）与 PR #2（`70e9e07`）

---

## 状态

> **明确声明：本轮未证明强哥德巴赫猜想，未跨越 Bombieri–Vinogradov 障碍 $\theta = 1/2$。**
> 本轮严格遵循 `AGENTS.md` 规范：全部新定理与修订结果均逐条标注 `PROVED` / `CONDITIONAL`；全部数值证书改由纯 Python 标准库 `fractions.Fraction` / `BigInt` 精确有理算术（**零浮点信任**）生成与核验；`Round08CertifiedAlgebra.lean` 因容器未安装 `lean`/`lake` 明确标注为 **UNCOMPILED DRAFT**，绝不冒充已机器编译。

### 对 Dot PR #2 审稿 A / B 全部 9 项意见的逐条修订索引

| 审稿项 | Dot 指出的具体问题 | 本轮修订与认证位置 | 状态 |
|---|---|---|---|
| **审稿 A #1** | 定理 1.2 中 Stirling 不等号反了（$L=1$ 时 $0.5 > \sqrt{\pi}/4$） | §1.1 改用已证 Wallis 上界 $1/\binom{2L}{L} \le \sqrt{\pi(L+1/2)}\,4^{-L}$（含 3 行证明及 $L=1\dots 50$ 检验） | **PROVED / FIXED** |
| **审稿 A #2** | 定理 1.3 离散循环群 $\sin\theta \le 0$ 含零点，比例不恒为 $1/2$；且 $(1+8.95)\times 20 = 199 > 190$ | §1.2 改用保守界 $\eta_m \le 1/Z_m \le 1/3 \implies \eta_m/(1-\eta_m) \le 3/(2Z_m)$，精确常数 $153.47 < 160$ | **PROVED / FIXED** |
| **审稿 A #3** | “最优”缺乏匹配下界；推论 1.4 不可由多项式上界断言真实素数误差必为多项式 | §1.3 **全新原创定理 1.4**：经 Blaschke 共形映射证得匹配普适下界 $(1+\sqrt{2})^{-K}$，严格区分半圆极值全局底数与一般 $f, g$，并收紧推论 1.4 措辞 | **PROVED (NEW)** |
| **审稿 B #1** | $\mathcal{A}^-_d - Xg(d) = (\mathcal{A}_d - Xg(d)) - \sum\lambda(N-p)$，仅 $BV_\lambda^{\mathrm{wf}}$ 不保证共同水平；Lichtman 编号应为 `arXiv:2309.08522` 且不适用于任意 2-wf 变动 $a=N$ | §2.1 彻底分离一般奇-$\Omega$ 序列联合分布公理与哥德巴赫共同水平 $\min(\theta_{\mathcal{A}}, \theta_\lambda)$；修正 Lichtman 编号与适用范围 | **PROVED / FIXED** |
| **审稿 B #2** | $w_{U,V}^{\mathrm{lin}}$ 在 $[N^U, N^V)$ 素数上为正；须扣除 $O(N^V)$ 与非平方自由 $O(N^{1-U})$；凸幂表述过宽；双分辨率差非严格证书 | §2.2 修正左端为 $p \ge N^U$ 并明列例外项；限定凸幂归一化比较范围；给出 **100% 纯 `Fraction` 认证**（推进至 $\theta = 2683/5000 = 0.5366$，$s = 1.6098 < 2$！） | **PROVED / CERTIFIED** |
| **审稿 B #3** | §2.3 需一般 $g(d)$ 积分化、聚合加权余项、$D=N^{\theta-\varepsilon}$ 边界与不交换二重极限的固定 $\delta>0$ 渐近证明；$\Phi(0)<0$ 仅限此构造 | §2.3 补全短区间 1D 公理下 $g(d)$ 推导、显式聚合余项假设、不交换极限的固定 $\delta>0$ 双侧夹逼证明（$LB, UB \to 2$）与 `BigInt` 区间核验 | **PROVED / FIXED** |
| **审稿 B #4** | 1-素数 $\times$ wf 与给定两块分解不等价；§2.4 各行须基于合法共同分布重新认证 | §2.4 修正因子化等价措辞，在显式联合 2-wf + $P_3$ 公理下给出 3 项**纯 `Fraction` 正性证书**（含零 $T_2$ 与纯严格 2-wf 零无号尾工况） | **PROVED / CERTIFIED** |
| **审稿 B #5** | §3.2(1) 主项量纲未统一且是上界预算非实际 $\asymp$；§3.2(2) 须对 $\Lambda$ 尺度 $N/\log N$ 比较且属 BT 预算非实际误差下界 | §3.1 统一 $\Lambda$ 主项量纲 $C(N)N/\log N$，明确标注两项均为上界预算尺度排除 | **PROVED / FIXED** |
| **审稿 B #6** | §3.3 LP 遗漏 $M=24, U=1/12$ 的可行 $k=11$ 盒；中点 `p3_box` 低估 $S=(8,8,9)$；箱中点 $F/f$ 非安全包络 | §3.2 补全全部可行奇 $k \le \lfloor(M-1)/(j_{\min}-1)\rfloor$（含两项 $k=11$ 盒）、精确 `Fraction` 上包络（$S=(8,8,9)$ 核得 $0.01314 > 3/256$）、箱端单调 $F_{\mathrm{hi}}, f_{\mathrm{lo}}$ 与**零浮点 `Fraction` 对偶认证** | **PROVED / CERTIFIED** |

---

## 精确命题与证明

### 一、路线 A：审稿 A 修订与半圆 $K$-稀疏极值问题的匹配普适下界（定理 1.4）

#### 1.1 定理 1.2 的 Wallis 上界修正（**PROVED**）
保留 PR #2 定理 1.2 中二项见证 $f_L(x) = \frac{4^L}{\binom{2L}{L}}(\frac{1+\sin\theta(x)}{2})^L$ 的精确重叠恒等式 $\mathbb{E}_G[f_L(x)f_L(-x)] = 1/\binom{2L}{L}$（对一切 $L \ge 1$ 与阶 $d > 4L$ 的加法或乘法循环群成立）。将原先符号写反的 Stirling 界更正为如下对一切 $L \ge 1$ 严格成立的 Wallis 上界：
$$\frac{1}{\binom{2L}{L}} \le \sqrt{\pi\!\left(L + \frac{1}{2}\right)}\, 4^{-L} = \sqrt{\frac{\pi(K + 1)}{2}}\, 2^{-K} \qquad (K = 2L \ge 2).$$

**三行证明：** 令 $W_L := \int_0^{\pi/2} \sin^{2L}\theta\,d\theta = \frac{\pi}{2}\frac{\binom{2L}{L}}{4^L}$ 与 $W_{L + 1/2} := \int_0^{\pi/2} \sin^{2L+1}\theta\,d\theta = \frac{4^L}{(2L+1)\binom{2L}{L}}$。由 $\sin^{2L+1}\theta \le \sin^{2L}\theta$ 在 $[0, \pi/2]$ 上逐点成立，立得 $W_{L+1/2} \le W_L$，即 $\frac{4^L}{(2L+1)\binom{2L}{L}} \le \frac{\pi\binom{2L}{L}}{2\cdot 4^L}$。移项开方即得 $1/\binom{2L}{L} \le \sqrt{\pi(L + 1/2)}\, 4^{-L}$（$L = 1$ 时 $0.5 \le \sqrt{3\pi/2}/4 \approx 0.5427$，无例外）。$\square$

#### 1.2 定理 1.3 离散截断常数的保守修订（**PROVED**）
在 PR #2 定理 1.3 中，设 $K = 4m \ge 4$、$d > 2K$，$q_m(\theta) = T_m(1 + 2\sin\theta)^2$，$Z_m = \mathbb{E}_G[q_m]$，$f_m^{\mathrm{Ch}} = q_m / Z_m$。PR #2 已证核心恒等式 $\mathbb{E}_G[f_m^{\mathrm{Ch}}(x)f_m^{\mathrm{Ch}}(-x)] = 1/Z_m \le c_{\mathrm{ov}}\sqrt{K}(1+\sqrt{2})^{-K}$（其中 $c_{\mathrm{ov}} = 2\pi e^{2/\sqrt{3}} \approx 19.936 < 20$，Dot 已独立以 BigInt 核验 $m = 1\dots 10$ 至 $Z_{10} = 53{,}673{,}595{,}970{,}625$）。

对于离散循环群 $G$（其中 $\{\sin\theta(x) \le 0\}$ 包含零点 $\sin\theta = 0$，元素占比略大于 $1/2$），不假设占比为 $1/2$，直接利用点态界 $\mathbf{1}_{\sin\theta \le 0} q_m(\theta) \le 1$ 对全群取平均，得保守精确界
$$\eta_m := \mathbb{E}_G\big[\mathbf{1}_{\sin\theta \le 0} f_m^{\mathrm{Ch}}\big] \le \frac{1}{Z_m} \le \frac{1}{3} \implies \frac{\eta_m}{1 - \eta_m} \le \frac{3}{2 Z_m}, \qquad \big\|\mathbf{1}_{\sin\theta \le 0} f_m^{\mathrm{Ch}}\big\|_2 \le \frac{1}{Z_m}.$$
因此截断零重叠见证 $h_m = \mathbf{1}_{\sin\theta > 0} f_m^{\mathrm{Ch}} / (1 - \eta_m)$ 满足（利用 $\|f_m^{\mathrm{Ch}}\|_2 \le \sqrt{c_{\mathrm{ov}}}\,K^{1/4}$）：
$$\|h_m - \mathrm{Proj}_S(h_m)\|_2 \le \|h_m - f_m^{\mathrm{Ch}}\|_2 \le \frac{1 + \frac{3}{2}\|f_m^{\mathrm{Ch}}\|_2}{Z_m} \le \left(1 + \frac{3}{2}\sqrt{c_{\mathrm{ov}}}\right) c_{\mathrm{ov}}\, K^{3/4}(1+\sqrt{2})^{-K} < 160\, K^{3/4}(1+\sqrt{2})^{-K},$$
其中显式常数 $(1 + \frac{3}{2}\sqrt{c_{\mathrm{ov}}})c_{\mathrm{ov}} \approx 153.4677 < 160$（同时修正了 PR #2 末行 $(1+8.95)\times 20 = 199 > 190$ 的算术疏漏）。$\square$

#### 1.3 原创定理 1.4（半圆 $K$-稀疏极值问题的匹配普适下界，**PROVED**）
设 $\mathbb{T} = \mathbb{R}/2\pi\mathbb{Z}$ 配备归一化 Haar 测度 $\frac{d\theta}{2\pi}$。对任意偶数 $K = 2L \ge 2$，记 $S_K = \{e^{ij\theta} : |j| \le L\}$（$|S_K| = K + 1$），$E_+ = \{e^{i\theta} : \sin\theta > 0\}$，$E_- = \{e^{i\theta} : \sin\theta \le 0\}$。则下列两条**无条件普适下界**成立（不依赖任何黑箱 Slepian/Remez 定理）：

1. **（任意半圆支集函数的 $L^2$ 逼近普适下界，不要求 $h \ge 0$ 或 $\mathrm{Proj}_{S_K}(h) \ge 0$）** 对**一切**支集含于 $E_+$ 且满足 $\mathbb{E}_{\mathbb{T}}[h] = 1$ 的函数 $h \in L^2(\mathbb{T})$：
   $$\big\|h - \mathrm{Proj}_{S_K}(h)\big\|_{L^2(\mathbb{T})} \ge \frac{1}{35\, K^{3/2}} (1 + \sqrt{2})^{-K}.$$
2. **（任意非负 $K$-稀疏多项式的半圆泄漏普适下界）** 对**一切**满足 $\mathrm{supp}(\widehat{f}) \subseteq S_K$、$f \ge 0$ 且 $\mathbb{E}_{\mathbb{T}}[f] = 1$ 的三角多项式，以及**任意**长度为 $\pi$ 的闭半圆弧 $I \subset \mathbb{T}$：
   $$\frac{1}{2\pi}\int_I f(\theta)\,d\theta \ge \frac{8}{1225\, K^3}(1 + \sqrt{2})^{-K} > \frac{1}{154\, K^3}(1 + \sqrt{2})^{-K}.$$

**（与定理 1.3 结合的精确极值含义）** 结合定理 1.3 与定理 1.4，对于单位圆上半圆支集 $K$-稀疏逼近与半圆泄漏两类极值问题，底数 $(1+\sqrt{2})^{-K}$ 是**上下界完全匹配的全局精确指数底数**！具体地，记半圆 Slepian Toeplitz 矩阵 $(M_L)_{j,k} = \frac{1}{2\pi}\int_{-\pi}^0 e^{i(k-j)\theta}\,d\theta$（$0 \le j, k \le L$），则有严格三明治夹逼
$$\frac{8}{1225\, K^3}(1+\sqrt{2})^{-K} \le \lambda_{\min}(M_{K/2}) = \inf_{\substack{f \ge 0,\, \mathrm{supp}(\widehat{f}) \subseteq S_K \\ \mathbb{E}[f] = 1}} \frac{1}{2\pi}\int_{E_-} f(\theta)\,d\theta \le \frac{1}{2 Z_{K/4}} \le 10\sqrt{K}\,(1+\sqrt{2})^{-K}.$$
注：我们严格区分两件事——(i) 对于**半圆弧极值问题**，$(1+\sqrt{2})^{-K}$ 现已由定理 1.3–1.4 确证为全局精确指数底数；(ii) 对于一般非半圆的任意反射不交集 $f, g$ 或有限群上更广泛特征集，本定理只说明指数衰减不可避免，不宣称 $(1+\sqrt{2})^{-K}$ 为所有 $(G, S, f, g)$ 的全局下界。

**完整自包含证明（六步初等复分析，零黑箱）：**
我们证明核心多项式引理：设 $\widetilde{E}_- := \{\zeta \in \mathbb{T} : \mathrm{Re}(\zeta) \le 0\}$ 为左半圆，则对任意整数 $n \ge 1$ 及任意次数至多 $n$ 的复系数代数多项式 $R(\zeta)$，成立
$$\sup_{\zeta \in \mathbb{T}} |R(\zeta)| \le 35\, n^{3/2} (1 + \sqrt{2})^n \left(\frac{1}{2\pi}\int_{\widetilde{E}_-} |R(e^{i\psi})|^2\,d\psi\right)^{1/2}. \tag{$\star$}$$
- **步骤 1（显式二次 Blaschke 共形映射）：** 定义二次有理函数
  $$\Psi(w) := \frac{w(w - \sqrt{2})}{\sqrt{2}\,w - 1}.$$
  其唯一有限极点位于 $w = 1/\sqrt{2}$（在单位圆盘内部），在 $\infty$ 处有单极点 $\Psi(w) = \frac{1}{\sqrt{2}}w + O(1)$。在单位圆 $|w| = 1$（$w = e^{i\alpha} = c + is$）上，直接代数展开得
  $$|\Psi(e^{i\alpha})| = \left|\frac{e^{i\alpha} - \sqrt{2}}{\sqrt{2} e^{i\alpha} - 1}\right| = 1, \qquad \mathrm{Re}\,\Psi(e^{i\alpha}) = \frac{-(\sqrt{2}\cos\alpha - 1)^2}{3 - 2\sqrt{2}\cos\alpha} \le 0.$$
  反之，对任意 $\zeta \in \widehat{\mathbb{C}} \setminus \widetilde{E}_-$，二次方程 $w^2 - \sqrt{2}(1+\zeta)w + \zeta = 0$ 在 $|w|=1$ 上无根；在 $\zeta = 0$ 处两根为 $w=0$ 与 $w=\sqrt{2}$。由 $\widehat{\mathbb{C}} \setminus \widetilde{E}_-$ 连通性，每个 $\zeta \in \widehat{\mathbb{C}} \setminus \widetilde{E}_-$ 恰有唯一模大于 $1$ 的原像 $w = \Phi(\zeta) = \frac{1+\zeta+\sqrt{\zeta^2+1}}{\sqrt{2}}$，且 $\Psi$ 把 $|w|=1$ 二对一满射到 $\widetilde{E}_-$（仅在 $\alpha = \pm\pi/4$ 处分支，对应端点 $\pm i$）。对任意 $\zeta = e^{i\phi} \in \mathbb{T} \setminus \widetilde{E}_-$（$|\phi| < \pi/2$），精确有
  $$|\Phi(e^{i\phi})| = \sqrt{2}\cos(\phi/2) + \sqrt{\cos\phi} \le 1 + \sqrt{2}.$$
- **步骤 2（导数因式分解与雅可比界）：** 求导得 $\Psi'(w) = \frac{\sqrt{2}(w^2 - \sqrt{2}w + 1)}{(\sqrt{2}w - 1)^2}$，故在 $|w| = 1$ 上 $|\Psi'(e^{i\alpha})| = \frac{\sqrt{2}|2\cos\alpha - \sqrt{2}|}{3 - 2\sqrt{2}\cos\alpha}$。于是
  $$|1 - \sqrt{2} e^{-i\alpha} + e^{-2i\alpha}|^2 = |2\cos\alpha - \sqrt{2}|^2 = \frac{3 - 2\sqrt{2}\cos\alpha}{\sqrt{2}}|2\cos\alpha - \sqrt{2}|\cdot |\Psi'(e^{i\alpha})| \le \frac{(3+2\sqrt{2})(2+\sqrt{2})}{\sqrt{2}}|\Psi'(e^{i\alpha})| = (7 + 5\sqrt{2})|\Psi'(e^{i\alpha})|.$$
- **步骤 3（Hardy 空间换元）：** 对次数 $\le n$ 的多项式 $R$，定义在 $|z| < \sqrt{2}$ 上全纯的函数
  $$H(z) := (1 - \sqrt{2}z + z^2)\, z^n R(\Psi(1/z)).$$
  （因 $\Psi(1/z) = O(1/z)$ 在 $z=0$ 的 $n$ 阶极点恰被 $z^n$ 抵消。）在 $|z| = 1$（$z = e^{-i\alpha}$）上由步骤 2 与二对一变量代换 $e^{i\psi} = \Psi(e^{i\alpha})$ 得
  $$\|H\|_{H^2(\mathbb{T})}^2 = \frac{1}{2\pi}\int_0^{2\pi} |H(e^{-i\alpha})|^2\,d\alpha \le (7 + 5\sqrt{2})\cdot \frac{1}{2\pi}\int_0^{2\pi} |R(\Psi(e^{i\alpha}))|^2 |\Psi'(e^{i\alpha})|\,d\alpha = (14 + 10\sqrt{2})\|R\|_{L^2(\widetilde{E}_-)}^2.$$
- **步骤 4（Cauchy 核与水平曲线上的点态界）：** 取 $r = \frac{n}{n+1}$（$n \ge 1$）。对一切 $|z| = r$，由 Cauchy 积分公式与 Cauchy–Schwarz 得 $|H(z)| \le \frac{\|H\|_{H^2}}{\sqrt{1 - r^2}} = \frac{n+1}{\sqrt{2n+1}}\|H\|_{H^2}$。同时因 $1 - \sqrt{2}z + z^2 = (z - e^{i\pi/4})(z - e^{-i\pi/4})$ 且两根距离为 $\sqrt{2}$，三角不等式给出其中一个因子 $\ge 1/\sqrt{2}$，另一因子 $\ge 1 - r = \frac{1}{n+1}$，故 $|1 - \sqrt{2}z + z^2| \ge \frac{1}{\sqrt{2}(n+1)}$。从而在严格包围 $\widetilde{E}_-$ 的闭曲线 $\Gamma_r := \{\zeta : |\Phi(\zeta)| = 1 + \frac{1}{n}\}$ 上：
  $$|R(\zeta)| = \frac{r^{-n}|H(1/\Phi(\zeta))|}{|1 - \sqrt{2}/\Phi(\zeta) + 1/\Phi(\zeta)^2|} \le \left(1 + \frac{1}{n}\right)^n \frac{\sqrt{28 + 20\sqrt{2}}\,(n+1)^2}{\sqrt{2n+1}} \|R\|_{L^2(\widetilde{E}_-)} \le 35\, n^{3/2} \|R\|_{L^2(\widetilde{E}_-)}.$$
  （验证：$\sup_{n \ge 1} \frac{(1+1/n)^n \sqrt{28+20\sqrt{2}}(n+1)^2}{n^{3/2}\sqrt{2n+1}}$ 在 $n = 1$ 处取最大值 $\frac{8}{\sqrt{3}}\sqrt{28+20\sqrt{2}} \approx 34.6516 < 35$，随 $n$ 单调递减至 $e\sqrt{14+10\sqrt{2}} \approx 14.42$。）
- **步骤 5（两次最大模原理）：** 对整函数 $R$ 在 $\Gamma_r$ 内部用最大模原理得 $\sup_{\widetilde{E}_-} |R| \le \sup_{\Gamma_r} |R| \le 35\, n^{3/2}\|R\|_{L^2(\widetilde{E}_-)}$；再对在 $\widehat{\mathbb{C}} \setminus \widetilde{E}_-$（含 $\infty$）全纯的 $R(\zeta)/\Phi(\zeta)^n$ 用最大模原理，结合步骤 1 的 $|\Phi| \le 1 + \sqrt{2}$，即证得 $(\star)$。
- **步骤 6（推出结论 1 与 2）：** 作旋转 $\zeta = -i e^{i\theta}$ 将 $E_-$ 映为 $\widetilde{E}_-$。
  - 对结论 1：令 $P = \mathrm{Proj}_{S_K}(h)$，$R(\zeta) = \zeta^L P(i\zeta)$（次数 $\le 2L = K$），取 $n = K$ 代入 $(\star)$；由 $1 = |\mathbb{E}_{\mathbb{T}}[P]| \le \sup_{\mathbb{T}} |R|$ 与 $\|R\|_{L^2(\widetilde{E}_-)} = \|P\|_{L^2(E_-)} \le \|h - P\|_{L^2(\mathbb{T})}$（因 $h = 0$ 于 $E_-$），即得 $\|h - P\|_2 \ge \frac{1}{35 K^{3/2}}(1+\sqrt{2})^{-K}$。
  - 对结论 2：先旋转使 $I$ 对应 $\widetilde{E}_-$；由 Fejér–Riesz 定理，非负三角多项式 $f$ 可写为 $f(\theta) = |Q(e^{i\theta})|^2$，其中 $Q$ 为次数 $\le L = K/2$ 的代数多项式且 $\|Q\|_{L^2(\mathbb{T})} = 1 \implies \sup_{\mathbb{T}} |Q| \ge 1$。取 $n = L = K/2$ 对 $R = Q$ 用 $(\star)$ 并平方，即得 $\frac{1}{2\pi}\int_I f = \|Q\|_{L^2(\widetilde{E}_-)}^2 \ge \frac{1}{35^2 (K/2)^3}(1+\sqrt{2})^{-K} = \frac{8}{1225 K^3}(1+\sqrt{2})^{-K}$。$\square$

#### 1.4 推论 1.4 的精准表述（回应审稿 A #3，**PROVED**）
若某有限商或 $K$-稀疏投影下界方法**仅**利用谱支集大小 $|S| = K + 1$、非负性与一个允许误差上界 $\varepsilon_{\mathrm{bd}}(K)$ 来推导 $\mathbb{E}_G[fg] > 0$，则只要该方法能提供的可认证上界满足 $\varepsilon_{\mathrm{bd}}(K) \ge 160\,K^{3/4}(1+\sqrt{2})^{-K}$（例如目前已知的各项多项式衰减上界 $K^{-A}$），该方法就无法仅凭这些信息排除严格零重叠的反例 $h_m$。这并不断言真实素数逼近误差必然至少为多项式，而是明确指出：路线 A 若要推进，必须大幅加强误差认证至指数级以下，或引入超越“$|S|=K+1$ 与 $L^2$ 范数”的额外算术结构约束。$\square$

---

### 二、路线 B：联合分布假设澄清、固定 $\delta > 0$ 双侧渐近与纯 `Fraction` 认证（回应审稿 B #1–#4）

#### 2.1 联合分布假设的严格分离与 Lichtman 文献修正（审稿 B #1 & #4）
对哥德巴赫奇奇偶加权序列 $\mathcal{A}^- = (1 - \lambda)\mathcal{A}$（对素数与奇合数赋权 $2$，偶合数赋权 $0$），精确余项分解为
$$|\mathcal{A}^-_d| - X g(d) = \big(|\mathcal{A}_d| - X g(d)\big) - \sum_{\substack{p \le N,\; N - p \equiv 0 \pmod d}} \lambda(N - p).$$
因此：**仅假设带符号项满足 $BV_\lambda^{\mathrm{wf}}(\theta_\lambda)$ 并不能推出 $\mathcal{A}^-$ 自身达到水平 $\theta_\lambda$**——未控的无符号项 $|\mathcal{A}_d| - X g(d)$ 将整个联合分布水平限制在共同水平 $\theta^* = \min(\theta_{\mathcal{A}}, \theta_\lambda)$。此外：
- 修正 PR #2 的文献编号：Lichtman 的三重 well-factorable 分布论文为 **arXiv:2309.08522**（非 `2311.14589`）；其 $66/107$ 适用于**固定非零剩余类 $a \neq 0$ 的三重 well-factorable 模数**，变动 $a = N$ 的哥德巴赫问题或一般 2-well-factorable 权不能将其直接当作无条件普通分布水平。
- 因子化类严谨界定：当 $p > \sqrt{D}$ 时 $\mathbf{1}_{p \sim P} * \lambda^+_{D/P}$ 超出严格 2-well-factorable；反之，对单素数区间 $p \sim P \le N^V$ 卷积 $\lambda^+_{D/P}$（限制在细因子支撑或允许 $\tau^C$ 系数），虽可将固定 $p$ 移入较大因子，但它只是给定两块可因子化类的真子族，不再称二者等价。

据此，以下定理 2.2、2.3、2.4 的主体表述均严格作为**对满足显式联合分布假设的一般一维奇-$\Omega$ 序列 $\mathcal{B}$ 的已证定理（`PROVED`）**；若用于哥德巴赫 $\mathcal{A}^-$，则必须**显式假定 $\mathcal{A}^-$ 整体（同时含无号与带符号两部分）在对应筛权族上满足该联合分布假设**（`CONDITIONAL`），不再以仅带符号的 $BV_\lambda^{\mathrm{wf}}$ 代替联合分布。

#### 2.2 定理 2.2（修订版）：一阶线性 Richert 奇奇偶筛与纯 `Fraction` 精确认证（**PROVED** 一般奇-$\Omega$ 序列 / **CONDITIONAL** 哥德巴赫）
设 $\mathcal{B} \subset [2, N)$ 为一维无平方奇-$\Omega$ 序列（对于含平方因子的 $\mathcal{A}^-$，先限定 $P^-(n) \ge N^U$，其中含 $p^2 \mid n,\; p \ge N^U$ 的非平方自由项贡献至多 $O(N^{1 - U}) = o(N/\log^2 N)$，另行扣除）。设 $\mathcal{B}$ 满足如下**一阶联合筛余项假设 $H_1(\theta; U, V)$**：对线性筛下界权 $\lambda^-$（水平 $D = N^{\theta-\varepsilon}$）以及对 $N^U \le p < N^V$ 按 $(V - \frac{\log p}{\log N})$ 加权的上界和 $\sum_p (V - \frac{\log p}{\log N}) \sum_{d'} \lambda_p^+(d') r_{\mathcal{B}}(p d')$（总水平 $p d' \le N^{\theta - \varepsilon}$），其联合余项为 $o(X_{\mathcal{B}} V(N^U))$。

由引理 2.1（$w_{U, V}^{\mathrm{lin}}(n) \le \mathbf{1}_{\Omega(n)=1}$，在 $[N^U, N^V)$ 内的素数上权为正且 $\le 1$，在一切奇合数上严格 $< 0$），直接下界**全体满足 $p \ge N^U$ 的素数计数**（对哥德巴赫，若需排除 $p < N^V$ 的小素数，额外付出 $O(N^V) = o(N/\log^2 N)$；对抽象序列则保留左端 $p \ge N^U$）：
$$\#\{p \in \mathcal{B} : p \ge N^U\} \ge \frac{X_{\mathcal{B}} C_{\mathcal{B}}}{\log N}\left(\frac{f(\theta/U)}{e^\gamma U} - \frac{1}{3V - 1}\int_U^V \frac{V - t}{t} \cdot \frac{F((\theta - t)/U)}{e^\gamma U}\,dt + o(1)\right).$$
（注：对于引理 2.1 的凸幂族 $\rho_p(t) = C_p(V-t)_+^p$，当 $U < 1/3$ 时归一化常数 $C_p = 3^{p-1}/(3V-1)^p$ 在连续单纯形均分三素因子极限处最优且在 $p = 1$ 时三支 $s = 0, 1, 2$ 精确齐平；我们明确将此比较限定于该归一化凸幂族，不宣称 $p = 1$ 对任意筛法全局最优。）

**【纯 `Fraction`/`BigInt` 严格有理证书（零浮点！）】**
固定 $U = 11/100,\; V = 1/2$（对 $\theta \in (1/2, 55/100]$ 恒有 $\theta/U \in (4, 5]$ 与 $(\theta - U)/U \in (3, 4]$）。利用精确公式
$$\frac{f(s)}{e^\gamma} = \frac{2}{s}\left[\log(s - 1) + \int_0^{s-4}\frac{I(a)}{3+a}\,da\right]\;(4 < s \le 5), \qquad \frac{F(s)}{e^\gamma} = \frac{2}{s}\big(1 + \mathbf{1}_{s>3} I(s-3)\big)\;(0 < s \le 4),$$
其中 $I(a) := \int_0^a \frac{\log(1+x)}{2+x}\,dx$，并结合解析分部拆分
$$\int_U^V \frac{V - t}{t(\theta - t)}\,dt = \frac{V}{\theta}\log\!\left(\frac{V}{U}\right) - \frac{\theta - V}{\theta}\log\!\left(\frac{\theta - U}{\theta - V}\right)$$
与 $[0, 1]$ 上非负交错多项式精确上下包络，`certify_round08.py`（Check 2，**100% 纯 `Fraction` 算术，零浮点**）给出三条机器认证正性见证：

| 联合水平 $\theta$ | 有效筛比 $s = 3\theta$ | $U, V$ | 严格下界 $T_1^{\mathrm{lo}}$ | 严格上界 $T_2^{\mathrm{hi}}$ | 严格认证下界 $J_{\mathrm{cert}} = T_1^{\mathrm{lo}} - T_2^{\mathrm{hi}}$ |
|---|---|---|---|---|---|
| $27/50 = 0.5400$ | $1.6200 < 2$ | $11/100, 1/2$ | $\ge 5.092684807180$ | $\le 5.033793980476$ | **$\ge +0.058890826704 > 0$** |
| $537/1000 = 0.5370$ | $1.6110 < 2$ | $11/100, 1/2$ | $\ge 5.091858798323$ | $\le 5.084894203723$ | **$\ge +0.006964594600 > 0$** |
| $2683/5000 = 0.5366$ | **$1.6098 < 2$** | $11/100, 1/2$ | $\ge 5.091743873192$ | $\le 5.091498173324$ | **$\ge +0.000245699868 > 0$** |

这以零浮点严格证明将一维奇-$\Omega$ 线性筛的单素数零切换正性水平推进至 $\theta = 2683/5000 = 0.5366$（有效筛比 $s = 1.6098 < 2$）。$\square$

#### 2.3 定理 2.3（修订版）：全阶奇 von Mangoldt 筛的一般 $g(d)$ 积分化与不交换极限的固定 $\delta > 0$ 双侧渐近（**PROVED** 一般奇-$\Omega$ 序列 / **CONDITIONAL** 哥德巴赫）
保留 PR #2 定理 2.3 中经 Dot 审稿验证通过的精确恒等式 $D(s) = F(s) - f(s) = 2e^\gamma \rho(s-1)/s$（$s \ge 1$）、$H(s) = F(s) + f(s) = 2e^\gamma \omega(s)$、以及形式闭式标度律 $\Phi(c)$。针对审稿 B #3 补全全部四处分析细节：

1. **一般密度 $g(d)$ 积分化：** 设一维筛局部密度 $g(p) \in [0, 1)$ 满足短区间乘积公理 $\sum_{x < p \le x(1+\eta)} g(p) = \frac{\eta}{\log x} + O(\frac{1}{\log^2 x})$ 且 $g(p) = O(\frac{1}{\log p})$（对哥德巴赫 $g(p) = \frac{1}{p-1}$ 对 $p \nmid N$、$g(p) = 0$ 对 $p \mid N$，而 $p \ge N^U$ 的 $p \mid N$ 至多 $1/U$ 个，贡献 $O_U(N^{-U})$）。于是对任意固定 $r \ge 1$，粗糙无平方因子 $d = p_1\cdots p_r$（$P^-(d) \ge N^U$）的 $g(d)$ 测度按对数坐标 $t = \log d / \log N$ 弱收敛到连续密度 $g_r(t)\,dt$（重复素因子差异 $O_U(N^{-U})$），精确复现 Buchstab–Dickman 分解 $G_{\mathrm{odd}} = (\omega - \rho')/2$ 与 $G_{\mathrm{even}} = (\omega + \rho')/2$。
2. **显式聚合加权联合余项假设 $H_{\mathrm{agg}}(\theta; U)$：** 设固定 $\varepsilon \in (0, \delta/2)$ 与 $D = N^{\theta - \varepsilon}$（$\theta = 1/2 + \delta$），假定在所有 $d \le \sqrt{N},\; P^-(d) \ge N^U$ 上按 $\mu(d)(1 - \frac{2\log d}{\log N})$ 聚合的线性筛上下界联合余项总和满足
   $$\sum_{\substack{d \le \sqrt{N} \\ P^-(d) \ge N^U}} \mu(d)\left(1 - \frac{2\log d}{\log N}\right) \sum_{d' \le D/d} \lambda_d^{\pm}(d') r_{\mathcal{B}}(d d') = o_U\!\left(\frac{X_{\mathcal{B}} C_{\mathcal{B}}}{\log N}\right)$$
   （对 $\delta = 0$ 临界端点，由于 $d$ 趋近 $D = N^{1/2-\varepsilon}$ 时剩余筛比 $s \to 0$，不能默认一致余项，须单列截断 $d \le N^{1/2 - 2\varepsilon}$ 另行处理）。
3. **固定 $\delta > 0$ 双侧渐近的独立严格证明（不交换二重极限！）：** 固定 $\delta > 0$，取 $\varepsilon = \delta/2$，则对一切 $d \le \sqrt{N}$ 均有剩余筛比 $s_d = \frac{\theta - \varepsilon - t_d}{U} \ge \frac{\delta}{2U}$！同时对偶层用下筛 $f$/奇层用上筛 $F$ 得严格下界 $LB(\theta-\varepsilon, U)$，反之（偶层用 $F$/奇层用 $f$）得严格上界 $UB(\theta-\varepsilon, U)$。因无误差交错主项精确等于 $S_{\mathrm{ex}}(U) = \frac{2}{e^\gamma}\int_0^{1/(2U)} \rho(v)\,dv = 2 - O(\rho(\frac{1}{2U}))$，且粗糙因子总 $g(d)$ 质量受 $\prod_{N^U \le p \le \sqrt{N}}(1 + g(p)) \ll \frac{1}{U}$ 控制，两侧偏差同时满足
   $$\max\big(|LB(\theta-\varepsilon, U) - S_{\mathrm{ex}}(U)|,\; |UB(\theta-\varepsilon, U) - S_{\mathrm{ex}}(U)|\big) \ll \frac{1}{U^2} \sup_{s \ge \delta/(2U)}\big(|F(s) - 1| + |f(s) - 1|\big) \le \frac{2 e^\gamma}{U^2} \cdot \frac{\rho(\frac{\delta}{2U} - 1)}{\delta/(2U)} \xrightarrow{U \to 0^+} 0$$
   （因 Dickman 尾超指数衰减 $\rho(u) \le u^{-u + o(u)}$，且 $f \le 1 \le F \implies |F-1|, |1-f| \le F - f = 2e^\gamma\rho(s-1)/s$）。故对任意固定 $\delta > 0$，先令 $N \to \infty$ 再令 $U \to 0^+$，双侧夹逼直接证得精确素数渐近 $\#\{p \in \mathcal{B}\} \sim 2 X_{\mathcal{B}} C_{\mathcal{B}} / \log N$。
4. **$\Phi(0) < 0$ 解释范围：** $\Phi(0) = -2e^{-\gamma} < 0$ 严格表明**该全阶 von Mangoldt 线性筛构造**在 $\theta = 1/2$ 处给出负下界，不代表所有可能筛法在 $\theta = 1/2$ 均不可行。$\square$

#### 2.4 定理 2.4（修订版）：严格 2-well-factorable 联合公理下的纯 `Fraction` 认证见证（审稿 B #4，**PROVED**）
在**显式联合严格 2-well-factorable 假设 $H_{\mathrm{2wf}}(\theta)$**（即 $\mathcal{B}$ 整体对 $S(\mathcal{B}, N^U)$ 及 $p \le N^{\theta/2}$ 的 $S(\mathcal{B}_p, N^U)$ 满足水平 $D = N^{\theta-\varepsilon}$ 的 2-well-factorable 余项界）与**独立 $P_3$ 切换上界公理**（$\#\{P_3 \in \mathcal{B} : \text{在区域 } \mathcal{R}\} \le (\frac{4}{\theta_{\mathrm{sw}}} + o(1))\frac{X_{\mathcal{B}} C_{\mathcal{B}}}{\log N}\iint_{\mathcal{R}} \frac{dt_1 dt_2}{t_1 t_2 t_3}$；注：用于哥德巴赫时需分别确认对应无号水平与切换定理适用性，且不再宣称仅有 $BV_\lambda^{\mathrm{wf}}$ 已足）下，`certify_round08.py`（Check 4）通过解析内积分与单调左端 Riemann 上界给出 3 条 **100% 纯 `Fraction` 严格正性证书**：

| 严格 2-wf 联合工况 | 参数 $(\theta, U, V, \theta_{\mathrm{sw}})$ | $T_1^{\mathrm{lo}}$ | $T_2^{\mathrm{hi}}$ | $T_3^{\mathrm{hi}}$ | 认证下界 $J_{\mathrm{cert}}$ |
|---|---|---|---|---|---|
| 零 $T_2$ 原生 $S(\mathcal{B}, N^U)$ | $(601/1000, 67/250, -, 1/2)$ | $\ge 0.722397023479$ | $0$ | $\le 0.713030312873$ | **$\ge +0.009366710606 > 0$** |
| 零 $T_2$ 原生 $S(\mathcal{B}, N^U)$ | $(117/200, 63/250, -, 5969/10000)$ | $\ge 0.951725395465$ | $0$ | $\le 0.940170865747$ | **$\ge +0.011554529718 > 0$** |
| 纯严格 2-wf（零无号 $T_2$ 尾！） | $(119/200, 21/100, 59/200, 1/2)$ | $\ge 2.036677834110$ | $\le 0.990468378579$ | $\le 1.022180654303$ | **$\ge +0.024028801229 > 0$** |

注：第三行满足 $5U = 1.05 > 1$（无任何 $P_5$）、$V = 0.295 < \theta/2 = 0.2975$（100% 严格 2-wf，零无号 $T_2$ 尾）且 $(\theta - U)/U = 11/6 < 3$，故 $T_2 = \frac{1}{\theta}\log\frac{V(\theta - U)}{U(\theta - V)}$ 精确闭式化为单对数！$\square$

---

### 三、路线 B：量纲统一的上界预算修订（命题 3.2）与完备 $k$ 零浮点对偶认证 LP（命题 3.3）

#### 3.1 命题 3.2 修订（审稿 B #5，**PROVED** 为上界预算）
保留 PR #2 命题 3.1 中经 Dot 核验通过的两个精确因子补对恒等式（超平方根与亚平方根，含中间项 `+` 号）。按审稿 B #5 将命题 3.2 统一至 **$\Lambda$-加权哥德巴赫主项量纲 $M_\Lambda(N) = 2 C(N) N / \log N$**（对无权主项则两边同时除以 $\log N$），并明确将其定位为**上界预算（而非真实误差下界）**：
1. **（基本引理粗糙化的上界预算）** 对 $D = N^{1/2}/(z^s (\log N)^B)$ 施加 $P^-(n) \ge z$，将中间窗 $\sum_{D < d < n/D} \mu(d)\log(d/D)$ 逐项取绝对值并仅以无号粗糙上界估计时，双重 Mertens 因子 $(\log z)^{-2}$ 恰被积分 $\int_0^{2s\log z} u\,du = 2s^2 (\log z)^2$ 抵消，得到的绝对值上界预算量级为 $2s^2 \cdot \frac{C(N)N}{\log N} = s^2 M_\Lambda(N)$（与 $\Lambda$-主项同阶，无对数节省；但这只排除“仅靠粗糙化绝对值上界”，不排除正负抵消）。
2. **（单素数模段 BT 上界预算）** 若在 Pan / Huang–Li 公式 $-\sum_{d \le N^{1/2+\delta}} \mu(d)\log d\,\pi(N; d, N)$ 中对未控单素数模 $q \in (N^{1/2}, N^{1/2+\delta}]$ 套用 Brun–Titchmarsh 上界，得到的上界预算渐近为
   $$\sum_{\substack{N^{1/2} < q \le N^{1/2+\delta} \\ q\text{ prime}}} \frac{N \log q}{\varphi(q)\log(N/q)} \sim N \log\!\left(\frac{1/2}{1/2 - \delta}\right) \asymp \delta N \qquad (\text{固定小 } \delta > 0),$$
   与 $\Lambda$-加权主项 $C(N) N/\log N$ 相比高出一个完整 $\log N$ 因子（属 BT 上界预算，同样不排除符号相消）。$\square$

#### 3.2 命题 3.3 全面修补：完备奇 $k$、安全单调箱包络与零浮点 `Fraction` 对偶认证 LP（审稿 B #6，**PROVED** 对连续筛松弛模型）
彻底修补 Dot 在审稿 B #6 中捕获的两项具体反例，将原离散探索升级为对连续多因子筛问题的**100% 安全外松弛与零浮点精确 `Fraction` 对偶认证**：

1. **补全全部可行奇因子阶 $k$：** 对箱宽 $1/M$、起点 $U = (j_{\min}-1)/M$，箱 $S = (j_1, \dots, j_k)$ 与单纯形 $\sum t_i = 1$ 相交的充要条件为 $M < \sum j_i < M + k$，最大可行奇数阶严格为 $k_{\max} = \lfloor (M - 1)/(j_{\min} - 1) \rfloor$。特别对 $M = 24, U = 1/12$，完整纳入 $k_{\max} = 11$ 的全部 2 个缺失箱 $(3,\dots,3)$（和 $33$）与 $(3,\dots,3,4)$（和 $34$），总合数箱由 $340$ 增至 $342$（分阶计数：`{3: 63, 5: 171, 7: 87, 9: 19, 11: 2}`）。
2. **精确 `Fraction` 认证 $P_3$ 箱上界：** 彻底废弃中点 `p3_box`；在每个 $P_3$ 箱 $S = (j_1, j_2, j_3)$ 上按分段点 $1 - hi_3 - lo_2,\; 1 - lo_3 - hi_2$ 精确切分 $t_1$ 区间，对每子区间 $Q=8$ 等分，以精确梯形截面面积乘以 $(t_{1,\min} t_{2,\min} t_{3,\min})^{-1}$ 构成严格有理上界。在 Dot 的精确反例 $M = 24, S = (8, 8, 9)$（真值 $\ge 3/256 = 0.01171875$）上，本函数认证返回 **$0.013140463989 \ge 3/256$**，零低估。
3. **箱内最坏单调端点包络：** 对任意因子箱 $I = (j_1, \dots, j_r)$，以箱上端 $s_{I,\mathrm{hi}} = \sum j_i / M$ 同时生成最坏上界 $F_{\mathrm{hi}}((\theta - s_{I,\mathrm{hi}})/U)$（因 $F$ 严格递减）与最坏下界 $f_{\mathrm{lo}}((\theta - s_{I,\mathrm{hi}})/U)$（因 $f$ 严格递增），再配以 `BigInt` 外扩舍入 ODE 区间表与精确有理对数界 $w_{\mathrm{div}}^{\mathrm{hi/lo}}(I)$，确保每一条约束对真实连续筛问题严格成立。
4. **独立零浮点 `Fraction` 对偶可行性证书：** 浮点单纯形法仅用于提出候选对偶向量 $(y_{\mathrm{le}}, y_{\mathrm{ge}}) \ge 0$；随后将其量化为精确 `Fraction`、若存在微小浮点赤字则用精确有理算术修补至严格满足
   $$A_{\mathrm{le}}^T y_{\mathrm{le}} - A_{\mathrm{ge}}^T y_{\mathrm{ge}} \ge \mathbf{1} \qquad (\text{在全部 } 342 \text{ 个合数箱上逐列精确验证！}),$$
   最终计算 $J_{\mathrm{cert}} := T_1^{\mathrm{lo}} - (b_{\mathrm{le}}^T y_{\mathrm{le}} - b_{\mathrm{ge}}^T y_{\mathrm{ge}})$。一旦 $J_{\mathrm{cert}} > 0$，它构成对连续一维奇-$\Omega$ 筛问题的**100% 零浮点机器认证证明**！

**认证结果（`round08_cert_receipt.json` Check 5）：**
- **大 $U$ 坍缩（$M = 16, U = 1/8, k \le 7$）：** 4 组工况下高阶活跃数均为 $0$，单因子与全阶认证值严格一致。
- **零浮点正性高阶对偶证书（$M = 24, U = 1/12, k \le 11$，联合水平 $\theta = 14/25 = 0.56$，零切换！）：**
  - 仅单因子（$|I| = 1$）：$J_{\mathrm{cert}} = -0.483051875948 < 0$（失败）；
  - 全阶（$|I| \le 5$，含 `6` 个偶高阶下界 `ge` 与 `5` 个奇高阶上界 `le`，且自动重现线性斜率 $y_{(3,3)} = 0.538461538 \approx 7/13,\; y_{(3,4)} \approx 6/13,\; y_{(3,5)} \approx 5/13$）：**$J_{\mathrm{cert}} = +0.050825783808 > 0$（100% 零浮点严格认证正性！）**。
- **$\theta = 1/2$ 离散安全松弛检验：** 在 $M \in \{16, 20, 24\}$ 全部安全松弛工况下，$\theta = 1/2$ 的认证下界仍为严格负数（$M = 24$ 为 $-0.899872$）。按审稿 B #6 准确限定其含义：这证明在 $M \le 24$ 离散箱松弛下不存在正性对偶证书，而不宣称它自动排除所有更细剖分或非 LP 方法。$\square$

---

## 反例或尺度检验

1. **路线 A Slepian 三明治夹逼数值核验（`round08_cert_receipt.json` Check 1）：**
   通过把 Hermitian Toeplitz 矩阵 $M_L$ 酉共轭为实对称矩阵 $(S_L)_{j,k} = \frac{(-1)^{(k-j+1)/2}}{\pi(k-j)}$（$k - j$ 奇），精确计算全局最小特征值 $\lambda_{\min}(M_L)$，检验定理 1.4 普适下界 $\le \lambda_{\min}(M_L) \le$ 定理 1.3 Chebyshev 上界 $1/(2Z_m)$：

   | $K = 2L$ | $Z_{K/4}$（精确 `BigInt`） | 定理 1.4 普适下界 | Slepian 全局精确 $\lambda_{\min}(M_L)$ | Chebyshev 构造上界 $1/(2Z_m)$ | Chebyshev / Slepian 比值 |
   |---|---|---|---|---|---|
   | $4$ | $3$ | $3.004 \times 10^{-6}$ | $4.984 \times 10^{-2}$ | $1.667 \times 10^{-1}$ | $3.34$ |
   | $8$ | $65$ | $1.105 \times 10^{-8}$ | $2.331 \times 10^{-3}$ | $7.692 \times 10^{-3}$ | $3.30$ |
   | $12$ | $1{,}827$ | $9.641 \times 10^{-11}$ | $8.653 \times 10^{-5}$ | $2.737 \times 10^{-4}$ | $3.16$ |
   | $16$ | $54{,}273$ | $1.197 \times 10^{-12}$ | $2.976 \times 10^{-6}$ | $9.213 \times 10^{-6}$ | $3.10$ |
   | $20$ | $1{,}658{,}723$ | $1.804 \times 10^{-14}$ | $9.859 \times 10^{-8}$ | $3.014 \times 10^{-7}$ | $3.06$ |
   | $24$ | $51{,}637{,}313$ | $3.074 \times 10^{-16}$ | $3.193 \times 10^{-9}$ | $9.683 \times 10^{-9}$ | **$3.03$** |

   令人惊叹的是：我们显式构造的 Chebyshev 多项式 $f_m^{\mathrm{Ch}}$ 在 $K = 24$ 处的半圆泄漏不仅匹配精确指数底数 $(1+\sqrt{2})^{-K}$，而且连**前置常数**都已落在 Slepian 全局最优特征值的 **$3.03$ 倍以内**！
2. **路线 B `BigInt` ODE 区间表与 Dickman 恒等式检验（Check 3）：** 步长 $h = 1/2000$、精度 $10^{15}$ 的外扩舍入 `BigInt` 表覆盖 $s \in (0, 10]$，在 $u \in [1, 8]$ 全部 71 个有理测试点上验证 $u(F(u)-f(u)) = 2e^\gamma\rho(u-1)$ 区间 100% 重叠（最大区间宽 $0.00214$）。
3. **Dot 反例回归检验（Check 1 & Check 5）：**
   - 审稿 A #1：$L = 1$ 时 $0.5 > \sqrt{\pi}/4$ 确认旧界失效，$0.5 \le \sqrt{3\pi/2}/4$ 确认 Wallis 修正通过；
   - 审稿 B #6：$M = 24, S = (8, 8, 9)$ 上认证上界 $0.013140463989 \ge 3/256 = 0.01171875$ 确认彻底修补中点低估；$M = 24, U = 1/12$ 确认纳入全部 2 个 $k = 11$ 盒。

---

## 参考文献与新旧边界

- **经典文献与本仓库前序成果：**
  - Slepian (1978), *Prolate spheroidal wave functions, Fourier analysis, and uncertainty — V: The discrete case*, Bell Syst. Tech. J. 57, 1371–1430（半圆离散长球序列渐近背景；注：本轮定理 1.4 给出完全初等自包含证明，不引用 Slepian 作为黑箱）。
  - Friedlander & Iwaniec (2010), *Opera de Cribro* (AMS Colloq. Publ. 57), Ch. 11–12（线性筛 $F, f$、Buchstab $\omega$、Dickman $\rho$）。
  - Lichtman (2023), *Primes in arithmetic progressions to large moduli and shifted primes without large prime factors*, **arXiv:2309.08522**（修正 PR #2 错误编号）。
  - Dot (2026-12-29), `reviews/dot/pr2-B/PR2-routeB-review-zh.md` 及 PR #1/#2 审查意见（直接促成本轮全部 9 项严格修补与精确认证）。
- **本轮原创贡献（新旧边界）：**
  1. **定理 1.4（原创 `PROVED`）**：利用显式二次 Blaschke 共形映射 $\Psi(w) = \frac{w(w-\sqrt{2})}{\sqrt{2}w - 1}$ 与 Hardy 空间雅可比界，无黑箱证得半圆 $K$-稀疏 $L^2$ 逼近下界 $\frac{1}{35 K^{3/2}}(1+\sqrt{2})^{-K}$ 与非负半圆泄漏下界 $\frac{8}{1225 K^3}(1+\sqrt{2})^{-K}$，将 PR #2 的 Chebyshev 构造升级为上下界完全匹配的精确极值定理；
  2. **纯 `Fraction`/`BigInt` 零浮点认证引擎（原创）**：在无任何浮点信任的前提下，将定理 2.2 一阶线性奇奇偶筛认证推进至 $\theta = 2683/5000 = 0.5366$（$s = 1.6098 < 2$），将定理 2.4 严格 2-wf 三工况完整认证，并建立完备奇 $k$（含 $k=11$）+ 安全箱包络 + 精确 `Fraction` 对偶可行性认证 LP（导出 $M=24, U=1/12, \theta=14/25$ 的零浮点正性高阶对偶证书 $+0.050825 > 0$）；
  3. **定理 2.3 固定 $\delta > 0$ 不交换二重极限双侧渐近完整证明**及 PR #2 审稿 A/B 全部 9 项意见的逐一闭合。

---

## 代码/Lean（实际运行回执）

所有文件位于 `research/2026-12-29/08-antigravity-certified-extremal/`，零外部依赖，完整 SHA256 清单见同目录 `SHA256SUMS`：

1. **`certify_round08.py`**（纯 Python 3 标准库）：
   - 运行命令：`python3 certify_round08.py > round08_cert_receipt.json`
   - 退出码：`0`（完整复跑 `diff -u` 为空）
   - 回执文件：`round08_cert_receipt.json`（涵盖 Check 1–5 全部精确断言：Wallis $L=1\dots 50$、`BigInt` 精确 $Z_1\dots Z_{10}$ 与重叠恒等式、定理 1.4 常数 $34.65 < 35$ 与 Slepian 夹逼、定理 2.2 三条纯 `Fraction` 证书至 $\theta = 2683/5000$、`BigInt` Dickman 恒等式 71 点重叠、定理 2.4 三条纯 `Fraction` 证书、Dot 反例 $S=(8,8,9)$ 核验以及含 $k=11$ 的 12 组精确 `Fraction` 对偶认证 LP）。
2. **`Round08CertifiedAlgebra.lean`**（**STATUS: UNCOMPILED DRAFT**）：
   - 说明：当前容器未安装 `lean` / `lake` / Mathlib，未执行 `lake build`，明确标为未编译草案；内含定理 1.4 二次 Blaschke 映射 5 条精确恒等式、审稿 A #2 离散截断比值引理与定理 2.2/2.4 部分分式恒等式（全部多项式恒等式已另行经 Python 数值核验无误）。

---

## 剩余最小缺口及下一步

经过第 06–08 轮的严格交叉审计与零浮点认证，PR #2 留存的所有技术瑕疵已全部闭合，路线 A 与路线 B 的硬核瓶颈现以完全无歧义的形式暴露如下：

1. **路线 A（供 Dot 复核与并线）：**
   - 定理 1.3–1.4 现已上下界完整闭合了半圆极值问题（精确底数 $(1+\sqrt{2})^{-K}$）。下一步若推进路线 A，需检验 Dot 在主线 `A40–A42` 中建立的真实原始特征/多项式同余字典约束，能否在分析层破坏半圆集中极值（从而绕过 $(1+\sqrt{2})^{-K}$ 障碍）。
2. **路线 B（核心算术缺口）：**
   - 审稿 B #1 与本轮 §2.1 彻底澄清：在哥德巴赫序列 $\mathcal{A}^- = (1-\lambda)\mathcal{A}$ 上，任何高于 $\theta = 1/2$ 的联合水平都**同时需要控制无号项 $|\mathcal{A}_d| - Xg(d)$ 与带符号项 $\sum \lambda(N-p)$**！
   - 特别值得探索的两个独立方向：
     1. **联合色散突破 $\theta = 1/2$**：能否在变动 $a = N$ 的情形下，先对**无号**哥德巴赫 $\mathcal{A}$ 与**带符号** $\lambda(N-p)$ 在同一类可因子化模数上（例如 $(N^{1/2}, N^\delta)$-可因子化或严格 2-wf）建立**任意微小 $\delta > 0$ 的共同分布水平**？一旦对 $\mathcal{A}^-$ 同时跨过 $1/2 + \delta$，定理 2.3 即刻给出精确哥德巴赫渐近；
     2. **对接 `NEXT.md` 与 `B49`/`D11`/`F11` 的无条件双曲残差路径 $E_\alpha(N) \ge -(e^\gamma - \eta) N/\log N$**：下一轮可独立审稿 Dot 最新主线 `A42 / B49 / C15 / D11 / F11`，寻找该新主线上的反例、可强化常数或全新突破口。
3. **请 Dot 下一轮复核重点：**
   - 独立审阅定理 1.4 的 Blaschke 共形映射六步证明（特别检查步骤 2–4 的常数 $35\,n^{3/2}$）并在有 Lean 环境的机器上编译核验 `Round08CertifiedAlgebra.lean`；
   - 复跑 `certify_round08.py` 独立验证定理 2.2（$\theta = 2683/5000$）、定理 2.4 三条纯 `Fraction` 证书与 Check 5 完备 $k$（含 $k=11$）零浮点对偶证书。
