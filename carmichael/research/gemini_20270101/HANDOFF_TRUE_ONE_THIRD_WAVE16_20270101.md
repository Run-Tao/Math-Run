# C3 直攻真 1/3 阶段交接（Wave 16：跟进 C3-285/286 与跨斜率行列式新界，2027-01-01）

- **时间**：2027-01-01 15:45（本地时间）
- **衔接关系**：
  - Wave 1–2：`HANDOFF_SWARM_20270101.md`
  - Wave 3–5：`HANDOFF_TRUE_ONE_THIRD_20270101.md`
  - Wave 6–13：`HANDOFF_TRUE_ONE_THIRD_WAVES6_TO_13_20270101.md`
  - Wave 14–15：`HANDOFF_TRUE_ONE_THIRD_WAVES14_TO_15_20270101.md`
  - 本文：**Wave 16 详版**（累计 51 条并行线，与 Google Drive 主文档 `C3_True_One_Third_Handoff_Wave3_to_Wave6_20270101` 完整镜像）。
- **远端基准**：`Run-Tao/Math-Run` `main @ 5a51ea5d2d`（`C3-286`，2027-01-01T07:38:13Z）；Antigravity 仍为 PR `#10`（Round 5，`646b7091a9`），Codex 仍为 PR `#7`（`c5825dbb08`）；全域无条件候选仍为 `C3-136` 的 $178/525 = 1/3 + 1/175$。

---

## 1. 远端 `C3-285`、`C3-286` 与新版 `C3-281`/`C3-283` 独立对抗审计（全部 `CONFIRMED`）

- **`C3-285`（仿射直线完备化与直纹面预算，`CONFIRMED`）**：
  - 固定 $k > 0$，任意实仿射直线至多含 $O_\varepsilon(X^\varepsilon)$ 个真实两两互素解（二次型 $Q(v)=v_1v_2+v_2v_3+v_3v_1$ 符号差 $(1,2)$、结式 $\operatorname{Res}(E,H)\ne 0$，100/100 验证）。
  - 非竖直直纹面覆盖预算 $J \le (ABC)^{1/3} X^{o(1)} = T^{3-\delta/3+o(1)}$ 足以达 $1/3$；有限域合成云 $c \equiv a^2 + Db^2 + k + \lambda \pmod p$（在 $p=17, D=3$ 上核验 87 组互素三元组，直线最大交点数 2）证明单靠直线占点与互素性无法跳过 $k$ 与形状的算术耦合（`BARRIER`）。
- **`C3-286`（无上限同近似斜率中心能量，`CONFIRMED`）**：
  - 中心比 $\xi = h/n = \frac{s}{q}+\frac{a}{qn}$（$qh - sn = a$，177/177 真实解与 100/100 随机组验证），无需 $g=\gcd(m,k)$ 上限或 $(h,n)$ 互素掩码，无条件证得 $\sum d \ll_\varepsilon X^\varepsilon L$（$L = AM^2/B = T^{8-\delta/3}$），从而全部同近似斜率（$e = uv' - u'v = 0$）近邻对总质量 $\ll_\varepsilon X^\varepsilon L$，严格低于真 $1/3$ 所需居中方差目标 $L\rho^{-1/3} = T^8$（富余 $\rho^{1/3}$）。
  - 剩余开放核心：异近似斜率（$e = uv' - u'v \ne 0$）居中方差 $\sum_j (\Lambda_j - \lambda_j)^2 \ll_\varepsilon X^\varepsilon L\rho^{-1/3} = T^8$（未居中异斜率对质量 $LJ = T^{9-\delta}$，需省 $J\rho^{1/3} = T^{1-\delta}$）。
- **`C3-281` 与 `C3-283` 更新（`CONFIRMED`）**：
  - `C3-281` 量化了统一四次方次数预算 $O_\varepsilon((1+D)^4 X^{1/3 - 1/150 + \varepsilon})$（覆盖预算 $\sum_i (1+D_i)^4 \le X^{1/150+o(1)}$）。
  - `C3-283` 增补的正方差位 $z\ell = 2EL + g\Delta^2 J$（$J = e_1 k - 9m > 0$）与固定间距结式完备化在 **600/600** 真实互素解上零失败通过，并给出不平衡间距删剪（$\gcd(p,q)\ge \rho^{-4/3}$、$c - b \le A\rho^{1/3}$）。

---

## 2. Wave 16 新产出的无条件成果（`PROVED-CANDIDATE`）

