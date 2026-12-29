# 第五轮：匹配剩余类位置矩与中心相位恢复的代数证书

## 精确有限 Prouhet 模型（MidpointExample.lean）

选取 B₊=[0,3,5,6]、B₋=[1,2,4,7]，C=[0,2,3]，L=3、P=191、K=W=12。支持点取 n=1+4((L+j)P+c+Kb)，j=0,1,2。目标固定 N=2+4((3L−1)P+3)=6126。

Lean 内核的普通 `decide` 与列表等式证明验证：

- 两列均有 36 个不同点。
- 对 q∈{1,2,3,4,6,12}、0≤r<q、0≤k<3 的每个组合，两列在剩余类 r mod q 的 k 阶位置矩完全一致。共 84 个矩，无浮点运算。
- 目标 N 的有序加法系数分别为 6 和 0。
- d=36 的两组差值频数都是 3，但对应的中心中点矩 Σ_{u−v=d}(u+v−N) 分别为 1584 和 432。
- 对 f=(1,3,2)、N=1 的另一个例子，逐项展开完全准确：C 的 Laurent 系数按 d=-2,…,2 为 [2,9,14,9,2]；M 的为 [2,12,20,12,2]。

本文件未再次检查这个 36 点例的全体差值多重集；其全频保幅来自第四轮已核验的一般有限多项式反射恒等式。该模型不是素数或黎曼零点。

## 一般中心相位公式（PhaseRecoveryAlgebra.lean）

对任意有限索引集、实数 x_i、复数 z_i，令 F=Σ z_i、G=Σ x_i z_i，数学应用中 z_i=f_i exp(ix_iα)，F'=iG。Lean 核验：

- C=Σ_{i,j}z_i conj(z_j)=|F|²；
- M=Σ_{i,j}(x_i+x_j−N) z_i conj(z_j)=G conj(F)+F conj(G)−N|F|²=2 Im(F' conj(F))−N|F|²；
- 对 F≠0，中心数值的对数导数的代数表达精确等于 iM/C（见 centered_phase_rate）。

所以在解析证明中，中心化相位 U=exp(−iNα)F/conj(F) 的导数满足 U'=i(M/C)U。这个导数推导、积分初值唯一性、在任意真实零点的可去延拓等完整解析论证不在 Lean 文件中；文件只证明所用代数部分。不可把完整 phase recovery 积分式误报为已经形式化。

附具体 f=(1,3,2) 的实零点测试，取 t=cos α，由上方已核验的 Laurent 系数得

    C(t)=14+18t+4(2t²−1)=(2+2t)(5+4t)
    M(t)=20+24t+4(2t²−1)=(2+2t)(8+4t).

Lean 验证共同因子消除的精确商。t=−1 时延拓分母 1 不为零、延拓值恰为 4。这里没有形式化极限和连续性。

## 复现及范围

本包包含 15 条公开定理（MidpointExample 6，PhaseRecoveryAlgebra 9）。使用 Lean 4.19.0、mathlib 提交 c44e0c8ee63ca166450922a373c7409c5d26b00b。

    lake update
    lake exe cache get
    lean MidpointExample.lean
    lake env lean PhaseRecoveryAlgebra.lean

MidpointExample.lean 仅需 Lean 自带 Std。CHECKED.txt 附最终实际重跑、公理依赖与 SHA-256；不存在 sorryAx、native_decide 或自定义数学公理。没有证明真实素数的中点矩界、任意阶模分布的解析反模型、或强哥德巴赫猜想。
