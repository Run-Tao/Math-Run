# Antigravity R2 — Analytic results (independently reviewed extracts)

- Original contributor: c3-r2-moments-analytic, 30 December 2026.
- Source baseline: Math-Run @ 462cdcc7963000fd6587454ca1b740110e61e4f3.
- Status: selected independently checked results from the local Round 2 report, with explicit repairs. The entire original working report is not represented as proved. No global exponent below \(12/35\) follows.
- See the [independent correction report](../../review/antigravity_r2/Dot-R2-Moments-Independent-Corrections.md) for the exact repaired two-point correlation, normalization issues, and an explicit critical-value counterexample. Fourfold GKR correlations remain conditional.

## 1. 精确 Mellin 结构

### 1.1 定理 1：$K_p(k; N, R)$ 的精确 Mellin–超几何变换恒等式与秩-4 澄清（`PROVED`）

#### 精确命题
设 $p$ 为奇素数，$N, R \in \mathbb{Z}$ 满足 $p \nmid NR(N+R)$。定义
\[
K_p(k; N, R) := \frac{1}{\sqrt{p}} \sum_{\substack{x \bmod p \\ 1 + k x^2 \not\equiv 0 \bmod p}} e_p\!\left(\frac{N x}{1 + k x^2} + R x\right),
\]
以及其乘性 Mellin 变换 $\widehat{K_p}^{\rm mult}(\chi; N, R) := \sum_{k \in \mathbb{F}_p^\times} K_p(k; N, R) \overline{\chi}(k)$。则：
1. 对主特征 $\chi = \chi_0$：
   \[
   \sum_{k \in \mathbb{F}_p^\times} K_p(k; N, R) = \frac{p + 1}{\sqrt{p}}.
   \]
2. 对任意满足 $\chi^2 \ne \chi_0$ 的 Dirichlet 特征 $\chi \bmod p$：
   \[
   \widehat{K_p}^{\rm mult}(\chi; N, R) = \frac{\chi(-1)\sqrt{p}}{\tau(\overline{\chi^2})}\,\overline{\chi}^2(R)\, \sum_{b \in \mathbb{F}_p} \overline{\chi}^2(b)\,\chi(b+1)\,\overline{\chi}\!\left(b + \frac{N+R}{R}\right),
   \]
   其中 $\tau(\psi) := \sum_{u \in \mathbb{F}_p^\times} \psi(u) e_p(u)$。
3. 从而对所有 $\chi^2 \ne \chi_0$，仅由一变量特征和的 Weil 界即得
   \[
   \left|\widehat{K_p}^{\rm mult}(\chi; N, R)\right| \le 2\sqrt{p}.
   \]
   （仅需 $p \nmid NR(N+R)$，不依赖 $p \nmid (N-8R)$。）
4. 此外对任意 $\lambda \in \mathbb{F}_p^\times$ 成立精确伸缩不变性 $K_p(k; N, R) = K_p(k\lambda^2; N\lambda, R\lambda)$；取 $x \mapsto -x$ 知 $K_p(k; N, R) \in \mathbb{R}$。

#### 完整推导
**(1) 主特征 $\chi = \chi_0$**：分离 $x = 0$ 与 $x \in \mathbb{F}_p^\times$。$x = 0$ 对每个 $k \in \mathbb{F}_p^\times$ 贡献 $1$，合计 $p-1$。对每个 $x \in \mathbb{F}_p^\times$，令 $z = 1 + k x^2$；随 $k$ 遍历 $\mathbb{F}_p^\times$ 且 $1 + kx^2 \ne 0$，$z$ 遍历 $\mathbb{F}_p \setminus \{0, 1\}$。因 $p \nmid N x$，内和 $\sum_{z \in \mathbb{F}_p \setminus \{0, 1\}} e_p(N x / z) = -1 - e_p(N x)$。再对 $x \in \mathbb{F}_p^\times$ 乘 $e_p(Rx)$ 求和，由 $p \nmid R(N+R)$ 得 $\sum_{x \ne 0} e_p(Rx)(-1 - e_p(Nx)) = -(-1) - (-1) = 2$。总和为 $((p-1)+2)/\sqrt{p} = (p+1)/\sqrt{p}$。

