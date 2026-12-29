# 去掉固定径向块限制：全原窗两端的无条件聚合

本稿是 endpoint-natural-sectors.md 的加强；本稿允许 $S=\gamma_1+\gamma_2$ 的全部高度范围，包括 $S=o(N)$。$W_0$ 光滑、固定紧支，$W_m=W_0(1-P_N)$，原稿的窗口满足 $\eta\ge N^{-1/2}$、有限重叠、固定支集内有 $O(Q^2)$ 个中心；$M=1$ 或 $1+Q$。取固定 $\chi\in C_c^\infty(\mathbb R)$，在零附近可以等于 1，令 $1\le H\le cN$，其中 $c$ 使 $\chi(p/H)$ 的正半轴支集在 $p\le N/3$。写 $p=N\gamma_1/S$。对真实零点与真实 Gamma 核，无条件有
\[
 \boxed{\ \left|\sum_{\gamma_1,\gamma_2>0} K_N(\rho_1,\rho_2)W(S/N)\chi(p/H)\right|
 \ll M(1+H)\log^{11}(2N).\ } \tag{E3*}
\]
另一端交换下标。若原窗取共轭对称，还可把负同号侧加回来。Corollary：原稿 $Q\asymp N^{1/6}, \eta=N^{-1/2+\sigma}$ 时，任一固定 $\delta>0$、$H\le N^{2/3-\delta}$，两端合计 $o(N^{5/6})$，故这一真实小高度占比区域不能单独造成目标尺度的负尾。没有控制剩余中心比例范围在 individual $N$ 的有号和。

## 1. 尺度不一致的单零点和

高斯所取的高度尺度记为 $B$，而相位的物理尺度记为 $X=e^\ell$。对 $B\ge B_0>1$、$X\ge cB$，有
\[
 \left|\sum_\rho e^{-(z/B)^2}e^{i(\log X+\tau)z}\right|\ll_c\sqrt X\log(2X),\quad |\tau|\le1. \tag{G1}
\]
证：使用无条件偶 Gaussian–Weil 公式。在 $m\asymp x=Xe^\tau$，高斯素数峰宽为 $x/B$，而每个格点的权重至多 $B x^{-1/2}\log(2x)$；高斯求和 $\ll1+x/B$，且 $B\ll x$。故总量 $\ll\sqrt X\log(2X)$。在上方按 $m\asymp2^j x$ 分片，去掉共同的 $\sqrt x$ 后，每片至多 $C B\,2^{j/2}e^{-c B^2 j^2}(\log(2x)+j)$；在下方 $m<x/2$ 时直接用 $O(\sqrt x\log(2x))$ 的未高斯化总权，再乘 $B e^{-cB^2}$. 负频素数峰对 $m\ge2$ 用同样估法或更强衰减。极点项 $\ll\sqrt X$；Gamma 项高斯乘子的总变差 $\ll\log(2B)$，对 $\cos((\log X+\tau)t)$ 作一次分部积分；若 $X$ 为常数则 $B$ 也有界，直接绝对估计。故 (G1) 对 $X/B$ 再大仍成立。

又有
\[
 \sum_\rho e^{-\gamma^2/B^2}X^{\beta-1/2}\ll_c\sqrt{XB}\log^5(2B).
\]
当 $X\ge B$，这仅用 $X^{\beta-1/2}\le(X/B)^{1/2}B^{\beta-1/2}$ 与前稿 Ingham 一阶矩；当 $cB\le X<B$，比较因子是有界常数。由小实频移 $e^{ih\gamma}-e^{ihz}=O(|h|)$（$|h|\le1$）和 $|h|>1$ 时的粗界，混合单和对所有实 $h$ 满足
\[
 \left|\sum_\rho e^{-(z/B)^2}e^{i\log X\,z}e^{ih\gamma}\right|
 \ll_c \sqrt X\,\log^5(2X)(1+\sqrt B\,|h|). \tag{G2}
\]

## 2. 每个径向块的统一估计

在 $S$ 上作固定形状的 smooth dyadic 单位分解。每块 $s=S/T\in[a,b]$，$T\ll N$。若有端部贡献，由 $\gamma_1>0$ 的纵坐标有固定正下界及 $p\ll H$，必有
\[
 T\gg N/H. \tag{E4}
\]
正下界只用 ζ 零点孤立、无实的非平凡零点和任何固定有限高度的零点数有限；不要求计算验证到任何高度。最多 $O(\log(2N))$ 个这样的径向块。

