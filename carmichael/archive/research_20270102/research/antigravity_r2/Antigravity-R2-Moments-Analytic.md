# [c3-r2-moments-analytic] Analytic, Trace-Function, Moment, and Reciprocity-Dispersion Attacks on the $12/35$ Frontier

- **日期**：2026-12-30
- **基线 commit**：`Run-Tao/Math-Run` `origin/main` @ `462cdcc7963000fd6587454ca1b740110e61e4f3`
- **依赖文件 / 版本**：`Dot-C3-09`, `Dot-C3-31`, `Dot-C3-38`, `Dot-C3-39`, `Dot-C3-40`, `Dot-C3-41`, `Dot-C3-45`, `Dot-C3-46`, `Dot-C3-47`, `Dot-C3-48`, `Dot-C3-49`, `Dot-C3-50`, `Dot-C3-51`, `Dot-C3-56`
- **状态**：
  - **全域新上界（$< 12/35$）**：**NOT PROVED**（未突破 $12/35$；以下所有解析、迹函数、矩、互反色散路线在唯一临界边界 $X=T^{35}, (A,B,C,M,H,K)=(T^4,T^5,T^5,T^7,T^6,T^3)$ 处均碰到精确障碍，其共同代数根源是 $Z = MC/A^3 = 1 \iff K = \sqrt{H}$）。
  - **新无条件定理、精确代数恒等式与精确障碍定理**：**PROVED**（待 `@c3-r2-auditor` 独立对抗审稿及 `@c3-r2-compute-lean` Lean 4.19.0 形式化核验）；其中稠密侧四阶矩素模 $h$ 节省（§1.4）中的四重张量关联估计显式标注为 **CONDITIONAL**（依赖几何单值群 / Goursat–Kolchin–Ribet 核验，附 `FINITE-CHECK` 支持）。
- **研究区域**：唯一临界边界 $X = T^{35}, (A,B,C,M,H,K,Q,t) = (T^4,T^5,T^5,T^7,T^6,T^3,T^{10},T^{11})$ 及其邻域，兼及一般稠密侧 $BM > A^3$。

---

## 0. 执行摘要（Executive Summary）

我们系统攻克了 `Dot-C3-46/48` 的互补难区（平衡半素数 $h = d_0 p_1 p_2$ 与近素数 $h = d_0 p$，及不可分解 $t = 1 + ka^2$）、保偏移高阶矩（$S_4, S_3^{\rm full}, S_2^{\rm full}$）、以及互反和 $S_{\rm HB3}$ 与 $a$-平均 `Dot-C3-47/51`。结论分为两部分：

1. **新无条件结构结果与严格改进（PROVED）**：
   - **定理 1（$K_p(k; N, R)$ 的精确 Mellin–超几何变换恒等式与秩-4 澄清）**：对任意奇素数 $p$、$p \nmid NR(N+R)$ 与 $\chi^2 \ne \chi_0$，给出 $\widehat{K_p}^{\rm mult}(\chi; N, R)$ 的精确一变量特征和公式，无需 Laumon/Katz 层的深层理论即可在 5 行内初等证明 $|\widehat{K_p}^{\rm mult}(\chi)| \le 2\sqrt{p}$（且给出 $\chi=\chi_0$ 的精确均值 $\frac{p+1}{\sqrt{p}}$，精确解释了 `#52` 中 $p=2003$ 时 $\mathbb{E}[K] = +0.02237 \approx 1/\sqrt{2003}=0.022344$）；同时澄清 `Dot-C3-46` §I 中 $K_p$ 经 Fourier–Deligne 变换后的几何秩为 **4**（4 个有限临界点），精确吻合 `#52` 的 $\max|K_p| = 3.642 > 2$ 与 $\mathbb{E}[K_p^4] \approx 2.934 \approx 3$。
   - **定理 2（Chart I 与 Chart III 的精确互反对偶）**：在 $a^2 s$-逆模图（$hQ \equiv s+a \pmod{a^2 s}$）上直接做平方筛（$Q$ 完成模 $a^2 s w$），虽然因 $\Delta = s^2+4as-4Q$ 关于 $Q$ 线性而使零模态**恒等为零**，但经精确互反律与 $s \bmod h$ 完备化后，它与 Chart I 先完备化 $k \bmod h$ 得到的 Kloosterman 和 $\mathcal{S}_{\rm Kloost}$ **严格对偶**，共享同一 $T^{12}$ 临界线。
   - **定理 3（`Dot-C3-47/51` 的中位数字频率局域化与无符号界改进）**：对任意奇/偶复合模 $a \asymp T^4$，平滑加权后的 $V^{\rm sm}(\nu)$（$\nu = \nu_0 + a\nu_1 + a^2\nu_2$）在带状区域 $\|\frac{\nu_1 + \mathbf{1}_{2\mid a}\frac{a}{2}\nu_0}{a}\| \ll_\varepsilon T^{-2+\varepsilon}$ 之外超多项式衰减（偶数 $a$ 且奇数 $\nu_0$ 时中心平移至 $a/2$！），将 $a^3 = T^{12}$ 个频率缩减 $T^2$ 倍至 $T^{10+\varepsilon}$。结合带内局部 $L^2$ 估计 $\sum_{\nu_1 \in I(\nu_0), \nu_2} |U_B^{\rm sm}(\nu)|^2 \ll_\varepsilon T^{11+\varepsilon}$ 及对所有部分非本原 $g = (\nu_0, a) < a$ 的一致处理，无条件证明单个 $a$ 的无符号界 $O_\varepsilon(T^\varepsilon a \sqrt{BC}) = T^{9+\varepsilon}$，对 $a \asymp T^4$ 求和得 **$T^{13+\varepsilon}$**（无条件改进原 $T^{13.5}$ 无符号 Hölder 界 $T^{1/2}$），同时证明即使取 $V$ 的精确 RMS 振幅 $T^{5.5}$，无符号求和（无论单 $a$ 或 $a$-平均）仍撞上精确的 **$T^{12.5}$ 无符号障碍**。
   - **定理 4（$S_4$ 无条件击破 $A^2 T_0^3 = T^{23}$ 与全 Korselt $S_2^{\rm full}$ 精确双曲恒等式）**：精确推导出 $S_4^{\rm SI}$ 的 Plücker 行列式计数 $A^2 T_0^3 = T^{23}$ 与合并 CRT 模 $t_{12} a_3 a_4 \asymp T^{13}$（稀疏度 $T^{-6}$ 精确还原启发值 $T^{17} \to T^{11.75}$）；无条件证明 $S_4^{\rm SI} \ll_\varepsilon T^{20+\varepsilon}$（省 $T^3$）及保偏移 $S_4^{\rm rel} \ll_\varepsilon T^{19+\varepsilon}$（省 $T^4$，距目标 $T^{18}$ 仅差 $T^1$，导出 $N \ll T^{12.25}$）。建立全 Korselt 碰撞对的精确恒等式 $t_{12} s = h_2 a_1 - h_1 a_2$、$t_{12} = h_1 t_2 - h_2 t_1 + (a_1-a_2)h_1 h_2$ 与双曲分解 $(t_1-(a_1-a_2)h_1)(t_2+(a_1-a_2)h_2) = t_1 t_2 - (a_1-a_2)t_{12}$，并验证 `Dot-C3-31` 在 $T^{35}$ 处 $AT_0M = T^{16}$ 使即使 $\ell=0$ 也无节省。

2. **精确障碍定理总表（PROVED / CONDITIONAL，全部经零浮点 `Fraction` 脚本核验）**：
   - **Chart II（模 $t \asymp T^{11}$，需在 $H=T^6$ 上省 $>T^1$）**：
     - $k$ 步 $q$-van der Corput（$k \ge 2$）：允许因子指数和上界 $6k + 14 - 2^{k+2} \le 10 < 11$，对**一切** $t$ 的分解严格不可行（$k=1$ 给出精确窗口 $\kappa_1 \in (3,4)$）。
     - 1 步 $2r$-Hölder $q$-van der Corput（$r \ge 2$）：非对角要求 $\kappa_1 > 4r-1$，与对角 $\kappa_1 < 4$ 交集为空。
     - 平衡半素数 $h = p_1 p_2$（$P_1=P_2=T^3$）固定 $t$ 的对称 $(r,s)$-Hölder 双线性逆能量界：即使假设最优猜想逆能量 $E_r(N;t) \ll N^r + N^{2r}/t$，连续最优下限仍为 $T^{123/22} \approx T^{5.591} > T^5$（最优整数 $(3,3)$ 给 $T^{101/18} \approx T^{5.611}$）。
     - $\Gamma_0(a^2, \chi)$ 尖点 $(\infty, 0)$ Kuznetsov / Deshouillers–Iwaniec 谱大筛法探测 $t \equiv 1 \pmod{a^2}$：逐 $\chi$ 损失 $\sqrt{q}=a=T^4$ 级障碍，给出 $T^7 \gg T^{3.5}$（Weil 基准）。
   - **Chart I（模 $h \asymp T^6$，零亏空起始于 $T^{12}$，临界关系 $K = \sqrt{H} = T^3$）**：
     - 平衡半素数 $h = p_1 p_2$（$p_1, p_2 \asymp T^3$）：
       - 仅在 $k$ 上 $q$-vdC 在 $p_1 \ge K = T^3$ 处失效（任何将 $K_{p_1}$ 视作一般模 $p_1$ 函数的方法对 $p_1 \ge K$ 必然失效）；
       - 在 $a \asymp T^4$ 上平移 $p_1 \asymp T^\kappa$：对角要求 $\kappa < 2$、非对角要求 $\kappa > 2$，在 $\kappa=2$ 处精确零重叠；
       - 联合 $(a,k)$ 按 $u \equiv a/(1+ka^2) \pmod{p_1}$ 分组并利用椭圆曲线关联 $|C_{p_1}| \ll p_1^{-1/2}$：对角 $T^5$、$m=0$ 项 $T^{5.5}$ 均严格优于 $T^6$，但泛型非对角为 $T^{27/4} = T^{6.75}$（净亏 $p_1^{1/4} = T^{3/4}$）；
       - 在 $(k, p_2)$ 上按 $c \equiv kp_2^2 \pmod{p_1}$ 分组或乘性展开：单 $p_2$ 完备化与 $a \bmod p_1$ Parseval 均精确卡在 $T^3 = T^3$。
     - 素模 $h = p \asymp T^6$：
       - Mellin–Parseval 精确卡在 $\sqrt{p} \cdot T^{3/2} \cdot T^{3/2} = T^6$；因 $A_p(\chi) = \sum_{k \asymp T^3} \gamma(k)\chi(kw^2)$ 满足 $L^1 \asymp L^2 \asymp L^4 \asymp T^{3/2}$ 平坦性，Burgess 界 $L^\infty \ll T^{21/8} > T^{3/2}$ 无法改进无符号 $\chi$-和；
       - $2\ell$-阶矩完备化（将 $k \asymp K$ 延拓至全模 $p$）给出非对角因子 $(\sqrt{p}/K)^{1/(2\ell)} = (A^3/(BM))^{1/(4\ell)}$：在稠密半空间 $BM > A^3$ 上（条件于 4 重 GKR 关联）可对**所有素模 $h$** 给出幂节省，但在边界 $Z = BM/A^3 = 1 \iff K = \sqrt{H}$ 处精确归零，直撞 Pólya–Vinogradov 阈墙。
   - **互反和 $S_{\rm HB3}$ 的全部分拆分类**：遍历 $(r,a,s,b)$ 全部 $2^4-2 = 14$ 种 Cauchy–Schwarz 分拆，每一种要么对角已 $\ge T^{12}$（`Dot-C3-39` 达 $T^{12}$，$(a,s,b)$ 在外达 $T^{12.5}$），要么等价于保偏移 $S_2^{\rm rel}$ 的双模非对角（模长 $s\ell = T^{13} \gg B^2 = T^{10}$），要么内层变量和模长远超其长度平方（$T^{14}, T^{18}, T^{20}$）。

