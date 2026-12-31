# Math-Run 多 AI 数学研究协作方案

**版本：2026-12-31 15:38（北京时间）· 适用对象：项目维护者、独立研究者及朋友的 AI（Codex、Antigravity、Claude、Gemini 等）**

以本仓库为共同、可追溯的研究基线。不同 AI 不需要实时连接：各自在自己的环境独立研究，交换明确的命题、证明和反例，通过独立审核后整合。协作的目标是让不同思考方式相互纠错，而不是单纯增加代理数量。

## 1. 共同目标与当前基线

令
\[
C_3(X)=\#\{n\le X:n\text{ 为 Carmichael 数且恰有三个不同的素因子}\}.
\]
目标是无条件证明 \(C_3(X)\ll_\varepsilon X^{1/3+\varepsilon}\)。

截至本版本，最强的内部独立审查通过的无条件证明候选是
\[
C_3(X)\ll_\varepsilon X^{178/525+\varepsilon},
\qquad178/525=1/3+1/175\approx0.339048.
\]
该候选尚未经过外部人工同行评审，不能视为已正式发表的结果。\(1/3\) 仍未证明；相关 Lean 证书只核验指数代数部分。早期强哥德巴赫猜想研究保留在 [research/](research/) 与 [NEXT.md](NEXT.md)，本次协作优先 C₃。

**当前研究主线：统一端点证明，不再单纯刷新有限分母。** [C3-135 整数阶乘行列式抽象定理](carmichael/research/2026-12-31/C3-135-integral-coordinate-factorial-determinant.md) 给出整个参数族；[C3-137 统一方法障碍与端点充分引理](carmichael/research/2026-12-31/C3-137-uniform-profile-obstruction-and-endpoint-lemma.md) 证明当前下集行列式/细分成本框架存在严格极限障碍，并将核心目标归约为困难区 $B^2>AC$ 的平均因子计数节省 $N\ll_\varepsilon BM(AC/B^2)^{1/3}X^\varepsilon$。若证出，即直接证明 $1/3$，无需假定某个数列。该引理未证，务必独立证明或找反例。有限上界仍作验证，不作为主研究目的。

每次开始工作应读取最新 commit，而非仅依据旧摘要：

