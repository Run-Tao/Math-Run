# C3 直攻真 1/3 完整交接续编（Wave 6–13 全量详版，2027-01-01）

- **时间**：2027-01-01 15:25（本地时间）
- **衔接关系**：
  - Wave 1–2 详版见 `HANDOFF_SWARM_20270101.md`
  - Wave 3–5 详版见 `HANDOFF_TRUE_ONE_THIRD_20270101.md`
  - 本文为 **Wave 6–13 全量无删节详版**（同步自 Google Drive 主文档 `C3_True_One_Third_Handoff_Wave3_to_Wave6_20270101`，累计覆盖 Wave 1–13 共 42 条并行线）。
- **目标**：严格锁定无条件 $C_3(X) \ll_\varepsilon X^{1/3 + \varepsilon}$（$X = T^{21}$ 临界盒目标 $T^7$；跳过多面体分数微调；远端 `Run-Tao/Math-Run` 停留在 `main @ 1a58e7d9a2` / `C3-256`，PR #7/#8/#9/#10 无新提交）。
- **严苛标签**：`PROVED-CANDIDATE` / `CONDITIONAL` / `BARRIER` / `CIRCULAR` / `TRAP` / `OPEN`。

---

## 1. Wave 6 增补（偏斜二阶矩消元、无条件大 $g$ 剪枝与 $(a,b)$-置换）

- **偏斜二阶矩最低次对消元与无条件大 $g$ 剪枝（`PROVED-CANDIDATE`）**：
  - 彻底消去 $(a, b, \ell_1, \ell_2, m_1, m_2)$ 得到最低次耦合整除式：$q_1 \mid (q_2 A_1 - c_1 \Delta_c)$ 且 $q_2 \mid (q_1 A_2 + c_2 \Delta_c)$，其中 $A_i = c_i^2 k_i + 1$，$\Delta_c = c_1 - c_2$。
  - 由 $g = \gcd(q_1, q_2) \mid \gcd(c_1 - c_2, k_1 - k_2)$，无条件剪除整个 $g \ge T^{2d/3}$ 区域（$d = 0.359$ 时 $g \ge T^{0.2393}$）至 $\le T^{8 + d + \varepsilon}$；同样 $\delta = \gcd(a, b) \ge T^{d/6}$ 及高阶矩 $r = 2, 3, 4$ 全部部分碰撞项（$s \le r - 1$）均无条件达标。
- **偏斜射线素数置换不对称优势（`PROVED-CANDIDATE`）**：
  - 在 `C3-254` 中将外层纤维从固定 $(b, c)$ 换为固定 $(a, b)$（证明原样成立，$U_r / L_{\max}$ 严格不变），带来三项增益：
    - $U_r / Q$ 提高 $T^{(r+1)d}$；
    - `C3-255` 放大模数门槛 $LP(U_r) = 2U_r - s$ 提高 $T^{2rd}$（$d = 0.359$ 时 $r = 2: 10.04 \to 11.48$，$r = 3: 12.04 \to 14.20$；$d = 15/16$ 时 $r = 2: 8.50 \to 12.25$，$r = 3: 10.50 \to 16.125$）；
    - `C3-256` 差分秩交叉阶数 $p_{\min}(r = 1)$ 从 $11.28$ 降至 $8.57$（$d = 0.359$），从 $10.13$ 降至 $5.71$（$d = 15/16$）。
  - 陷阱提醒（`TRAP`）：固定 $(a, b)$ 下 $q + c_i s$ 由 $c_i s \sim T^6$ 主导而非 $q = ab \sim T^{6-d}$。
- **Wave 6 新增硬障碍（`BARRIER`）**：
  - 模 $q_i$ 对 $c_1, c_2$ 做 Fourier 在 $(h_1, h_2)$ 取绝对值仅达 $T^{9-d}$（$d < 1/2$ 失败）；
  - 固定 $(c_1, c_2, k_1, k_2)$ 外层已超 $T^{5d/3}$；
  - 高阶矩 $r = 3, 4$ 朴素反序超标按 $rd/3$ 增长。

---

## 2. Wave 7 增补（2027-01-01 12:38，累计 24 条并行线）

