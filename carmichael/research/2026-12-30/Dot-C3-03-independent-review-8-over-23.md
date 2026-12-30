# C3-03｜独立审查本地 Antigravity 的三阶矩 8/23 上界

**日期：2026-12-30。结论：核心证明通过本轮独立数学审查；应继续由其他人复核及查文献，尚未正式发表。**
该候选来自用户本地 Antigravity 研究板 #34（bound3-reciprocity）与 #35 的 referee 审查，不是 Dot 自己发明。Dot 只归档独立复核证明及补正；不上传、覆盖对方原稿。公开宣称世界纪录前需进一步文献及同行验证。对比 [Heath-Brown (2007)](https://hrj.episciences.org/156) 和 [Nagaraj (2025)](https://www.sciencedirect.com/science/article/abs/pii/S0022314X24001756)。

## 1. 命题

设 \(C_3(x)\) 为 \(x\) 以下恰好三个相异素因子的 Carmichael 数计数。候选证明
\[
\boxed{C_3(x)\ll_\varepsilon x^{8/23+\varepsilon}.}
\]
其中 \(7/20-8/23=1/460>0\)。以下为根据本地审稿材料重新独立推导的证明，不诉诸任何未证分布假设、谱界、RH 或 GRH。

## 2. 两条已知计数界及新第三项

用 Korselt 参数 \(a,b,c,m,k\) 和 dyadic box \(A\le B\le C\)，\(M^3ABC\le x\)。严格正因子式与 \(\,K\ll M/A\) 见 [C3-01](Dot-C3-01-source-audit-Weil-and-rational-strips.md)。Heath-Brown 的两个初等上界为
\[
N_{\rm box}\ll_\varepsilon x^\varepsilon \min(BM,M^2A/B).
\tag{1}
\]
注意若 \(M/A\) 或 \(MA/B\) 很小，非空 box 中 k,h≥1 使这两个比值仍 \(\gg1\)，于是无隐含 +1 损失。

只使用原必要同余
\[
m\equiv-\overline a-\overline{b+c}\pmod {bc},\quad(a,bc)=(b,c)=1 .
\tag{2}
\]
令 \(Q=BC\)。若 \(M\ge Q\)，每个固定 \((a,b,c)\) 至多 \(1+M/(bc)\le2M/Q\) 个 m，所以 \(N_{\rm box}\ll MA\le x^{1/3}\)。以下设 \(M<Q\le bc\)，此时对每个固定 b,c,a 至多有一个 \(m\in[M,2M)\)。

对固定 b,c，令 \(X_{b,c}\) 为满足 (2) 的 a 的个数（忽略原来其余必要条件，仅扩大计数）。令 \(S_3=\sum_{b,c}X_{b,c}(X_{b,c}-1)(X_{b,c}-2)\)，即有序互异三元组总数。恒有 \(X\le2+[X(X-1)(X-2)]^{1/3}\)；对三元组的正数和用 Hölder 得
\[
N_{\rm box}\le \sum_{b,c}X_{b,c}\le 2Q+Q^{2/3}S_3^{1/3}.
\tag{3}
\]
若 \(S_3=0\)，直接完成 Q 分支。

## 3. 消去共同相位，模数唯一性

对属于同一 b,c 的三组互异 \((a_i,m_i)\)，置 \(q=bc\)，
\[
t_{ij}=\frac{a_i a_j(m_j-m_i)+a_i-a_j}{q}\in\mathbb Z,\qquad |t_{ij}|\le T=5A^2M/Q.
\tag{4}
\]
因为 \(a_i\ne a_j\)，若 \(m_i=m_j\) 分子不为零；否则 \(|a_ia_j(m_j-m_i)|>|a_i-a_j|\)。所以每个 t_{ij}≠0；若 T<1 无三元组。式 (4) 还直接给
\[
a_1t_{23}-a_2t_{13}+a_3t_{12}=0,\quad
t_{ij}q\equiv a_i-a_j\pmod{a_ia_j}.
\tag{5}
\]

置 \(d=(a_1,a_2,a_3)\)，\(u_i=a_i/d\)，\(d_{ij}=(u_i,u_j)\)，
\(g=(d,u_1-u_2,u_1-u_3)\)。三个 \(d_{ij}\) 两两互素，且 \(g\) 与它们都互素：任一共同素因子会整除全部 u_i，这与 gcd(u_1,u_2,u_3)=1 矛盾。
**勘误：这里绝不能说 d、g 两两互素；恰恰 g|d。审稿表有此文字错误，但本证明所需互素性只有刚列出的正确断言。** 即使 d 与某个 \(d_{ij}\) 有共同素因子也不影响下列同余模数。

从 (4)–(5) 得 dg|a_2−a_1 且 \(dgd_{ij}\mid t_{ij}\)：后一式的分子两项均被整除；q 与 a_i a_j 互素。若一组 a_i,t_{ij} 固定并有解，每个模 a_i a_j 的线性同余迫使 q 在模
\[
L=\mathrm{lcm}_{i<j}\frac{a_i a_j}{(a_i a_j,a_i-a_j)}
 = \frac{\mathrm{lcm}(a_1,a_2,a_3)}g
 = \frac{a_1a_2a_3}{d^2g d_{12}d_{13}d_{23}}
\tag{6}
\]
的**最多一个**余数类。证明模数身份：对任意素数 p，写 e_i=v_p(a_i)。两不同 e_i,e_j 的差 \(a_i-a_j\) 的 valuation 恰取较小者；若三个 e_i 不全相同，取最大与最小的一对，即得到最大指数，其他对均不能超过它。此时 v_p(g)=0，因为在 u_i 中至少一个单位、一个非单位。若 e_i 都为 e，则每对模数的 p 指数为 \(\max(e-v_p(u_i-u_j),0)\)。最大值为 \(e-v_p(g)\)，因为三对差的最小 valuation 等于前两对差的最小值。最后一式由 gcd(u_1,u_2,u_3)=1、三对 gcd 两两互素及 lcm 乘积公式得出。证明包括 p=2、全等 valuation、g=d 等边界。