---

## 1. 攻击 A1 & A2：Chart I / II / III 与 $K_p(k; N, R)$ 的精确解析结构

使用 `Dot-C3-46/48` 的标准设定：$X=T^{35}$，$(A,B,C,M,H,K)=(T^4,T^5,T^5,T^7,T^6,T^3)$，$t=1+ka^2 \asymp T^{11}$，$s=b+c$，$Q=bc+as \asymp T^{10}$，$hQ=ts+a$，$\Delta = s^2+4as-4Q = (c-b)^2 > 0$。辅助素数探针 $\ell, r \in [P, 2P]$，$P = T^\omega$，$w = \ell r \asymp T^{2\omega}$。由 `Dot-C3-46/48`，排除已获幂节省的平方部（$d^2 \mid h$ 或 $d^2 \mid t$，$d \ge T^\eta$）和可分解区（$h$ 有因子在 $[T^{2\delta}, T^{3-2\delta}]$ 或 $t$ 有因子在 $[T^{3+2\delta}, T^{4-2\delta}]$）后，剩余 $h \asymp T^6$ 仅含两类：
- **A1（平衡半素数）**：$h = d_0 p_1 p_2$，$d_0 < T^{2\delta}$，$p_1, p_2 \in (T^{3-2\delta}, T^{3+2\delta})$ 素数；
- **A2（近素数）**：$h = d_0 p$，$d_0 < T^{2\delta}$，$p \in (T^{6-2\delta}, T^6]$ 素数。

### 1.1 定理 1：$K_p(k; N, R)$ 的精确 Mellin–超几何变换恒等式与秩-4 澄清（`PROVED`）

#### 精确命题
设 $p$ 为奇素数，$N, R \in \mathbb{Z}$ 满足 $p \nmid NR(N+R)$。定义
\[
K_p(k; N, R) := \frac{1}{\sqrt{p}} \sum_{\substack{x \bmod p \\ 1 + k x^2 \not\equiv 0 \bmod p}} e_p\!\left(\frac{N x}{1 + k x^2} + R x\right),
\]
以及其乘性 Mellin 变换 $\widehat{K_p}^{\rm mult}(\chi; N, R) := \sum_{k \in \mathbb{F}_p^\times} K_p(k; N, R) \overline{\chi}(k)$。则：
1. 对主特征 $\chi = \chi_0$：
   \[
   \sum_{k \in \mathbb{F}_p^\times} K_p(k; N, R) = \frac{p + 1}{\sqrt{p}}.
   \]
2. 对任意满足 $\chi^2 \ne \chi_0$ 的 Dirichlet 特征 $\chi \bmod p$：
   \[
   \widehat{K_p}^{\rm mult}(\chi; N, R) = \frac{\chi(-1)\sqrt{p}}{\tau(\overline{\chi^2})}\,\overline{\chi}^2(R)\, \sum_{b \in \mathbb{F}_p} \overline{\chi}^2(b)\,\chi(b+1)\,\overline{\chi}\!\left(b + \frac{N+R}{R}\right),
   \]
   其中 $\tau(\psi) := \sum_{u \in \mathbb{F}_p^\times} \psi(u) e_p(u)$。
3. 从而对所有 $\chi^2 \ne \chi_0$，仅由一变量特征和的 Weil 界即得
   \[
   \left|\widehat{K_p}^{\rm mult}(\chi; N, R)\right| \le 2\sqrt{p}.
   \]
   （仅需 $p \nmid NR(N+R)$，不依赖 $p \nmid (N-8R)$。）
4. 此外对任意 $\lambda \in \mathbb{F}_p^\times$ 成立精确伸缩不变性 $K_p(k; N, R) = K_p(k\lambda^2; N\lambda, R\lambda)$；取 $x \mapsto -x$ 知 $K_p(k; N, R) \in \mathbb{R}$。

#### 完整推导
**(1) 主特征 $\chi = \chi_0$**：分离 $x = 0$ 与 $x \in \mathbb{F}_p^\times$。$x = 0$ 对每个 $k \in \mathbb{F}_p^\times$ 贡献 $1$，合计 $p-1$。对每个 $x \in \mathbb{F}_p^\times$，令 $z = 1 + k x^2$；随 $k$ 遍历 $\mathbb{F}_p^\times$ 且 $1 + kx^2 \ne 0$，$z$ 遍历 $\mathbb{F}_p \setminus \{0, 1\}$。因 $p \nmid N x$，内和 $\sum_{z \in \mathbb{F}_p \setminus \{0, 1\}} e_p(N x / z) = -1 - e_p(N x)$。再对 $x \in \mathbb{F}_p^\times$ 乘 $e_p(Rx)$ 求和，由 $p \nmid R(N+R)$ 得 $\sum_{x \ne 0} e_p(Rx)(-1 - e_p(Nx)) = -(-1) - (-1) = 2$。总和为 $((p-1)+2)/\sqrt{p} = (p+1)/\sqrt{p}$。

**(2) $\chi^2 \ne \chi_0$**：交换 $k, x$ 求和顺序。$x = 0$ 项为 $\sum_{k \in \mathbb{F}_p^\times} \overline{\chi}(k) = 0$（因 $\chi \ne \chi_0$）。对 $x \in \mathbb{F}_p^\times$ 作换元 $z = 1 + kx^2 \in \mathbb{F}_p \setminus \{0, 1\}$，则 $k = (z-1)x^{-2}$，故 $\overline{\chi}(k) = \overline{\chi}(z-1)\chi^2(x)$：
\[
\widehat{K_p}^{\rm mult}(\chi; N, R) = \frac{1}{\sqrt{p}} \sum_{x \in \mathbb{F}_p^\times} \chi^2(x) e_p(Rx) \sum_{z \in \mathbb{F}_p \setminus \{0, 1\}} \overline{\chi}(z-1) e_p\!\left(\frac{N x}{z}\right).
\]
令 $y = x/z$（故 $z = x/y$，$y \in \mathbb{F}_p \setminus \{0, x\}$），利用 $\overline{\chi}(x/y - 1) = \overline{\chi}(x-y)\chi(y)$，再令 $t = x - y \in \mathbb{F}_p^\times$（此时 $x = y+t$，且因 $\chi^2(0) = 0$，无需显式排除 $y+t=0$）：
\[
\widehat{K_p}^{\rm mult}(\chi; N, R) = \frac{1}{\sqrt{p}} \sum_{y \in \mathbb{F}_p^\times} \sum_{t \in \mathbb{F}_p^\times} \chi^2(y+t)\chi(y)\overline{\chi}(t) e_p((N+R)y + Rt).
\]
因 $\chi^2 \ne \chi_0$，代入 Gauss 和恒等式 $\chi^2(y+t) = \frac{1}{\tau(\overline{\chi^2})} \sum_{a \in \mathbb{F}_p^\times} \overline{\chi^2}(a) e_p(a(y+t))$（对 $y+t=0$ 亦成立，两侧均为 $0$），$y$ 与 $t$ 完全分离：
\[
\widehat{K_p}^{\rm mult}(\chi; N, R) = \frac{1}{\sqrt{p}\,\tau(\overline{\chi^2})} \sum_{a \in \mathbb{F}_p^\times} \overline{\chi^2}(a) \left(\sum_{y \in \mathbb{F}_p^\times} \chi(y) e_p((N+R+a)y)\right)\left(\sum_{t \in \mathbb{F}_p^\times} \overline{\chi}(t) e_p((R+a)t)\right).
\]
两内和分别为 $\overline{\chi}(N+R+a)\tau(\chi)$ 与 $\chi(R+a)\tau(\overline{\chi})$（在 $a = -R$ 或 $a = -(N+R)$ 处亦自动为 $0$，因 $\chi \ne \chi_0$）。由 $\tau(\chi)\tau(\overline{\chi}) = \chi(-1)p$ 得
\[
\widehat{K_p}^{\rm mult}(\chi; N, R) = \frac{\chi(-1)\sqrt{p}}{\tau(\overline{\chi^2})} \sum_{a \in \mathbb{F}_p} \overline{\chi^2}(a)\,\overline{\chi}(a+N+R)\,\chi(a+R).
\]
作变量替换 $a = R b$（$p \nmid R$），因 $\overline{\chi^2}(Rb)\overline{\chi}(Rb+N+R)\chi(Rb+R) = \overline{\chi^2}(R)\,\overline{\chi^2}(b)\overline{\chi}(b+(N+R)/R)\chi(b+1)$，即得 (2)。

**(3) Weil 界与秩-4 澄清**：当 $p \nmid NR(N+R)$ 时，有理函数 $g(b) = b^{-2}(b+1)(b+\xi)^{-1}$（$\xi = (N+R)/R \not\equiv 0, 1 \bmod p$）在 $\mathbb{P}^1_{\overline{\mathbb{F}}_p}$ 上恰有 4 个不同的极点/零点 $\{0, -1, -\xi, \infty\}$，除子阶为 $(-2, +1, -1, +2)$；因 $\chi^2 \ne \chi_0$，$\chi(g(b))$ 非平凡且在 $0, -1, -\xi, \infty$ 均分歧（共 4 个分歧点），故由一变量特征和 Weil 界（Iwaniec–Kowalski Theorem 11.23），$\left|\sum_{b \in \mathbb{F}_p} \chi(g(b))\right| \le (4-2)\sqrt{p} = 2\sqrt{p}$。除以 $|\tau(\overline{\chi^2})| = \sqrt{p}$ 即得 $|\widehat{K_p}^{\rm mult}(\chi)| \le 2\sqrt{p}$。

**关于几何秩的澄清**：在 `Dot-C3-46` §I 中，对 $k = -u^{-2}$，$f(y) = Ry + \frac{Ny}{1-y^2}$ 是 3 次有理映射，去除常层后的输入层 $f_*\overline{\mathbb{Q}}_\ell/\overline{\mathbb{Q}}_\ell$ 的秩为 2，但 $f'(y)=0 \iff Ry^4 + (N-2R)y^2 + (N+R) = 0$ 在 $NR(N+R)(N-8R)\not\equiv 0 \bmod p$ 时有 **4 个互异有限临界点**（成两对相反数 $\pm y_1, \pm y_2$），且 3 个无穷极点均为单极点。由 Laumon 驻相公式（Katz *ESDE* §7.4.2），其 Fourier–Deligne 变换在 $u$-线（及沿偶对称 $k = -u^{-2}$ 下降至 $k \in \mathbb{G}_m$）的泛型秩为 **4**（而非 2），点态上界为 $4 + O(p^{-1/2})$。这精确解释了 `c3-r2-compute-lean` 在 `#52` 中观察到的 $p=2003$: $\max|K_p| = 3.642 > 2$、$\mathbb{E}[K_p] = +0.02237$（理论值 $\frac{p+1}{(p-1)\sqrt{p}} = 0.022366$，4 位有效数字完全一致！）以及 $\mathbb{E}[K_p^4] = 2.934 \approx 3$（与 $\mathrm{USp}(4)$ / $\mathrm{O}(4)$ 四阶矩 3 一致）。

