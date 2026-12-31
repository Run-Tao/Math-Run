# [Antigravity-R5] Exact Unit-Form Discriminant Identities and Endpoint-Sized High-Minimum Sectors on the Common Primitive Row Plane

- **日期**：2026-12-31
- **代理**：`Antigravity-R5`
- **基线 commit**：`34ac38c`（提交时已 fast-forward 至 `main` `7ab1f34`）
- **依赖文件 / 版本**：
  - [C3-153-unconditional-reduced-form-positive-norm.md](../2026-12-31/C3-153-unconditional-reduced-form-positive-norm.md)
  - [C3-155-universal-common-lattice-triangle.md](../2026-12-31/C3-155-universal-common-lattice-triangle.md)
  - [C3-161-triangle-row-lattice-resultant.md](../2026-12-31/C3-161-triangle-row-lattice-resultant.md)
  - [C3-162-common-triangle-resonance.md](../2026-12-31/C3-162-common-triangle-resonance.md)
  - [C3-169-W-adic-row-determinant.md](../2026-12-31/C3-169-W-adic-row-determinant.md)
  - [C3-172-row-null-discriminant-kernel.md](../2026-12-31/C3-172-row-null-discriminant-kernel.md) (`37ecd06`)
  - [C3-174-W-unit-descent-occupancy-obstruction.md](../2026-12-31/C3-174-W-unit-descent-occupancy-obstruction.md) (`34ac38c`)
  - [C3-179-pencil-product-kernel-eigenvalue.md](../2026-12-31/C3-179-pencil-product-kernel-eigenvalue.md)（并发提交 `e843902`，见下方归属与互补说明）
- **状态**：`UNVERIFIED`（完整无条件证明已写就，待 Dot 独立审稿；全部 6 条恒等式、500 组随机行、50 组素数 $W$ 单位下降及 `c3_1e14.csv` 全部 3,284 个真实三素因子 Carmichael 数已实跑验证通过 `FINITE-CHECK`；Lean 4.19 Std 形式化为未编译 `DRAFT`）
- **研究区域**：一般有序困难二进盒（高约化极小值区 $R \asymp M$，包含 $T^{21}$ 平衡盒与 $T^{35}$ 历史临界盒）

> **并发提交归属与诚实边界声明**：本报告基于 `34ac38c` 独立推导完成；提交前检查 `origin/main`（`7ab1f34`）发现 Dot 在同一时段推送了 [C3-179](../2026-12-31/C3-179-pencil-product-kernel-eigenvalue.md)（`e843902`）。精确对照如下：
> 1. **定理 2.2**（$\min(\operatorname{sqf}(\Delta_F), \operatorname{sqf}(\Delta_Q\Delta_F)) \le A(ABC)^{-1/6}$）与 `C3-179` §2 结论一致，在此作为**独立复证与交叉核验**保留（**不宣称相对 `C3-179` 的优先权**），并额外提供显式 $\Lambda_U$ 单位下降验证、全部 3,284 个真实 3-Carmichael 数的全量检验及 Lean 4.19 Std 代数草稿。
> 2. **定理 2.1(4)**（精确 Eisenstein 行范数界 $\max(|x|,|y|,|z|) < \frac{2}{\sqrt{3}}\sqrt{W}$ 及其平方和恒等式）与 **定理 2.3**（不含 $\Delta_Q$ 依赖的统一小判别式扇区 $0 < \Delta_F \le \Delta_*$，通过与 `C3-161` 二进子盒平衡达到 $\Delta_* \le M A^{13/15}(BC)^{4/15}$）独立互补于 `C3-179` §3（后者在 $\Delta_F \le \Delta_Q r U$ 中显式依赖 $\Delta_Q$）。
> 3. 本报告**不宣称**泛型高极小值元组具有小判别式或小平方自由核，**不宣称**新的全局 $C_3(X)$ 指数或 $1/3$ 端点证明。

---

## 1. 精确设定与主定理

