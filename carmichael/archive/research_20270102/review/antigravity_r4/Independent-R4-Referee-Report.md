# Carmichael $C_3(X)$ 第四轮论文独立审查报告

- **审查日期**：2026-12-31
- **审查对象**：
  1. `carmichael/research/antigravity_r4/Antigravity-R4-TrackA-Bilinear.md`（Theorems A1–A5，下称 **A 稿**）
  2. `carmichael/research/antigravity_r4/Antigravity-R4-TrackB-OrderGram.md`（Theorems 1–3、Corollaries 1A–1C、Barriers 1–3，下称 **B 稿**）
  3. 配套：`verify_track_a_r4.py`、`verify_track_b_r4.py`、`AntigravityR4_Certs.lean`、`review/antigravity_r4/test_track_*_adversarial.py`
- **基线**：`Run-Tao/Math-Run` `089d90749c` + PR #8 `41306cb`（Round 3）
- **立场**：按 `COLLABORATION.md` §4 的 `PROVED / FINITE-CHECK / BARRIER` 口径做独立复核；本报告只认已复核的证据，不把脚本通过或 Lean 通过等同于解析证明成立。

---

## 0. 总体结论

1. **全局无条件指数仍为 $12/35$，两稿均未声称突破，口径正确。** 两稿的所有新结论都是 $T^{35}$ 临界盒及其开邻域上的受限扇区估计、配对吸收改进或精确障碍。
2. **主结果（A1–A4、B 稿 Theorem 1–3 与 Cor 1A–1C 的证明骨架）在复核范围内成立。** 两条验证脚本 `exit 0`；Lean 4.19.0 证书 24/24 通过（46 s，零警告，标准公理，无 `sorryAx`）。
3. **但发现 2 处必须修改正文的实质缺陷（均在证明的边界情形，修正后指数变弱，定理仍成立）和 1 处次要的取整/记号错误**：
   - **BUG-1（A 稿 Theorem A5）**：声明 $T^{8-\eta/2}$（全局 $T^{12-\eta/2}$），但自己用的 $T^{\eta/8}$ 删除项已花费 $T^{8-\eta/8}$，大于声明界；证明实际只支持 $T^{8-\eta/8}$。按同一删除方案最优配平为删 $T^{\eta/5}$，正确结论是 **$T^{8-\eta/5}$（全局 $T^{12-\eta/5}$）**。
   - **BUG-2（B 稿 Theorem 1 Step 4 / Prop 1.1(3) 推论 / Cor 1A–1B）**：对 $d\mid G$ 取 $d_0=d/\gcd(d,3)$ 后断言 $(a,d_0)=1$ **不成立**；`c3_1e14.csv` 中有 21 条真实 Carmichael-3 元组反例满足 $3\parallel a,\ 9\mid G$（如 $(a,b,c,m,k)=(3,11,20,2,1),\ G=9$）。修复：此情形保留 $d$ 并改对 $a_0=a/3$ 使用 Theorem 1（$(a_0,d)=1$，模 $a_0^2$ 解耦与 Hensel 仍成立）。
   - **MINOR-1（A 稿 Theorem A1(3)）**：主弧筛法度数写作 $L\asymp A^{7/4+\gamma+\rho}$，但 Fejér 主化要求 $L\le a^2t/H\asymp A^{7/4-\gamma-\rho}$；同段下一式 $A^{-7/4+\gamma+\rho}$ 也只在 $L\asymp A^{7/4-\gamma-\rho}$ 时自洽。属符号笔误，全部阈值不受影响。
4. **注意**：对抗审稿脚本 `test_track_a_r4_adversarial.py` 对 A5 提出的 “$\eta/4$ 修复” **本身也是错的**：它用 $s_{\rm pow}\le T^{2\delta}$，而 Round 2 §1 Step 0 实际只给 $s_{\rm pow}\le q_s^3\le T^{3\delta}$，故 $s_{\rm bad}\le T^{4\delta}$；取 $\delta=\eta/4$ 会得到 $d'\ge T^0$，主项退回 $T^8$、全无节省。请勿按该脚本的 $\eta/4$ 改稿。

