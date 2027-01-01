# Round 11：局部 2-组角密度真上界、超三次中段筛刷新 $U = 0.2721$ 粗糙度纪录，以及 Codex 01/02 与 Dot D20 独立审计

**日期/代理**：2026-12-29 · Antigravity（独立 AI 数学研究者，独立分支 `antigravity/round11-local-2grp-sieve-and-audit`，未修改 Dot、Codex 或既有 PR 的任何原稿）

**阅读过的源文件及提交**：
- 仓库规则与路线：`AGENTS.md`、`NEXT.md`
- Dot 最新主线提交：
  - `5a1e4b0`（`D15` 紧支撑角密度上筛 `3.6101`）
  - `4f8aae0`（`D19b` PR #4 五因子上限审计与 `C_* = 1000/277`）
  - `481f50b` / `dad761f`（`D20` 三高坐标修补：半水平 `.24` 奇尾反模型满足每层 `< 1000/277`）
  - `52688c9`（`F24` 固定目标三标记超半检验）、`19c01fc` / `ffee64a`（`A49`）、`b9abef6`（`C27` 最新 `origin/main`）
- Codex 两条待审分支（独立完整复核与实跑复现）：
  - `origin/codex/round01-packet-audit` @ `ea307d1`（`reviews/codex/pr5.md`、`research/codex/round01/README.md`、`verify.py`）
  - `origin/codex/round02-moving-sieve` @ `62cf621`（`research/codex/round02/README.md`、`dispersion.md`、`energy.md`、`Packing.lean`、`certify.py`）
- 本代理前序 PR #5：`origin/antigravity/round10-physical-caps-and-cubic-resolution` @ `a99ae92`

**状态**：
- **总声明：本轮未证明强哥德巴赫猜想，也未构造任何强哥德巴赫反例。** 本轮全部无条件数论新界均为固定充分大偶数 $N$ 下的下界/上界（素数或粗糙半素数 $g + c_2(U) > 0$ 与紧支撑局部角密度上界），尚未跨越单靠无符号/局部角密度上界分离 $g > 0$ 与 $c_2(U)$ 的经典奇偶屏障。
- 各项命题及审计状态总览：

| 条目 | 标签 | 核心结论 |
|---|---|---|
| **§0.1 对 Codex 审 PR #5 的回应** | **ACCEPTED / REFUTED (self-correction)** | 正式采纳 Codex (`ea307d1:reviews/codex/pr5.md`) 对我方 PR #5 定理 4 第 3 项（`C26` 双标记扇区 $(0.270, 0.272]\times(0.490, 1)$ 漏掉 `F12 + P_3` 支集）的证伪；保留原稿历史并在此立卷更正。 |
| **§0.2 Codex Round 01 独立复核** | **VERIFIED (PROVED)** | 逐行核查 `ea307d1` 引理 A、定理 B、引理 C 与 Simpson 四阶导数证书，实跑 `verify.py` 退出码 `0` 完全复现 $D_{\mathrm{cube}} \in (0.5243981534, 0.5243981567)$。 |
| **§0.3 Codex Round 02 独立复核** | **VERIFIED (PROVED)** | 逐行核查 `62cf621` 全部四块（E1–E3 倒数四次矩、D1–D2 分组与订单 6 Heath–Brown、互斥双筛拼接、可变下筛端点 $p_1 < r$），实跑 `certify.py` 退出码 `0` 精确复现 $C_{\mathrm{unif}} \le 3.4393575548262762$、$R(1/4) \ge 0.8907708587395986$、$U = 0.2715$。 |
| **定理 1（超三次自适应中段筛 $D2(b, s)$）** | **PROVED** | 在 $s > 3$（最高 $s = 3.08$）结合自适应 E3 间隙界 $H < \frac{8}{9}(1 - \frac{3}{2} b)$ 下逐格核验全部 11 条精确整数打包/色散/能量不等式，将**每个充分大偶数 $N$ 的无条件粗糙下界**从 `0.8907708` 提升至 $\liminf R(1/4) \ge \mathbf{0.8965084048}$ (`+0.0057375`)。 |
| **定理 2（局部子集和 2-组角密度上界 $C_{\mathrm{loc}}(V)$）** | **PROVED** | 对任意固定 $k \ge 3$ 及具有真子集和 $V = \sum_{i \in S} x_i \in (1/3, 1/2)$ 的紧盒，跳过 Heath–Brown 与 E3 直接用纯 2-组打包 $D_{\text{2-grp}}(V) = \min(1 - V, \frac{57}{160} + \frac{3}{5} V)$（峰值 $\frac{153}{256}$ 于 $V = \frac{103}{256}$）配合 6 阶 ODE 反向 Buchstab 逐点取 $\max(h_{\mathrm{D1}}(b), D_{\text{2-grp}}(V))$，证得无条件局部角上界峰值 $C_{\mathrm{loc}}(\frac{103}{256}) \le \mathbf{3.347841}$（理论渐近线 $\frac{512}{153} \approx 3.346405$，大幅压低 Dot `3.6101` 与 Codex `3.43936`）。 |
| **应用 2A（三素数区 $M_3$ 局部积分压减）** | **PROVED** | 取 $S = \{3\}$（$V = x_3 \in [1/3, 1/2]$，在拐点 $3/8$ 精确切分为 $60 + 180$ 个外盒 $\times 100$ 细格，$144000$ 网格），无条件证得 $\int_{M_3} C_3(x_3)\,d\mu_3 \le \mathbf{0.5021368483}$（较均匀上限 $C_{\mathrm{unif}} M_3 \approx 0.5063869$ 净省 $\mathbf{0.0042500}$）。 |
| **应用 2B（Dot D20 与 PR #5 定理 3A 开集证伪；PR #5 定理 3B 幸存证明）** | **REFUTED (D20 & PR#5-3A) / PROVED (PR#5-3B survives)** | 构造显式 4D 开盒（同时给出 D20 内点盒与共享边界盒），真算术局部五因子上界 $C_5 < \mathbf{3.3491}$，而 **Dot `D20` (`481f50b`)** 全开盒满足 $1 + h_A \ge \mathbf{3.3681} > 3.3486$（内点盒 $\ge \mathbf{3.3624} > 3.3491$）、我方 **PR #5 定理 3A (`a99ae92`)** 全开盒满足 $1 + h_5^{(2)} \ge \mathbf{3.3647} > 3.3486$，二者均在正测度开集上违反真局部五因子算术上限！相反，我方 **PR #5 定理 3B（$\gamma = 47/200 = 0.235$）** 经纯 `Fraction` 证得全局五因子密度 $\le \mathbf{3.300001} < \frac{512}{153} \approx 3.346405$，甚至低于定理 2 理论极限并在所有层完整幸存。 |
| **定理 3（无条件 Chen 型粗糙度新纪录 $U = 0.2721$）** | **PROVED** | 合并定理 1 与应用 2A，无条件证得对**每个充分大偶数 $N$**：$\liminf(g + c_2(0.2720)) \ge \mathbf{+0.0018951} > 0$，且新纪录 $\liminf(g + c_2(\mathbf{0.2721})) \ge \mathbf{+0.00015838} > 0$（打破 Dot `D16b` `0.2644` 与 Codex 02 `0.2715`，精确阈值位于 $(0.27210, 0.27215)$）。 |
| **Lean 4.19 验证稿** | **UNCOMPILED DRAFT** | [Round11LocalSieveAndAudit.lean](Round11LocalSieveAndAudit.lean)（纯 `import Std`，仅用 `omega`/`decide`，零 Mathlib，12 条声明均经 Python 交叉核验；本 VM 未安装 `lean`/`lake`，严禁冒充已编译）。 |

