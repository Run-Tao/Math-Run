# C3 5 线并行调研与对抗审计交接（2027-01-01）

- **时间**：2027-01-01 11:39（本地时间）
- **目录范围**：`D:\Run_Tao\Goldbach\carmichael`（独立新增本交接文件并追加 `PROGRESS.md`；未改动 Codex / Antigravity / Dot 任何既有稿件或远端分支）
- **基线核对**：
  - 本地第 14、15 号基线校验（`check_curve_occupancy.py`、`check_harmonic_windows.py`、`C3CurveOccupancy.lean`、`C3HarmonicWindows.lean`，共 18 项有限 Lean 4.19.0 命题）已全量实跑通过（`exit 0`，仅标准公理 `[propext, Quot.sound]`）。
  - 远端 `Run-Tao/Math-Run` 主线通过只读拉取核对 `C3-136-no-lattice-178-over-525.md`、`C3NoLattice175Certificate.py`、`C3-171`、`C3-173`、`C3-236`、`C3-237`、`C3-240`；其余 PR 头（`#7`、`#9`、`#10`）在当前网络策略下未重新拉取元数据，仍以上一轮基线（`main @ 1a58e7d9a2` / `C3-256`、`#7 @ c5825dbb0`、`#9 @ 2ef27839f`、`#10 @ 646b7091a`）为准。
- **状态标签**：`PROVED-CANDIDATE`（推导完整、待独立 Lean/人工复核）、`CONDITIONAL`（条件/数值观测）、`BARRIER`（已证定量障碍）、`DEAD END`（已剪死方向）、`OPEN`（开放问题）、`UNVERIFIED`（未直接读取远端源文件）。

---

## 1. 一句话全局状态

无条件全域候选指数仍为 **$178/525 = 1/3 + 1/175 \approx 0.33904762$**（`C3-135/136`，待外部人工同行评审）。本轮 5 线并行调研未新增全局指数突破，但锁定了 **68 顶点多面体的头号瓶颈顶点 `#1`** 与最直接可冲击 `< 178/525` 的突破口——**`(4,2)` 光滑四次曲线的分情况二次双有理投影（仅剩 `(i, d')=(2,3)` 一个子情况）**，同时完成第 14、15 号对抗审计并剪死 5 条死路。

---

## 2. 5 线成果总账

### Track E · 跨轨启发与 `178/525` 68 顶点多面体瓶颈定位
复跑远端 `C3NoLattice175Certificate.py`（`counts = [8,5,10,11,8,5,10,11]`，`z = 178/525`，`loss = 3/1000000`），峰值 `37078884167611/109375000000000 ≈ 0.33900694`（不含 `loss` 为 `0.33900394`，距 `178/525` 余量 `4.37e-5`）由 4 个核心绑定顶点控制：

| 排序 | 区域 | 精确顶点 $(\alpha,\beta,\gamma,\mu)$ | 关键参数 | `val`（不含 loss） | 距 `178/525` 余量 | 紧贴交叉项 |
|---|---|---|---|---|---|---|
| **#1** | `U/F/near` | $(22/175,\,1/7,\,1/7,\,103/525)$ | $u=3073/31250,\,\delta=21/1000,\,K=37/525$ | `0.33900394` (`rare=0.33735470`) | `4.37e-5` | `root r = 0.01295568` vs **`d=4, j=2` 光滑四次曲线 `0.01295562`** |
| **#2/#3** | `U/R` (`near`/`far`) | $(106/875,\,128/875,\,27/175,\,506/2625)$ | $u=112149/1000000,\,\delta=1/1000,\,K=188/2625$ | `0.33820798` (`rare=0.30557027`) | `8.40e-4` | `root r = 0.01432135` vs `d=6, j=4, deg≤1 a = 0.01432113` |
| **#4** | `U/R/far` | $(782/6825,\,344/2275,\,233/1365,\,1282/6825)$ | $u=8451/62500,\,\delta=1/1000,\,K=20/273$ | `0.33779486` | `1.25e-3` | `ord (d=4, j=3) = 0.01826371` vs `root r = 0.01826364` |

