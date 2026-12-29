# 发表价值评估与查新范围（截至 2026-12-29）

## 结论先行

若目的是**形成一篇真正有独立数学内容的论文**，现有三条路线按当前可用证明、非平凡技术和与既有研究的区别，我建议：

1. **真实 β 的 curved-Farey 小弧转移／径向零点分析**：最优先。保留 U16、真实 N 变化的 MS1、低径全角算子，集中在弯曲窗的非线性定量传递；这是最可能形成专业解析数论文章的核心，但有 2026 年极接近的直接前例，必须做精确对比。
2. **亚幂粗数模型的任意 smooth-core 反射近正交及混合子类**：次优先，已有完整可证明的精细结论，适合独立短文或第一条的辅助部分。Q 本身就是既有 Cramér–Granville approximant；Bonferroni、CRT、BV 和普通投影本身也早已存在，不可单凭换用 Q 宣称创新。
3. **唯一偶锚的 odd-power 非负锥距离／RR exact target**：目前适合作为方法性附录或新研究方向。相位检索的已知参考恢复不是新原理；当前没有独立提供误差很小的真实 ζ 数据，也没有距离统一为正的定理。若今后能证实这种数据来源，潜力可超过第2条。

这是发表潜力排序，并非断言某刊会接受；本轮只做有针对性的查新，**不能证明“文献从未出现”**。14轮已审的结果没有证明 Goldbach。建议先选一个主定理，写与最接近文献的逐式比较，并找未被已有工作覆盖的加强结论；Lean 验证与数值复现是支持材料，不可替代新定理。

## 1. 真实 β 转移：已有前例究竟覆盖什么

已确认的原始文献：

