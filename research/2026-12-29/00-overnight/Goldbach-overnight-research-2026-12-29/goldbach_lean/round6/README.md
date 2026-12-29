# 第六轮：真实算术结构的有限代数核

## EulerReferences.lean（6 条）

对任意复数 S,E₂,E₃，定义 C=|S|²，C_p=|S−E_p|²，h_p=(C−C_p+|E_p|²)/2，Δ=Im(E₃ conj(E₂))。精确验证：

    h_p=Re(S conj(E_p)),
    i(h₃E₂−h₂E₃)=Δ S.

第二个关系连 Δ=0 时也成立；若 Δ≠0，则可除以 Δ 恢复 S。符号和共轭均按原稿方向实际通过内核检查。另核验：

    |E|²+(|S|²−|2E−S|²)/4 = Re(S conj E)
    |S|²|E|²−Re(S conj E)² = Im(S conj E)².

在实际算术应用中 E_p 是 p 次幂列的已知 Fourier 权。这一恒等式不提供 Δ 在小弧的下界，也不证明解析开方分支、坏集测度、真实 Euler 因子的数值误差包络或 Goldbach 的正性。

## OddLags.lean（5 条）

任意半环中的序列 a，假设最低非零索引≥2、唯一可能非零的偶索引是 2。对于任意含 2 的有限求和集合 s 以及任意奇正自然数 d，验证：

    Σ_{n∈s} a_(n+d) a_n = a_(d+2) a_2.

这里无截断尾估计或素数随机假设；逐项其他乘积均为零。进一步证明两个实序列若满足相同限制、共同知道非零 a₂，并且上述每个奇差等式所给的相关值完全一致，则两序列逐项相等。这是精确无噪声有限代数，不是用不精确功率谱恢复所有素数的算法误差证明。

小例的支持为真素数 2、3、5、7、11、13、17、19，由代码逐个执行完整的试除余数判定。用算术权 a_p=p（不是对数 Λ 权），其他下标为零，奇差 d=1,3,...,17 的相关系数严格为

    [6,10,14,0,22,26,0,34,38].

此处 `decide` 为普通内核归约，并且试除余数的逻辑规格本身经 Lean 验证。

## ConvolutionDecomposition.lean（2 条）

令 (a*b)(N)=Σ_{0≤n≤N}a_n b_(N−n)。验证反射 n↦N−n 是原有限求和窗的精确双射，故 (a*b)(N)=(b*a)(N)。若 W=P+L 逐项成立，则

    (W*W)(N)=2(P*W)(N)−(P*P)(N)+(L*L)(N).

若需要 n,m≥2 的原式，则取权在 n<2 时为零即可。该证书隔离余项 L*L，但不能控制其符号和解析量级。

## 可复现验证

本包使用 Lean 4.19.0 与 mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b。

    lake update
    lake exe cache get
    lake env lean EulerReferences.lean
    lake env lean OddLags.lean
    lake env lean ConvolutionDecomposition.lean

13 条公开定理的最终实际日志及 SHA-256 在 CHECKED.txt。没有 sorryAx、native_decide、额外数学公理。未宣称任何相关解析估计、RH/GRH 或强哥德巴赫猜想经过 Lean 验证。
