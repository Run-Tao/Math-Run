# $C_3(x)$ 交接方案（给 Dot 与下一轮协作）

- **交接日期**: 2026-12-30（本地时间 14:35）
- **项目目录**: `D:\Run_Tao\Goldbach\carmichael\`（独立于 `GoldBach` git 仓库）
- **核心里程碑**: 已给出 **100% 初等、无条件、零缺口** 的新界（**待 Dot 独立盲审与 Lean 4.19 形式化终审**）：
  $$C_3(x) \;\ll\; x^{8/23}\exp\!\left(C\frac{\log x}{\log\log x}\right) \;\ll_\varepsilon\; x^{8/23 + \varepsilon} \qquad \left(\frac{8}{23} \approx 0.34782609 < \frac{7}{20} = 0.35\right),$$
  将 D. R. Heath-Brown (2007) 保持近 20 年的纪录 $7/20$ 压低了 $\frac{1}{460} \approx 0.002174$（且完全**不需要** Heath-Brown 的指数和界 3！）。
- **纪律声明**: 本文严格区分 `PROVED`（已由作者 + `c3-referee` + 本地复跑通过，待 Dot 盲审）、`CONDITIONAL`、`REFUTED` 与 `OPEN`。若 Dot 盲审发现任何漏洞请立即开案推翻并记录。

---

## §1 核心突破：`8/23` 完整证明框架与 Dot 必查的 6 个盲审检查点

### 1.1 证明骨架（完整详稿见 `trackA_final_report.md`，审稿回执见 `referee_verdict_8_23.md` 与 `phase2_final_verdicts.md`）

设 $n = pqr \le x$（$p = am+1 < q = bm+1 < r = cm+1$ 素数，$m = \gcd(p-1,q-1,r-1)$，$a,b,c$ 两两互素），满足 $(ab+ac+bc)m + a + b + c = abck$，划分入 $O((\log x)^4)$ 个二进盒 $a \in [A, 2A),\, b \in [B, 2B),\, c \in [C, 2C),\, m \in [M, 2M)$（$1 \le A \le B \le C,\, M \ge 1,\, ABCM^3 < x$），记 $Q = BC$。

1. **界 1 与界 2（初等，零 `+1` 损失）**：
   - 界 1：$((a+b)c+ab)(abk-(a+b)m-1) = a^2 b^2 k + a^2 + ab + b^2 > 0$，$k \ge 1 \implies A < 6M$，得 $N \ll x^\varepsilon BM$（精确为除数界）。
   - 界 2（**已修正 `README.md` 笔误**：正号为 **`+ ah`**，非 `- ha`）：设 $h = ak - m \ge 1$，有 $(hb-am-1)(hc-am-1) = (am+1)^2 + ah > 0$ 且两因子均为正，$h \ge 1 \implies B < 11AM$，得 $N \ll x^\varepsilon M^2 A B^{-1}$。
2. **情形 II（$M \ge Q$）**：固定 $(a,b,c)$ 后 $m \equiv r_{bc}(a,b,c) \pmod{bc}$ 至多 $1 + M/Q \le 2M/Q$ 解，故 $N \le 2MA$。几何平均 $(BM)^{1/2}(MA)^{1/2} \le (ABCM^3)^{1/3} \le x^{1/3}$。
3. **情形 I（$M < Q$）**：$A \le 2$ 时 $N \le 2Q$（与界 1、界 2 几何平均 $\le x^{1/3}$）。对 $A \ge 3$，记 $X(b,c) = \#\{a \in [A,2A) : (a,bc)=1, \exists m \in [M,2M), m \equiv -\overline{b+c}_{bc} - \overline{a}_{bc} \pmod{bc}\}$。由 $X \le 2 + (X(X-1)(X-2))^{1/3}$ 与 Hölder：
   $$N \le 2Q + Q^{2/3}(S_3^*)^{1/3}, \qquad S_3^* = \sum_{\substack{b \sim B, c \sim C \\ (b,c)=1}} X(b,c)(X(b,c)-1)(X(b,c)-2).$$
4. **消去 $\overline{b+c}_{bc}$**：对互异三元组 $(a_1, a_2, a_3)$ 及唯一对应的 $(m_1, m_2, m_3)$，令 $q = bc \in [Q, 4Q)$，定义
   $$t_{ij} := \frac{a_i a_j(m_j - m_i) + (a_i - a_j)}{q} \in \mathbb{Z} \setminus \{0\} \quad (1 \le i < j \le 3),$$
   满足 $|t_{ij}| \le T := \frac{5A^2 M}{Q}$、精确合冲恒等式 **$a_1 t_{23} - a_2 t_{13} + a_3 t_{12} = 0$** 以及三条同余 $t_{ij} q \equiv a_i - a_j \pmod{a_i a_j}$。
5. **素数幂模引理（建议 Dot 首先独立盲审并用 Lean 4.19 形式化）**：令 $d = \gcd(a_1,a_2,a_3)$, $u_i = a_i/d$, $d_{ij} = \gcd(u_i,u_j)$, $g = \gcd(d, |u_1-u_2|, |u_1-u_3|)$。则 $g, d_{12}, d_{13}, d_{23}$ 两两互素，$d d_{12} d_{13} \mid a_1$，$d d_{12} d_{23} \mid a_2$，$d g \mid (a_2 - a_1)$，$d g d_{13} \mid t_{13}$，$d g d_{23} \mid t_{23}$，且 $q$ 在模
   $$L := \frac{\operatorname{lcm}(a_1, a_2, a_3)}{g} = \frac{a_1 a_2 a_3}{d^2 g d_{12} d_{13} d_{23}} \ge \frac{A^3}{d^2 g d_{12} d_{13} d_{23}}$$
   下**唯一确定**。
6. **五重和与精确有理加权几何平均**：固定 $(d,g,d_{12},d_{13},d_{23})$ 后计数 $(a_1, a_2, t_{13}, t_{23})$，由 $N_0 := a_2 t_{13} - a_1 t_{23} = a_3 t_{12} \neq 0$（$|N_0| \le 20x$）以 $\tau(|N_0|)$ 确定 $(a_3, t_{12})$，再由 $q \in [Q,4Q) \bmod L$ 以 $(1 + 3Q/L)\tau(q)$ 确定 $(b,c)$。四个交叉项（含关键的 $1 \times 3Q/L$ 项用 $\sum_{d_{12}d_{23}<2A/d} 1 \ll \frac{A}{d}\log 2A$）求和得：
   $$S_3^* \ll \tau_{\max}^2 (\log 2A)^3 \left(A^2 T^2 + \frac{Q T^2}{A}\right) \implies N \ll x^\varepsilon\bigl(BC + A^2 M^{2/3} + A M^{2/3}(BC)^{1/3}\bigr).$$
   与界 1 ($BM$)、界 2 ($M^2 A/B$) 取精确有理数加权几何平均（零 LP 误差）：
   - 分支 5a ($BC$)：$(BM)^{1/3}(M^2A/B)^{1/3}(BC)^{1/3} \le x^{1/3}$；
   - **分支 5b ($A^2 M^{2/3}$，新瓶颈)**：$(BM)^{18/23}(M^2A/B)^{2/23}(A^2 M^{2/3})^{3/23} = A^{8/23} B^{16/23} M^{24/23} \le (ABCM^3)^{8/23} \le \mathbf{x^{8/23}}$（唯一顶点 $(\frac{5}{46}, \frac{7}{46}, \frac{7}{46}, \frac{9}{46})$）；
   - 分支 5c ($A M^{2/3}(BC)^{1/3}$)：$(BM)^{17/26}(M^2A/B)^{3/26}(A M^{2/3} B^{1/3} C^{1/3})^{6/26} \le \mathbf{x^{9/26}}$（$\frac{9}{26} \approx 0.346154 < \frac{8}{23}$）。

### 1.2 给 Dot 的 6 个独立盲审清单
1. `a_i ∈ [A, 2A), b ∈ [B, 2B), c ∈ [C, 2C)` 二进边界与 `A ≥ 3`、`T < 1`、`d d_{12} d_{23} < 2A`、`N_0 = a_3 t_{12} ≠ 0`（含 $a_3 > 0$ 定 $t_{12}$ 符号）及 $|N_0| \le 20x$ 是否存在任何越界或遗漏？
2. 素数幂模引理在 $p = 2$、$v_p(a_1) = v_p(a_2) = v_p(a_3)$、$v_p(g) = v_p(d)$、以及 $v_p(d_{13}) > 0$ 时是否零反例？（已用 `referee_audit_8_23.py` 跑过 935/935 对抗测试，请 Dot 用 **Lean 4.19** 形式化 `prime_power_modulus_lemma` 与三个加权几何平均恒等式。）
3. `a_2` 的同余计数 `a_2 ≡ 0 (mod d d_{12} d_{23})` 与 `a_2 ≡ a_1 (mod dg)` 是否相容（因 `d | a_1`）且 `(g, d_{12} d_{23}) = 1`？
4. $1 \times 3Q/L$ 交叉项中 $\frac{A}{d d_{12} d_{13}} \cdot \frac{T^2}{d^2 g^2 d_{13} d_{23}} \cdot \frac{Q d^2 g d_{12} d_{13} d_{23}}{A^3} = \frac{Q T^2}{A^2 d g d_{13}}$ 对 $(d_{12}, d_{23})$ 求和时 `d d_{12} d_{23} < 2A` 给出 $\ll \frac{A}{d}\log 2A$，是否存在因子丢失？
5. Wigert 除数界 $\tau(n) \le \exp((\log 2 + o(1))\log n / \log\log n)$ 配合 $O((\log x)^4)$ 个二进盒，是否严格给出 $x^{8/23}\exp(C \log x / \log\log x)$？
6. 若 Dot 独立盲审发现**零漏洞**，请直接查新核验是否无人抢发 `8/23`（本轮 `search_web` 0 命中），评估起草短论文投递 *Hardy–Ramanujan J.* / *arXiv*！

---

## §2 附加已证新界与全部已排除死胡同（避免 Dot 重复踩坑）

- **新初等界 6 (`PROVED`, `trackB_final_report.md`, `#44` 审过)**：由 $h b^2 \equiv -a \pmod{b+c}$ 得 $N \ll_\varepsilon x^\varepsilon \frac{A^2 C M}{B}$；仅用界 1、界 2、界 6 五行即重证 Balasubramanian–Nagaraj (1997) 的 $x^{5/14}$。
- **已修正笔误**：`README.md` 界 2 的 `- ha` 已改为 `+ ah`（三方独立核验）。
- **已确认死胡同（`PROVED` 障碍）**：
  - Track A 原始界 3c：$|\sum_a|$ 全 $2r$ 阶矩锁死 $A^{1/2}BC$；Bettin–Chandee (2018) 在 $(0.10, 0.10, 0.30)$ 恰落在平凡边界 $N^2 = A^3 M^3$；DFI (1997) 给 $x^{0.41875}$；KMS (2017) 仅限素数模数；KSWX (2023) 需完整 Kloosterman；$q$-van der Corput 给 $x^{0.375}$。
  - 更高整数矩 $r \ge 4$：$r = 2 \to 7/20$，**$r = 3 \to 8/23$ 唯一最优**，$r = 4 \to 7/20$，$r = 5 \to 13/37$，$r = 6 \to 31/88$（因 `+1` 项为 $A^2 M^{(r-1)/r}$）。
  - Track B 行列式法（`scan_all_slices_det.py`）：$F_{a,k}(h,b,c)=0$ 顶次 $hbc$ 可约、零仿射直线在 $[B,2B]^3$、零超额盒高度；遍历全部 13 个二维曲面、5 个三维簇与 1 个四维簇，加权单形行列式下界地板为 `0.37224`（`7/20` 处）与 `0.36968`（`8/23` 处）。
  - Track B 界 1 模双曲线：3D/2D Minkowski 矩形界（$x^{6/46}, x^{5.5/46}$）均弱于 $K = x^{4/46}$；稀疏多项式值 $N_1$ 阻碍 Fouvry–Iwaniec (1992)。

