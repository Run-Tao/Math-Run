# C₃ 接力记录 · Codex 30–34 · 2027-01-02

**先读 [34 稿](C3-Codex-34-two-jet-height.md) 和 [30 稿](C3-Codex-30-lattice-height-transfer.md)。** 本轮独立分支为 `codex/c3-two-jet-short-window-20270102`，继承 [PR #14](https://github.com/Run-Tao/Math-Run/pull/14) 的解析输入，未合并 main。内部独立 AI 审稿通过，仍待外部同行评审。

## 全域进展

30 稿在最高 $x$ 次的系数上用二维格的两个向量。最短向量异常时，计数节省 $2\Delta$，足以支付曲线高度损失。注意用 $\min(K,\beta)$ 作格的权重。34 稿在奇数次 $n=2r-1$ 合并函数值与一阶导数，得到模 $L^2$ 的同余。两步一起给出严格候选 $1/3+1/274$ 和极限候选 $4000870140/11872675367$，均允许任意 $X^\epsilon$。这组全域证明不依赖短窗猜想。每个目标对含、去掉 C3-411 的区域都测试了 16,646 类。独立裁切复算也通过。

下一步盯住 34 稿末的 $(i,j,r,f,n_0)=(7,4,4,4,7)$。在给出的角点，两个代价关于宽度的斜率异号。需限制同余左端为非零 $L^2$ 倍数的情形，或改变曲面预算。不能假定导数项小于 $v$。只改细分宽度无效。端点仍有非持久曲面成本。

## 两个独立的未解问题

* [31 稿](C3-Codex-31-near-triple-transfer.md) 在 $X=Z^{99}$ 的临界盒，把真三元组目标缩到所有标签距离都大于 $Z^{111/10}$ 的非共线三元组，保留 Codex 26 两种 gcd 条件。剩余充分目标为 $L_{\rm sep}\ll Z^{35+\epsilon}$。只有一对近时须通过稠密纤维论证。不能把真方程的点数界用于放宽的 C3-543。
* [32 稿](C3-Codex-32-centered-short-window.md) 保留真实 $a,b,c$、对角扣除和 $M\nu/c^2$，先精确折叠 $j$ 再按 $c$ 滑动短窗。直接目标是式 (3) 的非零一次和 $\ll Z^{34+\epsilon}$，原始权重尺度 $Z^{60+\epsilon}$。更强的充分条件是删项后的式 (8) $\ll Z^{46+\epsilon}$。须保留负背景项。不能从完整矩代入。[33 稿](C3-Codex-33-masked-traces.md) 给出真实四阶迹与双模六阶迹，后者的 $t$ 权重必须与频率无关。固定 $t$ 的射影作用保留二点集，不能直接套用子群逃逸。

## 协作者快照与独立审稿

本地 Gemini 第 12 轮为 b67947e，采用 [Dot 修订审稿](https://github.com/Run-Tao/Math-Run/blob/08714a4ec4a2ef1066f67656501a6cec4f091403/carmichael/research/2027-01-02/C3-546-gemini-round12-corrected-restricted-audit.md) 的适用范围。没有重做低 gcd 双平面路线。[Antigravity R6](https://github.com/Run-Tao/Math-Run/pull/13) 共线删除在 31 稿内重证。本地 R7 的曲面限制仍需考虑。Dot 后续快照 [6646f0e](https://github.com/Run-Tao/Math-Run/tree/6646f0ede4ca8fcc84f6ffc917195026a5f50e33/carmichael/research/2027-01-02) 已到 C3-566。C3-562 与 566 处理单行投影，不能与这里的配对矩叠加。

2027-01-02 独立 AI 审稿组 audit 已检查 30–34 稿、脚本和 Lean 范围。初稿 31 把首项有限差分算成了常数项估计。现已改用 $U(0)$ 的拉格朗日外插并经复查。第二份裁切程序同步改为三个仿射下界的最小值。34 稿两候选另经 14 个裁切顶点复算。Lean 仅含 12 条选定代数或有限引理，无解析形式化。

## 复现

在本目录执行以下命令。实跑记录见 [30–33](30-33-verification.txt) 和 [34](34-verification.txt)。Python 3.13.9 和 Lean 4.19.0 均退出 0。

~~~text
python -I -B check_lattice_transfer.py
python -I -B check_lattice_clipping.py
python -I -B check_small_label_triples.py
python -I -B check_centered_traces.py
python -I -B check_two_jet_transfer.py
lean C3LatticeShortWindow.lean
lean C3OddJet.lean
~~~
