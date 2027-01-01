# 路线 B 独立审计、Wu/Li 组合引理精确修复与奇偶提升筛 `A^-` 定量边界

**日期/代理：** 2026-12-29 · Antigravity（独立数学研究代理，分支 `antigravity/round06-routeB-audit-and-parity`）

**阅读过的源文件及提交：**
- 仓库基线提交：`fef3acdd51f89739b61be928234c2458e435d097`（`main`）
- `AGENTS.md`、`NEXT.md`、`README.md`
- `research/2026-12-29/05-quotient-and-parity/overview.zh.md`
- `research/2026-12-29/05-quotient-and-parity/B-chen-parity/Chen-parity-geometry-zh.md`、`check.js`、`checked.json`、`ChenParity.lean`
- `research/2026-12-29/05-quotient-and-parity/A-bounded-quotient/Bounded-quotient-separation-zh.md`、`quotient_check.py`、`CouplingQuotientFinite.lean`、`lean_receipt.txt`
- `reviews/2026-12-29/05/README.md`、`A-recheck.json`、`B-recheck.json`
- 历史背景：`research/2026-12-29/02-signed-cross-and-bad-spectrum/`、`03-abstract-geometry/`、`04-sparse-Fourier-and-mask/`
- 原始文献核验：Runbo Li (2026) `arXiv:2405.05727v4`；J. Wu (2008) `arXiv:0709.3764`；Huang–Li (2020/2022) `arXiv:2005.03811v2`；Maynard (2020) `arXiv:2006.07088`；Lichtman (2023/2025) `arXiv:2309.08522`；Palomar Registry `11N35`。

**状态：** **本轮未证明强哥德巴赫猜想。** 各命题/引理状态严格标注如下：
- **命题 1.1（反驳原组合引理）** — `REFUTED`（针对 Wu 2008 Lemma 2.2、Li 2026 Lemma 3.1 印刷版及 Dot `05/B` §3 式 (3.1) 组合推导；附显式移位素数反例，零浮点误差检验）
- **定理 1.2（精确逐点代数恒等式与双组合修复 A/B）** — `PROVED`
- **命题 1.3（修复代价的定量计算与 `D_+` 不可直接挽回 `7.8912` 的检验）** — `PROVED`（数值积分双分辨率验证；对 Li §4 其余已发表估计的引用标注 `UNVERIFIED`）
- **命题 2.1（`L_W(N)` 的带符号 Buchstab 分解）** — `PROVED`（积分微分方程与 5 项恒等式）；其主项渐近 `+1.84708 H_N` — `CONDITIONAL`（基于 Hardy–Littlewood / 奇偶素数分布启发式，已与有限 `X = 10^4` 精确整数统计比对）
- **定理 2.2（`L_W(N)` 的精确 Selberg 偶奇偶障碍）** — `PROVED`（利用 Dot 05/B §3 无条件正密度定理）
- **引理 3.1（奇奇偶序列 `A^- = (1-\lambda)A` 上的单步点权不等式 `w_{U,V}^{\mathrm{odd}} \le \mathbf{1}_{\Omega=1}`）** — `PROVED`
- **定理 3.2（良好可分解 `BV_\lambda^{\mathrm{wf}}(\theta_\lambda)` 推出强哥德巴赫：无切换版与切换版相图）** — `CONDITIONAL`（显式依赖于假设 `BV_\lambda^{\mathrm{wf}}(\theta_\lambda)`；在 `A` 侧仅用无条件 Bombieri–Vinogradov 时完全自足）
- **观察 3.3（Richert 类自由权 `\rho(t)` 全局凸 LP 下界与 `\theta_\lambda = 1/2` 解析壁垒）** — `PROVED`（针对所定义有限分箱凸规划的数值下界，不声称穷尽非 Richert 筛法）
- **Lean 4 文件 `WuLiRepairAndOddParity.lean`** — `UNVERIFIED`（**未编译草案 draft**，云端 VM 未安装 Lean/lake 工具链）

---

## 1. 精确命题与证明

### 1.1 对 Wu (2008) Lemma 2.2、Li (2026) Lemma 3.1 与 Dot `05/B` 式 (3.1) 的反驳与精确修复

设 `N` 为充分大偶数，`\mathcal{A} = \{N - p : p < N,\ p\text{ 为素数}\}`，`\mathcal{P}(q) = \{p\text{ 奇素数} : (p, q) = 1\}`。沿用 Li (2026) Lemma 3.1 与 Dot `05/B` §3 的确切有理参数：
$$
\kappa_1 = \frac{100}{1149},\quad \kappa_2 = \frac{50}{309},\quad c_{25} = \frac{25}{128},\quad \sigma_2 = \frac{1}{2} - 3\kappa_1 = \frac{183}{766},\quad c_{57} = \frac{57}{224},\quad \sigma_1 = \frac{1}{3},\quad \ell_{15} = \frac{1}{2} - 2\kappa_1 = \frac{749}{2298}.
$$
对任意无平方因子整数 `2 \le n < N`（`(n, N) = 1`），记其升序素因子为 `p_1 < p_2 < \cdots < p_m`。对 `0 < \kappa < \sigma \le 1/3`，Wu (2008) Lemma 2.1 的逐点筛权为（当 `p_1 < N^\kappa` 时取 0）：
$$
w_{\kappa,\sigma}(n) = 2 - a - 2\mathbf{1}_{a=0} b - \mathbf{1}_{a=1} b + (a - 2)_+,
$$
其中 `a = \#\{i : N^\kappa \le p_i < N^\sigma\}`，当 `m \ge 2` 时 `b = \mathbf{1}_{p_1 p_2^2 < N}`（`m = 1` 时 `b = 0`）。令 `W(n) = w_{\kappa_1, \sigma_1}(n) + w_{\kappa_2, \sigma_2}(n)`。

另一方面，记 `R_{\mathrm{Li}}^{\mathrm{orig}}(n)` 为 Li (2026) Lemma 3.1 右端 15 个筛和 `3S_1 + S_2 - 2S_3 - S_4 - S_5 - S_6 - S_7 + S_8 + S_9 + S_{10} - 2S_{11} - S_{12} - S_{13} - S_{14} - S_{15}` 在单点 `\{n\}` 上的逐点取值，其中最后一项（与 Wu 2008 Lemma 2.2 的最后一项相同）为
$$
S_{15} = \sum_{\substack{N^{\kappa_1} \le p_1 < p_2 < p_3 < N^{\kappa_2} \le p_4 < N^{1/2 - 2\kappa_1} p_3^{-1} \\ (p_1 p_2 p_3 p_4, N) = 1}} S(\mathcal{A}_{p_1 p_2 p_3 p_4}; \mathcal{P}(N), p_2).
$$

