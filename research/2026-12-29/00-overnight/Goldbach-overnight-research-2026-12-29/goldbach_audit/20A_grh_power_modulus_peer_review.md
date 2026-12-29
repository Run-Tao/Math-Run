# 20A. Raw critical Farey 窗：Dirichlet GRH 条件幂次模数扩展独立复核
2026-12-29。对 goldbach_unconditional/full-window-critical-negative-tail.md §7 的审查。前轮19的无条件对数模数定理仍独立成立。以下结果显式假设所有 primitive Dirichlet L（含 ζ）的 GRH，不将其冒充已证或由此次 Lean 验算证明。

**结论通过。** 同审稿19的 W₀,b 条件、Q_N=⌊N^.25⌋,η_N=N^−.5, Z_m^true 为完整原形实际 β 谱。条件 GRH 下每个足够大的 [X,2X] 有偶 N 使
\[
Z_m^{true}(N)/(N\mathfrak S(N))\le -c\log\log X.
\]
此前无条件结果为 −c logloglog X。幂次模数仅在下述明确范围有 proof，仍非 Goldbach 例外 theorem。

## 一、物理格点部分的 power range
任取固定 κ∈(0,1/4)，2≤d≤X^κ。沿19的格点 Δ_d^j A(t) 及 j 重积分界 ≤C_j(d^{j−1}X^-j/2+d^jX^{-(j+1)/2})；q≤CX^1/4 非共振 |1−e^{-idθ}|≥c/q，故全部 O(X^.5) 正常孔的成本 ≤C_j X^{1/2+j(κ−1/4)}。j 固定足够大可给相对 X^−κ 的任意所需小幂余量。唯一可能 q^4 跳变用 Abel 一阶：相邻长度 d 的格点段分割实线，故 Σ|H(t+d)−H(t)|≤∫|H′|；包含单边截断的边界，均 O(X^-1/2)。关于同一 q 之倒数正弦总和 ≤Cqlog(2q) 不依 d：g=(d,q)，映 a↦da mod q 纤维至多 g，在 q/g 个均间距格点（非共振）求和。因此跳变成本 O(X^-1/4 logX)，相对 X^-κ 也有小幂余量。

共振 θ=2πk/d 有 q|d≤X^κ≪Q_-，均始终存在。O(d) 个 real representatives，θ 有界，其逐孔 integral rate O(X^-1/2) 可用 scaled t=z√X、\eta_Nu, t-u 的 Taylor 差、profile Schwartz 梯度、乘可积多项式来得到（或较弱固定 c 亦可，但 κ 能任取 <1/4 需这里的 1/2，原稿 §6 确实给该强率）。每个 d-step Riemann approximation error ≤∫|H′|=O(X^-1/2)，统一 d 与 shift。故总 O(d X^-1/2)=O(X^{-1/2+κ}), 若 κ<1/4 即相对 X^-κ 有幂余量。base 固定尺度 O(X^-1)，远尾任意负幂。选择 δ∈(κ,min(1/4,1/2−κ))，再取 j 足够大，完整 inner-grid remainder uniform 为 O(X^−δ)。T1 真实实部和算术余项全 N 合计 O(X^{1+77/130+ε}+X^{3/2}log²X)=o(X^{2−κ}) with power margin；此处本来无条件，未借 GRH。