- **核心发现（Rank 1，`PROVED-CANDIDATE` 筛查）**：`C3-136 §1` 的二次双有理投影 $T = R_0^i G(S_0/R_0, y)/V_0^{r_*}$ 仅用于 `(5,2), (6,2), (6,3)`，**跳过了 `(4,2)`**。在顶点 `#1` 上精确 `Fraction` 检验目标 `0.0129556`：
  - `i=3, d'=3, τ=0` (`-0.0042328`)、`i=3, d'=4, τ=0` (`0.0104317`)、`i=4, d'=4, τ=0` (`-0.0158333`)、`i=4, d'=5, τ=0` (`-0.0019332`)、`i=2, d'=2, τ=2` (`0.0090476`) **全部直接击败 `0.0129556`**。
  - **唯一剩余子情况**：`(i, d') = (2, 3), τ = 2`（主项强制为 $p_2 x^2 y^2$，三系数二次式 $P_2 = p_2 x^2 + p_1 x + p_0$，单独投影值 `0.0267992`）。
  - **潜在收益**：只要把 `C3-136 §3` 的稀有块引理专门收紧到 `(i, d')=(2,3)` 这一 3 系数子情况，顶点 `#1` 即可跌向 `#2`（`0.338208`），在不碰 `d=6` 和 `d=4, j=3` 的前提下取得低于 `178/525` 的首个无条件有理推进（约 `0.0005–0.0008` 指数降幅）。
- **次优桥接（Rank 2，`PROVED-CANDIDATE` 尺度）**：在 `C3-236` 平衡射线 $A=B=C,\,Q=B^2,\,M=B^{4/3}$ 上，打破 `178/525` 只需 $M_{\rm act} \ll_\varepsilon X^\varepsilon Q J^2 B^\alpha$ 且 **$\alpha < 2/25 = 0.08$**（不需一步到 $\alpha=0$），因为 $X^{1/3 + \alpha/14} < X^{1/3 + 1/175}$。

---

### Track C · 第 14、15 号反驳式对抗审计
- **14-A（第 14 号 §4 例外对上界）**：互素性 $\gcd(q,s)=1,\,q\equiv -b^2\pmod s \implies \gcd(b,s)=1$ **PASS**；附 2 条 `WARNING`：
  1. $8\mid s$ 时模 $2^e$ 平方根最多 4 个（反例 $s=8, q=7$ 得 4 根 $> 2^{\omega(8)}=2$），上界应为 $2^{\omega(s)+1}$ 或 $\tau(s)$（原稿写“at most four square roots at each prime power”本身无错）。
  2. $d=(s,u)=s$ 时 $s\mid qu+g$ 退化为 $s\mid g$，对 $q\bmod s$ 无额外同余限制（原稿按模 $s/d$ 处理并单独注明 $d=s$）。
- **14-B（第 14 号 §5 $F(h,k)$ 容度 $c\mid u$ 且 $c\mid s^2$）**：在 $\gcd(q,s)=1$ 下无条件 **PASS**（包括 $p=2,3$ 及 $v_p(u)>2v_p(s)$）；若去掉 $\gcd(q,s)=1$ 则有反例（$p=2, s=q=2, u=1, g=2, z=2, D=2x^2+1 \implies c=2\nmid u$）。
- **14-C（第 14 号 §5 `(2,1)`-加权行列式与高度下界）**：行列式不等式 **PASS**，精确余量为 $v=1$ 时 `-7/750`、$v=51/50$ 时 `-1/250`（临界根 $v=207/200=1.035$）；`WARNING`：若某特化步骤出现 $uD_1 - s^2 D(0)^2$，需显式核对 $|uD_1|$ 不与 $s^2 D(0)^2$ 抵消。
- **15-A（第 15 号 §7 式 (7) 全 7 项与 $F 2^\ell \Lambda \lambda = o(1)$）**：**全部 PASS**。7 项关于 $\alpha=\log_T N$ 的斜率均 $\ge 0$；T1 与 T7 在 $\alpha=4+11\delta/6$ 紧贴 `0`，T2–T6 严格为负；在 $2^\ell=T^{1/10}$ 处 $F 2^\ell \Lambda \lambda$ 指数为 $-159/110 + (35/66)\delta \le -1901/1320 < 0$。

---

