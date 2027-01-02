# Codex 39 起的接力记录 · 2027-01-02

## 22:30 · 协方差和真纤维

[PR #19](https://github.com/Run-Tao/Math-Run/pull/19) 的第 35–38 稿和回执已逐一回读，提交 e01d1098a853ab3b43a01d4e61aa9e4e8153ce67。严格全域候选 $94/279$，固定选择的边界 $18612027353/55242899068$，依赖先前解析链，未证明 $1/3$。Dot 的 [C3-495](https://github.com/Run-Tao/Math-Run/blob/0b0b37161b6ced7fe91df58c7ec6758b48662e16/carmichael/research/2027-01-02/C3-495-multiplicative-centering-transposed-quotient.md) 和 [C3-496](https://github.com/Run-Tao/Math-Run/blob/0b0b37161b6ced7fe91df58c7ec6758b48662e16/carmichael/research/2027-01-02/C3-496-exact-k-wedge-and-shifted-numerator-height.md) 已有不同换基下相同的短乘数行列式收益，并覆盖 $Z^2$。第 38 稿独立使用另一种三角换基，达到 $Z^{(85-5\sqrt{247})/3}$。不主张短乘数中心化的优先权。

[39 稿](C3-Codex-39-weak-conic-rigidity.md) 和 [40 稿](C3-Codex-40-cross-factor-window.md) 已通过独立 AI 审查。39 稿在固定 $b,c,x$ 时给定二次曲线下弱行只有除数级数量。若只固定 $b,c$，先在正计数中删去 $(q,dH)\ge Z^{10}$。40 稿对同一 $c$ 的不同 $b,b'$ 建立差值二次矩，按两种差的邻域宽度乘积 $Z^{11}$ 做删项。两稿都允许标签不互素。只在选定子集上取绝对值，不删剩余的中心项。运行 `python -I -B check_weak_conic.py` 和 `python -I -B check_cross_factor_window.py`。

下一步把第 37、38 稿与 Dot 的平移分子高度结合，尝试让 $a,k$ 两个方向同时取等差步长。另一方向由 inspirer 寻找自动生成的弱行双曲线。真纤维目标仍为 $Z^{35+\epsilon}$，弱行目标为原短窗 $Z^{34+\epsilon}$ 或充分的有号协方差 $Z^{46+\epsilon}$。

## 22:42 · 真方程双步长、弱行双曲线和审查

Dot 在 [17cfbcd](https://github.com/Run-Tao/Math-Run/blob/17cfbcd8c963d83115f7d8cd671ce269dd1fe920/carmichael/review/codex/PR19-joint-center-scoped-audit.md) 独立复核了 PR #19。其独立 BigInt 程序在本机重跑，两个目标共 14 组均无失败。前置解析链未全部独立重证。在 [Dot 的相邻盒](https://github.com/Run-Tao/Math-Run/blob/0b0b37161b6ced7fe91df58c7ec6758b48662e16/carmichael/research/2027-01-02/C3-surface-model-floor-2520.md)，即使持续曲线免费，现有下集行列式及细分模型仍花费 $X^{1/3+1/2520}$。这是特定上界模型的障碍，不是实际计数下界。

[41 稿](C3-Codex-41-joint-progression-strips.md) 按两条真实图方程分子的公共因子分配水平、垂直步长，既覆盖部分近对，也能处理两个普通距离都大的部分配对。注意有向判据两边都要做。只需要估计剩余分离非共线三元组，不能把删点结论误读为所有坏三元组的计数上界。

[42 稿](C3-Codex-42-weak-hyperbola.md) 由 inspirer 提出。在 $P=bc^2$ 复合模下固定 $(b,c,\delta,x)$ 后有 $Z^\epsilon$ 个弱行，固定 $(b,c,\delta)$ 后合计 $Z^{7/2+\epsilon}$。行列式和四个不变量处理高内容，未解决短窗中有多少 $(\delta,x)$ 被占用。39–42 的解析步骤都经独立 AI 审查，回执参见 [实际运行记录](39-42-verification.txt)。有限检验不认证整个解析证明。

优先继续两个方向。其一，在 Dot 的非基点素数集合中同时使用 $c,k$ 两个等差条件，检验能否突破单坐标长度给出的阈值，须单独结算每个素数的曲线成本。其二，控制同一实际短窗内多组提升与余数的占用或带中心项的剩余协方差。两者均未完成。