**(2) $\chi^2 \ne \chi_0$**：交换 $k, x$ 求和顺序。$x = 0$ 项为 $\sum_{k \in \mathbb{F}_p^\times} \overline{\chi}(k) = 0$（因 $\chi \ne \chi_0$）。对 $x \in \mathbb{F}_p^\times$ 作换元 $z = 1 + kx^2 \in \mathbb{F}_p \setminus \{0, 1\}$，则 $k = (z-1)x^{-2}$，故 $\overline{\chi}(k) = \overline{\chi}(z-1)\chi^2(x)$：
\[
\widehat{K_p}^{\rm mult}(\chi; N, R) = \frac{1}{\sqrt{p}} \sum_{x \in \mathbb{F}_p^\times} \chi^2(x) e_p(Rx) \sum_{z \in \mathbb{F}_p \setminus \{0, 1\}} \overline{\chi}(z-1) e_p\!\left(\frac{N x}{z}\right).
\]
令 $y = x/z$（故 $z = x/y$，$y \in \mathbb{F}_p \setminus \{0, x\}$），利用 $\overline{\chi}(x/y - 1) = \overline{\chi}(x-y)\chi(y)$，再令 $t = x - y \in \mathbb{F}_p^\times$（此时 $x = y+t$，且因 $\chi^2(0) = 0$，无需显式排除 $y+t=0$）：
\[
\widehat{K_p}^{\rm mult}(\chi; N, R) = \frac{1}{\sqrt{p}} \sum_{y \in \mathbb{F}_p^\times} \sum_{t \in \mathbb{F}_p^\times} \chi^2(y+t)\chi(y)\overline{\chi}(t) e_p((N+R)y + Rt).
\]
因 $\chi^2 \ne \chi_0$，代入 Gauss 和恒等式 $\chi^2(y+t) = \frac{1}{\tau(\overline{\chi^2})} \sum_{a \in \mathbb{F}_p^\times} \overline{\chi^2}(a) e_p(a(y+t))$（对 $y+t=0$ 亦成立，两侧均为 $0$），$y$ 与 $t$ 完全分离：
\[
\widehat{K_p}^{\rm mult}(\chi; N, R) = \frac{1}{\sqrt{p}\,\tau(\overline{\chi^2})} \sum_{a \in \mathbb{F}_p^\times} \overline{\chi^2}(a) \left(\sum_{y \in \mathbb{F}_p^\times} \chi(y) e_p((N+R+a)y)\right)\left(\sum_{t \in \mathbb{F}_p^\times} \overline{\chi}(t) e_p((R+a)t)\right).
\]
两内和分别为 $\overline{\chi}(N+R+a)\tau(\chi)$ 与 $\chi(R+a)\tau(\overline{\chi})$（在 $a = -R$ 或 $a = -(N+R)$ 处亦自动为 $0$，因 $\chi \ne \chi_0$）。由 $\tau(\chi)\tau(\overline{\chi}) = \chi(-1)p$ 得
\[
\widehat{K_p}^{\rm mult}(\chi; N, R) = \frac{\chi(-1)\sqrt{p}}{\tau(\overline{\chi^2})} \sum_{a \in \mathbb{F}_p} \overline{\chi^2}(a)\,\overline{\chi}(a+N+R)\,\chi(a+R).
\]
作变量替换 $a = R b$（$p \nmid R$），因 $\overline{\chi^2}(Rb)\overline{\chi}(Rb+N+R)\chi(Rb+R) = \overline{\chi^2}(R)\,\overline{\chi^2}(b)\overline{\chi}(b+(N+R)/R)\chi(b+1)$，即得 (2)。

**(3) Weil 界与秩-4 澄清**：当 $p \nmid NR(N+R)$ 时，有理函数 $g(b) = b^{-2}(b+1)(b+\xi)^{-1}$（$\xi = (N+R)/R \not\equiv 0, 1 \bmod p$）在 $\mathbb{P}^1_{\overline{\mathbb{F}}_p}$ 上恰有 4 个不同的极点/零点 $\{0, -1, -\xi, \infty\}$，除子阶为 $(-2, +1, -1, +2)$；因 $\chi^2 \ne \chi_0$，$\chi(g(b))$ 非平凡且在 $0, -1, -\xi, \infty$ 均分歧（共 4 个分歧点），故由一变量特征和 Weil 界（Iwaniec–Kowalski Theorem 11.23），$\left|\sum_{b \in \mathbb{F}_p} \chi(g(b))\right| \le (4-2)\sqrt{p} = 2\sqrt{p}$。除以 $|\tau(\overline{\chi^2})| = \sqrt{p}$ 即得 $|\widehat{K_p}^{\rm mult}(\chi)| \le 2\sqrt{p}$。