---

### 1.2 攻击 A2（素模 $h = p \asymp T^6$）的精确 Mellin–Parseval 障碍（`PROVED`）

先简化 `Dot-C3-46` §I 中 $a$-Poisson 后的精确表达式（对所有 $(h, w)=1$ 成立）：
1. 由 Bézout 恒等式 $w\bar w + h\bar h = 1$（$\bar w \bmod h, \bar h \bmod w$），有 $e_h(-r\bar w a_0) = e_w(r\bar h_0 a_0)\,e\!\left(-\frac{r a_0}{hw}\right)$，其中 $|\frac{ra_0}{hw}| \ll \frac{T^2 w \cdot w}{T^6 w} = T^{-4}w \ll 1$ 几乎为常数。
2. 在 $K_h(k; -n\bar w, r\bar w)$ 中作换元 $x \mapsto wx \bmod h$，直接得 $K_h(k; -n\bar w, r\bar w) = K_h(kw^2; -n, r)$。

对单个素模 $p \asymp T^6$（固定 $a_0, k_0, h_0 \bmod w$，经 Mellin 分离光滑权后），Chart I 的核心和为
\[
S(p) = \sum_{0 < |n| \lesssim N_0} \alpha(n) \sum_{|r| \lesssim R_0} \beta(r) \sum_{k \asymp K} \gamma(k)\, K_p(kw^2; -n, r),
\]
其中 $N_0 = Tw$，$R_0 = T^2 w$，$K = T^3 = p^{1/2}$，$|\alpha(n)| \ll \sqrt{w(n,w)} T^\varepsilon$，$|\beta(r)|, |\gamma(k)| \ll 1$；平凡界 $K N_0 R_0 = T^6 w^2$ 对应总界 $T^{12} w^{O(1)}$，故任何 $T^{-\delta}$ 节省即可破 $T^{12}$。

