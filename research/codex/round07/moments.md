# 第七轮的两个谱估计

2026-12-30 · **UNVERIFIED，待独立审稿**。沿用[第六轮谱稿 S1、S3](../round06/spectral.md)的归一化、变换、文献、$T=7/32$ 及 $x^{o(1)}$ 约定。用到好素数 Hecke 关系 (H)、谱大筛 (LS)、单指标平方和 (1) 和反演 (5)。全程在平凡中心特征上工作。下文两种办法各有不同的长度限制。

## 1. 一个系数引理

**引理 C · PROVED。** 两个复序列 $u_m,v_n$ 支在 $[1,x^{O(1)}]$，定义
$$
 w_k=\sum_{ij=k}\sum_{e\ge1}u_{ei}v_{ej}.
$$
则 $\|w\|_2\le x^{o(1)}\|u\|_2\|v\|_2$。确实，先固定 $e$，对 $ij=k$ 的分解作 Cauchy，平方和至多
$\max\tau(k)\,\|u_{e\cdot}\|_2^2\|v_{e\cdot}\|_2^2$。对 $e$ 用三角不等式和 Cauchy，并用
$\sum_e\|u_{e\cdot}\|_2^2=\sum_m\tau(m)|u_m|^2$ 即得。若第一个输入只含层的单位，$w$ 正是
$(\sum u_m\lambda_f(m))(\sum v_n\rho_{f,\mathfrak a}(n))$
写成单和的系数，第二个输入允许任意坏因子。若两个输入都在层的单位上，也可将 $\rho$ 改作 $\lambda$，输出仍在层的单位上。

## 2. 六次矩扩展

**引理 S7a · UNVERIFIED。** 令 $V$ 为层的尺度，$l\ge1$ 为外乘整数，$M\ge 1/2$，所有尺度至多 $x^{O(1)}$。取任意随层变化的模至多 1 的 $u_{m,q}$。则
$$
 \sum_{\substack{q\sim V\\(q,l)=1}}\sum_f^{(K)}
 |\lambda_f(l)|^2\left|\sum_{m\sim M}u_{m,q}\rho_f(m)\right|^2
 \ll x^{o(1)}K^{O(1)}VM\,
 l^{T/3}(1+\sqrt l/V)^{2/3}(1+M^3/V)^{1/3}.\tag{7.1}
$$
这里的 $K$ 仅指谱截断，$M$ 不必小于 $\sqrt V$。

写 $m=dj,\ d\mid q^\infty,\ (j,q)=1$，按第六轮 S2 的计数，逐层分开 $d$ 只花 $x^{o(1)}$。固定 $d$，置
$P_f=\sum_{j\sim M/d,(j,q)=1}u_{dj,q}\lambda_f(j)$。由引理 C 两次，
$\rho_f(d)P_f^3=\sum_{k\le(2M/d)^3}w_{k,q}\rho_f(dk)$，
$\|w_{\cdot,q}\|_2^2\ll x^{o(1)}(M/d)^3$。按层用 (LS)，再保留 $\operatorname{rad}(d)\mid q$，得
$$
 \sum_{q,f}^{(d,K)}|\rho_f(d)|^2|P_f|^6
 \ll x^{o(1)}K^{O(1)}
 \frac{V}{\operatorname{rad}(d)}(1+M^3/(Vd^2))(M/d)^3.
$$
一次取 $\max|\lambda_f(l)|^{2/3}$，余下的和由 Hölder 至多为
$$
 \left(\sum_{q,f}^{(d,K)}|\rho_f(ld)|^2\right)^{2/3}
 \left(\sum_{q,f}^{(d,K)}|\rho_f(d)|^2|P_f|^6\right)^{1/3}.
$$
用 S1 及 $V+\sqrt{ld}\le\sqrt d(V+\sqrt l)$，相对 (7.1) 右端只多
$d^{-2/3}\operatorname{rad}(d)^{-1/3}$。在 $d\le2M$ 上求和为 $x^{o(1)}$，因为每个 $\epsilon>0$ 下乘 $d^{-\epsilon}$ 后 Euler 乘积收敛，素数一次幂给 $p^{-1-\epsilon}$，高次幂从 $p^{-5/3-2\epsilon}$ 开始。这里不主张未加权的无穷级数收敛。

## 3. 双标记中间段的乘积大筛

**引理 S7b · UNVERIFIED。** 在[第六轮 S3 式 (4)](../round06/spectral.md)中增加一条限制，每个非零层 $z=s_1s_2$，$s_i\sim S$ 为素数，允许相等。式 (4) 的 $\mathcal L(a,V)$ 可以改成
$$
 \mathcal L_*(a,V,Y_0)=
 (1+\sqrt a/V)(1+Y_0/S)+a^T/S .\tag{7.2}
$$
这里 $V\asymp S^2,\ C\asymp DS,\ Y_0=CDV/x\ll V,\ a=x^{1+o(1)}$，且 $(z,a)=1$。

证明。零频及 Fourier 分离按 S3 原样进行。非零频 $m\sim M\le Sx^\xi$，先用 S3 的 (5) 固定 $d\mid a$，记 $l=a/d$。将满谱的变换界提至外面，以下各式省略公共的 $K^{O(1)}x^{O(\xi)+o(1)}$。对 $(m,z)=1$，写
$$
 \lambda_f(l)\sum_{(m,z)=1}u_{m,z}\rho_f(m)
 =\rho_f(l)\sum_{(m,z)=1}u_{m,z}\lambda_f(m).
$$
绝对值内可调整共轭，因为好素数特征值为实，或整体共轭一边的系数和。对 $\rho_f(l)$ 用跨层 Cauchy 和 S1，平方和至多 $V+\sqrt a$。对另一边用引理 C 合并
$$
 \left(\sum_{(m,z)=1}u_{m,z}\lambda_f(m)\right)
 \left(\sum_{j}b_{z,dj}\rho_{f,0}(\pm j)\right).
$$
所得指标至多 $4MY/d$，系数平方和逐层至多 $x^{o(1)}M\sum_y|b_{z,y}|^2$。对每层用尖点 0 的 (LS)，谱双线性和的平方至多
$$
 (V+\sqrt a)\,(1+MY/(dV))\,M\|b\|_2^2 .
$$
无须假设 $y$ 与层互素，也无需辨别新旧形式。

若 $(m,z)>1$，必有 $M\gg S$，每层这样的 $m$ 至多 $O(M/S)$ 个。直接用 $|\lambda_f(l)|^2\le x^{o(1)}a^T$ 和两次 (LS)，谱和的平方至多 $a^T V(M/S)\|b\|_2^2$，给出 (7.2) 的第二部分。合回共同因子 $D\sqrt V$、例外谱 $1+X^T$ 及二进块，和第六轮 (4) 的收尾一样，$\xi$ 可任意小。证毕。

**推论 P7m · CONDITIONAL 于上述谱输入与第六轮分散推导。** 在[第六轮 (P6)](../round06/transfer.md)的 $s$ 只取素数时，最后一行可把 $\sigma(B)$ 换成
$$
 \sigma_*(v,B,C)=
 \max\{(1/2-2B)_++(2v+2B+2C-1)_+,\ T-B\}.
$$
因为谱稿的 $S$ 即分散第二组的 $S$，$Y_0/S=U^2 R^2 S^2/x$。分散稿的 (9) 和余下证明均不变。特别地，$B>1/4$ 且 $v+B+C>1/2$ 时，只需 $3v+A+7B+4C<3$ 取代最后一行。该节省依赖两个素数构成谱层，对任意粗糙合数的 $s$ 不作同一推论。