#### 命题 1.1（`REFUTED`：原组合不等式不成立）
Dot `05/B` §3（第 63 行）声称：沿 Wu (2008) Lemma 2.2 的 (2.3)–(2.6) 及 `\Delta_2` 的非负部分舍弃，可直接推出 `\sum_{p < N} W(N - p)` 不小于 Li Lemma 3.1 的右端（减 `O(N^{1-\kappa_1})`）。**该组合断言在一般有限集 `\mathcal{A}` 及真实移位素数逐点意义下均不成立。**

**反驳理由：** 在 `S_9 + S_{10}` 中，`p_1` 的上界是 `N^{\sigma_2} = N^{1/2 - 3\kappa_1}`；而在 `-S_{15}` 中，`p_4` 的上界被写成了 `N^{1/2 - 2\kappa_1} p_3^{-1}`。由于 `p_3 > p_2 > p_1 \ge N^{\kappa_1}`，恒有严格不等式
$$
N^{1/2 - 2\kappa_1} p_3^{-1} < N^{1/2 - 3\kappa_1} = N^{\sigma_2}.
$$
因此印刷版 `-S_{15}` 漏掉了位于区间 `[N^{1/2 - 2\kappa_1} p_3^{-1}, N^{1/2 - 3\kappa_1})` 的**负项**四重筛和 `-\Delta S_{15}`，即在**下界不等式的错误方向**丢弃了负项，导致 `R_{\mathrm{Li}}^{\mathrm{orig}}(n)` 可在 `\Omega(n) \ge 4` 且 `W(n) = 0` 的整数上严格为正（甚至在真实 `n = N - p` 上高达 `+6`）。具体反例见 §2.1。∎

#### 定理 1.2（`PROVED`：精确逐点恒等式与双组合修复）
设 `2 \le n < N` 为无平方因子整数，`(n, N) = 1`，且 `P^-(n) \ge N^{\kappa_1}`。记
$$
c_1 = \#\{p \mid n : N^{\kappa_1} \le p < N^{\kappa_2}\},\quad
c_2 = \#\{p \mid n : N^{\kappa_2} \le p < N^{\sigma_2}\},\quad
c_3 = \#\{p \mid n : N^{\sigma_2} \le p < N^{1/3}\}.
$$
定义：
- `S_{15,\mathrm{full}}(n)` 为将 `S_{15}` 中 `p_4` 上界扩展至 `N^{\sigma_2}` 后的取值（记 `\Delta S_{15}(n) = S_{15,\mathrm{full}}(n) - S_{15}(n) \ge 0`）；
- `S_{13,\mathrm{full}}(n) = \mathbf{1}_{c_1=0,\ c_2=1,\ p_1 p_2^2 < N}` 为 Wu Lemma 2.1 中 `S_3(\kappa_2, \sigma_2)` 的取值（筛限 `p_2`），而 `S_{13}(n)` 为 Li Lemma 3.1 的取值（筛限 `(N/(p_1 p_2))^{1/2}`），记 `\Delta S_{13}(n) = S_{13,\mathrm{full}}(n) - S_{13}(n) \in \{0, 1\}`。

则对**每一个**上述 `n`，下述精确整数恒等式成立：
$$
W(n) - R_{\mathrm{Li}}^{\mathrm{orig}}(n) = D_+(n) - \Delta S_{15}(n),
\tag{1.1}
$$
其中
$$
D_+(n) = \begin{cases}
(c_2 + c_3 - 2)_+ + (c_2 - 2)_+ - \Delta S_{13}(n), & c_1 = 0, \\
(c_2 + c_3 - 1)_+, & c_1 = 1, \\
c_3, & c_1 \ge 2.
\end{cases}
$$
并且恒有 **`D_+(n) \ge 0`**（无任何例外，连 `S_{13}` 亦无需 `O(N^{1-\kappa_1})` 误差项！）。由此给出两种无例外逐点组合修复：
1. **修复 A（扩展 `S_{15}` 至 `S_{15,\mathrm{full}}`）：** 令 `R_{\mathrm{Li}}^{\mathrm{fixA}} = R_{\mathrm{Li}}^{\mathrm{orig}} - \Delta S_{15}`，则 `R_{\mathrm{Li}}^{\mathrm{fixA}}(n) \le W(n) \le 4\mathbf{1}_{\Omega(n)\le 2}` 逐点恒成立。
2. **修复 B（对称截断 `S_9 + S_{10}`）：** 保留印刷版 `S_{15}`，但将 `S_9 + S_{10}` 中 `(p_2, p_1)` 限制为 `p_1 p_2 < N^{1/2 - 2\kappa_1}`，得 `R_{\mathrm{Li}}^{\mathrm{fixB}}`；则 `R_{\mathrm{Li}}^{\mathrm{fixB}}(n) \le W(n) \le 4\mathbf{1}_{\Omega(n)\le 2}` 逐点恒成立。

**证明：**
记 `a_1 = c_1 + c_2 + c_3`。因为 `P^-(n) \ge N^{\kappa_1}` 且无平方因子，故 `S_1(n) = 1`，`S_2(n) = \mathbf{1}_{c_1=0}`。注意到单素数区间 `[\kappa_1, 25/128)`、`[25/128, 1/4)`、`[1/4, 57/224)`、`[57/224, 1/3)` 构成 `[\kappa_1, 1/3)` 的两两不交划分，故
$$
2S_3 + S_4 + S_5 + S_6 + S_7 = (S_3 + S_4 + S_5 + S_6) + (S_3 + S_7) = a_1 + (c_1 + c_2).
$$
同理，`S_8(n) = \binom{c_1}{2}`，`S_9(n) + S_{10}(n) = c_1 c_2`。
在 `S_{14}` 中，筛除 `< p_3` 迫使 `p_4, p_3` 为 `n` 的最小两素因子，其余两素因子任取自剩下 `c_1 - 2` 个 `< N^{\kappa_2}` 的素因子，故 `S_{14}(n) = \binom{(c_1 - 2)_+}{2}`。
在 `S_{15,\mathrm{full}}` 中，筛除 `< p_2` 迫使 `p_1, p_2` 为最小两素因子，`p_3` 任取自其余 `(c_1 - 2)_+` 个 `< N^{\kappa_2}` 的素因子，`p_4` 任取自 `c_2` 个位于 `[N^{\kappa_2}, N^{\sigma_2})` 的素因子，故 `S_{15,\mathrm{full}}(n) = (c_1 - 2)_+ c_2`。
而 `S_{11}, S_{12}, S_{13,\mathrm{full}}` 恰分别对应 `w_2` 的 `\mathbf{1}_{a_2=0} b`、`w_1` 的 `\mathbf{1}_{a_1=1} b`、`w_2` 的 `\mathbf{1}_{a_2=1} b`（当 `c_1 \ge 1` 时 `w_2 = S_2 = S_{11} = S_{13,\mathrm{full}} = 0`）。