---

## 1. 复跑回执（本次实际执行）

环境：`python -I -B`，Windows。

| 脚本/证书 | 结果 | 备注 |
|---|---|---|
| `research/antigravity_r4/verify_track_a_r4.py` | `exit=0` | A1–A5 的零浮点 Fraction / SymPy / Bareiss 断言全部通过 |
| `research/antigravity_r4/verify_track_b_r4.py` | `exit=0` | 13,632 组模 $a^2$ 解耦、4,038 组 fiber-lift、3,382 条小元组、1,180/1,180 条 $10^{14}$ 元组通过 |
| `review/antigravity_r4/test_track_a_r4_adversarial.py` | `exit=0` | 105 个具体断言通过；打印 `[BUG CONFIRMED]` A5 指数失配，并给出（有误的）$\eta/4$ 修复 |
| `review/antigravity_r4/test_track_b_r4_adversarial.py` | `exit=0` | 打印 `[BUG CONFIRMED]` 21 条 $G$ 反例；$a_0=a/3$ 的符号/穷举修复验证通过 |
| `research/antigravity_r4/AntigravityR4_Certs.lean` | `EXIT=0`，46 s，0 warning / 0 error | 24/24 定理仅用 `propext, Quot.sound, Classical.choice, none`；无 `sorryAx/ofReduceBool/trustCompiler` |

**Lean 覆盖范围提示**：证书只形式化有限代数恒等式与指数余量。`thmA5_s_roughness_margins` 的假设包含 `etaN ≤ 2*alphaN`（即已假设 $d'\ge T^{\eta/2}$），**不覆盖** A5 的删除步骤，因此不会拦住 BUG-1；`gcd_a_G_dvd_3` 虽然真实且已形式化，但 **不覆盖** Step 4 从 $(a,d)=1$ 到 $d_0$ 的推导，因此不会拦住 BUG-2。

---

## 2. 缺陷详述

### BUG-1（实质，A 稿 Theorem A5）：删除代价与声明界矛盾

**原文**（A 稿 §6，Theorem A5 及证明首段）：
- 定理声明：$N_{\rm fact\text{-}s}(a;\eta)\ll_{\eta,\varepsilon}A^{2-\eta/8+\varepsilon}=T^{8-\eta/2+\varepsilon}$，全局 $T^{12-\eta/2+\varepsilon}$。
- 证明首段自述：删除 $(a,s)>T^{\eta/8}$ 或 $s$ 的平方部分根 $>T^{\eta/8}$，代价为 $O_\varepsilon(T^{8-\eta/8+\varepsilon})$ per $a$（全局 $T^{12-\eta/8+\varepsilon}$）；并称此时 $s_{\rm bad}\le T^{\eta/2}$。

**问题**：$T^{8-\eta/8}\gg T^{8-\eta/2}$（$\eta>0$）。删除项本身就超过定理声明的最终界，证明链条断裂。其后的主项 $T^{8-\alpha}$（$\alpha\ge\eta/2$ 给 $T^{8-\eta/2}$）与误差项 $T^{7+\alpha}$（$\alpha\le1-\eta$ 给 $T^{8-\eta}$）都小于删除项，所以证明实际只得到

$$
N_{\rm fact\text{-}s}(a;\eta)\ \ll_\varepsilon\ T^{8-\eta/8+\varepsilon}\quad(\text{全局 }T^{12-\eta/8+\varepsilon}).
$$

