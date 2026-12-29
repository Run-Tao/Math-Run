# 第九轮最终独立复核：粗数预测器 Q、局部估值谱与近正交最优性

2026-12-29。核查 alt 的 local-spectrum-and-rough-projection.zh.md、root 的 local-valuation-spectrum.md 和 rough-predictor-optimality.md。结论：新增数学论证全部通过，真实粗数预测器确实降低平方能量；局部精确投影与 reflected near-orthogonality 的适用条件必须保留。不是 Goldbach 的证明。无发表优先权主张。

## 1. 更大的 subpower B、Bonferroni 与精度：通过

写 $L_0=\log X,\ \ell=\log\log X,\ B=\lfloor\exp(L_0/\ell^2)\rfloor$，$u=\prod_{p\le B}(1-1/p)$，$Q(n)=u^{-1}1_{B\text{-rough}}(n)$；域 $I=\{2,\dots,X-2\}$ 对 $Jn=X-n$ 不变。令 $G=X\mathfrak S(X)$。筛位的主概率 $0\le g_p\le2/p$，$\sum g_p=O(\ell)$，选 M≈C_A ℓ。Bonferroni 两相邻级差 $e_{M+1}\le(e\sum g_p/(M+1))^{M+1}$；C_A 足够大可使误差 $O_A(e^{-A\ell})=O_A(\log^{-A}X)$，即使筛 prime 集本身随 X 变化。与早一步 B=e^{ℓ³} 的证明不同，这里 M 的常数须按精度调大，不能仅取 M=ℓ 不核算比率。所有纳入的 squarefree d≤$B^{M+1}=\exp(O_A(L_0/\ell))=X^{o(1)}$，CRT 余项求和 ≤$B^{M+1}2^{M+1}=X^{o(1)}$。这确保普通 BV 能用于全部模数而非额外分布猜想；$u^{-1}\asymp\log B\le \log X$，每个由其引入的有限对数损失可提前增加 A 吸收。

单 rough count $Xu+O_A(X/\log^A X)$，故 $\|Q\|²=X/u+O_A(X/\log^A X)$；普通 $\langle Q,\Lambda\rangle=u^{-1}\sum_{p^k\in I,\ p>B}\log p$，由经典 PNT 零点自由区域且删基素数≤B 的全幂总权≤$B\log X=X^{o(1)}$，得到同一主项及任意 log 精度。真 large-prime $V$ 替代 $\Lambda$ 也同样，因为严格幂权 sparse。

rough–rough 计数局部根数 $\rho_p=1$ 若 p|X，否则2（X偶排除全禁）。以 $u^{-2}$ 加权后主项 $X\mathfrak S_B(X)$。对 p>B 且 p∤X，log tail $O(\sum_{n>B}n^{-2})=O(1/B)$；对 p>B 且 p|X，$\#\{p\mid X,p>B\}\le L_0/\log B$，log tail $O(L_0/(B\log B))$。因 $\log B\gg\ell$，合计胜任意固定 log^-A；$\mathfrak S(X)\ll\ell$ 亦可吸收。因此 $[Q,Q]_X=G+O_A(X\log^{-A}X)$。

rough–prime：若 prime m>B 且 p|X，则 m≡X mod p 不可能，故对 n=X−m 坏事件密度 0；p∤X 时 reduced AP 内对应 $g_p=1/(p-1)$。多个不同 p 的主密度由 $\varphi(d)^{-1}$ 精确乘性；非既约 d 真 m>B 根本无解，先剔除才可用 BV。模 d 全 subpower，普通 BV 余项和可任意 log 精度；逐 d 的 prime-only 与 endpoint 余项≤$B\log X+O(\sqrt X\log^3 X)$，乘 d 数及有限权仍 $X^{1/2+o(1)}$。主项除 u 的局部因子 p|X 时 p/(p−1)、p∤X 时 p(p−2)/(p−1)²，恰同 $\mathfrak S_B$。故 $[Q,\Lambda]_X=G+O_A$. 以上误差一律指绝对 $O_A(X/\log^A X)$，不宣称逐个细分类的相对精度。

一般 $\log B/\ell\to\infty,\ \log B=o(L_0/\ell)$ 也满足这两条件：截断奇异尾胜任意 log 幂且 M·log B=o(L_0)。不能把同一任意 A 的保证推到 $\log B$ 与 $L_0/\ell$ 同阶、C_A 任意大的边界。

## 2. 真 R 的反射能量与符号预算：通过