- **新增定理候选（`PROVED-CANDIDATE`）— 偏斜射线 $b$-无关互反恒等式与模 $a^2$ 单 Kloosterman 相位**：
  - 证得 $q = s(a + c) - a^2$（$s = a + b$）且 $x(a, b, c) \equiv -(a^2 + ac + c^2) \cdot (a^2 c^2)^{-1} \pmod q$，即 $x$ 关于 $b$ 仅通过模数 $q$ 依赖。
  - 由 Bézout 互反：$h \cdot x(a, b, c)/q \equiv h(a^2 + ac + c^2) \cdot q^{-1}/(a^2 c^2) - h(a^2 + ac + c^2)/(a^2 c^2 q) \pmod 1$，阿基米德余项平坦（$T^{-7 + 2d/3} \ll 1$）。
  - 模 $a^2 \sim T^{6 - 2d}$ 部分塌缩为关于 $s^{-1}$ 的单 Kloosterman 相位 $e(V \cdot s^{-1}/a^2)$，Weil 补全在 $s \sim T^3$ 上省出 $T^d$；在 $d > 1/3$ 时超过 Wave 6 缺口 $T^{1 - 2d}$（如 $d = 0.359$ 时 $T^{0.359} > T^{0.282}$）。
- **新增彻底剪死的硬障碍（`BARRIER`）**：
  - **固定 $(a, b)$ 置换 `C3-252/256` 双向挤压闭合空洞（`BARRIER`）**：即便 $r = 1$，交点也在 $d_* = (19 - \sqrt{217})/4 \approx 1.0673 > 15/16$（在 $U \ge 1/3$ 空洞之外）；真实秩上限 $r_0 \ge 4$（$d = 0.359$ 时 $p_{\min}(r_0) = 27.64 \gg p_{\rm out} = 3.44$，$d = 15/16$ 时 $r_0 \ge 9, p_{\min}(r_0) = 39.00$），且 $\theta \to 0^+$ 时 $p_{\min}(r_0) = \Theta(1/\theta^2) \to \infty$。同时逐行审计确认 `C3-252` L7/26/43/106–117 在 $A_{\rm var} > B_{\rm fix}$ 下直接失效（损失 $T^{2d}$），仅 `C3-256` 在收紧 $D$-胞宽为 $O(B_{\rm fix} M/H)$ 后成立。
  - **小 $g$ 对耦合将 $(a, b)$ 内移做 CS 与固定 $(a, b, \Delta_c)$ Weil（`BARRIER`）**：CS 在 $(c_1, c_2, h_1, h_2)$ 上撞 $T^{9 - d/2}$ 地板（$d < 2/3$ 失败）；固定 $(a, b, \Delta_c)$ 时 $L_{c_1} = T^3 = \sqrt{q_1}$，Weil 零节省；放松 $a$ 对 $q_1 \sim T^6$ 求和亏损 $T^d > T^{2d/3}$。
- **经过 7 波筛选后留存的唯一新切口（`OPEN`）**：在 $d \in (1/3, 0.359]$ 乃至偏斜空洞上，如何将模 $c_1^2 c_2^2$ 的互反因子与模 $a^2$ 解耦，在不损失 $(c_1, c_2)$ 侧 $T^3$ 节省的前提下同时捕获模 $a^2$ 的 $T^d$ 节省。

---

## 3. Wave 8 增补与 8 波总诊断（2027-01-01 12:47，累计 27 条并行线）

- **新增定理候选（`PROVED-CANDIDATE`）— 完全 $(a, b)$-对称的 CRT 二次互反解耦恒等式（1,000/1,000 零误差验证）**：
  $$\frac{h \cdot x(a, b, c)}{q} \equiv \left(\frac{h\,\overline{bc}}{a^2} - \frac{h\,\overline{bc^2}}{a}\right) + \left(\frac{h\,\overline{ac}}{b^2} - \frac{h\,\overline{ac^2}}{b}\right) + O(T^{-7 - d/3}) \pmod 1.$$
  彻底消去 $q = ab + (a + b)c$ 与 $s = a + b$；完整 $c$-和模 $a^2 b^2$ 分解为初等驻相和 $|S_{p^2}| \le 2p$。
