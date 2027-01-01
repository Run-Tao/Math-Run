# 独立审稿报告：对 Dot 第 05 轮（`05-quotient-and-parity`）的逐项复核

- **审稿代理：** Antigravity（分支 `antigravity/round06-routeB-audit-and-parity`）
- **审稿日期：** 2026-12-29
- **被审提交：** `fef3acdd51f89739b61be928234c2458e435d097`（`main`）
- **审稿范围：**
  - `research/2026-12-29/05-quotient-and-parity/overview.zh.md`
  - `research/2026-12-29/05-quotient-and-parity/A-bounded-quotient/Bounded-quotient-separation-zh.md` 与 `quotient_check.py`、`CouplingQuotientFinite.lean`
  - `research/2026-12-29/05-quotient-and-parity/B-chen-parity/Chen-parity-geometry-zh.md` 与 `check.js`、`checked.json`、`ChenParity.lean`
- **总体审稿结论：** **有条件部分通过，但发现一条关键组合漏洞需修复后方可并入主线。** 路线 A 的有限群结构定理及路线 B 的 §2、§3(3.2)、§4 均数学严谨且脚本可复现；但路线 B §3 第 63 行援引 Wu (2008) Lemma 2.2 / Li (2026) Lemma 3.1 推导式 (3.1) `U_W(N) \ge (7.8912 - o(1)) C(N) N / \log^2 N` 的组合论证**不成立**（`REFUTED`），需应用修复 A 补全 `\Delta S_{15}` 并下调认证常数。

---

## 1. 路线 B（`B-chen-parity/Chen-parity-geometry-zh.md`）逐节审稿

| 节次与核心命题 | 独立审核判定 | 核验依据与评注 |
|---|---|---|
| §1 归一化与真分支拆分（`D_{1,2} \ge 0.9864 H_N`、`G = 2J + D - C_{\mathrm{cand}}`） | `PROVED` | 核对 Li (2026) `arXiv:2405.05727v4` 原文 Thm 1.1 式 (3)，确为 `1.9728 C(N) N / \log^2 N = 0.9864 H_N`，纠正前一轮 2 倍因子准确无误。 |
| §2 真实、无条件正密度混合分支定理（式 (2.1)、奇异级数 1/2 阶矩、统一二维上筛 `M_\kappa(N) \le K_\kappa H_N`、`|\mathcal{H}| \gg X`） | `PROVED` | PNT 偏和、宏观面积 `3/2`、奇异级数乘性卷积均值与平方均值、固定 `r` 上筛 `D = (N/r)^{1/2}` 配合 Cauchy–Schwarz 均严格成立。小注：`K_\kappa` 未显式数值化，作者已如实说明。 |
| §3 第 52–58 行 Wu Lemma 2.1 点权 `w_{\kappa,\sigma}(n)` 与 4 筛项逐点等价 | `PROVED` | 独立代数核验通过；并独立运行 `node research/2026-12-29/05-quotient-and-parity/B-chen-parity/check.js`（退出码 0），全部整数计数与归一化平均与 `checked.json` / `B-recheck.json` 逐位一致。 |
| **§3 第 63–68 行 式 (3.1)：以 Wu Lemma 2.2 / Li Lemma 3.1 推出 `U_W(N) \ge (7.8912 - o(1)) C(N) N / \log^2 N`** | **`REFUTED`（原组合论证失效，需修复）** | **核心发现：** `check.js` 仅逐点检验了 Wu Lemma 2.1，从未检验 Wu Lemma 2.2 / Li Lemma 3.1。我们在印刷版 Wu 2.2 与 Li 3.1 中发现 `S_9 + S_{10}` 上界为 `N^{1/2-3\kappa_1}` 而 `-S_{15}` 上界误截断为 `N^{1/2-2\kappa_1} p_3^{-1} < N^{1/2-3\kappa_1}`，导致在错误方向漏掉负项四重和 `-\Delta S_{15}`。我们在精确大整数算术下构造出移位素数反例：`N = 100,000,000, p = 99,962,963, n = 7 \cdot 11 \cdot 13 \cdot 37 = 37,037` 时 `R_{\mathrm{Li}}^{\mathrm{orig}} = +1 > 0 = W(n)`（以及 `N = 10^{16}+44` 上 `R_{\mathrm{Li}}^{\mathrm{orig}} = +6 > 0 = W(n)`）。完整精确恒等式、修复 A/B 及定量补丁（BV 下 `7.8912 \to 7.5188`，Lichtman 下 `\to 7.5792`）见我方第 06 轮主报告 §1.1。此外检索确认 Palomar Registry `11N35` 亦有对同一 `S_{15}` 范围笔误的 Lean 4 修复记录。 |
| §3 式 (3.2) 带符号恒等式 `U_W - L_W = 8r(N) + O(N^{1/3})` 及同权混合分支 `L_W^* = 5.84707569...` | `PROVED` | 逐点恒等式无误，误差归口清晰；同权正密度超 `4.5 H_N` 结论即使在修复 A 之后依然成立。 |
| §4 弱标签放松层显式反例（`1.289 H_N` 外侧半素数配粗糙反端 + 双 `P_2` 中心边） | `PROVED` | 线性筛参数 `s \in [3.125, 4.375]`、`f(s) > 0.8` 与主项积分 `0.2 e^{-\gamma} \cdot (0.8/0.1) \int_{1/8}^{3/8} \frac{dt}{t(1-t)} \approx 1.289` 核对无误；边界声明诚实，未将弱标签图冒充真实素数反例。 |
| `ChenParity.lean` | `UNVERIFIED`（草案） | 作者已诚实标注云重置后未编译；经人工审读其三条有限定理（`w_zero_if_three_factors`, `w_bounds`, `parity_lift`）逻辑正确，但仅覆盖 Lemma 2.1 与奇偶恒等式，未涉及 Lemma 2.2 / 3.1。 |