## 4. 五重计数的全部交叉项

令 \(i=d_{12}, j=d_{13}, k=d_{23}\)。固定 d,g,i,j,k，依次选择
- \(a_1\)：是 dij 的倍数，数目 \(O(A/(dij))\)（这里 dij 指 d·i·j）。
- \(a_2\)：是 d·i·k 的倍数且 \(a_2\equiv a_1\pmod{dg}\)。因 g 与 i,k 互素，容许数 \(O(1+A/(dgik))\)。
- \(t_{13},t_{23}\)：非零，分别为 dgj,dgk 的倍数，数目 \(O(T/(dgj)),O(T/(dgk))\)，**无 +1**。
- \(a_3,t_{12}\)：恒等式给 \(a_3t_{12}=a_2t_{13}-a_1t_{23}\ne0\)。RHS 是 \(O(AT)=x^{O(1)}\) 的非零整数，所以选正因子即可，至多 \(O_\varepsilon(x^\varepsilon)\) 个。
- q：位于 \([Q,4Q)\)，式 (6) 给 \(O(1+Q d^2gijk/A^3)\) 个；b,c 从 q 的有序因子确定，至多 \(\tau(q)\ll_\varepsilon x^\varepsilon\)。m_i 在 (2) 中唯一，故无重复解的漏因子。

因此
\[
\begin{aligned}
S_3\ll_\varepsilon x^\varepsilon
\sum_{d,g,i,j,k}
\frac A{dij}\left(1+\frac A{dgik}\right)
\frac{T^2}{d^2g^2jk}
\left(1+\frac{Qd^2gijk}{A^3}\right).
\end{aligned}
\tag{7}
\]
这里求和只保留必要约束 \(dij<2A,dik<2A,djk<2A,g\le d\)，其余可放宽。展开四项：
\[
\frac{AT^2}{d^3g^2ij^2k},
\quad\frac{A^2T^2}{d^4g^3 i^2j^2k^2},
\quad\frac{QT^2}{A^2 dgj},
\quad\frac{QT^2}{A d^2g^2ijk}.
\]
第一项 O(AT² log²(2A))，第二项 O(A²T²)，第四项 O(QT²/A·log³(2A))，均直接用正整数调和和/收敛幂和。第三项没有 i,k 的倒数，必须保留 \(ik<2A/d\)：对 i,k 求和 \(O((A/d)\log(2A))\)，再对 d,g,j 求和为 \(O(A\log^3(2A))\)；其贡献 O(QT²/A·log³(2A))。因此
\[
S_3\ll_\varepsilon x^\varepsilon(A^2T^2+QT^2/A)
\ll_\varepsilon x^\varepsilon(A^6M^2Q^{-2}+A^3M^2Q^{-1}).
\tag{8}
\]
将其代入 (3) 即
\[
N_{\rm box}\ll_\varepsilon x^\varepsilon(BC+A^2M^{2/3}+AM^{2/3}(BC)^{1/3}).
\tag{9}
\]
这个界完全由初等余数和整除计数得到，不引用外部 Kloosterman 估计。

## 5. 精确全局指数

结合 (1)，按 (9) 中支配项取加权几何平均：
- BC：权 \(1/3,1/3,1/3\)，给 \(A^{1/3}B^{1/3}C^{1/3}M\le x^{1/3}\)。
- \(A^2M^{2/3}\)：权 \(18/23,2/23,3/23\)，给 \((ABCM^3)^{8/23}(B/C)^{8/23}\le x^{8/23}\)。
- \(AM^{2/3}(BC)^{1/3}\)：权 \(17/26,3/26,6/26\)，给 \((ABCM^3)^{9/26}(B/C)^{7/26}\le x^{9/26}\)。

\(9/26<8/23\)，所以任意 box 的计数为 \(O_\varepsilon(x^{8/23+\varepsilon})\)。对多对数个 dyadic boxes，把 log powers 吸收，并调整 ε。结论成立。

## 6. 独立有限检验和需要补充的审稿

Dot 对所有 \(1\le a_1<a_2<a_3\le70\) 的 **54,740** 个三元组逐项用精确 BigInt 复算式 (6) 的两个表达式及所需互素性，全部通过。其间 1,021 例 d,g 不互素，具体指出 referee 表格那句话错误；但 (7) 的计数不使用它。特别强调：这些有限检验不是一般性数学证明，一般证明见 §3–5。

下一阶瓶颈在 9 式的 \(A^2 M^{2/3}\) 项，极值指数 \((\alpha,\beta,\gamma,\mu)=(5/46,7/46,7/46,9/46)\)。在这里 q∼x^{14/46}、一般 L∼A³∼x^{15/46}，即 (7) 中 \(1+Q/L\) 的 **1** 不能直接去掉。若要把指数进一步降到 9/26，须证明某种真正的额外密度/余数约束，而不是把这个 1 改成 Q/L。现有结果需要对方完整正式归档、独立交叉审稿及检索文献优先权；论文本身应保留对方的署名与研究贡献。