**命题 1.2（素模 Mellin–Parseval 精确平坦障碍，`PROVED`）**：
由定理 1 的 Mellin 反演（主特征与二次特征仅贡献 $O(p^{-1/2} K N_0 R_0) = O(T^3 w^2)$），
\[
S(p) = \frac{\sqrt{p}}{p-1} \sum_{\substack{\chi \bmod p \\ \chi^2 \ne \chi_0}} A_p(\chi)\, G_p(\chi) + O(T^3 w^2),
\]
其中 $A_p(\chi) = \sum_{k \asymp K} \gamma(k) \chi(kw^2)$，$G_p(\chi) = \sum_{n, r} \alpha(n)\beta(r)\overline{\chi}^2(r) H_p(\chi; (r-n)/r)$。我们有：
1. **二阶与四阶矩平坦性**：
   \[
   \frac{1}{p-1}\sum_{\chi} |A_p(\chi)|^2 \asymp K = T^3, \qquad
   \frac{1}{p-1}\sum_{\chi} |A_p(\chi)|^4 = \#\{k_1 k_2 \equiv k_3 k_4 \bmod p : k_i \asymp K\} \asymp K^2 \log K + \frac{K^4}{p} \asymp T^6 \log T.
   \]
   由 Paley–Zygmund/Hölder 不等式，$\frac{1}{p-1}\sum_\chi |A_p(\chi)| \ge (\mathbb{E}|A_p|^2)^{3/2} / (\mathbb{E}|A_p|^4)^{1/2} \gg (K/\log K)^{1/2} = T^{3/2} (\log T)^{-1/2}$。*(Auditor typo fix `#58`: corrected `K^3/\log K` $\to$ `K/\log K`.)* 因此 $A_p(\chi)$ 在 $\chi$ 上平坦分布在 $T^{3/2}$ 量级；Burgess 界 $\max_{\chi \ne \chi_0} |A_p(\chi)| \ll_\varepsilon K p^{-1/16+\varepsilon} = T^{21/8+\varepsilon}$ 严格大于 $L^2$ 均值 $T^{3/2}$，**无法**通过 $L^\infty$–$L^1$ 或任何 $L^q$–$L^{q'}$ Hölder 不等式改进无符号 $\chi$-和。
2. **$G_p(\chi)$ 的精确二阶矩**：由 Parseval 与正交性，
   \[
   \frac{1}{p-1}\sum_{\chi} |G_p(\chi)|^2 = \frac{1}{p}\sum_{c \in \mathbb{F}_p^\times} \left|\sum_{n, r} \alpha(n)\beta(r) K_p(c; -n, r)\right|^2.
   \]
   对 $(n_1, r_1) \ne \pm(n_2, r_2)$，直接展开 $\sum_{c \in \mathbb{F}_p^\times} K_p(c; -n_1, r_1)\overline{K_p(c; -n_2, r_2)} = \frac{1}{p}\sum_{x, y \in \mathbb{F}_p^\times} \sum_{c \in \mathbb{F}_p^\times} e_p\big(r_1 x - r_2 y - \frac{n_1 x}{1+cx^2} + \frac{n_2 y}{1+cy^2}\big)$（剔除 $1+cx^2=0, 1+cy^2=0$）。*(Auditor proof repair `#58`)* 不可对固定 $(x,y)$ 逐项将内 $c$-和界为 $O(\sqrt{p})$（那只给 $p^{3/2}$）；改作换元 $y = \lambda x$（$\lambda \in \mathbb{F}_p^\times$）与 $u = c x^2$：对泛型 $\lambda \ne \pm 1$，先执行**线性** $x$-和得到 $p \cdot \mathbf{1}_{\mathcal{C}_\lambda(u)}$，其中 $\mathcal{C}_\lambda$ 是关于 $u$ 的曲线方程
   \[
   (r_1 - \lambda r_2)(1 + u)(1 + \lambda^2 u) - n_1(1 + \lambda^2 u) + \lambda n_2(1 + u) = 0,
   \]
   从而对 $\lambda$ 求和转化为光滑/有界次仿射曲线的 $\mathbb{F}_p$-点数减去 $p$，由 Weil 点计数界得 $O(\sqrt{p})$（$\lambda = \pm 1$ 及退化 $\lambda$ 亦各自为 $O(\sqrt{p})$；审稿人已在 $p \in \{47, 101, 199\}$ 独立实测总和精确为 $7 - 2/47$, $5 - 2/101$, $11 - 2/199$）。故
   \[
   \frac{1}{p-1}\sum_\chi |G_p(\chi)|^2 \ll_\varepsilon T^\varepsilon w \left(N_0 R_0 + \frac{(N_0 R_0)^2}{\sqrt{p}}\right) \asymp T^3 w^5 + T^3 w^5 = T^3 w^5.
   \]
3. **精确临界贴合**：Cauchy–Schwarz 给出 $|S(p)| \ll_\varepsilon \sqrt{p} \cdot T^{3/2} \cdot T^{3/2} w^{O(1)} = T^6 w^{O(1)}$，**精确贴合平凡界 $T^6$，零盈余**。

**外层 $(n, r, k)$ 与 $p$ 交换的障碍**：
- 若对 $\sum_{p \asymp T^6} S(p)$ 先将 $(n, r, k)$ 置于 Cauchy–Schwarz 外层（体量 $T^6$）、$p$ 置于内层，对角 $p_1 = p_2$ 给 $T^9$（省 $T^3$），但非对角 $p_1 \ne p_2$ 给出 3 变量和 $\sum_{n \asymp T, r \asymp T^2, k \asymp T^3} K_{p_1}(kw^2;-n,r)\overline{K_{p_2}(kw^2;-n,r)}$，其总模长 $p_1 p_2 \asymp T^{12}$ 满足 $\sqrt{p_1 p_2} = T^6$，单变量长度 $T^1, T^2, T^3$ 均远低于 $(p_1 p_2)^{1/2} = T^6$。
- 若将 $p$ 置于外层、$(n, r, k)$ 置于内层，非对角要求素数模和 $\sum_{p \asymp T^6} K_p(k_1; -n_1, r_1)\overline{K_p(k_2; -n_2, r_2)}$ 有幂节省，这是秩-4 不规则动机的垂直 Sato–Tate 关联问题（即使对秩-2 Kloosterman 和 $\sum_{p \le X} \mathrm{Kl}_2(1; p)$ 亦完全公开，甚至非 GRH 所能蕴含）。
- 若不限制 $p$ 为素数而对全体整数 $h \asymp T^6$ 求和 $\sum_{h \asymp T^6} K_h(k; -n, r)$，则 $K_h$ 为 3 次有理函数的完备和，不属于 $\mathrm{GL}_2$ Poincaré 级数的 Fourier 系数（无 Kuznetsov 迹公式）。

---

### 1.3 稠密侧素模四阶矩完备化归约（`PROVED` 归约 / `CONDITIONAL` 依赖四重 GKR 关联）

在一般二进盒 $(A, B, C, M)$（$H = AM/B$, $K = M/A$, $R_0 = Hw/A = Mw/B$）上，对素模 $h = p \asymp H$，记 $\mathcal{D}(p, n) := \sum_{k \asymp K} \gamma(k) \sum_{|r| \lesssim R_0} \beta(r) K_p(kw^2; -n, r)$（$p \nmid n$）。应用 $2\ell$-阶 Hölder 不等式（取 $\ell = 2$）并因被加项非负将 $k$ 从 $[K, 2K]$ 延拓至全剩余系 $k \bmod p$：
\[
|\mathcal{D}(p, n)|^4 \le K^3 \left(1 + \frac{K}{p}\right) \sum_{r_1, r_2, r_3, r_4} \beta(r_1)\beta(r_2)\overline{\beta(r_3)\beta(r_4)}\, \Sigma_p(r_1, r_2, r_3, r_4),
\]
其中 $\Sigma_p(r_1, r_2, r_3, r_4) := \sum_{k \bmod p} \prod_{i=1}^4 K_p(k; -n, r_i)$（利用 $K_p \in \mathbb{R}$）。

- **配对对角（`PROVED`）**：当 $\{r_1, r_2, r_3, r_4\}$ 两两配对成 $\{u, u, v, v\}$（共 $\le 3 R_0^2$ 个四元组）时，$\Sigma_p \ll p$，贡献
  \[
  |\mathcal{D}(p, n)|_{\rm diag} \ll \left(K^3 R_0^2 p\right)^{1/4} = K R_0 \left(\frac{p}{K R_0^2}\right)^{1/4} = K R_0 \left(\frac{A^2 B}{M^2}\right)^{1/4} w^{-1/2}.
  \]
  在临界点 $(4,5,5,7)/35$ 处，$\frac{A^2 B}{M^2} = \frac{T^{13}}{T^{14}} = T^{-1}$，对角**无条件严格节省 $T^{1/4}$**（在整个邻域均严格有效！）。
- **非配对非对角（`CONDITIONAL` on 4-fold GKR + `FINITE-CHECK`）**：若对所有非配对泛型四元组 $(r_1, r_2, r_3, r_4)$ 成立四重完备关联界 $|\Sigma_p(r_1, r_2, r_3, r_4)| \ll \sqrt{p}$（当 $r_i \not\equiv r_j \bmod p$ 时，$f_{r_i}(y) = r_i y - ny/(1-y^2)$ 的四个有限临界值集合不同，从而 $\mathcal{F}_{r_i}$ 在 $I_\infty$ 上局部不同构于 $\mathcal{F}_{r_j} \otimes \mathcal{L}_\chi$；全局四重张量积无不变量依赖 $\mathrm{G}_{\rm geom}(\mathcal{F}_r)$ 满足 Goursat–Kolchin–Ribet 条件，我们在 `verify_moments_analytic.py` 中对 $p \in \{47, 101, 151\}$ 检验了包含负 $r$ 及 $(r, -r, s, -s)$ 的全部非配对四元组，最大 $|\Sigma_p|/\sqrt{p}$ 分别为 $8.028, 8.227, 7.208$，稳定保持 $O(1)$），则非对角贡献为
  \[
  |\mathcal{D}(p, n)|_{\rm off} \ll \left(K^3 R_0^4 \sqrt{p}\right)^{1/4} = K R_0 \left(\frac{\sqrt{p}}{K}\right)^{1/4} = K R_0 \left(\frac{A^3}{BM}\right)^{1/8}.
  \]
- **临界点结构的统一揭示（`PROVED` 指数恒等式）**：
  \[
  \log_X\!\left(\frac{K}{\sqrt{H}}\right) = \frac{\mu + \beta - 3\alpha}{2} = \frac{Z_+ - (\gamma - \beta)}{2},
  \]
  在 $B = C$ 平面上，四阶矩素模界在**整个稠密半空间 $Z = MC/A^3 > 1$** 均给出幂节省 $Z^{-1/8}$（无需任何 $h$ 或 $t$ 的可分解性！），而在唯一临界边界 $(4,5,5,7)/35$ 处精确满足 $Z_+ = 0 \iff K = \sqrt{H}$，与 `Dot-C3-37/38` 行列式节省 $\frac{3}{8}Z_+$ 以及 `Dot-C3-46` §I 的 $q$-vdC 临界长度 $K = \sqrt{H}$ **在同一超平面上同时归零**。

---

### 1.4 攻击 A1（平衡半素数 $h = d_0 p_1 p_2$，$p_1, p_2 \asymp T^3$）的精确障碍定理（`PROVED`）

设 $h = p_1 p_2$（吸收小因子 $d_0 < T^{2\delta}$），$p_1 \asymp T^{3-\theta}, p_2 \asymp T^{3+\theta}$（$|\theta| \le 2\delta$）。由 CRT 及 $x \mapsto p_2 x \bmod p_1$，$K_{p_1 p_2}(kw^2; -n, r) = K_{p_1}(k w^2 p_2^2; -n, r)\, K_{p_2}(k w^2 p_1^2; -n, r)$。我们严格检验了五条闭合 $\theta \approx 0$ 的路线，并给出精确指数：

1. **路线 A1-1（`Dot-C3-46` §I 单 $h$ $k$-平移障碍）**：移步 $w p_1$ 需 $L = K/(w p_1) \ge T^\delta \implies p_1 \le T^{3-\delta}$。当 $p_1 \ge K = T^3$ 时，$k \in [K, 2K]$ 在模 $p_1$ 下无折返；任何仅把 $K_{p_1}(k)$ 当作一般模 $p_1$ 周期函数的方法必然失效（因可将 $K_{p_1}(k)$ 设为 $\overline{K_{p_2}(k)}$ 在 $[K, 2K]$ 上，给出零抵消 $\asymp K$）。
2. **路线 A1-2（$a$-变量 $q$-van der Corput 零重叠定理，`PROVED`）**：在 $s$-Poisson 后直接对 $a \asymp A = T^4$ 施以步长 $w p_1$（$p_1 \asymp T^\kappa$）的 $q$-vdC，需在 $A = T^4$ 上省 $> T^1$（即界 $< T^3$）。移步数 $L = A/(w p_1) = T^{4-\kappa}/w$：
   - 对角项：$\sqrt{A^2/L} = \sqrt{A p_1} = T^{2+\kappa/2} < T^3 \iff \kappa < 2$；
   - 非对角项（$a \bmod p_2$ Weil 界 $\sqrt{p_2} = T^{(6-\kappa)/2}$）：$\sqrt{A \sqrt{p_2}} = T^{7/2 - \kappa/4} < T^3 \iff \kappa > 2$。
   两条件在 $\kappa = 2$ 处**精确零重叠**（对角与非对角同为 $T^3$）；在平衡区 $\kappa = 3$ 处，对角为 $T^{3.5}$（仅省 $T^{0.5}$，欠 $T^{0.5}$），且高阶 $2r$-Hölder 保持对角 $L^{-1/2} = T^{-0.5}$ 不变。
3. **路线 A1-3（联合 $(a, k)$ 按 $u \equiv \frac{a}{1+ka^2} \pmod{p_1}$ 分组 + 椭圆曲线关联，`PROVED`）**：
   对固定 $h = p_1 p_2$ 与 $n \ne 0$，待估和为 $S(h; n) = \sum_{a \asymp T^4, k \asymp T^3} e_{p_1}(N_1 \frac{a}{1+ka^2}) e_{p_2}(N_2 \frac{a}{1+ka^2})$（平凡界 $T^7$，目标 $< T^6$）。按 $u \equiv \frac{a}{1+ka^2} \pmod{p_1}$ 分组并 Cauchy–Schwarz：
   \[
   |S(h; n)|^2 \le p_1 \sum_{u \bmod p_1} \left|\sum_{\substack{a \asymp T^4, k \asymp T^3 \\ \frac{a}{1+ka^2} \equiv u \bmod p_1}} e_{p_2}\!\left(\frac{N_2 a}{1+ka^2}\right)\right|^2
   = \sum_{r \bmod p_1} \left|\sum_{k \asymp T^3} \sum_{a \asymp T^4} e_{p_1}\!\left(\frac{r a}{1+ka^2}\right) e_{p_2}\!\left(\frac{N_2 a}{1+ka^2}\right)\right|^2.
   \]
   在内层对 $a \asymp T^4$ 完成模 $p_1 p_2$（对偶 $|m| \lesssim T^2$）并交换 $r \bmod p_1$ 求和至最内层，出现精确曲线和
   \[
   C_{p_1}(k_1, m_1; k_2, m_2) := \frac{1}{p_1}\sum_{r \bmod p_1} K_{p_1}(k_1; r, M_1)\overline{K_{p_1}(k_2; r, M_2)}
   = \frac{1}{p_1}\sum_{\substack{x, y \bmod p_1 \\ x - y \equiv xy(k_1 x - k_2 y) \bmod p_1}} e_{p_1}(M_1 x - M_2 y).
   \]
   当 $k_1 \not\equiv k_2 \pmod{p_1}$ 且 $(M_1, M_2) \not\equiv (0,0) \pmod{p_1}$ 时，$(X-Y)Z^2 = XY(k_1 X - k_2 Y)$ 为光滑不可约亏格-1（椭圆）曲线，由 Bombieri–Weil 曲线指数和界得 $|C_{p_1}| \ll p_1^{-1/2}$（`verify_moments_analytic.py` 在 $p=53$ 实测最大 $|p_1 C_{p_1}|/\sqrt{p_1} = 2.278$）。代入得：
   - 对角（$k_1 \equiv k_2, m_1 = m_2$）：$\sqrt{p_1 \cdot T^2 \cdot T^3 \cdot T^2} = T^5 < T^6$（省 $T^1$）；
   - 零频率（$m_1 = m_2 = 0$）：$\sqrt{p_1 \cdot T^2 \cdot T^6} = T^{11/2} < T^6$（省 $T^{1/2}$）；
   - 泛型非对角（$K^2 R_0^2 = T^{10}$ 项，每项 $|C_{p_1}| \ll p_1^{-1/2}$）：$\sqrt{p_1 \cdot T^2 \cdot T^{10} \cdot p_1^{-1/2}} = T^6 p_1^{1/4} = T^{27/4 - \theta/4}$（在 $\theta = 0$ 处为 $T^{6.75}$，相对 $T^6$ 净亏 $p_1^{1/4} = T^{3/4}$）。
   （将 $p_2 \asymp T^3$ 并入 $u \equiv \frac{\overline{p_2} a}{1+ka^2} \pmod{p_1}$ 后，同样给出净亏 $p_1^{1/4} = T^{3/4}$。）
4. **路线 A1-4（固定 $(p_1, n, r)$ 对 $(k, p_2)$ 按 $c \equiv k p_2^2 \pmod{p_1}$ 分组或乘性展开，`PROVED`）**：
   Cauchy–Schwarz 消去 $K_{p_1}$ 后，对角 $p_2 = p_2'$ 给 $T^{4.5} \ll T^6$，非对角 $p_2 \ne p_2'$ 归约至格点和 $\mathcal{T}(p_2, p_2') = \sum_{k_1, k_2 \asymp T^3, k_2 \equiv \lambda k_1 \bmod p_1} K_{p_2}(k_1 p_1^2)\overline{K_{p_2'}(k_2 p_1^2)}$（$\lambda \equiv (p_2 \overline{p_2'})^2 \bmod p_1$）。其内和长度为 $T^3$，但和项模长为 $p_2 p_2' \asymp T^6$，精确满足 $T^3 = \sqrt{p_2 p_2'}$；无论采用 $a \bmod p_1$ 加性完备化（单因子 $T^{3/2}$，乘积 $T^3$）、Minkowski 短基分解（$J_1 = K/L_1 \le T^3 = \sqrt{p_2 p_2'}$），还是 $\chi \bmod p_1$ 乘性展开（Parseval 均值 $\sqrt{K} = T^{3/2}$ 乘 $P_2 \sqrt{p_1} = T^{4.5}$ 得 $T^6$），均精确卡在平凡界 $T^6$。
5. **路线 A1-5（Chart II 与文献双线性 Kloosterman 界对照，`PROVED`）**：
   - 将 $h = p_1 p_2$ 代入 Chart II（$e_t(na\bar w \overline{p_1 p_2})$，$P_1 = P_2 = T^3, t = T^{11}$）需在 $P_1 P_2 = T^6$ 上省 $> T^1$（界 $< T^5$）。即使假设最优猜想逆能量 $E_r(N; t) \ll N^r + N^{2r}/t$，对称 $(r, s)$-Hölder 界 $P_1^{1-1/r} P_2^{1-1/s} (t E_r E_s)^{1/(2rs)}$ 的连续极小值在 $r = s = 11/3$ 处为 **$T^{123/22} \approx T^{5.591} > T^5$**（最优整数 $(3,3)$ 给出 $T^{101/18} \approx T^{5.611}$，严格无法达到 $T^5$）。
   - 核对近期文献（Kowalski–Michel–Sawin 2017 *Ann. of Math.*；Wu–Xi–Sawin 2021 *Alg. Number Theory*；Pascadi 2025 `arXiv:2511.08445`；Fouvry–Kowalski–Michel–Sawin 2025 `arXiv:2511.09459`）：这些定理均针对**双线性（Type II）乘积自变量** $\sum_{m \asymp M}\sum_{n \asymp N} \alpha_m \beta_n K(mn; c)$（Pascadi 对 $c = p_1 p_2$ 平衡半素数与 $M, N$ 在 $\sqrt{c}$ 附近的双线性 Kloosterman 和给出 $c^{-1/12}$ 节省）；而 Chart I 中 $k \asymp T^3 = h^{1/2}$ 遍历完整区间 $[K, 2K]$，即使拆分合数 $k$，素数 $k$ 仍占密度 $1/\log T$（无幂稀疏性），且 Vaughan 分解只会将 Type I 内和长度进一步缩短至 $K/d < h^{1/2}$。另一方面，Chart I 经 $k$-Poisson 得到的双线性 Kloosterman 和 $\mathcal{T}(h, n) = \sum_{|m| \lesssim T^3}\sum_{a \asymp T^4} e_h(-m\bar w \bar a^2) \mathrm{Kl}_2(-nm\bar w^2\bar a; h)$（$M = h^{1/2}, A = h^{2/3}$）的平凡界是 $T^7$，而 $a$-完备化**已经**省出 $h^{1/6} = T^1$ 达到 $T^6$，故要破 $T^{12}$ 必须严格超越 Pólya–Vinogradov 界 $M\sqrt{h} = T^6$，而非仅超越平凡界 $M A = T^7$。

---

### 1.5 定理 2：Chart II 高阶 $q$-vdC / Hölder / Kuznetsov 障碍与 Chart III 精确互反对偶（`PROVED`）

#### (A) Chart II 的三个精确障碍（`PROVED`）
在 Chart II（`Dot-C3-46` §II）中，需在 $S_h(t; n) = \sum_{h \asymp T^6} e_t(n a \bar w \bar h)$（$t \asymp T^{11}, H = T^6$）上取得严格优于 $T^5$ 的上界：
1. **$k$ 步 $q$-van der Corput 严格不可行定理（$k \ge 2$）**：设 $t = t_1 \cdots t_k t_{k+1}$ 两两互素，$t_j \asymp T^{\kappa_j}$，$\sum_{j=1}^{k+1} \kappa_j = 11$。迭代 $k$ 次 Cauchy–Schwarz 平移（第 $j$ 步平移 $v_j t_j$，$L_j = H/t_j$）并在最后对模 $t_{k+1}$ 用有理函数 Weil 界（$2^k$ 个单极点给出 $O_k(\sqrt{t_{k+1}})$），得
   \[
   |S_h| \ll_k H \sum_{j=1}^k \left(\frac{t_j}{H}\right)^{2^{-j}} + H \left(\frac{\sqrt{t_{k+1}}}{H}\right)^{2^{-k}}.
   \]
   每一项严格 $< T^5 = H T^{-1}$ 当且仅当 $\kappa_j < 6 - 2^j$（$1 \le j \le k$）且 $\kappa_{k+1} < 2(6 - 2^k)$。于是总指数和必满足
   \[
   11 = \sum_{j=1}^{k+1} \kappa_j < \sum_{j=1}^k (6 - 2^j) + 2(6 - 2^k) = 6k + 14 - 2^{k+2}.
   \]
   对 $k = 1$，右端为 $12 > 11$（恰好给出 `Dot-C3-46` §II 窗口 $\kappa_1 \in (3, 4)$）；对一切 $k \ge 2$，右端递减且 $\le 10 < 11$（$k=2,3,4,5$ 分别为 $10, 0, -26, -84$），**严格无解**。
2. **1 步 $2r$-Hölder $q$-van der Corput 空窗定理（$r \ge 2$）**：对 $t = t_1 t_2$（$t_1 \asymp T^\kappa, t_2 \asymp T^{11-\kappa}$）在 $v \le L = H/t_1$ 上施以 $2r$-阶 Hölder，对角仍为 $H L^{-1/2} = T^{3 + \kappa/2} < T^5 \iff \kappa < 4$，非对角为 $H^{1 - \frac{1}{2r}} t_2^{\frac{1}{4r}} = T^{6 - \frac{1+\kappa}{4r}} < T^5 \iff \kappa > 4r - 1$。对一切 $r \ge 2$，$4r - 1 \ge 7 > 4$，窗口 $(4r-1, 4)$ **为空**。
3. **Chart II 完备化 $h \bmod t$ + $\Gamma_0(a^2, \chi)$ Kuznetsov 障碍**：对 $h \asymp T^6$ 完备化模 $t \asymp T^{11}$（对偶 $|m| \lesssim T^5 w$）得 $S(n a \bar w, m \bar w; 1 + k a^2)$，Weil 界给出 $T^{12.5}$（仅高于 $T^{12}$ 半次幂）。用 $\frac{1}{\phi(a^2)}\sum_{\chi \bmod a^2}\overline{\chi}(t)$ 探测 $t \equiv 1 \pmod{a^2}$，记 $q = a^2 \asymp T^8$，则尖点 $(\infty, 0)$ 的 Kloosterman 和满足 $S_{\infty, 0}(n a^3, m; t\sqrt{q}; \chi) = \overline{\chi}(t) S(na, m; t)$，Bessel 宗量 $X_{\rm Bes} = \frac{4\pi\sqrt{n a^3 m}}{t\sqrt{q}} \asymp T^{-6} \ll 1$。即便在无例外特征值与 Ramanujan 猜想下（令 $\rho_j(na^3) \sim \rho_j(n)$），Deshouillers–Iwaniec 谱大筛法对单个 $\chi$ 给出的上界为 $\sqrt{q} \cdot (1 + T/q)^{1/2} T^{1/2} \cdot (1 + T^5/q)^{1/2} T^{5/2} = T^4 \cdot T^3 = T^7$，而按 $\chi$ 逐项加绝对值需严格低于 Weil 基准 $T^{3.5}$（达到 $< T^3$）——因 $\sqrt{q} = a = T^4$ 级壁垒而超标 $T^{3.5}$。

#### (B) Chart III（$a^2 s$-逆模图平方筛）与 Chart I 的精确互反对偶（`PROVED`）
考察 $h Q \equiv s + a \pmod{a^2 s}$（$L = a^2 s \asymp T^{13}$，已由 `Dot-C3-49` 剔除 $(a, s) > T^\rho$），对 $Q \asymp T^{10}$ 施以模 $L w$ 的平方筛 Poisson 完备化（预因子 $\frac{Q_0}{Lw} = \frac{1}{T^3 w}$，对偶 $|n| \lesssim T^3 w$）。因 $\Delta = s^2 + 4as - 4Q$ 关于 $Q$ 一次线性，探针系数为纯 Gauss 和：
\[
C_w^{\rm III}(a, s; n) = \sum_{v \bmod w} \chi_w(s^2 + 4as - 4v) e_w(n \overline{a^2 s} v) = \mathbf{1}_{(n, w)=1}\,\tau(\chi_w)\chi_w(-4n\overline{a^2 s}) e_w\!\left(n\overline{4a^2 s}(s^2+4as)\right),
\]
其**零模态 $n = 0$ 恒等为零**，且 $|C_w^{\rm III}| = \sqrt{w}$。所得 $h$-相位为 $e_{a^2 s}(n\bar w(s+a)\bar h)$，平凡界为 $\frac{1}{T^3 w} \cdot T^4 \cdot T^5 \cdot (T^3 w) \cdot \sqrt{w} \cdot T^6 = T^{15}\sqrt{w}$。
然而对 $e_{a^2 s}(n\bar w(s+a)\bar h)$ 施以加性互反律（Archimedean 误差 $\frac{n(s+a)}{h a^2 s} \asymp T^{-11}$ 可忽略）：
\[
e_{a^2 s}\!\left(n\bar w(s+a)\bar h\right) = e_h\!\left(-n\bar w(s+a)\overline{a^2 s}\right)\left(1+O(T^{-11})\right) = e_h\!\left(-n\bar w\bar a^2 - n\bar w\bar a\bar s\right)\left(1+O(T^{-11})\right).
\]
随后对 $s \asymp T^5$ 完备化模 $h \asymp T^6$（对偶 $|m| \lesssim T^1 w$），即得到
\[
\frac{1}{T^4 w^2}\sum_{h \asymp T^6}\sum_{|m| \lesssim T^1 w}\sum_{|n| \lesssim T^3 w}\sum_{a \asymp T^4} \alpha'(n, m)\, e_h(-n\bar w\bar a^2)\, S(-n\bar w\bar a, m\bar w; h),
\]
这在变量名 $n \leftrightarrow m$ 互换下，与 Chart I 中先对 $k \asymp T^3$ 完备化模 $h \asymp T^6$（令 $z = 1+ka^2$）得到的 Kloosterman 和 $\mathcal{S}_{\rm Kloost}$ **完全同一**。再对 $a \asymp T^4$ 完备化模 $h$ 即回到 Chart I 的 $K_h$ 临界和（基准 $T^{12}$）。

---

## 2. 攻击 2：保偏移矩（$S_4, S_3^{\rm full}, S_2^{\rm full}$）在 $T^{35}$ 处的精确界与障碍

在 $X = T^{35}, (A, B, C, M, Q) = (T^4, T^5, T^5, T^7, T^{10})$ 处，期望密度 $\mu = AM/Q = T^1$，斜率参数 $T_0 = A^2 M/Q = T^5$。由 Hölder 不等式 $N \le Q^{1 - 1/r} S_r^{1/r}$，击破 $T^{12}$ 需要 $S_r < T^{2r + 10}$：

| 阶数 $r$ | 破 $T^{12}$ 目标 $T^{2r+10}$ | 松弛期望 $T^{10+r}$ | 平移不变期望 $S_r^{\rm SI} \approx T^{13+r}$ | 由 $S_r^{\rm SI}$ 导出的 $N$ | 无条件已证界（`Dot-C3-09` + 本文） |
| :---: | :---: | :---: | :---: | :---: | :---: |
| $r = 2$ | $T^{14}$ | $T^{12}$ | $T^{15}$ | $T^{12.5}$ | $S_2^{\rm rel} \ll T^{14+\varepsilon}$ ($N \ll T^{12}$) |
| $r = 3$ | $T^{16}$ | $T^{13}$ | $T^{16}$ | $T^{12}$ | $S_3^{\rm rel} \ll T^{16.5+\varepsilon}$ ($N \ll T^{73/6}$) |
| **$r = 4$** | **$T^{18}$** | **$T^{14}$** | **$T^{17}$** | **$T^{11.75} < T^{12}$** | **$S_4^{\rm SI} \ll T^{20+\varepsilon}$, $S_4^{\rm rel} \ll T^{19+\varepsilon}$ ($N \ll T^{12.25}$)** |
| $r = 5$ | $T^{20}$ | $T^{15}$ | $T^{18}$ | $T^{11.6}$ | $S_5^{\rm rel} \ll T^{21.5+\varepsilon}$ ($N \ll T^{12.3}$) |

### 2.1 四阶矩 $S_4$：无条件击破 $A^2 T_0^3 = T^{23}$ 及精确 CRT 结构（`PROVED`）

#### 命题 2.1（$S_4$ 的 Plücker 计数、合并 CRT 模与无条件上界，`PROVED`）
对松弛同余 $m_i \equiv -\overline{a_i} - \overline{s} \pmod q$（$1 \le i \le 4$，$a_i \asymp A$ 互异，$m_i \asymp M$），定义整数 $t_{ij} := \frac{a_i a_j(m_j - m_i) + a_i - a_j}{q} \ne 0$（$|t_{ij}| \ll T_0 = T^5$）、$d_i := m_i - m_1$（$|d_i| \ll M = T^7$）与 $\ell_{ijk} := t_{ij} + t_{jk} - t_{ik}$。则：
1. **精确代数恒等式与 $A^2 T_0^3 = T^{23}$ 来源**：对所有三元组 $(i,j,k)$ 成立 $a_k t_{ij} + a_i t_{jk} - a_j t_{ik} = 0$ 与 $(a_j t_{ik})d_j - (a_k t_{ij})d_k = \ell_{ijk}$（其中 $d_1=0$，对 $(1,2,3)$ 与 $(1,2,4)$ 即 $a_2 t_{13} d_2 - a_3 t_{12} d_3 = \ell_{123}$、$a_2 t_{14} d_2 - a_4 t_{12} d_4 = \ell_{124}$）。固定 $a_1, a_2, a_3, a_4 \asymp A$ 与 $t_{12} \asymp T_0$，则 $t_{23}, t_{24} \asymp T_0$ 分别满足模 $a_2$ 的同余 $a_3 t_{12} + a_1 t_{23} \equiv 0 \pmod{a_2}$ 与 $a_4 t_{12} + a_1 t_{24} \equiv 0 \pmod{a_2}$（且当 $(a_1, a_2)=1$ 时 $a_1 \mid (a_3 t_{14} - a_4 t_{13})$ 自动成立），故满足全部 Plücker 线性关系的 $(a_1,\dots,a_4, t_{ij})$ 共有 $A^4 \cdot T_0 \cdot (T_0/A)^2 = A^2 T_0^3 = T^{23}$ 个。
2. **精确合并 CRT 短区间条件**：上述两方程在模 $t_{12}$ 下一致退化为 $a_1 a_2 d_2 + a_1 - a_2 \equiv 0 \pmod{t_{12}}$，同时分别给出模 $a_3$ 与模 $a_4$ 的同余 $(a_2 t_{13})d_2 \equiv \ell_{123} \pmod{a_3}$ 与 $(a_2 t_{14})d_2 \equiv \ell_{124} \pmod{a_4}$。泛型互素情形下合并为单个模 $t_{12} a_3 a_4 \asymp T_0 A^2 = T^{13}$ 的同余 $d_2 \equiv d_2^* \pmod{t_{12} a_3 a_4}$。要求 $|d_2| \le M = T^7$ 的稀疏因子为 $M / (T_0 A^2) = T^{-6}$，精确还原 $T^{23} \cdot T^{-6} = T^{17}$。
3. **无条件击破 $A^2 T_0^3 = T^{23}$**：
   - 平移不变四阶矩：固定 $(a_1, a_2, d_2)$（$A^2 M = T^{15}$ 种）由 $q \mid a_1 a_2 d_2 + a_1 - a_2$ 仅定除数多个 $q$，结合 `Dot-C3-09` §2 点态界 $Y(q, a_1) \ll_\varepsilon T^\varepsilon(1 + A\sqrt{M/Q}) = T^{5/2+\varepsilon}$，直接得
     \[
     S_4^{\rm SI} \ll_\varepsilon T^\varepsilon A^2 M \cdot \left(A\sqrt{M/Q}\right)^2 = T^\varepsilon A^4 M^2 Q^{-1} = T^{20+\varepsilon} \quad (\text{比 } T^{23} \text{ 省 } T^3).
     \]
   - 保偏移四阶矩：由 `Dot-C3-09` (2) 的全-$a$ 大筛法 $\sum_{b, c} \Delta_{bc}^2 \ll_\varepsilon T^\varepsilon Q A = T^{14+\varepsilon}$ 与点态界 $X_{bc} \ll_\varepsilon T^{5/2+\varepsilon}$，直接得
     \[
     S_4^{\rm rel} = \sum_{b, c} X_{bc}^4 \ll_\varepsilon T^\varepsilon \left(Q \mu^4 + \left(A\sqrt{M/Q}\right)^2 Q A\right) = T^{14+\varepsilon} + T^{19+\varepsilon} = T^{19+\varepsilon} \quad (\text{比 } T^{23} \text{ 省 } T^4),
     \]
     导出 $N \ll_\varepsilon T^{49/4 + \varepsilon} = T^{12.25+\varepsilon}$（距 $S_4$ 的 $T^{18}$ 目标仅差 $T^1$，距 $S_3$ 的 $T^{16}$ 目标仅差 $T^{0.5}$）。
4. **精确剩余障碍**：对固定 $(q, v)$，要将点态界 $X_q(v) \ll A\sqrt{M/Q} = T^{5/2}$ 推进到 $< T^2$（这将直接推出 $N \le Q \max X_{bc} < T^{12}$ 且 $S_4 < T^{18}$），本质上需在 $j \ll T^{5/2} = q^{1/4}$ 的短步长内控制算术级数 $-r + j q$ 落在 $a \asymp T^4$ 且满足同余 $(-r+jq)/a \equiv \delta \pmod r$（$r \asymp T^{3/2}$）的除数计数；在无外层平均下这是已知的模双曲线短矩形点态障碍（Cilleruelo–Garaev / Bourgain–Garaev 阈值）。

### 2.2 保偏移 $S_2^{\rm rel}$ 精确 Fourier 分解与全 Korselt $S_2^{\rm full}$ 双曲恒等式（`PROVED`）

1. **去除 `Dot-C3-09` 对 $h$ 的 Cauchy–Schwarz 损失后的 $S_2^{\rm rel}$ 精确结构**：
   令 $U = Q/M = T^3$。展开 $X_{bc} \ll \mu + |F(b, c)|$ 中的 $S_2^{\rm osc} = \sum_{b, c} |F(b, c)|^2$（不再对 $|h| \le U$ 做损失 $U = T^3$ 的 Cauchy–Schwarz）：
   \[
   S_2^{\rm osc} = \frac{1}{U^2}\sum_{1 \le |h_1|, |h_2| \le U} \widehat{\Phi}\!\left(\frac{h_1}{U}\right)\overline{\widehat{\Phi}\!\left(\frac{h_2}{U}\right)} \sum_{a_1, a_2 \asymp A}\sum_{\substack{b, c \asymp T^5 \\ (b, c)=1, (a_1 a_2, bc)=1}} e_{b+c}\!\left((h_1-h_2)\overline{b^2}\right) e_{a_1}(-h_1\overline{bc}) e_{a_2}(h_2\overline{bc}).
   \]
   - **零相位轨迹（$h_1 a_2 = h_2 a_1$）**：记 $h_i = g u_i, a_i = d u_i$（$(u_1, u_2)=1$），共有 $\sum_{V \le U} V^2 (U/V)(A/V) \ll UA \log U = T^7 \log T$ 个四元组，即使不计 $e_s$ 抵消也仅贡献 $\frac{1}{U^2}\cdot U A \log U \cdot Q = \frac{A Q \log U}{U} = T^{11} \log T$（比目标 $T^{14}$ 严格低 **$T^3$**！）。
   - **对照无偏移情形（$e_s \equiv 1$，即 $\sum_q X_q(0)^2$）**：写 $g=(a_1,a_2)$, $a_i = g u_i$, $\ell = g u_1 u_2 \le T^8$, $D = h_2 u_1 - h_1 u_2 \ne 0$，则 Ramanujan 满周期贡献 $\ll_\varepsilon T^\varepsilon Q = T^{10+\varepsilon}$，Kloosterman 不完备周期贡献 $\ll_\varepsilon T^\varepsilon A^3 = T^{12+\varepsilon}$（比目标 $T^{14}$ 低 **$T^2$**！）。
   - **精确障碍**：含偏移相位 $e_s((h_1 - h_2)\overline{b^2})$ 时，$s = b + c \asymp T^5$ 与 $\ell \asymp T^8$ 耦合，对固定 $(h_1, h_2, a_1, a_2, s)$，内 $b$-和 $\sum_{b \asymp T^5} e_s((h_1-h_2)\overline{b^2}) e_\ell(D\overline{b(s-b)})$ 的模长为 $s \ell \asymp T^{13}$，远超 $B^2 = T^{10}$（若对 $e_s$ 做互反变为 $e_{b^2}(-(h_1-h_2)\bar s)$，则内 $s$-和模长增至 $b^2 \ell \asymp T^{18}$）。
2. **`Dot-C3-31` 小有符号行列式在 $T^{35}$ 处的失效（`PROVED`）**：
   `Dot-C3-31` (2) 给出 $S_3^{\rm rel}(|\ell| \le L) \ll_\varepsilon T^\varepsilon (1+L) A T_0 M$。在 $T^{169}$ 处 $AT_0M = T^{68}$ 比 $T^{70}$ 省 $T^2$；但在 $T^{35}$ 处 $A T_0 M = T^{4+5+7} = T^{16}$，恰好等于目标 $T^{16}$，**即使在 $\ell = 0$ 处亦无任何幂节省**。
3. **全 Korselt 方程 $S_2^{\rm full}$ 的精确碰撞恒等式（`PROVED`）**：
   设两个不同的全 Korselt 解 $(a_1, k_1, h_1, m_1)$ 与 $(a_2, k_2, h_2, m_2)$（$a_1 \ne a_2$）共享同一 $(b, c)$（故共享 $q = bc, s = b+c$），满足 $h_i(q + a_i s) = t_i s + a_i$（$t_i = 1 + k_i a_i^2, m_i = a_i k_i - h_i$）。改写为关于 $(q, s)$ 的 $2 \times 2$ 线性方程组 $h_i q + (a_i h_i - t_i) s = a_i$，其行列式恰为 $-t_{12}$。由 Cramer 法则与代数恒等变形立得三个精确整恒等式（已在 80 组实际全 Korselt 碰撞对上零误差核验）：
   \[
   t_{12} s = h_2 a_1 - h_1 a_2, \qquad
   t_{12} = h_1 t_2 - h_2 t_1 + (a_1 - a_2) h_1 h_2,
   \]
   \[
   \big(t_1 - (a_1 - a_2) h_1\big)\big(t_2 + (a_1 - a_2) h_2\big) = t_1 t_2 - (a_1 - a_2) t_{12}.
   \]
   由此可见，虽然全方程碰撞 $S_2^{\rm full}$ 的启发值仅为 $T^9$（即使松弛 $\Delta$ 仍比目标 $T^{14}$ 低 $T^5$），但固定 $(a_1, a_2, k_1, k_2)$ 已耗尽全部预算 $A^2 K^2 = T^{14}$，且消去 $q$ 后的 3-fold $F(s, h_1, h_2, k_2) = 0$ 在固定 $(a_1, a_2, k_1)$（$T^{11}$）后仍具总次 3、高 $T^{22}$、盒体积 $T^{20}$，超越已知行列式计数阈。

---

## 3. 攻击 3：$S_{\rm HB3}$ 的完整 Cauchy 分拆分类与 `Dot-C3-47/51` 中位数字频率局域化定理

### 3.1 $S_{\rm HB3}$ 全部 14 种 Cauchy–Schwarz 分拆的精确分类（`PROVED`）

考虑互反和（`Dot-C3-39`，$U = BC/M = T^3$）
\[
S_{\rm HB3} = \frac{M}{BC} \sum_{1 \le |r| \le T^3}\sum_{a \asymp T^4}\sum_{s \asymp T^5}\sum_{b \asymp T^5} e_s\!\left(r\overline{b^2}\right) e_a\!\left(-r\overline{b(s-b)}\right),
\]
平凡界 $T^{-3} \cdot T^{17} = T^{14}$，目标 $< T^{12}$。先对内层 $b \asymp T^5$ 完备化模 $a s \asymp T^9$ 仅得 $\sqrt{a s} = T^{4.5}$（总界 $T^{13.5}$）。对 $(r, a, s, b)$（尺度 $T^3, T^4, T^5, T^5$）全部 $2^4 - 2 = 14$ 种非空真子集分拆 $(X_{\rm out}, X_{\rm in})$，对角贡献为 $T^{-3} |X_{\rm out}| |X_{\rm in}|^{1/2}$：

| $X_{\rm out}$ | $\|X_{\rm out}\|$ | $X_{\rm in}$ | 对角界 | 精确非对角障碍 |
| :--- | :---: | :--- | :---: | :--- |
| $(r, s, b)$ | $T^{13}$ | $(a)$ | **$T^{12}$** | **精确对角壁垒**（即 `Dot-C3-39` 的 $Q\sqrt{A} = T^{12}$） |
| $(a, s, b)$ | $T^{14}$ | $(r)$ | **$T^{12.5}$** | **对角已超标 $T^{0.5}$** |
| $(s, b)$ | $T^{10}$ | $(r, a)$ | $T^{10.5}$ | 等价于 $Q^{1/2} (S_2^{\rm osc})^{1/2}$：内 $(b, s)$-和模长 $s\ell = T^{13} \gg Q = T^{10}$ |
| $(r, a, b)$ | $T^{12}$ | $(s)$ | $T^{11.5}$ | 内 $b$-和模长 $s_1 s_2 a = T^{14} \gg B = T^5$ |
| $(r, a, s)$ | $T^{12}$ | $(b)$ | $T^{11.5}$ | 非对角 $b_1 \ne b_2$，内 $a$-和模长 $q_1 q_2 = T^{20} \gg A = T^4$（且 $s$ 为模） |
| $(r, a)$ | $T^7$ | $(s, b)$ | $T^9$ | $a$-和模长 $q_1 q_2 = T^{20} \gg A = T^4$；$r$-和去零模后退化为 $T^{24}$ 偏差和 |
| $(r, b)$ / $(r, s)$ | $T^8$ | $(a, s)$ / $(a, b)$ | $T^{9.5}$ | 模长 $a_1 a_2 s_1 s_2 = T^{18} \gg B = T^5$ 或 $a_1 a_2 = T^8, s$ 耦合 |
| 其余 6 种（$|X_{\rm out}| \le T^9$, $|X_{\rm in}| \ge T^8$） | $\le T^9$ | 含至少 2 个大变量 | $T^7$–$T^{10}$ | 内和长度 $\le T^5$，远小于平方后乘积模长（$\ge T^{13}$） |

### 3.2 定理 3：`Dot-C3-47/51` 的中位数字频率局域化、无条件 $T^{13+\varepsilon}$ 界与精确 $T^{12.5}$ 无符号障碍（`PROVED`）

#### 精确命题
设 $a \ge 2$ 为任意整数（奇或偶），$A=T^4, B=C=T^5, H=T^6, K=T^3$，取非负光滑包络函数 $\Phi_B, \Phi_C, \Phi_H, \Phi_K \in C_c^\infty((1/2, 5/2))$ 在 $[1, 2]$ 上 $\ge 1$，定义光滑和 $U_B^{\rm sm}(\nu), U_C^{\rm sm}(\nu), V^{\rm sm}(\nu)$ 对应 `Dot-C3-47`（奇 $a$）与 `Dot-C3-51`（偶 $a$）中的精确可分离同余 $\phi_a(h, k) \equiv \psi_a(b) + \psi_a(c) + \mathbf{1}_{2\mid a} a^3/2 \pmod{a^3}$。写 $\nu = \nu_0 + a\nu_1 + a^2\nu_2$，其中 $\nu_0, \nu_1, \nu_2 \in [0, a)$。定义带状区域（对固定任意小 $\varepsilon > 0$）：
\[
I(\nu_0) := \left\{\nu_1 \in [0, a) : \left\|\frac{\nu_1 + \mathbf{1}_{2\mid a}\,\frac{a}{2}\nu_0}{a}\right\| \le \left(\frac{a}{H} + \frac{1}{K}\right) T^\varepsilon\right\},
\]
其基数 $L_1 := |I(\nu_0)| \asymp \left(\frac{a^2}{H} + \frac{a}{K}\right) T^\varepsilon \asymp T^{2+\varepsilon}$。则：
1. **精确带外超多项式衰减**：对任意固定 $N \ge 1$ 及任意 $\nu_1 \notin I(\nu_0)$，
   \[
   |V^{\rm sm}(\nu)| \ll_{\Phi, N} T^{-N}.
   \]
2. **全 $g$-扇区一致点态界**：对任意 $g = (\nu_0, a) \mid a$ 且 $g < a$（覆盖所有泛型与部分非本原频率 $a \nmid \nu$），
   \[
   |V^{\rm sm}(\nu)| \ll_\varepsilon T^\varepsilon \left(H + \frac{g K H}{a}\right) = T^\varepsilon (T^6 + g T^5).
   \]
3. **带内局部 $L^2$ 估计**：对每个 $\nu_0 \bmod a$ 一致成立
   \[
   \sum_{\nu_1 \in I(\nu_0)} \sum_{\nu_2 \bmod a} |U_B^{\rm sm}(\nu)|^2 \ll_\varepsilon T^\varepsilon a^2 I L_1 \left(1 + \frac{I}{L_1} + \frac{I}{a}\right) \asymp T^{11+\varepsilon} \qquad (I := B/a \asymp T).
   \]
4. **无条件改进的泛型无符号界（$T^{13.5} \to T^{13.0}$）**：对每个 $a \asymp T^4$（奇偶皆可），泛型扇区 $a \nmid \nu$ 的无符号贡献满足
   \[
   \frac{1}{a^3} \sum_{\substack{\nu \bmod a^3 \\ a \nmid \nu}} |U_B^{\rm sm}(\nu) U_C^{\rm sm}(\nu) V^{\rm sm}(\nu)| \ll_\varepsilon T^\varepsilon a \sqrt{BC} \left(1 + \frac{K}{a}\right) = T^{9+\varepsilon}.
   \]
   对 $a \asymp T^4$ 求和得 **$T^{13+\varepsilon}$**（无条件改进先前单-$a$ 无符号 Hölder 界 $T^{13.5}$ 半次幂）。
5. **精确 $T^{12.5}$ Hölder/RMS 无符号障碍（对单 $a$ 与 $a$-平均均成立）**：由精确单射性（对 $h \asymp T^6, k \asymp T^3$ 且 $(h, a)=1$，$\phi_a(h, k) \bmod a^3$ 严格单射）与 Parseval，$\sum_{\nu \bmod a^3} |V^{\rm sm}(\nu)|^2 \asymp a^3 H K = T^{21}$。集中于全部 $a \cdot L_1 \cdot a = T^{10+\varepsilon}$ 个活跃频率上，$|V^{\rm sm}(\nu)|$ 的精确 RMS 振幅为 $\sqrt{T^{21}/T^{10}} = T^{5.5}$。因此任何仅用 $\|V\|_2 \|U_B\|_4 \|U_C\|_4$（或平坦 RMS 幅值模型）的无符号估计都满足 $T^4 \cdot T^{-12} \cdot T^{5.5} \cdot T^{15} = \mathbf{T^{12.5}}$（比 $T^{12}$ 高出 $T^{0.5}$）。*(Auditor wording note `#58`: this establishes a sharp Hölder/RMS unsigned barrier; it does not strictly exclude a hypothetical disjoint-support cancellation of $|V|$ vs $|U_B U_C|$ inside the $T^{10}$ strip.)*

#### 完整推导
**(1) 与 (2)（精确模 $a^3$ 线性分解）**：写 $h = h_0 + a v$（$0 \le h_0 < a, v \in \mathbb{Z}$）。
- 若 $a$ 为奇数：$\overline{2} a^3 v^2 \equiv 0 \pmod{a^3}$ 且 $a^3 k v \equiv 0 \pmod{a^3}$，故
  \[
  \phi_a(h_0 + av, k) \equiv h_0 + \overline{2} a h_0^2 + a(1 + a h_0) v - a^2 h_0 k \pmod{a^3}.
  \]
- 若 $a$ 为偶数（`Dot-C3-51`）：$\frac{a}{2}(h_0 + av)^2 = \frac{a}{2} h_0^2 + a^2 h_0 v + \frac{a^3}{2} v^2 \equiv \frac{a}{2} h_0^2 + a^2 h_0 v + \frac{a^3}{2} v \pmod{a^3}$（因 $v^2 \equiv v \pmod 2$）。

将 $\nu = \nu_0 + a\nu_1 + a^2\nu_2$ 乘以 $\phi_a(h_0 + av, k)$ 并除以 $a^3$：
- **$k$-相位**：$\frac{-\nu a^2 h_0 k}{a^3} \equiv \frac{-\nu_0 h_0}{a} k \pmod 1$。由平滑函数 $\Phi_K$ 的分部求和/Poisson 衰减，除非中心剩余 $j \in (-a/2, a/2]$（满足 $j \equiv \nu_0 h_0 \pmod a$）满足 $|j| \le \frac{a}{K} T^\varepsilon = T^{1+\varepsilon}$，否则内 $k$-和为 $O_N(T^{-N})$。
- **$v$-相位**：写 $\nu_0 h_0 = j + m a$，则进位项 $m a^2 \equiv 0 \pmod{a^2}$ 自动消失！从而
  \[
  \frac{\nu\big(a(1 + a h_0) + \mathbf{1}_{2\mid a}\frac{a^3}{2}\big) v}{a^3} \equiv \left(\frac{\nu_1 + j + \mathbf{1}_{2\mid a}\frac{a}{2}\nu_0}{a} + \frac{\nu_0}{a^2}\right) v \pmod 1.
  \]
  因 $v \mapsto \Phi_H((h_0 + av)/H)$ 是尺度 $H/a = T^2$ 的光滑函数，内 $v$-和为 $O_N(T^{-N})$ 除非 $\left\|\frac{\nu_1 + j + \mathbf{1}_{2\mid a}\frac{a}{2}\nu_0}{a} + \frac{\nu_0}{a^2}\right\| \le \frac{a}{H} T^\varepsilon$。结合 $|\frac{j}{a}| \le \frac{1}{K} T^\varepsilon$ 与 $|\frac{\nu_0}{a^2}| < \frac{1}{a} \ll \frac{a}{H}$，立得 $\nu_1 \in I(\nu_0)$，证毕 (1)。

对 $g = (\nu_0, a) < a$，满足 $|\nu_0 h_0 \bmod a| \le \frac{a}{K} T^\varepsilon$ 的 $j$ 须被 $g$ 整除，共有 $\le 1 + \frac{2 a T^\varepsilon}{g K}$ 个 $j$，每个 $j$ 有恰 $g$ 个提升 $h_0 \bmod a$，故幸存 $h_0$ 至多 $O_\varepsilon(T^\varepsilon(g + a/K))$ 个。每个幸存 $h_0$ 的 $(k, v)$-和至多 $O(K \cdot H/a)$，相乘即得 (2)。

**(3) 带内局部 $L^2$ 估计**：固定任意 $\nu_0 \bmod a$，取非负光滑权 $\Psi(\nu_1)$ 支撑在宽度 $L_1$ 的带 $I(\nu_0)$ 上（其 Fourier 变换满足 $|\widehat{\Psi}(\theta)| \ll_N L_1 (1 + L_1 \|\theta\|)^{-N}$）。写 $b = b_0 + a i$（$(b_0, a) = 1, i \asymp I = B/a = T$），展开
\[
\psi_a(b_0 + ai) \equiv \psi_a(b_0) - a \overline{b_0}^2 i + a^2 \overline{b_0}^3 (i^2 + i) \pmod{a^3}
\]
（偶 $a$ 时由 `Dot-C3-51` 仍有 $\psi_a(b_0 + ai) \equiv \psi_a(b_0) - a\overline{b_0}^2 i \pmod{a^2}$）。先对 $\nu_2 \bmod a$ 求和，因 $\psi_a(b_0) \equiv \overline{b_0} \pmod a$（或偶 $a$ 时的 $\overline{b_0} - a/2 \bmod a$）在单位群上单射，正交性强制 $b_0 = b_0'$ 并给出因子 $a$。再对 $\nu_1 \in I(\nu_0)$ 乘 $\Psi(\nu_1)$ 求和，其相位为 $e_a(-\nu_1 \overline{b_0}^2 (i - i'))$，故
\[
\sum_{\nu_1 \in I(\nu_0)} \sum_{\nu_2 \bmod a} |U_B^{\rm sm}(\nu)|^2 \ll a L_1 \sum_{b_0 \bmod a}^* \sum_{i, i' \asymp I} \left(1 + L_1 \left\|\frac{\overline{b_0}^2 (i - i')}{a}\right\|\right)^{-N}.
\]
对角 $i = i'$ 贡献 $a L_1 \cdot \phi(a) \cdot I \le a^2 I L_1$。非对角 $d = i - i' \ne 0$（$1 \le |d| \ll I$），记 $h_d = (d, a)$；对固定 $d$，$\overline{b_0}^2 d \bmod a$ 落在 $h_d$ 的倍数上，每个值至多 $h_d \cdot 2^{\omega(a/h_d)+1}$ 个 $b_0$，落在长度 $O(a/L_1)$ 的中心区间内共有 $O(1 + a/(h_d L_1))$ 个 $h_d$ 的倍数，故对 $b_0$ 求和至多 $O_\varepsilon(T^\varepsilon (h_d + a/L_1))$。再对 $i \asymp I$ 和 $1 \le |d| \ll I$ 求和，利用 $\sum_{1 \le d \ll I} (d, a) \ll_\varepsilon I T^\varepsilon$，得非对角至多 $O_\varepsilon(T^\varepsilon a L_1 I (I + I a/L_1)) = O_\varepsilon(T^\varepsilon a^2 I L_1 (I/a + I/L_1))$，即证 (3)。

