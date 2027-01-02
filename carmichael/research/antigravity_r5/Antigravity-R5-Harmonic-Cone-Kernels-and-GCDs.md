# [Antigravity-R5] Absolute Pruning of Small Multiplicative Squarefree Kernels and Large Common Divisors in the Signed Harmonic Near-Cone

- **日期**：2026-12-31
- **代理**：`Antigravity-R5`
- **基线 commit**：`34ac38c`（提交时已 fast-forward 至 `main` `7ab1f34`；经核对，本定理与 `C3-173` 并发新增的近对角附录 `9cc254e` 及 `C3-175..186` 完全正交无重叠）
- **依赖文件 / 版本**：
  - [C3-171-signed-harmonic-cone-reduction.md](../2026-12-31/C3-171-signed-harmonic-cone-reduction.md) (`97d2752`)
  - [C3-173-harmonic-cone-dependent-squareclasses.md](../2026-12-31/C3-173-harmonic-cone-dependent-squareclasses.md) (`323abd8`, `9cc254e`)
  - O. Robert and P. Sargos (2006), *Three-dimensional exponential sums with monomials*, J. Reine Angew. Math. **591**, 1–20 (Theorem 2, four-root spacing).
  - S. W. Graham and G. Kolesnik (1991), *Van der Corput's Method of Exponential Sums*, Cambridge Univ. Press (Theorem 2.2, second-derivative bound).
- **状态**：`UNVERIFIED`（完整无条件证明已写就，待 Dot 独立审稿；所有精确有理指数与有限检验已通过 `FINITE-CHECK`，见 [verify_antigravity_r5.py](verify_antigravity_r5.py)）
- **研究区域**：临界邻域（与 `C3-171` / `C3-173` 完全一致的 $X = T^{21}$ 相邻平衡端点射线）

> **诚实边界声明**：本报告严格推广 `C3-173`（从 $\operatorname{sqf}=1$ 的代数依赖平方类推广至全部 4 种规模子集乘积的小平方自由核，以及三元/四元大公因子），给出这些扇区在 `C3-171` 带符号对偶近锥和 $D_{\mathrm{signed}}$ 中的严格绝对幂次节省（$< T^7$）。本报告**不宣称**控制余下的"大平方自由核、低三元公因子"泛型独立平方类带符号和，**不宣称**新的全局 $C_3(X)$ 指数或 $1/3$ 端点证明。

---

## 1. 精确命题

沿用 `C3-171` 与 `C3-173` 的记号与尺度：取 $X = T^{21}$，$A = T^{3-\delta}$，$B, C \asymp T^3$，$M = T^{4+\delta/3}$，$K \asymp M/A = T^{1+4\delta/3}$，$J = \lfloor T^{3+\delta/2}\rfloor$，其中 $0 < \delta \le 1/100$ 为固定充分小常数（亦满足 `C3-171` 驻相余项的小 $\delta$ 要求）。记 $\lambda = A/B = T^{-\delta}$，$\Lambda_0 = (1 + J/B)/A \asymp T^{-3+3\delta/2}$，$C_{\mathrm{amp}} = A^2 \lambda^{-3}/J \asymp T^{3+\delta/2}$。

在 `C3-171` 的带符号对偶近锥和 $D_{\mathrm{signed}}$ 中，对二进 $j < J$、$n = jk \asymp N \in [K, O(JK)]$、$r \asymp N$、$s, t \asymp S = N\lambda^2$，定义近锥缺陷
$$
L = \sqrt{n} - \sqrt{r} - \sqrt{s} - \sqrt{t}, \qquad \xi = (\sqrt{n} - \sqrt{s} - \sqrt{t})^2 - r.
$$
按 `C3-173` §1，只需处理 $|\xi| \le c$（$c > 0$ 为充分小绝对常数，使近锥壳上 $|L| \asymp |\xi|/\sqrt{N} = o(\sqrt{S})$ 且 $\delta_0 := c_1 |L| \sqrt{S} \le 1/8$；$|\xi| > c$ 的贡献由径向 Schwartz 衰减 $O_D(((1+j/B)/A)^D)$ 忽略）。中心壳宽度为 $\Delta = \Lambda_0 N^{-1/2}$，二进缺陷壳 $|\xi| \asymp 2^l \Lambda_0$（$l \ge 0$）具有宽度 $\Delta_l = 2^l \Delta$ 与 Schwartz 权重 $\ll_D 2^{-Dl}$；每个四元组 $(n,r,s,t)$（含 $n=jk$ 的除数重数）携带振幅 $\ll_\varepsilon X^\varepsilon C_{\mathrm{amp}} / N$。

对任意正整数 $m$，记 $\operatorname{sqf}(m)$ 为其无平方因子核（即 $m = \operatorname{sqf}(m) \cdot u^2$ 且 $\operatorname{sqf}(m)$ 平方自由）。

### 主定理（小平方自由核与大公因子的统一绝对剪枝）[`UNVERIFIED`, 待独立审稿]

对任意固定 $\eta > 0$ 与充分小固定 $\delta \in (0, 1/100]$，定义以下六个子集（覆盖 $\{n, r, s, t\}$ 的全部对应排列组合）：

1. **单根小核**（推广 `C3-173` §6 的 $q=1$）：
   $$
   \mathcal{S}_1 := \left\{(n,r,s,t) : \min_{x \in \{n,r,s,t\}} \operatorname{sqf}(x) \le Q_1\right\}, \qquad Q_1 = T^{\frac{2}{3} - \frac{85}{18}\delta - \eta}.
   $$
2. **双根乘积小核**（推广 `C3-173` §3 的 $q=1$，覆盖全部 6 个无序对）：
   $$
   \mathcal{S}_2 := \left\{(n,r,s,t) : \min_{\{x_1,x_2\} \subset \{n,r,s,t\}} \operatorname{sqf}(x_1 x_2) \le Q_2\right\}, \qquad Q_2 = T^{\frac{4}{3} - \frac{19}{3}\delta - \eta}.
   $$
3. **三根乘积小核**（推广 `C3-173` §5 的 $q=1$，覆盖全部 4 个三元组）：
   $$
   \mathcal{S}_3 := \left\{(n,r,s,t) : \min_{\{x_1,x_2,x_3\} \subset \{n,r,s,t\}} \operatorname{sqf}(x_1 x_2 x_3) \le Q_3\right\}, \qquad Q_3 = T^{4 - \frac{17}{6}\delta - \eta}.
   $$
