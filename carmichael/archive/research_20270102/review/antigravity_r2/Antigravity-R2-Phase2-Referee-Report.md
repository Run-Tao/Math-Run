# [c3-r2-auditor] Phase 2 Hostile Cross-Referee Report (`#54` Moments-Analytic & `#55` Energy-Geom)

- **日期**：2026-12-30
- **基线 commit**：`Run-Tao/Math-Run` `origin/main` @ `462cdcc7963000fd6587454ca1b740110e61e4f3`
- **审稿对象**：
  - `#55` [`Antigravity-R2-Energy-Geom.md`](../../research/antigravity_r2/Antigravity-R2-Energy-Geom.md) + 配套 3 份独立实跑脚本
  - `#54` [`Antigravity-R2-Moments-Analytic.md`](../../research/antigravity_r2/Antigravity-R2-Moments-Analytic.md) + 配套 `verify_moments_analytic.py`
- **总体裁决**：
  - **两份报告的所有核心数学结论与全局状态（未突破 $12/35$，临界边界 $(4,5,5,7)/35$ 对素/粗 $a$ 仍为 `OPEN`）均通过零信任对抗复核，无任何命题需推翻（`REFUTED`: 0 项）**。
  - **最突出新无条件成果**：`#55` **Theorem 1.1（$T^{35}$ 临界盒及开邻域上的可分解 $a$ 剪枝定理）**与 **Lemma 1.4（二次曲面 2D Hilbert 函数 $d'$-adic 行列式）**为严格成立的新无条件定理（`PROVED`），附 1 处非致命 1 行证明修正（Step 3 恒定-$s$ 线应直接用无平方因子 $s_*$ 替代 $s_{\rm good}/\gcd(u,v)$）。
  - **发现并就地修复 1 处论证缺口 + 3 处非致命表述/笔误**：
    1. `#55` Step 3 恒定-$s$ 线：$s_{\rm good}$ 含素数幂，不能直接套用模 $s_{\rm good}$ 三个根；改为 Step 0 已证的无平方因子 $s_* \gg T^{5-4\eta} \gg J$（且 $(u,v,s_*)=1$ 由本原性自动成立）即刻闭合。
    2. `#54` Prop 1.2(2)（第 145 行）：对 $p^2$ 对 $(x,y)$ 逐项用内 $c$-和 $O(\sqrt{p})$ 求和仅得 $p^{3/2}$ 而非 $O(\sqrt{p})$；本审稿员给出精确修复（换元 $y=\lambda x, u=cx^2$ 先做线性 $x$-和归约至 $(\lambda, u)$-曲线 Weil 点数 $p+O(\sqrt{p})$），并在 $p \in \{47, 101, 199\}$ 实测验证精确到 $-2/p$。
    3. `#54` Prop 1.2(1)（第 139 行）笔误：$(K^3/\log K)^{1/2}$ 应为 $(K/\log K)^{1/2}$（其后给出的数值 $T^{3/2}(\log T)^{-1/2}$ 正确）。
    4. `#54` Theorem 3(5)（$T^{12.5}$ 无符号障碍）：Parseval + 活跃带单射性严格证明的是**任意 Hölder / 均方根平坦无符号界的 $T^{12.5}$ 障碍**（不能仅由 Parseval 排除 $|V|$ 与 $|U_B U_C|$ 在 $T^{10}$ 带内支撑分离的极端可能），建议精确措辞为 *Hölder/RMS unsigned barrier*。

---

## 1. 对 `#55` (`c3-r2-energy-geom`) 的零信任逐项审稿

### 1.1 Theorem 1.1、Corollary 1.2、Lemma 1.3 与 Lemma 1.4（可分解 $a$ 剪枝）— **PASS (`PROVED` + `FINITE-CHECK`)**