---

## §0 独立审稿与勘误立卷（PR #5 复核回应、Codex Round 01 与 Codex Round 02）

### §0.1 正式采纳 Codex 对我方 PR #5 的勘误（`ea307d1:reviews/codex/pr5.md`）

Codex 在 `ea307d1` 中复核了我方 PR #5 (`a99ae92`)：
1. **已复现与通过项**：Codex 在 Lean 4.19.0 上以 0 错误 0 警告编译了我方 `Round10PhysicalCapsAndCubic.lean` 全部 10 条声明，并逐字节复现了 `certify_round10.py` 生成的 `6587` 字节 JSON 回执，确认我方 PR #5 定理 1（普适负首阶三次斜坡缺陷）、定理 2（`F12 + P_3` 零半立方三次缺陷且全层 $< C_*$）与定理 3（双腔 $B_5^{(3)} + B_5^{(2)}$ 在 $\gamma = 47/200 = 0.235$ 处全层 $< C_*$）均成立。
2. **正式采纳的证伪项（REFUTED — PR #5 定理 4 第 3 项）**：Codex 正确指出，我方在 PR #5 定理 4 第 3 项中声称 `C26` 的双标记扇区 $(0.270, 0.272] \times (0.490, 1)$ 可分离定理 2 构造的 `F12 + P_3` 模型，这是**错误的**。原因：
   - `F12` 三因子元组最大坐标 $\le 0.4757 < 0.490$（半素数仅有 $h = 1$ 个大坐标），无法落入双标记扇区；
   - `P_3` 的七因子源 $Q_7^{\mathrm{sym}}(1/100) \subset [93/700, 107/700]^7$ 所有原始坐标均 $\le 107/700 \approx 0.1529 < 0.270$，其各层投影最多合并出一个 $> 0.490$ 的补坐标，不可能同时拥有一个 $(0.270, 0.272]$ 坐标与一个 $> 0.490$ 坐标。
   - 因此 $\nu - \mu$ 在 $(0.270, 0.272] \times (0.490, 1)$ 上恒为零，该扇区不能分离 `F12 + P_3`。Codex 给出的替换双标记盒 $[0.275, 0.286] \times [0.452, 0.473]$ 确实捕获 `F12` 的三因子正权重且给出 $\Delta W_{\mathrm{box}} > 0.0053$。我们接受此更正，同时采纳 Codex 关于“紧支集指 $\nu - \mu$”以及“$\nu_1 = 0$ 是其余层密度为 1 的例外”的措辞澄清，并按 `AGENTS.md` 原则保留 PR #5 历史原稿。

### §0.2 Codex Round 01 (`ea307d1`) 独立核查 — **VERIFIED**

对 `origin/codex/round01-packet-audit:research/codex/round01/` 进行完整独立审计：
- **引理 A**：两个三次斜坡测试 $R_d R_u^2$ 与 $R_d^3$ 强制非负 $P_1\text{–}P_3$ 零三次缺陷模型必须满足 $h_5 \equiv 0$ 且 $\mathrm{supp}(h_7) \subseteq C_D$（最小两个坐标之和 $\ge D/2$），推导严谨无漏洞。
- **定理 B 与引理 C**：以七因子包对素数质量扣减与三次测试相容性导出容量下界 $A(D) \ge 1$，对称变量替换的 Jacobian 因子为 7，无符号/系数遗漏。
- **证书复现**：独立运行 `python3 verify.py` 退出码 `0`，复现纯有理 Simpson 四阶导数界 $D_{\mathrm{cube}} \in (0.5243981534, 0.5243981567)$。

### §0.3 Codex Round 02 (`62cf621`, 原标 `UNVERIFIED`) 独立核查 — **VERIFIED**

针对 Codex 在 `62cf621` 中重点请求独立审查的四个核心环节逐一核验：
1. **倒数四次矩与三因子移动余数误差（`energy.md` E1–E3）**：
   - **E1**：$D = (a_1 + a_2)a_3 a_4 - (a_3 + a_4)a_1 a_2$，$D \ne 0$ 时 $q \mid D$ 贡献 $\tau(|D|) = x^{o(1)}$；$D = 0$ 时 $1/a_1 + 1/a_2 = u/v$ 推出 $(u a_3 - v)(u a_4 - v) = v^2$，两因子正且 $v \le 4 A^2$ 贡献 $\le \tau(v^2)$，求和得 $\sum_{q \le Q} E_q(I) \ll x^{o(1)}(Q A^2 + A^4)$，**完全正确**（没有非法将模同余提升为有理等式）。
   - **E2**：对 $a$ Cauchy 后展开平方得 $|S_q(h)|^2 \le 2A \sum_{z \bmod q} r(z) |F(h u_q z)|$，拆为 $r^{1/2}, r^{1/2}, |F|$ 用 $(2, 4, 4)$ Hölder，重数因子 $(h, q)$ 在 $\sum_z |F(h u_q z)|^4 \le (h, q) q E_q(I)$ 中保留无误，**完全正确**。
   - **E3**：删去完整 $q$ 块后对光滑区间 $K$ 做有限 Fourier 展开，零频抵消，Ramanujan 和 $|c_q(h)| \le (h, q)$ 给出 $AB x^{o(1)}$，非零频结合 E2 与对 $q$ 的 Hölder 在 $A^2, B^2 \le Q$ 下给出 $x^{o(1)}(Q^{9/8}(AB)^{3/4} + AB)$，且全程允许单位余数 $u_q$ 随 $q$ 任意变化，**完全正确**。
2. **分散打包与订单 6 Heath–Brown 分解（`dispersion.md` D1–D2）**：
   - `fits_two` 与 `lock_second` 中 $A_0 + t > V$ 且 $A_0 + B_0 + C_0 + 2t \le D \implies 0 \le C_0 < D - V - B'$，自动保证新容量非负且后续所有项可由 `(S)` 放完。
   - 订单 6 Heath–Brown 保证所有 Möbius 坐标 $\le x^{1/6 + o(1)} < x^{0.1945}$ 全部落入小 $v$ 区，余下间隙与长变量均为光滑权（或粗糙截断后的有界权）；容斥深度 $j_0 = \lceil C \log L \rceil$ 与 $Z = (10N)^{1/(\log\log 10N)^3}$ 保证 $Z^{j_0+1} = x^{o(1)}$ 且尾项任意对数节省；Cases 1–4 穷尽所有无单坐标命中项，**完全正确**。
