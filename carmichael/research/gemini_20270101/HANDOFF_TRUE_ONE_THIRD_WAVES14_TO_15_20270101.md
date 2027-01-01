# C3 直攻真 1/3 阶段交接（Wave 14–15：跟进远端 C3-284 与新无条件剪枝，2027-01-01）

- **时间**：2027-01-01 15:35（本地时间）
- **衔接关系**：
  - Wave 1–2：`HANDOFF_SWARM_20270101.md`
  - Wave 3–5：`HANDOFF_TRUE_ONE_THIRD_20270101.md`
  - Wave 6–13：`HANDOFF_TRUE_ONE_THIRD_WAVES6_TO_13_20270101.md`
  - 本文：**Wave 14–15 详版**（累计 48 条并行线，与 Google Drive 主文档 `C3_True_One_Third_Handoff_Wave3_to_Wave6_20270101` 完整镜像）。
- **远端基准**：`Run-Tao/Math-Run` `main @ e436ce9ad0`（`C3-284`，2027-01-01T07:26:40Z；PR #7–#10 无新提交；全域候选仍为 `C3-136` 的 $178/525 = 1/3 + 1/175$）。

---

## 1. Wave 14：远端 `C3-257`–`C3-284` 跟进与独立对抗审计

- **`C3-274`**：独立导出与我们 Wave 9 同构的双平方模互反相位 $m_0/P \equiv \overline{c(a+b)}/b^2 + \overline{b(a+c)}/c^2 - (b+c)/(ab^2c^2) \pmod 1$。
- **`C3-280 / C3-281`（`CONFIRMED`）**：精确分数审计通过——对任意有界次真代数形状曲面 $S(a,b,c)=0$，第一剩余三元组一致给出严格幂次节省 $O_{D,\varepsilon}(X^{1/3 - 1/150 + \varepsilon})$（精确临界 $\delta < 1/129$）。
- **`C3-282`（`CONFIRMED` / 局部 `BARRIER`）**：非平衡无素性族（$c \asymp (ab)^2$, $9 \mid am+1$）阻止全域松弛低次曲面覆盖（$JD \gg X^{2/33-o(1)}$）；另构造两组平衡临界尺度非无平方因子 Pell 族。对抗审计确认 **`C3-282` 不否定 `C3-283`、`C3-284` 及我们 Waves 11–13 的斜射线靶点**（`hb|ac` 机制 C 命中 0 次）。
- **`C3-283`（`CONFIRMED`）**：8,140 组小盒穷举零失败，验证非零整载体 $E = g^3\Delta^2 m - g^2 N(t/g) \ne 0$（$P \mid E$），$g=1$ 平衡盒强制 $y \gg t^{5/18}$。
- **`C3-284`（`CONFIRMED`，无循环、无对角地板）**：在可比难盒（$X=T^{21}, a \sim A=T^{3-\delta}, b,c \sim B=T^3, M=T^{4+\delta/3}, 0 \le \delta \le 0.1$）上，真 $1/3$ 端点严格归结为两条开放充分条件：
  1. **直接符号分支计数 (2)**：$\|(1+az)\,\mathrm{inv}_{a^2}(q+as)/a^2\| \ll 1/A$ 控制在 $T^{7+\varepsilon}$（平凡 $T^{9-\delta}$，启发式 $T^6$，缓冲 $T^1$）；
  2. **全进位箱能量 (4)**：$\sum_a E_a = \sum_a \sum_{n \bmod a^2} C_a(n)^2 \ll_\varepsilon MB^2 \rho^{-4/3} = T^{10 + 5\delta/3 + \varepsilon}$（对角线 $T^{9-\delta}$，随机碰撞 $B^4/A = T^{9+\delta}$，精确余量恒等式 $\log_T(E_{\rm target}/E_{\rm heur}) = 2M - 7 = 1 + 2\delta/3$）。

---

## 2. Wave 14–15 在 `C3-284` 上的新无条件成果（`PROVED-CANDIDATE`）

### 2.1 全进位箱能量 $E_a$（`C3-284` 目标 (4)）
- **精确因子分解与去 $j, s$ 进位同余（500/500 验证）**：令 $t = (uq - a)/s = vq - az \in (0, q)$，则
  $$uq - ts = a, \qquad (ub - t)(uc - t) = t^2 + au > 0.$$
  在 $\gcd(a, s) = 1$ 下（`C3-279` 已无条件删去 $\gcd(a,s) \ge T^{\delta/3}$），进位同余化简为：
  $$n(q + as) \equiv 1 - t - au \pmod{a^2}, \qquad (ns + u)(t + au) \equiv u - an \pmod{a^2},$$
  且自动有 $\gcd(ns+u, a) = 1$、$\gcd(u, s) = 1$。
  - **对抗审稿 `TRAP`（500/500 核验）**：当 $\gcd(a, s) > 1$ 时，由 $s(t + au + n(q+as) - 1) \equiv 0 \pmod{a^2}$ 消去 $s$ 仅在模 $a^2 / \gcd(a^2, s)$ 下成立（194/194 组 $\gcd(a,s)>1$ 反例均在模 $a^2$ 下失败）。