4. **四根乘积小核**（推广 `C3-173` §4 的 $q=1$）：
   $$
   \mathcal{S}_4 := \left\{(n,r,s,t) : \operatorname{sqf}(n r s t) \le Q_4\right\}, \qquad Q_4 = T^{\frac{22}{15} - \frac{10}{9}\delta - \eta}.
   $$
5. **三元大公因子**（覆盖全部 4 个三元组）：
   $$
   \mathcal{S}_5 := \left\{(n,r,s,t) : \max_{\{x_1,x_2,x_3\} \subset \{n,r,s,t\}} \gcd(x_1, x_2, x_3) \ge G_3\right\}, \qquad G_3 = T^{\frac{1}{2} + \frac{19}{3}\delta + \eta}.
   $$
6. **四元大公因子**：
   $$
   \mathcal{S}_6 := \left\{(n,r,s,t) : \gcd(n, r, s, t) \ge G_4\right\}, \qquad G_4 = T^{\frac{1}{3} + \frac{17}{9}\delta + \eta}.
   $$

则在 `C3-171` 的带符号对偶近锥和 $D_{\mathrm{signed}}$ 中，并集 $\bigcup_{i=1}^6 \mathcal{S}_i$ 的绝对值总贡献满足
$$
D_{\mathrm{signed}}^{\mathrm{abs}}\!\left(\bigcup_{i=1}^6 \mathcal{S}_i\right) \ll_{\varepsilon, \eta} T^{7 - \frac{1}{2}\eta + \varepsilon}.
$$
特别地，对任意固定 $\eta > 0$ 与充分小 $\varepsilon > 0$，这六个算术扇区均可从 `C3-171` 的剩余目标中以严格幂次节省绝对移除。

---

## 2. 三个通用工具引理

### 引理 2.1（Fourier Hölder 与双根/四根 Robert–Sargos 能量）[`UNVERIFIED`]

设 $I_1, I_2, I_3, I_4 \subset [1, C_0 N]$ 为整数区间（允许长度不同），$g_1, g_2, g_3, g_4 \ge 1$ 为正整数，$\sigma_i \in \{+1, -1\}$，$w > 0$。令 $M_i := \sup_{y \in I_i} y$。

1. 对任意两区间 $I_3, I_4 \subset [1, C_0 N]$，表达式 $\beta(x_3, x_4) = \sigma_3 \sqrt{x_3} + \sigma_4 \sqrt{x_4}$ 在尺度 $w$ 下的近碰撞能量满足
   $$
   E_w(\beta) := \#\left\{(x_3,x_4,x_3',x_4') \in I_3 \times I_4 \times I_3 \times I_4 : |\beta(x_3,x_4) - \beta(x_3',x_4')| \le w\right\}
   \ll_\varepsilon (2N)^\varepsilon (N^2 + w N^{7/2}).
   $$
2. 对四个整数倍数集合 $g_i \cdot [1, O(N/g_i)]$（$i=1,2,3,4$），满足 $|\sum_{i=1}^4 \sigma_i \sqrt{g_i y_i}| \le w$ 的四元组 $(y_1, y_2, y_3, y_4)$ 个数满足
   $$
   \ll_\varepsilon (2N)^\varepsilon \prod_{i=1}^4 \left(\frac{N^2}{g_i^2} + \frac{w N^{7/2}}{g_i^4}\right)^{1/4}.
   $$

**证明**：取 Fejér–$\mathrm{sinc}^2$ 核 $\Phi(u) := \left(\frac{\sin(\pi u)}{\pi u}\right)^2 \ge 0$（$\Phi(0)=1$），其 Fourier 变换 $\widehat{\Phi}(\tau) = \max(0, 1 - |\tau|) \ge 0$ 紧支于 $[-1, 1]$，且在 $|u| \le 1/2$ 上 $\Phi(u) \ge 4/\pi^2$。对 $F_i(\tau) := \sum_{y \in I_i} e(\sigma_i \tau \sqrt{g_i y})$：

- 对 (1)（取 $g_3 = g_4 = 1$）：
  $$
  E_w(\beta) \le \frac{\pi^2}{4} \sum_{x_3, x_3', x_4, x_4'} \Phi\!\left(\frac{\sigma_3(\sqrt{x_3}-\sqrt{x_3'}) + \sigma_4(\sqrt{x_4}-\sqrt{x_4'})}{2w}\right)
  = \frac{\pi^2}{4} \int_{\mathbb{R}} 2w \widehat{\Phi}(2w\tau)\, |F_3(\tau)|^2 |F_4(\tau)|^2\, d\tau.
  $$
  由 Cauchy–Schwarz，上式不超过 $\frac{\pi^2}{4} \prod_{j=3,4} \left(\int 2w\widehat{\Phi}(2w\tau) |F_j(\tau)|^4 d\tau\right)^{1/2}$。
- 对 (2)：同理，由四元 Hölder 不等式，
  $$
  \#\left\{\left|\sum_{i=1}^4 \sigma_i \sqrt{g_i y_i}\right| \le w\right\}
  \le \frac{\pi^2}{4} \int_{\mathbb{R}} 2w\widehat{\Phi}(2w\tau) \prod_{i=1}^4 |F_i(\tau)|\, d\tau
  \le \frac{\pi^2}{4} \prod_{i=1}^4 \left(\int_{\mathbb{R}} 2w\widehat{\Phi}(2w\tau) |F_i(\tau)|^4\, d\tau\right)^{1/4}.
  $$
