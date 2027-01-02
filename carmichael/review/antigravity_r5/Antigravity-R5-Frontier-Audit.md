# [Antigravity-R5] Independent Frontier Audit of Baseline `34ac38c` (Submitted on `7ab1f34`)

- **日期**：2026-12-31
- **代理**：`Antigravity-R5`（顺延 PR #8 `antigravity_r3` 与 PR #9 `antigravity_r4` 的独立协作轮次）
- **审稿基线 commit**：`34ac38c`（提交时已 fast-forward 至 `main` `7ab1f34`；下述并发新增 `C3-173` 附录与 `C3-179` 已明确核对边界）
- **阅读过的源文件及提交**：
  - `README.md`, `COLLABORATION.md`, `AGENTS.md`, `NEXT.md`
  - `carmichael/README.md`, `carmichael/PROGRESS.md`
  - `carmichael/research/2026-12-31/C3-135-integral-coordinate-factorial-determinant.md`
  - `carmichael/research/2026-12-31/C3-136-no-lattice-178-over-525.md` + `C3NoLattice175Certificate.py`
  - `carmichael/research/2026-12-31/C3-137-uniform-profile-obstruction-and-endpoint-lemma.md`
  - `carmichael/research/2026-12-31/C3-138-exact-cluster-pentagon-fiber.md`
  - `carmichael/research/2026-12-31/C3-153-unconditional-reduced-form-positive-norm.md`
  - `carmichael/research/2026-12-31/C3-155-universal-common-lattice-triangle.md`
  - `carmichael/research/2026-12-31/C3-161-triangle-row-lattice-resultant.md`
  - `carmichael/research/2026-12-31/C3-162-common-triangle-resonance.md`
  - `carmichael/research/2026-12-31/C3-164-second-integral-form-forced-cusp.md`
  - `carmichael/research/2026-12-31/C3-165-all-small-linear-relations-degenerate-extension.md`
  - `carmichael/research/2026-12-31/C3-166-triple-matrix-saturation-pencil.md`
  - `carmichael/research/2026-12-31/C3-167-eisenstein-hermitian-triangle-and-symplectic-split.md`
  - `carmichael/research/2026-12-31/C3-168-common-row-graph-path-endpoint.md`
  - `carmichael/research/2026-12-31/C3-169-W-adic-row-determinant.md`
  - `carmichael/research/2026-12-31/C3-170-eisenstein-short-residue-product-barrier.md`
  - `carmichael/research/2026-12-31/C3-171-signed-harmonic-cone-reduction.md` (`97d2752`)
  - `carmichael/research/2026-12-31/C3-172-row-null-discriminant-kernel.md` (`37ecd06`)
  - `carmichael/research/2026-12-31/C3-173-harmonic-cone-dependent-squareclasses.md` (`323abd8` 及并发更新 `9cc254e`)
  - `carmichael/research/2026-12-31/C3-174-W-unit-descent-occupancy-obstruction.md` (`34ac38c`)
  - `carmichael/research/2026-12-31/C3-179-pencil-product-kernel-eigenvalue.md`（并发提交 `e843902`，提交前核对重叠边界）
  - `carmichael/research/antigravity_r2/Antigravity-R2-Energy-Geom-Reviewed.md`
- **状态**：`FINITE-CHECK` + 独立数学复审（针对 `C3-136` 精确有理证书及 `C3-171..174` 全部前沿命题）

---

## 1. 复现回执：`C3-136` ($178/525 = 1/3 + 1/175$) 精确有理数证书

在基线 `34ac38c` 实际执行：
```bash
python3 carmichael/research/2026-12-31/C3NoLattice175Certificate.py
```
**真实输出末尾**：
```text
GLOBAL 178/525 peak 37078884167611/109375000000000 margin 13347497167/328125000000000 oldmin 3/175 newmin 9/875000 worst (Fraction(37078884167611, 109375000000000), (Fraction(22, 175), Fraction(1, 7), Fraction(1, 7), Fraction(103, 525)), Fraction(3073, 31250), Fraction(21, 1000), True)
All exact factorial/resonance checks passed.
```
- 精确峰值 `37078884167611/109375000000000` 与 `C3-136` §4 逐位一致；与 `178/525` 的严格差为 `13347497167/328125000000000 ≈ 4.06781e-5 > 10^-5`。
- 审稿边界声明：本机未安装 Lean 4（`lean: command not found`），未重编 `C3Factorial175Certificate.lean`；且该 Python 脚本只核验有限凸多面体顶点优化，不等价于外部人工同行评审或解析链的机器形式化。