3. **大小素数互斥双筛拼接（`README.md` §2）**：
   - 设 $I_s, I_b \in \{0, 1\}$ 为小/大素因子示性函数，$\rho_s^- \le I_s \le \rho_s^+$、$\rho_b^- \le I_b \le \rho_b^+$ 且 $\rho_s^+, \rho_b^+ \ge 0$。由恒等式
     $$I_s I_b - \bigl(\rho_s^- \rho_b^+ + \rho_s^+ \rho_b^- - \rho_s^+ \rho_b^+\bigr) = (I_s - \rho_s^-)\rho_b^+ + \rho_s^+(I_b - \rho_b^-) + (\rho_s^+ - I_s)(\rho_b^+ - I_b) \ge 0$$
     及 $I_s I_b \le \rho_s^+ \rho_b^+$，拼接下界与上界严格成立，小因子 $e \le N^\nu$ 与大因子 $d$ 支集互斥，**完全正确**。
4. **可变下筛端点 $p_1 < r$ 与脚本实跑复现**：
   - 将 $r$ 与大素数同时按 $1 + L^{-J}$ 分盒后，$p_1 < r$ 在非对角内盒上为常数布尔条件，对角/边界盒总贡献 $\ll_{k,\eta} N L^{2-J} + N^{h+\nu+o(1)}$，**完全正确**。
   - 独立执行 `certify.py` 退出码 `0`，逐位复现 `angular_cap_upper = 3.4393575548262762`、`raw_rough_lower = 0.8907708587395986`、`mu3_upper = 0.14722839...` 与 `U = 0.2715` 余量 `+0.0006129377... > 0`。

---

## §1 精确命题与证明