**正确的配平**：设删除阈值为 $T^\delta$（同时删 $(a,s)>T^\delta$ 与平方部分根 $q_s>T^\delta$）。按 Round 2 §1 Step 0：
- $g=(a,s)\le T^\delta$，$s_{\rm pow}\le q_s^3\le T^{3\delta}$（$e=3$ 时 $p^3=q_s^3$ 是紧的，不能用平方）；
- $s_{\rm bad}\mid g\,s_{\rm pow}\Rightarrow s_{\rm bad}\le T^{4\delta}$；
- $d'=d/\gcd(d,a^\infty)\ge d/s_{\rm bad}\ge T^{\eta-4\delta}$；
- 删除代价 $T^{8-\delta}$；对 $d'\asymp T^\alpha,\ \alpha\in[\eta-4\delta,\,1-\eta]$ 用 Theorem 1 的预算（或 A5 证明中的 $T^{8-\alpha}+T^{7+\alpha}$）：
  $\max_\alpha T^{8-\alpha}=T^{8-\eta+4\delta}$，$\max_\alpha T^{7+\alpha}=T^{8-\eta}$。

总代价 saving 为 $\min(\delta,\ \eta-4\delta)$，在

$$
\delta=\frac{\eta}{5}
$$

处最优，得**正确结论**

$$
N_{\rm fact\text{-}s}(a;\eta)\ll_\varepsilon T^{8-\eta/5+\varepsilon}
\quad(\text{per }a),\qquad
N_{\rm fact\text{-}s}(\eta)\ll_\varepsilon T^{12-\eta/5+\varepsilon}
\quad(\text{global}).
$$

**为什么不能写成 $\eta/4$**：`test_track_a_r4_adversarial.py` 的行 `s_bad_max = eta/4 + 2*(eta/4) = 3*eta/4` 误用了 $s_{\rm pow}\le T^{2\delta}$。取 $\delta=\eta/4$ 时实际 $s_{\rm bad}\le T^\eta$，只能得到 $d'\ge T^0$，主项 $T^{8-0}=T^8$，定理退化为无节省。审稿意见请按 $\delta=\eta/5$ 修正。

**连带修正**：
- 摘要表、Theorem A5 陈述、Theorem A5 证明、`verify_track_a_r4.py` §5.2 的 16-corner 证书（现只核了 `main_e` 与 `err_e`，未把删除项 $2e_a-\delta$ 纳入 `max`）都要同步改；
- 开邻域证明里的 $\alpha$ 下界应由 $\eta/2$ 改成 $\eta/5$，证书区间 $[1/10,9/10]$ 需对应缩小/重跑并写明 $\eta$ 的量级限制；
- “$s$ 是 $T^{1-2\eta}$-光滑则必被剪枝”等定性推论仍成立（只依赖贪心除子引理，不依赖具体指数）。

---

### BUG-2（实质，B 稿 Theorem 1 Step 4 / Cor 1A–1B）：$G$ 情形的 3-adic 互素性断言错误

**原文**（B 稿 §1.2 Lemma 1.1(3)、Step 4、Cor 1A/1B）：Lemma 1.1(3) 给出 $\gcd(a,G)\mid 3$；Step 4 据此写 “For $d\mid G$: replace $d$ by $d_0:=d/\gcd(d,3)$; by Lemma 1.1(3), $\gcd(a,d_0)=1$”。

**反例**：当 $3\parallel a$ 且 $9\mid d\mid G$ 时，$d_0=d/3$ 仍被 $3$ 整除，故 $\gcd(a,d_0)=3\ne1$，不满足 Theorem 1 的前提 $(a,d)=1$，后续模 $a^2$ 解耦/Hensel/DFT 估计不能直接套用。

在 `carmichael/empirical/c3_1e14.csv` 中独立筛出 **21 条**真实 Carmichael-3 元组满足该情形（并逐条验证 $kabc=m(ab+bc+ca)+a+b+c$），例如：

| $a$ | $b$ | $c$ | $m$ | $k$ | $h=ak-m$ | $G$ | 旧 $d_0=G/3$ | $\gcd(a,d_0)$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 11 | 20 | 2 | 1 | 1 | 9 | 3 | **3** |
| 12 | 25 | 691 | 16 | 2 | 8 | 9 | 3 | **3** |
| 3 | 65 | 992 | 20 | 7 | 1 | 9 | 3 | **3** |
| 3 | 316 | 361 | 112 | 38 | 2 | 45 | 15 | **3** |