在一块内令 $p'=T\gamma_1/S=(T/N)p$。对中高 $p'$ 的一条自然带，中心 $U\asymp p'\le CHT/N$、宽 $\sqrt U$。置 $r=U/T$, $V=T-U$, $X=Nr$, $Y=N(1-r)$。所用 Gaussian 尺度为 $U,V$，频率中心为 $\log X,\log Y$，比值恰同为 $N/T$。在前稿精确 Gamma 符号定义里，把导出 $\sqrt N$ 的尺度、以及 $S=Nt$ 中的尺度都改成 $T$，但**仍保留**原始 $e^{iS\log N}$，两条外层频率改为 $\log X,\log Y$。因
\[
 S\log N-z_1\log X-z_2\log Y
 =-z_1\log r-z_2\log(1-r),
\]
精确的退相符号以及对复变量的一致导数证明与前稿完全相同。实际 $d_1,d_2$ 位移向量现在为 $(1/T,(1-r)/\sqrt U)$ 和 $(1/T,-r/\sqrt U)$；模分别 $\ll U^{-1/2},V^{-1/2}$。

变尺度的 $W((T/N)s)$ 的径向 Fourier 微分尺度取 $\eta'=\min(1,N\eta/T)$。仍有 $\|\widehat H(1+\eta'|\xi|+|\zeta|)^k\|_1\ll_k M$：当 $N\eta/T\le1$ 与早先的稀疏支集证明相同；若 $N\eta/T>1$，固定支集上所有导数直接一致有界，由有限重叠即得。两频移为 $h_1=\xi/T+(1-r)\zeta/\sqrt U$ 和 $h_2=\xi/T-r\zeta/\sqrt U$，满足 $\sqrt U |h_1|+\sqrt V|h_2|\ll\eta'|\xi|+|\zeta|$，这里用到 $T\ll N$ 和 $N\eta\gg\sqrt T$。

应用前稿四项矩形差分，未加偏差的一边使用 (G2)，加偏差后必须取绝对值的一边用 $\sqrt{XU}$ 或 $\sqrt{YV}$ 的一阶矩，同时差分系数 $U^{-1/2}$ 或 $V^{-1/2}$ 将该损失补回。于是一条带的贡献为
\[
 \ll M T^{-1/2}\sqrt{XY}\log^{10}(2N)
 \ll M (N/T)\sqrt U\log^{10}(2N). \tag{E5}
\]
这一步并未把 $O(1/U)$ 的 Stirling 项逐项求和；与前稿一样始终保留精确退相 Gamma 符号。

按前稿 §3 的平移/ dyadic 单位分解，对 $p'\asymp B$ 需要 $O(\sqrt B)$ 条，中心 $U\asymp B$。因为 $p/H=p'/(HT/N)$，在非空块上这个额外光滑截止依旧满足一致导数要求。对 $B_0\le B\ll HT/N$ 的所有 dyadic 块求和得 $O(MH\log^{10}(2N))$ **每一径向块**。

## 3. 真实小零点与最后求和

若 $p'$ 有固定上界，则 $\gamma_1=sp'$ 有固定上界，所以只剩有限个固定零点，不须知道它们是否在临界线上。固定 $\rho_1$，置 $q=\gamma_2/T$、$q_c=z_2/T$，精确地有
\[
 K_N =N^{-1/2}(N/T)^{\rho_1}e^{-q_c^2} e^{i\log N z_2}
 G_{\rho_1,T}(q_c),
\quad
 G_{\rho_1,T}(q)=\Gamma(\rho_1)e^{q^2}T^{\rho_1}
 \frac{\Gamma(1/2+iTq)}{\Gamma(1/2+iTq+\rho_1)}.
\]
若 $T$ 大于某固定常数，则 $q=s-\gamma_1/T$ 位于离零有正距离的固定紧集，上述精确符号在相邻复区域一致有界、及各固定阶导数亦然。实变量 $\chi(p/H)$ 为 $\chi((N/T)\gamma_1/[H(q+\gamma_1/T)])$，由 (E4) 其导数一致有界。按前稿的一变量估计：主项使用 (G2) 在 $B=T,X=N$，$G(q_c)$ 换 $G(q)$  cost $1/T$ 仅乘绝对权重 $\ll\sqrt{NT}L_N^5$。故每低零点对这一径向块贡献至多
\[
 \ll M(N/T)^{\beta_1}\log^5(2N)\ll M(1+H)\log^5(2N),
\]
最后用 (E4) 及 $0<\beta_1<1$。若 $T$ 本身也只在固定有界区间，两边零点均只有有限个；各个真实 Gamma 常数有界，$|N^{\rho_1+\rho_2-1}|\le N$。此时 (E4) 意味着非空块有 $N\ll H$，故上述目标不受影响。

把所有径向块相加，得 (E3*)。移除的正同号区域用的是**光滑物理端角**，不是锋利的硬边界。$Q,\eta$ 若改到 $\eta=N^{-3/4}$，全域频率缩放条件 $N\eta\gg\sqrt T$ 在 $T\asymp N$ 失败，不能不加论证地援引 (E3*)。也不能把 (E3*) 用于另一定义的反向新窗。