设 $R=\Lambda-Q$，$f_e=(f+Jf)/2,\ f_o=(f-Jf)/2$，以第1节四个主项展开正交分量：
$$
\|R_o\|²=\|\Lambda_o\|²-\frac{X}{2u}+\frac G2+O_A(X/\log^A X),\quad
\|R_e\|²=\|\Lambda_e\|²-\frac{X}{2u}-\frac G2+O_A(X/\log^A X).
$$
$u^{-1}\sim e^\gamma \log B,\ G\ll X\ell=o(X/u)$，所以两个能量确实下降约 $e^\gamma X\log X/(2\ell²)$，是对旧 P_B 截断的正向改进（Q 不在 $P(p)=0$ 大素数家族）。剩余奇/偶能量仍是 X logX 量级；如欲断言 $\|\Lambda_o\|²\sim X\log X/2$，另使用经典 Goldbach 上界 sieve，与第10报告相同。

除 sparse 的严格素数幂及 p≤B^C 真素数（固定 C>e^γ）外，非 rough 合数 R=0 精确；rough 非幂合数 R=−1/u；真素数 p>B^C 则 R=log p−1/u>0。选 B^C 阈值严格必要，因为 p>B 本身不足保证正号。所删点≤$B^C+O(\sqrt X\log X)$，两端权均 O(logX)，故反射误差任何 log 幂可忽略。

用 $C_{RR}=u²G+O_A,\ W_{RP}=uG+O_A$ 表示 rough 两端个数与 rough–prime 的真 prime log 加权；无权 rough–prime 个数 $C_{RP}\ll uG/\log X+O(\sqrt X)$（分 prime≤√X 少数及其余每项 log≥.5 logX），所以 $u^{-2}C_{RP}\ll G/(u\log X)+o(G)=o(G)$。上界 sieve 对真实 ordered prime pair 个数 $C_{PP}\ll G/\log²X$，故乘或改掉常量预测权 $u^{-1}$ 的误差≤$O(G/(u\log X))=o(G)$。由 rough–rough 排除至少一侧真素数与 sparse 幂，及 rough–prime 排除真 prime–prime 后再扣预测常量，得到
$$
[R_-,R_-]=G+o(G),\quad
[R_-,R_+]=G+o(G),\quad
[R_+,R_+]=R_{\rm true}(X)+o(G).
$$
三式符号准确，均从已有粗数、单素数主项和**上界** sieve 得出。最后一式没有对 $R_{\rm true}$ 作预测正主项；合计 $[R,R]=R_{\rm true}-G+o(G)$，不可能把前三式都默认为 G。真正缺失项依旧是纯真素数对。

## 3. p-local 估值核与 bit tensor：通过

固定 $p,v=v_p(X)$，$i=v_p(n),j=v_p(X-n)$。Haar 概率（可用有限模 $p^{\max(i,j)+1}$ 直接计数）：
- i<j 且 i=v，质量 $(1-1/p)p^{-j}$；反向对称。
- i=j<v，质量 $(1-1/p)p^{-i}$。
- i=j=v，质量 $(1-2/p)p^{-v}$。
- 其余0。
不同估值的较小者必须 v；等值低于 v 时对边自为 unit；等值 v 时 leading residue 排两个根。边际 $\pi_i=(1-1/p)p^{-i}$，$\omega$ 对称。条件于另一侧 valuation=0 的局部比 $\omega_v(i,0)/\pi_0$ 分别：i=0,p|X 得1；i=0,p∤X 得 (p−2)/(p−1)；i>0,p∤X 得 p^{-i}；其余0。与真正 prime–mixed 的 AP 主因子相容，但不是证明 prime 两端独立。

$K_v(i,j)=\omega_v(i,j)/\pi_i$ 在 $\ell²(\pi)$ 自伴 stochastic。每个 i<v 独自吸收，余尾质量 p^{-v}；平移 v 后条件分布几何不变，尾核归约至 v=0。对组 {0},{positive} 常值空间矩阵
$$
\begin{pmatrix}(p-2)/(p-1)&1/(p-1)\\1&0\end{pmatrix}
$$
谱 1 与 −1/(p−1)；正尾零条件均值、0 位零的补空间被 K annihilate，谱0。整体 1 重数 v+1，负特征重数1，余尾零。特别 p=2 时 full-valuation 尾负特征 −1，不能偷用 odd-bit 负特征界作为 full valuation 的界。

