# C3 直攻真 1/3 阶段交接（Wave 17–19：全仓跟进 Codex PR #7 / Dot C3-287–C3-338 与 C3-336 反序新界，2027-01-01）

- **时间**：2027-01-01 18:08（本地时间）
- **衔接关系**：
  - Wave 1–2：`HANDOFF_SWARM_20270101.md`
  - Wave 3–5：`HANDOFF_TRUE_ONE_THIRD_20270101.md`
  - Wave 6–13：`HANDOFF_TRUE_ONE_THIRD_WAVES6_TO_13_20270101.md`
  - Wave 14–15：`HANDOFF_TRUE_ONE_THIRD_WAVES14_TO_15_20270101.md`
  - Wave 16：`HANDOFF_TRUE_ONE_THIRD_WAVE16_20270101.md`
  - 本文：**Waves 17–19 详版**（累计 **19 轮 / 60 条并行线**，与 Google Drive 主文档 `C3_True_One_Third_Handoff_Wave3_to_Wave6_20270101` 完整镜像）。
- **远端基准（截至 2027-01-01 18:02）**：
  - `main @ 7944c68f42`（已合并 Codex PR `#7`）；
  - `dot/c3-reviewed-20270101 @ 93427f7e24`（已推至 `C3-338`）；
  - `gemini/c3-true-one-third-waves1-16-20270101 @ 294fb36387`（已上线）；
  - Antigravity 仍为 PR `#10`（Round 5，`646b7091a9`）；
  - 全域无条件候选仍为 `C3-136` 的 **$178/525 = 1/3 + 1/175$**，真 $1/3$ 仍 `OPEN`。

---

## 1. Wave 17：全分支跟进（`main` `C3-286`–`289`、Codex PR `#7` `C3-Codex-16`–`19`、Dot `C3-311`–`317`）

- **`main` 新增 `C3-287`–`289` 与 `C3-286` 更新（精确分数复核全部 `CONFIRMED`）**：
  - **`C3-289`（`PROVED-CANDIDATE`）**：将任意固定次数 $d$ 实形状曲面 $S(a,b,c)=0$ 的第一剩余解数压至**非竖直部分 $O_{d,\varepsilon}(X^{1/4+\varepsilon})$**、**整曲面（含 $a$-竖直平面）$O_{d,\varepsilon}(X^{2/7+\varepsilon})$**。
  - **`C3-286` 更新与 `C3-287`（`PROVED-CANDIDATE`）**：`C3-286` 直接在端点预算内删去 $d=\gcd(h,am)\ge K\rho^{5/3}=T^{1-\delta/3}$；`C3-287` 在低分母有理主弧 $v \le B^{1/4}\rho^{1/6}$ 上给出无条件中心能量删剪。
  - **`C3-288`（`BARRIER`）**：证伪 Poisson-in-$h$ 逆中心图上的任意复系数对角框架不等式（幂次缺口 $\rho^{-2/3} = T^{2\delta/3}$）。
- **Codex PR `#7`（`3f524b20f2`，已并入 `main`，全部 Python + Lean 4.19.0 退出 0）**：
  - **`C3-Codex-19`**（直接接力我方 Wave 16 §2.1 与 Dot `C3-286/290`，`PROVED-CANDIDATE`）：真实样本一阶矩 $\sum_{\rm actual} d_* \preceq MB$ 将截断门槛降至 **$d_* \ge \rho^{-1/3} = T^{\delta/3}$**；去掉 Wave 16 的 $\min(d,d')\le \rho^{-1}$ 上限，证得无上限逐尺度列表成本 $\preceq LE$（真实锚点 $\preceq MBE$）与自适应单列表 $|e| \le \rho^{-1/3}\min(\max(d,d'), \rho^{-1/2})$。
  - **`C3-Codex-16`–`18`（`PROVED-CANDIDATE`）**：独立验证 `C3-289`（$X^{1/4}, X^{2/7}$），给出逐 $(a,k)$ 移动截面界，并将真多项式轨迹提升至 **5 变量整方程 $F(a,b,c,m,k)=0$**（$\mathcal R \nmid F \implies N_F(X) \preceq X^{1/3}$，正则部 $\preceq X^{2/7}$）。
- **Dot 分支 `C3-311`–`317`**：转向联合 $(r,k)$ 居中短乘积变换（`C3-313`）、过滤居中偏差判据（`C3-315`）、小四乘积/三因子核与大配对乘积公因子删剪（`C3-312`, `C3-316`）及小约化分母 $q \le \sqrt{P}\rho^{1/6}$ 有理载体估计（`C3-317`）。

*(注：Wave 18 于 17:45 因云端沙箱后台短暂掉线未能执行，已于 Wave 19 完整重跑并覆盖更新至 `C3-338`。)*

---

## 2. Wave 19：Dot `C3-330`–`C3-338` 独立对抗审计（全部 `CONFIRMED`）