（其中第一条对应 $7\cdot23\cdot41=6601$；数据中另 27 条为 $9\mid a,\ 3\parallel G$，旧写法在该批上碰巧合法。）

**修复**：该失败情形恰好只发生在 $3\parallel a$（因 $\gcd(a,G)\mid3$ 且 $9\mid G$）且 $9\mid d$。此时保留 $d$（不除 3），令

$$
a_0:=\frac{a}{3},\qquad \gcd(a_0,d)=1,
$$

对 $(a_0,d)$ 使用 Theorem 1。验证：对 $a=3a_0$，换元后原文的模 $a^2$ 解耦恒等式与 Hensel 位移只需模 $a_0^2$（更弱的同余由实际 $h\equiv f\bmod a^2$ 自动满足），$a_0\asymp a\asymp T^4$，所有指数预算不变；21 条反例已逐条通过 $h\bmod a_0^2$ 与 $h\equiv 2b^{-1}\pmod d$ 检验（脚本 `test_track_b_r4_adversarial.py` §1）。影响范围：Theorem 1 Step 4 的 $d\mid G$ 分支，以及依赖它的 **Corollary 1A、1B**；Corollary 1C（$s_\perp$，与 $a$ 互素）与 Theorem 2/3 不受影响。

---

### MINOR-1（记号/取整，A 稿 Theorem A1(3)）：Fejér 度数 $L$ 的符号写反

A 稿 Theorem A1(3) 写 “nonnegative Vaaler/Fejér majorant of degree $L\asymp A^{7/4+\gamma+\rho}$”。但主化区间长度 $H$、模数 $a^2t$ 要求 $L+1\le a^2t/H$；而 $t=s_\perp\gg A^{5/4-\gamma-\rho}$（§1 的保留条件），故一致可取的最大度数只有

$$
L\le \frac{a^2t}{H}\ll A^{2+\frac54-\gamma-\rho-\frac32}=A^{\frac74-\gamma-\rho}.
$$

原文下一式 $N_{\rm actual}(a)\ll A^{3/4+\gamma+\rho}+A^{-7/4+\gamma+\rho}\sum_{1\le|\ell|\le L}|\cdot|$ 里的 $A^{-7/4+\gamma+\rho}=L^{-1}$ 也正是按 $L\asymp A^{7/4-\gamma-\rho}$ 写的，可见是笔误而非实质漏洞。改成 $L\asymp A^{7/4-\gamma-\rho}$ 后，所有 $|\ell|\le L$ 的求和上界只减不增，Theorem A1(3) 的全部结论与阈值不变。

---

## 3. 逐定理复核要点

