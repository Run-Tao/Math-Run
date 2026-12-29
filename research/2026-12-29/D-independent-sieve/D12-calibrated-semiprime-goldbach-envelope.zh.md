# D12：短阈值真协方差给出的半素数–真素数联合包络

**无条件，逐个偶 \(N\to\infty\)**。沿用 [D13](D13-unconditional-centered-rough-budget.zh.md) 的 \(L=\log N,S=\mathfrak S(N),P=N-n,w(P)=\Lambda(n),G_\Lambda=\sum w(P)\Lambda(P)\)。令
\[
 Q=\sum_{\substack{p<q,\ pq<N\\(pq,N)=1}}w(pq)\log p.
\]
这是原 B29 的 \(\mathcal Q_{\rm mid}\)，不带额外 AP 密度修正。我们得到
\[
 \boxed{Q+0.316969\,G_\Lambda
       \le (1.859178+o(1))NS.} \tag{1}
\]
它是同一个逐点算术预算的联合真上界，改进半素数单独的 \(4\log2\) 包络；没有达到 \(Q<NS\)，也不能以 \(G_\Lambda\) 的这一上界推出它为正。

## 单个非负平方，不能重复记账

取 \(\theta<1/4\)，\(s_j=j\theta/8,\ j=1,\ldots,8\)。令 \(h:[0,\infty)\to\mathbb R\) 以节点 \(0,s_1,\ldots,s_8\) 作分段仿射插值（\(h(0)=0\)），之后恒为 \(h_\infty=h(\theta)\)。有唯一表示 \(h(x)=\sum b_j\min(x,s_j)\)，系数允许负（左右斜率落差）。写同一个物理平方
\[
 H(P)=\frac1L\Big(\sum b_j F_{s_jL}(P)\Big)^2.
\]
令 \(I\) 包含 \(n,P\ge N/L^{10}\) 的中央区间；\(|I|=N(1+o(1))\)。由 [B42 §1 (1)](../42-short-ramp-quadratic/B42/B42-unconditional-true-short-ramp-covariance-zh.md)，所有 \(s_i+s_j<1/2\)，有
\[
 \sum_{\substack{n\in I,(P,N)=1}}w(P)\mu^2(P)H(P)
  = (NS+o(NS))\int_0^\theta h'(x)^2\,dx.
\]
等式来自 \(\sum b_i b_j \min(s_i,s_j)=\int h'^2\)；若右积分为零则左亦为零。没有用 polynomial marker 或 unmarked 额外条件。\(n,P\) 中任一小于 \(N/L^{10}\) 的数组总数 \(O(N/L^{10})\)；对下面固定层 \(Q,G_\Lambda\) 权至多 \(O(L^2)\)，故可删端部。真 prime powers 一端补进 \(G_\Lambda\) 的误差 \(O(\sqrt N L^3)\)，非unit的非零样本只有 \(n=q^a,q|N\)，数目 \(O(L^2)\)。以下各不等式只在同一正平方中保留互斥层，不把校准额度用两次。

- 素数层 \(P\) 在中央时 \(F_{s_jL}(P)=s_j L\)，故 \(H(P)=Lh_\infty^2\)。用 \(\log P=L+O(\ell),\ell=\log L\)，以及二维 Selberg upper 给的 \(\sum_{P\ {\rm prime}}w(P)\ll NS/L\)，可取出 \(h_\infty^2G_\Lambda+o(NS)\) 的真实 prime 信用。
- 半素数层中央 \(P=pq\) 时 \(q\ge\sqrt{P}\)，所以对所有 j 精确 \(F_{s_jL}(pq)=\min(s_j L,\log p)\)。记 \(r=\log P,\ x=(\log p)/r\le1/2\)。因 \(|L-r|=O(\ell)\) 且 \(h\) bounded Lipschitz，\(H(pq)=r h(x)^2+O_h(\ell)\)。求上界时将 \((\log p-H(P))_+\) 加回而较小的负差不加，即逐样本真上界 \(\log p\le H(P)+(\log p-H(P))_+\)。在 \(p>N^\alpha\) 的固定紧层，实算术样本权总量 \(\sum w(pq)\ll_\alpha NS/L\)，故所述 \(O_h(\ell)\) 求和可忽略：此取界可由 D8 的紧区域 fixed-layer Selberg 上筛施于 degree-one 权 \(r\) 后除 \(\min r\)，其中紧角域 \([(\alpha/2),1/2]\) 可用非负连续大函数覆盖。对 \(p\le N^\alpha\)，不保留其 H 信用，原 \(Q\) 的绝对贡献由 [D7 §4 小因子删除](D7-fixed-layers-and-favorable-four.zh.md) \(\ll\alpha NS+o(NS)\)。先 \(N\to\infty\)，后 \(\alpha\downarrow0\)。

在平方主预算之外，半素数剩余直接用 D8 固定层真实算术上筛，仅此一步付常数 4。对正部物理函数 \(r(x-h(x)^2)_+\) 用有序二角域 \(0<x\le1/2\) 的 \(d\mu_2=dx/[x(1-x)]\)，得
\[
 \limsup_{N\to\infty}\frac{Q+h_\infty^2 G_\Lambda}{NS}
 \le U(h):=\int h'^2+4\int_0^{1/2}
          \frac{(x-h(x)^2)_+}{x(1-x)}\,dx. \tag{2}
\]
无需假设 \(Q,G_\Lambda\) 各自取到任何极限。取上述几何的纵坐标
\((0,107,200,279,346,402,456,509,563)/1000\)。对固定 \(\theta<1/4\) 用 (2)，再令 \(\theta\uparrow1/4\)；纵坐标固定，故 \(h_\infty\) 不变，能量显然连续，被积式上界 \(1/(1-x)\) 故 dominated convergence。未在 \(s_i+s_j=1/2\) 端点偷用 BV。

## 整数证书

[verify_d12.py](verify_d12.py) 不用浮点搜最优，仅以有理数验证选定 witness 在 \(\theta=1/4\) 的上界。等宽 \(2^{-16}\) 格上，使用 \(h\) 单调、右端分母 \(1-x\) 最小及 \((1-h(x)^2/x)_+\) 的上包络，每项向上取整到 \(10^{-18}\)。结果：
\[
 \int h'^2=8521/6250,\quad h_\infty^2=316969/10^6,\quad
 \int (x-h^2)_+\,d\mu_2 \le 24790883281802877/(2\cdot10^{17}).
\]
从而 \(U(h)\le92958883281802877/(5\cdot10^{16})<1.859178\)。这是一个可行界，并非最优性声明。

## 同一平方还可校准六因子（不会重复计算）

定义 \(\mathcal V_6\) 为原 unmarked 真 squarefree unit 的六因子中心正部（或 pure rough 版本，D13 的两向删除给同阶 \(o(NS)\)）。令 \(J_h(x)=\sum b_jR_{6,s_j}(x)\)，\(R_6=R_{6,1/2}\)。仍只支付式 (2) 中**一次**的 \(\int h'^2\)。把六因子真实样本的 H 信用保留于原正总和，和 prime、semiprime 层互斥，再对残量用各自的 fixed-layer upper：
\[
 \limsup\frac{Q+\mathcal V_6+h_\infty^2G_\Lambda}{NS}
 \le U(h)+4\int(R_6^+-J_h^2)_+\,d\mu_6. \tag{3}
\]
理由和前段相同：先在 \(p_{\min}>N^\alpha\) 上用 \(H(P)=r J_h(x)^2+O_h(\ell)\)，有界连续角度、分段仿射 ramp；固定 \(\alpha\) 的紧角域有有限测度，样本总权 \(O_\alpha(NS/L)\)。再用 D7 六因子中心的 pointwise 小因子绝对删除，及正残余≤\(R_6^+\) 的积分界，通过 \(\alpha\downarrow0\)。不声称中心以外的小因子 \(H\) 也能删除；本论证只丢弃其非负项。上式严格优于将 (2) 与 \(4\int R_6^+\) 各自相加：在所有 \(x_i=1/6\) 处 \(R_6=1\)，而 \(J_h=6h(1/6)-5h_\infty\ne0\)（因 \(s_j\le1/4<2/6\)，这里只留下 singlet 截断）；二者连续，在附近开集给非零受益。节点逼近 \(\theta\uparrow1/4\) 同样用 dominated convergence。此严格改善不被冒称足以证明 Goldbach。