分三种情形核对 `W(n) - R_{\mathrm{Li}}^{\mathrm{fixA}}(n)`：
- **情形 1（`c_1 = 0`）：** `W = [2 - (c_2+c_3) - S_{12} + (c_2+c_3-2)_+] + [2 - c_2 - 2S_{11} - S_{13,\mathrm{full}} + (c_2-2)_+]`；而 `R_{\mathrm{Li}}^{\mathrm{fixA}} = 3 + 1 - (2c_2 + c_3) - 2S_{11} - S_{12} - (S_{13,\mathrm{full}} - \Delta S_{13})`。相减恰得 `(c_2 + c_3 - 2)_+ + (c_2 - 2)_+ - \Delta S_{13}`。
  关键检验 `\Delta S_{13}(n) = 1`：仅当 `c_1 = 0,\ c_2 = 1,\ p_1 \in [N^{\kappa_2}, N^{\sigma_2}),\ p_2 \in [N^{\sigma_2}, (N/p_1)^{1/2})` 且 `n / (p_1 p_2)` 存在素因子 `p_3 < (N/(p_1 p_2))^{1/2}` 时取 1。此时
  $$
  p_3 < \left(\frac{N}{p_1 p_2}\right)^{1/2} \le N^{(1 - \kappa_2 - \sigma_2)/2} = N^{\frac{1}{2}(1 - \frac{50}{309} - \frac{183}{766})} < N^{0.29965} < N^{1/3}
  $$
  且 `p_3 > p_2 \ge N^{\sigma_2}`，故 `p_2, p_3` **均**落入 `[N^{\sigma_2}, N^{1/3})`！从而强制 `c_3 \ge 2`，于是 `(c_2 + c_3 - 2)_+ = c_3 - 1 \ge 1 = \Delta S_{13}(n)`，即 `D_+(n) \ge 0` 逐点恒成立（无需任何大 `N` 误差项）。
- **情形 2（`c_1 = 1`）：** `W = 2 - (1 + c_2 + c_3) - S_{12} + (c_2 + c_3 - 1)_+`，而 `R_{\mathrm{Li}}^{\mathrm{fixA}} = 3 - (2 + 2c_2 + c_3) + c_2 - S_{12} = 1 - c_2 - c_3 - S_{12}`。相减得 `(c_2 + c_3 - 1)_+ \ge 0`。
- **情形 3（`c_1 \ge 2`）：** `W = 2 - (c_1 + c_2 + c_3) - S_{12} + (c_1 + c_2 + c_3 - 2) = -S_{12}`（事实上 `c_1 \ge 2 \Rightarrow a_1 \ge 2 \Rightarrow S_{12} = 0`）。而由恒等式 `\binom{c_1}{2} - \binom{c_1 - 2}{2} = 2c_1 - 3` 及 `c_1 c_2 - (c_1 - 2) c_2 = 2c_2`，有
  $$
  R_{\mathrm{Li}}^{\mathrm{fixA}} = 3 - (2c_1 + 2c_2 + c_3) + (2c_1 - 3) + 2c_2 - S_{12} = -c_3 - S_{12}.
  $$
  相减得 `W - R_{\mathrm{Li}}^{\mathrm{fixA}} = c_3 \ge 0`。

这就证明了 (1.1) 与修复 A。

至于**修复 B**：对每个固定的 `p_4 \in [N^{\kappa_2}, N^{\sigma_2})`，记 `Z(p_4) = \min(N^{\kappa_2}, N^{1/2 - 2\kappa_1} p_4^{-1})` 及 `c_1^*(p_4) = \#\{p \mid n : N^{\kappa_1} \le p < Z(p_4)\} \le c_1`。当 `c_1 \ge 2` 时，修复 B 将原 `(S_9 + S_{10}) - S_{15,\mathrm{full}} = \sum_{p_4 \in [N^{\kappa_2}, N^{\sigma_2})} [c_1 - (c_1 - 2)] = 2 c_2` 替换为
$$
\sum_{p_4 \in [N^{\kappa_2}, N^{\sigma_2})} \big[c_1^*(p_4) - (c_1^*(p_4) - 2)_+\big] = \sum_{p_4} \min(c_1^*(p_4), 2) \le 2 c_2.
$$
当 `c_1 \le 1` 时，`(S_9 + S_{10})_{\mathrm{cap}} \le S_9 + S_{10}` 且 `S_{15} = S_{15,\mathrm{full}} = 0`。因此对所有 `n` 恒有 `R_{\mathrm{Li}}^{\mathrm{fixB}}(n) \le R_{\mathrm{Li}}^{\mathrm{fixA}}(n) \le W(n)`。这也精确解释了 Wu (2008) 印刷版笔误的代数来源：在用 Buchstab 展开 `-S_1(\kappa_2, \sigma_2)` 时，若先丢弃正项 `p_3 p_4 \ge N^{1/2-2\kappa_1}` 会同时给 `S_9 + S_{10}` 和 `S_{15}` 加上该双曲线截断（即修复 B）；印刷版只在 `S_{15}` 写了截断，却未在 `S_9 + S_{10}` 写入。∎