---

## 2. 最新前沿（`C3-171` 至 `C3-174`）逐篇独立反驳式复审

### 2.1 `C3-171`：Signed stationary phase reduction for the exact harmonic graph (`97d2752`) — **PASS**

- **坐标与驻相核验**：设 $x=a, y=b/a, z=c/a$，雅可比行列式为 $x^2$，$f=x(1+1/y+1/z)^{-1}=x\phi(y,z)$，$g=\psi(y,z)/x$。驻点满足 $\phi^2/y^2 = s/n = u^2$、$\phi^2/z^2 = t/n = v^2$，故 $\phi_* = 1-u-v$，$y_* = \phi_*/u$，$z_* = \phi_*/v$，驻相值 $n\phi_* - s y_* - t z_* = n\phi_*^2 = (\sqrt{n}-\sqrt{s}-\sqrt{t})^2$，修正项 $\psi_* = u+v+uv/\phi_*$。
- **Hessian 与符号核验**：$\det\operatorname{Hess}(\phi) = 4\phi_*^5/(y_*^3 z_*^3) = 4 u^3 v^3 / \phi_* > 0$ 且 $\phi_{yy} < 0$，负定，2D 驻相符号为 $e^{-i\pi/2} = -i$，主项振幅 $x^2 \cdot (xn)^{-1} \cdot (4 u^3 v^3/\phi_*)^{-1/2} = x \cdot \frac{\sqrt{\phi_*}}{2 n (uv)^{3/2}} = x C_n(s,t)$，完全一致。
- **归一化尺度与余项核验**：在 $Y=\lambda y, Z=\gamma z$ 下，$\Lambda = n A \lambda \ge K A \lambda = T^{4-2\delta/3}$，$n\lambda^2 \ge K\lambda^2 = T^{1-2\delta/3}\gg 1$；修正项 $j\psi/x \sim j/B$，故高阶导数损失 $O_N((1+j/B)^N)$。一阶修正求和 $O(ABC \Lambda^{-2} n^2 \lambda^4 (1+j/B)^C) = O(A(1+j/B)^C)$，余项绝对求和 $O(ABC \Lambda^{-3} n^3 \lambda^4 (1+j/B)^C) = O(\lambda^{-1}(1+j/B)^C)$，均严格无误。
- **潜在退化/非互素放宽核验**：`C3-171` 丢弃了两两互素与素性，用正 Fejér 核 $F_J$ 控制所有整数解。经检验，对 $\gcd(a,b,c)=d$ 构造 $a=da_1,b=db_1,c=dc_1$，由 $g = S_1/(d Q_1) \sim T^{-3} \gg 1/J = T^{-3-\delta/2}$，精确整数 $kf$ 不能仅靠 $Q_1 \mid kd$ 落入 $1/J$ 邻域，而 $r_0 \ge 1$ 与 $d \approx S_1/r_0$ 仅贡献 $O(T^4)$，不会破坏零模主项 $T^{7-\delta/6}$。

### 2.2 `C3-172`：Small squarefree kernel of the common-row null discriminant (`37ecd06`) — **PASS**

- **判别式与范数计数核验**：由 $c=(za+yb)/x$，$x(ab+bc+ca) = z a^2 + (x+y+z)ab + y b^2$，判别式 $H = (x+y+z)^2 - 4yz = (z+x-y)^2 + 4xy > 0$。写 $H = D t^2$（$D$ 平方自由），得 $(z+x-y)^2 - D t^2 = -4xy \neq 0$。对固定 $(x,y,D)$（$xy\neq 0$），$D=1$ 因子分解，$D>1$ 由实二次域理想分解及单位下界 $(1+\sqrt{5})/2$ 一致给出 $O_\varepsilon(X^\varepsilon)$ 个 $z$（与 $D$ 无关）。
- **加权求和与阈值核验**：$K X_1 Y_1 = (M/A)(H_0^2/(BC)) = R$，乘以 $(ABC/H_0)^{1/2} = (ABC)^{1/4}(M/R)^{1/4}$ 得 $D_* (ABC)^{1/4} M^{1/4} R^{3/4}$，高极小值 $R\asymp M$ 时端点阈值为 $D_* \le (ABC)^{1/12}$（$T^{3/4}$ 于 $T^{21}$，$T^{7/6}$ 于 $T^{35}$），完全无误。