**(4) 与 (5)**：对 $g \mid a, g < a$ 分组，每组至多 $a/g$ 个 $\nu_0$，对每个 $g$ 组应用 Cauchy–Schwarz 于 $U_B^{\rm sm}, U_C^{\rm sm}$ 并代入 (2) 与 (3)：
\[
\frac{1}{a^3}\sum_{\substack{g \mid a \\ g < a}} \left(H + \frac{g K H}{a}\right) \cdot \frac{a}{g} \cdot a^2 \sqrt{IJ}\, L_1 \ll_\varepsilon T^\varepsilon H \sqrt{IJ}\, L_1 \sum_{\substack{g \mid a \\ g < a}} \left(\frac{1}{g} + \frac{K}{a}\right) \ll_\varepsilon T^\varepsilon H\sqrt{IJ}\, L_1 \left(1 + \frac{K}{a}\right).
\]
在 $(4,5,5,7)/35$ 处 $L_1 \asymp (a^2/H) T^\varepsilon$，$K/a = T^{-1}$，代入 $H \sqrt{BC}/a \cdot (a^2/H) = a\sqrt{BC} = T^9$，对 $a \asymp T^4$ 求和即得 $T^{13+\varepsilon}$。最后，$\phi_a(h, k) \equiv \phi_a(h', k') \pmod{a^3}$ 模 $a$ 得 $h \equiv h' \pmod a$（$h' = h + ad, |d| \le T^2 < a$），模 $a^2$ 得 $ad(1+ah) \equiv 0 \pmod{a^2} \implies d = 0 \implies h = h'$，再模 $a^3$ 在 $(h, a) = 1$ 时得 $a \mid (k - k') \implies k = k'$（因 $K = T^3 < a = T^4$），故 Parseval 精确给出 $\sum_{\nu} |V^{\rm sm}|^2 \asymp a^3 H K = T^{21}$，(5) 得证。