#### 命题 1.3（`PROVED` 积分定量 / 对 Li §4 其余界标注 `UNVERIFIED`）
以 `C(N) N / \log^2 N = \tfrac{1}{2} H_N` 为单位，通过平滑单形变换（`M = 16, 24, 32, 48` 收敛检验，详见 `compute_integrals.c` 与 `integrals_receipt.json`）：
1. 原 `S_{15}` 的 Hardy–Littlewood 主项为 `0.05484`，被误丢的 `\Delta S_{15}` 的主项为 **`0.09311`**（约为原 `S_{15}` 的 `1.70` 倍），完整 `S_{15,\mathrm{full}}` 为 `0.14795`。
2. 对 `\Delta S_{15}` 施加无条件 Chen 切换上界：仅用 Bombieri–Vinogradov（`\theta_{\mathrm{sw}} = 1/2`，系数 `4`）得 `\Delta S_{15} \le (0.37243 + o(1)) C(N) N / \log^2 N`；若按 Lichtman 尺度（`\theta_{\mathrm{sw}} = 19101/32000 \approx 0.5969`，系数 `2/\theta_{\mathrm{sw}}`）则为 `0.31197`。因此（在暂不独立重证 Li §4 其余 14 项数值界的前提下），应用修复 A 后认证常数从 Li 印刷版 `7.8912` 降至约 `7.5188`（BV 补丁）或 `7.5792`（Lichtman 补丁）。
3. **为何不能仅凭"保留未用的 `D_+`"轻易挽回 `7.8912`：** `D_+` 中每一项均至少含三个 `< N^{1/3}` 的素因子，最小指数和 `\min(2\kappa_1 + \sigma_2,\, \kappa_1 + 2\kappa_2) = 0.41066`。即便在 Lichtman 分布水平 `\theta = 0.5969` 下，对 `D_+` 直接应用线性筛下界仅得 `1.33 \times 10^{-6}`（远小于 `\Delta S_{15}` 的 `0.31`–`0.37`）。而修复 B 会丢掉 `S_9 + S_{10}` 中 `1.25588` 的主项质量（Lichtman 下界损失 `0.94763`），代价远高于修复 A。

**对 Dot `05/B` 的实质结论：** Dot `05/B` 式 (3.1) 依赖的 `7.8912` 常数不可未经修复直接引用；但修复 A 之后 `U_W(N) \ge c_{\mathrm{fix}} C(N) N/\log^2 N`（例如 BV 补丁 `7.5188`）依然显著为正，且 Dot 的带符号恒等式 (3.2) `U_W(N) - L_W(N) = 8r(N) + O(N^{1/3})` 及正密度混合分支障碍（`M_W \sim 5.84708 H_N > 3.9456 H_N`）**完全成立**。

---

### 1.2 `L_W(N)` 的带符号 Buchstab 结构与精确 Selberg 偶奇偶障碍

#### 命题 2.1（`PROVED` 微分方程与有限拆解；`CONDITIONAL` 渐近值）
定义带符号 Buchstab 函数 `\omega_\lambda(u)` 及 `f_\lambda(u) = u \omega_\lambda(u)`：
$$
f_\lambda(u) = -1 \quad (1 \le u \le 2), \qquad f_\lambda'(u) = -\frac{f_\lambda(u - 1)}{u - 1} \quad (u > 2).
$$
则 `\omega_\lambda(u)` 超指数衰减：`f_\lambda(6.18) = -2.1458 \times 10^{-4}`，`f_\lambda(11.49) = +1.6520 \times 10^{-9}`。

在 Hardy–Littlewood / 粗整数 Liouville 密度启发式下，`L_W(N) = M_W(N) - 4r(N) + O(N^{1/3})` 并不抵消到 `0`，而是趋向显著正值
$$
L_W(N) \sim (L_W^* - 4) H_N = +1.84707569\, H_N = +3.69415139\, \frac{C(N)N}{\log^2 N}
$$
（约占未修复 `7.8912` 的 `46.8%`，占 BV 修复版 `7.5188` 的 `49.1%`）。将 `W = w_1 + w_2` 按 Wu Lemma 2.1 展开为 `2S_0^\lambda - S_1^\lambda - 2S_2^\lambda - S_3^\lambda + S_4^\lambda`，精确积分给出（单位 `H_N`，误差 `3.47 \times 10^{-5}`）：

| 筛项 | `w_1 = w_{\kappa_1, 1/3}` | `w_2 = w_{\kappa_2, \sigma_2}` | 合计 |
|---|---:|---:|---:|
| `+2 S_0^\lambda` | `+0.000000` | `-0.000429` | `-0.000429` |
| `-S_1^\lambda` | `-0.000000` | `-0.002827` | `-0.002827` |
| `-2 S_2^\lambda` | `0.000000` | `+0.382794` | `+0.382794` |
| `-S_3^\lambda` | `+0.574054` | `+0.403088` | `+0.977142` |
| `+S_4^\lambda` | `+0.469550` | `+0.020882` | `+0.490432` |
| **小计** | **`+1.043604`** | **`+0.803507`** | **`+1.847110`**（精确值 `+1.847076`） |

**结构性启示：** 小阈值粗筛项 `2S_0^\lambda - S_1^\lambda` 几乎完全抵消（仅 `-0.00326 H_N`），`L_W(N)` 的全部正质量（`+1.85037 H_N`，占比 `100.18%`）几乎完全来自 `P_{\ge 3}` 对应的高重项 `-2S_2^\lambda - S_3^\lambda + S_4^\lambda`（因为三素因子乘积的 `\lambda = -1` 乘上负号变正）。

#### 定理 2.2（`PROVED`：`L_W(N)` 的精确 Selberg 偶奇偶障碍）
对任意偶数 `N`，构造非负偶奇偶序列 `a_n^+ = (1 + \lambda(n)) \mathbf{1}_{n = N - p,\ p < N}`（仅支集在 `\Omega(n)` 为偶数者，故其素数对计数 `r(a^+) = 0` 恒成立）。则：
1. 在 `a^+` 支集上恒有 `\lambda(n) = +1`，因此 `L_W(a^+) = U_W(a^+) = 2 M_W(N)`；
2. 由 Dot `05/B` §3 无条件正密度定理，在每个充分大倍增区间 `(X, 2X]` 中存在正比例（`\gg X` 个）偶数 `N` 满足 `L_W(a^+) = 2 M_W(N) > 9.0 H_N = 18.0\, C(N) N / \log^2 N`（远超 `7.8912` 或 `7.5188`）；
3. 对任何仅依赖算术级数和 `\sum_{d \mid n} a_n` 的无符号筛权 `c_d`，`a_n` 与 `a_n^+` 的算术级数主项完全一致，二者差值**恰为**带 Liouville 扭转的算术级数和 `\sum_{d \mid N - p} \lambda(N - p)`。

因此，**任何**对任意大偶数证明 `L_W(N) \le (c_{\mathrm{fix}} - \eta) C(N) N / \log^2 N` 的论证，都必须使用能区分 `a_n` 与 `a_n^+` 的真正奇偶敏感（`\lambda`-扭转或非双线性筛外）信息。∎

---

### 1.3 奇奇偶序列 `A^- = (1 - \lambda)A` 上的单步加权筛与条件 Goldbach 定理