### Track A · 调和近锥解析线（`C3-177` / 第 15 号）
- **精确分数总账（`PROVED-CANDIDATE`）**：确认硬区间为 $\nu = \log_T N \in [7/2+\delta,\,4+11\delta/6]$（$\nu \le 7/2+\delta$ 时启发式计数已 $\le \mathcal N_{\rm target}$）；$G_3 = T^{1/2+5\delta/6}$ 与 $G_4 = T^{1/3+5\delta/9}$ 在绝对计数下已达精确紧界（**`BARRIER`**）。
- **第 7 扇区对公因子 $G_2$（`BARRIER` / `CONDITIONAL`）**：对对角项节省为 $G^0=1$（无增益），但对非对角项节省 $G^{-1}$；若两个互不相交对同时满足 $\min(\gcd(n,r),\gcd(s,t)) \ge T^{1/2+17\delta/12}$，可消除全部 $T^{1/4}$ Hölder 缺口。
- **正性与双线性障碍（`BARRIER`）**：对非负权重 $c_j=d_k=1$，Robert–Sargos 给出 $I_4(B_N)\asymp T^{14}$ 紧下界；$L^\infty$–$L^2$ 配 $A^2B$ 指数对仅得 $T^{16.61}\gg T^{14}$；标准 $(2,2)$ Cauchy–Schwarz 退回 $T^{14}$。唯有保留 $I_{\rm mix}$ 中 $(+,-,-,-)$ 符号模式（其对角项 $n=r$ 严格为空，$n-r\asymp \lambda N$）及 $c_j d_k$ 的相位相消才可能破墙。

---

### Track B · 几何曲线覆盖线（第 14 号 §6）
- **`C3-133` 加权行列式闭式最优化（`PROVED-CANDIDATE`）**：$f(t)=\frac{\alpha+\beta t}{it+j}-\frac{Ht}{(it+j)^2}$ 在 $|i\alpha-j\beta|<H$ 时有唯一全局最小值
  $$f(t^*) = \frac{\alpha\beta}{H} - \frac{(i\alpha+j\beta-H)^2}{4ijH}, \qquad t^* = \frac{j(H+i\alpha-j\beta)}{i(H-i\alpha+j\beta)}.$$
  在 $(\alpha,\beta,H)=(3,1,6)$ 下，$(1,1)$ 从 $f(1)=1/2$ 压至 $f(2)=1/3$，但 $(1,3)$ 仍停在 $1/2$（**`BARRIER`**，说明不能直接靠微调 $t$ 压低一般低次曲线占点）。
- **例外集推广（`PROVED-CANDIDATE`）**：对任意 $\eta>0$，$|\mathcal E_\eta|\ll_\varepsilon T^{6-\eta+\varepsilon}$；射线上 $v\le 51/50$ 仅需 $\eta>1/50$。
- **素理想必要条件（`PROVED-CANDIDATE`）**：所有多项式高度、占点数 $\gg_\varepsilon T^\varepsilon$ 的曲线 $G(a,k)=0$ 必落入素理想 $I(P_0) = \langle q+sa,\,q^2 k+s^2-q \rangle$；特别地，不存在 $|c_1|<s,\,|c_2|<q^2$ 的本原直线含超亚幂点数。
- **子盒覆盖预算（`BARRIER`）**：以 $\le K^{2/3-\theta}$ 个子盒覆盖需 $\ell_a+\ell_k \ge 10/3 + 7\delta/9$（$\delta=0$ 时为 $10/3$）。

---