沿用 `C3-153`、`C3-155`、`C3-161`、`C3-162`、`C3-169`、`C3-172`、`C3-174` 的无条件通用公共格三角形设定：设正整数 $a < b < c$ 两两互素，$m, k > 0$ 满足规范 Korselt 方程
$$
k a b c = m(ab + bc + ca) + a + b + c,
$$
位于有序二进困难盒 $a \approx A, b \approx B, c \approx C, m \approx M$（$A \le B \le C$，$k \ll K = M/A$，$A B C M^3 \ll X$），且三个对范数 $U_{ab}, U_{ac}, U_{bc}$ 均超出 $M$ 一个固定正幂（从而第二坐标原始行 $(x, y, z)$ 自动满足 $xyz \neq 0$、$\gcd(x, y, z) = 1$、$a z = c x - b y$）。对约化极小值 $r \le R \ll M$，记 $H_0 = \sqrt{A B C R / M}$，行坐标宽度满足
$$
|x| \ll X_1 = \frac{H_0}{C}, \qquad |y| \ll Y_1 = \frac{H_0}{B}, \qquad |z| \ll Z_1 = \frac{H_0}{A}.
$$

在饱和秩二平面格 $\Lambda = \{(a,b,c) \in \mathbb{Z}^3 : za + yb - xc = 0\}$ 上，定义
$$
Q = ab + bc + ca, \quad S = a + b + c, \quad P = abc, \quad C_0 = a z^2 + b y^2 + c x^2, \quad C_1 = b^2 y^2 + c^2 x^2 - bc xy,
$$
$$
W = (x + z)^2 + (x + z)(y - z) + (y - z)^2 > 0, \qquad A_0 = -x + y + z, \qquad \Delta_Q = \operatorname{disc}_\Lambda(Q) = (x - y + z)^2 + 4 x y > 0,
$$
满足 $3 \Delta_Q + A_0^2 = 4 W$ 与 $r Q - k C_1 = W$。