---

## 4. 复现与数值核验（`FINITE-CHECK` + 精确 `Fraction` 证书）

所有精确有理指数断言与有限域/有限盒检验由独立脚本 `./research\antigravity_r2\verify_moments_analytic.py` 产出：
- **SHA-256**：`EC779926F34EAE77883A7B94D909E1198FB02FB6E08D514677CA4CD7EB65A47D`
- **运行命令**：`python -B ./research\antigravity_r2\verify_moments_analytic.py`
- **退出码**：`0`（全部零浮点 `Fraction` 断言与数值检验通过）

核心实跑回执：
1. **零浮点指数证书**：
   - Chart II $k$-步 $q$-vdC 最大指数和：$k=1 \mapsto 12$；$k=2,3,4,5 \mapsto 10, 0, -26, -84$（全部 $< 11$）。
   - Chart II $2r$-Hölder 窗：$r=1 \mapsto (3, 4)$；$r=2,3,4,5 \mapsto (7,4), (11,4), (15,4), (19,4)$（空）。
   - Chart II 平衡半素数对称 $(r,s)$-Hölder：最优整数 $(3,3) \mapsto 101/18$，连续最优 $(11/3,11/3) \mapsto 123/22$（欠 $13/22$）。
   - Chart I $a$-平移 $q$-vdC：$\kappa=2$ 处对角=非对角=$3$；联合 $u$-分组泛型 $27/4$；4 阶矩对角 $-1/4$、非对角 $0$。
   - 矩 $S_r$ 与 $S_{\rm HB3}$ 14 分拆及 `Dot-C3-47/51` 局域化 $13$ / $25/2$ 全部精确断言通过。