## 二、GRH 的 additive prime sum，确切 q^{1/2} 损失
GRH 对 primitive χ 在 conductor dχ 上给 ψ(y,χ)=δχ₀ y+O(√y log²(dχ y))（y≥2）；imprimitive 剔除模 q 中不在 conductor 的 prime powers 成本 O(ω(q)log(y+2)), 有限小 y 平凡。先在 coprime residues 上展开 e^{−2πian/q} 为 multiplicative characters，对于 (a,q)=1，未归一的系数 B_χ=Σ_{u mod q,(u,q)=1} e^{−2πiau/q}\barχ(u)。有限群 Parseval 精确 Σχ |B_χ|²=φ(q)²。主角色 Bχ₀=c_q(a)=μ(q)，其他的系数 L1 经 Cauchy 为 (1/φ(q))Σ|B_χ|≤√φ(q)≤√q。非互素的 Λ 项仅 p|q 的幂，总权 O(ω(q)logX)，亦可吸收。于是对 q≤d≤X^κ, 0≤y≤3X，统一
\[
\psi_\theta(y)=\sum_{n≤y}\Lambda(n)e^{-i\theta n}
=y\mu(q)/\phi(q)+O(X^{1/2}q^{1/2}\log^2X).
\]
未使用错误的“每个 q 个角色都具有 √q 的 Gauss 模值”；Parseval 同时处理 primitive/imprimitive。通过与前轮完全相同的两变量 Stieltjes 拆乘积累计差，权 h((n+n')/X) 的一阶变差固定，另一变量总 Λ 权 O(X)，得 paired convolution 余项 O(X^{3/2}q^{1/2}log²X)，实际主系数 μ²(q)/φ²(q)。O(d) 个真实 harmonic 和共同 (1/d) 让误差至多 O(X^{3/2+κ/2}log²X)=o(X^{2−κ}) 对 κ<1/3，本用更严格 κ<1/4。连同第一节，(U) 的 normalized 误差 O(X^{-κ-δ′}) 某 δ′>0，同时均匀所有 d≤X^κ,r。没有利用单个 Goldbach 表示数的主项猜想。

## 三、真奇异级数的 power modulus 平均
不需 GRH。先取 Q_*=X^{κ+ε₁}，ε₁∈(0,1−2κ) 足够小，再 ε₂>0 小使 (κ+ε₁)(1−ε₂)>κ、(κ+ε₁)(1+ε₂)<1−κ。已审 absolute-averaged tail 用 φ(q)≫_ε q^{1−ε},τ≪_εq^ε，得到归一化 O(Q_*^{-1+ε₂})=o(X^−κ) with fixed margin。低 q∤d 的单项 Fourier Abel O(Xq)（|carrier denominator|≥c/q；Nh(N/X) 变差 O(X)），对既约 a 加和与 μ²/φ² 权再求 q≤Q_*，代价 O_ε(XQ_*^{1+ε₂})=o(X^{2−κ}) with fixed margin；q|d≤Q_* 的 weighted lattice Riemann error O(X), total weight ≤Σ_{q≤Q_*}1/φ(q)≪_εQ_*^{ε₂}，足够。同上 uniform arithmetic asymptotic 仍带固定幂次余量。

## 四、选择 primorial 与可选计数
令 Y=c₆ log X, c₆>0 充分小（Chebyshev θ(Y)≤C Y，取 c₆<κ/C），d_X=2∏_{3≤p≤Y}p≤X^κ, r_X≡−j₀ mod d_X 偶。此前真实 Fourier DCT 结果仍给 A_d(r)≤−c′S_d(0)≤−c''logY，而 S_d(r) 有统一正下界和有界上方。logY=loglogX+O(1)；两均值合并，在 c>0 充分小后主项 ≤−c' X² loglogX/d，已证幂余量甚至吸收乘 loglogX 的 arithmetic error。h≥0，得到本节主定理。模数可任意固定小幂率，但未证 d≥X^1/4。

若进一步用 GRH 所含 RH 对完整窗 k=0 R2 的点态 O(Nlog²N)（每个 T 块 O(Tlog²T)，dyadic 聚合），负加权平均 X²loglogX/d 至少迫使 ≫_{κ} X^{1−κ}loglogX/log²X 个真偶数满足上述比值阈值；任意固定 κ∈(0,1/4) 皆可。这些依旧计 raw critical 谱污染点，不是 Goldbach exception count。没有把条件定理改称无条件结果。

本报告独立数学核查通过；上下文 Lev. GRH 仍作为逻辑假设，不由本项目 Lean 验算、数值或外部形式化报道取代。