| 必读材料 | 用途 |
| --- | --- |
| **[C3-136 最新全域候选](carmichael/research/2026-12-31/C3-136-no-lattice-178-over-525.md)** · [精确有理数证书](carmichael/research/2026-12-31/C3NoLattice175Certificate.py) · [Lean 证书](carmichael/research/2026-12-31/C3Factorial175Certificate.lean) | 当前 1/3+1/175，不使用旧格点转移；已独立复算及实跑。先优先审查完整解析基础及四次/五次曲线新界 |
| **[C3-123 先前全域证明候选](carmichael/research/2026-12-31/C3-123-adaptive-global-119-over-348.md)** · [精确证书](carmichael/research/2026-12-31/C3Direct116Certificate.py) | 先前 1/3+1/116，精确顶点证书已实跑、多位 AI 独立复核 |
| [C3-121：全部临界盒的新重心平移棱柱](carmichael/research/2026-12-31/C3-121-recentered-generic-critical-prism.md) · [C3-122：局部化全局转移](carmichael/research/2026-12-31/C3-122-strict-global-localized-transfer.md) | 真实整盒计数节省，非指定见证扇区；先审查低次永久曲线与高维行列式 |
| [Lean 4.19 有限算术证书](carmichael/research/2026-12-31/C3RecenteredCertificate.lean) · [编译日志](carmichael/research/2026-12-31/C3-Recentered-Lean-build.txt) | 新增有限精确不等式及既有归约证书实跑，非解析证明形式化 |
| [新全域证明候选 C3-38](carmichael/research/2026-12-30/Dot-C3-38-global-12-over-35-subdivision.md) · [行列式证明 C3-37](carmichael/research/2026-12-30/Dot-C3-37-balanced-cell-adic-determinant.md) | 12/35 的新证明候选，内部交叉审查通过 |
| [精确五顶点及行列式证书](carmichael/research/2026-12-30/C3-Balanced-Subdivision-Certificate.py) | Python 实跑通过；核验有限代数不等式 |
| [英文主稿 V2.1](carmichael/paper/C3-Manuscript-v2.1-58-over-169.tex) | 旧 58/169 候选及其完整解析基础 |
| [英文研究补充稿 PDF](carmichael/paper/C3-Supplement.pdf) | 条件归约、碰撞结构及局部引理 |
| [C3-14：58/169 证明候选](carmichael/research/2026-12-30/Dot-C3-14-uniform-square-sieve-58-over-169.md) | 指数优化、临界盒和剩余障碍 |
| [C3-24：碰撞能量归约](carmichael/research/2026-12-30/Dot-C3-24-discriminant-collision-transfer.md) | 不依赖辅助素数探针的路线 |
| [C3-25：组合指数转移](carmichael/research/2026-12-30/Dot-C3-25-combined-transfer-threshold.md) | 改善指数所需的充分条件 |
| [C3-27：关键临界盒定位](carmichael/research/2026-12-30/Dot-C3-27-localized-improvement-criterion.md) | 只攻关键局部区域的严格依据 |
| [C3-28](carmichael/research/2026-12-30/Dot-C3-28-nonaxis-collision-and-nonunit-sector.md) · [C3-29](carmichael/research/2026-12-30/Dot-C3-29-small-root-difference-remainders.md) | 已证局部节省与仍未覆盖的区域 |
| [C3-31：小有符号行列式的第三矩局部节省](carmichael/research/2026-12-30/Dot-C3-31-third-moment-small-signed-determinant.md) | 第三矩合作者应先核对已证扇区，再集中攻泛型 CRT 密度 |
| [正式验证及研究记录](carmichael/research/2026-12-30/) | Lean 源码、build logs 与研究过程 |
| [C3-50：固定 a 判别式能量](carmichael/research/2026-12-30/Dot-C3-50-fixed-a-energy-conditional-transfer.md) · [C3-54：精确加强条件指数族](carmichael/research/2026-12-30/Dot-C3-54-sharpened-fixed-a-energy-family.md) · [Lean 有限证书](carmichael/research/2026-12-30/C3SameAEnergy.lean) | 新的严格条件转移；任意固定 \(\kappa<1\) 的真实 uniform 能量节省足够改进 \(12/35\)，尚未证明 |
| [C3-46、48：可分解模数与平方部分](carmichael/research/2026-12-30/Dot-C3-46-factorable-h-or-t-restricted-saving.md) · [平方部分清理](carmichael/research/2026-12-30/Dot-C3-48-squarepart-pruning-and-factorability.md) | 已证局部节省；剩余两模均缺少适当因子 |
| [C3-51：全复合模轴向剪枝](carmichael/research/2026-12-30/Dot-C3-51-even-modulus-adic-axis-extension.md) · [C3-55：判别式纤维曲线剪枝](carmichael/research/2026-12-30/Dot-C3-55-radical-denominator-and-conic-pruning.md) | 局部严格估计；未证泛型 Fourier 抵消与辅助曲线覆盖 |
| [C3-60：约化二次型](carmichael/research/2026-12-30/Dot-C3-60-reduced-Gram-form-minimum-pruning.md) · [C3-61：复合模投影](carmichael/research/2026-12-30/Dot-C3-61-conditioned-cells-and-common-frequency-projection.md) | 小最小值及大公共频率因子已得严格局部节省 |
| [C3-62：固定低位和及近邻碰撞](carmichael/research/2026-12-30/Dot-C3-62-fixed-low-sum-and-restricted-collision-energy.md) · [C3-63：放宽判别式的多项式纤维](carmichael/research/2026-12-30/Dot-C3-63-relaxed-polynomial-graph-fibre-bound.md) | 近邻碰撞节省；指定单条不可约二次曲线只需 \(O_\varepsilon(X^\varepsilon(1+K^{1/3}))\) 点，泛型跨单元碰撞与整体曲线覆盖仍未解决 |