### Track D · 导子剩余和（第 13 号）与 `C3-236` 原始中心协方差
- **Route D1（`PROVED-CANDIDATE` + `BARRIER`）**：验证 $v\mid a,\,a\mid qD-(t/u)y$ 在 $\gcd(q,v)=1$ 下将 $D$ 锁入模 $v$ 唯一剩余类（Python 检验 `3360/3360`），但检出退化带 $v\mid(t/u)y \implies D\equiv 0\pmod v$（合成样本占 `26.3%`，必须单独剥离）。在素数 $t=f$ 最小测试情形推导 $z\equiv q/k \pmod t$，数值探针（$t=101, 211$）显示 $z$ 呈纯平方根相消（均值 `0.988`, `1.095`）。
- **Route D2（`PROVED-CANDIDATE` + `BARRIER`）**：证明真实中心 $u=-\overline{b+c}\pmod{bc}$ 的精确 CRT 拆分 $u\equiv -\bar c\pmod b,\,u\equiv -\bar b\pmod c$。Python 实测（$c=29,37,43,47,59,67$）揭示关键障碍：即使 $b$ 跑遍模 $c$ 完整剩余系，$b$-依赖权重 $W_b(k)$ 仍将完整和相消退化至 Rayleigh 基准（$\sim 0.886\,L^2$）；若逐 $k=n_1+n_2\not\equiv 0\pmod c$ 取绝对值再加总，即便每个 $k$ 都有完美 $\sqrt{b}$ 相消，总和仍比 $\sum_b V_{\rm unif}$ 多出 $\sqrt{c}$ 因子（$c=43$ 时 `2.18x`，$c=67$ 时 `2.70x`）。闭合 Route D2 必须利用 **$(k,b)$ 联合相消**。

---

## 3. 已剪死的 5 条死路（`DEAD END`）

1. **单纯提高 `C3-136 §3` 的 $\delta > 21/1000$**：顶点 `#1` 稀有块斜率 $+566/289 \approx +1.9585 > 0$，$\delta=0.025$ 时 `rare = 0.34489 > 178/525`。
2. **仅对 `C3-136 §3` 例外块做二进 $\delta$-剥皮**：最外层壳主导，`#1` 最优值停在 `0.3390045`（零全局收益）。
3. **微调 `C3-135` 阶乘图参数 $\theta$**：$\theta=0.82$ 已处平底，$\theta=0.85$ 仅省 `3.2e-6`，$\theta=0.90$ 超界。
4. **在放宽 `m`-only 模型中追统一亚幂 3-因子共度界**：已被 `C3-240` 反例（$g=29^n,\,a_i=r_i g$）证伪。
5. **在 `C3-236` 中先逐 $k$ 取绝对值再估 $b$-相消**：实测与尺度均损失 $\sqrt{c}$ 因子。

---

## 4. 下一步接手清单（按优先级）

1. **首推（直接冲击 `< 178/525`）**：攻克 **Rank 1**——在 `C3-136` 框架下，把 `(d, j) = (4, 2)` 光滑四次曲线拆为二次投影直接过关的 5 个子情况 + 唯一剩余子情况 `(i, d') = (2, 3), τ = 2`（三系数 $P_2 = p_2 x^2 + p_1 x + p_0$），推导该 3 系数子情况的收紧稀有块引理，并在本地复制 `C3NoLattice175Certificate.py` 重跑 68 顶点 LP 证书检验是否跌破 `178/525`。
2. **次推（跨轨桥接）**：若转向平衡射线，优先攻 **Rank 2**（`C3-236` 联合 $(k,b)$ 相消，目标放宽到 $\alpha < 2/25$）或 **Rank 3**（在 `I(P_0)` 与配对和中保留 `k`-整性，耦合共享 $s=b+c$ 的双实际对）。
3. **开工必检**：续接远端前先确认 `Run-Tao/Math-Run` 的 `main`、PR `#7`、`#9`、`#10` 最新 SHA；本地所有新结论按规则配独立 Python 精确分数脚本与 Lean 4.19.0 有限证书，且通过反驳式审稿后再考虑同步远端。

---

## 5. 本地基线验证命令

在 `D:\Run_Tao\Goldbach\carmichael\research\codex` 执行（本轮已实跑全通过，`exit 0`）：

```powershell
$pyExe = 'D:\anaconda3\python.exe'
$leanExe = 'D:\Run_Tao\Goldbach\tmp\lean-4.19.0-windows\bin\lean.exe'
foreach ($test in @('check_curve_occupancy.py', 'check_harmonic_windows.py')) {
    & $pyExe -I -B $test
    if ($LASTEXITCODE -ne 0) { throw $test }
}
foreach ($test in @('C3CurveOccupancy.lean', 'C3HarmonicWindows.lean')) {
    & $leanExe $test
    if ($LASTEXITCODE -ne 0) { throw $test }
}
```