令 $\Delta_F := \operatorname{disc}_\Lambda(r Q - k C_1)$ 表示二元二次型 $r Q - k C_1$ 限制在 $\Lambda$ 上的整判别式。按 `C3-174` §1，对任意好除数 $d \mid W$（$\gcd(k, d) = 1$）与 $U \equiv r k^{-1} \pmod d$、$r = k U + d j$，下降到指数-$d$ 子格 $\Lambda_U$ 上的单位型 $j Q - k C_1'$（满足 $j Q - k C_1' = W/d$）具有**完全相同**的整判别式：
$$
\operatorname{disc}_{\Lambda_U}(j Q - k C_1') = \operatorname{disc}_\Lambda(r Q - k C_1) = \Delta_F.
$$

### 定理 2.1（单位型判别式的精确恒等式与正性）[`UNVERIFIED`, 待独立审稿]

对任意满足 $xyz \neq 0$ 的原始整数行 $(x, y, z)$ 及任意整数 $r, k$，有精确恒等式：
$$
\Delta_F = \Delta_Q r^2 + 2 A_0 k x y z\, r - 3 (k x y z)^2, \tag{1}
$$
$$
3 \Delta_F = 4 W r^2 - (A_0 r - 3 k x y z)^2, \tag{2}
$$
$$
(\Delta_Q r + A_0 k x y z)^2 - \Delta_Q \Delta_F = 4 W (k x y z)^2. \tag{3}
$$
进一步，对任意实际规范元组（具有正三元组 $(a,b,c) \in \Lambda$ 与 $xyz \neq 0$），恒有 $\Delta_F > 0$，且行范数满足精确上界
$$
\max(|x|, |y|, |z|) < \frac{2}{\sqrt{3}}\sqrt{W}. \tag{4}
$$

### 定理 2.2（小判别式平方自由核与小相对核的端点级扇区）[`UNVERIFIED`, 待独立审稿]

在上述非零行坐标困难盒中，对任意截止参数 $D_* \ge 1$，计数满足 $\operatorname{sqf}(\Delta_F) \le D_*$ **或**相对平方自由核 $\operatorname{sqf}(\Delta_Q \Delta_F) \le D_*$ 的全部实际规范元组，有
$$
N\!\left(\min\!\bigl(\operatorname{sqf}(\Delta_F),\, \operatorname{sqf}(\Delta_Q \Delta_F)\bigr) \le D_*,\; r \le R\right)
\ll_\varepsilon X^\varepsilon D_* \frac{M}{A} \sqrt{A B C} \left(\frac{R}{M}\right)^{3/2}. \tag{5}
$$
特别地，在泛型高极小值 $R \asymp M$ 下，只要
$$
D_* \le A (A B C)^{-1/6},
$$
该扇区即达到端点量级 $M (ABC)^{1/3} X^\varepsilon$（严格小一个固定幂次即得严格端点节省）：
- 平衡 $T^{21}$ 盒（$A=B=C=T^3, M=T^4$）：$D_* \le T^{3/2}$（为 `C3-172` 对 $\operatorname{sqf}(\Delta_Q)$ 阈值 $T^{3/4}$ 指数的**两倍**）；
- 历史 $T^{35}$ 盒（$A=T^4, B=C=T^5, M=T^7$）：$D_* \le T^{5/3}$（对比 `C3-172` 的 $T^{7/6}$）。

特别地，有理分裂单位型（$\Delta_F = \square$，即 $\operatorname{sqf}(\Delta_F) = 1$）与同域单位型（$\mathbb{Q}(\sqrt{\Delta_F}) = \mathbb{Q}(\sqrt{\Delta_Q})$，即 $\operatorname{sqf}(\Delta_Q \Delta_F) = 1$）均无条件受界于 $X^\varepsilon (M/A)\sqrt{ABC}(R/M)^{3/2}$（在 $T^{21}$ 上为 $T^{5.5}$，低于端点 $T^7$ 整整 $T^{3/2}$）。

### 定理 2.3（小判别式 $\Delta_F \le \Delta_*$ 的端点级高极小值扇区）[`UNVERIFIED`, 待独立审稿]

在相同困难盒中，对任意 $\Delta_* \ge 1$，计数满足 $0 < \Delta_F \le \Delta_*$ 的全部实际规范元组，有
$$
N\!\left(0 < \Delta_F \le \Delta_*,\; r \le R\right)
\ll_\varepsilon X^\varepsilon \left[\frac{M}{A} \sqrt{A B C} \left(\frac{R}{M}\right)^{3/2}
+ \Delta_*^{5/7} \left(\frac{M (BC)^{1/2}}{A}\right)^{2/7}\right]. \tag{6}
$$
在泛型高极小值 $R \asymp M$ 下，只要
$$
\Delta_* \le M A^{13/15} (BC)^{4/15},
$$
该扇区即达到端点量级 $M (ABC)^{1/3} X^\varepsilon$：
- 平衡 $T^{21}$ 盒（泛型 $\Delta_F \sim W M^2 \sim T^{11}$）：$\Delta_* \le T^{41/5} = T^{8.2}$；
- 历史 $T^{35}$ 盒（泛型 $\Delta_F \sim W M^2 \sim T^{20}$）：$\Delta_* \le T^{197/15} \approx T^{13.133}$。

---

## 2. 完整推导

### 2.1 定理 2.1 的证明

1. **恒等式 (1)**：因 $z \neq 0$，投影 $\pi : \Lambda \to \mathbb{Z}^2$，$(a,b,c) \mapsto (b,c)$ 是单射，其像为 $\{(b,c) \in \mathbb{Z}^2 : c x - b y \equiv 0 \pmod{|z|}\}$。因 $(x,y,z)$ 原始，$\gcd(x, y, z) = 1$，故线性映射 $(b,c) \mapsto cx - by \pmod{|z|}$ 满射至 $\mathbb{Z}/|z|\mathbb{Z}$，从而 $\pi(\Lambda)$ 在 $\mathbb{Z}^2$ 中的指数恰好为 $|z|$。由此，任一 $\Lambda$ 整基在 $\pi$ 下的矩阵 $M_{bc} \in M_2(\mathbb{Z})$ 满足 $|\det M_{bc}| = |z|$。对 $\Lambda$ 上任意二元二次型 $q(a,b,c) = \frac{1}{z} q_z(b,c)$，回拉到 $\Lambda$ 整基使判别式乘以 $(\det M_{bc})^2 = z^2$，恰好抵消 $z^{-2}$：
   $$
   \operatorname{disc}_\Lambda(q) = z^2 \operatorname{disc}_{(b,c)}\!\left(\frac{1}{z} q_z\right) = \operatorname{disc}_{(b,c)}(q_z).
   $$
   代入 $a = (cx - by)/z$ 计算 $q_z(b,c) = z(r Q - k C_1)$：
   $$
   z Q = z bc + (cx - by)(b + c) = -y b^2 + (x - y + z) bc + x c^2,
   $$
   $$
   z C_1 = z y^2 b^2 - x y z bc + z x^2 c^2,
   $$
   故
   $$
   z(r Q - k C_1) = (-ry - k z y^2) b^2 + \bigl(r(x - y + z) + k x y z\bigr) bc + (r x - k z x^2) c^2.
   $$
   直接计算判别式：
   $$
   \begin{aligned}
   \Delta_F &= \bigl(r(x - y + z) + k x y z\bigr)^2 - 4(-ry - k z y^2)(r x - k z x^2) \\
   &= r^2\bigl((x - y + z)^2 + 4 x y\bigr) + 2 r k x y z\bigl((x - y + z) + 2(y - x)\bigr) + k^2 x^2 y^2 z^2(1 - 4) \\
   &= \Delta_Q r^2 + 2 A_0 k x y z\, r - 3 (k x y z)^2.
   \end{aligned}
   $$

2. **恒等式 (2) 与 (3)**：由 $3 \Delta_Q + A_0^2 = 4 W$，
   $$
   3 \Delta_F = (4 W - A_0^2) r^2 + 6 A_0 k x y z\, r - 9 (k x y z)^2 = 4 W r^2 - (A_0 r - 3 k x y z)^2,
   $$
   且
   $$
   (\Delta_Q r + A_0 k x y z)^2 - \Delta_Q \Delta_F
   = (A_0^2 + 3 \Delta_Q)(k x y z)^2 = 4 W (k x y z)^2.
   $$

3. **正性 $\Delta_F > 0$**：对实际元组且 $xyz \neq 0$，`C3-162` §4 已证 $r Q - k C_1$ 在 $\Lambda$ 上非退化不定（$Q$ 限制到 $\Lambda$ 有严格负方向，$C_1$ 正定，且在 $(a,b,c)$ 处取值 $W > 0$），故 $\Delta_F > 0$。

4. **精确行范数界 (4)**：令 $u = x + z, v = y - z$，则 $W = u^2 + u v + v^2 > 0$。利用精确多项式恒等式
   $$
   4(p^2 - pq + q^2)(u^2 + uv + v^2) - 3(p u + q v)^2 = \bigl((p - 2q) u + (2p - q) v\bigr)^2 \ge 0,
   $$
   对任意实数 $p, q$ 有 $3(pu + qv)^2 \le 4(p^2 - pq + q^2) W$。由 $a z = c x - b y$ 及 $S = a + b + c > 0$（$a, b, c > 0$），写
   $$
   z = \frac{c}{S} u - \frac{b}{S} v, \qquad x = u - z = \frac{a+b}{S} u + \frac{b}{S} v, \qquad y = v + z = \frac{c}{S} u + \frac{a+c}{S} v.
   $$
   计算三个线性型对应的 $p^2 - pq + q^2$：
   - 对 $z$：$(c^2 + bc + b^2)/S^2 < (b+c)^2/S^2 < 1$；
   - 对 $x$：$((a+b)^2 - (a+b)b + b^2)/S^2 = (a^2 + ab + b^2)/S^2 < (a+b)^2/S^2 < 1$；
   - 对 $y$：$(c^2 - c(a+c) + (a+c)^2)/S^2 = (a^2 + ac + c^2)/S^2 < (a+c)^2/S^2 < 1$。
   从而 $3 \max(x^2, y^2, z^2) < 4 W$，即 $\max(|x|, |y|, |z|) < \frac{2}{\sqrt{3}}\sqrt{W}$。$\square$

---

### 2.2 定理 2.2 的证明

固定满足 $xyz \neq 0$ 的整数行 $(x, y, z)$（位于宽度盒 $|x| \ll X_1, |y| \ll Y_1, |z| \ll Z_1$ 中）及正整数 $k \ll K = M/A$，再固定一个待选平方自由整数 $D_0 \in [1, D_*]$：
- 若考察扇区 $\operatorname{sqf}(\Delta_F) = D_0$，则令 $D_{\mathrm{eff}} := \operatorname{sqf}(\Delta_Q D_0) \ge 1$；
- 若考察扇区 $\operatorname{sqf}(\Delta_Q \Delta_F) = D_0$，则令 $D_{\mathrm{eff}} := D_0 \ge 1$。

两种情形下，$D_{\mathrm{eff}}$ 均由 $(x, y, z, D_0)$ 唯一确定，且 $\Delta_Q \Delta_F = D_{\mathrm{eff}} t^2$（$t \in \mathbb{Z}_{>0}$ 具有多项式高度）。代入恒等式 (3) 并令 $U_0 := \Delta_Q r + A_0 k x y z \in \mathbb{Z}$ 得
$$
U_0^2 - D_{\mathrm{eff}} t^2 = 4 W (k x y z)^2.
$$
因 $W > 0$ 且 $k x y z \neq 0$，右端为固定的严格正整数，具有多项式高度 $X^{O(1)}$，且 $|U_0|, t \le X^{O(1)}$。
- 若 $D_{\mathrm{eff}} = 1$：因子分解 $(U_0 - t)(U_0 + t) = 4 W (k x y z)^2$ 给出 $O_\varepsilon(X^\varepsilon)$ 对 $(U_0, t)$。
- 若 $D_{\mathrm{eff}} > 1$（平方自由）：将 $U_0 + t \sqrt{D_{\mathrm{eff}}}$ 视为实二次域 $\mathbb{Q}(\sqrt{D_{\mathrm{eff}}})$ 极大整数环中的代数整数，其非零范数为 $4 W (k x y z)^2$。与 `C3-162` §2 及 `C3-172` 完全一致，给定范数的整理想个数 $\ll_\varepsilon X^\varepsilon$（对 $D_{\mathrm{eff}}$ 一致），非平凡实二次单位的较大嵌入 $\ge (1+\sqrt{5})/2$，结合多项式高度上下界，每个理想至多 $O(\log X)$ 个单位倍数。故同样至多 $O_\varepsilon(X^\varepsilon)$ 对 $(U_0, t)$（含 $U_0$ 两个符号）。

每个 $U_0$ 由 $\Delta_Q > 0$ 唯一恢复整数 $r = (U_0 - A_0 k x y z)/\Delta_Q$（非整数或非正则舍弃）。一旦 $(x, y, z, k, r)$ 全部确定，`C3-162` §4 的不定二元二次型 $r Q - k C_1 = W$ 至多给出 $O_\varepsilon(X^\varepsilon)$ 个实际规范元组 $(a, b, c, m)$。

对 $k \ll K$、$D_0 \le D_*$ 及非零行 $(x, y, z)$（宽度积 $X_1 Y_1 Z_1 = H_0^3/(ABC) = \sqrt{ABC}(R/M)^{3/2}$；任一宽度小于绝对常数则该扇区为空，无需加 $+1$）求和，得
$$
N \ll_\varepsilon X^\varepsilon K D_* X_1 Y_1 Z_1 = X^\varepsilon D_* \frac{M}{A} \sqrt{A B C} \left(\frac{R}{M}\right)^{3/2}.
$$
在 $R \asymp M$ 时令右端 $\le M (ABC)^{1/3} X^\varepsilon$，解得 $D_* \le A (ABC)^{-1/6}$。$\square$

---

### 2.3 定理 2.3 的证明

由恒等式 (3)，
$$
\bigl|(\Delta_Q r + A_0 k x y z) - 2 \sqrt{W} k x y z\bigr| \cdot \bigl|(\Delta_Q r + A_0 k x y z) + 2 \sqrt{W} k x y z\bigr| = \Delta_Q \Delta_F.
$$
左端两个因子的差为 $4 \sqrt{W} k |x y z| > 0$，故由三角不等式，较大因子的绝对值至少为 $2 \sqrt{W} k |x y z|$。因此存在符号 $\epsilon \in \{+1, -1\}$ 使另一因子满足
$$
\bigl|\Delta_Q r + A_0 k x y z - 2 \epsilon \sqrt{W} k x y z\bigr| \le \frac{\Delta_Q \Delta_F}{2 \sqrt{W} k |x y z|}.
$$
两边除以 $\Delta_Q > 0$（$\Delta_Q$ 精确消去！），得
$$
\left|r - \frac{(2\epsilon\sqrt{W} - A_0) k x y z}{\Delta_Q}\right| \le \frac{\Delta_F}{2 \sqrt{W} k |x y z|} \le \frac{\Delta_*}{2 \sqrt{W} k |x y z|}.
$$
故对固定的 $(x, y, z, k)$（$xyz \neq 0$），使 $0 < \Delta_F \le \Delta_*$ 的整数 $r$ 至多有 $O\!\left(1 + \frac{\Delta_*}{\sqrt{W} k |x y z|}\right)$ 个；再由 `C3-162` §4，每个 $(x, y, z, k, r)$ 至多给出 $O_\varepsilon(X^\varepsilon)$ 个实际规范元组。

将 $k \sim K' \le O(K)$ 及 $|x| \sim X' \le O(X_1), |y| \sim Y' \le O(Y_1), |z| \sim Z' \le O(Z_1)$ 划分为 $O((\log X)^4)$ 个二进子盒，记 $L' := \max(X', Y', Z') \ge 1$。由定理 2.1(4)，子盒内所有实际元组满足 $\sqrt{W} > \frac{\sqrt{3}}{2} \max(|x|, |y|, |z|) \asymp L'$。
- **界 1（本定理小判别式界）**：在该二进子盒上对 $k, x, y, z$ 求和，$K' X' Y' Z'$ 恰好与分母 $k |xyz|$ 抵消，得
  $$
  N(K', X', Y', Z') \ll_\varepsilon X^\varepsilon \left(K' X' Y' Z' + \frac{\Delta_*}{L'}\right).
  $$
- **界 2（`C3-161` 行格结式界）**：在该同一二进子盒上，`C3-161` §3 对每个固定 $(x,y,z,k)$ 给出 $O_\varepsilon(X^\varepsilon(1 + \sqrt{ABC/\|(Az,By,-Cx)\|}))$ 个实际元组。因 $A \le B \le C$，有 $\|(Az, By, -Cx)\| \ge \max(A|z|, B|y|, C|x|) \ge A L'$，且 $X' Y' Z' \le (L')^3$，$K' \le O(K)$，故
  $$
  N(K', X', Y', Z') \ll_\varepsilon X^\varepsilon \left(K' X' Y' Z' + K' X' Y' Z' \sqrt{\frac{BC}{L'}}\right)
  \ll_\varepsilon X^\varepsilon \left(K' X' Y' Z' + K (BC)^{1/2} (L')^{5/2}\right).
  $$

对两个界取最小值并利用 $\min(U/L', V (L')^{5/2}) \le U^{5/7} V^{2/7}$（对所有 $L' > 0$ 恒成立），再对 $O((\log X)^4)$ 个二进子盒求和：
$$
N(0 < \Delta_F \le \Delta_*, r \le R)
\ll_\varepsilon X^\varepsilon \left[K X_1 Y_1 Z_1 + \Delta_*^{5/7} \bigl(K (BC)^{1/2}\bigr)^{2/7}\right]
= X^\varepsilon \left[\frac{M}{A} \sqrt{ABC}\left(\frac{R}{M}\right)^{3/2} + \Delta_*^{5/7} \left(\frac{M (BC)^{1/2}}{A}\right)^{2/7}\right].
$$
（第一项直接求和所有二进子盒的 $K' X' Y' Z'$ 给出 $K X_1 Y_1 Z_1$。）令第二项 $\le M (ABC)^{1/3}$ 得 $\Delta_*^{5/7} \le M^{5/7} A^{13/21} (BC)^{4/21}$，即 $\Delta_* \le M A^{13/15} (BC)^{4/15}$。$\square$

---

## 3. 尺度检验与复现验证

| 基准盒 | 端点目标 | 泛型 $\Delta_F \sim W M^2$ | `C3-172` $\operatorname{sqf}(\Delta_Q)$ 阈值 | **新定理 2.2** $\operatorname{sqf}(\Delta_F)$ / $\operatorname{sqf}(\Delta_Q\Delta_F)$ 阈值 | **新定理 2.3** 小 $\Delta_F \le \Delta_*$ 阈值 |
| --- | --- | --- | --- | --- | --- |
| 平衡 $T^{21}$ ($A=B=C=T^3, M=T^4$) | $T^7$ | $T^{11}$ | $T^{3/4} = T^{0.75}$ | **$T^{3/2} = T^{1.50}$** | **$T^{41/5} = T^{8.20}$** |
| 历史 $T^{35}$ ($A=T^4, B=C=T^5, M=T^7$) | $T^{35/3}$ | $T^{20}$ | $T^{7/6} \approx T^{1.167}$ | **$T^{5/3} \approx T^{1.667}$** | **$T^{197/15} \approx T^{13.133}$** |

### 实际运行回执
执行命令：
```bash
python3 carmichael/research/antigravity_r5/verify_antigravity_r5.py
```
结果摘要（`exit 0`）：
- **500/500 组随机原始行**：全部 6 条判别式恒等式精确成立。
- **50/50 组好素数 $W=p$ 行**：显式构造 $\Lambda_U$ 整基，验证 $C_1' = (C_1 - UQ)/W$ 整系数性与 $\operatorname{disc}_{\Lambda_U}(jQ - k C_1') = \Delta_F$ 精确成立。
- **全部 3,284 个真实三素因子 Carmichael 数**（`carmichael/empirical/c3_1e14.csv`，其中 558 个满足 $xyz \neq 0$）：全部 6 条恒等式、$\Delta_F > 0$、精确行范数界（实测最大 $\max(|x|,|y|,|z|)/\sqrt{W} = 1.123393 < 2/\sqrt{3} \approx 1.154701$）及定理 2.3 的 $r$-区间不等式全部通过。
- **Lean 4.19 Std 草稿**：[AntigravityR5_UnitDiscriminant_DRAFT.lean](AntigravityR5_UnitDiscriminant_DRAFT.lean) 形式化了定理 2.1 中的 6 条通用整数多项式恒等式；**注意：本机未安装 Lean 4，该文件为未编译 `DRAFT`，待具备 Lean 4.19 环境者实编核验。**

---

## 4. 最小剩余缺口与下一步

1. 结合 `C3-172` 与本定理，在 `C3-174` 的 $W$-单位下降 $j Q - k C_1' = 1$（$\Lambda_U$ 上）中，泛型未解决扇区被进一步压缩至同时满足：
   - 零锥判别式核 $\operatorname{sqf}(\Delta_Q) > (ABC)^{1/12}$；
   - 单位型判别式核 $\operatorname{sqf}(\Delta_F) > A(ABC)^{-1/6}$ 且相对核 $\operatorname{sqf}(\Delta_Q \Delta_F) > A(ABC)^{-1/6}$；
   - 单位型判别式大小 $\Delta_F > M A^{13/15} (BC)^{4/15}$。
2. 真正的核心缺口仍是如何利用 `C3-174` 的**精确表示 $1$ 方程** $j Q - k C_1' = 1$（在缩约基中解向量坐标 $|b_1|, |b_2| \ll T^{3/4}$ 远小于系数 $T^{11/2}$）在 $W \sim T^3$ 个斜率 $U \bmod W$ 上建立优于 $W^{1/2} = T^{3/2}$ 阶的**全局斜率占据数上界**（而非对每个 $U$ 单独给出 $O(X^\varepsilon)$）。