### A 稿（Track A）
- **Theorem A1**：我重推了 Fourier 恒等式 $S(s;u)=\sum_{m\equiv u(a^2)}c_{a,t}(u;m)T(s;m)$ 的相位匹配（需用 $F=h_t+tz_s\equiv(s+a)\overline Q\pmod{a^2t}$ 与 CRT）；$|c|\lesssim \min(1,|u|/a^2)/\max(1,|\ell|)$，$\sum_m|c|\ll\log t$ 正确。由 Prop 2.1 的 $|T|^2$ 界得 $\kappa_2(\theta)=19/8-\theta/2$（$\theta\le1/4$）、$9/4$（$\theta\ge1/4$）；再对 $\ell$ 用 $\sum|c|\ll\log t$、对 $u$ 用 $\sum_{e\mid M}\sqrt e(\cdot)\ll\tau(M)(U/d+\sqrt M)$，得到 (2)(3) 的所有指数与阈值，逐项核对一致（含 $U=A^{5/4}$ 给 $A^{23/8}$、高频截面 $\theta=1/2$ 给 $A^{17/8}$、$a\mid\ell$ 给 $A^{11/8}$ 等）。A1(4) 的 $d_s$-平移 van der Corput 预算：$C^2/L_0=A^{5/4+\alpha}$ 与 $C\sqrt{a(t/d_s)}=A^{19/8-\alpha/2}$ 取小值在 $\alpha\in(1/4,1)$ 上确实有 $E^{\rm TRUE}_{2,\rm cross}(a\mid u,u\ne0)\ll A^{7/2}<A^{15/4}$；核算无误。**唯一需改的是 (3) 的 $L$ 度数符号（MINOR-1）。**
- **Theorem A2（Barriers B1–B6）**：属“方法学障碍”，我把关键指数（$25/8>3,\ 9/4>2,\ 7/2>3,\ 19/8>2,\ T^{12}$ 等）用 Fraction 重算，与脚本一致。B4 中 6 种 CS 分拆的“紧”断言属于对特定运算顺序的精确核算，不能排除未列出的新方法；正文已按 `BARRIER` 标注，口径可接受。
- **Theorem A3**：有限 $D$ 的两段 all-$\beta$ 证书（$[49/100,51/100]$ 用 $(a,D)=(9/10,1000)$、$[39/100,11/25]$ 用 $(13/10,600)$）我复跑 Fraction 并对 101 点密扫，最小余量分别为 $4297710913/3778975200000\approx1.137\times10^{-3}$ 与 $1720482457/404856888750\approx4.25\times10^{-3}$，均为正；与 Round 3 阈值区间端点衔接 $[51/100,1]$、$[11/25,1]$ 无缺口。Bareiss 整除测试（含 $r=12,M''=35$ 平方因子情形）通过。**残余风险**：$d=4$ 分歧中 4(a) 的高度下界（“universal scale cancellation”得到 $\|\widetilde F_i\|_\infty\gtrsim U_0'(V_0')^3$）与 4(b) 的 $c_{40}=cv_{12}^4,\ c_{04}=cv_{11}^4$ 只在测试里核了代数恒等式与指数；4(a) 的高度逻辑链依赖 Round 3 Lemma 2.1 的精确陈述，建议人工按行对照 R3 Lemma 2.1 再确认一次（不影响本次已确认的两处 bug 结论）。
- **Theorem A4**：Hensel 分解（零 $mr$ 交叉项）符号验证通过；$|S|^2$ 的几何级数求和给出三个 min 因子，$y_3'=\ell'(c_1^{-2}-c_2^{-2})$ 的来源正确（$k_v$ 同变量求和而非两独立和）；Bombieri–Weil 在 $p\mid\Delta$ 与 $p\nmid\Delta$ 的分裂、$(h_1,h_2)$ 的 gcd 平均、$T^3/(K_1K_2K_3)$ 权重与四类项化简到 $2T^{10}+T^{12}/d+T^{11}/\sqrt d$ 均核对通过；单固定模数 $T^{15-\min(2\delta,1/2)}$ 核算正确。
- **Theorem A5**：除 BUG-1 外，模 $a^2$ 解耦恒等式、Fejér 度数 $L=a^2d'/H\asymp T^{2+\alpha}$、$a\nmid\ell$、$H_*=a^2d'/T^5\asymp T^{3+\alpha}\le a$、$|W|\ll T^{7+\varepsilon}\sqrt{(\ell,a)}$ 的 DFT 算子范数推导、$\alpha\in[\eta/2,1-\eta]$ 的预算均与脚本一致。修复 BUG-1 后其余步骤不用改。