- **Wave 8 彻底剪死的硬障碍（`BARRIER`）**：
  - **解耦相位全 4 种单变量求和顺序与全 6 种双线性 Cauchy–Schwarz 拆分（`BARRIER`）**：所有单变量模数均远超长度平方（$\sqrt{a^2 b^2} = T^{6 - d} \gg C = T^3$）；所有平衡 CS 撞对角线地板 $T^{9 - d}$（$d = 0.359$ 差 $T^{0.282}$），非平衡 CS 撞非对角线地板 $T^{10.5 - d}$。
  - **固定 $(a, b)$ 下 `C3-255` 直接消去 $z_1$（`BARRIER`）**：$U$ 与 $z_i$ 无关、$V$ 关于 $z_i$ 严格 $\mathbb{Z}$-线性，消去 $z_1$ 得 $(q + LU)(y_1 - L\sum \alpha_i D_{1i}) \equiv \tilde{c}_1 \pmod{LP}$，但 $L^2$ 精确消去导致盒/模比 $\log_T(LP/(Q Y_1 D_{12})) \le -2 - 5d/3 < 0$ 对所有 $L, d$ 失败，且代回 $m_i$ 会使模数 $LP$ 塌缩回 $P$；固定 $(c_1, c_2, s')$ 外层 $T^9 > B_2 = T^{8 + d}$。
- **经 8 波（27 条线）彻底筛查后的终极 3 条硬核门槛（`OPEN`）**：
  1. 在完全解耦的 $(a, b)$-对称相位上突破次平方根模数墙（$C = T^3 \ll \sqrt{a^2 b^2} = T^{6 - d}$），需真正的多变量谱理论 / 联合均值相消。
  2. 在方法 C1 的 3D 指数和 $U(r, n')$ 上实现真正的 3D 三线性相消（省出 $T^5$ 至 $T^7$）。
  3. 在 `C3-255` 固定 $(c_1, c_2, s')$（$T^9$ 外层）上建立亚-1 均值（$T^{-(1 - d)}$）跨纤维联合计数。

---

## 4. Wave 9 增补（三大深层门槛重武器检验，2027-01-01 12:53，累计 30 条并行线）

- **前沿 1 — 紧凑解耦形式与谱理论 / Kuznetsov 检验**：
  - **紧凑形式（`PROVED-CANDIDATE`，500/500 零误差）**：
    $$\frac{h \cdot x(a, b, c)}{q} \equiv \frac{h\,\overline{b(a + c)}}{a^2} + \frac{h\,\overline{a(b + c)}}{b^2} \pmod 1.$$
  - **精确 Salié / $p$-adic 驻相求值（`PROVED-CANDIDATE`，51 个奇素数验证误差 `4.24e-14`）**：对 $c$ 模 $a^2 b^2$ 做 Poisson 补全后，对偶和不再是泛型 $\mathrm{GL}_2$ Kloosterman 和，而是闭式二次根相位 $e(2 t_1/a^2 + 2 t_2/b^2)$（约束 $b^3 t_1^2 \equiv kh \pmod{a^2}$，$a^3 t_2^2 \equiv kh \pmod{b^2}$）。
  - **黑盒谱工具全部 `BARRIER`**：Deshouillers–Iwaniec (1982) Thm 9 平方后达 $T^{14.5}$（劣于平凡界 $T^{12}$）；Blomer–Pascadi (2026) 超出参数区间（$K_{\rm dual} = Q_a T^3 \gg Q_a$）；凡在 $c_1 = c_2$ 上丢失 $h$ 振荡的方法均撞对角线硬墙 $T^{9 - d} > T^{8 + d}$（$d < 1/2$）。
- **前沿 2 — 方法 C1 三维径向齐次性与横截曲率**：
  - **精确 Hessian（`PROVED-CANDIDATE`，sympy 验证）**：$\det(\nabla^2 \Phi) \equiv 0$（径向零特征向量 $u$），处处秩 2，2D 横截 Hessian 严格正定（椭圆正高斯曲率曲面）。
  - **径向 gcd 射线求和与 Bourgain–Demeter $\ell^2$-解耦均为 `BARRIER`**（$\ell^2$-解耦仅平均打平 RS 的 $T^{14}$）。
  - **3D Poisson + 2D 横截驻相揭示本质循环性（`CIRCULAR`）**：对偶壳层为三项埃及分数曲面 $|1/k_1 + 1/k_2 + 1/k_3 - r/n'| \ll T^{-10}$（乘以 $n' k_1 k_2 k_3$ 精确退回原 Korselt 不等式）；可控 $r = 3$ 数值探针（$U = 16..60$）实测斜率 `1.536`（$\approx U^{3/2} = T^6$，优于 $1/3$ 所需的 $T^7$ 整整 $T^1$），说明 3D Poisson $L^1$（$T^2 \cdot T^5 = T^7$）等价于直接证明原 Korselt 计数 $\ll T^{2 + \varepsilon}$ 每 $(r, n')$。
- **前沿 3 — `C3-255` 跨纤维亚-1 均值计数**：
  - **局部二次剩余 / Legendre 筛法（`BARRIER`）**：Sathe–Selberg 仅省 $(\log T)^{-c}$，无法给出幂次节省。
  - **固定 $(c_1, c_2, a)$ 外层为 $T^{9 - d}$**：在 $d \in [1/2, 15/16]$ 上已 $\le B_2 = T^{8 + d}$（$d = 15/16$ 时有 $T^{7/8}$ 余量），但模 $LP$ 上 $U \equiv s' U_0 \pmod L$ 的进位项 $m L^2$ 产生锯齿非连续性（`BARRIER`，仅模 $L^2$ 严格线性）。

---

## 5. Wave 10 增补（一阶与二阶 Salié 二次根同余式审计，2027-01-01，累计 33 条并行线）

- **1. 一阶 Salié 对偶公式精确验证（`PROVED-CANDIDATE`，$\gcd(h, ab)=1$；`TRAP`，$p \mid h$）**：
  - 对奇无平方因子互素对 $(a, b)$ 且 $\gcd(h, ab) = 1$，对 $c$ 模 $Q = a^2 b^2$ 做 Poisson 求和（符号约定 $+kc/Q$，$\widehat{w}(\xi) = \int w(u) e(-u\xi)\,du$）并经精确模 $p^2$ Salié 求值，前因子为 $C/(ab)$（而非 $C/(a^2 b^2)$），二次根同余式为 $b^3 t_1^2 \equiv kh \pmod{a^2}$ 与 $a^3 t_2^2 \equiv kh \pmod{b^2}$。
  - 数值验证：与直接 $c$-和在 $(3,5), (3,7), (5,7), (7,11), (11,13)$ 上比对误差介于 `4.26e-16` 至 `2.55e-13`；CRT Salié 公式在 74/74 个互素 $(a,b,h,k)$ 组上误差 $\le 5.08\times 10^{-14}$。
  - 非互素 $h$ 陷阱（`TRAP`）：当 $\gcd(h, ab) = 1$ 时所有 $p \mid k$ 项恒等消失；但当 $p \mid \gcd(h, k)$ 时局部因子为 $S(p\alpha', p\beta'; p^2) = p\,S(\alpha', \beta'; p) \neq 0$（模 $p$ Kloosterman 和），必须单独跟踪。
- **2. 一阶 Salié 对偶 $kh \equiv R(t_1, t_2) \pmod{a^2 b^2}$（`BARRIER` / `CIRCULAR`）**：
  - 精确分数定标：$Q = a^2 b^2 = T^{12 - 2d}$，$K_{\rm dual} = Q/C = T^{9 - 2d}$，$H = T^{5 - 4d/3}$，$M = H K_{\rm dual} = T^{14 - 10d/3}$。Salié 平凡界 $T^{12 - 2d}$（较直接 $c$-和平凡界 $T^{9 - d}$ 亏损 $ab/C = T^{3 - d}$）。
  - 关于 $(t_1, t_2)$ 的主项恒等消失（`PROVED-CANDIDATE`）：Ramanujan 和 $c_{a^2}(2)c_{b^2}(2) = 0$（验证 $\le 3.45\times 10^{-29}$）。
  - 分布水平硬墙：$\theta(d) = \log_M(Q) = \frac{12 - 2d}{14 - 10d/3}$ 在 $d = 0$ 为 $6/7$ (`0.8571`)，$d = 0.359$ 为 $16923/19205$ (`0.8812`)，$d = 15/16$ 为 $27/29$ (`0.9310`)，严格超出 BV ($1/2$) 与 BFI ($2/3$)。
  - 关于 $(t_1, t_2)$ 拆 CS 失败：即使每 $(t_1, t_2)$ 取满平方根余项 $(M/Q)^{1/2} = T^{1 - 2d/3}$，舍弃 $e(2t_1/a^2 + 2t_2/b^2)$ 仍得 $T^{11 - 4d/3} \gg T^7$（差 $T^{4 - 4d/3}$）。
  - Poisson 对合循环（`CIRCULAR`）：对 $k$ 做 Poisson 严格退回原 $c$-和；对 $h$ 做 Poisson 将 $H$ 展宽为 $J = Q/H = T^{7 - 2d/3}$（`OPEN`）。
- **3. 保留 $h$ 在内层的二阶 Salié 对偶（`BARRIER` / `CIRCULAR`）**：
  - 目标 $E = \frac{1}{H}\sum_{h,a,b}|S_{a,b,h}|^2 \ll T^{8 + d}$（原平凡界 $T^{12 - d}$，$c_1 = c_2$ 对角线 $T^{9 - d}$）。
  - $T^{9 - d}$ 对角线精确定位（`PROVED-CANDIDATE` / `BARRIER`）：100% 的 $c_1 = c_2$ 对角线通过 Plancherel 隐藏在 $k_1 = k_2$ 同号项（$t_{11} = t_{12}, t_{21} = t_{22}$）中，精确为 $ABC = T^{9 - d}$。在 $(3, 5)$ 完整互素群 $(\mathbb{Z}/225\mathbb{Z})^\times$ 数值验证：直接均值 `26.314748` 与同号对偶均值 `26.314748` 吻合至 `9.24e-14`，异号项与 $k_1 \neq k_2$ 项均值恒零。
  - 正定性障碍：因 $E \ge E_{c_1 = c_2} \sim T^{9 - d}$，任何固定 $(a, b)$ 二阶矩在 $d < 1/2$ 均不可能突破 $T^{8 + d}$。非对角 $k_1 \neq k_2$：无相消 $T^{18 - 3d}$；仅 $\sqrt{H}$ 相消 $T^{31/2 - 7d/3}$（$d = 0.359$ 为 `14.6623`）；平方乘积子轨迹 $k_1 k_2 = \square$ 无相位相消已达 $T^{9 - d}$。

---

## 6. Wave 11 增补（打破固定 $(a,b)$ CS — 穷举 14 种划分矩阵、`hb|ac` 解耦与对抗审计，累计 36 条并行线）

- **1. 穷举 Cauchy–Schwarz 与 Hölder 划分矩阵（`PROVED-CANDIDATE`）**：
  - 在 $\{h, a, b, c\}$ 全部 14 种非平凡二划分（$U$ 在外，$V$ 在内）中，恰有 11 种在 $d \in [0, 1/2]$ 一致通过 $N_{\rm diag} \le T^7$；仅 `hab|c`、`hac|b`、`hbc|a` 失败（`BARRIER`：$d = 0$ 时 $N_{\rm diag} = 7.5$；$d = 0.359$ 时为 `7.141, 7.141, 7.321`）。
  - 所有 4 种 $h \in U$ 达标划分（`h|abc`、`ha|bc`、`hb|ac`、`hc|ab`）将 $h$ 作纯几何级数求和后均给出统一的正等分布缓冲垫：$\text{Cushion}(h \in U) = H - (4 - 2d) = 1 + \frac{2}{3}d$（$d = 0$ 为 $T^1$；$d = 0.359$ 为 $T^{1.2393}$；$d = 1/2$ 为 $T^{4/3}$）。
  - 高阶 Hölder $2r$ 阶矩（$r \ge 2$）在 $h \in U$ 下缓冲垫严格为负（`BARRIER`：$r = 2$ 时 $d = 0$ 为 $-3$，$d = 0.359$ 为 `-2.0427`）。
- **2. 权重分离、阿基米德平移与对抗循环性审计（`CONFIRMED` / `NON-CIRCULAR` / `TRAP`）**：
  - Fourier + Taylor 分离 $(K/q)\widehat{w}(hK/q)$ 中的 $q = ab + (a+b)c$ 仅引入 $O(T^\varepsilon)$ 开销（`CONFIRMED`）；阿基米德相移 $H \cdot T^{-7 - d/3} = T^{-2 - 5d/3} \ll 1$ 可忽略（`CONFIRMED`）。
  - 非循环性确认（`NON-CIRCULAR`）：$M_{\rm count}$ 在 `hc|ab` 下目标 $M_{\rm target} = T^{11}$（与 $d$ 无关）、启发式 $M_{\rm heur} = T^{10 - 2d/3}$，而 $\sum_c N_c^2 \sim T^{5 + 2d/3}$ 比 $M_{\rm heur}$ 低整整一个因子 $H = T^{5 - 4d/3}$。
  - 零点轨迹与数值探针（奇数 $[10, 25]$ 与素数 $[11, 47]$，$H \in \{10, 20, 50\}$）：对称交换 $(a_2, b_2) = (b_1, a_1)$ 仅使对角线翻倍（渐近无害）；$x_c/q$ 中 104/104 处非平凡精确碰撞均满足 $q_1 = q_2$ 即 $(a_1+c)(b_1+c) = (a_2+c)(b_2+c)$，受控于 $T^\varepsilon \cdot \#\text{diag}$；扣除对称交换后观测/启发式比值紧贴 `0.97`–`1.06`，无隐藏高维碰撞族。
- **3. 最强达标划分：`hb | ac`（$(h,b)$ 置外，$(a,c)$ 置内）与 Bézout 互反翻转（`PROVED-CANDIDATE` / `OPEN`）**：
  - 固定 $(h, b)$ 在外把公共分母降低整整 $B^2 = T^6$，从 $T^{24 - 4d}$ 压至 $Q = a_1^2 a_2^2 b^2 = T^{18 - 4d}$（$d = 0.359$ 时 `16.564`，$Q/H = T^{12.043}$），对角线 $N_{\rm diag} = T^{6 - d/2}$（`5.8205`），缓冲 $T^{1 + 2d/3}$（`1.2393`）。
  - 通分 $\Delta\Phi \equiv r / (a_1^2 a_2^2 b^2) \pmod 1$（$|r| \ll Q/H$）使 $c_1, c_2$ 模 $a_1^2, a_2^2$ 完全解耦：$a_2^2 b\,\overline{a_1 + c_1} \equiv r \pmod{a_1^2}$、$-a_1^2 b\,\overline{a_2 + c_2} \equiv r \pmod{a_2^2}$、$a_1^2 a_2^2(\overline{a_1(b+c_1)} - \overline{a_2(b+c_2)}) \equiv r \pmod{b^2}$。
  - Bézout 互反翻转（150/150 零误差）：$\Phi(a,b;c) \equiv -\frac{\overline{a^2}}{b(a+c)} - \frac{\overline{b^2}}{a(b+c)} + O(T^{-12 + 2d}) \equiv -\frac{\overline{a^2}}{bc} + \frac{\overline{a}}{bc^2} - \frac{\overline{b^2}}{ac} + \frac{\overline{b}}{ac^2} + O(T^{-9 + 2d}) \pmod 1$。

---

## 7. Wave 12 增补（Korselt-to-$\Phi$ 精确对齐、4 项线性模分解与 `hb|ac` / `ab|hc` 审计，累计 39 条并行线）

- **1. Korselt-to-$\Phi$ 精确恒等式对齐（`PROVED-CANDIDATE` — 彻底关闭 Wave 11 符号陷阱）**：
  - 对两两互素 $(a, b, c)$ 与 $q = ab + (a+b)c = (a+c)(b+c) - c^2$，Korselt 同余塌缩为 $qm + (a+b+c) \equiv 0 \pmod{abc}$，精确互反恒等式为：
    $$\Phi(a, b; c) := \frac{\overline{b(a+c)}}{a^2} + \frac{\overline{a(b+c)}}{b^2} \equiv \frac{x(a,b,c)}{q} + \frac{a^2 + ab + b^2}{a^2 b^2 q} \pmod 1,$$
    其中 $x(a,b,c) \pmod q$ 有三种完全等价的精确形式：
    $$x(a,b,c) \equiv -(a^2 + ab + b^2)\overline{a^2 b^2} \equiv \overline{ab} - \overline{c^2} \equiv (a + b + c)\overline{abc} \pmod q.$$
  - 且 $m_0/(abc) \equiv \Phi(a,b;c) - \frac{a^2+ab+b^2}{a^2 b^2 q} - \frac{a+b+c}{abc\,q} \pmod 1$，两处阿基米德尾项均为 $O(T^{-12+2d}) \ll H^{-1}$。
  - 在 200/200 随机互素三元组、20/20 平衡/非平衡三元组及 7/7 真实 $C_3$ Carmichael 数（`561, 1105, 1729, 2465, 2821, 6601, 8911`）上精确零误差验证。Wave 11 差异根因：$-\overline{c^2}/q$ 与 $\Phi$ 精确相差 $+\overline{ab}/q \pmod 1$。
- **2. $h$ 在内层双线性通道（`ab|hc`, `bc|ha`, `abc|h`）与 4 项线性模分解**：
  - **4 项线性模分解（`PROVED-CANDIDATE`）**：Bézout 互反 + CRT 彻底消去 $a^2, b^2$ 平方模障碍：
    $$\Phi(a,b,c) \equiv -\frac{\overline{a^2(a+c)}}{b} - \frac{\overline{b^2(b+c)}}{a} - \frac{\overline{c^2 b}}{a+c} - \frac{\overline{c^2 a}}{b+c} + O(T^{-12+2d}) \pmod 1.$$
  - **`abc | h`（`BARRIER` — 严格循环）**：化归为 $N_{\rm count} \ll T^{5 + d}$，比原目标 $T^7$ 反严 $T^{2 - d}$。
  - **`ab | hc` 与 `bc | ha`（`OPEN` / 仅靠 $\sqrt{|U|}$ 仍亏损）**：均非循环，且偏对角线 $h_1 = h_2$ 平凡通过（余量 $1 + 2d/3$）；但即便拿到 $\sqrt{|U|}$ 满平方根相消（对 $V^2$ 取三角不等式），仍超出 $M_{\rm targ}$：`ab|hc` 超 $+1 - 3d/2$（$d=0.359$ 为 `+0.4615`），`bc|ha` 超 $+1 - 2d$（$d=0.359$ 为 `+0.2820`，$d=1/2$ 归零）。必须同时从 $V^2$ 提取联合相消。
- **3. `hb | ac` 对抗审计与 $q_1 q_2$ 降模（`CIRCULAR` / `BARRIER` / `OPEN`）**：
  - **对 $r$ 做 Poisson 求和（`CIRCULAR`）**：因 $R = Q/H = T^{13 - 8d/3}$，模 $Q = a_1^2 a_2^2 b^2$ 的对偶长度恰为 $Q/R = H = T^{5 - 4d/3}$，精确退回原 $h$-和。
  - **非线性与放弃模 $b^2$（`BARRIER`）**：放弃模 $b^2$ 损失 $T^6$，爆至 $T^{16 - 2d/3} \gg T^{11}$；原始 Bézout 互反将分母膨大至 $Q_{\rm rec} = T^{21 - 2d}$。
  - **$q_1 q_2$ 降模（`OPEN`）**：代入 $\Phi(a_i,b;c_i) = x_i/q_i + O(T^{-12+2d})$ 将公共分母从 $T^{18-4d}$ 压至 $q_1 q_2 = T^{12}$（$|r| \le R_q = q_1 q_2 / H = T^{7 + 4d/3}$），且 $(a_i+b)(c_i+b) = q_i + b^2 \sim T^6$ 仅靠除数界损失 $T^\varepsilon$。

---

## 8. Wave 13 增补（`hb|ac` 的 $(u,v,b)$ 坐标化简与 `bc|ha` 二次 CS / 谱审计，累计 42 条并行线）

- **1. 精确 $(u, v, b)$ 因子坐标恒等式（`PROVED-CANDIDATE`，200/200 双线独立验证）**：
  固定 $b \sim T^3$，设 $u = a + b, v = c + b, s = u + v = a + c + 2b, q = uv - b^2$，则：
  $$x(a,b,c) \equiv (s - b)\,\overline{b^2(2b - s)} \pmod q,$$
  即 $x \pmod q$ 仅通过和 $s$ 与模 $q = uv - b^2$ 依赖 $(u, v)$。
- **2. `hb | ac` 机制 A & B 对抗审计（`TRAP` / `BARRIER`）与机制 C（`OPEN`）**：
  - **机制 A（乘以 $2b - s$，`TRAP` / `CIRCULAR`）**：虽然 $\frac{(2b-s)x}{q} \equiv \frac{m}{b^2} + \frac{s-b}{b^2 q} \pmod 1$ 精确成立（200/200），但所得弧 $\|(2b-s)\theta - m/b^2\| \le T^{-2 + 4d/3}$ 因 $1/b^2 = T^{-6} \ll T^{-2 + 4d/3}$ 而 **100% 平凡化**（每条弧内落入 $T^{4 + 4d/3}$ 个整数 $m$）；重新加回 $m \equiv -(s-b)\overline{uv} \pmod{b^2}$ 则严格循环（`CIRCULAR`）。
  - **机制 B（乘以 $b^2(2b-s_1)(2b-s_2)$ 或 $D_2 = b^2(2b-s_2)$，`BARRIER`）**：乘子超出 $H$ 达 $T^{7 + 4d/3}$ 与 $T^{4 + 4d/3}$，单靠丢番图不等式完全平凡。
  - **机制 C（当前最锐利 `hb|ac` 目标，`OPEN`）**：固定 $(b, a_1, c_1, s_2)$ 后，$\|x_2/q_2 - \theta\| \le 1/H$ 精确等价于模 $D_2 = b^2(2b-s_2) \sim T^9$ 的单个二次同余：
    $$M_2\bigl(u_2(s_2 - u_2) - b^2\bigr) \equiv -(s_2 - b) \pmod{D_2}, \quad M_2 \in I\text{（长度 } T^{4 + 4d/3}\text{）},\; a_2 \sim T^{3 - d}.$$
    按 CRT 拆分为 $M_2 a_2^2 \equiv b \pmod{2b - s_2}$ 与 $M_2(a_2 c_2 + b(a_2 + c_2)) \equiv -(a_2 + c_2 + b) \pmod{b^2}$。关键特征：$|I| = T^{4.479}$（$d = 0.359$）恰好落在 $\sqrt{D_2} = T^{4.5}$ 临界线上，$a_2 = T^{2.641} < T^{4.5}$；仅用模 $b^2$ 给 $T^{13 - 2d/3} \gg T^{11}$，满模 $D_2$ 均匀分布达 $T^{10 - 2d/3} \ll T^{11}$。
- **3. `bc | ha` 4 项线性模、二次 CS 与谱黑盒审计（`BARRIER` / `OPEN`）**：
  - 4 项线性模恒等式 200/200 验证，尾项 $h\cdot \text{rem} = O(T^{-7 + 2d/3}) = o(1)$。
  - **二次 Cauchy–Schwarz（`BARRIER`）**：把 $(h_1, h_2, a_1, a_2)$ 放外层，对角线撞 $T^{19 - 14d/3}$，超 $M_{\rm targ} = T^{18 - 8d/3}$ 达 $+1 - 2d$（$d = 0.359$ 为 `+0.2820`）；因 $|BC| = T^6 < T^{8 - 4d}$，任何把 $(h_1, h_2, a_1, a_2)$ 视作无结构外层变量的 CS 均无法过关。
  - **直接套用 KMS / FKM / Deshouillers–Iwaniec（`BARRIER`）**：4 项相位同时耦合 4 组变动模 $(b, a_1, a_2, a_1+c, a_2+c, b+c)$，固定 $b$ 时复合模 $Q_b = T^{12 - 2d} \gg B = T^3$，超出单模迹函数与 Kuznetsov 适用范围。
  - **偏对角线 $\text{PD}(a_1 = a_2)$ 去逆元线性化（`PROVED-CANDIDATE`，200/200；计数 `OPEN`）**：通分消去全部模逆得 $b \equiv m(a+c) \pmod{a^2}$、$a \equiv m(b+c) \pmod{b^2}$（$|m| \le T^{7 - 2d/3}$），消去 $c$ 化为无模逆整方程 $(m + 1)(b - a) = vb^2 - ua^2$；证明 $\#\{(a,b,c) : \|\Phi\| \ll H^{-1}\} \ll T^8$（从 $ABC = T^{9 - d}$ 省出 $T^{1 - d}$）仍开放。

---

## 9. 13 轮（42 路）之后剩下的两个核心开放瓶颈（`OPEN`）

1. **机制 C 模 $D_2 = b^2(2b - s_2) \sim T^9$ 的双线性二次同余计数**：在 $|I| = T^{4 + 4d/3} \approx \sqrt{D_2}$、$a_2 \sim T^{3 - d}$ 上对 $M_2(u_2(s_2 - u_2) - b^2) \equiv -(s_2 - b) \pmod{D_2}$ 省出 $T^{4 - 2d}$（相对启发式 $T^{10 - 2d/3}$ 有 $T^{1 + 2d/3}$ 缓冲）。
2. **去模逆整方程 $(m + 1)(b - a) = vb^2 - ua^2$ 与平滑 $h$-能量**：不先做 CS 而直接统计该整方程的解数（目标 $T^8$）及其 $(a_1, a_2, b, c)$ 耦合能量。