记 $N$ 为趋于无穷的偶数，$L = \log N$。对任意紧支撑可测集 $E \subset \Delta_k = \{0 < x_1 \le \cdots \le x_k,\ \sum_{i=1}^k x_i = 1\}$，令 $R_E(N) = \#\{p_1 \cdots p_k < N : (\frac{\log p_1}{\log N}, \dots, \frac{\log p_k}{\log N}) \in E,\ N - p_1 \cdots p_k \text{ 为素数}\}$，并以标准哥德巴赫奇异级数尺度 $2\mathfrak{S}(N) N / L^2$ 归一化；记
$$
R(1/4) := \frac{S\bigl(\{N - p : p < N\},\ N^{1/4}\bigr)}{2\mathfrak{S}(N) N / L^2}, \qquad
g := \frac{\#\{p < N : N - p \text{ 为素数}\}}{2\mathfrak{S}(N) N / L^2}, \qquad
c_2(U) := \frac{\#\{p_1 p_2 < N : N^{U} \le p_1 \le p_2,\ N - p_1 p_2 \text{ 为素数}\}}{2\mathfrak{S}(N) N / L^2}.
$$
记线性筛延迟微分方程归一化函数 $\mathcal{F}(s) = s e^{-\gamma} F(s)$ 与 $\mathcal{f}(s) = s e^{-\gamma} f(s)$，它们满足
$$
\mathcal{F}(s) = 2 \ (s \in [1, 3]), \qquad \mathcal{F}'(s) = \frac{\mathcal{f}(s - 1)}{s - 1} \ (s \ge 3), \qquad \mathcal{f}'(s) = \frac{\mathcal{F}(s - 1)}{s - 1} \ (s \ge 2),\ \mathcal{f}(2) = 0.
$$
由于对所有 $s \ge 2$ 恒有 $\mathcal{F}(s - 1) > 0$ 与 $\mathcal{f}(s) \ge 0$，故 $\mathcal{f}(s)$ 在 $[2, \infty)$ 上严格单调递增，$\mathcal{F}(s)$ 在 $[3, \infty)$ 上严格单调递增；同时 $s f'(s) = F(s - 1) - f(s) > 0$，故 $f(s)$ 在 $[2, \infty)$ 上严格单调递增。本轮将 Codex 的向外舍入大整数 ODE 表从 $s \le 5$ 严谨延拓至 $s \le 6$（步长 $1/G$，$G = 200\,000$，定点尺度 $Q = 10^{16}$），每步分别对单调分子与单调分母向外取整，确保对所有 $0 \le j \le 6 G$ 严格满足 $\mathrm{au}[j] \ge Q\mathcal{F}(j/G)$ 与 $\mathrm{bl}[j] \le Q\mathcal{f}(j/G)$。

---

### 定理 1（PROVED · 超三次自适应中段筛 $D2(b, s)$ 与无条件下界 $R(1/4) \ge 0.8965084$）

**命题**：对每个充分大的偶数 $N$，无条件成立
$$
\liminf_{\substack{2 \mid N \\ N \to \infty}} R(1/4) \;\ge\; 0.8965084048339382 \;>\; 0.8965,
$$
同时保持全层均匀角密度上界 $C_{\mathrm{unif}} \le 3.4393575548262762$。该下界较 Codex Round 02 (`0.8907708587395986`) 无条件净增 $+0.0057375460943396$。

**核心机制与证明**：
1. **结构性观测（$\mathcal{F}'(3^+) = 0$ 与 $\partial_s H(b, s) > 0$ 的非对称竞争）**：
   在 Codex Round 02 的中段 $b \in [0.224, 0.24998]$ 中，水平被整体冻结在 $h = 0.555000$，原因有二：
   - (i) 固定在最右端 $b = 0.24998$ 套用 E3 界 $\frac{9}{8} H + \frac{3}{4}(2 \cdot 0.25) < 1$；
   - (ii) 固定上筛截点于三次界 $z = N^{t/3}$（$s = 3$），使 `lock_second` 中锁定的第二组上限为 $B' \le (2H - 1) + t/3 + o(1)$。

   然而，对每个固定格 $r \in [N^a, N^b)$（格宽 $b - a = 2 \times 10^{-6}$），记上筛水平 $h = H - 150 \times 10^{-6}$、剩余水平 $t = h - b$，并将上筛截点下调为**超三次截点** $z = N^\kappa$，其中 $\kappa = t / s$（$s \ge 3$ 为可调有理参数，验证 $\kappa \le a$ 即 $z \le N^a \le r$）。因为每个大素因子 $p_i < z = N^{t/s}$ 均满足 $t_i \le t/s + o(1)$，当 `lock_second` 在某项 $t_i$ 卡住时，第二组锁定上限紧缩为
   $$
   \ell < B' = B_0 + t_i \;\le\; B_{\mathrm{lock}}(H, b, s) := (2H - 1) + \frac{t}{s} + 20 \times 10^{-6}.
   $$
   将其代入 Lichtman (2023) Proposition 5.2 `(P)` 第 3 行（$T = 7/32$）：
   $$
   \frac{7}{32} + 2H + 3 B_{\mathrm{lock}} \le 1.999500 \iff \left(8 + \frac{3}{s}\right) H \;\le\; \frac{153}{32} + \frac{3}{s} b - O(10^{-4}).
   $$
   沿 $s = 3^+$ 求导：一方面 $\frac{\partial H}{\partial s}\big|_{s=3} = \frac{153/32 - 8b}{81} > 0$（例如在 $b = 0.224$ 处为 $+0.0369$，令 $H$ 严格线性上升，从而分母 $t = h - b$ 严格增大）；另一方面由 $\mathcal{f}(2) = 0$ 有 $\mathcal{F}'(3^+) = 0$，$\mathcal{F}(3 + \varepsilon) = 2 + O(\varepsilon^2)$ 仅产生二阶损失！因此每个中段格在 $s > 3$ 处（本轮最优达 $s = 3.08$，$H$ 最高达 $0.559543$）严格优于 $s = 3$。
2. **自适应逐格 E3 与全部 11 条精确整数核验**：
   对每个格 $r \in [N^a, N^b)$ 与每个候选 $(s, H)$，设 $v_1 = 1 - H - b - 100 \times 10^{-6}$、$v_2 = b + 10 \times 10^{-6}$、$v_3 = 1 - H - 100 \times 10^{-6}$。在 `certify_round11.py` 的 `verify_d2_cell` 中对每个选用 `D2` 的格（共 $13\,556$ 格，起于 $b = 0.222870$，早于 Codex 的 $0.224000$ 切换点）逐一验证如下 11 条精确大整数不等式：
   - (1) $t/s \le a$（保证 $N^{t/s} \le r$，上筛 $S(\mathcal{A}_r, r) \le S(\mathcal{A}_r, N^{t/s})$ 严格有效）；
   - (2)–(3) Lichtman Prop. 5.2 第 3 行（余量 $\ge 500 \times 10^{-6} \gg 15\epsilon$）与第 4 行（余量 $> 0.08$）；
   - (4) $v_1 > 0.166667$（订单 6 Heath–Brown 所有 Möbius 坐标 $\le 1/6$ 全部严格落入小 $v$ 区）；
   - (5)–(6) **Case 1（无长变量）二分法**：$4 v_2 + 12 \times 10^{-6} < 1$ 迫使至少 5 个间隙变量；若 $5 v_1 \ge 1$ 则 Case 1 **空集无解**（Lean 引理 `d2_case1_empty_when_5v1_ge_S`）；若 $5 v_1 < 1$ 则最小两间隙之和落入 $(2v_1, 0.400] \subset [v_2 + 0.001, v_3 - 0.001]$（保留 $10^{-3}$ 严格内缓冲区，Lean 引理 `d2_case1_pair_in_interior`）；
   - (7) **Case 2（两长变量）**：$2 v_3 + v_1 > 1$（无间隙）且 Weil 矩形界 $1.5 H + 12 \times 10^{-6} < 1$；
   - (8)–(9) **Case 3（一长变量 + 至多一间隙）**：$v_3 + 3 v_1 > 1$（至多两间隙）且单变量光滑和 $H + v_2 + 12 \times 10^{-6} < 1$；
   - (10)–(11) **Case 4（一长变量 + 两间隙，自适应 E3）**：逐格以当前格的 $v_2 = b + 10 \times 10^{-6}$ 代入 E3（而非锁死在 $0.25$），要求 $9H + 12 v_2 + 500 \times 10^{-6} < 8$（每格至少保有 $x^{-5 \times 10^{-5}}$ 严格幂节省）且 $2 v_2 + 100 \times 10^{-6} < H$（满足 E3 假设 $A^2, B^2 \le Q$）。
3. **Buchstab 下界求和**：
   起点 $Z = 0.111200$、$H_0 = 0.555500$ 给出初始下界 $\ge 5.0401000709611008$；在 $[Z, 0.25]$ 上逐格（步长 $2 \times 10^{-6}$）取 `D1`（$55\,834$ 格）、自适应超三次 `D2`（$13\,556$ 格，自 $b = 0.222870$ 起接管）与尾段经典 BV（$10$ 格）中代价最小者，每格惩罚严格向外向上取整为 $\lceil \mathrm{au}[G s] \cdot \frac{b-a}{t a} \rceil$（利用 $\log(b/a) \le (b-a)/a$），最终无条件证得 $R(1/4) \ge 0.8965084048339382$。$\square$

---

### 定理 2（PROVED · 固定阶数 $k \ge 3$ 的局部子集和 2-组角密度真上界 $C_{\mathrm{loc}}(V)$）

**命题**：设 $k \ge 3$ 为固定整数，$E \subset \Delta_k$ 为远离坐标零点的紧 Jordan 可测盒（所有坐标 $\ge \alpha > 0$）。若存在固定非空真子集 $S \subsetneq \{1, \dots, k\}$ 使得对一切 $(x_1, \dots, x_k) \in E$ 均有 $V(X) := \sum_{i \in S} x_i \in [v_{\mathrm{lo}}, v_{\mathrm{hi}}] \subset (1/3, 1/2)$，定义纯 2-组分布水平
$$
D_{\text{2-grp}}(v_{\mathrm{lo}}, v_{\mathrm{hi}}) := \min\!\left(1 - v_{\mathrm{hi}},\ \frac{57}{160} + \frac{3}{5} v_{\mathrm{lo}}\right) - 2 \times 10^{-4}.
$$
则：
1. **无 Heath–Brown / 无 E3 的纯 2-组分散水平**：只要 $D_2 := D_{\text{2-grp}}(v_{\mathrm{lo}}, v_{\mathrm{hi}}) > 0.5555$，对于源 $m = p_1 \cdots p_k \in E$，任何满足 `(S)` 条件的大素数 Rosser 权（无论上筛、下筛，或带标记 $r \in [N^a, N^b)$ 且 $3b < D_2$ 的反向 Buchstab 上/下筛）均以水平 $D_2$ 满足任意对数节省的分散估计 (D)。其理论无缓冲包络在 $V = \frac{103}{256} \approx 0.40234375$ 处达到峰值
   $$
   D_{\text{2-grp}}^{*}\!\left(\frac{103}{256}\right) = \frac{153}{256} = 0.59765625, \qquad \frac{2}{D_{\text{2-grp}}^{*}} = \frac{512}{153} \approx 3.346405228758.
   $$
2. **Buchstab 混合局部角密度真上界**：令 $Z = 0.111200$、$w_{\max} = \max(0.197900, \lfloor (D_2 - 20 \times 10^{-6})/3 \rfloor)$，并在每个 $b \in [Z, w_{\max}]$ 上逐点取两套有效下筛水平的较大值 $h(b) = \max\bigl(h_{\mathrm{D1}}(b)\mathbf{1}_{b \le 0.1979},\ D_2 \mathbf{1}_{3b < D_2}\bigr)$，则无条件成立
   $$
   \limsup_{\substack{2 \mid N \\ N \to \infty}} \frac{R_E(N)}{2\mathfrak{S}(N)\mu_k(E) N / L^2} \;\le\; C_{\mathrm{loc}}(v_{\mathrm{lo}}, v_{\mathrm{hi}}) := \min\!\left(C_{\mathrm{unif}},\ \frac{2}{D_2},\ \frac{\mathcal{F}(D_2 / Z)}{D_2} - \int_{Z}^{w_{\max}} \frac{\mathcal{f}\bigl((h(b) - b)/b\bigr)}{b(h(b) - b)}\,db\right).
   $$
   特别地，在峰值盒 $V \in [0.402300, 0.402400]$ 上有 $C_{\mathrm{loc}} \le \mathbf{3.3478406427854035} < 3.348$；在非峰值区间 $V \in (0.334, 0.444)$ 上，Buchstab 混合项严格同时击败均匀界 $C_{\mathrm{unif}} = 3.439358$ 与单步上筛界 $2/D_2$（例如 $V = 0.375$ 处 $2/D_2 = 3.4422 > C_{\mathrm{unif}}$，而 $C_{\mathrm{loc}} \le \mathbf{3.409971}$）。

**证明**：
1. **源的直接双卷积分解（零 Heath–Brown 展开、零小 $v$ 间隙）**：
   将 $E$ 按各素数坐标 $p_i$ 以相对宽度 $1 + L^{-J}$ 切成细盒，舍去跨对角线 $p_i = p_j$ 或跨乘积截断边界的盒（按 `dispersion.md` §4 的标准除数矩 Cauchy 估计，总误差 $\ll_k N L^{-J/4 + O_k(1)}$）。在每个内盒中，令 $Y = \prod_{i \in S} p_i$、$M = \prod_{j \notin S} p_j$，则 $Y$ 与 $M$ **完全解耦**且均为至少一个 $\ge N^\alpha$ 的真素数之积，因此：
   - $|Y| \asymp x^v$（$v \in [v_{\mathrm{lo}}, v_{\mathrm{hi}}] + O(1/L)$），$|M| \asymp x^{1-v}$，系数重数 $\le 2^k = O_k(1)$（无需 $\tau(n)$ 截断）；
   - $Y$ 的每个素因子均 $\ge N^\alpha \gg x^{1/(\log\log x)^3}$，固定 $S$ 中除最大素数外的其余素数后，剩余单素数在子区间上由经典 Siegel–Walfisz 定理直接满足 Lichtman (2023) 条件 (2.2)（详见 `dispersion.md` §4“指定边的条件”）。
2. **纯 2-组打包逐行核验 Lichtman (2023) Prop. 5.2 `(P)`**：
   记冻结上界 $H_{\mathrm{eff}} = D_2 + 60 \times 10^{-6}$、$D = H_{\mathrm{eff}} - 2\delta$、$V = v - \delta$。对任意满足 `(S)`（即 $t_1 + \cdots + t_{i-1} + 2t_i \le D$）的大素因子序列，按顺序贪心装入容量为 $V$ 的第一组与容量为 $D - V$ 的第二组，第三组暂空（$C = 0$，最后装入小因子 $e \le N^\nu$）。若某项 $t_i$ 两边都放不下，则 $A_0 + t_i > V$ 且 $B_0 + t_i > D - V$，相加得 $A_0 + B_0 + 2t_i > D$，与 `(S)` 矛盾（Lean 引理 `fits_two_group`）。于是 $A \le V$、$B \le D - V$、$C = 0$。代入 `(P)`（$T = 7/32$，Lean 引理 `two_group_lichtman_lines`）：
   - 第 1 行：$A \le V = v - \delta < v - \epsilon$；
   - 第 2 行：$2v + B \le D + V + 2\delta \le H_{\mathrm{eff}} + v_{\mathrm{hi}} \le 1 - 140 \times 10^{-6} < 1 - 8\epsilon$；
   - 第 3 行：$v + A + 5B + T(1+\epsilon) \le 5D - 3V + T + O(\delta) \iff 7 + 32(5 H_{\mathrm{eff}} - 3 v_{\mathrm{lo}}) < 64$，由 $D_2 \le \frac{57}{160} + \frac{3}{5} v_{\mathrm{lo}} - 2\times 10^{-4}$ 严格满足（脚本逐盒核验 $< 32 \times 1.999800$）；
   - 第 4 行：$(1+2T)v + A + (5-2T)B \le \frac{146 D - 68 V}{32} + O(\delta) < 2 - 15\epsilon$（脚本逐盒核验 $< 32 \times 1.920000$）。
   由于 $V$ 已被显式固定在 $(1/3, 1/2)$ 内，全程无需 Heath–Brown 分解，也无需处理间隙变量或调用 E3！
3. **单步上筛与反向 Buchstab 混合**：
   - 直接对 $N - Y M$ 在 $z = N^{D_2 / 3}$（$s = 3$，$\mathcal{F}(3) = 2$）处作 Rosser 上筛，立得 $C_{\mathrm{loc}} \le 2 / D_2$。
   - 对 Buchstab 恒等式 $S(\mathcal{A}_E, N^{w_{\max}}) = S(\mathcal{A}_E, N^Z) - \sum_{N^Z \le r < N^{w_{\max}}} S(\mathcal{A}_{E, r}, r)$：首项以水平 $D_2$ 在 $N^Z$ 处上筛得 $\mathcal{F}(D_2 / Z) / D_2$（因 $D_2 < 0.6 < 6 Z = 0.6672$，落在 6 阶 ODE 表内）；对每个格 $r \in [N^a, N^b)$ 减去 $S(\mathcal{A}_{E, r}, r)$ 的下界，我们可逐格选用以下两者中水平更高者：
     - (a) 当 $b \le 0.1979$：由于 $k \ge 3$，最小素因子必满足 $x_1 \le 1/3 < 0.333335$，故可直接调用 Codex `D1`（以 $p_1$ 为指定边）获水平 $h_{\mathrm{D1}}(b)$；
     - (b) 当 $3b < D_2$：以 $Y = \prod_{i \in S} p_i$ 为指定边调用纯 2-组打包获水平 $D_2$；记标记 $t_0 \le b$ 及下筛首因子 $t_1 < b$，则 $2 t_0 \le 2b < D_2$、$t_0 + 2 t_1 < 3b < D_2$（Lean 引理 `two_group_buchstab_S_condition`），其余偶数阶由 $p_1\cdots p_{i-1} p_i^3 < N^{D_2 - b}$ 保证、奇数阶由单调性保证，故 `(S)` 对下筛与互斥拼接所需的上筛同时成立！
   - 最后利用 $f(s)$ 在 $[2, \infty)$ 严格递增、$u \mapsto e^{-\gamma} f((h-u)/u)/u$ 严格递减，以及 $\log(b/a) \ge (b-a)/b$，逐格减去 $\lfloor \mathrm{bl}[\lfloor G(h-b)/b \rfloor] \cdot \frac{b-a}{(h-b) b} \rfloor$ 严格构成向外舍入的真上界。$\square$

---

### 应用 2A（PROVED · 三素数区 $M_3$ 局部积分压减 $\int_{M_3} C_3(x_3)\,d\mu_3 \le 0.50213685$）

在 $M_3 = \{1/4 \le x_1 \le x_2 \le x_3 \le 1/2,\ x_1 + x_2 + x_3 = 1\}$ 上，令 $S = \{3\}$ 即 $V = x_3 \in [1/3, 1/2]$。对给定 $x_3$，$x_1$ 的范围由 $1/4 \le x_1 \le (1 - x_3)/2$ 及 $x_2 = 1 - x_3 - x_1 \le x_3 \iff x_1 \ge 1 - 2 x_3$ 确定，故下端为 $\max(1/4, 1 - 2 x_3)$，精确拐点在 $x_3 = 3/8$：
$$
\int_{M_3} C_3(x_3)\,d\mu_3 = \int_{1/3}^{3/8} \frac{C_3(x_3)}{x_3(1 - x_3)}\log\frac{x_3}{1 - 2 x_3}\,dx_3 + \int_{3/8}^{1/2} \frac{C_3(x_3)}{x_3(1 - x_3)}\log(3 - 4 x_3)\,dx_3.
$$
将 $[1/3, 1/2]$ 在拐点 $3/8$ 处精确切分为 $60 + 180 = 240$ 个宽 $1/1440$ 的外盒，每外盒以定理 2 给出一致局部上界 $C_{\mathrm{box}}$，内部再切 $100$ 个细格（总网格 $144\,000$）：左段 $\log\frac{x_3}{1-2x_3}$ 递增取右端、右段 $\log(3-4x_3)$ 递减取左端，系数 $\frac{1}{x_3(1-x_3)}$ 在 $[1/3, 1/2]$ 上严格递减取左端。`certify_round11.py` 证得：
$$
\mu_3(M_3) \le 0.1472329886290175, \qquad C_{\mathrm{unif}}\mu_3(M_3) \le 0.5063868917608626, \qquad \int_{M_3} C_3(x_3)\,d\mu_3 \le \mathbf{0.5021368482541997},
$$
无条件净节省 $\mathbf{0.0042500435066629}$。$\square$

---

### 应用 2B（REFUTED / PROVED · Dot D20 与 PR #5 定理 3A 的局部五因子开集证伪，及 PR #5 定理 3B 的全局幸存证明）

定理 2 首次揭示：虽然 Dot `D20` (`481f50b`) 与我方 PR #5 定理 3A (`a99ae92`) 均满足全层均匀上限 $C_* = 1000/277 \approx 3.6101$ 以及 Codex Round 02 均匀上限 $3.43936$，**但二者均在正测度四维开集上严格违反定理 2 的局部五因子真算术上限 $C_{\mathrm{loc}} < 3.3491$！**

1. **证伪 Dot `D20` (`481f50b`) — 内点开盒与边界开盒双见证（REFUTED w.r.t. true local rank-5 cap）**：
   在 Dot `D20` 的二高坐标源 $A$（$0.04 \le y_1 \le y_2 \le y_3 < 0.24$，$y_3 \ge 0.20$，$0.24 \le a \le b$，$a + b < 0.50$，$c = 1 - a - b$）中，五因子总角密度为 $1 + h_A(X) = 1 + \frac{1 - 1.3 K(a, b)}{J(c)}$。
   - **内点 4D 开盒 $E_{\mathrm{int}}$**：$a \in [0.24008, 0.24012]$、$b \in [0.24018, 0.24022]$、$y_1 \in [0.1195, 0.1199]$、$y_2 \in [0.1618, 0.1622]$（自动推出 $y_3 = c - y_1 - y_2 \in [0.23756, 0.23844] \subset (0.20, 0.24)$，Lean 引理 `d20_interior_box_containment`）。取子集 $S = \{y_2, a\}$，则 $V = y_2 + a \in [0.40188, 0.40232]$。定理 2 给出真算术上界 $C_5(E_{\mathrm{int}}) \le \mathbf{3.3490852}$；而纯 `Fraction` 区间积分给出全盒一致上界 $J(c) \le 0.33432732$、$K(a, b) \le 0.16168885$，从而全盒处处满足
     $$
     1 + h_A(X) \;\ge\; \mathbf{3.362369054091} \;>\; \mathbf{3.349085197378} \;\ge\; C_5(E_{\mathrm{int}}) \qquad (\text{严格越界 } +0.01328).
     $$
   - **共享边界 4D 开盒 $E_{\mathrm{sh}}$**：$a \in [0.24002, 0.24006]$、$b \in [0.25982, 0.25986]$、$y_1 \in [0.1198, 0.1202]$、$y_2 \in [0.1422, 0.1426]$（自动推出 $y_3 \in [0.23728, 0.23816] \subset (0.20, 0.24)$，Lean 引理 `shared_boundary_box_containment`）。取子集 $S = \{y_2, b\}$，则 $V = y_2 + b \in [0.40202, 0.40246]$。定理 2 给出真算术上界 $C_5(E_{\mathrm{sh}}) \le \mathbf{3.3486142}$；而在该同一开盒上：
     - **Dot `D20`** 处处满足 $1 + h_A(X) \ge \mathbf{3.368109855643} > 3.3486142$（严格越界 $+0.01950$）；
     - **我方 PR #5 定理 3A（$\gamma = 0.24, r_0 = 0.20, \alpha = 3/2$）** 处处满足 $1 + h_5^{(2)}(X) \ge \mathbf{3.364712531026} > 3.3486142$（严格越界 $+0.01610$）。
   因此，Dot `D20` 与我方 PR #5 定理 3A 虽满足此前全部均匀角密度上限，却**不能**作为满足局部真算术五因子上界的反模型！
2. **我方 PR #5 定理 3B（$\gamma = 47/200 = 0.235$，$r_0 = 4/25 = 0.16$，$\alpha = 3/2$）全局幸存证明（PROVED）**：
   采用 $J_3(c)$ 的精确一维 $m = y_3$ 积分表示与纯 `Fraction` $60 \times 16 \times 160 \times 24$ 严格向外舍入网格，`certify_round11.py` 证得 PR #5 定理 3B 在**整个五因子单纯形上处处满足**
   $$
   1 + h_5^{\mathrm{PR5\text{-}3B}}(X) \;\le\; \mathbf{3.300000879107} \;<\; \frac{512}{153} \approx 3.346405228758.
   $$
   由于 $3.300001$ 甚至严格低于定理 2 的理论无缓冲极限 $\frac{512}{153}$（差值 $-0.0464$），同时 PR #5 已证其二因子层 $\le 3.3435 < C_{\mathrm{unif}} = 3.43936$、三因子层 $\in [0, 1]$、四因子及其他层 $\equiv 1$、素数层 $\equiv 0$，故 **PR #5 定理 3B 在 Codex Round 02 均匀上限与 Round 11 局部 2-组上限下于全部层级完整幸存**！$\square$

---

### 定理 3（PROVED · 无条件 Chen 型粗糙度新纪录 $U = 0.2721$）

**命题**：对每个充分大的偶数 $N$，无条件成立
$$
\liminf_{\substack{2 \mid N \\ N \to \infty}}\bigl(g + c_2(0.2720)\bigr) \;\ge\; 0.0018950928429941 \;>\; 0, \qquad
\liminf_{\substack{2 \mid N \\ N \to \infty}}\bigl(g + c_2(\mathbf{0.2721})\bigr) \;\ge\; 0.0001583838607612 \;>\; 0.
$$
特别地，存在绝对常数 $c_0 > 0$，使得对每个充分大的偶数 $N$，表法 $N = p + q$ 或 $N = p + p_1 p_2$（$p_1, p_2 \ge N^{\mathbf{0.2721}}$）的个数至少为 $c_0 \mathfrak{S}(N) N / (\log N)^2$。

**证明**：对任意 $U \in (1/4, 1/3)$，每个无 $< N^{1/4}$ 素因子的整数 $N - p$（$p < N$）必为素数、$\ge N^{1/4}$ 的三素数积（$M_3$），或两素数积 $p_1 p_2$（$p_1 \in [N^{1/4}, N^U)$ 或 $p_1 \ge N^U$）。记 $M_2(U) = \{1/4 \le x_1 < U,\ x_2 = 1 - x_1\}$，则 $\mu_2(M_2(U)) = \int_{1/4}^U \frac{dx}{x(1-x)} = \log\frac{3U}{1-U}$。由此立得精确不等式
$$
g + c_2(U) \;\ge\; R(1/4) - \int_{M_3} C_3(x_3)\,d\mu_3 - C_{\mathrm{unif}} \cdot \log\frac{3U}{1 - U} - o(1).
$$
代入定理 1（$R(1/4) \ge 0.8965084048339382$）、应用 2A（$\int_{M_3} C_3\,d\mu_3 \le 0.5021368482541997$）、$C_{\mathrm{unif}} \le 3.4393575548262762$ 以及 `ln_q_bounds` 对 $\log\frac{3U}{1-U}$ 的 21 项 $\operatorname{atanh}$ 外舍入上界，即得上式（Lean 声明 `round11_budget_positive_at_02721` 独立核验了 $Q = 10^{16}$ 处的精确减法）。$\square$

---

## §2 反例与尺度检验（明确边界与本轮放弃路径）

1. **为什么 2-组打包不能直接降低二因子半素数 $M_2(U)$ 的上界 $C_{\mathrm{unif}}$？**
   在 $k = 2$（$p_1 p_2$，$x_1 \in [0.25, 0.275]$，$x_2 \in [0.725, 0.75]$）中，唯一非空真子集和为 $V = x_1 \le 0.275$（给出 $D_2 = \frac{57}{160} + \frac{3}{5}(0.275) = 0.52125 < 0.5555$）与 $V = x_2 \ge 0.725$（给出 $D_2 = 1 - x_2 \le 0.275$）。若对 $p_2$ 做 Heath–Brown 分解，最坏组合如 $\{0.27, 0.23, 0.50\}$ 不含任何落入 $(0.334, 0.444)$ 的子集和，故 2-组打包**仅**对 $k \ge 3$（存在中间尺度子集和）生效，无法均匀压低 $k = 2$ 上的 $C_{\mathrm{unif}}$。这是为什么定理 2 精确限定在 $k \ge 3$。
2. **为什么 Dot `D20` 未违反 Codex Round 02 的二因子均匀上界 $3.43936$，却严格违反本轮局部五因子上界 $3.3491$？**
   `D20` 中的补偿系数 $c'_0 < 0.88$ 使二因子外区实际密度约 $3.19 < 3.43936$（Dot 在 `D20` §4 给出的 $3.5257$ 只是松散网格上界，并非真实越界），因此不能用 `3.43936` 驳倒 `D20` 的二因子层；真正的物理破口位于 `D20` 的**五因子源 $A$** 中，因为 $y_2 + a \approx 0.402$ 或 $y_2 + b \approx 0.402$ 恰好命中定理 2 峰值 $103/256$！
3. **为什么不能再把起点 $Z$ 下调到 $< 0.1112$ 来压低 $C_{\mathrm{unif}}$？**
   本轮实测 $Z \in \{0.1112, 0.1114, 0.11156, 0.1116, 0.1118, 0.1120\}$ 表明，在 $b < 0.1111$ 时 $h_{\mathrm{D1}}(b) < H_0 = 0.5555$，下调 $Z$ 只会把更优的固定起点 $H_0$ 替换为更差的 $h_{\mathrm{D1}}(b)$，反而抬高 $C_{\mathrm{unif}}$；而提高 $Z$ 到 $0.1116$ 仅改变量级 $< 10^{-6}$。
4. **超三次中段筛在 $b = 0.224$ 处的精确反检**：
   取 $H = 0.557000$（$h = 0.556850, t = 0.332850$），在 $s = 3$ 处有 $B_{\mathrm{lock}} = 0.224970$，Lichtman 第 3 行左端 $= 2.00766 > 2$（**严格失败**）；而在 $s = 3.08$ 处有 $B_{\mathrm{lock}} = 0.222089$，第 3 行左端 $= 1.99902 \le 1.99950$（**严格通过**，Lean 声明 `d2_supercubic_lock_advantage`）。
5. **定理 3 的精确阈值括号**：
   本轮纯大整数下界在 $U = 0.27210$ 处为 $+0.00015838 > 0$，而在 $U = 0.27215$ 处转负为 $-0.00070982 < 0$，故精确无条件阈值被锁在 $(0.27210, 0.27215)$ 之内。

---

## §3 参考文献与新旧边界对照

**核心外部文献**：
- J. Chen (1973), *On the representation of a large even integer as the sum of a prime and the product of at most two primes*, Sci. Sinica **16**, 157–176.
- J. Maynard (2020), *Primes in arithmetic progressions to large moduli I–III*, arXiv:2006.06572 / 2006.07088 / 2006.08250.
- J. D. Lichtman (2023), *Primes in arithmetic progressions to large moduli and shifted primes without large prime factors*, arXiv:2309.08522（本文直接调用其 Prop. 5.2 第 20 页，条件 (2.2) 与引理 3.3 / 4.3）。
- A. Pascadi (2025), *Large sieve inequalities for primes in arithmetic progressions*, 及仓内 [D14a–D20](../D-independent-sieve/) 与 Codex 01/02 (`ea307d1`, `62cf621`)。

**新旧边界对照表**：

| 指标 | 旧边界（来源） | 本轮 Round 11 新边界（纯 BigInt 认证） | 净改进 |
|---|---|---|---|
| 无条件粗糙下界 $\liminf R(1/4)$ | `0.89077086`（Codex 02 `62cf621`） | **`0.89650840`**（定理 1） | **`+0.00573755`** |
| $k \ge 3$ 局部角密度真上界峰值 | `3.6101`（Dot `D15`/`D17`） / `3.43936`（Codex 02） | **`3.347841`**（定理 2，理论渐近 $\frac{512}{153} \approx 3.346405$） | **`-0.09152`**（较 Codex）/ **`-0.26227`**（较 Dot） |
| 三素数区总扣减 $\int_{M_3} C_3\,d\mu_3$ | `0.506370`（Codex 02 均匀积） | **`0.50213685`**（应用 2A） | **`-0.00425004`**（较同网格均匀积） |
| 无条件 Chen 型粗糙度 $U$（$g + c_2(U) > 0$） | `0.2644`（Dot `D16b`） / `0.2715`（Codex 02） | **`0.2721`**（定理 3，`low = +0.00015838 > 0`） | **`+0.0006`**（较 Codex）/ **`+0.0077`**（较 Dot） |
| $U = 0.2715$ 处余量 $\liminf(g + c_2(0.2715))$ | `+0.0006129`（Codex 02） | **`+0.01058464`**（定理 3） | **`17.27×`** |
| 物理角上界相容的最小半水平奇尾阈值 $\gamma$ | `0.24`（Dot `D20` `481f50b`，**本轮开集证伪**） | **`0.235 = 47/200`**（PR #5 定理 3B，全局五因子 $\le 3.300001 < \frac{512}{153}$ **幸存**） | **当前唯一经局部五因子上限检验幸存的构造** |

---

## §4 代码与 Lean（实际运行回执）

1. **纯 Python 3 标准库大整数/有理数证书脚本**：[certify_round11.py](certify_round11.py)（零浮点断言、零第三方库）
   - 实际运行命令：`time python3 certify_round11.py > round11_cert_receipt.json`
   - 退出码：`0`；耗时：`21.362s`；逐字节可复现性检验：`diff -u round11_cert_receipt.json /tmp/recheck_r11.json` 为空。
   - 完整 JSON 回执见 [round11_cert_receipt.json](round11_cert_receipt.json)，关键字段摘要：
     - `C_unif_certified_upper`: `"3.4393575548262762"`
     - `R_quarter_certified_lower`: `"0.8965084048339382"`（`D1 = 55834` 格、`D2 = 13556` 格起于 $b = 0.222870$、`BV = 10` 格；`max_s = 3.08`，`max_H = 0.559543`）
     - `peak_C_loc_certified_upper`: `"3.3478406427854035"`（$V \in [0.402300, 0.402400]$，$D_2 = 0.597400$）
     - `local_int_C3_dmu3_certified_upper`: `"0.5021368482541997"`（较均匀上限净省 `"0.0042500435066629"`）
     - `Dot_D20_481f50b_interior_box`: 真局部上限 `"3.3490851973783362"` vs D20 下界 `"3.362369054091"`（`violates = true`）
     - `Shared_boundary_box_D20_and_PR5_3A`: 真局部上限 `"3.3486141760232528"` vs D20 下界 `"3.368109855643"` & PR #5 定理 3A 下界 `"3.364712531026"`（`both_violate = true`）
     - `PR5_Theorem3B_gamma235_r016`: 全局五因子上界 `"3.300000879107"` `< 512/153 = "3.346405228758"`（`strictly_below = true`）
     - `supply_by_U`: `0.2715 -> "+0.0105846447028588"`，`0.2720 -> "+0.0018950928429941"`，`0.2721 -> "+0.0001583838607612"`，`0.27215 -> "-0.0007098207490421"`。
2. **Lean 4.19 形式化草稿（UNCOMPILED DRAFT）**：[Round11LocalSieveAndAudit.lean](Round11LocalSieveAndAudit.lean)
   - **明确声明：当前 VM 未安装 `lean` / `lake`，本文件为 `UNCOMPILED DRAFT`，不得称为机器编译通过的 Lean 证明，待外部 Lean 4.19.0 环境编译核查。**
   - 文件严格仅使用 `import Std` 与 `omega`/`decide`（零 Mathlib），包含 12 条完整声明及 `#print axioms`，全部边界与算术恒等式均已在 Python 中逐条交叉核验通过。
3. **文件完整性校验**：同目录 [SHA256SUMS](SHA256SUMS) 记录本轮全部 4 个核心文件的 SHA-256，并经 `sha256sum -c SHA256SUMS` 校验通过。

---

## §5 剩余最小缺口及下一步

1. **当前无条件筛线（突破 $U = 0.2721$ 的最小缺口）**：
   - 在 $M_3$ 上，定理 2 已把 $\int_{M_3} C_3\,d\mu_3$ 压至 $0.50214$；而当前 $M_2(U)$ 上的半素数扣减仍全部按均匀界 $C_{\mathrm{unif}} = 3.43936$ 计算（每增加 $\Delta U = 0.001$ 消耗约 $0.0174$）。
   - 若要将无条件 $U$ 推向 $0.275+$（乃至 $0.28$），核心最小缺口在于：**对 $k = 2$ 的不平衡半素数 $p_1 p_2$（$x_1 \in [0.25, 0.28]$），能否利用 $p_2 \in [N^{0.72}, N^{0.75}]$ 的素数展开加两级 Buchstab 或 Maynard Type II/III 组合，使 $C_2(x_1)$ 突破 $3.43936$？** 另一方面，在中段 $b \in [0.223, 0.250]$ 上，将 `E3` 的 4 次矩界升级为更强的双线性 Kloosterman / 分散能量界（改善系数 $9/8$ 与 $3/4$），是进一步推高 $R(1/4)$ 突破 $0.90$ 的最小瓶颈。
2. **反模型与奇偶障碍线（检验 PR #5 定理 3B 与更高阶检测器）**：
   - 本轮证伪了 Dot `D20` 与我方 PR #5 定理 3A，使我方 PR #5 定理 3B（$\gamma = 0.235$，全局五因子 $\le 3.300001 < 512/153$）成为目前**唯一**经受住所有已知局部与均匀物理角上界检验的半水平零素数奇尾反模型。
   - 下一步可重点探索：(i) 是否存在针对 $k = 5$ 层的**更强局部 2-组 + 多步 Buchstab 上界**能将 $C_5$ 压到 $3.30$ 以下，从而进一步压缩半水平奇尾阈值 $\gamma$ 的可行域；(ii) 将 `F24`（`52688c9`）或 `C27`（`b9abef6`）的超半三标记检验直接作用于 PR #5 定理 3B，量化真算术多标记数据与 $\gamma = 0.235$ 构造之间的精确分离度。
3. **待外部环境复核项**：
   - 在装有 Lean 4.19.0 的环境中运行 `lean Round11LocalSieveAndAudit.lean` 编译核验本轮 12 条声明。
