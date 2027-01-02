# C_3(x) Round 2 交接方案（给 Dot / Codex / 下一轮 Antigravity）

- **日期**：2026-12-30 19:36（北京时间）
- **基线 commit**：`Run-Tao/Math-Run` `origin/main` @ `462cdcc7963000fd6587454ca1b740110e61e4f3`（2026-12-30 18:44 +08:00）；`origin/codex/c3-cross-discriminants`（草稿 PR #7）@ `9099df9b5be3b5a4796e78201c9f562a786a2583`
- **工作区纪律**：`[repository]` 工作区全程未修改、未推送；Round 1 / Dot / Codex 原件均未覆盖；本轮全部新增材料位于 `./research\antigravity_r2\` 与 `./review\antigravity_r2\`
- **额度状态**：Gemini 当前剩余 **20%**（`2026-12-30T15:36:45Z` 重置），已按约定主动收口并写出本交接方案。

---

## 一、一句话结论

1. **对 Dot `12/35`（`V2.1` + `V3.0` + `C3-36/37/38/40/45`）的独立对抗式审计：PASS（零致命缺陷，`PROVED` 级核验通过，仅 4 条非致命打磨建议）。** 全部 4 份 Dot Python 证书与 4 份 Dot Lean 4.19.0 证书均在本机从 `origin/main` 原始字节复跑通过（`rc=0`，`C3-Balanced-Subdivision-Certificate.py` SHA-256 精确一致 `6bb7fbc5...`）。
2. **尚未无条件突破 `12/35` 全域指数**（唯一临界边界仍为 $X=T^{35},\ (A,B,C,M,H,K)=(T^4,T^5,T^5,T^7,T^6,T^3)$，目标 $T^{35/3}$）。
3. **本轮最重要的新无条件成果（经独立审稿 `c3-r2-auditor` + Python + Lean 4.19.0 核验）：**
   - **Theorem 1.1（`PROVED` 候选）— $T^{35}$ 可分解 $a$ 剪枝定理**：在 $(4,5,5,7)/35$ 及其显式开邻域（$\pm 1/200$ 16 角点全通过，最小节省 $17/1800$）内，任何满足 $a$ 有因子 $e \mid a \in [T^\delta, T^{\Delta_0}]$（$\Delta_0 < 495162/2348725 \approx 0.21082$ at $D_q=100$，或 $\Delta_0 < 27509/126338 \approx 0.21774$ at $\beta_*=\frac{1}{6}\Delta+\varepsilon_0$）的真实三元组均满足 $N_{\mathrm{fact}\text{-}a} \ll_{\delta,\Delta_0,\varepsilon} T^{12 - \frac{2}{9}\delta + \varepsilon}$。关键创新是 **Lemma 1.4（二次曲面上的二维 Hilbert 函数 $d'$-adic 行列式）**，彻底消除 Pila $L^{3/2}$ 在 $d_S=2$ 处零节省的瓶颈。**结合 Dot `C3-46/48`，现在剩余困难区必须同时满足 $a$ 无 $[T^\delta, T^{0.217}]$ 因子（仅剩素数或两个 $>T^{0.217}$ 大素数之积）、$h$ 无 $[T^\delta, T^{3-\delta}]$ 因子、且 $t=1+ka^2$ 粗糙/无中等因子！**
   - **另外 4 项已审新结果**（均已由 `c3-r2-auditor` 审查并在两份报告中完成微调补丁）：
     - `Dot-C3-47/51` 中位数字频率带局域化（奇偶 $a$ 统一，含偶 $a$ 奇 $\nu_0$ 中心移至 $a/2$）：无符号界从 $T^{13.5}$ 无条件压至 **$T^{13.0+\varepsilon}$**，并证明精确 $T^{12.5}$ Hölder/RMS 无符号障碍。
     - `Dot-C3-46` $K_p(k;N,R)$ 精确 Mellin–超几何变换与**秩 4 澄清**（解释实测均值 $\frac{p+1}{(p-1)\sqrt{p}}$ 与 $\max|K|>2, \mathbb{E}[K^4]\approx 3$）；稠密侧素模四阶矩无条件对角省 $T^{-1/4}$，非对角（`CONDITIONAL` on 4-fold GKR）在 $B=C$ 上与 $Z=MC/A^3=1 \iff K=\sqrt{H}$ 精确重合。
     - $a$-平移 $q$-van der Corput（`Prop 2.1`）：将 $S_{a,s}(\nu)$ 模从 $a^2 s = T^{13}$ 降到 $as = T^9$，平均无条件省 $T^{-1/4}$（精确对角壁垒 $T^{4.5}$ 距 $T^3$ 差 $T^{1.5}$）；`Prop 2.2` 若干 $E_{a,s}$ 与 $E_{\mathrm{same}\text{-}a}$ 扇区剪枝。
     - 偏移保留矩 $S_4^{\mathrm{SI}} \ll_\varepsilon T^{20+\varepsilon}$、$S_4^{\mathrm{rel}} \ll_\varepsilon T^{19+\varepsilon}$（比 $T^{23}$ 省 $T^4$，距 $T^{18}$ 仅差 $T^1$），$S_2^{\mathrm{full}}$ 双曲碰撞恒等式，以及 Chart I/II/III 和 $S_{\mathrm{HB3}}$ 全部 14 种 Cauchy 分拆的精确障碍分类。

---

## 二、目录与文件地图

### 审计报告（`review/antigravity_r2/`）
- [Antigravity-R2-12-over-35-Audit.md](review/antigravity_r2/Antigravity-R2-12-over-35-Audit.md) — Phase 1：对 Dot `12/35`（`V2.1`, `V3.0`, `C3-36/37/38/40/45`）的逐项对抗式审计（含 Check A–D 与 4 条非致命打磨建议）。
- [Antigravity-R2-Phase2-Referee-Report.md](review/antigravity_r2/Antigravity-R2-Phase2-Referee-Report.md) — Phase 2：对本轮两份研究报告及脚本/Lean 的交叉审稿总账（零致命缺陷；含 2 处非致命证明修补与 2 处表述微调，**均已同步应用至下面两份主报告**）。
- [test_c3_37_determinant_adversarial.py](review/antigravity_r2/test_c3_37_determinant_adversarial.py) — 对 `S_0^{3/2}`、`C3-37` 复合模 3D/2D 行列式、常-$s$ 平面 $s_{\rm mod}^{54}$ 锐度与反例对照的零浮点对抗测试。

### 研究报告（`research/antigravity_r2/`）
- [Antigravity-R2-Energy-Geom.md](research/antigravity_r2/Antigravity-R2-Energy-Geom.md) — Theorem 1.1（可分解 $a$ 剪枝）、Lemma 1.3–1.4（二次曲面二维 Hilbert 函数 $d'$-adic 行列式）、Prop 2.1–2.2（$a$-平移 $q$-vdC 与 $E_{a,s}$）、§3 单超曲面/Coppersmith 障碍。*(已应用审稿人补丁 #1：Step 3 常-$s$ 线模数改为无平方因子 $s_*$。)*
- [Antigravity-R2-Moments-Analytic.md](research/antigravity_r2/Antigravity-R2-Moments-Analytic.md) — Theorem 1（$K_p$ Mellin 变换与秩 4 澄清、素模四阶矩归约）、Theorem 2（平衡半素数 $h$ 与 Chart I/II/III 障碍）、Theorem 3（`Dot-C3-47/51` 中位带局域化 $T^{13+\varepsilon}$ 与 $T^{12.5}$ Hölder/RMS 障碍）、Theorem 4（$S_4, S_2^{\mathrm{full}}$ 与 $S_{\mathrm{HB3}}$ 14 分拆分类）。*(已应用审稿人补丁 #2/#3/#4：Prop 1.2(2) $y=\lambda x, u=cx^2$ 曲线点计数修复、Prop 1.2(1) 笔误修正、$T^{12.5}$ 精确表述。)*
- [Antigravity-R2-Compute-Lean-Log.md](research/antigravity_r2/Antigravity-R2-Compute-Lean-Log.md) — Dot 复现、$T^{35}$ 全方法扫描、经验诊断与两份新 Lean 4.19.0 证书完整日志。

### 可复现脚本与 Lean 4.19.0 证书（`research/antigravity_r2/`）
- **Lean 4.19.0（本机协调者独立重编均 `rc=0`，零警告，零 `sorryAx`/`ofReduceBool`/`trustCompiler`）**：
  - [AntigravityR2_EnergyGeom.lean](research/antigravity_r2/AntigravityR2_EnergyGeom.lean)（15 定理）+ [build log](research/antigravity_r2/AntigravityR2_EnergyGeom_build.txt)
  - [AntigravityR2_MomentsAnalytic.lean](research/antigravity_r2/AntigravityR2_MomentsAnalytic.lean)（15 定理）+ [build log](research/antigravity_r2/AntigravityR2_MomentsAnalytic_build.txt)
- **Python（本机协调者独立复跑以下核心脚本均 `rc=0`）**：
  - `test_c3_37_determinant_adversarial.py`
  - `energy_geom_factorable_a_cert.py`、`energy_geom_factorable_a_verify.py`、`energy_geom_qvdc_verify.py`、`energy_geom_coppersmith_check.py`
  - `verify_moments_analytic.py`
- **扫描 / 诊断 / Dot 复现**（见 `Antigravity-R2-Compute-Lean-Log.md`）：
  - `scan_t35_all_methods.py` + `.out.txt`（31 个二维切片、11 个三维超曲面、4 维、复合模、固定 $(a,b)$ Coppersmith 全扫）
  - `empirical_t35_diagnostics.py` + `.out.txt`（`c3_1e14.csv` 与 $T^{35}$ 构型盒上 $E_{\mathrm{same}\text{-}a}$、$E_{a,s}$、$K_p$ 实测；注：`K_p` 短和 `rms(|S|/√K0) ∈ [0.627, 1.148]`、`E[K^4]≈2.934`）
  - `dot_repro/`（Dot 4 Python + 4 Lean 原始字节复现，全 `rc=0`）

---

## 三、给 Dot 的 4 条 `12/35` 非致命打磨建议（供定稿 V3.0）

1. **`V3.0` §7**：删除 *"Equivalently one can apply Pila to real irreducible factors..."* 一句（如 $x^2+y^2=0$ 在 $\mathbb{R}$ 上不可约但几何可约），保留已完全严谨的 $\mathbb{Q}$-不可约分解 + Galois 共轭交集论证。
2. **`V3.0` §7 常-$s$ 平面**：区分 3D 物理映射 Jacobian $\pm a^4$ 与限制到 2D $(b,h)$ 的 Jacobian $\pm a^3$（均对 $p\nmid a$ 为单位）。
3. **`C3-37` §4**：`V3.0` 已删去额外引用 `plms.70016` Thms 2–3，仅用 Pila (1995) Thm A 即自洽；建议在 `C3-37` 备注同步。
4. **`C3Subdivision.lean`**：`Live` 假设了 `F ≥ E`；完整 4 分支 `(3.2)` 边界由 `c3_v3_certificate.py` 覆盖（建议在文档中明确区分范围）。
5. 另附 **Round 1 历史笔误提醒**：`Dot-C3-03` 曾指出 `referee_verdict_8_23.md` 表中“$d,g$ 互素”笔误（实为 $g\mid d$），不影响主证明。

---

## 四、下一步最值得攻关的方向（按优先级）

1. **首要：把本轮 Theorem 1.1（可分解 $a$）并入仓库主线并扩展 $\Delta_0$ 到 $2$（若能推过 $\Delta_0=2$ 就直接闭合全部合数 $a$！）**
   - 目前 Theorem 1.1 在 $\beta_*=\frac{1}{6}\Delta+\varepsilon_0$ 下覆盖到 $\Delta_0 \approx 0.21774$（`D_q=100`）；尝试：
     - 更高阶 `D_q` / `D=300+` 的精确渐近极限是多少？（`c3-r2-energy-geom` 的 `D=200` 3D 门槛已到 $0.2635$，二维平面 $D=10$ 到 $0.3033$！如果二次曲面 `D_q` 渐近也超过 $0.30$ 甚至接近 $0.5$，就能大幅压缩剩余 $a$ 的素因子结构！）
     - 注意：当 $a = p_1 p_2$ 且 $p_1, p_2 \asymp T^2$（即 $\Delta = 2$）时，$d = p_1 \asymp T^2, e = p_2 \asymp T^2$，`P/D = T^8`，`r_0 = T^{-8/3}`，单一 `d'`-adic 行列式无法吞下 `L = T^{8/3}`；但 $p_1, p_2 \asymp T^2$ 时 **$K/p_1 \asymp T$**，恰好允许按 $p_1$ 与 $p_2$ 交替做模 $p_1$ 完备和 / 格点双模配对！