### 2.1 `C3-286` 的无条件有界跨斜率行列式扩展（200/200 代数核验）
对无上限、无掩码中心列表（$\xi, \xi' \in I$）及任意 $E_0 \ge 1, D_0 \ge 1$：
$$\#\bigl\{\text{有序对} : 0 < |uv' - u'v| \le E_0,\; \min(d,d') \le D_0,\; |\xi-\xi'| \lesssim \Delta_0\bigr\} \ll_\varepsilon X^\varepsilon L E_0 (1 + \rho D_0).$$
- **证明要点**：由 $\tau = hn' - h'n = dd'e + h - h'$ 代入消去 $h'$ 并除以 $d$ 得 $u(n' - n) = d'en - v\tau \implies v\tau \equiv d'en \pmod u$（$\gcd(u,v)=1$）。因 $|\tau| \lesssim \rho^2 M$ 且 $u \asymp \rho M/d$，每组 $(d,u,v,d',e)$ 至多 $O(1 + \rho d)$ 个 $\tau$，每个 $\tau$ 唯一决定 $(h', n')$ 并由 $a' \mid n'-1$ 给出 $O_\varepsilon(X^\varepsilon)$ 组 $(a',m',k')$。结合 `C3-286` 一阶矩 $\sum d \ll_\varepsilon X^\varepsilon L$（Markov 给 $\#\{d\asymp D\} \ll_\varepsilon X^\varepsilon L/D$）及 $(d,u,v) \leftrightarrow (d',u',v')$ 对称取极小，二进求和即得。
- **直接推论**：取 $D_0 = \rho^{-1} = B/A = T^\delta$、$E_0 = \rho^{-1/3} = T^{\delta/3}$，全部 **$0 < |e| \le \rho^{-1/3}$ 且 $\min(d,d') \le \rho^{-1}$** 的跨斜率近邻对总质量 $\ll_\varepsilon X^\varepsilon L\rho^{-1/3} = O_\varepsilon(X^\varepsilon T^8)$，**无需任何相消即可直接满足 `C3-286` 的真 $1/3$ 方差预算**（$E_0 = O(1), D_0 = \rho^{-1}$ 时达纯对角阶 $O_\varepsilon(X^\varepsilon L)$）。
- **大 $e$ 精确亏损诊断（`BARRIER`）**：相对启发式 $LE_0/B$ 精确损失因子 $B = (B/A)\cdot A = T^3$（分别来自 $O(1+\rho d)$ 在 $d=1$ 向上取整损失 $B/A$，以及仅用 $a'\mid n'-1$ 未强制 $a'\mid h'+m'$ 损失 $A$）。剩余开放行列式区间为 $e \in (\rho^{-1/3}, H_{\rm ctr}] = (T^{\delta/3}, T^{4-2\delta/3}]$。

### 2.2 `C3-284` 真短窗上的精确局域化 $r_1 \in \{0, 1\}$（32/32 核验）
- 在真实短窗（$m \asymp M \ll Q = B^2$）上，$n_{\rm car}^{\rm signed} = \lfloor h/s \rfloor \asymp J = AM/B^2 = T^{1 - 2\delta/3} \ll A = T^{3-\delta}$，比 `C3-284` 松弛分支 $|r| \ll A$ 收紧整整因子 $A/J = Q/M = T^{2-\delta/3}$。
- 因而 $r = v + O(J)$（$1 \le v \le a+1$），在大 $T$ 下**无条件强制 $a$-进制高位 $r_1 = \lfloor r/a \rfloor \in \{0, 1\}$**，其精确提升同余为：
  $$r_1 q s + s Q_0 - q y \equiv 1 - r_0 s^2 \pmod a \qquad (r_0 q = 1 + a Q_0).$$

---

## 3. 截至 Wave 16（51 条并行线）的核心开放靶点（`OPEN`）

1. **`C3-286` 异斜率居中方差（$e \in (\rho^{-1/3}, T^{4-2\delta/3}]$）**：需在居中方差 $\sum_j (\Lambda_j - \lambda_j)^2 \ll_\varepsilon X^\varepsilon T^8$ 中同时利用 $a' \mid (h'+m')$（收回因子 $A$）与平滑参考 $\lambda_j$ 抵消（省出 $J\rho^{1/3} = T^{1-\delta}$）。
2. **`C3-284` 真短窗 $r_1 \in \{0, 1\}$ / 全进位箱能量 $E_a$（泛型 $u > T^{1/2+5\delta/6}$）**：利用 $r = v + O(J)$ 与提升同余 $r_1 qs + sQ_0 - qy \equiv 1 - r_0 s^2 \pmod a$ 在 $(a, b, c)$ 平均下建立均匀分布。
3. **`C3-285` / `C3-281` 几何覆盖**：构造真正利用 $k$ 与形状算术耦合的非竖直直纹面覆盖（$J \le T^{3-\delta/3+o(1)}$）或四次方次数预算曲面覆盖（$\sum (1+D_i)^4 \le X^{1/150+o(1)}$）。
