# 哥德巴赫零点相位研究：五份 Lean 4 核验证书

这些是原报告中**可独立陈述**的结构、边界和条件推论，不是哥德巴赫猜想的形式化证明。未假设 RH、GRH 或未经证明的零点相关结论；也未把它们证明。

| 文件 | 已核验结论 | 不能推出 |
| --- | --- | --- |
| PhaseObstruction.lean | 同号正高度下，原相位（省略常数）的切平面余项正好是 S 倍 Bernoulli 相对熵；上下界及 Hessian 候选条目的二次型因式分解、行列式为零 | 不给出双零点和的消去；没有把 Gamma 渐近展开和二阶偏导求法本身形式化 |
| BetaQuadrupole.lean | 二阶移位 Legendre 模态的两个标准 Beta 矩组合，其复杂有理式化为实分子除以 (1+is)(2+is) | 没有形式化 Beta 积分及其递推、谱或无限求和 |
| ModeRecurrence.lean | 所有阶三项递推提取精确的 iⁿ 相位、Hahn 系数实例、平方根扰动界 | 不包括积分分部、Hahn 识别、节点定理的谱论部分；见 Hahn-nodes.md 的手证及独立数值检验 |
| ScaleMargin.lean | t>0 时四项费用都精确等于 t³；任何 Q>0 必有 max(Qt²,t⁴/Q)≥t³；分离主项、带符号余项、误差预算和高素数幂预算的有限 N 正性推论 | 不证明解析估计在新参数下一致成立。Q 在这里是连续参数，不涉及取整或 log 因子 |
| Unsmoothing.lean | 具体非负序列线性增长基准、三角累积误差逐点精确、含无限多个洞；二阶差分恢复系数 | 不构成对任何具有额外算术条件的 Goldbach 定理的反例；不是对原稿平滑窗公式的直接反例 |

## 相位量化

设 S=x+y>0，r=x/S，q 是切平面中心，二者均在 (0,1)。剔除常数 −π/4 之后，令

    U = Φ_L(Sr,S(1-r)) − Sr(L+log q) − S(1-r)(L+log(1-q)),   L=log N.

验证了 U=S·D(r||q)，且

    2S(r−q)² ≤ U ≤ S(r−q)²/[q(1−q)].

因此内部固定角区 q∈[c,1−c] 上，要求未取模的实余相位 O(1)，所容许的角宽尺度正好 S^(−1/2)。这是对单个扇区的量化，不是对复指数相消的证明。下界证明令 G(q)=D(r||q)−2(q−r)²，以 dG/dq=(q−r)(2q−1)²/[q(1−q)] 分段应用单调性；上界使用两次 log x≤x−1。二元 Pinsker 本身是经典不等式，不作优先权主张。

## 平滑均值反例

第 j 块四个基准系数均为 j+1，测试系数为 0,2(j+1),2(j+1),0。对所有 N，三角加权差
E(N)=Σ_{0≤k<N}(N−k)(test(k)−base(k))
依 N mod 4 分别为 0,−(⌊N/4⌋+1),−(⌊N/4⌋+1),0。因而 E(N)=O(N)，但测试系数每块两项为零。该严谨模型用于拒绝“平滑平均接近即逐点正”的一般性推理。

## 复现

固定 Lean 4.19.0，mathlib v4.19.0 的精确提交 c44e0c8ee63ca166450922a373c7409c5d26b00b。安装有 elan 和 Git 的干净目录中，联网准备依赖，之后可离线验证：

    lake update
    lake exe cache get
    lake env lean PhaseObstruction.lean
    lake env lean BetaQuadrupole.lean
    lake env lean ModeRecurrence.lean
    lake env lean ScaleMargin.lean
    lake env lean Unsmoothing.lean

Unsmoothing.lean 仅需 Lean 自带的 Std，无需 mathlib。首次获取 mathlib 的完整预编译缓存可能耗用较多空间；也可对上方各源文件的 Mathlib 导入模块按需运行 cache get。

验证目录中的 CHECKED.txt 是最后一轮实际输出；每个文件都包含 #print axioms。结果只依赖 Lean/mathlib 的基础公理 propext、Classical.choice、Quot.sound 的子集；没有 sorryAx，没有自定义公理，没有用 native_decide 跳过内核。报告未声称整个原稿、任何无限求和、研究新颖性或哥德巴赫猜想经过 Lean 验证。