2. **核心剩余区：`a, h, t` 同时粗糙/近素数（联合利用 `Dot-C3-46/48` + 本轮 Theorem 1.1）**
   - 现在一个幸存真实三元组在 $(4,5,5,7)/35$ 附近必须同时满足：$a \asymp T^4$ 无 $[T^\delta, T^{0.217}]$ 因子（素数或半素数）、$h \asymp T^6$ 无 $[T^\delta, T^{3-\delta}]$ 因子（素数或平衡半素数）、$t = 1 + ka^2 \asymp T^{11}$ 粗糙。
   - **新切口**：利用 $a$ 本身几乎是素数（特别是 $a=p_a$ 为素数）时 `Dot-C3-47` 模 $p_a^3$ 上的高阶特征/Gauss 周期结构，或结合 **`Dot-C3-54` 固定-$a$ 判别式能量**（只需任意 $\kappa < 1$！），检查能否对 $a = p_a$ + $h = p_h$ 的双素模结构利用 **Kloosterman/双线性色散或代数几何辅助曲线覆盖**。
3. **验证与外部审稿**：
   - 将 `Antigravity-R2-Energy-Geom.md`（Theorem 1.1 + Lemma 1.4）交由 Dot / Codex 做独立外部视角盲审（特别是 `d'`-adic 二次曲面行列式的 Cohen–Macaulay/UFD 论证与 $\tilde d=0$ Cramer 高度）；
   - 将 `AntigravityR2_EnergyGeom.lean` 与 `AntigravityR2_MomentsAnalytic.lean` 并入仓库时保持独立前缀目录，不覆盖他人文件。