- A. Languasco、A. Zaccagnini，*A Cesàro average of Goldbach numbers*，Forum Math. 27 (2015)，1945–1960，[arXiv:1206.0251](https://arxiv.org/abs/1206.0251)，[DOI 10.1515/forum-2012-0100](https://doi.org/10.1515/forum-2012-0100)。其 Cesàro 公式早已含真实 ζ 零点对与 Gamma 比值；从 Stirling 提取的非线性相位属于已有核的渐近，并非首次发现。
- M. Cantarini、A. Gambini、A. Zaccagnini，*Laplace convolutions of weighted averages of arithmetical functions*，[arXiv:2401.07531v2](https://arxiv.org/html/2401.07531v2)。直接研究一般光滑权与求和函数的 Laplace 卷积，允许分布观点；Theorem 7／Remark 9 的双零点项含 $\Gamma(\rho_1)\Gamma(\rho_2)/\Gamma(\rho_1+\rho_2)$ 与权的 Mellin 积分。故“分布卷积、光滑局部权、裸 Beta 核”不能独立充当创新点。普通定理的权导数误差未直接替代我们随 N 缩放并振荡、剔除 Farey 孔后的逐点控制，须比具体尺度。
- A. Brüdern、J. Kaczorowski、A. Perelli 的 Cesàro 推进被上述 2024 原文明确引用（一般 k>0）；不再以 Cesàro 限制 k>1 当空白。D. Goldston、A. I. Suriajaya，*On an average Goldbach representation formula of Fujii*，Nagoya Math. J. 250 (2023)，511–532，[DOI 10.1017/nmj.2022.44](https://doi.org/10.1017/nmj.2022.44)，研究平均 Goldbach 与 ζ 零点的不假设 RH 表达。
- J. Pintz，*A new explicit formula … I*，Acta Arith. 210 (2023)，[DOI 10.4064/aa220728-31-3](https://doi.org/10.4064/aa220728-31-3)，[arXiv:1804.05561](https://arxiv.org/abs/1804.05561)；其 II [arXiv:1804.09084v2](https://arxiv.org/abs/1804.09084v2)。早已把实际主弧与 Dirichlet 广义异常零点、真实 Goldbach 例外集相联系（II 得 X^0.72）。零点分布不能自动控制逐点小弧负尾。
- **最接近的直接前例**：G. Bhowmik、L. Grimmelt，*The exceptional set of the Goldbach problem*，[arXiv:2607.27282v2](https://arxiv.org/html/2607.27282v2)，Analysis Mathematica (2026)，[DOI 10.1007/s10476-026-00191-z](https://doi.org/10.1007/s10476-026-00191-z)，§7 特别是 Lemmas 7.2、7.3、7.6 和 Proposition 7.5 (7.17)。其 2026 年公式保留真实 Dirichlet 零点，使用平滑主弧及角/径向分部积分。这个已发表近邻使“首次平滑全零点＋均方、真实 β、角径分类”均不能成为泛泛原创声明。

### Bhowmik–Grimmelt §7 与本夜 U16／MS1 的精确区别

| 比较项 | Bhowmik–Grimmelt（7.17）／Lemma 7.6 | 本夜 U16／high-radial MS1／low-radial R1 |
|---|---|---|
| 真实对象 | 光滑加数权 $r_\phi(N)$，加数在中段；全 primitive Dirichlet 零点组合及特征、Gauss 权 | **同号 ζ 零点**真实 β 的带窗 Beta/Gamma 有符号和；U16 对照经典加法小弧，MS1 再乘固定高径窗 $f$ |
| 弧的角色 | 平滑**主弧**使完整加权 Goldbach 减它的零点表达之后，有一个均方误差；主项及两种零点项均显式 | **小弧**有理频率孔，$1-P_N$；不是无条件主弧奇异主项提取，更不是 Goldbach 例外集 |
| 窗与局部尺度 | $\phi$ 支撑 (1/5,4/5)；Ramanujan 平滑权 $b_R$，每模尺度 $T_q=\eta Xq/R$，$\eta=R^{-1/4}$，$R=X^\vartheta$ | 固定 cardinal $W_0$，高度 $S/N$ 上同一孔宽 $\eta_N=cN^{-\tau}$，$Q_N=N^a$；实际物理变量通过 $u=N\log(1+t/N)$ 非线性变换，随 N 改变 |
| 角/径向 | Lemma 7.6 使用 weighted Beta；异号角向非驻相、同号在总和径向作非驻相，得到快速衰减 | U16 用真实实部 $e^{du/N}$；异号由原点真孔和 Gamma 衰减排除；R1 在低总高度全角保留角群，R2 用离散 Fourier/Schur Gram 振荡算子，部分区间乘零密度 |
| 点态或均方 | Proposition 7.5 (7.17) 作者结论 $\sum_{N\le X}|r_\phi-N\mathfrak S-\mathcal M-\mathcal Z|^2\ll (X^{3-\vartheta}+X^{13/5})\log^5 X$，$\vartheta<4/9$ | U16 点态比较误差 $O_\epsilon((1+Q^2)\eta^{-1}\log N+\eta^{-2}\log^2N+N^{77/130+\epsilon})$；$Q=N^{1/6},\eta=N^{-5/12}$ 得 $O(N^{5/6}\log^2N)$。MS1 $\sum_{X\le N\le2X}|Z_f(N)|^2\ll X^{3-a+\epsilon}$，$0<a<1/4,\ 2a\le\tau<1/2$；R1 $|Z_T|\ll N^{17/30+\epsilon}\sqrt T$（指定低高度段） |
| 依赖假设 | §7 实际 β、显式公式、Vaughan+Parseval，所列 MS 近似不以 RH/GRH 为前提；真正 Goldbach 下界仍未由它推出 | 这些转移与各带谱界亦无需 RH/GRH；原 (15) 用真正主弧提取时仍保留其条件；MS1 不覆盖自然尖锐端点 |
| 原创风险 | 已有光滑全零点、实 β、权 Beta、均方、同异号非驻相技术 | 候选真正区别是 **弯曲物理窗的全阶 Taylor（精确真实 β）、非线性孔符号、共同 S_X 下随真实 N 的 Farey 前缀与 η-FTC 控制以及指定低径未加权 ζ Beta 算子**；需证明这在前例权和参数中不只是变量替换 |

Bhowmik–Grimmelt 的 Lemma 4.2 已直接以 Vaughan pointwise + Parseval 取得普通小弧平方平均。故 MS1 的最后 Vaughan 步是既有方法；若写论文，技术主轴必须是**从实际 ζ 带谱到该普通弧的精确转移及曲率项处置**，不能只展示一个 exponent 或使用「高径」换名。在典型 Bhowmik–Grimmelt 的中段加数截断中端点被 φ 排除，本夜全加数卷积的端点处理可补充真正区别，但还不是已证明的新颖性。

近期实际例外集比较也须诚实。Zhao [arXiv:2511.05631v2](https://arxiv.org/abs/2511.05631v2) 摘要声称 $E(X)=O(X^{7/10})$；Pintz–Althöfer [arXiv:2610.15559](https://arxiv.org/abs/2610.15559) 在固定 Dirichlet 零点自由半平面输入下声称 $E(X)\ll_\epsilon X^{7/12+\epsilon}$，更强的零点实部假设给进一步指数。这里引用的是作者的定理陈述，未全面审查其长证明。不同于本夜 $Z_f$ 的 N 级异常个数 $O(X^{3/4+\delta})$，两篇是**真正的 Goldbach 例外集**，其数值不能混成排名。较近期 Zhang 的 [11/20 preprint](https://doi.org/10.5281/zenodo.23396431) 明示使用 $H_{7/8}$，本次未审该证明，不能据此宣称今日无条件最佳指数。

**首选下一条新定理（尚未证明）**：在自然端点 $Q=\lfloor c_1N^{1/4}\rfloor,\eta=c_2N^{-1/2}$、孔互离、全真实 β 的原 $Z_f$ 上，不靠趋边 κ→0，直接建立
$$
\sum_{X\le N\le2X}|Z_f(N)|^2\ll_\epsilon X^{11/4+\epsilon}.
$$
务必同时保留真实 N-dependent curvature；此时 Taylor 小参数 $(N\eta^2)^{-1}\asymp1$，不能沿用当前截断小参数证明，需新的 exact nonlinear symbol/Fourier integral 控制。更有价值的加强是把它推广到适当 full-radial family 或证明严格带符号的低/中径一致幂节省（而非只取绝对或 L²）。这样的实际弯曲窗定理方可能成为不同于已有主弧平滑近似的独立分析结果。否则可撰写为一个严谨的技术比较短文，投稿前还需专业同行查新。

## 2. 亚幂 Q：它不是新的 predictor

- B. Green、T. Tao 的 W-trick（如 *The primes contain arbitrarily long arithmetic progressions*，[arXiv:math/0404188](https://arxiv.org/abs/math/0404188)）早已使用小因子条件及 φ(W)/W 归一。
- T. Tao、J. Teräväinen，*Quantitative bounds for Gowers uniformity of the Möbius and von Mangoldt functions*，JEMS 27 (2025)，1321–1384，[DOI 10.4171/JEMS/1404](https://doi.org/10.4171/JEMS/1404)，[arXiv:2107.02158v4](https://arxiv.org/html/2107.02158v4)。在 §1 明确定义的 $\Lambda_{\mathrm{Cramér},w}=P(w)/\varphi(P(w))\,1_{(n,P(w))=1}$ 与本夜 Q **完全相同**（≤/＜端点约定无本质区别）。Theorem 1.4 是量化高阶 U^k；Prop.1.2 嵌套 Cramér 模型 Gowers stability；Prop.5.2 用基本引理、CRT 做线性形式局部乘积精度。原文 Q 门槛 $\exp(\log^{1/10}N)$，Prop.5.2 的非比例线性部分限制不直接覆盖固定 N 的两反射形式 n、N−n；不由其定理推出 Goldbach。本夜较大 $B=\exp(\log N/(\log\log N)^2)$ 的 arbitrary h 反射任务仍有明确的不同要求，但**选择该相同模型不是创新**。
- *Pointwise convergence of bilinear polynomial averages over the primes*，[DOI 10.1017/etds.2025.10202](https://doi.org/10.1017/etds.2025.10202)，§4.1 Lemma 4.2 已明确把 Cramér 模型以筛权逼近，精度按 $\exp(-\log y/\log w)$，即使 w 远大于 log N；使用小素数基本引理或截断 inclusion–exclusion 是标准技术。
- D. Goldston、C. Yıldırım，[Higher correlations of divisor sums related to primes I](https://arxiv.org/abs/math/0111212)、[II](https://arxiv.org/abs/math/0412366) 已研究截断 Λ 型除数和、真实 Λ 混合相关；Coppola–Laporta，[arXiv:1003.0302v2](https://arxiv.org/abs/1003.0302v2)，Moscow J. Comb. Number Theory 6 (2016), 3–24，已有跨传统平方根范围的 sieve-function Kloosterman 双线性相关。Selberg 型最小平方范数近似思想也非新。
- [Terence Tao, A general parity problem obstruction (2014)](https://terrytao.wordpress.com/2014/11/21/a-general-parity-problem-obstruction/) 是作者本人讨论，明确包含 n,N−n 的偶 Goldbach 线性形式。此处不宜宣称本夜是首个 sieve parity 障碍。

本夜尚值得进一步查新的是：完整 small-prime valuation 的任意受控增长 $h_N(a(n))$（依赖 N），能够统一用 log^-A 精度比较真正反射/普通内积与 Q；明确的 exact finite L² 投影及反射奇偶近最优；以及 arbitrary $(a,c)$ mixed core 子类的局部密度模型。其中逐类 CRT、聚合加权 BV 是标准技术组合；目前未找到完全同样的 theorem statement，但没有穷尽文献。

**下一条更强定理（尚未证明）**：在保持亚幂 B 的同时，将反射近正交扩至额外的增长模数/非本地测试，并明确以 q 的小素因子条件修正 Cramér 权。例如证明对任意固定 κ>0 的适当 moduli q≤N^κ 及其 reduced classes，**平均于 q 的**双极性近正交误差仍为 $O_A(N\log^{-A}N)$，同时允许 arbitrary core test h_X 和非平凡 residue phase，主项带 q-specific 修正，不能把 q 含大素因子的局部限制忽略。该加强若只是普通 BV 的直接推论，则仍仅适合作为技术引理；更具价值的是在真正 fixed-power 筛阈值上取得有明确 Buchstab 因子且对 core 选择一致的 signed 展开，或发现可控制 mixed 尾与真实 prime–prime 非局部相关的新界。固定正幂下不能自动套用亚幂主项；后一研究可能本身接近原问题的困难，非短期承诺。

## 3. 唯一偶锚、RR exact target：借鉴已有相位检索与谱充分条件

原始相位检索先例：

- U. Grimm、M. Baake，*Homometric Point Sets and Inverse Problems*，Z. Kristallogr.223 (2008), 777–781，[arXiv:0808.0094](https://arxiv.org/abs/0808.0094)，[DOI 10.1524/zkri.2008.1043](https://doi.org/10.1524/zkri.2008.1043)。早已有不同结构共享自相关；本夜人工例只能主张在联合 rough 类与粗精度 odd 数据下的特定不可辨识，不是首次 homometry。
- D. A. Barmherzig、J. Sun、T. J. Lane、P.-N. Li、E. J. Candès，*Holographic phase retrieval and reference design*，Inverse Problems 35 (2019) 094001，[arXiv:1901.06453v2 §2.3–2.4](https://arxiv.org/html/1901.06453v2)，[DOI 10.1088/1361-6420/ab23d1](https://doi.org/10.1088/1361-6420/ab23d1)。通过已知参考取得交叉相关、把非线性恢复变成线性系统；pinhole reference 使逆算为恒等，原理论与噪声分析早已存在。本夜是自然素数2的单锚，利用 **奇 lag** 分离交叉项，无需人为加成图像参考；属于有意思的数学移用，而不是首次 linear reference recovery。
- R. Beinert，[Non-negativity constraints in the one-dimensional discrete-time phase retrieval problem](https://arxiv.org/abs/1605.05482)，[DOI 10.1093/imaiai/iaw018](https://doi.org/10.1093/imaiai/iaw018)，非负性一般不足以保证唯一。Sparsity/额外信息能改变逆问题，不能把“非负”默认等于相位恢复。本夜 exact odd anchor 身份靠明确奇偶结构；配对锥距离与真实误差 δ 的算术 margin 是更具体的应用。

**最重要的当代 Goldbach 谱前例**：Jiamin Li、Jianya Liu，*A conditional proof of the Goldbach conjecture*，2026-12-10 [Hexagon:2612.01076v1](https://hexagonmath.org/2612.01076v1)，[作者 PDF](https://hexagonmath.org/pdf/2612.01076v1)，及[山东大学研究中心 2026-11-13 的早期版本说明](https://mrc.sdu.edu.cn/english/info/1018/1514.htm)。注意是 **Hexagon** 标识；arXiv 同号码 2612.01076 是无关的 AI 论文。应引用准确版本。作者定理的关键区分：

| | Li–Liu 2026 | 本夜不同的三种接口 |
|---|---|---|
| 输入 | 模 N 的 **odd multiplicative characters** χ(−1)=−1，诱导 Dirichlet L 同一族零点；中段固定对称 φ，归一 weighted G(N) | U16 为 ζ 的同号真零点和；Q 是有限素数筛局部模型；锥证书是 additive Fourier **odd lag**，自然真素数2的单锚 |
| 精确分解 | odd character moment=exact diagonal−weighted G；signed Euler Beta 模型减对角后，GRH(N) 下 Hilbert–Schmidt Hardy operator $T_N$，$\mathcal G=c_\phi\mathfrak S-\langle T_N v_N,v_N\rangle$ | U16 转移曲率小弧；Q 残余与 \(G\) 抵消但 prime–prime 未知；RR 的 $G^*=W^2/C$ 与实际 v 的反射残差精确相减 |
| 尚未证明的强假设 | Hyp S：谱函数一定零区（$\eta_N=h(N)^2(\log N)^3/(N\mathfrak S(N))\le1/4$，预定 $h\to\infty$）等价所需 operator norm 控制，Thm1.1 才给 $O(\mathfrak S/h)$ 的 relative error | 需要一侧实际谱评价或 δ 认证；没有假装用正定性或 eigen decomposition 自动保正；目前 cone margin 未统一证明 |
| PC 的逻辑 | Thm1.2 及 (8.6)：GRH(N) 下 $C_\phi=c_\phi\log N+\ell_\phi-\mathcal G+O_\phi(N^{-1/2}\log^3N)$；PC 含 −$c_\phi\mathfrak S(N)$，恰与 weighted HL additive o(1) 等价（τ−τ′，非我们的 γ1+γ2 非线性相位） | Q 复现局部主项不等于 $R_{\rm true}$；odd anchor 精确数据能恢复 v、粗数据不保证同一配对符号；锥距离只是点态充分证书 |
| 单 N 严格证书 | **Thm8.2** 已有 exact diagonal D(N) 与误差 η,Δ,H 的条件 $\eta+\Delta_\phi(N)+H_\phi(N)<c_\phi\mathfrak S(N)$，从而真实加权真素数对下界 | $R_v(N)\ge e^{yN}[D(b)-\delta_{RR}/(\sqrt2a)]_+^2$；纯素数输入已扣幂，不需 GRH 作这个代数证书，但还无独立真实 odd-data δ 统一界 |

所以不能宣称本夜「首次谱零区/二点相关条件」「首次单N可计算谱充分阈值」。Li–Liu 的 PC **等价**不是独立证明，S 仍强假设，且 GRH alone 不推出 Goldbach。相关历史先例还有 Languasco–Perelli [*A pair correlation hypothesis and the exceptional set in Goldbach's problem* (1996), DOI 10.1112/S0025579300011827](https://doi.org/10.1112/S0025579300011827)，对 Dirichlet 核加权对相关假设用于例外集；Huang–Li [arXiv:2005.03811](https://arxiv.org/abs/2005.03811) 用 EH 与 Möbius-twisted EH；Gou–Wang–Xu [arXiv:2611.18825](https://arxiv.org/abs/2611.18825) 最近给各 Landau 问题的 conditional power-saving asymptotic（整数 Goldbach 依 GRH 与 uniform ratios 假设；函数域结果勿混淆）。

**可使本候选变成更有价值论文的新目标（尚未证明）**：不使用真素数标签生成 b，从明确已认证的 ζ 输入推得 $\delta_{RR}=o(\sqrt G)$ 这一实际误差目标，且以**低于逐点绝对尾需要 $H\asymp N\log N$ 的零点高度**（例如尝试 $H=N(\log\log N)^C$）并处理剩余积分。需要一个真正 signed/mean-square odd-data 控制定理，不是继续递推完全已知的 autocorrelation。再证明在一个可明确检验的 N 族上观测距离稳定超过误差，或者将它与 Li–Liu 的单模角色矩作交叉误差比较。若只从完整真素数序列做 FFT 后认证，属于重编码筛枚举，展示价值有而数学增量有限。

## 4. 2026 年 12 月的 RH/GRH 与相关乘法函数背景

不能沿用过时的“RH 从未有证明报告”。Levent Alpöge 于 2026-11-20 公布与 Claude 的 Lean RH/Dirichlet GRH 证明报告；William D. **Banks**（非 Rubinstein）写了 [arXiv:2612.09198](https://arxiv.org/abs/2612.09198) 的 exposition。Michael Rubinstein 有 [本人研究页及 Lean 独立复核](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/)。[leanprover-community 仓库](https://github.com/leanprover-community/riemann-hypothesis) 介绍形式陈述、Comparator 与支撑源码。OpenAI 公共数学发布 [family 003](https://github.com/openai/math/blob/main/lean/docs/003.md) 和 12月 [family 384](https://github.com/openai/math/blob/main/lean/docs/384.md) 分别报告 uniform 7/8 和更广 ERH 等形式化结果。Rubinstein 对后者的[独立检查](https://github.com/mrubinst/openai-erh-lean-check) 亦可参看。

[Clay Mathematics Institute 2026-12-23 更新](https://www.claymath.org/news/millennium-prize-problems-update-2/) 承认这些重要的形式化证明公告，同时明确强调还要继续形成严谨的广泛人类理解、评价正确性和归属，未宣布颁奖已完成。我们不在本工作中独立核查这些庞大的新证明；以前第1–14审稿的 RH/GRH 标签按逻辑依赖保留。如将这些正式成果用于下一版，须引用具体正式陈述、核验适用范围，不能一律把老条件阅历说成已无条件，更不能说已有 GRH 就解决 Goldbach。

乘法相关已有近期报告：OpenAI [Ordinary two-point correlations of multiplicative functions (2026-09-24)](https://github.com/openai/math/tree/main/preprints/Ordinary-two-point-correlations-of-multiplicative-functions-September-24-2026)，Lichtman [arXiv:2611.28392](https://arxiv.org/abs/2611.28392)（作者给固定 shift μ(n)μ(n+1) 的 log 节省），Scott D. Hughes [arXiv:2612.15815](https://arxiv.org/abs/2612.15815)（固定、正 leading coefficient 的两 affine forms 以及固定 shifted primes 的 Cramér 对照，作者报告主定理 Lean 在已述文献假设下）。这些具体固定 forms 或 fixed positive lag 不能直接套到随 N 变化、斜率相反的 $(n,N-n)$ reflection，更不能把它们变成 $\Lambda(n)\Lambda(N-n)$ 的一般点态下界。它们适合后续寻找新的方法，但不能当本夜的已证 missing lemma。

## 建议写作与研究决策

主论文只围绕①真实 β、弯曲窗与特定径向 transfer 写，标注最接近前例并尝试端点 theorem；Q/混合 class 是重用成熟 sieve model 的严谨支持材料；cone 是可检验而未自动成立的 arithmetic spectral certificate。若未来找不到上述任何实质加强，请先整理为清楚的研究报告/技术笔记，不包装成新证明或声称有独立发表优先权。本查新到此结束。

