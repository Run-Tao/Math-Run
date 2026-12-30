# 反射余数下的三组分散估计

2026-12-30 · Codex 06 · **UNVERIFIED，待独立审稿**。下文从同余计数开始推导。记号在本篇局部使用，$n,m$ 是源的两个卷积因子，$a$ 才是待分解的大偶数。使用[谱平均 S3](spectral.md)。对照 [J. D. Lichtman，arXiv:2309.08522v1，§§4–5](https://arxiv.org/pdf/2309.08522v1#page=12) 和 [J. Maynard，arXiv:2006.06572，§§13–14](https://arxiv.org/pdf/2006.06572#page=39)。

## 1. 精确命题

设 $a=x^{1+o(1)}$ 为正整数，$UV\asymp x$，$U=x^v$，$Q=x^A,\ S=x^B,\ R=x^C$。常数尺度用指数 0，允许空积。令 $z_0=x^{1/(\log\log x)^3},\ T=7/32$，
$$
 \sigma(B)=\min\left(T,\ T/2+\tfrac12(1/2-2B)_+\right).
$$
下列各式都有固定正余量
$$
 \boxed{\begin{aligned}
 A&<v,\qquad A+B+C+v<1,\\
 2v+B+2C&<1,\\
 v+A+5B+2C+\sigma(B)&<2 .
 \end{aligned}}\tag{P6}
$$
$n\sim U$ 的模至多 1 的系数 $\alpha$ 满足 [Maynard (6.1)](https://arxiv.org/pdf/2006.06572) 的 Siegel–Walfisz 条件，且仅由所有素因子 $>z_0$ 的整数支撑。$m\sim V$ 的系数 $\beta$ 模至多 1。模数组 $q\sim Q,s\sim S,r\sim R$ 各带独立的模至多 1 的系数 $\gamma,\lambda,\nu$，支于与 $a$ 互素的整数。$s,r$ 的所有素因子 $>z_0$。对 $q$ 不作粗糙性要求。

**命题 P6 · UNVERIFIED。** 在上述条件下，对所有固定 $D>0$，
$$
 \sum_{q,r,s}\gamma_q\nu_r\lambda_s
 \sum_{n,m}\alpha_n\beta_m
 \left(1_{mn\equiv a\bmod qrs}
    -\frac{1_{(mn,qrs)=1}}{\phi(qrs)}\right)
 \ll_D x(\log x)^{-D}.\tag{6}
$$
模数系数可以依赖整个参数组及 $a$，但三个变量之间必须分离。此处不声称对模数逐个取绝对值有同样的结果。第二个条件使一个交叉项可直接由 Poisson 估计，代价是限制了 $v$ 的范围。

### 为什么重新推导

[Lichtman 引理 4.6 证明，第 13 页](https://arxiv.org/pdf/2309.08522v1#page=13)中的互反变换有一项 $ah/(qr_1r_2n_1)$。按该页显示的 $O((a/x)\log^6 x)$，再代入 $|a|<x^{1+\epsilon}$，只能直接推出 $O(x^\epsilon\log^6 x)$ 的逐项误差。紧接着的总误差式中却含有 $x^{-1+\epsilon}$。按这一逐项估法不能取得那一幂节省。这里只定位预印本该步文字的缺口，不据此否定其定理。下面保留这一项作光滑相位，亦不需要把余数换成有界整数。

## 2. 展开平方和

以下 $L=\log x$，任意指定的 $L^{-D}$ 节省可通过先加大内部目标取得。设 $t=rs\asymp P=RS$，系数为 $\omega_t=(\nu*\lambda)(t)$，$\sum|\omega_t|/t\ll1$，$|\omega_t|\le\tau(t)$。为防止后面的除数矩遇到零，把 $n\mid a$ 的系数先置零。这些项在 (6) 的绝对成本 $\ll x^{o(1)}(V+QP)$，因为对每个这样的 $n$，可对 $m$ 直接用区间计数。此改动保留 Siegel–Walfisz 条件，因 $U$ 至少是固定正幂，所删整数至多 $\tau(a)=x^{o(1)}$。

将主项换成 $1_{(mn,q)=1}/(t\phi(q))$。对 $p\mid t$ 有 $p>z_0$，故 $\phi(qt)/(t\phi(q))=1+O(L/z_0)$。对完整二进区间，含任一这样的公共因子的 $n$ 或 $m$ 占比 $O(L/z_0)$，按 $p$ 的倍数计即可。总误差可忽略。取非负光滑 $\Psi$ 支于正紧区间且在 $[1,2]$ 上至少为 1。对 $q,m$ 用 Cauchy，将 $q$ 权移除但保留 $(q,a)=1$，得平方上界为常数乘 $QV$ 乘
$$
 \mathscr D=\sum_{q\sim Q,(q,a)=1}\sum_m\Psi(m/V)
 \left|\sum_t\omega_t\sum_{(n,q)=1}\alpha_n
  \left(1_{mn\equiv a\bmod qt}-\frac{1_{(m,q)=1}}{t\phi(q)}\right)\right|^2.
$$
只需证 $\mathscr D\ll_D VU^2/(QL^D)$。记 $J=\sum_t\omega_t/t,\ A_q=\sum_{(n,q)=1}\alpha_n$。平方中的均值平方对每个 $q$ 贡献
$$
 V\widehat\Psi(0)|JA_q|^2/(q\phi(q)).
$$
这里及下文已省略任意对数节省的误差。对互素指示用容斥后 Poisson 即得，因为 $q\le Vx^{-\delta}$，$\delta>0$ 固定。混合项在系数 $-2\Re$ 之前有相同主项。事实上，$qt\ll Vx^{-\delta}$，单位类计数可用零频代替，$\sum_{(n,qt)=1}\alpha_n=A_q+O(UL/z_0)$。

### 同余平方中可去掉的部分

同余平方中有 $mn_i\equiv a\bmod qt_i$，特别是 $n_1\equiv n_2\bmod q$。可要求
$$
 (n_1,n_2)=(t_1,t_2)=(q,t_2)=1,\quad
 |n_1-n_2|>U/L^{D_1}.\tag{7}
$$
刻意不要求 $(q,t_1)=1$。这里 $D_1$ 可取足够大。

详证如下。先去掉 $\tau(|mn_i-a|)>L^J$ 的情形，此段单用 $J$ 表示截断参数。将 $q,t_i$ 都按相应非零差的除数计，含重数。令 $b_i=|mn_i-a|$，按对称性以较大除数幂承担所有权重。固定 $m,n_1$ 及 $q\mid b_1$ 后，$n_2$ 至多 $O(U/Q+1)$ 种。因此总成本
$$
 \ll (U/Q+1)L^{-J}\sum_{m\asymp V,n\sim U,\,mn\ne a}
    \tau(|mn-a|)^{C_0}
 \ll (U/Q+1)VU L^{C_1-J},
$$
$C_0,C_1$ 为固定数。最后一式用 $mn=w$ 的除数重数、Cauchy 及移位区间上的除数矩。

具体地，对任意固定 $k$，在长 $O(x)$、上端至多 $x^{1+o(1)}$ 的区间上求 $\tau_k$，每个分解把最大坐标放最后。其余坐标的积至多 $x^{(1-1/k)(1+o(1))}<x$，故最后坐标的可选数 $\ll x$ 除以前述积，再作 $k-1$ 个调和和即得 $O_k(x L^{k-1})$。可用 $\tau(n)^j\le\tau_{2^j}(n)$。因此上一段的矩界在全范围内也成立。

截断后每次固定 $m,n_1$，其余除数选择和权重只花对数幂。若 $(q,t_2)>1$ 或 $(t_1,t_2)>1$，可从 $b_1$ 的素因子中选一个 $p>z_0$ 使 $mn_2\equiv a\bmod qp$。若 $(n_1,n_2)>1$，选 $p\mid n_1$ 且 $p>z_0$，因 $p\nmid q$ 可把 $p\mid n_2$ 与 $n_2\equiv n_1\bmod q$ 合并。两种情形中 $n_2$ 的上界都是 $O(U/(Qz_0)+1)$。近对角的上界为 $O(U/(QL^{D_1})+1)$。由 $Q<Ux^{-\delta}$ 及 $D_1$ 的选择得到 (7)。只把截断用于估计被删项，后续在满足 (7) 的全和上操作。

### 零频

在 (7) 下合并同余式，周期为 $qt_1t_2$。Poisson 零频有权 $V\widehat\Psi(0)/(qt_1t_2)$。该频率下可取消 (7) 以及 $(n_i,t_i)=1$。对固定的 $q,n_1,t_1$，若 $t_2$ 需被某个 $p>z_0$ 整除，则
$\sum_{p\mid t_2}|\omega_{t_2}|/t_2\ll 1/p$，分别令 $p\mid r$ 或 $p\mid s$ 即得。与 $n_i$ 共因子的情形先固定 $n_i$。对 $(n_1,n_2)>1$ 或近对角重用上面的 $n_2$ 计数。因此合并三个主项后，得到
$$
 V\widehat\Psi(0)|J|^2
 \sum_{q\sim Q,(q,a)=1}\frac1q\sum_{b\bmod q}^*
 \left|\sum_{n\equiv b\bmod q}\alpha_n-\frac{A_q}{\phi(q)}\right|^2.
$$
这由 [Maynard I，引理 13.8，第 39 页](https://arxiv.org/pdf/2006.06572#page=39) 给出所需任意对数节省，因为 $Q<Ux^{-\delta}$。

## 3. 保留相位的非零频

以 $H=QP^2 L^5/V$ 为频率上界。可取光滑权 $\Psi$ 满足 $\|\Psi^{(j)}\|_\infty\ll C_0^{j+1}(j!)^2$，如 [Maynard III 第 7 页](https://arxiv.org/pdf/2006.08250#page=7) 的权。分部积分后 $\widehat\Psi(\xi)\ll\exp(-c\sqrt{|\xi|})$，截至 $|h|\le H$ 的损失可忽略。$H<1$ 时没有非零频。用 $t_i=r_i s_i$，令
$$
 f=(n_1-n_2)/q\ne0,\qquad c=n_1r_2s_2,\qquad d=n_2r_1 .
$$
同余解模 $qt_1$ 与模 $t_2$ 分别为 $a\bar n_1,a\bar n_2$。由 (7) 和原单位条件，$(cds_1,q)$ 未必为 1，但 $(c,ds_1)=(c,q)=1$。逐项有
$$
 \frac{ah\overline{n_1t_2}}{qt_1}
 +\frac{ah\overline{n_2qt_1}}{t_2}
 \equiv \frac{ah f\overline{ds_1}}{c}
       +\frac{ah}{qt_1t_2n_1}\pmod1 .\tag{8}
$$
第一项用 $\bar u/v+\bar v/u\equiv1/(uv)$，第二项通到分母 $n_1t_2$，再用 $n_1-n_2=q f$。**保留右边最后一项**。Poisson 系数去掉公共因子 $V/(QP^2)$ 后，剩余光滑部分为
$$
 \frac{QP^2}{qt_1t_2}\widehat\Psi\!\left(\frac{hV}{qt_1t_2}\right)
 e\!\left(\frac{ah}{qt_1t_2n_1}\right).
$$
固定 $h$ 的符号，将其按 $h/H,s_1/S$ 分离，其余变量留在外层。这个二元函数在固定紧区间的每个固定阶导数都是 $x^{o(1)}$，因为 $aH/(QP^2U)=x^{o(1)}$，$HV/(QP^2)=L^5$。平滑延拓后用 Fourier 级数，系数在外层变量上的上确界之和 $\ll x^{o(1)}$。硬端点 $0<|h|\le H$ 和 $s_1\sim S$ 留在内和。这样可把它换成外层模至多 1 的系数乘两个独立有界权，损失 $x^{o(1)}$。$1/(qt_1t_2)$ 已计过一次。

记除去 $V$ 的非零频总和为 $E$。把 $q$ 由 $f,n_1,n_2$ 确定。固定 $f,n_1,n_2,r_1,r_2,s_2$ 时，所有与 $s_1$ 有关的算术条件仅余 $(s_1,ac)=1$ 及原独立权。这里用到了没有强加 $(q,t_1)=1$。取 $F_0=U/Q$。外层元组数至多
$$
 O(R^2 S)\sum_{1\le|f|\ll F_0} O\big(U(U/|f|+1)\big)
 \ll x^{o(1)}U^2 R^2 S,
$$
因为 $n_2\equiv n_1\bmod f$。对外层用 Cauchy，平方和中去掉其余外部限制，按 $c,d$ 合并，重数至多 $x^{o(1)}$。用覆盖原区间的两个非负光滑权 $g_1,g_2$，得到
$$
 |E|\ll x^{o(1)}\frac{U}{QRS^{3/2}}\,\mathscr W^{1/2},\qquad
 \mathscr W=\sum_{(c,d)=1}g_1(c/C_0)g_2(d/D_0)
 \sum_{1\le|f|\ll F_0}
 \left|\sum_{\substack{s\sim S\\(s,ac)=1}}\sum_{1\le|h|\le H}
       \lambda'_s\eta_h e\!\left(\frac{ah f\overline{ds}}c\right)\right|^2 .
$$
严格说右边可对所有模至多 1 的 $\lambda',\eta$ 取上确界。$C_0=URS,\ D_0=UR$。因为原 $c,d$ 是二进变量的乘积，两者都在所标尺度的固定倍数内，**没有**按从 1 起的任意短尺度取上确界。只需 $\mathscr W\ll U^2R^2 S^3 x^{-\delta'}$，其中 $\delta'>0$ 可依赖 (P6) 的余量。

## 4. 对每段频率计数

展开平方和。$k=h_1s_2-h_2s_1=0$ 时，按 $h_1s_2$ 的除数重数得
$$
 \mathscr W_{=0}\ll x^{o(1)}C_0 D_0 F_0 H S
 \ll x^{o(1)}U^2R^2 S^3\frac{U^2R^2S}{x}.
$$
由 (P6) 第二行可省固定幂。以下 $k\ne0$，置 $z=s_1s_2,\ y=|fk|$，分开符号。相位变成 $\pm ay\overline{dz}/c$，条件是 $(a,z)=1,\ (dz,c)=1$。按 $z\sim V_0\asymp S^2,\ y\sim Y$ 合并出的系数记作 $b_{z,y}$。有
$$
 Y\ll F_0 H S\asymp L^5 C_0D_0 V_0/x,\qquad
 \boxed{\|b\|_2^2\ll x^{o(1)}H S Y.}\tag{9}
$$

**证明 (9)。** 对给定 $z,y$，$s_1,s_2,f,k$ 的选择至多 $x^{o(1)}$，故只需估计固定 $s_1,s_2,k$ 的解数平方再对这些变量和 $f$ 求和。固定 $f$，令 $K=2Y/|f|$，只计 $0<|k|\le K$。由 $2v+B+2C<1$ 和 $A<v$ 得 $H\le S$。写 $g=(s_1,s_2)$。由解的步长，固定 $s_1,s_2,k$ 时解数 $r(k)\ll1+Hg/S$，且 $g\mid k$。

* $g\ge S/H$ 时，$s_1,s_2$ 至多 $O((S/g)^2)$ 对，非零 $k$ 至多 $2K/g$ 个。平方和至多
  $\ll\sum_{g\le2S}(S/g)^2(K/g)(Hg/S)^2\ll H^2K\log(2S)$。
* $g<S/H$ 时，$r(k)^2\ll r(k)$。固定 $h_1,h_2$，记 $b=(|h_1|,|h_2|),\ W=\max(|h_1|,|h_2|)$。$k$ 有至多 $2K/b$ 种，每个至多 $O(1+Sb/W)=O(Sb/W)$ 对 $s_1,s_2$。按 $W$ 求和得 $\ll K S H$。

最后用 $\sum_{f}Y/|f|\ll Y L$ 即得。$\square$

**合成。** 因 $Y_0=C_0D_0 V_0/x\ll V_0$，可用 [S3](spectral.md)。其 $(1+Y_0/Y)^{T/2}$ 由 (9) 的 $Y^{1/2}$ 支付。所有二进块加起来满足
$$
 \begin{aligned}
 |\mathscr W_{\ne0}|^2
 &\ll x^{o(1)} C_0D_0 V_0^2\,\mathcal L(a,V_0)(HS)^2 F_0\\
 &\ll x^{o(1)} (U^2R^2S^3)^2
          \frac{U Q R^2 S^5}{x^2}\,\mathcal L(a,V_0).
 \end{aligned}
$$
这里 $\mathcal L(a,V_0)\le x^{\sigma(B)+o(1)}$。由 (P6) 末行得到固定幂节省，从而 $\mathscr D$ 达到目标，证明了 (6) 的推导。$\square$

## 5. 与此前各轮的关系

* **修补范围。** 使用第 2 至 5 轮原有的 (P) 选组时，$A+B+C+v<1$ 在那些表的实际用途有正余量。先将小筛因子 $e\le N^\nu$ 改放第一组。第一组原来预留至少 $\delta$，$\nu=\delta/1000$，其余组只含 $\ge N^\eta>z_0$ 的素数。标记、大筛素数、小筛的支撑互斥且排序限制按内格冻结，故组权仍独立、有界。$2v+B+2C$ 不增加，$v+A+5B+2C$ 从第三组移到第一组时下降。若原按未加小因子的界比较，仍有 $\nu$ 以上的余量。取 $\sigma(B)\le T$ 即可在这些应用中用 (P6) 代替直接依赖预印本引理 4.6 的那一步。
* **原门槛不必用新插值。** 若只取 $\sigma=T$，在 S2 中直接用 (H) 和 (LS) 即可，完全不用 (1)、(3)。读取旧稿时仍需检查各自的 Siegel–Walfisz 系数、正反筛拼接和算术权，不因本篇自动通过独立审稿。
* **新范围。** 在 $B\ge1/4$ 时 $\sigma=7/64$，小于原有 $7/32$。这是在层上求和的代价，单个特征值的界没有变化。对 $B<1/4$ 要保留 $\tfrac12(1/2-2B)$ 一项并取与 $T$ 的较小者。
