# D13：无条件的中心一阶矩及有限层有符号哥德巴赫归约

**结论范围。** 以下是库内 D9–D11 所给真实算术上筛、以及经典 Bombieri–Vinogradov (BV) 的推论，不使用 GRH、双零点交换、数值随机性，也不假设目标整数避开异常集。它不是强哥德巴赫证明。核心区别是：靠近中心的**有符号一阶矩**用 BV 求，跨到中心只花一个有证明的**绝对位移模**；全体层的截断则用独立的**绝对尾**。不认领平方根截断思想本身的优先权。

令 \(N\to\infty\) 遍历偶数，\(L=\log N,\ell=\log L,\ S=\mathfrak S(N)=2C_2\prod_{p|N,\ p>2}(p-1)/(p-2)\)。固定 \(0<\sigma<1,\ y=\exp(L^\sigma)\)。令 \(\mathcal U=\{1<P<N:(P,N)=1,\mu^2(P)=1,P^->y\}\)，权 \(w(P)=\Lambda(N-P)\)，
\[
 F_z(P)=\sum_{d|P}\mu(d)(z-\log d)_+,\qquad R(P)=F_{\frac12\log P}(P).
\]
定义 \(G_\Lambda=\sum_{1\le P<N}w(P)\Lambda(P)\)，以及 \(T_k^{r}=\sum_{P\in\mathcal U,\omega(P)=k}w(P)R(P)\)。逐个充分大偶数的**无条件渐近恒等式**为
\[
 \sum_{P\in\mathcal U}w(P)R(P)=NS+o(NS),\qquad
 \tfrac12G_\Lambda+\sum_{k\ge2,\ 2|k}T_k^{r}=NS+o(NS). \tag{1}
\]
这里 \(o\) 对所有偶数趋零，不是几乎处处。对固定偶 \(K\ge2\)，第二式中删去 \(k\ge K\) 的归一化绝对误差的 limsup 不超过 \(228(100/111)^{K/2}\)；取 \(K=240\) 小于 \(0.001\)。第 4 节对应到原 B29 的 unmarked 支撑。

## 1. 低于一半的 rough 一阶矩，无条件逐点

固定 \(0<\theta<1/2\)。声称对任意固定 \(A>0\)，
\[
 M_\theta=\sum_{P\in\mathcal U} w(P)F_{\theta L}(P)=NS+O_{A,\theta,\sigma}(NL^{-A}). \tag{2}
\]
先在 rough 支撑去掉 squarefree 限制：非 squarefree 的候选数 \(\le N\sum_{m>y}1/m^2\ll N/y\)。用 \(|wF|\le L^2\tau(P)\)、\(\sum_{P\le N}\tau(P)^2\ll NL^3\)，误差 \(O(NL^{7/2}/\sqrt y)\)。是否含 \(P=1\) 的差别 \(O(L^2)\)。记 \(\Pi=\prod_{p\le y,p\nmid N}p\)；在 unit 集上 \(P^->y\) 等价 \((P,\Pi)=1\)。将 \(F\) 暂写成只取 \((d,N)=1\) 的形式，在 unit 集上无差别。随后放开 unit：非零权非 unit 必须 \(N-P=q^a,\ q|N\)，共有 \(O(L^2)\) 个；用 \(\tau(P)\ll_\epsilon N^\epsilon\) 即可忽略。禁止把非unit剩余当作 reduced AP；现在 \(d,v\) 的互素条件均保留在展开中。

用 \(J=\lceil C_A\ell\rceil\) 的 inclusion–exclusion 替代 \(\mathbf1_{(P,\Pi)=1}\)，包含 \(\omega(v)\le J\)。截断误差绝对值至多 \(\sum_{v|\Pi,v|P,\omega(v)=J+1}1\)；对有符号 \(F\) 取绝对后，
\[
 |\mathrm{Err}|\le L^2\sum_{v|\Pi,\omega(v)=J+1}\sum_{v|P\le N}\tau(P)
 \ll NL^3\,\frac{(2\sum_{p\le y}1/p)^{J+1}}{(J+1)!}.
\]
用到 \(\tau(vm)\le\tau(v)\tau(m)\)，平方自由 \(v\) 下 \(\tau(v)=2^{\omega(v)}\)。由 Mertens、Stirling 及 \(\sum_{p\le y}1/p=\sigma\ell+O(1)\)，取 \(C_A\) 充分大便是 \(O_A(NL^{-A})\)。保留各 \(v\le y^J=N^{o(1)}\)。

