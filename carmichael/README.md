# 3 素因子 Carmichael 数上界突破研究：$C_3(x) \ll_\varepsilon x^{7/20+\varepsilon}$

- **立项日期**: 2026-12-30
- **核心目标**: 打破 **D. R. Heath-Brown (2007)**（*Hardy–Ramanujan J.* 30, 6–12）保持近 20 年的无条件世界纪录 $C_3(x) \ll_\varepsilon x^{7/20+\varepsilon}$（Granville–Pomerance 猜想真实阶为 $x^{1/3}(\log x)^{-3}$）。
- **独立性与开放状态（截至 2026-12）**: 该问题不受 RH / Dirichlet GRH / ABC 猜想的 2026 年形式化进展直接解决，也不受 Selberg 奇偶壁垒死锁；$7/20 = 0.35$ 仍是当前已知最优指数。

---

## 一、精确丢番图参数化（Korselt 判据）

设 $n = pqr \le x$（$p < q < r$ 素数）为 3 素因子 Carmichael 数。令 $m = \gcd(p-1, q-1, r-1)$，记
$$p = am + 1,\qquad q = bm + 1,\qquad r = cm + 1,$$
其中 $1 \le a < b < c$ 且 $\gcd(a,b,c) = 1$。由 Korselt 判据 $am \mid pqr - 1$，得 $a \mid (bcm + b + c)$（同理 $b \mid (acm+a+c)$、$c \mid (abm+a+b)$）。若素数 $\ell \mid \gcd(a,b)$，则 $\ell \mid c$，矛盾，故 **$a, b, c$ 自动两两互素**。因此存在正整数 $k$ 满足核心方程：
$$(ab + ac + bc)m + a + b + c = abck, \qquad M^3 A B C \le x,\quad K \ll M/A.$$

---

## 二、Heath-Brown (2007) 二进箱线性规划与唯一极值瓶颈点

在二进箱 $a \sim A = x^\alpha,\ b \sim B = x^\beta,\ c \sim C = x^\gamma,\ m \sim M = x^\mu$（$0 \le \alpha \le \beta \le \gamma$，$3\mu + \alpha + \beta + \gamma \le 1$）上，Heath-Brown 的三个界对应线性约束：
1. **界 1（式 6，初等除数界）**：$C_3 \ll_\varepsilon x^\varepsilon BM \implies z \le \beta + \mu$；
2. **界 2（式 10，换元 $h = ak - m$ 除数界）**：$C_3 \ll_\varepsilon x^\varepsilon M^2 A B^{-1} \implies z \le 2\mu + \alpha - \beta$；
3. **界 3（式 11，同余 $m \equiv -(b+c)^{-1} - a^{-1} \pmod{bc}$ 的 $\theta$-平滑 + 柯西–施瓦茨 + Ramanujan 和）**：
   $$C_3 \ll_\varepsilon x^\varepsilon \Bigl(MA + A^{1/2}BC + A^{3/2}(BC)^{1/2}\Bigr).$$

精确 LP 求解（见 `hb_lp_verify.py`）给出三个分支的严格最大值：
- **分支 3a（主项 $MA$）**：$\max z = 1/3 = 0.333333$，极值点 $(\tfrac{1}{6}, \tfrac{1}{6}, \tfrac{1}{6}, \tfrac{1}{6})$（已达猜想阶 $1/3$）；
- **分支 3b（不完整 Ramanujan 和 $A^{3/2}(BC)^{1/2}$）**：$\max z = 11/32 = 0.343750 < 7/20$，极值点 $(\tfrac{1}{8}, \tfrac{5}{32}, \tfrac{5}{32}, \tfrac{3}{16})$；
- **分支 3c（柯西–施瓦茨对角项 $A^{1/2}BC$，唯一瓶颈）**：
  $$\max z = \frac{7}{20} = 0.350000 \quad \text{唯一极值点：}\quad (\alpha, \beta, \gamma, \mu) = \left(\frac{1}{10},\; \frac{3}{20},\; \frac{3}{20},\; \frac{1}{5}\right),\quad \kappa = \frac{1}{10}.$$

---

## 三、三条主攻突破口

### 突破口 A（第一优先级）：保留符号 + CRT 精确双线性相位分解
因为 $\gcd(b,c) = 1$，同余 $r \equiv -(b+c)^{-1} - a^{-1} \pmod{bc}$ 按中国剩余定理精确分裂：
- 模 $b$ 时 $-(b+c)^{-1} \equiv -c^{-1} \pmod b$；模 $c$ 时 $-(b+c)^{-1} \equiv -b^{-1} \pmod c$；
- 故 $e(nr/(bc))$ 精确分解为模 $b$ 与模 $c$ 的有理相位乘积：
  $$e\!\left(\frac{-n(\overline{c}^2 + \overline{ac})}{b}\right) \cdot e\!\left(\frac{-n(\overline{b}^2 + \overline{ab})}{c}\right).$$
Heath-Brown 提前对 $(b,c)$ 加绝对值并用柯西–施瓦茨，导致内层长度为 $A$ 的和锁死在均方根 $A^{1/2}$。保留符号并在 $(a, b, c, n)$ 上应用双线性 Kloosterman / 大筛法 / 谱理论，是直接压破 $A^{1/2}BC$ 的核心路径。

### 突破口 B：压低界 1 或界 2（同余短区间除数平均稀疏性）
在极值点 $(0.10, 0.15, 0.15, 0.20)$，界 1（$BM$）与界 2（$M^2 A B^{-1}$）同样取紧值 $x^{0.35}$。两者均使用了粗糙的全除数界 $\tau(N_i) \ll x^\varepsilon$，忽略了：
- 界 2 中 $N_2 = (am+1)^2 + ah \sim x^{0.60}$（注：原稿笔误写为 `- ha`，已由三方独立核验修正为 `+ ah`）的因子 $d_1 = hb - am - 1 \sim x^{0.30}$ 必须满足**模 $h \sim x^{0.15}$ 的固定同余 $d_1 \equiv -(am+1) \pmod h$**。
若能在 $(h, m)$ 平均下对带模同余约束的除数计数打出任意幂次节省，立刻打破 $7/20$。

### 突破口 C：极值盒真实 3-Carmichael 数据反演与 LP 灵敏度监控
利用 `hb_lp_verify.py` 的灵敏度分析与 $(a,b,c,m,k)$ 参数化快速枚举，对比真实解在 $(\alpha,\beta,\gamma,\mu)$ 空间的密度分布与双线性指数和的真实抵消尺度。

---

## 四、快速验证命令

```powershell
python -B hb_lp_verify.py
```