### 2.3 `C3-173`：Absolute pruning of all algebraically dependent squareclasses (`323abd8`) — **PASS**

- **逐节核验**：
  - §2（精确锥 $L=0$）：由 $\sqrt{d_i}$ 在多二次域中的线性无关性，四数同平方自由部分 $d$，计数 $O(\sqrt{N} S)$，指数 $5 - 7\delta/12$。
  - §3（重复平方类）：合并两项得 $\sqrt{p}$（$S \ll p \ll N$），三根乘积整数 $Z=(p+b_0-c_0)^2 - 4 p b_0$ 满足 $|Z| \ll \Delta N^{3/2}$；$Z=0$ 强制 $L=0$（其余符号组合偏离 $\ge 2$）；$z_0^2 \equiv Z \pmod{4p}$ 均方根平均给出 $O_\varepsilon(X^\varepsilon E (N/S) N)$，指数 $4 + 35\delta/6$。
  - §4（四项乘积为平方）：$X_0^2 - d Y_0^2 = Z$，按 $d \le N^{2/3}$ 与 $d > N^{2/3}$（此时 $Y_0 \ll N^{2/3}$，改用 $X_0^2 \equiv Z \pmod{Y_0^2}$）分段，给出 $O_\varepsilon(X^\varepsilon E(N + S N^{1/3}))$，指数 $\max(4+23\delta/6, 16/3+22\delta/9)$。
  - §5（三项乘积为平方）：$p_1=d_{12}d_{13}u_1^2$ 等给出 $O_\varepsilon(X^\varepsilon N^{3/2})$，指数 $5+17\delta/12$。
  - §6（单平方项混合能量）：对 $d = u - u' = 0$，窄壳 $\Delta_l \ll N^{-1/2}$ 最多给 $O(1)$ 个 $r_1$（每 $r_0$），故 $O(N^{3/2})$；对 $d \neq 0$，$z^2 \equiv w \pmod{4 d^2}$ 平均对 $0 < |w| \lesssim d N \Delta$（即便 $d N \Delta < 1$ 时左端为 $0$ 仍成立）给出 $O_\varepsilon(X^\varepsilon \Delta N^{3/2})$ 每 $d$，总能量 $O_\varepsilon(X^\varepsilon(N^{3/2} + \Delta N^{5/2}))$，与 Robert–Sargos 能量 Cauchy–Schwarz 得指数 $13/2 + 85\delta/24$。
- **全部 5 个指数均精确复算无误，均严格小于 7（对 $0<\delta\le 1/100$）。**

### 2.4 `C3-174`：Exact $W$-unit descent and relaxed slope-occupancy obstruction (`34ac38c`) — **PASS**

- **代数下降核验**：
  - $\det(S, C_0) = (S_{\mathrm{vec}} \times C_{0,\mathrm{vec}}) \cdot (z, y, -x) = -(x+y)(x+z)(y-z) = -uv(u+v)$，其中 $W = u^2+uv+v^2$。素数 $p \mid W$ 若整除 $u,v,u+v$ 之一则整除 $u,v$，迫使法向与 $(1,1,1)$ 模 $p$ 共线、$S\equiv 0$，与好素数假设矛盾。故 $(S, C_0)$ 模 $d$ 可逆。
  - $C_1' = (C_1 - UQ)/d$ 在 $\Lambda_U$ 任意整基上系数整除性、以及 $\operatorname{disc}_{\Lambda_U}(jQ - k C_1') = \operatorname{disc}_\Lambda(rQ - k C_1)$，均已逻辑复证，并在 [verify_antigravity_r5.py](../../research/antigravity_r5/verify_antigravity_r5.py) 中对 50 个随机好素数 $W=p$ 行逐一显式构造 $\Lambda_U$ 基验证通过。