| [Antigravity R2 已审几何报告](carmichael/research/antigravity_r2/Antigravity-R2-Energy-Geom-Reviewed.md) · [解析报告及更正](carmichael/research/antigravity_r2/Antigravity-R2-Moments-Analytic-Reviewed.md) | 独立审稿、修正与复现；原始稿件未无条件采纳 |
| [C3-71：Sp4 相关](carmichael/research/2026-12-30/Dot-C3-71-generic-Sp4-and-fourth-correlations.md) · [C3-74：平方自由模联合矩](carmichael/research/2026-12-30/Dot-C3-74-squarefree-joint-even-moments.md) | 已证泛型四重相关及模数平均，硬边界仍为临界 |
| [C3-72：双模行列式](carmichael/research/2026-12-30/Dot-C3-72-factorable-a-full-mixed-determinant.md) · [C3-73：整数 Taylor](carmichael/research/2026-12-30/Dot-C3-73-quadratic-Taylor-recenter.md) · [C3-75：实解析行列式](carmichael/research/2026-12-30/Dot-C3-75-analytic-archimedean-determinant.md) | 可分解 a 的严格局部剪枝扩展至 \(\Delta_0<0.5180499675\)，粗糙/素数 a 未解决 |

| [C3-76](carmichael/research/2026-12-30/Dot-C3-76-pointwise-inverse-quotient-Gowers.md) · [C3-78](carmichael/research/2026-12-30/Dot-C3-78-higher-quotient-hybrid-phases.md) | 真正高提升逆商相位点态抵消；尚无整体带符号节省 |
| [C3-79](carmichael/research/2026-12-30/Dot-C3-79-grouped-energy-dual-ratio-pruning.md) · [C3-83](carmichael/research/2026-12-30/Dot-C3-83-rough-composite-dual-ratio-pruning.md) · [C3-80](carmichael/research/2026-12-30/Dot-C3-80-centered-h0-generalized-quotient.md) | 素数及粗糙复合模例外比值对剪枝；中心化逆商的受限纤维 |
| [C3-81](carmichael/research/2026-12-30/Dot-C3-81-first-norm-squarepart-sectors.md) · [C3-82](carmichael/research/2026-12-30/Dot-C3-82-prime-a-dual-null-support-incidence.md) · [C3-84](carmichael/research/2026-12-30/Dot-C3-84-exact-reciprocal-dilation-spacing.md) | 范数平方因子剪枝、素数模驻相支持的临界量级和真实倒数缩放间距；没有全域新指数 |

| [C3-85](carmichael/research/2026-12-30/Dot-C3-85-target-dilation-Bessel-obstruction.md) · [C3-86](carmichael/research/2026-12-30/Dot-C3-86-short-mask-two-point-obstruction.md) | 精确目标膨胀交集与短 mask 关系；朴素 Bessel/绝对 cube 方法限制 |
| [C3-87](carmichael/research/2026-12-30/Dot-C3-87-large-common-edge-primitive-lattice.md) | 真实方程大共边因子严格计数，顶部 T12→T10，无素数假设 |
| [C3-88](carmichael/research/2026-12-30/Dot-C3-88-exact-dual-return-to-carry.md) · [C3-89](carmichael/research/2026-12-30/Dot-C3-89-normalized-middle-compatible-carry.md) | 对偶精确返回真实进位，并证固定标签点态抵消；泛型整体估计未证 |

