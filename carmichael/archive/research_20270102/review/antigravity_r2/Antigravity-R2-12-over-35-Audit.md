# [c3-r2-auditor] Independent Hostile Audit of Dot's $12/35$ Proof Candidate

- **日期**：2026-12-30
- **基线 commit**：`Run-Tao/Math-Run` `origin/main` @ `462cdcc7963000fd6587454ca1b740110e61e4f3`
- **审查范围**：
  - `carmichael/paper/C3-Manuscript-v2.1-58-over-169.tex` (§§2–3, 4–6, 8–9, App. A)
  - `carmichael/paper/C3-Manuscript-v3.0-12-over-35-Companion.tex` (full)
  - `carmichael/research/2026-12-30/Dot-C3-36-high-carry-lattice-unbalanced.md`
  - `carmichael/research/2026-12-30/Dot-C3-37-balanced-cell-adic-determinant.md`
  - `carmichael/research/2026-12-30/Dot-C3-38-global-12-over-35-subdivision.md`
  - `carmichael/research/2026-12-30/Dot-C3-40-wing-parametric-extended-transfer.md`
  - `carmichael/research/2026-12-30/Dot-C3-45-wing-localization-and-carry-energy.md`
  - `carmichael/research/2026-12-30/Dot-C3-25-combined-transfer-threshold.md` (cross-checked for §1 square-sieve range)
- **总体审计结论**：
  - **全域无条件候选 $C_3(X) \ll_\varepsilon X^{12/35+\varepsilon}$ (`V2.1` + `V3.0` / `C3-37` / `C3-38`)**：**PASS — `PROVED`（未发现致命漏洞；全部关键解析、格点、复合模行列式与精确有理优化步骤均通过零信任独立复核；仅记录 4 项非致命表述/引文打磨建议）**。
  - **条件参数转移 (`C3-40`, $t_* = 302/881$)**：**PASS — `CONDITIONAL`**（依赖未证符号平均/碰撞能量假设；原证书未覆盖的 `old_union` 平方筛范围已在独立脚本中补验至 $z=1/3$）。
  - **临界邻域 $300\epsilon$ 定量局域化与进位能量判据 (`C3-45`)**：**PASS**（局域化定理为 `PROVED`，进位能量与高阶矩归约为 `CONDITIONAL`）。
  - **外部同行评审声明**：本报告为内部对抗式 AI 审计，不构成期刊外部同行评审；Lean 证书仅覆盖有限有理线性规划与单项式计数，未形式化解析平方筛、格点几何或 Pila 定理。

---

## 1. 关键核查逐项裁决（Critical Checks A–D）

### Critical Check A：$S_0^{3/2}$ vs $S_0^3$、异常删除与 $s_*$ 下界（`V2.1` §§6.2, 9；`V3.0` §4；`C3-38` §3；`C3-36` §2）