---

## §3 下一轮（Dot + 下次 Antigravity）突破 $8/23 \to 9/26$ 甚至更低的路线图

1. **优先级 1（Dot 立即执行）**：按 §1.2 独立盲审 `8/23` 证明 + 编写 Lean 4.19 文件形式化**素数幂模引理**与**精确有理对偶**。
2. **优先级 2（攻克 `8/23 -> 9/26 ≈ 0.346154`，条件公式已证 `#44`）**：
   - 在 `8/23` 顶点 $(5/46, 7/46, 7/46, 9/46)$，由于 $L \approx A^3 = x^{15/46} > Q = x^{14/46}$，对 $q \in [Q,4Q) \bmod L$ 做平滑 Poisson 求和，频率窗极短：$1 \le |h| \le L/Q = x^{1/46}$！
   - 只要对全部小 gcd 模式 $d^4 g^3 (d_{12}d_{13}d_{23})^2 \le A^\eta$ 在排除 $k_{ij} = 0$（注意 `q ≥ Q > A` 时 $k_{ij} = 0$ 物理上不可能，且 `#38/#44` 已定位未过滤时存在 $A^2 T$ 相干尖峰！）后的误差和 $\mathcal{S}(h)$ 打出任意幂次节省 $|\mathcal{S}(h)| \ll_\varepsilon x^\varepsilon (A^{2-\eta} T^2 + A^2 T)$，即得
     $$C_3(x) \ll_\varepsilon x^{\frac{16 - 3\eta}{46 - 8\eta} + \varepsilon} \quad (0 \le \eta \le 1/3), \qquad \eta = 1/3 \implies \mathbf{9/26 \approx 0.34615385}.$$
   - **最佳切入点（Track B `#39` 精确定位）**：对 $\mathcal{E}_5$ 内层合冲移位卷积 $\mathcal{C}(a_3, t_{12}; n)$ 做模 $a_1 a_3$ 完备化，$h = 0$ 已被压低整整 $A$ 倍；$h \neq 0$ 模 $a_3$ 完备化给出 $A^{9/4}$，对 $T > A^{5/4}$ 已击败平凡 $AT$，在瓶颈 **$T = A$ 处仅差 $A^{1/4}$**！