- **`C3-334`（精确带符号公共残差核，`CONFIRMED`）**：Plancherel 零积分核 $\mathcal K(\theta)$ 数值核验误差 `1.08e-15`，108/108 组算术同余零失败，相对线性化误差 $\le T^{-17/6}$；剩余 CRT 加权带符号二次同余和 `OPEN`。
- **`C3-335`（真实居中 $x$ Fourier 变换积分主弧，`CONFIRMED`）**：在 $D_0^4 + \rho^{-2} D_0^2 \lesssim B/K$（$D_0 \ll (B/K)^{1/4}$）上闭合有理主弧 $\mathfrak A(D_0)$，覆盖 $t$-二进箱稀疏比例 $T^{-2-\delta/3}$；小弧补集 `OPEN`。
- **`C3-336`（联合带符号分母占点与扩展 $a$-间距协方差，`CONFIRMED`）**：2D 齐次指数和 $S(w)$ 给出 $C(q) \ll_\varepsilon X^\varepsilon(L_0^2 + N'\sqrt{L_0/q} + N'\sqrt{q/L_0})$，将带符号 $a$-间距协方差推至 **$G \le A\rho^{10/9}/(C_0^{2/3}P^{1/3}) = T^{5/3 - 20\delta/9}$**（平衡盒 $T^{5/3}$）。小盒数值审计 **216 组占点（最大比值 `0.4657`）与 210 组 $S(w)$（最大比值 `0.4931`）零违例**，300 组代数核验误差 $\le 6.82\times 10^{-13}$。
- **`C3-337` & `C3-338`（抽检 `CONFIRMED`）**：`C3-337` 在 `C3-332` 互素相干等差数列上对 $r=(h,h')\gtrsim H X^\eta / C_0$ 证得严格幂次节省（能量 $\ll X^\zeta T^{-1}\mathcal L$，小 $r \ll H/C_0$ 仍 `OPEN`）；`C3-338` 建立加权平方根 / 短矩形除数四阶矩图（$A=B=X_*^{3/10}$ vs Ivić $X_*^{3/8}$，四阶矩 `OPEN`）。

---

## 3. Wave 19 新产出的无条件成果（`PROVED-CANDIDATE` + 精确 `BARRIER`）

### 3.1 反序有理 2D 齐次指数和 $S(u/v)$ 扩展 `C3-336`（20/20 代数与精确分数核验）
- 反转 `C3-336` 求和顺序：固定 $(a, \Delta)$，对有理频率 $w = a(a+\Delta)/\Delta = u/v$（$\gcd(u,v)=1$，$v = \Delta/\gcd(\Delta, a^2)$）做 2D 齐次 Poisson。
- 精确代数恒等式（20/20 零误差）：$D_1 = u - vb$，$D_2 = u + vb - vp$，$E_v = D_1 D_2 - u^2 = v E'_v \equiv 0 \pmod v$（$E'_v = -up + vb(p-b)$），利用 $v \mid E_v$ 省出一个完整因子 $v$，得：
  $$S(u/v) \ll_\varepsilon X^\varepsilon \left[\frac{N'^{3/2}}{\sqrt w} + v\sqrt{N' w}\right].$$
- **在 `C3-336` 开放远 $a$-间距区 $G \in (G_{\rm cut}, A\rho^{2/3}]$ 上的无条件剪枝**：
  - **第一项（$E'_v = 0$）**：直接打穿 $T^{5/3}$ 上限至 **$G \le A\rho^{2/3}$**（$\delta=0$ 达 $T^3$，$\delta>0$ 达 $T^{3-5\delta/3}$）。
  - **第二项（$E'_v \ne 0$）**：对全部约化分母 **$v = \Delta/\gcd(\Delta, a^2) \le T^{1 + 5\delta/3}$**（已保守计入 $C_0$ 有界变差因子）无条件满足目标 $PAKH\rho^{-1/3}$，无条件剪除远 $a$-间距中所有共享大公因子 $\gcd(\Delta, a^2) \ge G / T^{1+5\delta/3}$ 的合数间距。
- **精确对偶壁垒（`BARRIER`）**：在泛型互素 $v \sim G = A$、$\delta = 0$ 处，反序和给出 $T^{14}$（vs 目标 $T^{12}$），与 `C3-336` 原界 $T^{14}$ 精确重合（$\delta > 0$ 时比 `C3-336` 严格收紧 $T^{4\delta}$ / $T^{29\delta/6}$）。

### 3.2 `C3-335` 对 $p$ 取 $L^2$ 平均主弧（`CONDITIONAL` / `BARRIER`）
- 对角项（$m_1=m_2$）可达不相交主弧极限 $D_0^{\rm diag} = (B/Q)^{1/2} = T^{3/2}$，但非对角项（$m_1 \ne m_2$）在 $D_0^{\rm offdiag} = T^1$ 处精确撞上 `C3-334` 同一有理点关联开放问题。

---

## 4. 截至 Wave 19（60 条并行线）最锐利的 4 个剩余开放瓶颈（`OPEN`）

1. **`C3-336` 远 $a$-间距泛型互素部**：$v = \Delta/\gcd(\Delta, a^2) > T^{1+5\delta/3}$ 且 $G \in (T^{5/3-20\delta/9}, A]$；
2. **`C3-337` 短互素等差数列**：$r = (h, h') \ll H/C_0$（含全部有界 $C_0 = O(1)$）；
3. **`C3-334` 带符号公共残差偏差 / `C3-335` 小弧**（$q > (B/K)^{1/4}$）；
4. **`C3-338` 短矩形除数四阶矩**（$A = B = X_*^{3/10}$ vs Ivić $X_*^{3/8}$）。