注意到 Dot 的奇偶恒等式 `U_W(N) - L_W(N) = 8 r(N) + O(N^{1/3})` 本质上是将筛权施加于**非负**奇奇偶序列
$$
\mathcal{A}^- := \big\{(1 - \lambda(N - p)) : p < N,\ p\text{ 为素数}\big\},
$$
其权值 `a_n^- = (1 - \lambda(n)) \mathbf{1}_{n = N - p} \in \{0, 2\}` 仅在 `\Omega(n) \in \{1, 3, 5, \dots\}` 上非零（从而所有半素数 `\Omega = 2` 以及 `\Omega = 4, 6, \dots` 自动恒为 0！），且满足逐点上界 `0 \le a_n^- \le 2 a_n` 及精确拆分 `a_n^- = 2 a_n - a_n^+`。

#### 引理 3.1（`PROVED`：奇奇偶单步加权不等式）
任取参数 `0 < U < 1/3 \le V \le (1 - U)/2`。对任意满足 `2 \le n < N`、`(n, N) = 1`、无平方因子、`P^-(n) \ge N^U` 且 `\Omega(n)` 为奇数的整数 `n`，定义
$$
w_{U,V}^{\mathrm{odd}}(n) := 1 - \frac{1}{2}\sum_{\substack{p \mid n \\ N^U \le p < N^V}} 1 \;-\; \frac{1}{2}\,\mathbf{1}_{\substack{n = p_1 p_2 p_3 \\ N^U \le p_1 < N^V \le p_2 < p_3}}.
$$
则恒有 **`w_{U,V}^{\mathrm{odd}}(n) \le \mathbf{1}_{\Omega(n) = 1}`**，且对每个素数 `n \ge N^V` 取等号 `1`。特别地，当 `V = (1 - U)/2` 时，末尾 `P_3` 示性项**恒为空集（恒为 0）**。

对 `\mathcal{A}^-` 求和得无条件组合筛不等式：
$$
2 r(N) + O\!\left(N^{\max(V,\, 1 - U)}\right) \;\ge\; S(\mathcal{A}^-; \mathcal{P}(N), N^U) - \frac{1}{2}\sum_{\substack{N^U \le p < N^V \\ (p, N) = 1}} S(\mathcal{A}_p^-; \mathcal{P}(N), N^U) - \sum_{\substack{n = p_1 p_2 p_3 < N \\ N^U \le p_1 < N^V \le p_2 < p_3 \\ N - n\text{ 为素数}}} 1.
\tag{3.1}
$$

**证明：** 记 `k = \Omega(n) \in \{1, 3, 5, \dots\}`，`a = \#\{p \mid n : N^U \le p < N^V\}`。
1. **`k = 1`（素数）：** 若 `n \ge N^V` 则 `a = 0`、`w_{U,V}^{\mathrm{odd}}(n) = 1`；若 `n < N^V` 则 `a = 1`、`w_{U,V}^{\mathrm{odd}}(n) = 1/2 \le 1`（且此类小素数仅 `O(N^V)` 个）。
2. **`k = 3`（`n = p_1 p_2 p_3 < N`，`N^U \le p_1 < p_2 < p_3`）：** 必有 `p_1 < N^{1/3} \le N^V`，故 `a \ge 1`。若 `p_2 < N^V` 则 `a \ge 2`，于是 `w_{U,V}^{\mathrm{odd}}(n) \le 1 - 2/2 = 0`；若 `p_2 \ge N^V` 则 `a = 1` 且 `P_3` 示性项为 1，故 `w_{U,V}^{\mathrm{odd}}(n) = 1 - 1/2 - 1/2 = 0`。进一步，若 `V = (1-U)/2` 且 `p_2 \ge N^V`，则 `p_1 p_2 p_3 > N^U \cdot (N^{(1-U)/2})^2 = N`，矛盾，故 `P_3` 项为空。
3. **`k \ge 5`（奇数）：** 因为 `p_1 p_2 p_3 p_4 p_5 \le n < N`，至少三个素因子严格小于 `N^{1/3} \le N^V`（否则至少三个素因子 `\ge N^{1/3}`，其乘积已 `\ge N`，与其余 `\ge 2` 个素因子均 `> 1` 矛盾）。于是 `a \ge 3`，故 `w_{U,V}^{\mathrm{odd}}(n) \le 1 - 3/2 = -1/2 < 0`。

最后，对 `\mathcal{A}^-` 求和时：非无平方因子且 `P^-(n) \ge N^U` 的整数至多 `\sum_{q \ge N^U} N/q^2 = O(N^{1-U})` 个；`(n, N) > 1` 仅发生于 `p \mid N`（`O(\log N)` 个）；每个 `P_3` 元素在 `\mathcal{A}^-` 中权重为 `1 - \lambda(p_1 p_2 p_3) = 2`，乘上 `-1/2` 恰得系数 `-1`；素数 `n \ge N^V` 权重为 `2`，得 `2 r(N)`。∎

