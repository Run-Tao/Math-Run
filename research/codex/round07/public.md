# goldbach.tech 上的结果能给当前路线什么

2026-12-30 查看[研究台](https://www.goldbach.tech/?lang=zh)、[论文目录](https://www.goldbach.tech/?view=papers&lang=zh)、原论文和下列公开 Lean 源码。只读。没有向平台提交任务、代码或研究资料。文献结论均按原作者所列范围转述，外部 Lean 工程本轮未在本机重编。以下结果没有作为本轮估计的前提。

| 已核对的公开陈述 | 和本轮的关系 |
|---|---|
| Our Goldbach，[协作论文 v2](https://arxiv.org/abs/2612.38135v2)，2026-12-27 修订。Nero Ziyu Li、Zihao Shen，[The global 1+2 Goldbach conjecture v2](https://arxiv.org/pdf/2612.02559v2#page=1)，2026-12-14 修订。 | 整数命题允许第二项有两个素因子。协作论文另述特征二的多项式命题。两者均未给出本题逐偶数的两个整数素数。协作论文说明了所用 Dirichlet GRH 的来源，另见 [A. V. Sutherland 的独立形式核验记录](https://math.mit.edu/~drew/shortgrh/)。 |
| [OurGoldbachProofs 一致位移定理](https://github.com/OurGoldbachProofs/liouville-uniform-shifts/blob/main/Conjectures/Goldbach/ChowlaLiouvilleUniformShifts.lean)，读取的 Git blob dbd04570980768607e7b8dab7fd45e1bad0d7ef0。 | 它在 $1\le h\le X$ 上一致控制 $\sum_{n\le X}\lambda(n)\lambda(n+h)$。反射要求第二个自变量为 $N-n$，解 $n+h=N-n$ 给 $h=N-2n$，随求和指标改变。固定每行的位移并不能逐项拼出所需的和。 |
| [Goldbach-Proofs 的反射版源码](https://github.com/Goldbach-Proofs/binary-goldbach-chowla/blob/main/Conjectures/Goldbach/BinaryChowlaLiouville.lean)，Git blob 2fdef274b68057a575429888efdb6b82fd493f8c，[论文源码](https://github.com/Goldbach-Proofs/binary-goldbach-chowla/blob/main/paper/main.tex)。 | 这里确实有 $N-n$。偶数版给出的总和上界为 $O_\epsilon(N/(\log N)^{1-\epsilon})$，没有把第一项限于素数，也没有给另一项加本轮的粗糙限制。仅按上界尺度比较，沿 $N=2^j$，此量与 $N\mathfrak S(N)/\log^2 N$ 的比值趋于无穷。 |
| Wren Aquila，[Möbius and Liouville on prime complements in arithmetic progressions](https://hexagonmath.org/pdf/2612.00985v2#page=1)，2026-12-19，Theorems A、B，预印本。 | A 直接研究素数源和反射余数，带零点输入及文中所指的双线性估计。其粗糙推论中 $P^-(N-p)>\exp((\log N)^u)$ 的 $u<1/2$。B 另给出无素数的比较序列，说明一些整行的估计可容纳奇偶偏差。 |

**尺度区别 · PROVED。** 固定 $\alpha>0,\ u<1$ 时，
$\log(\exp((\log N)^u))/\log(N^\alpha)=(\log N)^{u-1}/\alpha\to0$。因此即便把上表的零点输入全部接受，现成粗糙推论中的阈值仍达不到固定 $N^\alpha$。较低阈值的带号总和不控制其子集。若仅知道 $|\sum_{m=1}^n c_m|\le B$，甚至允许该和为零，取前后一半为 $+1,-1$ 即能使某一子集达到 $n/2$。这个例子只驳斥单靠总和界的推理，不对真实 Liouville 函数作反例。

**可用方向。** 研究台将反射和分成典型与例外部分。这里也把难估的五素数元组用非负计数单列，但本轮区域和系数直接从卷积对数及谱估计导出。要把公开的带号结论接到真实整数强哥猜上，仍需证明能辨别低因子数、指定粗糙度或达到同样作用的新断言。