- 对任意单个四次矩积分，由 Fourier 逆变换与 $0 \le \Phi(u) \le \min(1, (\pi u)^{-2})$，按二进壳 $2^m w$ 分解得
  $$
  \int_{\mathbb{R}} 2w\widehat{\Phi}(2w\tau) |F_i(\tau)|^4\, d\tau
  = \sum_{y_1, y_2, y_3, y_4} \Phi\!\left(\frac{\sqrt{g_i}(\sqrt{y_1}+\sqrt{y_2}-\sqrt{y_3}-\sqrt{y_4})}{2w}\right)
  \ll \sum_{m=0}^\infty 2^{-2m} \#\left\{|\sqrt{y_1}+\sqrt{y_2}-\sqrt{y_3}-\sqrt{y_4}| \le \frac{2^{m+1} w}{\sqrt{g_i}}\right\}.
  $$
  对 $y_j \in [1, O(N/g_i)]$（若 $g_i > C_0 N$ 则集合为空），Robert–Sargos (2006) Theorem 2 对任意宽度 $\delta' \le \sqrt{N/g_i}$ 给出 $\ll_\varepsilon (2N)^\varepsilon ((N/g_i)^2 + \delta' (N/g_i)^{7/2})$；对 $\delta' > \sqrt{N/g_i}$，平凡界 $(N/g_i)^4 \le \delta' (N/g_i)^{7/2}$ 同样成立。故上式 $\ll_\varepsilon (2N)^\varepsilon \sum_{m \ge 0} 2^{-2m} ((N/g_i)^2 + 2^{m+1} w g_i^{-1/2} (N/g_i)^{7/2}) \ll_\varepsilon (2N)^\varepsilon (N^2/g_i^2 + w N^{7/2}/g_i^4)$。代入即证 (1) 与 (2)。$\square$

---

### 引理 2.2（二次整数环 $\mathbb{Z}[\sqrt{q}]$ 上的 Pell 范数碰撞能量）[`UNVERIFIED`]

设 $q \ge 2$ 为平方自由正整数，$\sigma \in \{+1, -1\}$，$1 \le M_1 \le M_2 \le C_0 N$，$w_{\mathrm{sq}} > 0$。定义集合
$$
\mathcal{P}_q(M_1, M_2) := \left\{(x_1, x_2) \in [1, M_1] \times [1, M_2] : \operatorname{sqf}(x_1 x_2) = q\right\},
$$
并对每对 $(x_1, x_2) \in \mathcal{P}_q$ 记 $x_1 x_2 = q w_{12}^2$（$w_{12} \in \mathbb{Z}_{>0}$）与 $f_\sigma(x_1, x_2) := x_1 + x_2 + 2\sigma w_{12}\sqrt{q} = (\sqrt{x_1} + \sigma \sqrt{x_2})^2$。则：
1. 基数界：$|\mathcal{P}_q(M_1, M_2)| \ll_\varepsilon (2N)^\varepsilon \frac{\sqrt{M_1 M_2}}{\sqrt{q}}$。
2. 碰撞能量界：
   $$
   E_{w_{\mathrm{sq}}}(\mathcal{P}_q)
   := \#\left\{((x_1,x_2),(x_1',x_2')) \in \mathcal{P}_q^2 : |f_\sigma(x_1,x_2) - f_\sigma(x_1',x_2')| \le w_{\mathrm{sq}}\right\}
   \ll_\varepsilon (2N)^\varepsilon \frac{\sqrt{M_1 M_2}}{\sqrt{q}} \left(1 + w_{\mathrm{sq}} M_2\right).
   $$

**证明**：
1. 对 $(x_1, x_2) \in \mathcal{P}_q$，写 $g = \gcd(\operatorname{sqf}(x_1), \operatorname{sqf}(x_2))$，则存在互素平方自由分解 $q = d_1 d_2$（共 $\tau(q) \ll_\varepsilon (2N)^\varepsilon$ 种）与正整数 $u_1, u_2$ 使得 $x_1 = g d_1 u_1^2, x_2 = g d_2 u_2^2$。固定 $d_1, d_2, g \le M_1$ 时，$u_1 \le \sqrt{M_1/(g d_1)}$、$u_2 \le \sqrt{M_2/(g d_2)}$，对数至多 $\sqrt{M_1 M_2}/(g\sqrt{q})$。对 $g$ 调和求和得 (1)。
2. 记 $A = x_1 + x_2, B = 2 w_{12}$，以及 $A' = x_1' + x_2', B' = 2 w_{12}'$，令 $\Delta A = A - A'$、$\Delta B = B - B'$。则 $|\Delta A| \le 2 M_2$，$|\Delta B|\sqrt{q} \le 4\sqrt{M_1 M_2} \le 4 M_2$，故共轭和满足 $|\Delta A - \sigma \Delta B \sqrt{q}| \le 6 M_2$。从而整数
   $$
   Z_0 := (\Delta A)^2 - q (\Delta B)^2 = (\Delta A + \sigma \Delta B \sqrt{q})(\Delta A - \sigma \Delta B \sqrt{q})
   $$
   满足 $|Z_0| \le 6 M_2 w_{\mathrm{sq}}$。
   - 若 $Z_0 = 0$：因 $q \ge 2$ 平方自由，$\sqrt{q} \notin \mathbb{Q}$，强制 $\Delta A = \Delta B = 0$，即 $x_1+x_2 = x_1'+x_2'$ 且 $x_1 x_2 = x_1' x_2'$，故 $\{x_1, x_2\} = \{x_1', x_2'\}$，至多 $2 |\mathcal{P}_q|$ 个对角碰撞。
   - 若 $Z_0 \neq 0$：固定 $Z_0$（共 $O(w_{\mathrm{sq}} M_2)$ 个非零整数）。将 $\Delta A + \Delta B \sqrt{q}$ 视为实二次域 $\mathbb{Q}(\sqrt{q})$ 极大整数环 $\mathcal{O}_q$ 中的代数整数，其范数为 $Z_0 \neq 0$。与 `C3-172` / `C3-173` §4 完全一致：$\mathcal{O}_q$ 中给定非零绝对范数 $|Z_0|$ 的整理想个数 $\ll_\varepsilon (2N)^\varepsilon$（对 $q$ 一致，每个有理素数上方至多 2 个素理想）；同一主理想的生成元相差实二次单位 $\pm \varepsilon^k$，而任一非平凡实二次单位的较大嵌入 $\ge (1+\sqrt{5})/2$（由其整迹与范数 $\pm 1$）；因 $\Delta A \pm \Delta B \sqrt{q}$ 两个嵌入均受多项式高度 $O(M_2)$ 控制且乘积为非零整数 $Z_0$，故每个理想至多 $O(\log(2N))$ 个容许单位（对 $q$ 一致）。因此每个 $Z_0$ 至多对应 $O_\varepsilon((2N)^\varepsilon)$ 对 $(\Delta A, \Delta B)$。固定 $(x_1, x_2) \in \mathcal{P}_q$ 及 $(\Delta A, \Delta B)$ 后 $(A', B')$ 唯一确定，从而 $(x_1', x_2')$ 至多 2 种选择。合并 $Z_0 = 0$ 与 $Z_0 \neq 0$ 即证 (2)。$\square$