展开得到 \(n=N-P\equiv N\bmod [v,d]\)。模数 \(q=[v,d]\le N^{\theta+o(1)},(q,N)=1\)，附带的权重绝对值每项 ≤\(L\)，每模数重复至多 \(\tau(q)^2\)。经典无条件素数 BV 作用于 \(\psi(N-1;q,N)\)，将各项替代为 \(N/\phi(q)\) 总损失 \(O_A(NL^{-A})\)（端点 \(N-1\) 对 \(N\) 的 main 之差同样可吸收）。具体，令 \(E(q)=\max_{(a,q)=1}|\psi(N-1;q,a)-N/\phi(q)|\)。低 \(\tau(q)^2\le L^B\) 用能取任意 log 省量的 BV；余模以 \(E(q)\ll NL^2/q\)、\(\sum_{q\le N}\tau(q)^4/q\ll L^{16}\) 上界，给 \(NL^{18-B}\)。这一步对随 \(N\) 移动的 residue \(a=N\bmod q\) 亦成立。

设 \(X=N^\theta,\ T_Q(u)=\sum_{m\le u,(m,Q)=1}\mu(m)\log(u/m)/\phi(m)\)。固定 \(v\)，作 \(d=sm,\ s=(d,v)|v,\ (m,Nv)=1\)。平方自由 \(d,v\) 给 \(\phi([d,v])=\phi(v)\phi(m)\)。故 (2) 左边除 N 后主部精确为
\[
 \sum_{v|\Pi,\omega(v)\le J}\frac{\mu(v)}{\phi(v)}
        \sum_{s|v}\mu(s)T_{Nv}(X/s). \tag{3}
\]
关键在于内层极限与 \(s\) 无关。

**均匀 Euler 引理。** 对偶 \(Q\le N^2,\ N^{\theta/2}\le u\le N\)，有 \(T_Q(u)=\mathfrak S(Q)+O_{A,\theta}(L^{-A})\)。为便于复核，Dirichlet series 分成 \(\zeta(1+z)^{-1}H_Q(z)\)。在 \(H_Q\) 中，\(p^j\) 的系数 \(h_Q(p^j)\) 对 \(j\ge1\) 分别为 \(p^{-j}\)（\(p|Q\)）和 \(-p^{-j}/(p-1)\)（\(p\nmid Q\)）；系数乘性，Euler 乘积 \(H_Q(0)=\mathfrak S(Q)\)。有 \(\sum|h_Q|\ll Q/\phi(Q)\ll\ell\)；在 \(\xi=1/\ell\) 时 \(\sum|h_Q(m)|m^\xi\ll L^{O(1)}\)：不整除 \(Q\) 的质数绝对可和；整除 \(Q\) 且 \(p\le L^2\) 用 \(p^\xi\le e^2\)、Mertens；其余至多 \(2L/\log2\) 个且 \(p^{-1+\xi}\ll L^{-2+2/\ell}\)。因此 \(m>\sqrt u\) 的尾在卷积中亦为 \(O_A(L^{-A})\)，因基础 log 和至多 \(O(L^2)\)。对 \(m\le\sqrt u\) 用经典 ζ 零点自由区 PNT 及分部求和：\(\sum_{d\le v}\mu(d)\log(v/d)/d=1+O(\exp[-c\sqrt{\log v}])\)；常数 1 是 \(\zeta(1+z)^{-1}/z\) 在0的值（等价 \(\sum\mu(d)/d=0,\ \sum\mu(d)\log d/d=-1\)，由同一 PNT 收敛）。卷积立即得引理，不需假设广义黎曼猜想。

现在 \(Nv\le N^{1+o(1)}\)、\(X/s\ge N^{\theta-o(1)}\)。将引理用于 (3)，误差上的 \(\sum_{v|\Pi}\tau(v)/\phi(v)\le\prod_{p\le y}(1+2/(p-1))\ll L^{2\sigma}\)。仅 \(v=1\) 留下 main；每一个 \(v>1\) 因 \(\sum_{s|v}\mu(s)=0\) 完全消掉。证 (2)。没有断言无条件 BV 跨越 \(1/2\)。