- **精确 CRT 逐点界与总量界（零 $\varepsilon$）**：
  - 固定 $(a, u, n, s)$ 且 $\gcd(a, s) = 1$，由模 $a^2$ 与模 $s$ 联立 CRT 唯一确定 $q \bmod a^2 s \sim T^{9-2\delta} \gg B^2 = T^6$，故每个 $s$ 至多 2 对 $(b,c)$，即 $C_{a,u}(n) \ll B$。
  - 固定 $(u, b, c)$，由 $a \equiv uq \pmod s$ 与 $A \le B$ 仅得 $O(1)$ 个 $a$，故 $\sum_{a, u \le U} C_{a,u} \ll UB^2$。
- **无条件小 $u$ 剪枝翻倍至 $U \le T^{1/2 + 5\delta/6}$**：
  由柯西–施瓦茨，
  $$\sum_{a \sim A} \sum_{n \bmod a^2} \Bigl(\sum_{u \le U} C_{a,u}(n)\Bigr)^2 \le U \cdot B \cdot (UB^2) = U^2 T^9 \ll T^{10 + 5\delta/3} \iff U \le T^{1/2 + 5\delta/6},$$
  将 Wave 14 的 $T^{1/4 + 2\delta/3}$ 指数直接翻倍（$\delta=0$: `0.25 -> 0.50`；$\delta=0.1$: `0.3167 -> 0.5833`）。（条件性 Weil 双曲线界可进一步推至 $T^{1/2 + 4\delta/3}$，待补齐 $\gcd(u-an, a^2)$ 分层。）

### 2.2 直接符号分支计数（`C3-284` 目标 (2)）
- **去 $z$ 精确次位同余（500/500 验证）**：$r(q + as) \equiv 1 + az \pmod{a^2}$ 严格等价于 $rq - 1 = at_0$ 且 $s(t_0 + rs) \equiv 1 + yq \pmod a$（$y = \mathrm{inv}_s(b^2) \in [1, s)$），回升模 $a^2$ 为
  $$q(rs - ay) \equiv s + a(1 - rs^2) \pmod{a^2}.$$
- **无条件小 $|r|$ 剪枝（`CONFIRMED`）**：由 $a \mid (rbc - 1)$（$r=0$ 不可能），除数界无条件剪除全部 **$1 \le |r| \le T^1$** 至 $O(T^{7+\varepsilon})$。
- **无条件小 $|t_0|$ 剪枝（`PROVED-CANDIDATE`）**：由 $rbc = at_0 + 1$，除数界无条件剪除全部 **$|t_0| \le T^{4+\delta}$** 至 $O(T^{7+\varepsilon})$。
- **无条件小 $u$ 剪枝（Wave 14）**：全部 **$u \le T^{(1+\delta)/2}$** 剪除至 $O(T^{7+\varepsilon})$。

---

## 3. Wave 15 新确认的硬障碍与循环性定论（`BARRIER` / `CIRCULAR`）

- **Wave 13 `hb|ac` 机制 C 完备化（`BARRIER` + `CIRCULAR`，正式收口）**：
  - 对 $M_2 \in I$（长度 $T^{4+4d/3}$）做模 $D_2 = b^2(2b-s_2) \sim T^9$ 逐点完备化，误差 $\sqrt{D_2} = T^{9/2} > |I|$ 对全部 $0 \le d < 3/8 = 0.375$ 失败（`BARRIER`）。
  - 模 $D_2$ 的 Poisson 求和对偶长度为 $L = D_2 / |I| = H = T^{5 - 4d/3}$，精确对合退回原始 $h$-和（`CIRCULAR`，数值验证至 `1.08e-16`）。
- **`C3-284` 能量 $E_a$ 的逐点界上限（`BARRIER`）**：即使在同 $u$ 对角线 $u_1 = u_2$ 上，纯按 $u$ 做 CS 的 $\sum_{a,u} C_{a,u}^2$ 已达 $AB^3 = T^{12-\delta} \gg T^{10+5\delta/3}$，无法仅靠逐点界 $C_{a,u}(n)$ 触及泛型 $u \sim B = T^3$。

---

## 4. 截至 Wave 15（48 条并行线）的最锐利下一步（`OPEN`）

1. **`C3-284` 进位箱能量 $E_a$（泛型 $u \in (T^{1/2 + 5\delta/6}, T^3]$）**：在保留 $n$-平均与 $a \sim A$ 平均的前提下，利用提升同余 $n_1 q + n_0 s + u + Q \equiv 0 \pmod a$ 与真实对判别式 $s^2 - 4q = (c-b)^2$ 省出 $T^{5 - 8\delta/3}$。
2. **`C3-284` 直接分支 (2)（$T^1 < |r| \ll T^{3-\delta}$，$T^{4+\delta} < |t_0| \ll T^6$）**：利用去 $z$ 双模耦合系统 $q(rs - ay) \equiv s + a(1 - rs^2) \pmod{a^2}$ 与 $yb^2 \equiv 1 \pmod s$ 省出 $T^{2-\delta}$（相对启发式 $T^6$ 有 $T^1$ 缓冲）。