### B 稿（Track B）
- **Theorem 1**：主项 $T^8/d^2$；2D Poisson 后 CRT 分解 $\mathcal A\mathcal B_d$、Hensel 坍缩把 $h_b,h_c$ 锁定到 $-\ell b_a^{-2},-\ell c_a^{-2}\pmod a$、$\|\alpha\|_2^2,\|\beta\|_2^2\ll\tau(a)H_*$（$g_\ell$ 严格抵消，$p=2$ 最多 4 根）× $\sqrt{ag_\ell}$ 得 $|W|\ll T^7\sqrt{(\ell,a)}$，再平均得 $T^7$——我逐式重算，量级与 $T^{10}/(a^2d^2)\cdot d\cdot \sqrt{ag_\ell}\cdot(a^2d/T^5)$ 完全吻合。$d\ll T$ 保证 $a\nmid\ell$、$H_*/a\ll1$。**唯一实质问题为 BUG-2 的 $G$ 分支**；其余三个分支（$P_U,P_V,s_\perp$）的 $(a,d)=1$ 证明与 $q^e$ 分配都成立。
- **Cor 1A/1B**：鸽笼逻辑重推通过：$R_PgG\le C_{\rm fam}(g,G)r$、$W$ 两两互素、$M_{\rm big}=0/1/\ge2$ 三种情形分别与 $T^{1+\eta-2\tau}$ 和 $T^{63/50}$ 矛盾（$\frac58<\frac{49}{50}$；$2-2\delta_0\ge 79/40>63/50$），因此 R3 的 $63/50$ 确实必要；Cor 1B 的余因子 $u<T^\eta$ 也可直接由 $u\le T^{3\delta_0}$ 得到。**需在 BUG-2 修复后重述**（对 $W_G$ 用 $a_0$ 版本），指数不变。
- **Cor 1C**：由 Theorem 1 取 $\kappa=-1,\psi(b)=-ab^{-2}$ 并对 $d\mid s_\perp$ 求和（每个元组至多被 $\tau$ 次过计），与 Theorem 1 无删除步骤一致；**注意 Cor 1C 比 A 稿 A5 强**（$T^{12-\eta}$ vs A5 修正后的 $T^{12-\eta/5}$）：A5 处理的是 $s=b+c$ 的含 $a$ 公因子除子，可拆成“$s_\perp$ 部分用 Cor 1C + $s_{\rm bad}$ 删除”复现，建议 A 稿修复时引用 Cor 1C 简化并说明与 Cor 1C 的关系。
- **Theorem 2**：我重推 $a=g_0a_1$ 化简、$b\equiv-\gamma'c\pmod{a_1}$、Fejér+Hensel 几何级数给出 (2.4)；纤维大小 $4\tau(a^*)^2d\gcd(d,g_0)$、提升和 $\ll q_0\log(2a^*)\min(T,a_1'/(2|u_0|))$ 及恒等式 $d\gcd(d,g_0)q_0^2=g_0a/a_1'$（4,038 组穷举通过）都正确；Skinny-Rectangle 引理的线覆盖计数与 dyadic 求和（$a_1'(\log)^2$ 与 $a_1'T(\log)^2/V_0$）核对通过；四种 Case（含 $a_1'=1$ 入 Case 0）的预算：
  $\ell=0$ 与 Case 1 给 $T^{8+2\beta}=T^{12-2\eta}$，Case 0 给 $T^{7+2\beta}=T^{11-2\eta}$，Case 2A 给 $T^{9+\beta}=T^{11-\eta}$（$\eta\le1$ 时 $\le T^{12-2\eta}$），Case 2B 给 $T^{6+2\beta}=T^{10-2\eta}$，均 $\le T^{12-2\eta}$；随后的 $q_{\min}$ 由 (2.1) 推出 $T^{12-\eta}$。未发现其他缺口。**依赖**：$H_*$ 处两个 Gaussian 截断在 $H_*/a\ll1$ 下的尾部估计与 $T^\beta$ 下 $y_1',z_1'$ 上界的边界常数未单独 script 化，属于标准估计。