**二次特征的独立补充**：若 \(\chi=\chi_2\)，上述双和必须保留 \(y+t\ne0\)。先分离全双和，使用 \(\tau(\chi_2)^2=\chi_2(-1)p\)，再减去 \(t=-y\ne0\)（该项为 \(-\chi_2(-1)\)），得到精确式
\[
\widehat K_p(\chi_2;N,R)=\chi_2(-1)\bigl(p\chi_2(R(N+R))+1\bigr)/\sqrt p .
\]
不能把这一情形错误代入 \(\chi^2\ne\chi_0\) 的公式。

**关于几何秩的澄清（仅泛型）**：在 `Dot-C3-46` §I 中，对 $k = -u^{-2}$，$f(y) = Ry + \frac{Ny}{1-y^2}$ 是 3 次有理映射，去除常层后的输入层 $f_*\overline{\mathbb{Q}}_\ell/\overline{\mathbb{Q}}_\ell$ 的秩为 2，但 $f'(y)=0 \iff Ry^4 + (N-2R)y^2 + (N+R) = 0$ 在 $NR(N+R)(N-8R)\not\equiv 0 \bmod p$ 时有 **4 个互异有限临界点**（成两对相反数 $\pm y_1, \pm y_2$），且 3 个无穷极点均为单极点。由 Laumon 驻相公式（Katz *ESDE* §7.4.2），其 Fourier–Deligne 变换在 $u$-线（及沿偶对称 $k = -u^{-2}$ 下降至 $k \in \mathbb{G}_m$）的泛型秩为 **4**（而非 2），点态上界为 $4 + O(p^{-1/2})$。这精确解释了 `c3-r2-compute-lean` 在 `#52` 中观察到的 $p=2003$: $\max|K_p| = 3.642 > 2$、$\mathbb{E}[K_p] = +0.02237$（理论值 $\frac{p+1}{(p-1)\sqrt{p}} = 0.022366$，4 位有效数字完全一致！）以及 $\mathbb{E}[K_p^4] = 2.934 \approx 3$（有限数值与四阶矩 3 相符，但不构成几何单值群或四重相关定理）。

---


## 2. 素模四阶矩：原报告依赖与后续证明

**Subsequent result:** C3-71 now independently establishes the generic Sp4 monodromy and nonpaired fourth-correlation estimate under its precise nondegeneracy conditions. See [C3-71](../2026-12-30/Dot-C3-71-generic-Sp4-and-fourth-correlations.md). The following paragraph records the status of the original R2 reduction before that new proof; its exceptional cases and interval multiplicity restrictions still apply.

Let \(K_0\asymp T^3\), \(p\asymp T^6\), and short dual intervals of lengths \(N_0\asymp Tw,R_0\asymp T^2w\) as in the original report. The verified two-point correlation and exact Mellin formula are useful, but they do not prove the needed generic fourfold trace correlation. Complete the \(k\)-sum only over \(\mathbb F_p^\times\): the omitted \(k=0,r=n\) term has size \(\sqrt p\) and invalidates unrestricted \(O(p)\) fourth moments. Remove or separately treat \(r=0,n,-n/8\) in the indicated small-range regime; the original dense-side fourth-moment savings use the still-unproved fourfold GKR hypothesis, not just the two-point result. At \(K_0=\sqrt p\), the dense factor \((\sqrt p/K_0)^{1/4}\) is exactly one. Distinct critical-value sets also need the small-height or explicit exceptional-pair restriction in the correction report.

## 3. 中位数字频率局域化（全复合模）

Fix \(a\asymp T^4, B,C\asymp T^5,H\asymp T^6,K\asymp T^3\). Define the phases as in C3-47/51,
\[
\psi_a(b)=\bar b-\frac a2\bar b^2,\quad
\phi_a(h,k)=h+\frac a2 h^2-a^2kh
\]
modulo \(a^3\), where the fraction is interpreted modulo odd \(a\), and uses the integer \(a/2\) for even \(a\). Let \(U_B,U_C,V\) be the corresponding additive sums for indicator or bounded smooth nonnegative interval weights (fixed smooth profiles). The necessary congruence includes the constant half-modulus shift for even \(a\); the shift is a unit phase in the absolute bounds here.

