# Major Revision 修改清单（`12/35` 主稿合并与表述修补）

- **整理日期**：2026-12-30
- **审稿基线**：`Run-Tao/Math-Run` 提交 `089d907`（本地取回副本位于 [tmp/carmichael_review/]）
  - `C3-Manuscript-v2.1-58-over-169.tex`（541 行）
  - `C3-Manuscript-v3.0-12-over-35-Companion.tex`（523 行）
- **交叉来源**：综合外部审稿意见（2026-12-30，`major revision` 结论）与本机 Round 2 对抗审计 [Antigravity-R2-12-over-35-Audit.md](https://github.com/Run-Tao/Math-Run/blob/7944c68f421e2f72cce698b8b11d8d4e66c6ce9a/carmichael/review/antigravity_r2/Antigravity-R2-12-over-35-Audit.md)。
- **勘误备忘（针对外部审稿报告开头一处小笔误）**：审稿报告顶部“指数分层”误写为 `1/7?` 且漏列 `9/26`；正确历史/项目链条为 $1/2 \to 5/14 \to 7/20 > 8/23 > 9/26 > 58/169 > 12/35 > 1/3$（`12/35` 比 `58/169` 优 $2/5915$，比 Heath-Brown `7/20` 优 $1/140$）。其余技术判断全部属实。
- **范围声明**：本清单仅修补主稿自包含性、可复现性与表述缺口，不改变 `12/35` 的数学断言，不涉及 `1/3` 或无穷性。`GoldBach` 与 `tmp/carmichael_review/` 原文件未作改动。

---

## 一、结构性修订（A.1–A.4）

### A.1 将 V2.1 与 V3.0 合并为单一自包含主稿（建议编号 V4.0）

**问题**：`V3.0` 只是 companion，核心一致平方筛（`V2.1` §8 `Proposition pr:correlation`、`le:flat`、坏模数平均）、三阶矩与部分格点引理均留在尚未经外部评审的 `V2.1` 中，导致“合并定理 `12/35`”没有独立的完整证明载体。

**建议章节蓝图**：
1. **§1 Introduction & Main Theorem**：声明 $C_3(X)\ll_\varepsilon X^{12/35+\varepsilon}$，交代历史基准 $5/14$（Balasubramanian–Nagaraj 1997）与 $7/20$（Heath-Brown 2007），及项目内演进 $8/23 \to 9/26 \to 58/169 \to 12/35$；明示未达 $1/3$、不涉及无穷性。
2. **§2 Korselt Normalization & Elementary Divisor Bounds**：规范化 $m(ab+ac+bc)+a+b+c=abck$，界 1（$BM$）与界 2（$(hb-am-1)(hc-am-1)=(am+1)^2+ah$，含 $+ah$ 符号说明），以及 `M ≥ BC` 直接归约 $X^{1/3}$。
3. **§3 Third Factorial Moment ($8/23$)**：独立保留初等合冲与周期 $L=\operatorname{lcm}(a_1,a_2,a_3)/g$ 的完整证明，及 `B.6` 修补后的 $z\le 9/26$ 收口。
4. **§4 Live Region & Residue-Cell Affine Lattices**：`V3.0` `(3.1)` / `(3.2)`、`le:minima`、`le:line`（合入 `B.1`）及自适应例外截断 $G_0,S_0$。
5. **§5 Composite-Modulus Determinant Lemma**：`V3.0` 核心引理（字典序 $Y\succ z_p$、$\mathbb{Z}_{(a')}$ 局部化展开、$V_D=B_D-S_D-2J_D$，含 $a'$ 合数、非无平方因子、$2^e$ 情形）。
6. **§6 Subbox Application, Plane Classification & Pila Reduction**：合入 `B.2`（格点锚点）、`B.3`（$\pm a^3$ 雅可比与 $p=2,3$）、`B.4`（删去 `real irreducible factors`，明示 $H=\max(2,\lceil C_1 L\rceil)$）。
7. **§7 Adaptive Subdivision & Global Transfer to $12/35$**：$L=Z^{1/4}$、$B_{\rm new}, B_{\rm rank}, B_{\rm gcd}$ 与五顶点边界点 $(4,5,5,7)/35$（显式指出 $Z=1, L=1$ 已取等）。
8. **Appendix A（技术附录）— Uniform Switched-Modulus Square Sieve**：完整迁入 `V2.1` §8（`eq:complete-rat`、Bombieri–Weil 引用条件、`le:flat`、`pr:correlation` 合入 `B.7`、坏模数平均 $\sum_{h\asymp H}\sqrt{D_h}\ll_\varepsilon X^\varepsilon H$ 及 $E\ge F$ 退回 $F$ 分支）。
9. **Appendix B — Exact Rational Certificate & Verification Scope**：`c3_v3_certificate.py` 与 `C3-Balanced-Subdivision-Certificate.py`（合入 `B.5` 的 $\min(\mu-\alpha)$ 显式输出）及 `A.3` 范围声明。

### A.2 整理单一自包含可复现包

**问题**：本地 `carmichael/` 缺少主稿 `.tex/.pdf` 及 `Dot-C3-36/37/38/45` 原件（仅在 `dot_repro/` 与 `tmp/carmichael_review/` 中分散存放）。

**打包清单（放入同一发布目录，附 raw-byte `SHA256SUMS` 与运行日志）**：
- 合并主稿 `C3-Manuscript-v4.0-12-over-35.tex` 与编译后 `.pdf`（零未定义引用/交叉引用）。
- 历史/支撑研究稿：`Dot-C3-36`, `Dot-C3-37`, `Dot-C3-38`, `Dot-C3-45`, `trackA_final_report.md`（若保留 `8/23` 溯源）。
- 精确 Python 证书与对抗测试：`C3-Square-Sieve-Certificate.py`、`c3_v3_certificate.py`、`C3-Balanced-Subdivision-Certificate.py`、`test_c3_37_determinant_adversarial.py`。
- Lean 4.19.0 证书及编译回执：`C3Subdivision.lean`、`C3WingLocalization.lean`（及按需附带 `C3SquareFinal.lean` 等）。
- 复现说明 `REPRODUCE.md`（给出精确 Python / Lean 版本与单行运行命令）。

### A.3 诚实标注形式化与证书的边界（建议英文模板）

> **Verification scope.** The accompanying Python scripts and Lean 4.19.0 files verify only finite integer monomial counts, exact rational linear-programming inequalities over the polytopes $(3.1)$–$(3.2)$ and $\mathcal P$, and finite integer polynomial/congruence identities. They do **not** formalize the analytic square sieve (Appendix A), Bombieri–Weil estimates, lattice geometry, the composite-modulus determinant argument, Pila's uniform point-counting theorem, or the global theorem $C_3(X)\ll_\varepsilon X^{12/35+\varepsilon}$. All internal reviews to date are AI-assisted and do not constitute external human peer review.

### A.4 外部文献新颖性与双专家审稿计划

1. **新颖性检索**：投稿前在 **MathSciNet、zbMATH、arXiv** 系统检索 2007–2026 年三素因子 Carmichael 数上界文献，逐一核实 `8/23, 9/26, 58/169, 12/35` 相对 Heath-Brown (2007) `7/20` 是否确无更强在先结果。
2. **建议双专家分工**：
   - 解析数论专家（熟悉 Carmichael 数 / Kloosterman 和平方筛）：逐行审 Appendix A（`pr:correlation`、`eq:complete-rat`、`le:flat`、坏模数平均）及 §2–§4；
   - 丢番图几何专家（熟悉行列式方法与 Pila 定理）：逐行审 §5 复合模行列式引理、§6 常 $s$ 平面 $p$-进列变换与 Pila (1995) Theorem A 的几何可约降维处理。

---

## 二、逐行 LaTeX 精确补丁（B.1–B.7）

### B.1 `V3.0` L236（`Lemma le:line`）— 补回 $w\ne 0$ 前提

**位置**：`C3-Manuscript-v3.0-12-over-35-Companion.tex` L236。  
**问题**：前面先在 $w\ne 0$ 下定义 $D_0=(wh-vs)(wb-us)^2+aw^3$，本段直接写 `For D_0=0` 并除以 $w$，而 $w=0$ 时恒有 $D_0=0$。

**修改前**：
```latex
For \(D_0=0\), let \(e=wb-us\ne0\). Then \(e^2\mid aw^3\) up to sign. Fix \(a,k,u,w,e\). We have \(b=(us+e)/w,\ c=((w-u)s-e)/w\), and
```

**修改后（可直接替换）**：
```latex
Still assuming \(w\ne0\), suppose \(D_0=0\) and put \(e=wb-us\). Since \(D_0=e^2(wh-vs)+aw^3=0\) and \(aw^3\ne0\), we have \(e\ne0\) and \(e^2\mid aw^3\). Fix \(a,k,u,w,e\). Then \(b=(us+e)/w,\ c=((w-u)s-e)/w\), and
```

---

### B.2 `V3.0` L354 & L408 — 明确 `occupied anchor` 必须是胞格整点

**位置**：`C3-Manuscript-v3.0-12-over-35-Companion.tex` L354 与 L408。  
**问题**：$T(z)\in\mathbb{Z}[z]$ 且常数项被 $a^2$ 整除需要锚点为同一仿射胞格的整点（实点不行）。

**L354 修改前**：
```latex
Consider a retained subbox in integer lattice-basis coordinates, of side \(O(X^\lambda)\), with an occupied anchor chosen as origin.
```

**L354 修改后**：
```latex
Consider a retained subbox in integer lattice-basis coordinates, of side \(O(X^\lambda)\), and assume it contains at least one actual solution. Choose one such actual solution (in particular, an integer point of the affine residue cell) as the origin (anchor). Any integer point of the cell suffices for polynomial integrality below, since every cell point satisfies the congruence modulo \(a^2\) and the residue of \(s\bmod a\); translating by an integer lattice vector preserves \(\Z[z]\)-coefficients, divisibility of the degree-three coefficients of \(T\) by \(a\), and \(s\bmod a\).
```

**L408 修改前**：
```latex
Choose an occupied anchor in each nonempty cube and use Proposition~\ref{prop:subbox}, whose polynomial integrality and residue conditions are unaffected by this integer translation.
```

**L408 修改后**：
```latex
In each cube containing at least one actual solution, choose one such solution (an integer point of the residue cell) as anchor and apply Proposition~\ref{prop:subbox}; translating to this integer point preserves polynomial integrality of \(T\), divisibility of its cubic coefficients by \(a\), and the residue \(s\bmod a\).
```

---

### B.3 `V3.0` L383–384 — 写清常 $s$ 平面上的 $2\times 2$ 雅可比行列式 $\pm a^3$ 及 $p=2,3$

**位置**：`C3-Manuscript-v3.0-12-over-35-Companion.tex` L383。  
**问题**：完整 3D 物理映射行列式为 $\pm a^4$，而真正用于 $(b,h)$ 在模 $p$ 下线性无关的是限制到常 $s$ 平面后的 $2\times 2$ 雅可比 $\pm a^3$；同时须明示对所有素数 $p\mid s_*$（含 $p=2,3$）均成立。

**修改前**：
```latex
For any prime \(p\mid s_*\), the determinant \(\pm a^4\) of the full physical linear map is a unit modulo \(p\). The saturated plane-direction basis is a basis of the integer kernel of the nonzero \(s\)-direction row; adjoining an integer vector makes a unimodular basis. Its reduction modulo \(p\) has rank two. Indeed the map to the \(s\)-lift coordinate from the homogeneous lattice in the \((b,s,h)\) representation is onto \(\Z\), since the \(h\)-lift coefficient in the congruence is one. The primitive \(s\)-row in lattice coordinates therefore has gcd one before multiplication by \(a\), and is nonzero modulo \(p\). Its kernel in physical coordinates consists precisely of the two independent \(b,h\) directions. Thus on the plane the cubic homogeneous part of
\(F_0(x,y)=h(x,y)b(x,y)^2+a\) is nonzero modulo \(p\).
```

**修改后**：
```latex
Let \(p\mid s_*\) be any prime (including \(p=2,3\); by definition of \(s_*\), \(p\nmid a\)). In the \((b,s,h)\) representation the lift-to-physical map has the form \((\ell_b,\ell_s,\ell_h)\mapsto a(\ell_b,\ell_s,\ell_h)\) with homogeneous lattice index \(a\), so the full \(3\times3\) physical linear map from integer lattice-basis coordinates to \((b,s,h)\) has determinant \(\pm a^4\). The map from the homogeneous lattice to the \(s\)-lift coordinate \(\ell_s\) is surjective onto \(\Z\), because the congruence defining the lattice has coefficient \(1\) on the \(h\)-lift coordinate (so \(\ell_s\) may be set arbitrarily and \(\ell_h\) solved uniquely). Hence the \(s\)-direction row in lattice-basis coordinates equals \(a\,\mathbf r_s\) with a primitive vector \(\mathbf r_s\in\Z^3\). The saturated rank-two direction lattice of our constant-\(s\) plane is \(\ker_{\Z}(\mathbf r_s)\); extending a basis \((e_1,e_2)\) of it by a vector \(e_3\in\Z^3\) with \(\mathbf r_s\cdot e_3=1\) gives a unimodular basis of \(\Z^3\). In the basis \((e_1,e_2,e_3)\) the physical linear map is block triangular with bottom row \((0,0,a)\), so the restricted \(2\times2\) Jacobian to \((b,h)\) has determinant
\[
 \det\frac{\partial(b,h)}{\partial(x,y)}=\pm\frac{a^4}{a}=\pm a^3.
\]
Since \(p\nmid a\), this determinant is a unit modulo \(p\) for every prime \(p\mid s_*\), including \(p=2,3\). Consequently the homogeneous linear parts \(L_b(x,y),L_h(x,y)\) of \(b(x,y),h(x,y)\) are linearly independent over \(\F_p\). Because \(\F_p[x,y]\) is an integral domain and neither \(L_b\) nor \(L_h\) vanishes modulo \(p\) (for any characteristic \(p\ge2\)), the cubic homogeneous part \(L_h(x,y)L_b(x,y)^2\) of \(F_0(x,y)=h(x,y)b(x,y)^2+a\) is nonzero in \(\F_p[x,y]\).
```

---

### B.4 `V3.0` L368–369 — 删除不严谨的 `real irreducible factors` 旁注并补足 $H>1$

**位置**：`C3-Manuscript-v3.0-12-over-35-Companion.tex` L368。  
**问题**：$x^2+y^2=0$ 在 $\mathbb{R}$ 上不可约但在 $\mathbb{C}$ 上可约，不能直接写成“Equivalently one can apply Pila to real irreducible factors”。另外在 $Z\asymp 1$ 时 $L=1$，需取高度 $H=\max(2,\lceil C_1 L\rceil)>1$ 以字面满足 Pila (1995) Theorem A 的 $H>1$ 条件。

**修改前**：
```latex
Write \(L=X^\lambda\) and assume \(L\ge1\). For its nonlinear irreducible degree-\(d\) components, \(d\ge2\), Pila's uniform theorem \cite[Theorem A]{Pila} bounds integer points of height \(O(L)\) by \(O_\eps(L^{1+1/d+\eps})\), in particular \(O_\eps(L^{3/2+\eps})\). For a rational factor which is not absolutely irreducible, rational points lie in intersections of conjugate components of dimension at most one and bounded degree, hence cost \(O_D(L)\) by elementary dimension slicing. Equivalently one can apply Pila to real irreducible factors and separate real planes; an irrational plane with three affinely independent integer points is necessarily rational. The constants in these bounds depend on the bounded degree, not on the height of the surface coefficients.
```

**修改后**：
```latex
Write \(L=X^\lambda\ge1\), and set \(H_{\rm box}=\max(2,\lceil C_1 L\rceil)>1\), where \(C_1\) bounds the coordinate ratio in the subbox, so that every subbox point lies in \([-H_{\rm box},H_{\rm box}]^3\). Factor the auxiliary polynomial over \(\Q\). For each geometrically irreducible factor of degree \(d\ge2\), Pila's uniform theorem \cite[Theorem A]{Pila} (applied at height \(H_{\rm box}>1\)) bounds integer points in \([-H_{\rm box},H_{\rm box}]^3\) by \(O_{d,\eps}(H_{\rm box}^{1+1/d+\eps})\ll_{d,\eps} L^{3/2+\eps}\). For a \(\Q\)-irreducible factor that is not geometrically irreducible, any rational point lies on the intersection of at least two distinct \(\overline{\Q}\)-conjugate irreducible components; this intersection is a proper algebraic subset of dimension at most one and degree \(O_d(1)\), so elementary coordinate slicing yields \(O_d(L)\) integer points in the box. (In particular, an irrational plane contains at most collinear integer points, hence \(O(L)\).) The implied constants depend only on the bounded degree (and \(\eps\)), not on the coefficient height of the surface.
```

---

### B.5 `V3.0` L136 及 `c3_v3_certificate.py` — 显式输出 $\min(\mu-\alpha)$ 保证 $K_0=M/A\gg 1$

**精确 `Fraction` 实测结果（本回合独立脚本复核）**：
- 在 `(3.1)` 的 $U$-分支（$B_1,B_2,U\ge 12/35$）：$\min(\mu-\alpha) = \mathbf{2/35} > 0$；
- 在 `(3.1)` 的 $V$-分支（$B_1,B_2,V\ge 12/35$）：$\min(\mu-\alpha) = \mathbf{2/35} > 0$；
- 在五顶点多胞体 $\mathcal{P}$ 上：$\min(\mu-\alpha) = \mathbf{3/35} > 0$。

**`V3.0` L136 修改前**：
```latex
Appendix~\ref{sec:certificate} verifies on all of \((3.1)\) that \(\alpha\ge1/10\), \(\beta-\mu\le-1/35\), and \(F-E-3\alpha\le-11/40\). These ensure the hypotheses \(A\ll H\), \(P_0\le A\), and a positive-power \(A\).
```

**`V3.0` L136 修改后**：
```latex
Appendix~\ref{sec:certificate} verifies on all of \((3.1)\) that \(\alpha\ge1/10\), \(\mu-\alpha\ge2/35\) (rising to \(\mu-\alpha\ge3/35\) on \(\mathcal P\)), \(\beta-\mu\le-1/35\), and \(F-E-3\alpha\le-11/40\). These ensure positive-power \(A\), \(K_0=M/A\gg1\), \(A\ll H\), and \(P_0\le A\).
```

**`c3_v3_certificate.py` 建议新增断言（待合并 V4.0 时落盘）**：
```python
min_k_u = min(v[3] - v[0] for v in verts_31_U)
min_k_v = min(v[3] - v[0] for v in verts_31_V)
min_k_P = min(v[3] - v[0] for v in verts_P)
assert min_k_u == Fraction(2, 35) and min_k_v == Fraction(2, 35) and min_k_P == Fraction(3, 35)
print("K0=M/A margins min(mu-alpha) on (3.1)U, (3.1)V, P:", min_k_u, min_k_v, min_k_P)
```

---

### B.6 `V2.1` L138 — 补齐 `If z <= 9/26` 的显式推导（含精确线性对偶恒等式）

**位置**：`C3-Manuscript-v2.1-58-over-169.tex` L138。  
**问题**：正文只写 “If $z\le 9/26$, the table and `\eqref{eq:box}` already prove the desired estimate.”，但读者会追问：当 $U=2\alpha+2\mu/3$ 取最小时，另外两项（尤其是 $V$）为什么也 $\le 9/26$？

**两条等价且完全初等的封口写法（推荐合写进 3 行）**：
1. 直接由 `\eqref{eq:min-sum}` 与表格第 1、3 行：无条件成立 $\min(F_1,F_2,Q)\le X^{1/3}\le X^{9/26}$ 与 $\min(F_1,F_2,AM^{2/3}Q^{1/3})\le X^{9/26}$；而中间项 $\min(F_1,F_2,A^2M^{2/3}) = X^z$。故只要 $z\le 9/26$，三项之和立即 $\ll_\varepsilon X^{9/26+\varepsilon}$！
2. 精确线性对偶恒等式（本回合 `Fraction` 验证通过；若想直接排除 $V>9/26$ 亦可附注）：
   $$
   48 V = 16 \mathcal{V} - 10 B_1 - 10 B_2 + 21 U,
   $$
   其中 $\mathcal{V}=\alpha+\beta+\gamma+3\mu\le 1$。于是在 $B_1,B_2\ge 9/26,\ U\le 9/26$ 上立刻得
   $$
   V \le \frac{16 - 20(9/26) + 21(9/26)}{48} = \frac{425}{1248} < \frac{9}{26}
   $$
   （同式在 $z_0=58/169$ 与 $z_0=12/35$ 上亦分别给出 $V\le 5545/16224 < 58/169$ 与 $V\le 2987/8736 < 12/35$）。

**`V2.1` L138 修改前**：
```latex
If \(z\le9/26\), the table and \eqref{eq:box} already prove the desired estimate. Assume \(z>9/26\).
```

**`V2.1` L138 修改后**：
```latex
If \(z\le9/26\), then in \eqref{eq:min-sum} applied to \eqref{eq:box} the first and third minima are unconditionally bounded by \(X^{1/3}\) and \(X^{9/26}\) (rows 1 and 3 of the table, independently of \(z\)), while the middle minimum equals \(X^z\le X^{9/26}\); hence the box count is \(\xm X^{9/26}\). (Equivalently, if \(B_1,B_2\ge9/26\) and \(U\le9/26\), the exact identity \(48V=16\mathcal V-10B_1-10B_2+21U\) with \(\mathcal V\le1\) yields \(V\le425/1248<9/26\).) Thus we may assume \(z>9/26\).
```

---

### B.7 `V2.1` L352 & L359 — 简化无权计数界，删去突兀的 $\sqrt{hD_h}+1$

**位置**：`C3-Manuscript-v2.1-58-over-169.tex` L352 与 L359。  
**问题**：无字符计数其实有直接的初等上界 $O(A(1+C/h))$（固定 $a\sim A$，对 $s\in J_0$ 按同余类 $s\equiv f_k(a)\pmod h$ 直接数点即可），完全足以控制对角/主项，避免审稿人对突兀出现的 `AC/h + \sqrt{hD_h} + 1` 追问来源。

**L352 修改前**：
```latex
The corresponding unweighted count is \(\xm AC/h+\sqrt{hD_h}+1\).
```

**L352 修改后**：
```latex
The corresponding unweighted count is trivially \(O(A(1+C/h))\) (for each \(a\sim A\), the interval \(J_0\) of length \(O(C)\) meets at most \(O(1+C/h)\) integers in a fixed residue class modulo \(h\)).
```

**L359 修改前**：
```latex
In the unweighted case only \(w=0\) occurs in the geometric kernel, so the same grid calculation yields \(X^{o(1)}\) rather than \(X^{o(1)}L\); its zero-frequency contribution is \(O(AC/h)\).
```

**L359 修改后**：
```latex
For the unweighted count, fixing \(a\sim A\) leaves at most \(O(1+C/h)\) integers \(s\in J_0\) in the unique residue class \(s\equiv f_k(a)\pmod h\), giving \(O(A(1+C/h))\) directly.
```
*(合稿 V4.0 时请同步检查 `V2.1` 中所有引用该无权界的位置，确认 $A(1+C/h)$ 足以替代原表达式——在 $C\gg h$ 或按 $A\ll H$ 区域内对 $h$ 求和时直接核对 $O(A)$ 余项是否被既有项吸收。)*

---

## 三、本回合验算命令与执行顺序

### 3.1 `B.5` 与 `B.6` 的精确 `Fraction` 复核（已实跑 `rc=0`）

```text
lhs 48V = [48, Fraction(16, 1), Fraction(16, 1), Fraction(32, 1)]
rhs 16Y-10B1-10B2+21U = [48, 16, 16, Fraction(32, 1)]
z=9/26:   (16 - 20z + 21*9/26)/48 = 425/1248  = 0.340545 < z? True
z=58/169: (16 - 20z + 21*9/26)/48 = 5545/16224 = 0.341778 < z? True
z=12/35:  (16 - 20z + 21*9/26)/48 = 2987/8736  = 0.341918 < z? True
ALL EXACT ASSERTIONS PASSED: 48V==16Y-10B1-10B2+21U; min(mu-alpha): P=3/35, (3.1)U=2/35, (3.1)V=2/35
```

### 3.2 下一轮合并 V4.0 的 5 步执行顺序

1. **直接套用 B.1–B.7**：先在 `V2.1` 与 `V3.0` 副本上落盘全部 7 处精确补丁（含 `B.5` 的证书脚本断言）。
2. **合稿为 `C3-Manuscript-v4.0-12-over-35.tex`**：按 `A.1` 蓝图迁入 `V2.1` §8 为 Appendix A，逐一复查所有 `\ref` / `\eqref` / 符号冲突（尤其区分晶格体积参数 $P$ 与筛探针尺度 $P_0$）。
3. **重编 PDF 与复跑全部证书**：用 `pdflatex`/`xelatex` 编译零报错；重跑全部 Python 与 Lean 4.19.0 证书并检查 `B.7` 对下游引用处是否无副作用。
4. **打包 `A.2` + `A.3`**：建立统一可复现发布目录与 raw-byte `SHA256SUMS`。
5. **外部查新与双专家审稿（`A.4`）**：完成 zbMATH/MathSciNet/arXiv 查新，再送解析数论与丢番图几何专家外审。