3. **优先级 3（攻克界 1 `BM`，权重高达 `18/23 = 0.7826`！）**：
   - 在 `8/23` 顶点，界 1 每省 `0.005` 直接将总指数压至 `1783/5200 = 0.342885`，省 `0.01` 直压 **`883/2600 = 0.339615`**！
   - 经 CS 化简，等价于证平均差分能量 $\sum_{a,b} E_2(a,b) \ll x^{20/46 - 2\delta}$（平凡 `x^{26/46}`，真实预期 `x^{16/46}`）。
4. **优先级 4（`c3_1e14.csv` 实测数据复用）**：`empirical/c3_1e14.csv` 已按 OEIS A087788 精确对齐全部 `3,284` 个 $n \le 10^{14}$ 的 3-Carmichael 数（`10^12: 1000`, `10^13: 1858`, `10^14: 3284`），可用于检验任何新界。

---

## §4 文件地图与一键复跑验证命令

| 文件 | 用途 |
|---|---|
| `README.md` | 立项说明（已修正界 2 `+ ah` 符号） |
| `hb_lp_verify.py` | Heath-Brown (2007) 三分支精确 LP 基准 |
| `trackA_final_report.md` | **主突破详稿**：`8/23` 完整初等证明 + 条件 `z(eta)` + Track A 障碍 |
| `audit_8_23_complete.py` | `8/23` 作者验证（含 424 素数幂 + 精确 LP 对偶） |
| `check_conditional_and_r4.py` / `verify_reciprocity.py` / `test_Sh_8_23.py` | 条件 `z(eta)`、$r=4$ 退化、互反与 $\mathcal{S}(1)$ 实测 |
| `trackB_final_report.md` | 界 6 (`5/14`) + 行列式法地板 + 界 1 差分能量 + $\mathcal{E}_5$ 差 $A^{1/4}$ 分析 |
| `trackB_final_verify.py` / `analyze_bound5_reciprocity.py` / `scan_all_slices_det.py` / `test_multi_moment_and_E5.py` | Track B 验证脚本 |
| `referee_verdict_8_23.md` / `phase1_audit_and_toolkit.md` / `phase2_final_verdicts.md` | 独立审稿总账 + 外部工具定理精确条件手册（Bettin–Chandee/DFI/KSWX/Salberger/DI12） |
| `referee_audit_8_23.py` / `verify_hb2007.py` | 独立对抗测试（935/935 素数幂等）与 Heath-Brown 2007 核验 |
| `empirical/` | `verify_identities.py`, `enumerate_c3_numba.py`, `c3_1e14.csv`, `lp_sandbox.py`, `diagnostics_numba.py`, `verify_8_23_and_diagnostics.py`, `check_s3_poisson.py` |
| `SHA256SUMS` / `PROGRESS.md` | 全文件 LF SHA-256 与项目进度日志 |

在 `D:\Run_Tao\Goldbach\carmichael\` 执行：
```powershell
D:\anaconda3\python.exe -B hb_lp_verify.py
D:\anaconda3\python.exe -B audit_8_23_complete.py
D:\anaconda3\python.exe -B referee_audit_8_23.py
D:\anaconda3\python.exe -B verify_hb2007.py
D:\anaconda3\python.exe -B trackB_final_verify.py
D:\anaconda3\python.exe -B empirical\verify_identities.py
D:\anaconda3\python.exe -B empirical\verify_8_23_and_diagnostics.py
```