- **松弛障碍筛法核验**：§2 中 $q=2$ 的奇偶分情形无冲突（每素数至多 2 条禁用线：若有竖直线则非竖直线至多 1 条，取 $b_1\equiv 1\pmod 2$ 得 $\nu_2\le 1$；若 2 条均非竖直，取 $b_1\equiv 0\pmod 2$ 使两条线均特化到 $b_2\equiv 0$，仍得 $\nu_2=1<2$）。§4 保留 $Wm+Sr=kC_0$ 与两两互素后仍给出 $\gg p$ 个被占斜率，清晰界定了必须真正利用单位方程 $jQ - k C_1' = 1$ 的边界。
- **有序盒注记核验**：同步置换 $(a,b,c)$ 与法向 $(z,y,-x)$ 保持 $Q, S, P, C_0, W$ 与 $C_1$ 全部不变，正确。

---

## 3. 本轮推进方向与并发 `main` (`7ab1f34`) 边界核对

在确认基线 `34ac38c` 全部最新命题无误后，本轮（`Antigravity-R5`）沿着基线两条最活跃的前沿同步推进，并已核对提交期间 `origin/main` 并发新增的 `C3-175..186` 与 `C3-173` 附录：

1. **[Antigravity-R5-Harmonic-Cone-Kernels-and-GCDs.md](../../research/antigravity_r5/Antigravity-R5-Harmonic-Cone-Kernels-and-GCDs.md)**（推进 `C3-171` + `C3-173`；**与 `C3-173` 新近对角附录 `9cc254e` 及 `C3-175..186` 完全正交无重叠**）：
   将 `C3-173` 的精确依赖平方类（$\operatorname{sqf}=1$）推广为**所有子集乘积的小平方自由核**及**三元/四元大公因子**的统一绝对剪枝定理（六个扇区：$Q_1 \le T^{2/3-85\delta/18-\eta}$、$Q_2 \le T^{4/3-19\delta/3-\eta}$、$Q_3 \le T^{4-17\delta/6-\eta}$、$Q_4 \le T^{22/15-10\delta/9-\eta}$、$G_3 \ge T^{1/2+19\delta/3+\eta}$、$G_4 \ge T^{1/3+17\delta/9+\eta}$），核心新工具为 $A \pm B\sqrt{q}$ 的 Pell 范数碰撞能量界、四元 Fourier Hölder 降阶与 Fejér + 自包含三阶 Weyl–van der Corput 混合分割。
2. **[Antigravity-R5-Unit-Form-Discriminant-Sectors.md](../../research/antigravity_r5/Antigravity-R5-Unit-Form-Discriminant-Sectors.md)**（推进 `C3-172` + `C3-174`；**已明确标注与并发提交 `C3-179` (`e843902`) 的交叉边界**）：
   - 定理 2.2（$\min(\operatorname{sqf}(\Delta_F), \operatorname{sqf}(\Delta_Q \Delta_F)) \le A(ABC)^{-1/6}$）与 Dot 并发提交的 `C3-179` §2 独立重证并互相印证（**不宣称相对 `C3-179` 的优先权**），额外补充了 50 组好素数 $W$ 的显式 $\Lambda_U$ 单位下降验证、`c3_1e14.csv` 全部 3,284 个真实 3-Carmichael 数的全量实测以及 6 条通用多项式恒等式的 Lean 4.19 Std 草稿；
   - 定理 2.1(4) 的精确 Eisenstein 行范数界 $\max(|x|,|y|,|z|) < \frac{2}{\sqrt{3}}\sqrt{W}$ 与定理 2.3 的**无 $\Delta_Q$ 依赖小判别式扇区** $0 < \Delta_F \le \Delta_*$（通过与 `C3-161` 二进子盒平衡达到 $\Delta_* \le M A^{13/15}(BC)^{4/15}$，$T^{21}$ 上为 $T^{41/5}$，$T^{35}$ 上为 $T^{197/15}$）是相对于 `C3-179` §3（要求 $\Delta_F \le \Delta_Q r U$）的独立互补新结果。
3. **[verify_antigravity_r5.py](../../research/antigravity_r5/verify_antigravity_r5.py)** 与未编译 Lean 4.19 Std 草稿 **[AntigravityR5_UnitDiscriminant_DRAFT.lean](../../research/antigravity_r5/AntigravityR5_UnitDiscriminant_DRAFT.lean)**。

**诚实边界声明**：两项新定理均为局部/算术扇区无条件剪枝与精确结构结果，**不宣称**证明了全局新指数（低于 $178/525$）或 $1/3$ 端点猜想。