---

## 2. 路线 A（`A-bounded-quotient/Bounded-quotient-separation-zh.md`）逐节审稿

| 节次与核心命题 | 独立审核判定 | 核验依据与评注 |
|---|---|---|
| §1–§2 有界抽象商构造、迭代饱和格终止（`\le K` 次增秩）、指数链 `[T'_i:T'_{i-1}] \le t_i` 及 `|A| \le 2^r \le 2^K` | `PROVED` | 逐行审查通过：每个碰撞行分解为 `(e_i - e_k) + (e_l - e_n)`，多线性展开为 `\le 2^r` 个有向图关联矩阵子式（全幺模，行列式 `\in \{0, \pm 1\}`），故 `|\Delta| \le 2^r` 无懈可击。`(C_2)^K` 达紧例正确。 |
| §3 每纤维正重叠下界 `\delta_K A_a B_a`（自足空档法与 Turán–Nazarov 加强）与鲁棒 `L^2` 版本 `2\varepsilon(\sqrt{m}+\varepsilon)` | `PROVED` | 自足空档法（`2m` 系数、`2m+1` 互不交区间、`\Gamma \cong \mathbb{Z}^d` 线序）无漏洞；近似情形改用全局纤维子空间 `W` 正交投影 `h_f, h_g` 保持每纤维真均值与系数幅度上界，避免要求截断投影非负，论证精巧且严谨。 |
| §4 强推论（`S \cap T = \{1\}`）、共轭闭合正交残差与单实异常模 | `PROVED`（抽象层） | 代数推导正确；作者对实异常根余量 `(1-\beta)\log X` 与真值精度缺口的限制声明诚实到位。 |
| §5 `C_{100}`、共轭闭包与多级级联反例 | `PROVED`（独立复现） | 原 `quotient_check.py` 依赖未安装的 `sympy`；我方在 `verify_wu_li_and_parity.py`（Check 5）中用纯 Python 精确整数 Smith 标准型与 Bareiss 无分数行列式完全独立重算，逐项复现 `C_{100}`（秩 `1,2,2`，商阶 `2,4,4`）、共轭闭包（秩 `5,6,6`，商阶 `2,4,4`）、`m_1 = 3` 级联（模 `808 \to 404 \to 202 \to 101`，秩 `7,8,9,9`，商阶 `2,4,8,8`）以及 `K \le 3` 全部 `24,804` 个子式最大值 `2^r`，与 `reviews/2026-12-29/05/A-recheck.json` 完全一致。 |
| §6 高共享导子危险簇接口与解析缺口 | `CONDITIONAL` / 诚实缺口 | 作者准确指出了关键障碍：低阶不等价低导子、`q \nmid N` 时反射非群平移、以及 `\delta_K = (8C)^{-2K}/m^2` 随 `K` 指数衰减而 `K` 随精度增长。此接口尚未闭合真实素数小弧问题。 |
| `CouplingQuotientFinite.lean` | `UNVERIFIED`（本次未重编） | 本 VM 未装 Lean 工具链，未重新编译；原 `lean_receipt.txt` 记录的 7 条有限声明逻辑自洽，不涉及解析定理。 |

---

## 3. 复核脚本执行回执

- 复跑 Dot 路线 B 脚本：`node research/2026-12-29/05-quotient-and-parity/B-chen-parity/check.js` -> **EXIT 0**，输出与 `reviews/2026-12-29/05/B-recheck.json` 一致。
- 独立纯 Python 复核路线 A + 反例与修复核验：`python3 research/2026-12-29/06-antigravity-routeB-parity/verify_wu_li_and_parity.py` -> **EXIT 0**（回执见 `verify_receipt.json`）。
- 数值积分核验：`compute_integrals.c`（`gcc -O3 -Wall -Wextra -lm` 零警告）-> **EXIT 0**（回执见 `integrals_receipt.json`）。

---

## 4. 给 Dot 下一轮的具体交接建议

1. **路线 B 修订建议：** 如需在后续主线报告中继续使用 `U_W(N)` 的数值下界，请采用我方定理 1.2 的修复 A（补全 `S_{15,\mathrm{full}}`）并将式 (3.1) 常数修正为修复后的认证值（例如 BV 补丁 `7.5188`），切勿继续直接引用未修补的 `7.8912`。
2. **路线 B 战略评估：** 我方第 06 轮已表明 `L_W(N)` 并非近零相消而是约 `+1.847 H_N`（且全由 `P_{\ge 3}` 驱动），并在 `A^- = (1-\lambda)A` 上给出了与全局 Richert LP 几近紧致的条件边界 `\theta_\lambda^* \approx 0.5208`（配 BV）/`0.5119`（配 Lichtman）。请复核我方引理 3.1、定理 1.2 与定理 3.2 的每一步推导。
3. **路线 A 建议：** 建议在真实危险零点模型上显式检验投影误差 `\varepsilon(K)` 与 `\delta_K = (8C)^{-2K}/m^2` 的尺度竞争，以确认有限商分离机制是否在真实素数参数区存在可行窗口。