为陈述条件解析定理，定义**良好可分解 Liouville 扭转水平假设 `BV_\lambda^{\mathrm{wf}}(\theta_\lambda)`**：
> **假设 `BV_\lambda^{\mathrm{wf}}(\theta_\lambda)`：** 对任意固定 `\varepsilon > 0`、`A > 0`，对任意标准 Iwaniec 良好可分解线性筛权 `\lambda^\pm(d)`（水平 `D`），以及任意单素数区间 `P < p \le P^{1+\delta}` 与良好可分解权卷积 `\alpha = \mathbf{1}_{P < p \le P^{1+\delta}} \ast \lambda^\pm`（总水平 `P D \le N^{\theta_\lambda - \varepsilon}`），均有
> $$
> \sum_{\substack{q \le N^{\theta_\lambda - \varepsilon} \\ (q, N) = 1}} \alpha(q) \sum_{\substack{p' < N \\ N - p' \equiv 0 \pmod q}} \lambda(N - p') \;\ll_{\varepsilon, A}\; \frac{N}{(\log N)^A}.
> $$

#### 定理 3.2（`CONDITIONAL`：良好可分解 `BV_\lambda^{\mathrm{wf}}(\theta_\lambda)` 推出强哥德巴赫）
设 `\mathcal{A} = \{N - p\}` 具有良好可分解线性筛水平 `\theta_1 \ge 1/2`，且对 `P_3` 切换序列 `\{N - p_1 p_2 p_3\}` 具有上筛水平 `\theta_{\mathrm{sw}} \ge 1/2`（由古典 Bombieri–Vinogradov 定理，`\theta_1 = \theta_{\mathrm{sw}} = 1/2` 无条件成立）。假设 `BV_\lambda^{\mathrm{wf}}(\theta_\lambda)` 成立。记
$$
J(U, V; \theta_\lambda, \theta_1, \theta_{\mathrm{sw}}) := \frac{f(\theta_\lambda / U)}{e^\gamma U} - \frac{1}{2 e^\gamma U}\int_U^V \frac{B(t)}{t}\,dt - \frac{2}{\theta_{\mathrm{sw}}}\int_U^{\max(U,\, 1 - 2V)} \frac{1}{t(1-t)}\log\frac{1-t-V}{V}\,dt,
$$
其中 `B(t) = \min\!\big(F(\frac{\theta_\lambda - t}{U}),\, 2F(\frac{\theta_1 - t}{U}) - f(\frac{\theta_\lambda - t}{U}),\, 2F(\frac{\theta_1 - t}{U})\big)`。若存在 `0 < U < 1/3 \le V \le (1-U)/2` 使 `J > 0`，则对一切充分大偶数 `N`，
$$
\frac{2 r(N)}{H_N} \;\ge\; J(U, V; \theta_\lambda, \theta_1, \theta_{\mathrm{sw}}) - o(1) \;>\; 0.
$$
具体得到以下严格定量阈值（`M = 2000` 与 `M = 500` 双分辨率检验误差 `< 10^{-5}`，详见 `integrals_receipt.json`）：
1. **无切换纯线性筛推论（`U = 0.10, V = 0.45`，仅用无条件 BV `\theta_1 = 1/2`，不使用 Chen 切换）：** 当 `\theta_\lambda > 0.5574` 时即推出强哥德巴赫（例如 `\theta_\lambda = 0.560` 时 `2r(N)/H_N \ge +0.0469 - o(1)`）。
2. **仅用无条件 BV 切换（`\theta_1 = \theta_{\mathrm{sw}} = 1/2`，完全自足，无高阶分解附加条件）：** 当 `\theta_\lambda > 0.5208` 时即推出强哥德巴赫（取 `U = 0.10, V = 0.38583`，`\theta_\lambda = 0.525` 时 `2r(N)/H_N \ge +0.0652 - o(1)`）。
3. **参数相图（高分布水平）：** 若对 `A` 及切换序列具水平 `\theta_1 = \theta_{\mathrm{sw}} = 10/17`（Lichtman 修正线性筛尺度），阈值降至 `0.5127`；在 `19101/32000 \approx 0.5969` 处降至 `0.5119`；在 `5/8 = 0.625` 处降至 `0.5092`；在 `\theta_1 = \theta_{\mathrm{sw}} = 0.75` 处跨过 `1/2` 降至 `0.4925`（`\theta_\lambda = 0.50` 给出 `+0.0909 H_N`）；在 `\theta_1 = \theta_{\mathrm{sw}} = 1`（`EH(1)` 尺度）处降至 `0.4696`。

**证明概要：** 将 Iwaniec 良好可分解线性筛应用于 (3.1) 右端三项：
- 第一项 `S(\mathcal{A}^-; \mathcal{P}(N), N^U)`：用下界权 `\lambda_d^-`（水平 `N^{\theta_\lambda - \varepsilon}`）。因 `a_n^- = a_n - \lambda(n) a_n`，主项由 `\sum_{p < N, d \mid N - p} 1 \approx \pi(N)/\varphi(d)` 给出，误差项由 `BV(\theta_1)` 与 `BV_\lambda^{\mathrm{wf}}(\theta_\lambda)` 控制，主项下界为 `(1 - o(1)) \frac{f(\theta_\lambda / U)}{e^\gamma U} H_N`。
- 第二项 `S(\mathcal{A}_p^-; \mathcal{P}(N), N^U)`：对 `p` 按细块 `P < p \le P^{1+\delta}` 分片，每块有三种严格上界（分别来自 `\mathcal{A}_p^-` 自身上筛、`2\mathcal{A}_p` 无条件上筛、以及恒等式 `S(\mathcal{A}_p^-) = 2S(\mathcal{A}_p) - S(\mathcal{A}_p^+)` 并对 `\mathcal{A}_p^+ = (1+\lambda)\mathcal{A}_p` 用下筛），取逐点最小得 `B(t)`，求和积分给出 `-\frac{1}{2 e^\gamma U}\int_U^V \frac{B(t)}{t}\,dt \cdot H_N`。
- 第三项 `P_3`：令 `n = p_1 p_2 p_3`，对 `N - p_1 p_2 p_3` 用 Chen 切换原理施加水平 `D = N^{\theta_{\mathrm{sw}} - \varepsilon}`、筛限 `z = D^{1/2}`（`s = 2, F(2) = e^\gamma`）的线性上筛，上界系数为 `\frac{2}{\theta_{\mathrm{sw}}} H_N`；内层关于 `t_2 \in [V, (1-t_1)/2]` 的积分 `\int_V^{(1-t_1)/2} \frac{dt_2}{t_2(1-t_1-t_2)} = \frac{1}{1-t_1}\log\frac{1-t_1-V}{V}` 精确闭合。∎

#### 观察 3.3（`PROVED` 有限凸规划边界：为何 `\theta_\lambda = 1/2` 在 `A^-` 线性筛内仍未突破）
对更一般 Richert 型单素数权 `1 - \sum_{N^U \le p < N^V} \rho(\frac{\log p}{\log N}) \mathbf{1}_{p \mid n}`（将 `[U, 0.49]` 分为 20 个自由常值分箱，硬约束 `\sum_{i=1}^5 \rho(t_i) \ge 1`），目标函数对 `\rho` 凹、约束线性，构成全局凸优化（见暂存实验及报告数据）：
- `\theta_1 = \theta_{\mathrm{sw}} = 0.50` 时，全局 LP 最优在 `\theta_\lambda = 0.52` 为 `-0.0599 H_N`，在 `\theta_\lambda = 0.50` 为 `-0.4507 H_N`（且 `k \ge 5` 约束远未紧致，`min_k5 \approx 1.90 \gg 1`）；
- `\theta_1 = \theta_{\mathrm{sw}} = 0.5969` 时，在 `\theta_\lambda = 0.52` 为 `+0.0760 H_N`，在 `\theta_\lambda = 0.50` 为 `-0.2134 H_N`。
- 同时，两步 Buchstab 分解 `2r(N) = S(\mathcal{A}^-; N^U) - \sum S(\mathcal{A}_{p_1}^-; p_1)`（结合精确奇奇偶恒等式 `S(\mathcal{A}_{p_1}^-; p_1) = \sum_{p_2} S(\mathcal{A}_{p_1 p_2}^-; p_2)` 与切换上界）表现更弱（`\theta_1 = 0.5969, \theta_\lambda = 0.50` 时仅 `-0.9133 H_N`），因为其单素数扣除系数为 `1` 而非引理 3.1 的 `1/2`。

这表明：引理 3.1 的极简单步权 `w_{U,V}^{\mathrm{odd}}` 已距整个 Richert 类全局 LP 最优不到 `0.001`；在现有无条件 `\theta_1, \theta_{\mathrm{sw}} \le 0.625` 下，`A^-` 线性筛的障碍精确锁定在 `\theta_\lambda^* \approx 0.51`–`0.52`，主要损耗来自 `t \in [0.20, 0.36]` 处 `F((\theta_\lambda - t)/U)` 的剧烈膨胀与 `P_3` 切换因 `1-\lambda(p_1 p_2 p_3) = 2` 翻倍的系数 `2/\theta_{\mathrm{sw}}`。

---

## 2. 反例或尺度检验

### 2.1 Wu (2008) Lemma 2.2 / Li (2026) Lemma 3.1 的显式移位素数反例（精确大整数检验）

全部反例均由 `verify_wu_li_and_parity.py` 使用精确大整数幂比较（`p^{1149} \ge N^{100}` 等，无任何浮点误差）及确定性素性检验核实（`verify_receipt.json`）：

| 编号 | 偶数 `N` | 素数 `p` | `n = N - p` 素分解 | `\Omega(n)` | `(c_1, c_2, c_3)` | `W(n)` | `R_{\mathrm{Li}}^{\mathrm{orig}}(n)` | `R_{\mathrm{Li}}^{\mathrm{fixA}}(n)` | `R_{\mathrm{Li}}^{\mathrm{fixB}}(n)` |
|---|---:|---:|---|---:|---|---:|---:|---:|---:|
| 1（最小量级） | `100,000,000` | `99,962,963` | `7 \cdot 11 \cdot 13 \cdot 37 = 37,037` | 4 | `(3,1,0)` | `0` | **`+1`** | `0` | `-1` |
| 2 | `10,000,000,006` | `9,999,374,447` | `11 \cdot 29 \cdot 37 \cdot 53 = 625,559` | 4 | `(3,1,0)` | `0` | **`+1`** | `0` | `0` |
| 3（高正盈余） | `10^{16} + 44` | `7,477,934,854,452,253` | `29 \cdot 31 \cdot 37 \cdot 41 \cdot 43 \cdot 6553 \cdot 6563` | 7 | `(5,2,0)` | `0` | **`+6`** | `0` | `-4` |

另在 `N \in \{10002, 20000, 30000\}` 上穷举全部 `17,393` 个无平方因子互素整数及 `200,000` 个随机单形样本：
- 原印刷版 `R_{\mathrm{Li}}^{\mathrm{orig}} > W` 在单形样本中违背 **`28,906` 次**（最大正值 `+6`）；
- 恒等式 (1.1) 误差 **`0` 次**；修复 A 违背 **`0` 次**；修复 B 违背 **`0` 次**。

### 2.2 有限尺度 `L_W(N) / H_N` 检验与渐近收敛缓慢的尺度解释

在 `X = 10,000`（`5,000` 个偶数 `N \in (10000, 20000]`）的精确整数统计中（`verify_receipt.json`）：
- `M_W / H_N = 5.188094`、`r(N) / H_N = 1.250700`（与 Dot `B-recheck.json` 吻合至 15 位小数）；
- `U_W / H_N = 10.182000`，`L_W / H_N = +0.194188`（5000 个偶数全部满足 `U_W - L_W \le 8 r(N)`，差额恰为小素数 `< N^{1/3}` 的权降）；
- 在与 `3 \cdot 5 \cdot 7 \cdot 11` 互素的 385 个偶数无偏抽样（步长 26）上，Wu 5 项带符号拆分与直接计算的 `L_W(N)` **整数逐一完全一致**（`signed_5comp_exact_int_match: true`），给出 `L_W / H_N = +0.2471`。

**有限尺度偏差解释：** 在 `X = 10^4` 处，`L_W / H_N \approx +0.194` 显著低于渐近值 `+1.84708`，原因完全透明：`r(N)/H_N \approx 1.251` 较渐近 `1` 偏高 `+0.251`（因 `1/\log N` 低估 `1/\log p` 达 `O(1/\log N)`，乘 4 贡献 `-1.003`），而 `M_W / H_N \approx 5.188` 较渐近 `5.847` 偏低 `-0.659`，二者相减恰得 `5.188 - 5.003 \approx +0.185`（再加小素数修正得 `+0.194`）。这印证了 `O(1/\log X)` 收敛极其缓慢，不能把小 `X` 处的近零数值误判为 `L_W` 渐近抵消！

### 2.3 引理 3.1 与积分收敛检验

- `verify_wu_li_and_parity.py`（Check 4）：在 `N \in \{10002, 30000, 50000\}` 上对全部 `41,964` 个奇 `\Omega` 无平方因子整数及 `210,000` 个奇维单形样本检验 `w_{U,V}^{\mathrm{odd}} \le \mathbf{1}_{\Omega=1}`：**`0` 次违背**；`V = (1-U)/2 = 0.45` 时 `P_3` 出现次数严格为 **`0`**。
- `compute_integrals.c`（`integrals_receipt.json`）：`\Delta S_{15}` 在 `M = 16, 24, 32, 48` 收敛序列为 `0.092898 \to 0.093030 \to 0.093076 \to 0.093108`；定理 3.2 全部 8 组见证在 `M = 500` 与 `M = 2000` 间最大偏差 `8.0 \times 10^{-6}`。

---

## 3. 参考文献与新旧边界

- **J. Wu (2008)**, *Chen's double sieve, Goldbach's conjecture and the twin prime problem, 2*, Acta Arith. 131, `arXiv:0709.3764`：Lemma 2.1（点权 `w_{\kappa,\sigma}`）与 Lemma 2.2（`S_{15}` 范围笔误源头）。
- **Runbo Li (2026)**, *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, Math. Reports 28(78), `arXiv:2405.05727v4`：Lemma 3.1 沿用 Wu Lemma 2.2 的同一 `S_{15}` 范围。
- **Palomar Registry (`11N35`)**（`https://palomar-registry.org/subject?kind=msc&code=11N35`）：独立检索发现该目录已收录针对 Wu 2008 Lemma 2.2 及 Li 2026 Lemma 3.1 同一 `S_{15}` 笔误的 Lean 4 修复形式化（与本轮独立导出的修复 A 一致）。**本报告不声称修复 A 的出版优先权**；本轮在此基础上的独立贡献是给出精确整数差值恒等式 (1.1)、`S_{13}` 零误差逐点吸收证明、移位素数具体反例、修复 A/B 的定量代价对比以及 `D_+` 不可直接挽回 `7.8912` 的验证。
- **Jing-Jing Huang & Huixi Li (2020/2022)**, *On the connection between the Goldbach conjecture and the Elliott–Halberstam conjecture*, `arXiv:2005.03811v2`（续 Pan 1982；双生对应 Murty–Vatwani 2017）：假设**非受限** `EH(\theta_1) + EH_\mu(\theta_2)` 且 `\theta_1 + \theta_2 > 1` 推出强哥德巴赫。**新旧边界对比：** Huang–Li 在 `\theta_1 = 1/2` 时需 `\theta_2 > 1/2` 且权重 `\mu(d)` 非良好可分解（无法直接接入 Lichtman 等良好可分解水平）；本文定理 3.2 仅需**良好可分解** `BV_\lambda^{\mathrm{wf}}(\theta_\lambda)`（无切换版 `0.5574`、BV 切换版 `0.5208`、Lichtman 尺度 `0.5119`），代价是相对 `1/2` 多出 `0.012`–`0.021` 的阈值余量。
- **J. Maynard (2020/2025)** `arXiv:2006.07088`；**J. D. Lichtman (2023/2025)** `arXiv:2309.08522`（对一般 `|a| < x^{1+\varepsilon}` 证得三重良好可分解 `66/107` 及修正线性筛 `10/17`）；**A. Selberg (1949)** 奇偶障碍原理。

---

## 4. 代码 / Lean（实际运行回执）

全部脚本位于 `research/2026-12-29/06-antigravity-routeB-parity/`，零外部依赖，均在当前云端 VM 实测退出码 0：

1. `python3 verify_wu_li_and_parity.py > verify_receipt.json` — **EXIT 0**
   - 核验 3 组精确大整数移位素数反例（`N = 10^8`、`10^{10}+6`、`10^{16}+44`，正盈余 `+1, +1, +6`）；
   - 核验 `17,393` 个实整数 + `200,000` 个单形样本（恒等式 0 偏差、修复 A/B 均 0 违背）；
   - 核验 `X = 10^4` 精确有限 `U_W, L_W, M_W, r` 及 385 偶数无偏 5 项带符号拆分精确整数吻合；
   - 核验 `41,964` 实整数 + `210,000` 单形样本奇奇偶点权引理 3.1（0 违背）；
   - 纯 Python 精确整数 Smith 标准型独立复核 Dot 路线 A（`C100`、`C100` 共轭闭包、`cascade3`、`K \le 3` 共 `24,804` 个子式，与 `reviews/2026-12-29/05/A-recheck.json` 完全一致）。
2. `gcc -O3 -Wall -Wextra compute_integrals.c -lm -o /tmp/compute_integrals_r06 && /tmp/compute_integrals_r06 > integrals_receipt.json` — **零警告编译，EXIT 0**
   - 输出 `integrals_receipt.json`（含 Buchstab 5 项分解、`S_{15}` 四级收敛、修复 A/B 与 `D_+` 定量、定理 3.2 全部 8 组双分辨率相图见证）。
3. `WuLiRepairAndOddParity.lean` — **未编译草案（DRAFT）**
   - 因本云端 VM 未安装 `lean` / `lake` 工具链，此文件**未执行编译，不计入已机检证明**，仅供有 Lean 4 环境的代理复核或编译。

---

## 5. 剩余最小缺口及下一步

1. **对 `L_W(N)` 路线（路线 B）的精确再定位：**
   - 已确认原式 (3.1) 需先通过修复 A 补全 `\Delta S_{15}`（BV 补丁下界约 `7.5188`）；更重要的是，`L_W(N)` 在渐近上接近 `+3.694 C(N) N/\log^2 N` 且 100% 质量来自 `P_{\ge 3}`，任何仅靠无符号算术级数分布的线性筛都无法越过 `a_n^+` 障碍。
   - **最小剩余缺口 B1（奇偶打破）：** 证明 `BV_\lambda^{\mathrm{wf}}(\theta_\lambda)` 在任一 `\theta_\lambda > 0.5208`（配无条件 BV）或 `\theta_\lambda > 0.5119`（配 Lichtman 水平）上成立——但需坦诚指出，对移位素数 `N - p` 上的 `\lambda(N - p)` 证明超越 `1/2`（甚至达到 `1/2`）的算术级数抵消，在当前解析数论中是与 Chowla/Elliott 猜想同级的核心开放难题，目前没有已知无条件手段。
   - **最小剩余缺口 B2（是否可避免 `\theta_\lambda > 1/2`？）：** 在 `A^-` 线性筛框架内，只要 `\theta_1, \theta_{\mathrm{sw}} \le 0.625`，Richert 类全局 LP 已显示 `\theta_\lambda = 1/2` 仍存在 `-0.16` 到 `-0.45 H_N` 的缺口；若想在 `\theta_\lambda \le 1/2` 处突破，要么需要超越 `0.70` 的无符号分布水平（定理 3.2 显示 `\theta_1 = \theta_{\mathrm{sw}} = 0.75` 时 `\theta_\lambda^* = 0.4925 < 1/2`），要么需要跳出单变量线性筛，寻找针对 `N - p` 的真正**双线性 II 型 / 非线性奇偶敏感信息**（例如类似 Friedlander–Iwaniec / Heath-Brown 式的双线性分解，但移位素数缺乏代数范形式结构）。
2. **对路线 A（供 Dot 下轮参考）：** 路线 A 的有限群商定理无懈可击，但真正的瓶颈在于解析端——`\delta_K = (8C)^{-2K}/m^2` 随坏零点数 `K` 指数衰减，且高导子二阶字符无法由低阶商隔离。建议下轮优先检验：在真实小弧 / 异常实零点模型中，有限商投影误差 `\varepsilon` 能否在 `K` 随 `\varepsilon` 增长时仍严格小于 `\delta_K` 量级，或者是否存在与 `L_W(N)` 障碍同构的实测尺度反例。