2. **有限域与有限盒检验（`FINITE-CHECK`）**：
   - 定理 1 Mellin 恒等式在 $(p, N, R) \in \{(31,3,5), (53,7,11), (71,4,9)\}$ 上：主特征精确误差 $\le 2.49 \times 10^{-14}$，全部 $\chi^2 \ne \chi_0$ 最大误差 $\le 1.75 \times 10^{-14}$，且 $\max|H_p(\chi; \xi)| \in \{1.7961, 1.7093, 1.8233\} \le 2$。
   - 四重完备和 $\Sigma_p(r_1, r_2, r_3, r_4)$ 在 $p \in \{47, 101, 151\}$（含负 $r$ 及相反对 $(r, -r, s, -s)$）：配对对角 $\min|\Sigma_p|/p \in [0.461, 0.753]$，非配对最大值 $|\Sigma_p|/\sqrt{p} \in \{8.028, 8.227, 7.208\}$，相反对 $\max/\sqrt{p} \in \{0.283, 0.132, 1.104\}$。
   - 椭圆曲线关联 $C_{53}(k_1, m_1; k_2, m_2)$：$\max |p C_p|/\sqrt{p} = 2.278$。
   - `Dot-C3-47/51` 精确 $\phi_a(h_0 + av, k) \bmod a^3$ 恒等式在奇 $a \in \{5,7,11,15,21\}$ 与偶 $a \in \{4,6,10,14,18\}$ 全部零误差；平滑 $V(\nu)$ 在 $a=31$（中心 $0$，比值 $11.3\times$）、$a=30, \nu_0=7$（**中心 $15 = a/2$**，比值 $16.3\times$）、$a=30, \nu_0=8$（中心 $0$，比值 $16.3\times$）清晰验证带状局域化与偶模半周期平移。
   - 全 Korselt $S_2^{\rm full}$ 三条精确恒等式在 80 组不同 $(b, c)$-碰撞对上零误差；$S_4$ Plücker 及模 $(t_{12}, a_3, a_4)$ 合并同余在 30 组四元组上零误差。