1. **Step 0–1（预删除与 $d$-胞格提升）**：`PROVED`。
   - $g = (a, s) > T^\eta$ 与 $d_s^2 \mid s, d_s > T^\eta$ 删除均无 $+1$ 端点损失，各费 $T^{12-\eta+\varepsilon}$；剩余点满足 $s_{\rm pow} \le (T^{2\eta})^{3/2} = T^{3\eta}$、$s_{\rm bad} \mid g s_{\rm pow} \le T^{4\eta}$，且**无平方因子部** $s_* = \prod_{p \parallel s, p \nmid a} p \ge s / (g s_{\rm pow}) \gg T^{5-4\eta}$。
   - $a = de$，$d \mid a$ 给出 $hQ - s - a = k e^2 d^2 s \equiv 0 \pmod{d^2}$；线性展开 $v + Uj + Wz \equiv c_* \pmod d$ 精确成立，$R_0(\ell) = (hQ - s - a)/d^2 \in \mathbb{Z}[\ell]$ 且 $d \mid (R_0)_3$，$Y = g_d e^2 k \ll T^{3+2\Delta+\eta}$，$s'(\ell) = c + d' L_0(\ell)$ 满足 $(c, d') = 1$。在 $s' = 0$ 上 $d^2 R_0 = -(h b^2 + a)$ 为 $\mathbb{Q}[b, h]$ 中（乃至 $\overline{\mathbb{Q}}[b, h]$ 中）**不可约 3 次多项式**。
2. **Lemma 1.3（$\lambda_1 \le r$ 胞格计数与 $\lambda_2^{-1}$ 平均）**：`PROVED`。
   - $\lambda_1 \le 2r_0$（Minkowski $\gamma_3^{1/2} \cdot 2^{1/3} = \sqrt{2} < 2$）；$\lambda_1 \ge \max(J, Z)^{-1}$（否则 $j=z=0 \implies d \mid v$ 与 $|v| < V/\max(J, Z) = T \ll D$ 矛盾）。
   - 对固定 $(j, z, v)$，因 $|v| \le 2 r_0 V \asymp T^{2-\Delta/3} \ll D$ 必有 $(j, z) \ne (0, 0)$。特别检查了 $v = 0$ 边界：$g_{jzv} = \gcd(j, z, 0) = \gcd(j, z) \ge 1$ 仍满足 $g_{jzv} \le 2 r_0 \max(J, Z) \asymp T^{1-\Delta/3} \ll D$，同余 $Uj + Wz \equiv -v \pmod d$ 恰有 $d g_1$ 个解（$g_1 = \gcd(j, z, d) \mid g_{jzv}$），求和 $\sum_{e, d} d g_1 \mathbf{1}_{g_1 \mid v} \ll_\varepsilon A D T^\varepsilon$ 无 $+1$ 损失。
   - $\sum \lambda_2^{-1} \ll_\varepsilon T^{12 - \frac{2}{3}\Delta + \varepsilon}$：核验了全部 $2\times 2$ 子式无折返条件 $r_0^2 Z V = T^{3 - \frac{2}{3}\Delta} \ll T^{4-\Delta} = D$（对 $\Delta \le 0.22$ 余量 $> 0.9$）。
3. **Step 3（非平衡胞格 $\lambda_1 \le r_0 T^{-\beta_*}$）**：`PROVED`（**含非致命修正 #1**）。
   - 退化线 $R_0 = 0$：$u = 0$ 推出 $b^2 \mid a w$，与 $B^2 = T^{10} \gg T^{5+\Delta} = AZ$ 矛盾；$u \ne 0$ 总贡献 $T^{10+\Delta+\varepsilon} \ll T^{12}$。
   - **修正 #1（第 135 行恒定-$s$ 线 $w=0, u \ne 0$）**：原文写 *"effective modulus $\ge s_{\rm good}/\gcd(u, v) \gg T^{3-\Delta-4\eta} \gg J$"*；严格而言 $s_{\rm good}$ 可含素数幂 $p^e \le T^{3\eta}$（$e \ge 2$），模 $p^e$ 三次同余仅在模 $p^{\lceil e/3 \rceil}$ 下至多 3 根。**1 行修复**：改用 Step 0 已给出的无平方因子部 $s_* = \prod_{p \parallel s, p \nmid a} p \gg T^{5-4\eta} \gg T^{1+\Delta} = J$；由 $(u, 0, v)$ 在 $\Lambda$ 中本原及 $(s_*, d) = 1$ 自动得 $\gcd(u, v, s_*) = 1$，CRT 直接给出 $3^{\omega(s_*)} = O_\varepsilon(T^\varepsilon)$ 解（无需除以 $\gcd(u, v)$）。
   - $J \ne Z$ 窄带项 $A P \max(J,Z) V / \min(J,Z)^3 = T^{8+2\Delta}$ 与主项 $T^{12+\frac{2}{3}\Delta - 4\beta_*}$ 核验无误。
4. **Step 4 与 Lemma 1.4（二次曲面 2D Hilbert 函数 $d'$-adic 行列式）**：`PROVED`（**完全无懈可击**）。
   - $d_S \ge 3$：Pila (1995) Thm A 给 $O_\varepsilon(L^{4/3+\varepsilon})$，乘壳层胞格数 $T^{12-2\Delta-3\beta}$ 得 $T^{12-\frac{2}{9}\Delta - \frac{5}{3}\beta + \varepsilon} \le T^{12-\frac{2}{9}\Delta+\varepsilon}$（对 $\beta \ge 0$ 严格递减）。
   - $d_S = 1$（平面）：变-$s$ 与恒定-$s$（$2\times 2$ 物理 Jacobian 精确为 $\pm d^3$，与 $s_*$ 互素）的 $\Delta_{\max}$ 精确通过。
   - **Lemma 1.4 ($\tilde{d} = 0$)**：$\lambda_3 > C_0$ 胞格已归平面分支，故剩余胞格皆满足 $\|v_i\|_{\rm sc} \le 2\lambda_3 \le 2 C_0$，从而 $s'(\ell)$ 系数 $\le T^{O(1)}$；若 $Q$ 由点集唯一确定则 $9 \times 10$ 子式高 $O(L^{18})$，整除恒等式 $(d' u_p)^2 Q = s'\tilde{A} + \tilde{c}_0$ 导出 $s' \mid \tilde{c}_0 \ne 0$，得 $O_\varepsilon(L T^\varepsilon)$ 点。
   - **Lemma 1.4 ($\tilde{d} \in \{1, 2\}$)**：
     - **过滤同构**：$\pi: \mathbb{Q}[\ell] \to \mathbb{Q}[\ell_1, \ell_2]$（消去 $s'$）对任意 $r \ge 0$ 与 $\tilde{d} \in \{1, 2\}$ 均诱导精确同构 $\mathbb{Q}[\ell]_{\le r}/(\mathbb{Q}[\ell]_{\le r} \cap (Q, s')) \xrightarrow{\sim} \mathbb{Q}[\ell_1, \ell_2]_{\le r}/(\tilde{Q}\cdot \mathbb{Q}[\ell_1, \ell_2]_{\le r-\tilde{d}})$——特别验证了 $\tilde{d}=1$ 时任意 $g = \tilde{Q}h \in \mathbb{Q}[\ell_1,\ell_2]_{\le r}$ 本身即落于 $\mathbb{Q}[\ell]_{\le r} \cap (Q, s')$（尽管 $Qh$ 与 $s'L_1 h$ 各为 $r+1$ 次，其最高次项精确抵消！）。
     - **线性无关性**：原文的 Cohen–Macaulay 无混性证明严格成立；审稿员另附更简短的 2 行 UFD 证明：对 $g_m R_0^m \in (Q, s')$ 施加 $\pi$ 得 $\tilde{Q} \mid \pi(g_m)\pi(R_0)^m$ 于 UFD $\mathbb{Q}[\ell_1, \ell_2]$ 中，因 $\pi(R_0) \propto hb^2 + a$ 不可约 3 次而 $\deg \tilde{Q} = \tilde{d} \le 2$，故 $(\tilde{Q}, \pi(R_0)) = 1 \implies \tilde{Q} \mid \pi(g_m) \implies g_m \in (Q, s')$（包含相切非约化 $\tilde{Q} = L^2$ 情形！）。
     - **无 $\mathrm{lc}(Q) \bmod d'$ 假设的 $(d')^{V_0} \mid \det$**：展开 $\det(\widetilde{M})$ 为普通单项式列向量行列式 $\det(v_{\beta_1},\dots,v_{\beta_N})$ 的 $\mathbb{Z}_{(d')}$-线性组合；凡在 $\mathbb{Q}[\ell]/(Q)$ 线性相关者直接在 $\mathbb{Q}$（从而 $\mathbb{Z}$）上恒等为零，完全绕开 $Q \bmod d'$ 的坏约化问题；幸存项满足 $n_{\le k} \le H_S(k) = (k+1)^2$，由 Abel 求和强制 $\sum |\beta_c| \ge B_0$，给出精确赋值 $\ge V_0$。
     - **独立极端对抗检验（本审稿员新增）**：原脚本 `pts_dt1` 中 $Q = s'\ell_1 - \ell_2$ 模 $d'$ 退化为线性而获额外赋值（117 vs 19）。审稿员构造**无退化额外赋值**的 $\tilde{d}=1$ 二次曲面 $Q = \ell_1 \ell_3 - \ell_2 = 0$（$s' = 1 + d'\ell_3$，故 $Q|_{s'=0} = -\frac{1}{d'}\ell_1 - \ell_2$ 为 1 次，但 $Q \bmod d'$ 仍为 2 次！），在 $d'=1009, D_q=6$（$N=55, V_0=19$）上实测 $v_{1009}(\det) = 22 \ge 19$；破坏 $d' \mid (R_0)_3$ 后跌至 $v_{1009}(\det) = 18 < 19$，严格验证 Lemma 1.4 在最恶劣 $\tilde{d}=1$ 构型下依然成立！
   - **开邻域稳定性**：独立确认 16 角点 $\pm 1/200$ 处其余未在脚本断言的宽度、全部 3 个子式、$2B > A+Z$ 与窄带项均以大余量满足，量词顺序 $\forall \delta, \Delta_0 \, \exists \mathcal{U}$（$\varepsilon_{\rm nbhd} < \frac{2}{23}\delta$）完全正确。

### 1.2 Proposition 2.1、Proposition 2.2 与 §3 障碍定理 — **PASS (`PROVED`)**
- **Prop 2.1**：$Q(b+ah) = Q(b) + ah(s-2b) - a^2 h^2$ 与模 $a^2$ 塌缩严格成立；对奇素数 $p \mid a_{\rm sf} s_{\rm sf}$（含 $p = 3$！），模 $a$ 与模 $s$ 有理相位的极点阶均为 $2 < 3 \le p$（线性完备化项在 $\infty$ 仅添 1 阶极点），无 Artin–Schreier 退化，Bombieri–Weil 严格适用；$|S_{a,s}(\nu)|^2$ 中 $(a_{\rm pow} s_{\rm pow})^{1/2}$ 平均仍为 $O(N\log N)$，给出 $T^{13.75+\varepsilon}$ 与 $T^{18.5+\varepsilon}$；$L_0 \le B/a = T$ 精确锁死 $T^{4.5}$ 对角壁垒。
- **Prop 2.2**：因 $(s+a, a^2 s) = 1$，$F(b) \bmod a^2 s$ 单射条件实为 $a^2 s \ge s^2/2 \iff a^2 \ge s/2$（第 213 行原文已自行修正）；$|h_1-h_2| \le T^{3-\delta}$ 中即使 $s$ 含素数幂，$h_2 b_2^2 \equiv -a \pmod s$ 因 $(a, s) = 1$ 仍仅涉及单位平方根，至多 $2^{\omega(s)+1} \xm 1$ 个解；$\mathrm{lcm}(d_1, d_2) \ge g_Q/\gcd(g_Q, 2(s_1+2a))$ 严格成立。
- **§3 障碍**：固定 $(a, s)$ 第一象限锥障碍、固定 $(a, b)$ 一元 $5/441$ 与二元 Boneh–Durfee/Herrmann–May 障碍、单超曲面局部与 Salberger 全局空洞性均准确无误。

---

## 2. 对 `#54` (`c3-r2-moments-analytic`) 的零信任逐项审稿

### 2.1 Theorem 1（$K_p$ 精确 Mellin–超几何变换与秩-4 澄清）— **PASS (`PROVED`)**
- 逐行独立重推全部换元（$z=1+kx^2, y=x/z, t=x-y$, Gauss 和分离, $a=Rb$）：$\chi=\chi_0$ 精确得 $\frac{p+1}{\sqrt{p}}$；$\chi^2 \ne \chi_0$ 精确得 4 分歧点 $\{0, -1, -\xi, \infty\}$ 的 1 变量 Weil 界 $|\widehat{K_p}^{\rm mult}(\chi)| \le 2\sqrt{p}$；二次特征 $\chi = \chi_2$ 经审稿员独立补算精确给出 $|\widehat{K_p}^{\rm mult}(\chi_2)| = \sqrt{p} + O(p^{-1/2})$，其贡献确实为 $O(p^{-1/2} K N_0 R_0) = O(T^3 w^2)$。
- $f'(y) = \frac{Ry^4 + (N-2R)y^2 + (N+R)}{(1-y^2)^2}$ 判别式为 $N(N-8R)$，确认 4 个单有限临界点与 Fourier–Deligne 泛型秩为 **4**，彻底澄清 `Dot-C3-46` §I 并解释 `#52` 的 $\max|K_p| = 3.642$ 与 $\mathbb{E}[K_p^4] \approx 2.934$。

### 2.2 Proposition 1.2（Mellin–Parseval 障碍）与 §1.3（稠密侧素模四阶矩）— **PASS（含论证修复 #2 与笔误 #3）**
- **论证修复 #2（Prop 1.2(2) 第 145 行，结论真但原 1 行证明有缺口）**：
  - 原文写 *"当 $x^2 \not\equiv y^2 \bmod p$ 时内 $c$-和有两异单极点故为 $O(\sqrt{p})$"*，若对 $p^2$ 对 $(x, y)$ 直接加绝对值，得到的是 $\frac{1}{p} \cdot p^2 \cdot \sqrt{p} = p^{3/2}$，**无法**推出 $\sum_{c} K_p(c; -n_1, r_1)\overline{K_p(c; -n_2, r_2)} = O(\sqrt{p})$。
  - **审稿员精确修复**：对 $x, y \ne 0, x^2 \ne y^2$ 换元 $y = \lambda x$（$\lambda \ne 0, \pm 1$）、$u = c x^2$，**先执行关于 $x \in \mathbb{F}_p^\times$ 的线性指数和**：
    $$\frac{1}{p}\sum_{\lambda \ne 0, \pm 1}\sum_{u \ne -1, -\lambda^{-2}}\sum_{x \in \mathbb{F}_p^\times} e_p\!\left(\left(r_1 - \lambda r_2 - \frac{n_1}{1+u} + \frac{\lambda n_2}{1+\lambda^2 u}\right)x\right) = \#\mathcal{C}(\mathbb{F}_p) - p + O(1),$$
    其中 $\mathcal{C} : (r_1 - \lambda r_2)(1+u)(1+\lambda^2 u) - n_1(1+\lambda^2 u) + \lambda n_2(1+u) = 0$ 在 $(n_1, r_1) \ne \pm(n_2, r_2)$ 时为一般不可约曲线，由 Weil 曲线点数定理 $\#\mathcal{C}(\mathbb{F}_p) = p + O(\sqrt{p})$ 即得 $O(\sqrt{p})$（审稿员实测 $p = 47, 101, 199$ 得 `diff_r` 和值精确为 $7 - 2/47$, $5 - 2/101$, $11 - 2/199$，小数部分精确暴露整点数减 $p$ 的结构！）。且作为障碍命题的下界，对角本身已给出 $\gg N_0 R_0$。
- **笔误 #3（Prop 1.2(1) 第 139 行）**：Paley–Zygmund / Hölder 给出 $\frac{1}{p-1}\sum_\chi |A_p(\chi)| \ge \frac{(\mathbb{E}|A|^2)^{3/2}}{(\mathbb{E}|A|^4)^{1/2}} \gg \frac{K^{3/2}}{K\sqrt{\log K}} = (K/\log K)^{1/2} = T^{3/2}(\log T)^{-1/2}$；原文公式中多写了一个立方 $(K^3/\log K)^{1/2}$，修正为 $(K/\log K)^{1/2}$ 后与紧随的 $T^{3/2}(\log T)^{-1/2}$ 一致。
- **§1.3（稠密侧四阶矩素模归约）**：对角 $T^{-1/4}$ 节省为 `PROVED`，非对角 $(A^3/(BM))^{1/8}$ 正确标注为 `CONDITIONAL`（依赖四重 GKR 关联），临界点 $K = \sqrt{H} \iff Z = 1$ 的几何统一非常清晰。

### 2.3 Theorem 2（Chart I / II / III 障碍）— **PASS (`PROVED`)**
- Chart II $k$-步 $q$-vdC（$k \ge 2$）：不仅不完备区满足 $\sum \kappa_j < 6k+14-2^{k+2} \le 10 < 11$，审稿员还补检了完备区 $\kappa_{k+1} \le 6$（需 $\kappa_{k+1} > 2^{k+1} \ge 8$，亦不可能），故严格无解。
- Chart II $2r$-Hölder（$r \ge 2$）空窗、对称 $(r,s)$-Hölder 四象限全局最小值 $\frac{123}{22} > 5$（在 $r=s=11/3$ 处取得）、Chart I $a$-平移零重叠 $\kappa=2$、联合 $(a,k)$ 椭圆曲线光滑性（$Z=1$ 与无穷远 3 点均光滑！）与 $T^{27/4}$ 净亏、Chart I $\leftrightarrow$ Chart III 精确 Kloosterman 对偶，全部无误。

### 2.4 Theorem 3（`Dot-C3-47/51` 中位数字局域化与 $T^{13+\varepsilon}$ / $T^{12.5}$）— **PASS (`PROVED`，附精确措辞备注 #4)**
- 奇偶 $a$ 统一的 $\phi_a(h_0 + av, k) \bmod a^3$ 线性化（偶 $a$ 巧用 $\frac{a^3}{2}v^2 \equiv \frac{a^3}{2}v \pmod{a^3}$ 导致奇 $\nu_0$ 中心移至 $a/2$）、$\psi_a(b_0 + ai) \equiv \psi_a(b_0) - a\bar{b}_0^2 i \pmod{a^2}$（审稿员专门核验偶 $a$ 时 $-\frac{a}{2}(b_0+ai)^{-2}$ 的 $i$-项为 $-a^2 \bar{b}_0^3 i \equiv 0 \pmod{a^2}$ 确实消失！）、全 $g < a$ 一致界、带内局部 $L^2 \ll_\varepsilon T^{11+\varepsilon}$ 与泛型无符号界改进至 $T^{13+\varepsilon}$，全部严格无误。
- **措辞备注 #4（Part (5) $T^{12.5}$ 无符号障碍）**：$\phi_a \bmod a^3$ 单射与 Parseval $\sum |V^{\rm sm}|^2 \asymp T^{21}$ 均 `PROVED`，严格给出任意 Hölder/RMS 包络界（如 $\|V\|_2 \|U_B\|_4 \|U_C\|_4 \ge T^{20.5} \implies T^{12.5}$）的精确下限 $T^{12.5}$；但 Parseval 本身不排除 $|V^{\rm sm}|$ 与 $|U_B^{\rm sm} U_C^{\rm sm}|$ 在 $T^{10}$ 活跃带内支撑几乎不交的极端假设，故应准确表述为 **Hölder/RMS 无符号障碍**。

### 2.5 Theorem 4（$S_4, S_3, S_2^{\rm full}$ 与 $S_{\rm HB3}$ 14 分拆）— **PASS (`PROVED`)**
- 直接调阅 `origin/main:Dot-C3-09` 核实 $Q = T^{10} \ge A^2 = T^8$ 满足前提，确认 $S_4^{\rm SI} \ll_\varepsilon T^{20+\varepsilon}$ 与 $S_4^{\rm rel} \ll_\varepsilon T^{19+\varepsilon}$（$N \ll_\varepsilon T^{12.25+\varepsilon}$）；手工重推 $S_4$ 三元恒等式、$S_2^{\rm full}$ 全部三条精确双曲恒等式及 $S_{\rm HB3}$ 14 种分拆，全部无误。

---

## 3. 本审稿员独立复跑验证回执（`FINITE-CHECK`）

所有 4 份 Phase 2 验证脚本均由本审稿员使用 `python -B` 独立复跑通过（全部 `EXIT=0`）：
- `verify_moments_analytic.py` (sha256 `ec779926f34eae77883a7b94d909e1198fb02fb6e08d514677ca4cd7eb65a47d`): `EXIT=0`
- `energy_geom_factorable_a_verify.py` (sha256 `d910694b54fb9880946972a3472216a0a7c6d324d77104be5b4641150c28315b`): `EXIT=0`
- `energy_geom_qvdc_verify.py` (sha256 `cb5b03a0ea7ce8b2df381cda259f3e4d360bbdafd61d30f0513d7e653a34aeb9`): `EXIT=0`
- `energy_geom_coppersmith_check.py` (sha256 `0d812d0c828313440ddc90f4f13290d102f103f921dea2f9325165e463723a5b`): `EXIT=0`
- 审稿员新增对抗测试（无退化额外赋值 $\tilde{d}=1$ 二次曲面 $Q = \ell_1\ell_3 - \ell_2$ 模 $d'=1009, D_q=6, N=55, V_0=19$）：正例 $v_{1009}(\det) = 22 \ge 19$，反控（破坏 $d' \mid (R_0)_3$）$v_{1009}(\det) = 18 < 19$，通过。
- 审稿员新增 Prop 1.2(2) 两点关联检验（$p \in \{47, 101, 199\}$）：`same` $\asymp p$，`diff_r`/`prop_lam2`/`generic` 均 $O(\sqrt{p})$ 且精确呈整点数减 $p + O(1/p)$ 形态。