- **状态**：`PROVED`（并经 $1 \le s \le 50000$ 穷举 `FINITE-CHECK` 验证）
- **核心核验**：
  1. **为何是 $S_0^{3/2}$ 而非 $S_0^3$**：在 `V2.1` §6.2、`V3.0` §4 与 `C3-38` §3 中，$S_0$ 是**平方因子 $d^2 \mid s$ 本身**的截断阈值（而非 $d$ 的阈值）。
     - 删除条件为「存在 $d^2 \mid s$ 满足 $d^2 > S_0$」，即 $d > \sqrt{S_0}$。因 $s = b+c \in [C, 4C)$，只有 $d \le 2\sqrt{C}$ 有解，故 $\sum_{\sqrt{S_0} < d \le 2\sqrt{C}} \lfloor 4C/d^2 \rfloor \ll C/\sqrt{S_0}$ **无 $+1$ 端点损失**。固定 $(a, k, s)$ 后由 $Q = q+as \mid ts+a > 0$（多项式尺度 $X^{O(1)}$）定 $q$，再定 $b<c, h, m$，总删除代价 $\xm MC/\sqrt{S_0}$。取 $S_0 = X^{2(F-z_0)+\eta}$ 得 $X^{z_0 - \eta/2 + \varepsilon}$。
     - 保留的 $s$ 满足其**最大平方因子** $D^2 = \prod_{p^e \parallel s} p^{2\lfloor e/2 \rfloor} \le S_0$。对一切 $e \ge 2$，不等式 $e \le 3\lfloor e/2 \rfloor = \frac{3}{2}(2\lfloor e/2 \rfloor)$ 严格成立（且在 $e=3$ 即素数立方处取等）。因此强力部分满足
       $$s_{\rm pow} = \prod_{p^e \parallel s,\ e \ge 2} p^e \le (D^2)^{3/2} \le S_0^{3/2}.$$
     - 相应对数损失为 $\frac{3}{2}\log_X S_0 = 3(F - z_0) + \frac{3}{2}\eta$，精确匹配 `V2.1` §9 与 `V3.0` eq. (4.4)。
  2. **$(a, s) > G_0$ 删除**：由 $mq + s \equiv 0 \pmod a$ 与 $(q, a) = 1$ 得 $(a, s) = (a, m) \mid (m, h)$。因 $m \sim M, 1 \le h \ll H$ 均为正整数，$d > G_0$ 的公倍数对数 $\le \sum_{d > G_0} (2M/d)(c_H H/d) \ll MH/G_0 = M^2 A/(B G_0)$，同样**无 $+1$ 损失**。固定 $(m, h)$ 由 $ak = m+h$ 及 $(hb-p)(hc-p) = p^2 + ah > 0$ 得 $X^{o(1)}$ 个解。取 $G_0 = X^{B_2 - z_0 + \eta}$ 代价为 $X^{z_0 - \eta + \varepsilon}$。
  3. **$s_*$ 下界无隐藏损失**：$s = s_{\rm pow} \cdot s_{{\rm sf}, a} \cdot s_*$，其中 $s_{{\rm sf}, a} = \prod_{p \parallel s,\ p \mid a} p \mid (a, s) \le G_0$，且 $s = b + c \ge C$，故
     $$s_* = \prod_{\substack{p \parallel s \\ p \nmid a}} p \ge \frac{s}{G_0 S_0^{3/2}} \ge \frac{C}{G_0 S_0^{3/2}}$$
     带**精确常数 $1$**，对数下界 $\zeta_* = \gamma - B_2 - 3F + 4z_0 - \frac{5}{2}\eta$ 无隐藏损失。
  4. **附检 `C3-36` §2 的 $s_{\rm bad}$ Rankin 界与模 $p^e$ 三次根界**：
     - 对 $a \le X$，取 Rankin 参数 $\sigma = 2/\log\log X$，有 $(4C)^\sigma = X^{o(1)}$ 且 $\prod_{p \mid a}(1 - p^{-\sigma})^{-1} \le (O(\log\log X))^{\omega(a)} = X^{o(1)}$，故 $s_{\rm bad} \le 4C$ 至多 $X^{o(1)}$ 个；对每个 $s_{\rm bad} > D$，$s$ 倍数至多 $4C/D$，总代价 $\xm MC/D$。
     - 模 $p^e$ 本原 $\le 3$ 次多项式根：若存在 4 个根在模 $p^m$（$m = \lceil e/3 \rceil$）下两两不同余，Lagrange 插值公式 $F(x) = \sum_{i=1}^4 F(r_i) \prod_{j \ne i}\frac{x-r_j}{r_i-r_j}$ 中每项分母恰含 **3** 个因子（非 Vandermonde 的 6 个），$p$-adic 赋值 $\le 3(m-1) \le e-1 < e$，推得 $p \mid F(x)$ 全部系数，矛盾。该论证对一切素数 $p \ge 2$ 与一切 $e \ge 1$ 成立。注：`V3.0` / `C3-38` 实际采用 `V2.1` 的 $s_*$，并不依赖 `C3-36` 的 $s_{\rm bad}$ 论证。

---

### Critical Check B：复合模行列式方法（`C3-37` §2；`V3.0` §§6–7）

