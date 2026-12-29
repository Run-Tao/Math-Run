# 双反射对的确定性变差消去：Lean 补充证书

考虑两对不相交的反射点 (x₁,N−x₁)、(x₂,N−x₂)，各原始权重非负，允许彼此不同。例如在素数处的权重可以是 log p。取 ε∈{−1,+1}，按 (x₁,x₂,N−x₁,N−x₂) 的顺序，把原有权重乘以 (1+ε,1−ε,1−ε,1+ε)。于是每对反射点至少有一处新权重为零；全部仍非负，每个新权重都是原来的 0 倍或 2 倍。

对于任意复值线性测试，令 a,b,c,d 为四点原权重乘上测试函数后的值。新总测试值减旧总测试值恰好是

    ε[(a−b)−(c−d)].

因此其绝对值不超过 |a−b|+|c−d|。这不是四项各自估计，而是两个相邻差。对任意有限多个组，复三角不等式给出总误差不超过两侧差值范数之和。如果两侧区间各自互不相交，按单调顺序列出端点（反射侧可逆序），该和进一步不超过两侧端点序列的总变差之和。这是对任意 ε 序列都成立的确定性不等式，不假定随机性。

若测试后的权重来自连续可微函数 A(t)，例如 A(t)=log(t)·t^(−s)，则由微积分基本定理，每个端点差值范数不超过对应区间上的 ∫|A′(t)|dt；区间不交允许求和。这一步是本文所述纸笔推论，**不属于此 Lean 文件形式化覆盖范围**。同余类分组和实际素数上构造全局模型是另外的数学步骤，同样不由本文件自动推出。

## 验证覆盖

- opposite_test：任意交换环上的四点线性测试恒等式。
- no_reflected_products：两对乘积均为零，无需假设原权重相等。
- nonnegative_weights：非负实权重保持非负。
- norm_of_signed_difference_le：复数情形的单组范数界。
- selected_chords_le_variation_from, selected_chords_le_variation：对任意有限端点对列，选择的弦长之和不超过形成的整条序列总变差。
- total_error_bound, deterministic_variation_bound：任意有限列双反射对，总复误差的范数不超过左右两侧总变差之和。

Lean 4.19.0，mathlib commit c44e0c8ee63ca166450922a373c7409c5d26b00b。运行 lake update（准备依赖）、lake exe cache get Mathlib/Data/Complex/Norm.lean Mathlib/Tactic/Linarith.lean Mathlib/Tactic/Ring.lean，再运行 lake env lean ReflectionBlock.lean。真实复核日志给出退出码、源码 SHA-256 和所有 8 条定理的公理依赖；只用了标准公理，无 sorryAx。此文件既不是对实际全体素数满足该合成模型的断言，也不是强哥德巴赫猜想的形式化证明。