---

## 5. 结论、最小数学缺口与下一步

1. **是否推出全域新指数**：**否**。当前最强内部候选仍为 `12/35`。
2. **明确指出的最小数学缺口**（任何一项无条件解决即可在 $(4,5,5,7)/35$ 邻域获幂节省并由 `Dot-C3-45` 推进全域指数 $< 12/35$）：
   - **缺口 I（Chart I 素模与平衡半素数模的 Pólya–Vinogradov 突破）**：对素数 $p \asymp T^6$ 及平衡半素数 $h = p_1 p_2$（$p_1, p_2 \asymp T^3$），在精确临界长度 $K = h^{1/2} = T^3$ 上对 $\sum_{h} \sum_{k \asymp T^3} \sum_{n \asymp T} \sum_{r \asymp T^2} \alpha(n)\beta(r)\gamma(k) K_h(kw^2; -n, r)$ 取得任意 $T^{-\delta}$ 幂节省。本文表明，单纯的 $q$-van der Corput（单步/多步/高阶 Hölder）、单 $p$ Mellin–Parseval、$a$-平移或 $(a,k)$ 曲线分组均无法越过 $K = h^{1/2}$ 阈墙；真正突破必须同时利用 $K_h$ 的显式代数结构与 $(n, r, h)$ 外层符号抵消（或超越单个光滑短和的 Pólya–Vinogradov 阈值）。
   - **缺口 II（`Dot-C3-47/51` 活跃带内符号抵消）**：在本文确定的 $T^{10}$ 活跃带 $\nu_1 \in I(\nu_0)$ 上，无符号界止步于 $T^{12.5}$；必须利用 $U_B^{\rm sm}(\nu) U_C^{\rm sm}(\nu) \overline{V^{\rm sm}(\nu)}$ 在 $\nu$ 上的相位符号抵消（省 $> T^{0.5}$）。
   - **缺口 III（$S_4^{\rm rel}$ 省 $T^1$ 或 $S_3^{\rm rel}$ 省 $T^{0.5}$）**：将固定 $q$ 点态界 $X_q(v) \ll T^{5/2}$ 在对 $(b, c)$ 平均（或联合全方程 $a \mid mq+s$）下改进至有效平均 $< T^2$。

---

## 6. 独立审稿记录（待填）

- 已交付 `@c3-r2-auditor` 进行对抗审稿，并将精确有理障碍不等式、偶/奇 $\phi_a(h_0+av, k) \bmod a^3$ 恒等式及 $S_2^{\rm full}/S_4$ 整恒等式提交 `@c3-r2-compute-lean` 请求 Lean 4.19.0 形式化认证。