- **状态**：`PROVED`（并经 17 组复合模实格 + Exact Bareiss + 锐度 + 反控 `FINITE-CHECK` 验证）
- **逐项核验**：
  1. **$T(z) \in \mathbb{Z}[z]$ 整系数与三次项被 $a$ 整除**：
     - 令 $(b, s, h) = (b_*, s_*, h_*) + a M z$，其中 $(b_*, s_*, h_*)$ 为该剩余胞格内的实际解（或任意满足 $h_* Q_* \equiv s_* + a \pmod{a^2}$ 的胞格点），$M \in M_3(\mathbb{Z})$ 的列为齐次格 $\Lambda = \{v + Uj + Ww \equiv 0 \pmod a\}$ 的 $\mathbb{Z}$-基（$\det M = \pm a$）。
     - 逐次展开 $P(z) = h[(a+b)s - b^2] - s - a$：0 次项 $h_* Q_* - s_* - a = a^2 k_* s_*$ 被 $a^2$ 整除；1 次项为 $a \cdot Q_0(L_h + U L_b + W L_s) + a^2(\cdots)$，因 $M$ 的列满足齐次同余故被 $a^2$ 整除；2 次项显含 $a^2$；3 次项为 $a^3 L_h(z) L_b(z) (L_s(z) - L_b(z))$ 显含 $a^3$。
     - 除以 $a^2$ 得 $T(z) = P(z)/a^2 \in \mathbb{Z}[z]$ 且全部三次系数被 $a$（从而被 $a' = a/g$）整除。任意整数平移 $z \mapsto z^{(0)} + w$、幺模基变换或整仿射平面限制均严格保持 $T \in \mathbb{Z}[w]$ 及三次系数被 $a$ 整除。
  2. **$S(z) = c + a' L(z)$ 与 $(c, a') = 1$**：
     - 同胞格内 $s_* \equiv s_0 \pmod a$，故 $g = (a, s_*) = (a, s_0)$ 恒定。令 $a' = a/g$，$S(z) = s(z)/g = (s_*/g) + a' L_s(z)$，常项 $c = s_*/g$ 满足 $(c, a') = 1$，线性项系数全被 $a'$ 整除。任意整数平移仅改变 $c$ 一个 $a'$ 的倍数，故 $(c, a') = 1$ 保持不变。
  3. **模 $(YS - T)$ 单项式线性无关性与消去 $Y$（含 $S \mid G$ 边界检验）**：
     - 因 $S$ 非恒定且 $(S, T) = 1$ 于 $\mathbb{Q}[z]$，一次多项式 $YS - T$ 在 UFD $\mathbb{Q}[Y, z]$ 中不可约，代入同态 $G(Y, z) \mapsto G(T/S, z) \in \mathbb{Q}(z)$ 的核恰为主理想 $(YS - T)$。
     - 重排坐标使 $z_p$ 在 $S$ 中系数非零，取字典序 $Y > z_p > \dots > z_1$，则 $\mathrm{LM}(YS - T) = Y z_p$。所选单项式集 $\mathcal{M}_D$ 中纯 $z$ 项不含 $Y$、混合项不含 $z_p$，无一项被 $Y z_p$ 整除，故任意非零 $G \in \mathrm{span}_{\mathbb{Q}}(\mathcal{M}_D)$ 均不在 $(YS - T)$ 中。
     - 消去 $Y$ 得 $P(z) = S(z)^J G(T/S, z) \in \mathbb{Q}[z] \setminus \{0\}$（$J = \deg_Y G \le \lfloor 2D/5 \rfloor$），总次数 $\le D + \lfloor 2D/5 \rfloor \le \frac{7}{5}D$（$D=200$ 时 $\le 280$，$D=10$ 时 $\le 14$）。
     - **即使 $S \mid G$ 或 $S \mid P$**：$P(z)$ 仍在 $\mathbb{Q}[z]$ 中非零；而且一切实际点满足 $s = b+c > 0 \implies S(z) \ne 0$，故 $S(z)=0$ 不含任何实际点（若至少存在一个实际点则 $P$ 不可能为 $c_0 S^m$，且消去 $S$ 因子后仍得非零低次多项式）。
  4. **有限截断模 $(a')^E$ 与 $(a')^{V_0} \mid \det$**：
     - 在局部化环 $R = \mathbb{Z}_{(a')}$ 中，$c \in R^\times$。取 $E > V_0$，$Q_E(z) = c^{-1}\sum_{m=0}^{E-1}(-a' c^{-1} L(z))^m \in R[z]$ 满足 $S(z) Q_E(z) \equiv 1 \pmod{(a')^E R[z]}$。
     - 在任一实际解处，$Y_r \equiv T(z^{(r)}) Q_E(z^{(r)}) \pmod{(a')^E R}$。因 $T = T_{\le 2} + a'\tilde{T}_3$ 且 $\deg(q_m) \le m$，$T Q_E$ 中 $z^\beta$ 的系数落于 $(a')^{\max(0, |\beta|-2)} R$；由三角不等式，$z^\alpha (T Q_E)^j$ 中 $z^\beta$ 的系数落于 $(a')^{\max(0, |\beta| - |\alpha| - 2j)} R$（对 $j=0$ 亦成立）。
     - 行列式按列多重线性展开后，含重复单项式列 $v_\beta$ 的项为零；剩余项满足 $\sum |\beta^{(k)}| \ge B_0$，故每项均落于 $(a')^{B_0 - S - 2J_1} R = (a')^{V_0} R$。由 $E > V_0$ 及 $R \cap \mathbb{Z} = \mathbb{Z}$ 得 $(a')^{V_0} \mid \det(M_{\rm eval})$ 于 $\mathbb{Z}$ 中成立，**对任意合数、偶数、素数幂 $a' \ge 1$ 均无例外**。
     - Archimedean 上界 $|\det(M_{\rm eval})| \ll_D X^{\lambda S_D + \kappa J_D}$ 中，在 $\mathcal{P}$ 上 $\lambda = (F-3\alpha)/4 \ge 0$、$\kappa = \mu-\alpha+1/500 > 0$ 均非负，故 $z_i = 0$ 亦满足 $|z_i|^{e} \le X^{\lambda e}$。
  5. **Pila (1995) Theorem A、非几何不可约因子与直纹二次曲面**：
     - Pila (1995, *Astérisque* 228, Thm A)：对 $\mathbb{A}^N$ 中维数 $n$、次数 $d$ 的（几何）不可约仿射簇 $V$，高度 $< H$（$H > 1$）的整点数至多 $c(n, d, N) H^{n - 1 + 1/d} \exp(12\sqrt{d \log H \log\log H}) \ll_{n,d,N,\varepsilon} H^{n - 1 + 1/d + \varepsilon}$，常数与 $V$ 的系数高度无关。对 $\mathbb{A}^3$ 中次数 $d \ge 2$ 的不可约曲面（$n=2$），上界为 $O_{d,\varepsilon}(L^{1 + 1/d + \varepsilon}) \ll_{d,\varepsilon} L^{3/2 + \varepsilon}$。
     - **直纹二次曲面检验**：Pila Thm A 不排除直纹曲面！典型二次直纹面如 $z_1 z_2 = z_3$（$O(L\log L)$）、二次锥 $z_1 z_3 = z_2^2$（$O(L\log L)$）以及抛物柱面 $z_1^2 = z_2$（$\asymp L^{3/2}$）均满足 $O_\varepsilon(L^{3/2+\varepsilon})$（且 $z_1^2 = z_2$ 正好达到 $1+1/d = 3/2$ 的最优指数）。
     - **$\mathbb{Q}$-不可约但非几何不可约因子**：因 $\mathrm{char}(\mathbb{Q}) = 0$，其在 $\overline{\mathbb{Q}}[z]$ 中分解为至少两个不同的 Galois 共轭不可约因子 $F_1, F_2$。所有有理点必落于 $V(F_1, F_2)$（维数 $\le 1$，次数 $\le d^2$）；经结式投影与 Bézout 控制退化竖直纤维，得整点数 $O_d(L)$。
     - **非致命引文/表述备注 #1**：`C3-37` §4 并列引用 `doi:10.1112/plms.70016`（Binyamini–Cluckers–Kato, *Proc. LMS* 130 (2025), e70016, `arXiv:2401.03982`）的 Theorems 2–3；`V3.0` §7 仅引用 Pila (1995) Thm A 与初等 Galois 交论证，已完全自洽，不依赖 `plms.70016` 定理编号。
     - **非致命表述备注 #2**：`V3.0` §7 顺带写了一句 *"Equivalently one can apply Pila to real irreducible factors and separate real planes"*；严格而言 Pila (1995) Thm A 是在 $\mathbb{C}$ 上不可约（几何不可约）的假设下陈述的（如 $x^2 + y^2 = 0$ 在 $\mathbb{R}[x,y,z]$ 不可约但在 $\mathbb{C}$ 上裂为两共轭平面交于一条直线，虽仍仅 $O(L)$ 点）。主论证（$\mathbb{Q}$ 上分解 + 几何不可约用 Pila + 非几何不可约用 Galois 交）完全严格，建议删去该句“real irreducible”旁注以免歧义。

---

### Critical Check C：格点基、平面退化与子盒细分（`C3-37` §4.1–4.2；`C3-38` §§2–3；`V3.0` §§4, 7–8）

- **状态**：`PROVED`（并经 66×66 恒定-$s$ 行列式与全部 $M_p$ 构型 `FINITE-CHECK` 验证）
- **逐项核验**：
  1. **三维胞格约化基坐标界 $O(R_1), O(R_2), O(R_3)$**：
     - 取最短非零格向量 $v_1$（必在 $\Lambda_{\rm sc}$ 中本原），向 $v_1^\perp$ 正交投影得离散 2 维格 $\pi(\Lambda_{\rm sc})$，其连续极小 $\mu_1 \ge \frac{\sqrt{3}}{2}\lambda_2$，$\mu_2 \ge \frac{\sqrt{3}}{2}\lambda_3$。取 Gauss 约化基 $\{w_1, w_2\}$（夹角 $\sin\theta \ge \frac{\sqrt{3}}{2}$）并提升为 $\{b_2, b_3\}$ 使沿 $v_1$ 分量 $|t_2|, |t_3| \le \lambda_1/2$。
     - 对缩放范数 $\|x\| \le C_0$ 的点 $x = \ell_1 v_1 + \ell_2 b_2 + \ell_3 b_3$，有 $|\ell_2| \le \frac{4C_0}{3} R_2$，$|\ell_3| \le \frac{4C_0}{3} R_3$；再与 $v_1/\|v_1\|$ 做内积并除以 $\lambda_1$，平行分量中的 $\lambda_1$ 精确消去，得 $|\ell_1| \le C_0 R_1 + \frac{1}{2}|\ell_2| + \frac{1}{2}|\ell_3| \le \frac{7C_0}{3} R_1$。
     - 配合 Hadamard 下界 $\lambda_1 \lambda_2 \lambda_3 \ge a/P \implies R_1 R_2 R_3 \le Z$：当 $R_3 < L$ 时 $R_2 R_3 \le (Z R_3)^{1/2} < Z^{5/8}$；当 $R_3 \ge L \ge 1$ 时按边长 $O(L)$ 细分得 $O(R_1 R_2 R_3 / L^3) = O(Z/L^3)$ 个子盒，总计 $\xm (Z/L^3) L^{3/2} = Z^{5/8}$。
  2. **二维有理平面 Gauss 约化基坐标界 $O(L)$**：
     - 含 $\ge 3$ 个仿射无关整点的平面必为有理平面，其方向格 $\Lambda_H \subset \mathbb{Z}^3$ 饱和秩 2。Gauss 约化基 $\{u_1, u_2\}$ 满足 $\|u_1\|, \|u_2\| \ge 1$ 且 $\sin\theta \ge \frac{\sqrt{3}}{2}$，故盒内点相对锚点之差 $\|z - z^{(0)}\| \le 2\sqrt{3} C_1 L$ 导出 $|x|, |y| \le 4 C_1 L$，与平面法向量高度完全无关。
  3. **变-$s$ 平面（$D=10, N=84, S=486, J=33, B=644, V_0=92$）**：
     - 平面上 $s=0$ 截出非恒定仿射直线，映射至 $(b, h)$ 平面仍为非恒定仿射直线；$hb^2 = -a \ne 0$ 无法在该直线上恒成立（否则 $h, b$ 皆常值），故 $(S, T) = 1$ 且 $S$ 非恒定继续成立。
  4. **恒定-$s$ 平面模行列式（$D=10$, 66 单项式, 次数和 $440$, 赋值 $54$）**：
     - 方向格 $\Lambda_H = \ker(r_s : \mathbb{Z}^3 \to \mathbb{Z})$。因 $(b, s, h)$ 格向 $s$-提升坐标的投影满射至 $\mathbb{Z}$，$r_s$ 本原；补足 $u_3$ 成幺模矩阵 $U = [u_1, u_2, u_3] \in \mathrm{GL}_3(\mathbb{Z})$ 后，$(aM)U$ 的第 2 行恰为 $(0, 0, \pm a)$，故 $(x, y) \mapsto (b, h)$ 的 $2\times 2$ 线性部分行列式精确为 $\pm a^3$（**非致命细节备注 #3**：`V3.0` §7 述及全映射行列式 $\pm a^4$ 为模 $p$ 单位，实际限制到 $(b, h)$ 的 $2\times 2$ 行列式是 $\pm a^3$，两者对 $p \nmid a$ 均为单位，结论不变）。
     - 因此对每个 $p \mid s_*$（含 $p=2, 3$），线性型 $L_b(x,y), L_h(x,y)$ 在 $\mathbb{F}_p$ 上线性无关，故 $F_0(x,y) = h b^2 + a$ 的齐次三次部 $L_h L_b^2$ 在多项式环 $\mathbb{F}_p[x, y]$ 中非零（与 $\mathbb{F}_2^2$ 上函数值无关）。
     - 按分次单项式序选定 $F_0 \bmod p$ 的 3 次首项 $M_p$，将每个 $m \in \mathcal{B}_{\le 10}$ 唯一表为 $M_p^r \gamma$（$r$ 最大），以 $F_0^r \gamma$ 替换列 $m$。即使 $F_0 \in \mathbb{Z}[x, y]$ 在高于 $M_p$ 的 3 次单项式上有 $p$ 的非零倍数系数，变换矩阵 $T$ 模 $p$ 仍严格上三角且对角元均为模 $p$ 单位，故 $\det(T) \not\equiv 0 \pmod p$。因 $\sum r = \sum_{j=1}^3 \binom{12-3j}{2} = 36 + 15 + 3 = 54$ 与 $M_p$ 的 4 种构型无关，得 $p^{54e} \mid \det(E_{\rm mon})$（对一切 $p^e \parallel s_{\rm good}$ 成立，特别 $s_*^{54} \mid \det$）。
  5. **$Z \asymp 1$ 边界情况（$(4,5,5,7)/35$）**：
     - 当 $Z = 1$ 时 $L = Z^{1/4} = 1$，$\lambda = 0$。因 $R_1 R_2 R_3 \le Z = 1$ 且 $R_1 \ge R_2 \ge R_3$，必有 $R_3 \le 1 = L$：若 $R_3 < 1$ 则归入情形 1（$R_2 R_3 < Z^{5/8} = 1$）；若 $R_3 = 1$ 则 $R_1 = R_2 = R_3 = 1$，仅有 $O(1)$ 个边长 $O(1)$ 的子盒，整点数平凡 $O(1)$。对任意 $Z \ge 1$，取 $H = \max(2, \lceil C_1 L \rceil) \asymp L$ 可满足 Pila 的 $H > 1$ 条件且常数一致。

---

### Critical Check D：`V2.1` §8 一致平方筛、`C3-36` SNF、`C3-40` 与 `C3-45`

- **状态**：`V2.1` §8 (`PROVED`)；`C3-36` (`PROVED`)；`C3-40` (`CONDITIONAL`)；`C3-45`（局域化 `PROVED`，进位能量/高阶矩 `CONDITIONAL`）
- **逐项核验**：
  1. **`V2.1` §8 一致平方筛**：
     - $h = \frac{(am+1)(b+c)+a}{bc} \in (\frac{1}{2}H, 12H]$（$h \asymp H$ 严格成立），$1 \le k \ll K_0 = M/A$，$(1+ka^2, h) = 1$。
     - 完备有理指数和 \eqref{eq:complete-rat}：对 $p \mid j$（$p$ 奇且 $p \nmid 2k$）且 $p \nmid \nu$，$1 + ka^2$ 判别式 $-4k \not\equiv 0 \pmod p$ 有两相异单根，极点阶均为 $1 < 3 \le p$ 无 Artin–Schreier 退化，Bombieri–Weil / Moreno–Moreno 给 $O(\sqrt{p})$，乘积常数 $4^{\omega(j)} \xm 1$。$A \ll H$ 保证不完全和模 $h$ 完备化仅损 $O(\log 2h)$。
     - Lemma \ref{le:flat} 平坦 Fourier 列：$G(a, s) = (hs + 2(ah-t))^2 - 4((ah-t)^2 + ah)$ 判别式在 $a=0$ 处为 $1 \not\equiv 0 \pmod \ell$（即使 $\ell \mid k$ 亦然！），至多 4 个坏 $a$；$w \not\equiv 0 \pmod \ell$ 时配平方后化为精确 Kloosterman 和 $\le 2\sqrt{\ell}$；CRT + Parseval + Cauchy–Schwarz 给出 $\sum_v |c_{v,w}| \le 5 \ll 1$。
     - 核函数 \eqref{eq:kernel} $\xm L$ 与区间长度 $|J_0| = O(C)$ 完全无关：$(h/g_0, L) = 1$ 排除精确重合且 $w \mapsto w(h/g_0) \bmod L$ 为双射。
     - 坏模平均 $\sum_{h \asymp H} \sqrt{D_h} \xm H$ 由强力数 $d = u^2 v^3$ 分解与 $\sum g^{-1/2} \le \tau(2k)$ 严格推出。
     - $E \ge F$ 回退分支由直接除数界 $N \xm MC = X^F$（$F \le R$）接管，并由恒等式 $16F = 24\mathcal{V} - 33B_1 - 21L_2 - 6(E - F)$ 在 $L_2 \ge 12/35$ 处直接关闭；$F \ge E$ 时 $P_0 = \max((MC/(K_0 H^{3/2}))^{1/3}, (\log X)^3)$ 落于 $[(\log X)^3, A]$（由 `c3_v3_certificate.py` 验证 $\max(F - E - 3\alpha) = -11/40 < 0$），给出 $N \xm X^R$。
  2. **`C3-36` §1–2 SNF 与退化线 $R_0 = 0$**：
     - 两个缩放长度 $\le r \le r_0$ 的独立方向由极小值不等式推出所有 $2\times 2$ 子式 $< A \le a$，从而水平行列式 $\Delta \ne 0$ 且 $rW_i \gg 1$（$N = N' = 0$ 时利用 $W = \bar{c}_0^2$ 为模 $a$ 单位即推得 $a \mid \Delta$ 矛盾）。
     - SNF 给出至多 $(e_1, a)(e_2, a)$ 个 $(U, W) \bmod a$；$(U, W) \leftrightarrow (x^2, y^2)$ 模 $a$ 双射，单位平方根（含 $2^e$ 的至多 4 个根）至多 $4\tau(a)^2 \xm 1$；利用 $\lcm(f, g) \le e_1 e_2 = |\Delta| < A$ 求和 $\sum_{a \sim A} (e_1, a)(e_2, a) \xm A e_1$ 无 $+1$ 损失。
     - $R_0 = 0$ 退化线：$u = 0$ 时 $b^2 \mid aw$ 与 $B^2 \gg C$ 矛盾；$u \ne 0$ 时 $wb - us = D_b$ 给 $O(1 + C(u,w)/|w|)$ 对 $(b, s)$，每对由 $h \equiv (s+a)\bar{Q} \pmod{a^2 s}$ 与 $H \ll a^2 C$ 唯一确定 $h$，总计 $\xm BC = T^{52}$。
  3. **`C3-40` ($t_* = 302/881$)**：
     - 所有 6 条参数对偶恒等式、交点 $\eta \in \{6/47, 3/20, 1/5\}$ 与 9 顶点稠密多胞体均准确无误。
     - **交叉引用补验**：`C3-Wing-Parametric-Certificate.py` 仅在含 $R \ge t_*$ 的 `Base` 上检验了格点余量，未重算完整 `old_union`（$B_1, B_2, \max(U, V) \ge t_*$）上的平方筛前提。我们独立审阅 `Dot-C3-25` §1 并用精确有理脚本复算，确认在全部 `old_union` 上甚至低至 $z = 1/3$ 均有 $\min \alpha = 1/12 > 0$、$\max(\beta - \mu) = 0$（在 $z = 302/881$ 为 $-25/881 < 0$）、$\max(F - E - 3\alpha) = -3/14 < 0$（在 $z = 302/881$ 为 $-3873/14096 < 0$），该交叉引用完全严格。
  4. **`C3-45` ($300\epsilon$ 局域化与进位能量判据)**：
     - 独立顶点枚举确认 4 条分支相对临界点 $(4, 5, 5, 7)/35$ 的精确坐标偏差上/下界（以 $\epsilon$ 为单位）：
       - `dense_N`：$[-117, 3], [-10/3, 90], [-10/3, 300], [-91, 7/3]$（全部落入 $[-300, 300]$）；
       - `L1`：$[-1/3, 3], [-10/3, 5/2], [-10/3, 25/3], [-7/2, 7/3]$（$\le 25/3$）；
       - `V`：$[-5, 3], [-10/3, 6], [-10/3, 20], [-7, 7/3]$（$\le 20$）；
       - `raw_EF`：$[-13/4, 3], [-10/3, 0], [-10/3, 5/2], [-1, 7/3]$（$\le 10/3$）。
     - 进位能量 Cauchy–Schwarz：$\sum_{h \asymp H, r} m_h(r)^2 \xm HC + C^2$（$T^{35}$ 处为 $T^{11+\varepsilon}$），目标 $\sum_h E_h \xm T^{37/3 + 70/n}$ 与 $F_h = 4(ts+a) - h(s^2+4as) = -h\Delta$ 均精确成立。
     - 高阶矩 Hölder 归约 $\eta = (r-1)/(2r) \in [1/4, 1/2)$ 代入 $(9+3\eta)/(26+11\eta)$ 精确得 $1/3 + 2/(189r - 33)$。
  5. **非致命 Lean 覆盖范围备注 #4**：`C3Subdivision.lean` 的 `Live` 结构包含 `compare : F >= E`，仅在 $F \ge E$ 区域验证技术余量，另以独立定理 `other_L1`, `other_V`, `raw_L2` 处理其余分支；完整四分支 `(3.2)`（含 $E \ge F$）的技术余量由 `c3_v3_certificate.py` 精确覆盖，无逻辑缺口。

---

## 2. 复现与对抗式计算回执（`FINITE-CHECK`，零浮点）

### 2.1 对抗式行列式与多胞体脚本（本审计员独立编写并实跑）
- **脚本路径**：[`test_c3_37_determinant_adversarial.py`](https://github.com/Run-Tao/Math-Run/blob/7944c68f421e2f72cce698b8b11d8d4e66c6ce9a/carmichael/review/antigravity_r2/test_c3_37_determinant_adversarial.py)（42,934 B，SHA-256 `0e8d8b101dfbcfcd9cf3c3d84c31f17b93115aba64f4756fb035ab812aedd58e`）
- **运行命令**：`python -B ./review\antigravity_r2\test_c3_37_determinant_adversarial.py`
- **退出码**：`0`（全部断言通过，零浮点）
- **核心实测结果**：
  - **TEST 1（强力部分 $3/2$ 幂）**：穷举 $1 \le s \le 50000$ 全部满足 $s_{\rm pow}^2 \le D_{\max}^3$（3,821 个立方支撑点取等），及 $(s_* g)^2 D_{\max}^3 \ge s^2$ 对 $a \in \{12,30,42,60,105\}, s \le 2000$ 全部成立。
  - **TEST 2（暴力单项式枚举）**：$p=2,3$、$D=1\dots 12$ 逐项枚举与闭式二项式公式 100% 一致；恒定-$s$ 平面 $D=10$（66 单项式、次数和 $440$）对全部 4 种 3 次首项 $M_p \in \{x^3, x^2y, xy^2, y^3\}$ 均给出 $\sum r = 54$。
  - **TEST 3 & 4（复合模 $(a')^{V_0} \mid \det$）**：
    - 17 组真实剩余胞格（$a \in \{12,15,18,24,30,35,36,45,60,72\}$，覆盖偶数、素数幂、$g=1$ 与 $g>1$ 产生 $a' \in \{2,3,4,5,6,9,12,15,35\}$，施加非平凡幺模基变换与随机锚点平移）：全部满足 $T \in \mathbb{Z}[z]$、$a \mid T_3$、$(c,a')=1$、3D（$D=4, 5$）及 2D 变-$s$ 平面（$D=10, N=84, V_0=92$）行列式被 $(a')^{V_0}$ 整除。
    - 真实整解 $YS=T$ 的 Exact Bareiss 整数行列式（$a'=6$）：$D=4$（$V_0=5$）得 $v_2=33, v_3=13$；$D=5$（$V_0=11$）得 $v_2=66, v_3=32$；$D=6$（$V_0=19$）得 $v_2=111, v_3=58$（均非零且被 $6^{V_0}$ 整除）。
    - **锐度验证**：$a'=1009, p=2, D=5$ 实测 $v_{1009}(\det) = 11 = V_0$（精确取等，无松弛或差 1 错位）。
    - **负控制**：破坏 $x^3$ 系数被 $a'$ 整除性（改为 $1$），在 $p=29, 31$（$D=5, V_0=11$）实测 $v_{29}(\det) = v_{31}(\det) = 7 < 11$（如预期失效）。
  - **TEST 5（恒定-$s$ 平面 66×66 模行列式）**：
    - 7 组真实胞格与饱和核基（含 $p=2, p=3, s_{\rm mod} \in \{2, 3, 30, 35, 63, 70, 360 = 2^3 \cdot 3^2 \cdot 5\}$），均验证 $|\det \frac{\partial(b,h)}{\partial(x,y)}| = a^3$ 且 66×66 行列式被 $s_{\rm mod}^{54}$（含全部素数幂 $p^{54e}$）整除。
    - 对抗式 $p$-倍数高次首项测试（$5x^3 + 2xy^2 + y^3 + x + 1 \equiv 0 \pmod{25}$）：$v_5(\det) = 110 \ge 108 = 54 \cdot 2$。
    - **锐度验证**：$p = 1009$ 实测 $v_{1009}(\det) = 54$（精确取等）。
    - **负控制**：当 $p = 1009 \mid a$ 时 $F_0 \equiv 0 \pmod p$ 恒成立，实测 $v_{1009}(\det) = 0 \ll 54$（如预期失效）。
  - **TEST 6（独立多胞体与对偶恒等式）**：
    - `old_union` 在 $z \in \{1/3, 302/881, 12/35, 58/169\}$ 的精确极值全部通过；`V3.0` §§5, 8 全部 4 条对偶恒等式精确成立；`C3-45` 四分支局域化偏差精确匹配。

### 2.2 Dot 原始 Python 与 Lean 4.19.0 证书复现回执（由 `c3-r2-compute-lean` 在 board #51 执行核验）
- 所有 4 份 Python 证书（`C3-Square-Sieve-Certificate.py`、`C3-Balanced-Subdivision-Certificate.py` [SHA-256 `6bb7fbc5f1f29bcfcfda9aa7e923eaffb198d04b89639426396999dec73294a9` 与 Dot 公布值逐字节一致]、`c3_v3_certificate.py`、`C3-Wing-Parametric-Certificate.py`）退出码 `0`。
- 所有 4 份 Lean 4.19.0 证书（`C3Subdivision.lean`、`C3WingLocalization.lean`、`C3WingParametric.lean`、`C3SameAEnergy.lean`）退出码 `0`；`C3Subdivision.lean` `#print axioms` 仅依赖标准公理 `[propext, Quot.sound]`（计数定理零公理）。

---

## 3. 结论与第 2 阶段待命

1. Dot 的 $C_3(X) \ll_\varepsilon X^{12/35+\varepsilon}$ 证明候选经零信任逐行审查与独立对抗计算验证**未发现任何数学漏洞**，建议维持为 Round 2 推进突破的可靠无条件基线（临界边界 $X=T^{35}$, $(A,B,C,M,H,K)=(T^4,T^5,T^5,T^7,T^6,T^3)$）。
2. 上述 4 项非致命打磨意见（`V3.0` §7 “real irreducible”旁注、恒定-$s$ 平面 $2\times 2$ 行列式为 $\pm a^3$、`C3-37` §4 `plms.70016` 并列引文、`C3Subdivision.lean` 与 `c3_v3_certificate.py` 覆盖范围说明）均不影响证明有效性。
3. 本审计员现转入 Phase 2 待命，准备对 `c3-r2-energy-geom` 与 `c3-r2-moments-analytic` 的新主张进行零信任交叉审稿。