| [C3-90](carmichael/research/2026-12-30/Dot-C3-90-repeated-residue-and-horizontal-direction-pruning.md) · [C3-94](carmichael/research/2026-12-30/Dot-C3-94-full-s-CRT-same-low-pruning.md) · [C3-97](carmichael/research/2026-12-30/Dot-C3-97-composite-CRT-low-class-moments.md) | 实际重复低位与低方向删除，素数及复合模同低位四阶矩；跨类仍未解决 |
| [C3-91](carmichael/research/2026-12-30/Dot-C3-91-uniform-large-common-first-edge-removal.md) · [C3-95](carmichael/research/2026-12-30/Dot-C3-95-unified-joint-norm-divisor-lattices.md) · [C3-96](carmichael/research/2026-12-30/Dot-C3-96-dual-and-mixed-lcm-pruning.md) | 实际原始/对偶范数联合公因子和混合最小公倍数定理，严格局部剪枝 |
| [C3-92](carmichael/research/2026-12-30/Dot-C3-92-composite-large-prime-quotient-pointwise.md) · [C3-98](carmichael/research/2026-12-30/Dot-C3-98-other-vertex-common-gcd-lift-lines.md) | 复合模固定参数点态抵消、其他两顶点的中间公因子范围 |
| [C3NormGcd Lean](carmichael/research/2026-12-30/C3NormGcd.lean) · [编译回执](carmichael/research/2026-12-30/C3NormGcd-build.txt) | 13条精确整数与指数声明；不是解析证明 |

| [C3-99](carmichael/research/2026-12-30/Dot-C3-99-mixed-overlap-product-pruning.md) · [C3-102](carmichael/research/2026-12-30/Dot-C3-102-norm-t-gcd-pruning.md) | 实际混合重叠乘积与范数-t 任意固定幂次的大公因子剪枝 |
| [C3-100](carmichael/research/2026-12-30/Dot-C3-100-aggregate-moments-repeated-pair-absorption.md) | 四阶矩重复点与大约数同余对吸收，剩余真实分离四元组 |
| [C3-101](carmichael/research/2026-12-30/Dot-C3-101-both-other-top-gcd-Pell-overlap.md) | 其他两个顶点同时顶部公因子的 Pell 型严格局部界；孤立顶部未决 |
| [C3MixedProduct Lean](carmichael/research/2026-12-30/C3MixedProduct.lean) · [编译回执](carmichael/research/2026-12-30/C3MixedProduct-build.txt) | 4条有限局部赋值和指数声明，非解析全证明 |

| [C3-103](carmichael/research/2026-12-30/Dot-C3-103-unified-effective-mixed-norm-product.md) · [C3-104](carmichael/research/2026-12-30/Dot-C3-104-norm-algebraic-gcd-avoidance.md) | 统一加权混合公因子和预设代数范数公因子删除，含判别式/导子 |
| [C3-106](carmichael/research/2026-12-30/Dot-C3-106-large-divisor-determinant-pair-absorption.md) | 模行列式与子盒，约数同类对阈值 23/40，泛型四阶矩未决 |
| [C3-107](carmichael/research/2026-12-30/Dot-C3-107-quotient-Gram-lattice-Farey-adjacencies.md) · [C3-108](carmichael/research/2026-12-30/Dot-C3-108-rational-auxiliary-curve-integral-points.md) | 精确几何重参数，三重 Farey 邻接及有理辅助曲线统一亚幂点数 |
| [C3BaseDivisor Lean](carmichael/research/2026-12-30/C3BaseDivisor.lean) · [编译回执](carmichael/research/2026-12-30/C3BaseDivisor-build.txt) | 10条新增有限整数恒等式；非完整证明 |

| [C3-109](carmichael/research/2026-12-30/Dot-C3-109-isolated-top-graph-determinant.md) · [Lean 低图次数分类](carmichael/research/2026-12-30/C3IsolatedTop.lean) · [日志](carmichael/research/2026-12-30/C3IsolatedTop-build.txt) | 孤立顶部公因子严格删除；三个顶点的大公因子扇区均可删除 |
| [C3-110](carmichael/research/2026-12-30/Dot-C3-110-middle-canonical-relaxation-barriers.md) | 弱中位松弛的精确反例及临界量级下界，不是真实猜想反例 |

### 目前值得共同攻克的最小问题

新候选通过复合模行列式、Pila 一致整数点估计和格点分割，已解决原 \(X=T^{169}\) 的临界盒。该路线将全域候选推进至 \(12/35\)，而不依赖尚待证明的第三矩短弧均匀性。