bit $I_p=1_{p\mid n}$ 标准变量 $X_p=(pI_p-1)/\sqrt{p-1}$，均值0、方差1；反射局部特征 $\lambda_p=1$ 若 p|X（两 bit 相同），否则 $-1/(p-1)$（无同时1）。不同素数的联合模型由 CRT 乘积，对任意实 bit 函数 f,g 的真 local 概率 Fourier expansion，
$$
E[f(n)g(X-n)]=\sum_S\widehat f(S)\widehat g(S)\prod_{p\in S}\lambda_p.
$$
交叉 S≠T 有某 p 仅一侧非平凡、均值0。对偶数 X，bit λ_2=1，不贡献负谱；非平凡负值绝对≤1/(p0−1)≤1/2，p0=最小不整除 X 的筛 prime（若无，所有谱均1）。在只含 X 因子 bit 的投影 f0 上各模式1，从而 $E[f(n)f(X-n)]\ge\|f_0\|²-(\|f\|²-\|f_0\|²)/(p0-1)$；固定 odd 切片同理，均值/方差须取条件空间。根稿较弱 $(Ef)^2-\tfrac12\operatorname{Var}f$ 正确。P_B 的 coefficient 对 r=∏S p 直接从 $I_p=(1+\sqrt{p-1}X_p)/p$ 展开，恰为
$$
-\frac{\mu(r)\sqrt{\varphi(r)}}r\sum_{a\le B/r,(a,r)=1}\frac{\mu(a)\log(ra)}a.
$$
乘 eigen 后平方权的乘积 $\varphi(r)\prod\lambda_p=\prod_{p|r}(p1_{p|X}-1)=h_X(r)$，与早先 gcd 主项吻合。Q 的 bit product $\prod_{p\le B}(1-X_p/\sqrt{p-1})$，因此 Q*Q 模型精确 $\mathfrak S_B$、普通 norm 模型 $u^{-1}$。这些是**局部模型**的 exact 谱，不等于在长于 X 的巨大 primorial 周期上均匀平均真实有限区间；只有已经证明的 Bonferroni/CRT/BV 范围可把相应测试转移到实际整数。

独立重跑 root 的 exact rational certificate（只跳过写文件的末行）：2,208 valuation pairs、180 Walsh examples、120 odd lower-bound cases，全部断言通过，exit 0。独立重跑 alt rough-spectrum-experiment.py（PYTHONDONTWRITEBYTECODE=1）：4,096 exact tensor eigenfunction checks 通过；X=10,000;65,536;262,144;1,000,000 四个 finite odd energy changes 为约 −9447,−76410,−394144,−1275497，代码内 projection 与奇能量恒等断言通过。有限使用 proxy 小 B ，不替代渐近证明，更不意味着 Goldbach 点态正性。

## 4. Exact ordinary local predictor 与 reflected near-orthogonality：通过