Write \(h=h_0+av\) and \(\nu=\nu_0+a\nu_1+a^2\nu_2\). Then
\[
\phi_a(h,k)\equiv\phi_0(h_0)+a(1+ah_0)v-a^2h_0k+
{\bf1}_{2\mid a}\frac{a^3}{2}v\pmod{a^3}.
\]
The last term uses \(v^2\equiv v\bmod2\). If \(j=\nu_0h_0\bmod a\) is centered, the \(k\)-frequency is \(-j/a\), and the \(v\)-frequency is
\[
\frac{\nu_1+j+{\bf1}_{2\mid a}(a/2)\nu_0}{a}+\frac{\nu_0}{a^2}.
\]
For smooth weights, Poisson/geometric completion gives rapid decay outside \(|j|\ll(a/K)T^{\epsilon/2}\) and distance of the latter frequency to an integer \(\ll(a/H)T^{\epsilon/2}\). The term \(\nu_0/a^2<1/a=o(a/H)\). Thus the active \(\nu_1\) strip has length \(L_1\ll T^{2+\epsilon}\), centered at 0 except for the shift \(a/2\) when \(a\) is even and \(\nu_0\) odd. For \(g=(\nu_0,a)<a\), the number of surviving \(h_0\)'s is \(O_\epsilon(T^\epsilon(g+a/K))\) (each compatible \(j\) has \(g\) preimages), so
\[
 |V(\nu)|\ll_\epsilon T^\epsilon(H+gKH/a).
\]

To bound the \(U\) sums locally in the strip, \(\nu_2\)-orthogonality forces equality of the unit residues \(b_0\bmod a\): \(\psi_a(b_0)\bmod a\) is the inverse residue for odd \(a\), inverse residue minus \(a/2\) for even \(a\), hence injective. Also
\[
 \psi_a(b_0+ai)\equiv\psi_a(b_0)-a\bar b_0^2 i\bmod a^2.
\]
Put \(I_0\asymp B/a,J_0\asymp C/a\). Majorize the \(\nu_1\)-strip by a periodic smooth bump supported on twice the strip and use its Fourier tails \(O_N(L_1(1+L_1\|\theta\|)^{-N})\). For \(d=i-i'\ne0\), \(d'=(d,a)\), the values of \(d\bar b_0^2\) are multiples of \(d'\) with fiber size at most \(d'2^{\omega(a/d')+1}\), by prime-power unit-square root counts. The sum of the normalized Fourier tail over \(b_0\) is \(O_\epsilon(T^\epsilon(d'+a/L_1))\). Expand the gcd and count nonzero multiples to get \(\sum_{1\le |d|\ll I_0}(d,a)\ll I_0\tau(a)\). The diagonal contributes at most \(a^2I_0L_1\), and the off-diagonal calculation gives
\[
 \sum_{\nu_1\in{\rm strip}}\sum_{\nu_2\bmod a}|U_B(\nu)|^2
 \ll_\epsilon T^\epsilon a^2 I_0L_1(1+I_0/a+I_0/L_1).
\]
The same estimate holds for \(C\). Apply Cauchy to \(U_BU_C\) at fixed \(\nu_0\) and multiply by the \(V\) bound. Since the number of \(\nu_0\)'s with given proper gcd \(g\) is at most \(a/g\), summing and normalizing by \(a^3\) gives the generic strip upper bound
\[
 \ll_\epsilon T^\epsilon H\sqrt{I_0J_0}\,L_1(1+K/a)
 \ll T^{9+O(\epsilon)}
\]
per \(a\), hence \(T^{13+\epsilon}\) after summing all \(a\). Trivial zero modes/lower-conductor axes are treated in C3-47/51. The result handles both parities and arbitrary composite moduli; it remains above the needed \(T^{12}\).

The lower envelope \(T^{12.5-o(1)}\) describes only the specified Hölder expression under the indicator/smooth weights of nontrivial mass, not a lower bound for the actual signed or unsigned Fourier sum. See the correction report for the even two-residue issue in the RMS step. Generic signed cancellation remains open.

## 4. Reproduction and scope

The separately archived finite checks and Lean statements confirm exact arithmetic, modular identities, and sampled numerical trace-function checks; they do not prove the general conditional fourth moment or the full analytic argument. Other determinant and moment-budget scans in the local working report remain separate from the verified extracts here.
