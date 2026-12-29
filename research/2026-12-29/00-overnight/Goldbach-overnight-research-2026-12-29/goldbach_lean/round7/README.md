# 第七轮：截断尾负正质量的有限障碍

## 验证状态

发生云电脑重启前，CutoffSigns.lean 已使用 Lean 4.19.0 和 mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b 实际编译，工具明确返回退出码 0；7 条定理的公理依赖只有 propext、Classical.choice、Quot.sound，没有 sorryAx。归档开始前云电脑断开并重置、原本地源码文件未保存到持久存储。本包中的源码系从此前实际编译时发出的源文件创建命令逐字恢复，编译输出从实际工具回执重录，**并非一次新执行所生成的原始日志**。本恢复环境未重装 Lean，故尚未对恢复文件重新编译；要取得本恢复版本的新认证日志，请依下面命令重跑。RECOVERED-CHECK.txt 是恢复记录，SHA256.txt 只校验此时恢复源码的内容。

## 有限代数与次序结构

设 W、P、V 是任意实权（P 可以变号），L=W−P；记 L⁺=max(L,0)，L⁻=max(−L,0)。

对有限索引窗 s、任意配对映射 j、子集 good⊆s，只在 good 的索引 n 上假设：

    W(n)=0,
    W(j(n))=V(j(n)), P(j(n))=0, V(j(n))≥0.

则 L⁻(n)≥P(n)，L⁺(j(n))=V(j(n))，所以

    Σ_(n∈good) P(n)V(j(n)) ≤ Σ_(n∈s) L⁻(n)L⁺(j(n)).

不假定 P 或 W 全局非负，右端全项非负。若窗中正负两交叉质量相等，则 Total=Same−2 Cross，其中 Same 为同性质量和，Cross 为负正交叉质量。当 Cross≥G−ε 且目标 Total≥−(1−η)G 时，必须有 Same≥(1+η)G−2ε。这是补偿所需的必要质量，不是真实 Same 的下界。另证 rank-one 参数缩放 (2t−t²)G≤G（G≥0）。

用 W=Λ、V=大素数权、j(n)=N−n 时，仍需独立数论估计给出 good 中混合权和的主项量级与误差。本有限代数不是强哥德巴赫猜想的证明，也不排除依靠正负抵消的其它筛法。

## 复现

    lake update
    lake exe cache get
    lake env lean CutoffSigns.lean

已固定 Lean 4.19.0 与 mathlib 精确提交。原始编译环境因重启丢失。