对任意 interval J⊂I，$V(n)=\log n\,1_{\text{prime}>B}$ 真正只在全部 small-prime valuation=0 的 rough 类上非零。对全 bit 或全 valuation 向量的所有（可依赖 X 的）class-constant F，逐类有限 ordinary least-squares 最优化，非 rough 类取0，rough 类取样本平均
$$
c_J={\sum_{p\in J,\ p>B}\log p\over\#\{n\in J:\,n\ {\rm rough}\}}.
$$
因此 exact 最优 predictor 与剩余能量如原式，若类空令投影0。任何非线性合成相同或更少 feature 也不可能降低此最小残差。此 exact 公式针对 **V** 而非含小素数/幂的全 Λ；后者可有 sparse 额外能量。J 长度占 X 固定正比例时，任意精度 PNT 和 uniform interval Bonferroni 给 $c_J=u^{-1}+O_A(\log^{-A}X)$，粗数 predictor 渐近达最优。这一普通投影的 exact 结论与下面有增长约束的 reflected 近最优须分开。

设 $a(n)=\prod_{p\le B}p^{v_p(n)}$，任意 $T(n)=h_X(a(n))$，$|h_X(a)|\le(\log X)^D\tau(a)^k$ 固定 D,k≥0，h 可随 X 变。欲证 $(V-Q,T)$ 普通和反射两个内积均 $O_{A,D,k}(X/\log^A X)$。先用 $A_0=B^{C_A\ell}=X^{o(1)}$ 删大 a：$\delta=1/\log B$，$\sum_{p\le B}p^{-1+\delta}\le e\sum1/p$，Euler 积 $\sum_{a\ {\rm smooth}}\tau(a)^{2k}/a^{1-\delta}\ll_k(\log B)^{C_k}$。故
$$
\sum_{a(n)>A_0}|T(n)|²\ll X(\log X)^{2D+C_k-C_A}.
$$
与 V,Q 的 $\|\,\|²\ll X\log X$ Cauchy，择 C_A>2A+2D+C_k+3 足够。所有模数 a d 仍 subpower。

每个 a≤A0，n=ab，其中 b rough（此处包含 b=1；T 是任意小因子函数，不需要删完全 smooth）。若 gcd(a,X)>1，则对端 m=X−ab 含 p≤B，所以 Q(m)=V(m)=0，精确零。既约 a 的 rough–Q 主项是 $X/(a u)\prod_{p\le B}(1-\rho_a(p)/p)$：$\rho_a(p)=1$ 当 p|a 或 p|X，否则2；b 的区间长 X/a+O(1)，不交/重根局部皆处理正确。prime–V 主项按已复核的11：
$$
\frac{X}{\varphi(a)}\prod_{p\le B}(1-g_a(p)),\quad
g_a(p)=0\ (p|X),\ 1/p\ (p|a),\ 1/(p-1)\ (p\nmid aX).
$$
两个主项**逐素数相同**：p|X，a 不含 p，Q 因子除 u 后 1、V 因子1；p|a，Q 因子1，而 $\varphi(a)$ 的 a/φ(a) 修正 ×(1−1/p) 亦1；剩余 p∤aX，两边 (p−2)/(p−1)。不是误用 true prime 的条件 Haar 模型，而是直接比 CRT/BV 算出的因子。

加权误差：Bonferroni 两级相对模型余项乘 $\sum|h(a)|/a$ 或 /φ(a)，相应正 Euler product $\ll(\log X)^{D+C_k}$，可选提前更强精度。rough CRT 加性误差累计 $A_0 X^{o(1)}\sup|h|=X^{o(1)}$。prime BV 的 q=ad 亚幂，系数多重性 ≤$(\log X)^D\tau(q)^{k+1}$。Cauchy–Schwarz 与
$$
E(q)\ll X\tau(q)\log X/q,\quad
\sum_{q\le Q_0}\frac{\tau(q)^j}{q}\ll_j(\log X)^{C_j}
$$
（直接正 Euler 积 local 1+O_j(1/p) 或原稿 Rankin）给第二矩 $O(X\log^C X)$、第一项普通 BV 可任意 log 幂。故**聚合** BV 误差任意精度，并未宣称逐个 a 相对均匀。删 m≤B、严格幂、I 端点每 (a,d)≤$X^{1/2+o(1)}$，参数对及权均 subpower，合计仍幂节省。于是反射 $(V-Q,T)$ 对任何上述 h_X 同时近零；普通 $(V-Q,T)=h_X(1)\sum(V-Q)$，PNT 与单 rough 计数即可。把 V 改为 Λ 时新异常 support $X^{1/2+o(1)}$，T sup $X^{o(1)}$，仍可忽略。这也允许任意受控增长的 N-dependent core 子类指示，但不包括任意针对真实 prime pair 的非局部函数。

因此 $R=\Lambda-Q$ 与 T 的奇、偶投影各近正交，$(R_o,T_o)=(\langle R,T\rangle-[R,T])/2$、偶为加号，两者皆 $O_A(X/\log^A X)$。将预测器改为 Q+T 后，
$$
\|(\Lambda-Q-T)_{o/e}\|²=\|R_{o/e}\|²+\|T_{o/e}\|²+O_A(X/\log^A X).
$$
确实近乎同时最小化两个非负平方能量于固定增长类，不能进一步通过任意此类 feature 增量大量削弱奇能量。但 signed 差两能量可因增量而改变；这不是 signed convolution 的极值定理，更不限制真实使用素数、全尺度、非局部信息的新方法。

## 5. 嵌套 B 的能量增量：通过

令 B1<B2，$\log B_1/\ell\to\infty$ 且 $\log B_2=o(\log X/\ell)$，$u_i,Q_i$ 按同一定义。B2-rough⊂B1-rough，故普通 $\langle Q_1,Q_2\rangle=X/u_1+O_A$；反射 p≤B1 双 rough，B1<p≤B2 只约束一端，local product 正好在乘 $u_1^{-1}u_2^{-1}$ 后为 $\mathfrak S_{B_1}$，所以 $[Q_1,Q_2]=G+O_A$。令 $D=Q_2-Q_1$，则
$$
\|D\|²=X(u_2^{-1}-u_1^{-1})+O_A,\ \langle D,Q_1\rangle=O_A,\ 
[D,D]=[D,Q_1]=O_A,\ 
\|D_e\|²=\|D_o\|²+O_A=\tfrac X2(u_2^{-1}-u_1^{-1})+O_A.
$$
$\Lambda-Q_2$ 在普通和反射内积上均与 D 近正交（真实 Λ 的两个混合式与 Q2 的式子逐项取消）。因此提升 B 的预测能量增量真实有效；若 B1,B2 极接近，不对微小主差宣称相对精度。结论仍无新的反射主项，无法把已知局部信息积分成真 prime–prime 正性。

## 6. 最终审稿意见

这组定理为真正的数学正向进展（Q 的能量最优、局部乃至任意受控核函数近正交、简化剩余符号）。仍是经典 Bonferroni/CRT/BV 和有限 Hilbert-space 投影在具体研究中的组合，不声称其首创或必有发表价值。保留真实的 prime–prime convolution $R_{\rm true}$ 为未知项；它不能由所有可计算的 mixed/smooth/rough 局部主项替代。三份稿通过，至此封存。