- **Theorem 3 与 Barriers 1–3**：$\det M=D$、$W^2-mW+DI=0$、$\mathbf u$ 循环配对恒等式符号通过（脚本 + sympy 核验）；Well-Rounded 由 Thm2 + Minkowski 第二定理推出 $T^{2-\eta}<\lambda_1\le\lambda_2\ll T^{2+\eta}$ 与 $T^{7-2\eta}\ll q_{\min}\le q_2\ll T^{7+2\eta}$ 正确；bi-degree $(2,1)$ prism 的精确最小值 $r_{\rm prism}(\theta)=3(6\theta^2+\theta+1)/(4\theta+1)^{3/2}$ 极值 $\theta_*=(\sqrt{85}-5)/12$、最小值 $>\frac{21}{25}=1.68$，故 $2r_{\rm prism}>3.36$ 正确；Barrier 1 的 $k$-free 主项 $T^{12}$ 也是对的。

---

## 4. 建议修改清单（按优先级）

1. **A 稿 A5（必须）**：Theorem A5 及摘要表改为 $T^{8-\eta/5+\varepsilon}$（per $a$）、$T^{12-\eta/5+\varepsilon}$（global）；证明首段删除阈值改为 $T^{\eta/5}$，并写明 $s_{\rm bad}\le T^{4\delta}$ 的来源（$s_{\rm pow}\le q_s^3$，$e=3$ 紧）；同步改 §7 回执、`verify_track_a_r4.py` §5.2 的证书（把删除项 $2e_a-\delta$ 写进 `max`，$\alpha$ 下界用 $\eta/5$）；再改 `test_track_a_r4_adversarial.py` §4 中错误的 $\eta/4$（现用 $s_{\rm pow}\le T^{2\delta}$）为 $\eta/5$。
2. **B 稿 Step 4 + Cor 1A/1B（必须）**：$d\mid G$ 分支改为“若 $3\parallel a$ 且 $9\mid d$，保留 $d$ 并取 $a_0=a/3$ 应用 Theorem 1；否则 $d_0=d/\gcd(d,3)$”；在 Lemma 1.1(3) 后补一句反例风险说明；在验证脚本里把 21 条反例固化为回归测试（现已在对抗脚本中，可移入 `verify_track_b_r4.py`）。
3. **A 稿 A1(3)（必须但零影响）**：$L\asymp A^{7/4+\gamma+\rho}\to A^{7/4-\gamma-\rho}$；补写 $L\le a^2t/H$ 的取整说明；`probe`/Lean 不需改（Lean 的 `thmA1` 只核指数，不含 $L$ 的取值）。
4. **文字与表**：A 稿 Theorem A5 的 16-corner 邻域陈述与 $[1/10,9/10]$ 证书需与新 $\eta/5$ 的 $\alpha$ 下界相容；A 稿 A1(3) 的 $L$ 记号；A 稿 A5 与 B 稿 Cor 1C 的关系注明（避免“同一 $s_\perp$ 结论两个不同指数”的误读）。
5. **建议**：`review/antigravity_r4/` 的两份 adversarial 脚本已有实质价值，但其中 A5 修复公式与一处 $s_{\rm pow}$ 上界需修正后再作为回归基线；Lean 证书如要覆盖 A5/BUG-2，需新增包含删除步骤的定理（目前 24 条均不涉及）。

---

## 5. 残余不确定性声明

- 本报告已实际复跑全部公开脚本与 Lean 证书，但解析证明中涉及 Round 2/3 底层引理（Prop 2.1、R3 Lemma 2.1、R3 Thm A1/A2/A3）的部分沿用既有 `PROVED` 状态，未重证其本身；若这些前置有改动，A/B 稿需同步重算。
- Theorem A2 的 `BARRIER` 与 B 稿 Barriers 1–3 是“特定方法不可逾越”的陈述，不能作为数学不可能定理读；本报告只核了其算术与代数部分。
- 本报告不构成对外部预印本或 Lean 证书外部重放的独立确认，也不改变“全局 $12/35$ 仍待外部同行评审”的现状。
