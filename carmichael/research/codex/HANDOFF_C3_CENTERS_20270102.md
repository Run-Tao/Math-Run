# Codex 35 起的接力记录 · 2027-01-02

## 21:35 · 中心计数，第一轮

[35 稿](C3-Codex-35-odd-center-incidence.md) 把 34 稿的值与一阶导数合并同余再作实数近似。给定一对 $(a,b)$，若奇数次列高度比旧下界多至多 $e\le(\gamma-u)/2$，能容纳这类曲线的中心数至多 $O(X^{2e})$。严格候选 $1/3+1/278$，极限候选 $49560377/147097888$，四轮覆盖各 29,155 类，待独立复核。运行 `python -I -B check_odd_center_transfer.py`。

新临界型为 $(9,5,5,5,9)$。尝试把最高 $x$ 次列的二元格表示与奇数次 $p_n\equiv-v\zeta\bmod L$ 合用，特别注意同一总体中两个异常计数不能独立相乘。另两条线从 32 稿式 (8) 与 31 稿分离三元组开始。Dot C3-568 是单行投影，Antigravity PR #18 为待审稿。

## 21:48 · 第 36 稿已独立复核

[36 稿](C3-Codex-36-joint-lattice-reconstruction.md) 通过最高两列的公共系数重构 $(a,b)$，再用实数近似限制中心，同步支付短向量亏损。独立审稿对第 35、36 稿均给出 PASS，均以早先解析输入为条件。两套有理数枚举在放宽区域 14 个顶点、原始 18 个顶点和加 C3-411 的 37 个顶点上通过，严格候选 $94/279=1/3+1/279$，固定参数下的临界值 $18612027353/55242899068$。曲线等号只剩 $(9,5,5,5,9)$。有限差分节点依审稿建议移至 37–39。运行 `python -I -B check_joint_lattice_transfer.py --whole`。尚未得到 $1/3$。

下一轮尝试把分离三元组限制到更小公因子，并保留短窗的精确中心化。审稿通过前留本地，公开时只进独立草稿分支。

## 21:59 · 等差数列上的分离删项

[37 稿](C3-Codex-37-progression-triple-pruning.md) 用 $a=a_i+dx$ 和固定 $(b,c)$ 的模 $s=b+c$ 格，对每条纤维同时控制允许的等差数列。全域 11 个不同顶点、331,721 类的有理数证书把剩余三元组的统一公因子上限推进到 $Z^{108/25}$。在临界盒要求 $|a_i-a_j|/(|a_i-a_j|,s a_i)>Z^{278/25}$，从而三对公因子均小于 $Z^{47/25}$。保留 26 稿的旧小门槛。运行 `python -I -B check_progression_triples.py`。第 37 稿独立审稿中。这个转移控制有坏对的重纤维对单计数的贡献，未估出剩余三元组。

inspirer 正补充第 38 稿的短 $k$ 差方案，未审。Gemini 本地仍为 b67947e，Antigravity #18 仍为草稿。未使用未审稿改善全域指数。

## 22:04 · 独立复核完成，发布批次 35–38

[35](C3-Codex-35-odd-center-incidence.md) 与 [36](C3-Codex-36-joint-lattice-reconstruction.md) 为沿用 #14、#16 解析输入的全域候选。[37](C3-Codex-37-progression-triple-pruning.md) 与 [38](C3-Codex-38-short-k-transfer.md) 为真方程三元组的已证删项，依赖同一行列式框架。第 38 稿由 inspirer 推导。四稿通过独立 AI 审查，待外部人工同行评审。

- 严格候选 $94/279$，当前固定参数的边界 $18612027353/55242899068$。Dot 的[二进细化](https://github.com/Run-Tao/Math-Run/blob/0b0b37161b6ced7fe91df58c7ec6758b48662e16/carmichael/research/2027-01-02/C3-sparse-odd-center-dyadic-281-over-834.md) 也得到 $281/834$。见其[曲面方法的限制](https://github.com/Run-Tao/Math-Run/blob/0b0b37161b6ced7fe91df58c7ec6758b48662e16/carmichael/research/2027-01-02/C3-surface-model-floor-2520.md)。现有模型只提高曲线高度无法推出端点。
- 临界盒真方程可同时要求第 37 稿的公因子和归一化距离限制、三对 $|k_i-k_j|>Z^{(85-5\sqrt{247})/3}$。先删第 38 稿的例外顶点，再控制公因子及近邻密集纤维。第 37 稿每个顶点可删的伙伴数按纤维共同上界加总，允许在删去该类重纤维后使用。仍需非共线三元组 $Z^{35+\epsilon}$，更一般的目标是第 37 稿式 (1)。
- 独立审稿人 audit 对第 35 稿复核了中心误差、短向量亏损叠加和 14 个放宽顶点，对第 36 稿复核了整性、零坐标、除数恢复和未重复扣减。第 37 稿以独立裁切及行列式有限差分重算 331,721 类。第 38 稿核实了两空间的行列式、算术估值、乘法核、两类例外及 64,675 个细分分支。第 36 稿采纳有限差分节点修订后再运行，峰值不变。
- [验证回执](35-38-verification.txt) 包含所有命令与实际输出。[Lean](C3JointProgression.lean) 五条仅覆盖整除、非零性、真方程图、两个有限数值。四稿均未宣称 $1/3$。C3-543 的弱投影保留 [32 稿](https://github.com/Run-Tao/Math-Run/blob/914e14fee30915f6fc8fda9dddc78cf577e356aa/carmichael/research/codex/C3-Codex-32-centered-short-window.md) 的独立目标，不能用第 37–38 稿直接代入。