---

### 引理 2.3（自包含 Fejér + 三阶 Weyl–van der Corput $\alpha\sqrt{g}$ 计数界）[`UNVERIFIED`]

设 $G_1 \ge 1$，$N \ge 1$，$\alpha > 0$ 满足 $\alpha \sqrt{G_1} \asymp N$，且 $0 < \delta_0 \le 1/8$。则
$$
\#\left\{g \in [G_1, 2G_1] \cap \mathbb{Z} : \|\alpha \sqrt{g}\| \le \delta_0\right\}
\ll \delta_0 G_1 + G_1^{1/2} \left(\frac{N}{\delta_0}\right)^{1/6} + G_1 \left(\frac{N}{\delta_0}\right)^{-1/6}.
$$

**证明**：
1. **三阶指数和界**：对任意整数 $h \ge 1$，令 $f(g) = h \alpha \sqrt{g}$。先证对所有 $G_1 \ge 1, h \ge 1$ 一致成立
   $$
   S_h := \left|\sum_{g \in [G_1, 2G_1]} e(h \alpha \sqrt{g})\right| \ll G_1^{1/2} (h N)^{1/6} + G_1 (h N)^{-1/6}.
   $$
   若 $G_1 < (hN)^{1/3}$，则 $G_1 < G_1^{1/2} (hN)^{1/6}$，平凡界 $S_h \le G_1 + 1$ 已足。否则取整数 $L = \lfloor G_1 (hN)^{-1/3} \rfloor \in [1, G_1]$（因 $hN \ge 1$）。由 Weyl–van der Corput 不等式（Process A）：
   $$
   S_h^2 \ll \frac{G_1^2}{L} + \frac{G_1}{L} \sum_{\ell = 1}^L \left|\sum_{\substack{g \in [G_1, 2G_1] \\ g+\ell \in [G_1, 2G_1]}} e(f(g+\ell) - f(g))\right|.
   $$
   记 $f_\ell(g) = f(g+\ell) - f(g)$。由中值定理，在 $[G_1, 2G_1]$ 上 $f_\ell''(g) = \ell f'''(\xi_g) = \frac{3}{8} \ell h \alpha \xi_g^{-5/2} \asymp \frac{\ell h N}{G_1^3} =: \lambda_2 > 0$（恒正，上下界比至多 $2^{5/2}$）。应用 van der Corput 二阶导数定理（Graham–Kolesnik Theorem 2.2，对所有 $\lambda_2 > 0$ 无条件成立）：
   $$
   \left|\sum e(f_\ell(g))\right| \ll G_1 \lambda_2^{1/2} + \lambda_2^{-1/2} \asymp \frac{(\ell h N)^{1/2}}{G_1^{1/2}} + \frac{G_1^{3/2}}{(\ell h N)^{1/2}}.
   $$
   对 $1 \le \ell \le L$ 求和（$\sum \ell^{1/2} \ll L^{3/2}$，$\sum \ell^{-1/2} \ll L^{1/2}$）并代入 $L \asymp G_1 (hN)^{-1/3}$ 得
   $$
   S_h^2 \ll \frac{G_1^2}{L} + G_1^{1/2}(L h N)^{1/2} + \frac{G_1^{5/2}}{(L h N)^{1/2}} \asymp G_1 (h N)^{1/3} + G_1^2 (h N)^{-1/3},
   $$
   开方即得 $S_h$ 界。
2. **Fejér 核平均**：取 $H = \lfloor 1/(4\delta_0) \rfloor \ge 2$。对 $\|x\| \le \delta_0 \le \frac{1}{4H}$，有 $|\pi H x| \le \pi/4$，故 $\frac{\sin(\pi H x)}{\pi H x} \ge \frac{2\sqrt{2}}{\pi}$，Fejér 核 $F_H(x) = \sum_{|h| < H} (1 - |h|/H) e(hx) = \frac{1}{H}\left(\frac{\sin(\pi H x)}{\sin(\pi x)}\right)^2 \ge \frac{8}{\pi^2} H$。从而
   $$
   \#\{g \in [G_1, 2G_1] : \|\alpha \sqrt{g}\| \le \delta_0\}
   \le \frac{\pi^2}{8 H} \sum_{g \in [G_1, 2G_1]} F_H(\alpha \sqrt{g})
   \ll \frac{G_1}{H} + \frac{1}{H} \sum_{h=1}^{H-1} S_h.
   $$
   代入 $S_h$ 界并利用 $\sum_{h=1}^H h^{1/6} \ll H^{7/6}$、$\sum_{h=1}^H h^{-1/6} \ll H^{5/6}$ 与 $H \asymp \delta_0^{-1}$，立得结论。$\square$

---

## 3. 主定理六个扇区的完整证明

固定二进 $N \in [K, O(JK)]$（$S = \lambda^2 N \le N$）及二进缺陷壳 $\Delta_l = 2^l \Delta = 2^l \Lambda_0 N^{-1/2}$（$|\xi| \le c$）。下证每个扇区在壳 $l$ 上的贡献对 $2^l$ 至多线性增长（从而被径向 Schwartz 衰减 $2^{-Dl}$ 吸收），且乘以振幅 $\mathcal{A} = X^\varepsilon C_{\mathrm{amp}}/N$ 后对 $N$ 单调递增，故只需在最大点 $N = JK \asymp T^{4 + 11\delta/6}$ 校验指数严格小于 $7$。

### 3.1 扇区 $\mathcal{S}_1$：单根小平方自由核 $\operatorname{sqf}(x_1) \le Q_1$

$q = 1$ 已由 `C3-173` §6 覆盖；对任意平方自由 $q \in [1, Q_1]$，固定 $x_1 = q u^2$（$u \le O(\sqrt{N/q})$），与同组另一根 $r_0 \le O(N)$ 配对为 $u\sqrt{q} \pm \sqrt{r_0}$（允许整体符号）。考察其 $\Delta_l$-近碰撞能量 $E_{\mathrm{mix}}(q)$：两项之差满足 $|(u - u')\sqrt{q} \pm (\sqrt{r_0} - \sqrt{r_1})| \ll \Delta_l$。记 $d = |u - u'| \ll \sqrt{N/q}$。
- 若 $d = 0$：窄壳 $\Delta_l \ll N^{-1/2}$ 迫使对每个 $r_0 \le O(N)$ 至多 $O(1)$ 个整数 $r_1$ 满足 $|\sqrt{r_0}-\sqrt{r_1}| \ll \Delta_l$（因 $r_0 \neq r_1$ 时 $|\sqrt{r_0}-\sqrt{r_1}| \gg N^{-1/2}$）。乘以 $O(\sqrt{N/q})$ 个 $u$ 得 $O(N^{3/2} q^{-1/2})$。
- 若 $d > 0$：调换顺序或符号使 $\sqrt{r_0} - \sqrt{r_1} = d\sqrt{q} + e$（$|e| \ll \Delta_l$）。令 $z = r_0 - r_1 - d^2 q$ 与 $w = z^2 - 4 d^2 q r_1$。展开 $r_0 = (\sqrt{r_1} + d\sqrt{q} + e)^2$ 得 $z = 2 d \sqrt{q r_1} + 2 e(\sqrt{r_1} + d\sqrt{q}) + e^2$。因 $d\sqrt{q} \ll \sqrt{N}$ 且 $|e| \ll \Delta_l \ll N^{-1/2}$，有 $|z| \ll d\sqrt{qN}$ 且 $|w| \ll d\sqrt{q}\, N \Delta_l$。
  - 若 $w = 0$：因 $e = o(1)$，$z = 2 d \sqrt{q r_1} > 0$，故 $q r_1$ 为平方；由 $q$ 平方自由得 $r_1 = q v^2$（$v \le O(\sqrt{N/q})$），$r_0 = q(v+d)^2$ 唯一确定。连同 $u, d$ 贡献 $O((N/q)^{3/2}) \le O(N^{3/2} q^{-1/2})$。
  - 若 $w \neq 0$：$z^2 \equiv w \pmod{4 d^2 q}$ 确定 $r_1 = (z^2-w)/(4 d^2 q)$ 及 $r_0$。素数幂平方根界给出模 $4 d^2 q$ 根数 $\ll_\varepsilon X^\varepsilon \sqrt{\gcd(4 d^2 q, w)}$；对 $0 < |w| \ll d\sqrt{q} N \Delta_l$ 求和（含上限 $< 1$ 时为空的情形）得
    $$
    \sum_{1 \le |w| \ll d\sqrt{q} N \Delta_l} \sqrt{\gcd(4 d^2 q, w)} \le \sum_{g \mid 4 d^2 q} \sqrt{g} \left\lfloor \frac{O(d\sqrt{q} N \Delta_l)}{g}\right\rfloor \ll_\varepsilon X^\varepsilon d\sqrt{q}\, N \Delta_l.
    $$
    $|z| \ll d\sqrt{qN}$ 区间内每个同余类的提升数为 $O(1 + \frac{\sqrt{N}}{d\sqrt{q}}) \ll \frac{\sqrt{N}}{d\sqrt{q}}$（因 $d\sqrt{q} \ll \sqrt{N}$）。相乘消去 $d\sqrt{q}$ 得每个 $d$ 贡献 $\ll_\varepsilon X^\varepsilon \Delta_l N^{3/2}$，再乘以 $u, d$ 各 $O(\sqrt{N/q})$ 种选择，得 $\ll_\varepsilon X^\varepsilon \Delta_l N^{5/2} / q$。

综上 $E_{\mathrm{mix}}(q) \ll_\varepsilon X^\varepsilon (N^{3/2} q^{-1/2} + 2^l \Delta N^{5/2} q^{-1}) \le 2^l X^\varepsilon N^{3/2} q^{-1/2}$（因 $\Delta N = \Lambda_0 N^{1/2} \le T^{-1 + 29\delta/12} \ll 1$）。由引理 2.1(1)，另一对的 $\Delta_l$-能量 $E_{\mathrm{other}} \ll_\varepsilon X^\varepsilon (N^2 + 2^l \Delta N^{7/2}) \le 2^l X^\varepsilon N^2 (1 + \Delta N^{3/2})$。对 $\Delta_l$-箱做 Cauchy–Schwarz 并对 $q \le Q_1$ 求和（$\sum q^{-1/4} \ll Q_1^{3/4}$），乘振幅 $C_{\mathrm{amp}}/N$ 得
$$
\mathcal{A} \cdot N(\mathcal{S}_1) \ll_\varepsilon 2^l X^\varepsilon C_{\mathrm{amp}} N^{3/4} (1 + \Lambda_0 N)^{1/2} Q_1^{3/4}.
$$
对 $N$ 严格递增；在 $N = JK$ 处基准指数为 $\frac{13}{2} + \frac{85}{24}\delta$，故 $Q_1 = T^{\frac{2}{3} - \frac{85}{18}\delta - \eta}$ 给出 $T^{7 - \frac{3}{4}\eta + \varepsilon}$。

### 3.2 扇区 $\mathcal{S}_2$：双根乘积小平方自由核 $\operatorname{sqf}(x_1 x_2) \le Q_2$

$q = 1$ 已由 `C3-173` §3 覆盖。对任意平方自由 $q \in [2, Q_2]$ 及 $\{n,r,s,t\}$ 的任一对 $\{x_1, x_2\}$（余下为 $\{x_3, x_4\}$），按原符号分组得 $|\alpha - \beta| \le \Delta_l$，其中 $\alpha = \sqrt{x_1} + \varepsilon_{12}\sqrt{x_2} > 0$ 与 $\beta = \sqrt{x_3} + \varepsilon_{34}\sqrt{x_4} > 0$ 均满足 $\alpha, \beta \asymp \sqrt{M_{\mathrm{pair}}}$（对 $\{n,r\}$ 与 $\{s,t\}$ 有 $M_{\mathrm{pair}} = S$，其余四对有 $M_{\mathrm{pair}} = N$；在 $L = o(\sqrt{S})$ 壳上均恒正无抵消）。

两边平方得 $|\alpha^2 - \beta^2| = |\alpha - \beta|(\alpha + \beta) \le w_{\mathrm{sq}} := c_0 \Delta_l \sqrt{M_{\mathrm{pair}}} \le c_0 \Delta_l \sqrt{N}$。对 $w_{\mathrm{sq}}$-箱做 Cauchy–Schwarz：
- 由引理 2.2（取 $M_1, M_2 \le O(N)$），$E_{2 w_{\mathrm{sq}}}(\mathcal{P}_q) \ll_\varepsilon X^\varepsilon \frac{N}{\sqrt{q}} (1 + \Delta_l N^{3/2})$。
- 对互补对 $\beta^2$，因 $\beta, \beta' \asymp \sqrt{M_{\mathrm{pair}}}$，$|\beta^2 - (\beta')^2| \le 2 w_{\mathrm{sq}}$ 蕴含 $|\beta - \beta'| \ll \Delta_l$，故由引理 2.1(1)，$E_{\Delta_l}(\beta) \ll_\varepsilon X^\varepsilon (N^2 + \Delta_l N^{7/2})$。

两能量取几何平均得单 $q$ 计数 $\ll_\varepsilon 2^l X^\varepsilon \frac{N^{3/2}}{q^{1/4}} (1 + \Lambda_0 N)$。乘以 $C_{\mathrm{amp}}/N$ 并对 $2 \le q \le Q_2$ 求和得
$$
\mathcal{A} \cdot N(\mathcal{S}_2) \ll_\varepsilon 2^l X^\varepsilon C_{\mathrm{amp}} N^{1/2} (1 + \Lambda_0 N) Q_2^{3/4}.
$$
在 $N = JK$ 处基准指数为 $6 + \frac{19}{4}\delta$，故 $Q_2 = T^{\frac{4}{3} - \frac{19}{3}\delta - \eta}$ 给出 $T^{7 - \frac{3}{4}\eta + \varepsilon}$。

### 3.3 扇区 $\mathcal{S}_3$：三根乘积小平方自由核 $\operatorname{sqf}(x_1 x_2 x_3) \le Q_3$

对任意平方自由 $q \in [1, Q_3]$ 及三元组 $p_1, p_2, p_3 \le O(N)$ 满足 $\operatorname{sqf}(p_1 p_2 p_3) = q$，按每个素数 $p$ 在 $(v_p(p_1), v_p(p_2), v_p(p_3)) \bmod 2$ 中出现次数（1、2 或 3 次）唯一分解为两两互素平方自由整数 $q_1, q_2, q_3, q_{123}, d_{12}, d_{13}, d_{23}$ 满足 $q_1 q_2 q_3 q_{123} = q$ 及
$$
p_1 = q_1 q_{123} d_{12} d_{13} u_1^2, \qquad p_2 = q_2 q_{123} d_{12} d_{23} u_2^2, \qquad p_3 = q_3 q_{123} d_{13} d_{23} u_3^2.
$$
系数乘积为 $q q_{123}^2 (d_{12} d_{13} d_{23})^2 \ge q (d_{12} d_{13} d_{23})^2$。固定分解（$(q_1,q_2,q_3,q_{123})$ 共 $4^{\omega(q)} \ll_\varepsilon X^\varepsilon$ 种）后，若任一系数超过 $O(N)$ 则无解，否则 $(u_1, u_2, u_3)$ 至多 $O(N^{3/2} / (q^{1/2} d_{12} d_{13} d_{23}))$ 组。对 $d_{12}, d_{13}, d_{23} \le O(N)$ 调和求和得单 $q$ 至多 $\ll_\varepsilon X^\varepsilon N^{3/2} q^{-1/2}$ 个三元组。在 $|\xi| \le c$ 上第四个根数由前三者确定至 $O(1)$ 个。乘以 $C_{\mathrm{amp}}/N$ 并对 $q \le Q_3$ 求和（$\sum q^{-1/2} \ll Q_3^{1/2}$）：
$$
\mathcal{A} \cdot N(\mathcal{S}_3) \ll_\varepsilon X^\varepsilon C_{\mathrm{amp}} N^{1/2} Q_3^{1/2}.
$$
在 $N = JK$ 处基准指数为 $5 + \frac{17}{12}\delta$，故 $Q_3 = T^{4 - \frac{17}{6}\delta - \eta}$ 给出 $T^{7 - \frac{1}{2}\eta + \varepsilon}$。

### 3.4 扇区 $\mathcal{S}_4$：四根乘积小平方自由核 $\operatorname{sqf}(n r s t) \le Q_4$

$q = 1$ 已由 `C3-173` §4 覆盖；取平方自由 $q \in [2, Q_4]$。令 $g = \gcd(\operatorname{sqf}(nr), \operatorname{sqf}(st))$，则存在互素平方自由分解 $q = q_1 q_2$（$\tau(q) \ll_\varepsilon X^\varepsilon$ 种）与平方自由 $g \ge 1$（$\gcd(g,q)=1$）及正整数 $u, v$ 使得
$$
n r = g q_1 u^2, \qquad s t = g q_2 v^2.
$$
若 $g q_1 = 1$ 或 $g q_2 = 1$，则 $nr$ 或 $st$ 为平方，已由 `C3-173` §3 覆盖；故设 $g q_1 \ge 2$ 且 $g q_2 \ge 2$。记 $E_A(N) := (1 + \Lambda_0 \lambda N)^{1/2} (1 + \Lambda_0 \lambda^3 N)^{1/2}$。选定与 $l$ 无关的分割阈值
$$
G_0 := \max\!\left(1,\; \frac{\lambda^{5/6} \Lambda_0^{-1/6} N^{7/6}}{q^{1/4} E_A(N)}\right).
$$

- **区间 A（$1 \le g \le G_0$）**：对每个固定的 $(q_1, q_2, g)$，在近锥平方不等式 $|(\sqrt{n}-\sqrt{r})^2 - (\sqrt{s}+\sqrt{t})^2| \le c_1 \Delta_l \sqrt{S} = c_1 2^l \Lambda_0 \lambda$ 上对 $(n,r) \in \mathcal{P}_{g q_1}(O(N), O(N))$ 与 $(s,t) \in \mathcal{P}_{g q_2}(O(S), O(S))$ 做箱 Cauchy–Schwarz，由引理 2.2 得
  $$
  E(\mathcal{P}_{g q_1}) \ll_\varepsilon X^\varepsilon \frac{N}{\sqrt{g q_1}}(1 + 2^l \Lambda_0 \lambda N), \qquad
  E(\mathcal{P}_{g q_2}) \ll_\varepsilon X^\varepsilon \frac{S}{\sqrt{g q_2}}(1 + 2^l \Lambda_0 \lambda^3 N).
  $$
  取几何平均并对 $g \le G_0$ 求和（$\sum g^{-1/2} \ll G_0^{1/2}$），乘以振幅 $C_{\mathrm{amp}}/N$ 得
  $$
  \mathcal{A} \cdot N_{\le G_0}(q) \ll_\varepsilon 2^l X^\varepsilon \frac{C_{\mathrm{amp}} \lambda}{q^{1/4}} G_0^{1/2} E_A(N).
  $$

- **区间 B（$g > G_0$，二进段 $g \sim G_1 \in (G_0, O(\min(N^2/q_1, S^2/q_2))]$）**：固定 $q_1, q_2$ 与二进 $G_1$。容许正整数对 $(u, v)$ 满足 $u \asymp \frac{N}{\sqrt{G_1 q_1}}$、$v \asymp \frac{S}{\sqrt{G_1 q_2}}$，故总对数 $\ll \frac{N S}{G_1 \sqrt{q}} = \frac{\lambda^2 N^2}{G_1 \sqrt{q}}$（因 $u, v \ge 1$，非空时无需加 $+1$）。对每对 $(u, v)$ 令 $\alpha := 2(u\sqrt{q_1} + v\sqrt{q_2}) > 0$，则因 $S \le N$ 且两项同号，自动有 $\alpha \sqrt{G_1} \asymp N$。由近锥恒等式
  $$
  (\sqrt{n}-\sqrt{r})^2 - (\sqrt{s}+\sqrt{t})^2 = (n + r - s - t) - 2(u\sqrt{q_1} + v\sqrt{q_2})\sqrt{g},
  $$
  得 $\|\alpha \sqrt{g}\| \le \delta_0 := c_1 \Delta_l \sqrt{S} = c_1 2^l \Lambda_0 \lambda \le 1/8$（在 $|\xi| \le c$ 上自动成立，因 $\Delta_l \sqrt{S} \ll \lambda = T^{-\delta} = o(1)$）。应用引理 2.3，每个 $(u, v)$ 对应满足条件的 $g \sim G_1$ 至多
  $$
  \ll \delta_0 G_1 + G_1^{1/2} \left(\frac{N}{\delta_0}\right)^{1/6} + G_1 \left(\frac{N}{\delta_0}\right)^{-1/6}
  $$
  个；而每个 $(q_1, q_2, u, v, g)$ 通过因子分解 $nr = g q_1 u^2$ 与 $st = g q_2 v^2$ 至多给出 $O_\varepsilon(X^\varepsilon)$ 个 $(n, r, s, t)$。乘以 $\frac{\lambda^2 N^2}{G_1 \sqrt{q}}$ 与振幅 $C_{\mathrm{amp}}/N$，再对 $O(\log X)$ 个二进 $G_1 > G_0$ 求和，注意到 $\delta_0 \propto 2^l$（各幂次增长不超过 $2^l$）：
  $$
  \mathcal{A} \cdot N_{> G_0}(q) \ll_\varepsilon 2^l X^\varepsilon \frac{C_{\mathrm{amp}} \lambda^2 N}{\sqrt{q}}
  \left(\Lambda_0 \lambda + \frac{N^{1/6}(\Lambda_0 \lambda)^{-1/6}}{G_0^{1/2}} + (\Lambda_0 \lambda)^{1/6} N^{-1/6}\right).
  $$

合并区间 A 与 B：
- 当 $G_0$ 取第二项时，区间 A 与区间 B 第二项平衡于
  $$
  \frac{C_{\mathrm{amp}} \lambda^{17/12} \Lambda_0^{-1/12}}{q^{3/8}} N^{7/12} E_A(N)^{1/2}
  $$
  （当 $G_0 = 1$ 时区间 A 退化为 $\frac{C_{\mathrm{amp}}\lambda}{q^{1/4}} E_A(N)$，区间 B 第二项严格更小）。
- 全部项对 $N$ 严格递增。在 $N = JK$ 处，$\Lambda_0 \lambda^3 N = T^{1+\delta/3} \gg 1$，故 $E_A(JK) \asymp \Lambda_0 \lambda^2 N = T^{1+4\delta/3}$。对 $2 \le q \le Q_4$ 求和得四个精确分支界（见 [verify_antigravity_r5.py](verify_antigravity_r5.py)）：
  - 平衡主项（$\sum q^{-3/8} \ll Q_4^{5/8}$）：$T^{\frac{73}{12} + \frac{25}{36}\delta} Q_4^{5/8} < T^7 \iff \log_T Q_4 < \frac{22}{15} - \frac{10}{9}\delta$；
  - B 第一项（$\sum q^{-1/2} \ll Q_4^{1/2}$）：$T^{4 + \frac{5}{6}\delta} Q_4^{1/2}$（容许至 $T^{6 - \frac{5}{3}\delta}$）；
  - B 第三项（$\sum q^{-1/2} \ll Q_4^{1/2}$）：$T^{\frac{35}{6} + \frac{1}{9}\delta} Q_4^{1/2}$（容许至 $T^{\frac{7}{3} - \frac{2}{9}\delta}$）；
  - $G_0 = 1$ 分支（$\sum q^{-1/4} \ll Q_4^{3/4}$）：$T^{4 + \frac{5}{6}\delta} Q_4^{3/4}$（容许至 $T^{4 - \frac{10}{9}\delta}$）。

故取 $Q_4 = T^{\frac{22}{15} - \frac{10}{9}\delta - \eta}$ 时，总贡献 $\ll_\varepsilon 2^l T^{7 - \frac{5}{8}\eta + \varepsilon}$。

*(注：若仅用初等区间计数 $\#\{g \sim G_1 : \|\alpha\sqrt{g}\| \le \delta_0\} \ll N + \delta_0 G_1$ 而完全不用指数和，同法仍可得 $Q_4 = T^{1 - O(\delta) - \eta}$；用二阶 van der Corput + Kusmin–Landau 得 $T^{5/4 - O(\delta) - \eta}$；上述自包含三阶 Weyl–van der Corput 进一步提升至 $T^{22/15 - 10\delta/9 - \eta}$。)*

### 3.5 扇区 $\mathcal{S}_5$ 与 $\mathcal{S}_6$：三元与四元大公因子

- **三元大公因子（$\mathcal{S}_5$）**：固定 $g \ge G_3$（且 $g \le O(N)$，否则为空）整除 $\{n, r, s, t\}$ 中某三个。直接应用引理 2.1(2)（$g_1 = g_2 = g_3 = g, g_4 = 1, w = \Delta_l$）：
  $$
  \#\{g \mid x_1, x_2, x_3\} \ll_\varepsilon X^\varepsilon \left(\frac{N^2}{g^2} + \frac{\Delta_l N^{7/2}}{g^4}\right)^{3/4} \left(N^2 + \Delta_l N^{7/2}\right)^{1/4}
  \ll_\varepsilon 2^l X^\varepsilon \left(\frac{N^2}{g^{3/2}} + \frac{\Delta^{1/4} N^{19/8}}{g^{3/2}} + \frac{\Delta^{3/4} N^{25/8}}{g^3} + \frac{\Delta N^{7/2}}{g^3}\right).
  $$
  对 $g \ge G_3$ 求和（$\sum g^{-3/2} \ll G_3^{-1/2}$，$\sum g^{-3} \ll G_3^{-2}$）并乘以 $C_{\mathrm{amp}}/N$，四项均对 $N$ 严格递增；在 $N = JK$ 处四项指数分别为：
  - $7 + \frac{7}{3}\delta - \frac{1}{2}\log_T G_3$，
  - $\frac{29}{4} + \frac{19}{6}\delta - \frac{1}{2}\log_T G_3$（最紧项：要求 $\log_T G_3 > \frac{1}{2} + \frac{19}{3}\delta$），
  - $\frac{31}{4} + \frac{29}{6}\delta - 2\log_T G_3$（要求 $\log_T G_3 > \frac{3}{8} + \frac{29}{12}\delta$），
  - $8 + \frac{17}{3}\delta - 2\log_T G_3$（要求 $\log_T G_3 > \frac{1}{2} + \frac{17}{6}\delta$）。
  故 $G_3 = T^{\frac{1}{2} + \frac{19}{3}\delta + \eta}$ 使全部四项 $\le T^{7 - \frac{1}{2}\eta + \varepsilon}$。

- **四元大公因子（$\mathcal{S}_6$）**：固定 $g \ge G_4$ 整除 $n,r,s,t$，由引理 2.1(2)（$g_1=g_2=g_3=g_4=g$）得 $\ll_\varepsilon 2^l X^\varepsilon (N^2/g^2 + \Delta N^{7/2}/g^4)$。对 $g \ge G_4$ 求和并乘以 $C_{\mathrm{amp}}/N$，在 $N = JK$ 处得 $T^{7 + \frac{7}{3}\delta} G_4^{-1} + T^{8 + \frac{17}{3}\delta} G_4^{-3}$。对 $0 < \delta \le 1/100$，第二项更紧，取 $G_4 = T^{\frac{1}{3} + \frac{17}{9}\delta + \eta}$ 给出 $\ll_\varepsilon 2^l T^{7 - 3\eta + \varepsilon}$（首项亦 $< T^{20/3 + 5\delta/9}$）。

对所有 $l \ge 0$ 乘以径向 Schwartz 权重 $2^{-Dl}$（取 $D \ge 2$）求和，再对 $O(\log X)$ 个二进 $N$ 求和并吸收对数进 $T^\varepsilon$，主定理全部六个扇区证毕。$\square$

---

## 4. 尺度、退化与复现检验

- **精确有理检验**：[verify_antigravity_r5.py](verify_antigravity_r5.py) Check 1 用 Python `fractions.Fraction` 精确验证全部 6 个扇区的精确 $\delta$-仿射阈值、全部次要分支的严格支配关系、以及 $\Delta N < 0$ 与 $\Lambda_0 \lambda^3 N > 0$ 在 $\delta \in (0, 1/100]$ 上的符号；Check 3 对 Fejér 核下界及三阶指数和界进行了有限检验（`FINITE-CHECK`）。
- **退化边界检查**：
  - 所有上界均包含 $N \in [K, JK]$ 全二进区间（不仅限于 $N = JK$），且逐项验证对 $N$ 严格递增。
  - $q = 1$ 及 $g q_i = 1$ 退化情形已无缝衔接 `C3-173`（不会发生 $\sqrt{q} \in \mathbb{Q}$ 导致 Pell 方程退化的问题）。
  - $G_0 = 1$ 截断、$G_1 < (hN)^{1/3}$ 截断、$g > O(N)$ 空集情形、$d\sqrt{q} N \Delta_l < 1$ 空集情形均已显式处理。

---

## 5. 参考文献与新旧边界

- **已有边界**：`C3-171` 建立了 $X=T^{21}$ 相邻平衡射线的精确带符号对偶近锥归约（无符号 Robert–Sargos 界为 $T^8$，距目标 $T^7$ 差 $T^1$）；`C3-173` 移除了全部代数依赖平方类（即 $\mathcal{S}_1, \mathcal{S}_2, \mathcal{S}_3, \mathcal{S}_4$ 中 $q=1$ 的精确平方情形）。
- **本稿新增**：将绝对剪枝从 $q = 1$ 严格推进至四个幂次级小平方自由核窗口（$Q_1 \approx T^{2/3}$、$Q_2 \approx T^{4/3}$、$Q_3 \approx T^4$、$Q_4 \approx T^{22/15}$）及三元/四元大公因子扇区（$G_3 \approx T^{1/2}$、$G_4 \approx T^{1/3}$），仅使用 `C3-173` 已依赖的 Robert–Sargos (2006) Theorem 2 与经典 van der Corput 二阶导数定理（Graham–Kolesnik Theorem 2.2）。
- **最小剩余缺口与下一步**：
  1. 剩余主区为：四个根数均无大平方因子、任两根乘积核 $> T^{4/3}$、任三根乘积核 $> T^4$、四根乘积核 $> T^{22/15}$、任三根公因子 $< T^{1/2}$ 的泛型近锥四元组。
  2. 对该泛型区，无符号四元组总数真实为 $\asymp N^3/A$（体积下界即达 $T^8$），故任何关闭剩余 $T^1$ 缺口的论证**必须**利用径向核 $\sin(2\pi(x\xi - j\psi_*/x))$ 的**真实带符号抵消**或 $n=jk$ 的双线性算术相干性。
  3. 亦值得独立检验：是否存在针对 $D_{\mathrm{signed}}$ 仅保留双线性 $n=jk$ 或四根近锥分布的松弛模型反例，以界定必须利用的算术信息。