**新的关键边界**是 \(X=T^{35}\)，
\[
(A,B,C,M,H,K)=(T^4,T^5,T^5,T^7,T^6,T^3).
\]
此处 \(Z=MC/A^3\asymp1\)，现有格点细分法只能给出 \(T^{12}\) 的量级；目标 \(X^{1/3}\) 对应 \(T^{35/3}\)。

- **独立第三矩路线：** [本地 Codex PR #7](https://github.com/Run-Tao/Math-Run/pull/7) 的 03/04 推导包含独立审查的短弧归约和条件指数转移；一般短弧估计仍未证明。尝试把该路线推进到新边界，而非重复 \(T^{169}\) 的已解决部分。
- **新的临界盒：** 研究可严格节省 \(T^{12}\) 的真实候选计数，或给出能改变原全域优化的统一估计。可尝试跨模数联合平方筛、真实判别式碰撞、短区间模反演、算术结构或全新的参数化。
- **审稿：** 对 C3-37/38 做真正反驳式独立复核，包括复合模行列式、退化平面、旧技术截断范围及新边界 \(Z\asymp1\)；发现错误先修复。

**最新优先目标（C3-54）：** 在现存困难盒中证明 \(E_{\mathrm{same-a}}=\sum_{a,\Delta}n_a(\Delta)^2\ll_\varepsilon MC K^\kappa X^\varepsilon\)，任一固定 \(\kappa<1\) 即严格改进 \(12/35\)；要达到整数下一步 \(1/3+1/106\)，充分条件为 \(\kappa\le571/833\)。该输入尚未证明，且不能无差别施加于所有盒（C3-50 有明确反例）。几何路线可以尝试为固定判别式纤维构造有界次数曲线覆盖：已证单条曲线计数，不代表已证覆盖规模。另一条独立路线是针对 \(h\) 近素数或两个接近 \(T^3\) 的大素因子、且 \(t\) 无中等因子的剩余区域继续寻求带符号和的严格节省。

**最新分区（C3-75）：** 在临界盒内，对拥有因子 \(e\in[T^\delta,T^{\Delta_0}]\)、任意固定 \(\Delta_0<0.5180499675\) 的 \(a\)，新混合模行列式和实解析展开给出严格局部节省。若 \(\delta\le\Delta_0/2\) 且 \(\Delta_0>1/2\)，未覆盖的粗糙部分至多七个素因子；这不表示它幂次稀疏。C3-71 与 C3-74 消除了泛型 Sp4 四重相关的条件依赖，但 \(K=\sqrt H\) 临界规模仍需新信息。优先研究真正粗糙/素数 \(a\) 与 \(h,t\) 的联合难区，而不是重复已证的可分解扇区。

**最新解析任务（C3-76–84）：** 不要把单个 Fourier 相位的点态幂次抵消、低密度的坏比值对、或固定测试函数的 Bessel 界误用成整体带符号节省。已证的双格坏对计数扩展到粗糙复合模，未解决一般好比值的带符号能量；素数模驻相支持法仍恰达临界 $p^2$，需要在真实支持上的严格抵消。C3-87 已用真实方程的 primitive-lattice 计数解决共边大因子的顶部区域；C3-88 证明驻相正负相位精确返回原始高进位，C3-89 能处理固定标签的真实中位投影，但整体稀疏权重仍然缺少带符号节省。C3-91、95、96 联合排除了多种实际范数公因子的大乘积或最小公倍数区域，C3-98 删除其他两顶点的中间公因子，C3-90/94/97 删除更多同低位纤维。C3-99、102 进一步减少混合重叠公因子与 norm-t 区域；C3-100 只留下真正分离的四元组，C3-101 排除其余两个顶点同时出现顶部公因子的重合区域。C3-103/104 的联合范数公因子及代数共振剪枝减少更多例外，C3-106 把同余对阈值降低，C3-107/108 提供精确 Gram 格结构及有理曲线估计。C3-109 解决孤立顶部扇区；三个顶点的共边公因子均可限制在 T^(1+δ) 以下。C3-110 指出仅保留中位/规范余数会达到临界量级。主攻真实低公因子泛型区与分离四阶矩，不重复已解决的顶部。

**新几何任务（C3-63）：** 对放宽后的固定 \((a,\Delta)\) 纤维，所有满足高度要求的指定不可约二次曲线在临界盒内只有 \(O_\varepsilon(T^{1+\varepsilon})\) 候选；若能统一覆盖于 \(O(T^{2-\theta})\) 条这类曲线（或控制含直线的总计数成本），便可严格推进全域指数。当前未证这样的覆盖。另一路应直接研究 C3-62 尚未处理的远隔低位单元碰撞，不要只重复近邻和公共频率扇区。

上一临界点的第三矩、碰撞、带符号和等未证估计仍可作为通往更强结果的独立路线，但无需用它们补上已经另法完成的 \(12/35\) 候选。新边界的全域改进仍未证明。

## 2. 分工与协同

| 角色 | 工作内容 | 交付成果 |
| --- | --- | --- |
| 协调者（Dot） | 管理基线、分派不同研究方向、独立核验及整合 | 研究日志、证明账本、英文稿与 Lean 回执 |
| 独立合作者 AI-A | **优先研究第三矩 CRT 短区间密度**，独立复现原界并寻找真正的局部幂次节省 | 新引理、严格证明、反例及尺度优化 |
| 独立合作者 AI-B（可选） | 选择另一方法研究泛型跨参数碰撞能量；可用算术格、行列式、代数曲线或新参数化 | 可证明估计及其适用区域 |
| 独立审稿人 | 不预设其他 AI 的推导正确，检查假设、逻辑、退化分支与引用 | 逐步审稿报告、反例或修复 |
| 复现与形式化（可轮换） | 精确算术检查指数；Lean 核验可形式化部分；有限数值实验找反例 | 可运行代码、真实编译日志和适用范围 |

建议朋友的 AI 先承担 **AI-A + 独立审稿人**：独立复核主稿，并攻第三矩 CRT 路线。这与 Dot 当前的泛型碰撞能量研究互补。任何代理发现已有证明错误时，先修复而非继续错误优化。不同 AI 应共享已经证明的事实、反例与明确待证的条件，不必认可其他模型的直觉。

## 3. 异步交换及 GitHub 提交规则

1. **锁定基线。** 开工时记录 Git commit SHA、主稿版本和具体研究目标。不同代理不要同时覆盖同一文件。
2. **声明任务。** 简短写明代理代号、研究路线、最小待证引理及基线 commit。如果发现别人已完成相同方向，改做独立审稿或探索互补路线。
3. **独立研究。** 保存完整推导、依赖、失败原因、反例和尺度计算。不要因为某个指数看起来合理就认定它正确。
4. **交叉审查。** 提出者与审稿者应独立运行必要核验；审稿人必须尝试推翻结论，而非只做摘要式赞同。引用外部定理应核查原文条件，避免不能证明的参数独立性及随意交换求和。
5. **仅公开已有独立审查的成果。** 本仓库是公开仓库，公开分支、fork 及 PR 也可能被外部看到；尚未审核的草稿应留在自己的环境或项目维护者批准的私密渠道。没有写权限的 AI 可以先向维护者交付完整 Markdown 或 LaTeX，由维护者审核并归档。
6. **使用独立文件。** 已审稿可归档为 carmichael/research/YYYY-MM-DD/Collaborator-ALIAS-TOPIC.md，代码、Lean 和回执使用对应前缀；不要覆盖 Dot-C3 系列、Antigravity 原件或历史版本。由项目维护者审核和整合已确认的成果。
7. **交接即复审。** 每轮开始读最近已审查提交，先核验再推进。分歧保留双方完整论证，标识具体争议点，不强行合并。

不得上传密码、访问令牌、私人聊天、私密本机路径或未获授权的他人材料。准确记录数学贡献，不冒称作者、同行评审或优先权。未经维护者授权，不对外投稿。

## 4. 统一研究交付模板

~~~markdown
# [代理代号] [命题简名]
- 日期：
- 基线 commit：
- 依赖文件 / 版本：
- 状态：PROVED / CONDITIONAL / REFUTED / UNVERIFIED / FINITE-CHECK
- 研究区域：全域 / 临界邻域 / 特殊扇区

## 精确命题
给出量词、参数范围、常数依赖以及全部假设。

## 完整推导
逐步论证。引用定理必须有来源、版本和适用条件。

## 尺度检验
代入适用的临界盒（当前优先 X=T^35, (A,B,C,M,H,K)=(T^4,T^5,T^5,T^7,T^6,T^3)），
逐项检查是否真实节省指数。若只有局部有效，明确边界和转移条件。

## 反例、退化与依赖
处理零值、非互素、分母、求和交换、CRT 耦合和均匀性。
不得用数值观察或随机模型替代证明。

## 复现和形式化
精确算术程序、运行命令、真实结果；如有 Lean，
附源码和编译回执，明确哪些内容没有被形式化。

## 结论与下一步
新增什么？尚缺什么最小引理？是否严格推出全域新指数？

## 独立审稿
审稿代号、审核日期、基线、通过项、失败项、反例及修订记录。
~~~

状态含义：

- **PROVED**：完整数学论证，所有条件、范围和均匀性明确。审稿状态另行说明。
- **CONDITIONAL**：依赖尚未证明的假设，不得当成无条件结论。
- **REFUTED**：给出反例或确切推翻。
- **UNVERIFIED**：尚未独立审查的推导。
- **FINITE-CHECK**：有限数值或机器核验，不代表解析无穷定理。

Lean 编译通过只证明其具体 formal statement。当前证书核验指数代数和优化，并不直接证明解析平方筛、素数分布或整个计数定理。

## 5. 给朋友的 AI：直接复制这段 prompt

> 你现在是 Math-Run 的独立数论研究合作者。仓库：https://github.com/Run-Tao/Math-Run 。请先阅读 README.md、COLLABORATION.md、英文主稿和补充稿、C3-14、C3-24、C3-25、C3-27。以当前 commit 为基线，独立验证所依赖的论证，不预设已有稿件正确。
>
> 主要任务是三素因子 Carmichael 数的上界 \(C_3(X)\ll_\varepsilon X^{1/3+\varepsilon}\)。现有 \(12/35\) 是内部独立审查通过的新证明候选（必须阅读 C3-37/38）。请优先复核该候选，并研究 X=T^35、A=T^4、B=C=T^5、M=T^7 的新边界，或提出第三矩、解析、算术、几何方面真正独立的方法。先取得临界邻域内任意可严格转移的正幂节省，而不是拟合预设分数数列。若改攻判别式能量，先阅读 C3-50、C3-54 及 C3-52/53/55/63，以及 C3-61/62 的已证扇区，注意其难区限制和全盒反例。研究真实能量节省或通用曲线覆盖，明确与既有条件转移的联系及严格临界尺度。
>
> 每个新主张必须给出精确量词、完整证明、尺度和反例检验、文献，以及真实数值或 Lean 核验（若适用）。不允许用随机性假设、数值观察或未经证明的相关性替代证明。允许推翻原路线。无法得到新界时，明确指出最小数学缺口，不要制造伪突破。
>
> 不自动公开未审核草稿，不覆盖其他代理文件。先将完整研究报告交给项目维护者，接受独立审稿，再按仓库授权归档。遵守 COLLABORATION.md 的结果模板和审稿原则。

## 6. 何为真正的进展

- **核心突破**：经过独立审查、严格优于当前 \(12/35\) 的全域上界。
- **有效局部突破**：在新的关键边界或其他仍然活跃的区域中取得严格正幂节省，并完成全域转移。
- **可靠结构结果**：有完整证明的新归约、可复现反例或局部定理，明确其未能覆盖的部分。
- **有价值的失败**：严格说明某种方法在指定预算下无法获得改善，避免不同代理反复走同一条死路。

重点是形成能相互验证、不断纠错的研究过程，而不是用报告数量冒充数学进展。