## 2. 恢复精确中心，两个极限次序不能颠倒

取固定 \(\theta\in[2/5,1/2)\)，先让 \(N\) 增长。实际 \(P<N/L^{10}\) 的两种一阶矩绝对值都 \(\ll N L^{-7}\)（\(\sum_{P\le U}\tau(P)\ll U\log U\)）。其余径向区间 \(r=\log P=L+O(\ell)\)，而 \(F_{\theta L}(P)\) 在 simplex 上使用的**真实**阈值是 \(s(r)=\theta L/r\)，不是 \(\theta\)。与 \(t=1/2\) 比较时 \(s(r)\in[1/4,3/4]\) 且 \(|s(r)-1/2|\le 1/2-\theta+O(\ell/L)\)，这些常数不依赖于 \(\theta\in[2/5,1/2)\)。

引用 [D11 §2–3，pin 7037be6](D11-all-order-threshold-holder.zh.md) 的已证角度模
\[
 \sum_{k\ge2}\int|R_{k,s}(x)-R_{k,t}(x)|\,d\mu_k(x)\ll |s-t|^{1/16}.
\]
为免混淆，此处并非直接将常数阈值定理套到每个 \(P\)。用 [D9 §1,3,4](D9-all-orders-real-angular-energy.zh.md) / D11 §3 同一个**真实非负盒上筛**于物理函数 \(|F_{\theta L}(P)-F_{\log P/2}(P)|\)。在每个 \(k\le K_N=O_A(\ell)\) 的格盒中，此函数 \(\ll 2^k L\)，oscillation \(\ll k2^k\rho,\ \rho=e^{-\ell^3}\)：每个正部线性项在坐标 \(\log p_i\) 中均满足该 Lipschitz 界；前一项的物理阈值本身是常数。故原盒误差、非主项、实际大阶粗尾与 D11 相同。若盒与本径向区间相交，仅放宽至 \([L-10\ell-O(K_N\rho),L+O(K_N\rho)]\)。ordinary prime integral 的每个径向切片等于 \(e^r dr\int|R_{k,s(r)}-R_{k,1/2}|d\mu_k\)；不把 \(s(r)\) 拿出积分。D11 的 uniform 模在每个 r 上界，再对 r 积分。结果：rough squarefree 的 **composite** 总绝对位移
\[
 \ll NS(1/2-\theta+O(\ell/L))^{1/16}+o(NS),
\]
其中省略小量对上述紧阈值区间可统一取；取子集 unit 不伤上界。对 prime \(P\) 在宏观区间，\(F_{\theta L}(P)=\theta L,\ R(P)=r/2\)。经典两线性形式 Selberg 上筛 \(\#\{P,N-P\ {\rm prime}\}\ll NS/L^2\)；反射为真正幂 \(q^a,a\ge2\) 的非 prime 数目 \(O(\sqrt N L)\)。故 \(\sum_{P\ {\rm prime}} w(P)\ll NS/L\)，素数层位移成本 \(O(NS(1/2-\theta+\ell/L))\)。

与 (2) 合并，得归一化中心误差的 limsup \(\ll (1/2-\theta)^{1/16}\)。**此后**才取 \(\theta\uparrow1/2\)，证 (1) 第一式。无需 \(O_{A,\theta,\sigma}\) 在 \(\theta=1/2\) 一致。

## 3. 中心分层和有限阶必要障碍

对素数 \(P\)，\(R(P)=\log P/2\)；小素数 \(P\le y\)、非unit、以及补进 \(G_\Lambda\) 的 proper powers 的合计 \(o(NS)\)，分别由 \(yL^2,\ N^{o(1)},\ O(\sqrt N L^3)\) 界控制。对 squarefree 的 \(k\ge2\)，中心偶合恒等式 \(R_{k,1/2}=0\)（奇数 \(k\ge3\)）：将一个子集与其补集成对，正部的一阶 affine 部在 \(k\)-重差分中消掉。故 (1) 第二式成立。[D10 (1),(6)](D10-uniform-absolute-factor-order-tail.zh.md) 给出的真算术高阶绝对界正好在此 pure rough 支撑上适用。

**有限充分条件。** 例如对所有充分大偶 \(N\) 都证明
\[
 \sum_{2\le k<240,\ 2|k}T_k^r \le (1-.001-\eta)NS
 \quad(\eta>0\ {\rm fixed}),
\]
便对所有充分大偶 \(N\) 得 \(G_\Lambda\gg_\eta NS\)，剔除至少一端 proper power 的 \(O(\sqrt N L^3)\) 后得到真正 prime+prime。这个强定量充分条件**不等价于**仅有一个真实素数对；要变成全称的强哥德巴赫还要覆盖所得“充分大”的界以下，特别不能用未有效化的阈值自动衔接有限枚举。

反向的必要信号见 [D10 §4](D10-uniform-absolute-factor-order-tail.zh.md)：模板 \(s_k=\int R_k\,d\mu_k\)，\(\sum_{k\ge2,2|k}s_k=1/2\)。若存在无真素数对的偶数无穷序列，则对其中一条无穷子列，某个固定偶 \(2\le k\le162\) 有 \(T_k^{r}/(NS)-s_k>.0054\)。理由是沿原序列 \(G_\Lambda=o(NS)\)，(1) 给所有 signed 层归一和趋 1；真实和模型在 \(k\ge164\) 的绝对尾总和分别至多 \(228(100/111)^{82}+o(1),\ 57(100/111)^{82}\)，而 \(81(.0054)+285(100/111)^{82}<1/2\)。这一必要结论现在**无条件**，不能把它反读成排除了这种上偏。

## 4. 与 B29 的 unmarked 原预算匹配

本节才取 B29/F2 原参数，选 \(0<\sigma<\min(\delta,1)\)。保留 B29 squarefree unit 约束及原 band 标记约定。两种支撑的中心有符号偶层之差实际上是 \(o(NS)\) 的**绝对权**：

1. unmarked 而含因子 \(p\le y\)：直接用 F2 对原 unmarked 集的无条件中心 \(L^1\) 删除。不能对任意 marked 的小因子样本冒用 F2。
2. rough 而 marked：任一定长层 \(k\) 的这种样本包含至少一个原 subpower band 中的因子；bands 上端均为 \(\exp(o(L))\)（若原定义还标记仅因总阶数超随 \(N\) 增长的阈值，则每个固定 \(k\) 最终不受其影响）。故对任意固定 \(\alpha>0\) 和充分大 \(N\)，最小因子 \(\le N^\alpha\)。[D7 小因子引理](D7-fixed-layers-and-favorable-four.zh.md) 的**逐个 \(N\)** 非负真实 upper 为 \(O_k(\alpha[1+\log(1/\alpha)]^{k-2}NS)+o(NS)\)，不使用其几乎处处渐近。故先固定偶数 \(K'\)，逐层 \(k<K'\) 先 \(N\to\infty\) 后 \(\alpha\downarrow0\)。对于所有 \(k\ge K'\) 用 D10 的 pure rough 绝对尾 \(228(100/111)^{K'/2}+o(1)\)；最后 \(K'\to\infty\)。k=1 总是 unmarked，奇合数阶的中心为零。

尤其 k=2 原阈值下没有标记，令 \(\mathcal Q_{\rm mid}=\sum_{p<q,\ pq<N,\ (pq,N)=1}\Lambda(N-pq)\log p\)（\(p,q\) 为素数），即原 semiprime 权，**没有**额外局部 Euler 乘子。令 \(\mathcal V\) 是 B29 unmarked 真实偶阶 \(k\ge6\) 的正部，\(\mathcal W^-\) 是全部 unmarked 偶阶 \(k\ge4\) 的负部绝对额；\(R_2=\log p\)，\(R_4\le0\)。由 (1) 得到
\[
 \tfrac12G_\Lambda=NS-\mathcal Q_{\rm mid}-\mathcal V+\mathcal W^-+o(NS).
\]
同一固定低阶偏差必要信号可将 \(T_k^r\) 换为 B29 的 unmarked signed 层。去掉 GRH 的是**此最终预算恒等式与必要信号**，没有断言 B29 早期零点谱主张、其它 GRH 附件、或零点振荡原式随之无条件成立。本笔记未给出排除有限低阶上偏的算术定理。