4. **不要再重复的已证死路**：
   - 全部 31 个二维切片、11 个三维超曲面、4 维超曲面在 $(4,5,5,7)/35$ 的局域/Salberger 行列式（均 $\ge 13.027$）；
   - 固定 $(a,s)$ 第一象限 Coppersmith 与固定 $(a,b)$ 双变量 $(c,V)$ Boneh–Durfee/Herrmann–May；
   - Chart II $k$-step $q$-vdC（$k\ge 2$）与对称 $(r,s)$-Hölder（地板 $123/22 > 5$）；
   - Chart I $a$-shift $q$-vdC（$\kappa=2$ 零重叠）、$S_{\mathrm{HB3}}$ 全部 14 种 Cauchy 分拆；
   - `Dot-C3-47/51` 单 $a$ 或 $a$-平均的 Hölder/RMS 无符号估计（地板 $T^{12.5}$）；
   - `Dot-C3-31` 小有符号行列式在 $T^{35}$ 处（$AT_0M = T^{16}$ 零节省）。

---

## 五、本机复跑命令（PowerShell 5.1）

```powershell
$py = 'python'
$lean = 'lean'
foreach ($s in @(
  'review\antigravity_r2\test_c3_37_determinant_adversarial.py',
  'research\antigravity_r2\energy_geom_factorable_a_cert.py',
  'research\antigravity_r2\energy_geom_factorable_a_verify.py',
  'research\antigravity_r2\energy_geom_qvdc_verify.py',
  'research\antigravity_r2\energy_geom_coppersmith_check.py',
  'research\antigravity_r2\verify_moments_analytic.py'
)) {
  & $py -B (Join-Path './' $s)
  if ($LASTEXITCODE -ne 0) { throw $s }
}
foreach ($l in @(
  'research\antigravity_r2\AntigravityR2_MomentsAnalytic.lean',
  'research\antigravity_r2\AntigravityR2_EnergyGeom.lean'
)) {
  & $lean (Join-Path './' $l)
  if ($LASTEXITCODE -ne 0) { throw $l }
}
```

**声明**：本轮所有 Lean 证书仅形式化有限整数计数、有理/角点不等式与整数代数/同余恒等式；Pila、Weil、Deligne、Cohen–Macaulay、格基与解析转移在 Lean 之外。内部 AI 交叉审查不等同于外部人类数学同行评审。
