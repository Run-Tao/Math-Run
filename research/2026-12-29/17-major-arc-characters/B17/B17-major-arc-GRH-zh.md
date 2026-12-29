# B17：宏观位移 major arcs 的归一化高模角色平均（GRH）

2026-12-29｜路线 B，接 [B16 扩图全迹](../../16-extended-trace/B16/B16-lattice-compression-and-trace-zh.md)。本稿修复 Hughes [Two-point Chowla and multiplicative functions at shifted primes, arXiv:2612.15815v1](https://arxiv.org/pdf/2612.15815v1) §8 p.36–37 的独立 comparison/major-arc 项在 \(|\nu|\asymp X\) 时的固定 shift 限制。在真实**平衡、\(\nu\)-单位端点**范围，直接从小弧原像的精确 congruence、低分母相位与高模角色的归一化均方处理，不付 \(q^6\) 或 \(|\nu|\) 个弧的代价。典型角色靠普通正交性；\(\nu\) 同阶的极高次 prime polynomial moment 将大值角色集合缩到 \(X^{1/8}\) 以内，再用 GRH 的稀疏角色对偶大筛，结合 rough Möbius 的任意对数一致抵消。

**本结果明确假设全部 Dirichlet L 的 GRH（含 ζ）**。不把该假设或有限核验称为新的无条件证明，不假设零点简单或任何零点相关猜想。也不把这一步和 B16 合称已完成 Goldbach 全分解：未完成 Type I、非单位端点、全部不平衡区/放大与原 raw 正域的反射迁移。

## 1. 原 comparison 项及统一目标

令 \(X=MN'\to\infty,\ L=\log X,\ M,N'=X^{1/2+o(1)},\ \nu\in\mathbb Z\setminus\{0\},\ n=|\nu|\asymp X\)。使用 Hughes §8 (U1)-(U5) 的 bands（B16 证明删 \(p\mid \nu\) 后可保持原参数），\(f\ge L^{C_\flat}\)，band primes \(p>f,\ p\le e^{L^\vartheta},\ p\nmid \nu\)，\(V_i=\sum_{p\in\mathcal P_i}1/p\asymp1\)。所有参数 \(K,\kappa,\vartheta,A_0,C\) 固定，\(0<\kappa<\vartheta,\ 2\vartheta+3\kappa<1\)。\(Z=e^{L^{1-\kappa}},\ Y\gg f,\ \log Y\ll_K L^\vartheta\)，\(\mathcal B\) 为每 band 选一个 prime 的产品集，\(|\xi(b)|\le1\) 为其 prime 权的乘积。

\(\alpha\) 是原 §8 p.28 的 admissible coefficient（仅再限制到 \((m,n)=1\)）：
\[
 \alpha_m=1_{m\in I_M}1_{(m,n)=1}\,m^{iv_0}g_0(s(m))\mu(r(m))1_{r(m)>U_0},
 \quad |v_0|\le X^{O(1)},\quad |g_0|\le1.
\]
这里 \(s(m)\) 为 Z-smooth part，\(r(m)=m/s(m)\) 为 Z-rough part，\(I_M\subset(M,2M]\) 为区间，\(U_0\ge X^{\delta_0}\) 对某固定 \(\delta_0>0\)（原文 \(U=x^{1/5}\)，且 \(x\asymp X\)）。\(\beta_k\) 任意，支撑于 \(I_{N'}\subset(N',2N']\) 内 Z-rough 且 \((k,n)=1\)，\(|\beta_k|\le L^C\)。

令 \(\psi_0,\psi_1,\mathcal M_1\) 同原 (4.1)，
\[
 H_\nu(t;a,b)=\psi_1(-t/(\nu Y))\int_{\{\theta:-\nu\theta\in\mathcal M_1\}}
          e(\theta[t-\nu(a-b)])\,d\theta,\quad e(t)=e^{2\pi it}.
\]
独立 comparison 的原形式（这里所有端点均单位）是
\[
 Q^{\rm maj}_Y=\Big(\prod_i V_i^{-2}\Big)
 \sum_{a,b\in\mathcal B}\xi(a)\bar\xi(b)\psi_0(a/Y)\psi_0(b/Y)
 \sum_{m,k,r,s}\alpha_m\bar\alpha_r\beta_k\bar\beta_s
 H_\nu(bmk-ars;a,b).
\]
**定理（条件性）。** 在 GRH 下，任意预给固定 \(D>0\)，选充分大固定 \(C_\flat\) 等原 band 参数，统一有
\[
 |Q^{\rm maj}_Y|\ll XY L^{-D}. \tag{1}
\]
特别地 (1) 不需 \(q<f\) 的高模替换，也覆盖 \(m\) 可以含某些小分母素数的情形。以下证明对 \(\nu\) 两种符号一致。

## 2. Pullback 小分母：保留高模同余而不展开六角色

记 \(U=bmk,\ V=ars,\ \Delta=U-V\)。映射 \(\theta\mapsto\phi=-\nu\theta\bmod1\) 每 \(\phi\) 有 n 个等权原像；对字符 e 正交求和得**精确恒等式**
\[
 H_\nu(\Delta;a,b)=1_{\nu\mid\Delta}\psi_1(-\Delta/(\nu Y))
 \int_{\mathcal M_1}e\big(\phi(a-b-\Delta/\nu)\big)d\phi. \tag{2}
\]
没有 n 倍的弧数或积分 Jacobian 损失。可逐原像写 \(\theta=(-\phi+j)/\nu,\ j=0,\ldots,n-1\)；\((1/n)\sum_j e(j\Delta/\nu)\) 是整除指示。\(Y\gg f\ge L^{C_\flat}\) 且 \(C_\flat>3A_0\)，所以 \(\mathcal M_1\) 中小分母弧不交叠。固定一弧 \(\phi=h/r_0+\lambda/Y\)，\(1\le r_0\le L^{A_0},\ (h,r_0)=1,\ |\lambda|\le2L^{A_0}\)，\(d\phi=d\lambda/Y\)。

设 \(q=n r_0\)。将 \(\nu\mid\Delta\) 且 \(\Delta/\nu\equiv j\bmod r_0\) 表为
\[
 U\equiv V+\nu j\bmod q,\quad j\bmod r_0.
\]
每组仅有相位 \(e(-hj/r_0)\)，绝对值1；这是模 q 剩余类上的平移配对，只有 \(r_0\) 组，不是 n 组。余下有理相位 \(e(h(a-b)/r_0)\) 在 a,b 两边可分。因 a,b 的所有 prime>f>r_0，它们是 mod \(r_0\) 的单位，分别在此有限乘法群上展开
\[
 e(\pm hu/r_0)=\sum_{\psi\bmod r_0} c_\psi^\pm\psi(u),\quad
 \sum_\psi |c_\psi^\pm|\le \sqrt{\varphi(r_0)}\le r_0. \tag{3}
\]
由角色 Parseval：系数为归一化内积、平方和1。**不是**把 \(e(hb/r_0)\) 并入对 \(b/Y\) 的平滑函数（那会产生 Y 级高频），而是只在小分母做 (3)。该 \(\psi\) 也无须是后面 q/d 的角色；作为 band prime 权的一部分完全合法。

在支撑上令 \(w=U/(YX),\ w'=V/(YX)\in[1,16]\)。剩余 \(\psi_1(-\Delta/(\nu Y))e(-\lambda\Delta/(\nu Y))\) 是
\(\Phi(w,w')=\psi_1(-X(w-w')/\nu)e(-\lambda X(w-w')/\nu)\)。因 \(X/|\nu|\asymp1\)，对 \((\log w,\log w')\) 使用固定紧支撑 cutoff 等于1于该区域，得到 Fourier 表示
\[
 \Phi(w,w')=\int_{\mathbb R^2}\widehat{\Phi}_\lambda(t,t') w^{it}(w')^{it'}\,dt\,dt',
 \quad \int |\widehat{\Phi}_\lambda|\ll L^{O(A_0)}. \tag{4}
\]
逐阶导数 \(O_{i,j}(L^{A_0(i+j)})\)，Fourier 积分中频率 \(\max(|t|,|t'|)>X^2\) 的绝对尾 \(\ll_N X^{-N}\) 对任意固定 N（取足够次分部积分；\(L^C=X^{o(1)}\)）。因此不像固定 \(\nu\) 的 p.36 (8.13) 需要频率尺度 X 的局部变化，宏观位移这里 Fourier kernel 的整体尺度是1。剩下两边平滑乘子 \(e(\pm\lambda a/Y)\) 也只用 \(\lambda=O(L^{A_0})\)，没有 \(\nu\lambda\) 因子。

## 3. 精确归一化 residue Parseval 与非单位小分母

固定 (3) 的两个小角色与 (4) 的 t,t'。以 U 边为例（下列 \(\pm,\xi\) 按该边的原系数取）：
\[
 b_\lambda(b)=\Big(\prod_i V_i^{-1}\Big)Y^{-1}
 \xi_1(b)\psi_0(b/Y)e(\pm\lambda b/Y)\psi(b)b^{it},\quad
 m_t(m)=M^{-1}\alpha_m m^{it},\quad k_t(k)=(N')^{-1}\beta_k k^{it}.
\]
取 \(\xi_1=\xi\) 或 \(\bar\xi\)，其他边可能使用共轭系数但同样 admissible。相位 \((YX)^{-i(t+t')}\) 模为1，故无影响。定义归一化 residue 向量
\[
 F(u)=\sum_{bmk\equiv u\bmod q}b_\lambda(b)m_t(m)k_t(k).
\]
另一边 G 同样定义。每个 j 的余项恰是 \((YX)^2\sum_{u\bmod q}F(u)G(u-\nu j)\)。因余类平移是置换，绝对值 \(\le (YX)^2\|F\|_{\ell^2(q)}\|G\|_{\ell^2(q)}\)，这在普通 counting norm 下无 q 因子。对非常高的 t、t' 使用 \(\|F\|\le\sum|F|\ll L^C\)，由 harmonic bands 总质量1；结合 (4) 幂尾，其总贡献远小于 (1)。

现在 \(b,k\) 均是 mod q 的单位：b 的 band primes⊥n 且 >r_0，k rough 且 \((k,n)=1\)，而 Z>r_0。于是 \((bmk,q)=(m,q)=d\)。m 也是 n 的单位，所以 \(d\mid r_0,(d,n)=1\)。模 q 的 gcd 为 d 的一组 residue \(u=d u_1\bmod q\) 精确对应 \(u_1\in(\mathbb Z/Q\mathbb Z)^*,\ Q=q/d\)，且 \(Q\ge n\asymp X\)。\((m,q)=d\iff d\mid m,\ (m/d,Q)=1\)；当 d 包含 q 内某素数全部幂次时不必再限制 m/d 含不含此素数。这是**完整 gcd class**，不遗漏原 §8 的 \(m\) 含小分母素因子的情况。

令所有 \(\chi\) 是 mod Q 的 Dirichlet characters（以0延到非单位），
\[
 B_\chi=\sum_b b_\lambda(b)\chi(b),\quad
 M_\chi^{(d)}=\frac1M\sum_{d\mid m}\alpha_m\,\chi(m/d)m^{it},\quad
 N_\chi=\frac1{N'}\sum_k\beta_k\chi(k)k^{it}.
\]
χ 自带 \((m/d,Q)=1\) 指示。角色正交给无损恒等式
\[
 \boxed{\|F\|_{\ell^2(q)}^2
 =\sum_{\substack{d\mid r_0\\(d,n)=1}}\frac1{\varphi(Q)}
 \sum_{\chi\bmod Q}|B_\chi M_\chi^{(d)}N_\chi|^2.} \tag{5}
\]
因此所需主估计（任意给定固定 \(D_1\)）为每个 d、固定 \(|t|\le X^2\) 的
\[
 \frac1{\varphi(Q)}
 \sum_{\chi\bmod Q}|B_\chi M_\chi^{(d)}N_\chi|^2
 \ll X^{-1}L^{-D_1},\quad Q=n r_0/d.
 \tag{6}
\]
d 的个数 ≤\(r_0\) 是对数量级。这里**必须**保留 \(X^{-1}\)；因 (4) 没有 \(1/X\) 平滑因子，若仅得 \(L^{-D_1}\) 则大弧项大了 X。

## 4. 两个 GRH 输入的自足一致性证明

### 4.1 GRH ⇒ 大模 L 与 reciprocal L 的 subpower

对任意固定 \(\sigma_*>1/2,\epsilon>0\)，在 GRH 下、任意 Dirichlet \(\chi\bmod Q\)：
\[
 |L(\sigma+it,\chi)|,\quad |1/L(\sigma+it,\chi)|
 \ll_{\sigma_*,\epsilon} (Q(2+|t|))^\epsilon
 \quad(\sigma\ge\sigma_*).
 \tag{7}
\]
L 本身只在非主角色时这样无条件避开 s=1 极点；主角色的 reciprocal 无碍。原 Hughes Lemma29/30 只对 small q，此处证明所需的大 q 一致性。该事实亦可见 Andrew Pearce-Crump [arXiv:2606.25094](https://arxiv.org/pdf/2606.25094) Lemma19 对 primitive 的 conductor-uniform bounds（这里只用远离临界线的范围，不用其简单零点假设）。

自足方法如下。对非主 χ，其整周期和零，故 \(\sum_{m\le y}\chi(m)=O(Q)\)，部分求和给 \(L(s,\chi)\ll Q(|s|+1)/\Re s\) 在 \(\Re s>0\)；不要求 χ primitive。GRH 给 \(\Re s>1/2\) 零自由（imprimitive 的额外 Euler 因子在 Re s>0 非零），于是存在 holomorphic \(\log L\)，在 \(\Re s\ge2\) 由 Euler product 定分支且有界。主 χ 改为 \(\mathcal L(s)=(s-1)L(s,\chi_0)/(s+1)\)，消去 s=1 极点，仍在 Re s>1/2 无零；ζ 的部分求和积分及有限 Euler 因子给多项式上界，Re s≥2 的 \(\log\mathcal L\) 同样有界。任取 \(a\in(1/2,\sigma_*)\)。用以 \(2+it\) 为中心、半径介于 \(2-a\) 与 \(3/2\) 的 disc，Borel–Carathéodory（\(\Re\log\mathcal L\ll\log(Q(2+|t|))\)，中心 log 有界）给 \(|\log\mathcal L(a+it)|\ll_a\log(Q(2+|t|))\)。再对 strip \([a,2]\) 的 \(\log\mathcal L(s)\exp((s-it_0)^2)\) 用 Hadamard three-lines：左边的 sup \(\ll_a\log(Q(2+|t_0|))\)，右边 O(1)，故在 \(\sigma\ge\sigma_*\) 得
\(|\log\mathcal L(\sigma+it_0)|\ll_a [\log(Q(2+|t_0|))]^{1-c}\) 对固定 c>0。Gaussian 在高虚部压制 log 的多项式增长，且目标点乘子固定；σ≥2 直接 Euler。将 log 的实部取正负指数即 (7)；主角色还原 reciprocal 时乘的 \((s-1)/(s+1)\) 有界。此证明同时涵盖小 t 和 imprimitive q，无须在高模上假定 Siegel–Walfisz 或简单零点。

### 4.2 原 admissible \(\alpha\) 的任意 log saving（非声称幂节约）

现在 \(Q\asymp X\) 至 \(X L^{A_0}\)，\(|t|\le X^2\)，\(|v_0|\le X^{C_0}\) 固定。由 (7)，对 \(H\ge X^{\delta_0/4},\ H\le O(X),\ |v|\le X^{C_0+3}\)，区间 \(I\subset[H,2H]\)，一致
\[
 \sum_{\ell\in I}\mu(\ell)\chi(\ell)\ell^{iv}\ll H X^{-c_0} \tag{8}
\]
某 \(c_0=c_0(\delta_0,C_0)>0\)。具体以半整数 y 计算前缀且 \(y\asymp H\)，Perron 用 \(1/L(s-iv,\chi)\), \(c=1+1/\log y,\ T=X^{C_0+6}\)。截断误差 \(O(y\log^2(2y)/T)\)：系数 ≤1，Perron 误差 \(\sum_\ell (y/\ell)^c\min(1,(T|\log(y/\ell)|)^{-1})\)，在 \(y/2<\ell<2y\) 以半整数距离≥1/2 的调和和控制，外部级数 ≤O(y log y/T)。移线到 Re s=3/4，reciprocal 在此区无极点，(7) 给任意预选小幂的 conductor bound，由 \(Q(2+T+|v|)\le X^{C_0+9}\)，可选 \(\epsilon\) 足够小使 vertical \(O(y^{3/4}X^{(C_0+9)\epsilon}\log T)\ll H X^{-c_0}\)，horizontal \(O(y^c X^{(C_0+9)\epsilon}/T)\) 更小。差前缀即任意短区间的一致绝对误差。主角色的 s=1 极点是 reciprocal 的零，不会穿过极点。

按 Hughes Lemma30 的精确恒等式 \(\mu R_Z=\mu*1_{P^+(\cdot)\le Z}\)（prime-power 局部核验），处理 \(\mu\) 的 rough 支撑。若 \(D\ge X^{\delta_0}/2\)，\(I\subset[D,2D]\)，对 smooth a≤\(D^{1/2}\) 用 (8) 于 I/a；\(\sum_{a \text{ smooth}}1/a\ll\log Z\le L\)。a>\(D^{1/2}\) 平凡估计实际内层长度 O(D/a)（a≤2D 才有实项），用 Rankin 权 \(\eta=1/\log Z\) 得
\[
 D\sum_{a>D^{1/2}, a\text{ smooth}}1/a
 \le D\exp[-\log D/(2\log Z)]
 \prod_{p\le Z}(1-p^{-1+\eta})^{-1}
 \ll D L^{O(1)}e^{-c L^\kappa}.
\]
最后乘积由 \(p^\eta\le e,\ \sum_{p\le Z}p^{-1}\ll\log\log Z\) 及对数 Euler 因子界，固定小 p 单列。因此
\[
 \sum_{\ell\in I}\mu(\ell)R_Z(\ell)\chi(\ell)\ell^{iv}
 \ll_A D L^{-A}\tag{9}
\]
任意固定 A；此处 smooth tail 只是 \(e^{-c L^\kappa}\)，**不能**把 (9) 说成幂节约。

最后 d|r_0 的素因子 ≤\(L^{A_0}<Z\)，故 \(d\mid m\iff d\mid s(m)\)。令 \(m=s_1\ell,\ s_1\) Z-smooth、\(\ell\) Z-rough，\(m\in I_M,\ \ell>U_0\)。χ(m/d)=χ(s_1/d)χ(\ell)，而 \(m\perp n\) 已由 χ(m/d) 自动强制（d⊥n, n|Q）。可按 smooth s_1 分组；I(s_1) 是 [M/s_1,2M/s_1] 中的区间与 \((U_0,\infty)\) 的交集，非空则 \(M/s_1\ge X^{\delta_0}/2\)。用 (9) 于 \(\ell\) 和相位 \(t+v_0\)，再用 \(|g_0|\le1\)：
\[
 \sup_{\chi}|M_\chi^{(d)}|
 \ll_A L^{-A}\sum_{\substack{s_1\text{ smooth}\\d\mid s_1}}\frac1{s_1}
 \ll_A d^{-1}L^{1-A}. \tag{10}
\]
所以吸收一个对数因子后得到任意 log saving/d。这正涵盖真实 admissible \(\alpha\)，不用假设任意 \(\alpha\) 也有取消。

## 5. 典型角色、极稀有角色与稀疏双对偶 Gram

### 5.1 归一化普通 Parseval

同一 χ 的 \(M_\chi^{(d)}N_\chi\) 是对 \(\ell=(m/d)k\asymp X/d\) 的角色 polynomial，系数绝对值 \(\ll L^C\tau(\ell)/X\)。因 \(Q=q/d\ge n\asymp X\)，此支撑中的每 residue 最多 O(1) 个整数。于是精确角色 Parseval、Cauchy 每剩余类及 \(\sum_{\ell\le4X/d}\tau(\ell)^2\ll(X/d)L^3\) 给
\[
 \frac1{\varphi(Q)}\sum_{\chi\bmod Q}|M_\chi^{(d)}N_\chi|^2
 \ll \frac{L^{2C+3}}{dX}. \tag{11}
\]
这是 large-conductor 下直接代替原 t 的均方的向量估计；未假装每个 χ 有 A.P. 级抵消。

### 5.2 抽一个 band prime、多对角高矩

定义 \(g(y)=y\psi_0(y)e(\pm\lambda y)\)。Mellin Fourier \(g(y)=\int_{\mathbb R}\widehat g(u)y^{iu}du,\ \|\widehat g\|_1\ll (1+|\lambda|)^2\ll L^{2A_0}\) 由紧支撑和两次分部积分。由 \(Y^{-1}\psi_0(b/Y)e(\pm\lambda b/Y)=b^{-1}g(b/Y)\)，band 产品唯一分解、\(\psi\)（mod \(r_0\)）和 χ（mod Q）皆乘性，抽 band1 即
\[
 B_\chi=\int \widehat g(u)Y^{-iu}
 V_1^{-1}\sum_{p\in\mathcal P_1}
 \frac{\xi_1(p)\psi(p)\chi(p)p^{i(t+u)}}p\ H_\chi(t+u)\,du,
\]
其中其余 bands 的乘积 \(H_\chi\) 模至多1（各 \(\sum p^{-1}/V_i=1\)）。按 dyadic \(p\in[P,2P)\) 拆 O(L) 块（\(P\ge f/2,\ \log P\le L^\vartheta\)），抽取
\[
 P_\chi(v)=\frac1P\sum_{p\in\mathcal P_1\cap[P,2P)} v_p\chi(p)p^{iv},\quad |v_p|\le1.
\]
这里 \(v_p=\xi_1(p)\psi(p)P/p\)。对所有实数 v 均有效，不要求 u Fourier tail 短时才有 moment。以 (normalized χ counting) 的加权 \(L^2\) Minkowski、\(|H|\le1\)，欲证 (6) 只需证明将 B 换成任一 P 时的任意强 log 版，并乘 \(\|\widehat g\|_1^2 O(L^2)\) 等有限对数损失。

给大固定阈值指数 \(A_s\)，令
\[
 \mathcal E(v)=\{\chi\bmod Q: |P_\chi(v)|>L^{-A_s}\}.
\]
取 \(k=\lfloor(1-\eta)L/\log(2P)\rfloor,\ \eta=1/100\)。因 \((2P)^k\le X^{1-\eta}<Q\)，k 个 primes 的产品全为 mod Q 单位、且模 Q 同余等价整数相等。由角色正交和唯一分解，同一个产品的排列至多 k!，故一致于 v、任意有界权
\[
 \frac1{\varphi(Q)}\sum_{\chi\bmod Q}|P_\chi(v)|^{2k}
 \le k!(2/P)^k.
\]
Markov 给 \(|\mathcal E|/\varphi(Q)\le L^{2A_s k} k!(2/P)^k\)。取 log、\(k\le L/\log(2P)\)、\(\log k\le\log L\)、\(2P\ge f\ge L^{C_\flat}\)、\(\log P\le L^\vartheta=o(L)\)，得
\[
 \log\big(|\mathcal E|/\varphi(Q)\big)
 \le -(1-\eta)L+o(L)+(2A_s+2)L/C_\flat .
\]
因为 \(k\log P=(1-\eta)L+o(L)\) 在所有此 P 一致（取整损失≤log P，\(\log2/\log(2P)=o(1)\)）。选 \(C_\flat>100(2A_s+2)\) 且 Q≤\(X L^{A_0}\) 乘固定常数，故大 X 时
\[
 |\mathcal E(v)|\le X^{1/8}.\tag{12}
\]
事实上可取更小的任意固定正幂；这里留安全边际。这是由整数乘积严格对角得出的计数，不假设各角色 prime phases 独立。k 可达 \(L/\log L\)，但恰产品长度 <Q，所以没有提高矩超过大筛分辨率的问题。

### 5.3 稀疏角色对偶大筛（GRH）

对任意 \(\mathcal E\subset\{\chi\bmod Q\},\ |\mathcal E|\le X^{1/8}\)，任意 \(\beta_k\) 支撑于 \(I_{N'}\subset(N',2N']\)，\(|\beta_k|\le L^C\)，有对所有 t 的
\[
 \sum_{\chi\in\mathcal E}|N_\chi|^2\ll L^{2C}.\tag{13}
\]
证明：令 W∈\(C_c^\infty((0,\infty))\) 固定非负且 W≥1 于 [1,2]。对偶 Gram
\(G_{\chi,\chi'}=\sum_{\ell\ge1}W(\ell/N')\,\chi(\ell)\bar\chi'(\ell)\)；
对角 \(O(N')\)，不同 χ,χ′ 的 quotient character 非主（包括 imprimitive）。Mellin inversion 后把非主 L 的线从2移到 \(1/2+\delta\)，无极点；(7) 与 W 的快速 Mellin decay 给非对角
\[
 |G_{\chi,\chi'}|\ll_\delta (N')^{1/2+\delta} Q^\delta.
\]
取固定 \(\delta=1/100\)，因 \(N'=X^{1/2+o(1)},Q\le X L^{A_0}\)，\(|\mathcal E|(N')^{.51}Q^{.01}\le X^{.39+o(1)}=o(N')\)。每行绝对和因此 \(O(N')\)，对称 Gram 的谱 norm 也为 \(O(N')\)。W majorizes 原区间成对平滑，故 operator \(T:\ell^2(\mathcal E)\to\ell^2(I_{N'})\), \(c\mapsto\sum c_\chi\chi\) 的平方 norm≤\(O(N')\)。取 adjoint 作用于 \(\beta_\ell \ell^{it}\) 或其共轭（范数不变），除以 \(N'^2\)，即 (13)。这一步不靠 a priori \(\beta\) 对高模分布，也不需要 sharp incomplete character sums；关键是稀疏角色集及 GRH 对 pairwise quotient 的控制。

### 5.4 合成均方

在 \(\chi\notin\mathcal E(v)\)，以 \(L^{-2A_s}\) 乘 (11)：
\[
 \frac1{\varphi(Q)}\sum_{\chi\notin\mathcal E}|P_\chi(v)M_\chi^{(d)}N_\chi|^2
 \ll X^{-1}d^{-1}L^{2C+3-2A_s}.
\]
在 \(\chi\in\mathcal E(v)\)，\(|P_\chi|\le2\)，以 (10) 的 uniform 任意 log saving/d 与 (13)：
\[
 \frac1{\varphi(Q)}\sum_{\chi\in\mathcal E}|P_\chi(v)M_\chi^{(d)}N_\chi|^2
 \ll_{A} \frac{d^{-2}L^{-2A+2C}}{\varphi(Q)}
 \ll_A X^{-1}d^{-2}L^{-2A+2C+1},
\]
最后 \(\varphi(Q)\gg Q/\log\log(3Q)\gg X/L\)；此处用真实的归一化角色平均，而非未经归一化的 \(q\) 倍损失；**不需要** (10) 有幂节约。取 \(A_s,A\) 大，随后固定 \(C_\flat\) 大，给任意强的 (6)（抽 band 后 Minkowski 的对数成本已吸收）。该估计对 \(v=t+u\) 任意实数一致，故 u 积分全域有效，不需要在 GRH 中让 \(t+u\) 达无限高；(10) 仅施于 \(|t|\le X^2\) 和固定 \(|v_0|\le X^{O(1)}\)。

## 6. 收束 (1) 及尺度检查

由 (5),(6)、d 数 ≤\(r_0\)、(4) 的有界频率部分（高频尾 \(\ll_N X^{-N}\) 已单列），每边 residue vector 的平方 norm \(\ll r_0 X^{-1}L^{-D_1}\)。因此每 j 的 shifted pairing \(\ll (YX)^2 r_0 X^{-1}L^{-D_1}\)（虽 a,b 系数使用不同小角色、不同 t，Cauchy 各自统一估计）。再 sum j 共 \(r_0\)，两个小分母角色系数 L1 质量各 ≤\(r_0\)，\(\phi\) 的 λ 积分有测度 \(O(L^{A_0}/Y)\)，Mellin kernel L1 质量 \(L^{O(A_0)}\)，以及 \(\mathcal M_1\) 的 \(\ll L^{2A_0}\) 小弧。故总外尺度
\[
  (YX)^2 \times X^{-1}\times Y^{-1}=XY,
\]
其余全部 \(L^{O(A_0)}\) 成本（甚至可保留 d^-1 和 d^-2 的和，但没必要），一开始将 \(D_1\) 取足够大即可满足 D。高频尾用 trivial \(\|F\|,\|G\|\ll L^C\) 也远小于该尺度（\(Y=X^{o(1)}\) 不会淹没幂节约）。得到 (1)。此方法的核心条件是 (i) n 与 X 同阶，故原 high-modulus 角色正交有整数长区间尺度；(ii) M,N' 平衡，才可用稀疏 Gram 的 \(X^{1/8}\) 阈值（适当改阈值可覆盖某些其他幂尺度，但本文未声称覆盖完整非平衡 B16）；(iii) 单位端点使 gcd class 仅在小分母中变化且 Q≥n；(iv) admissible \(\alpha\) 确有 rough Möbius 因子和正幂阈值 U0，才得 (10)。

对真正反射 \(N-p\) 的适用性：取 \(\nu=-N\) 在 \(|\nu|\asymp X\) 时核本身的符号与变换完全有效（式 (2)-(4)）。然而原 Type II 的 Cauchy 引入 h>0 与原 amplification 的相同 h 归约等在负反射下需要重新处理支持；且原 Type I、small prime/nonunit pieces 仍独立存在，不能由此宣布 Goldbach。B16 的单位图 minor-arc 已无条件，B17 给出其配对 major arcs 的 GRH 条件模块；两者在同一个已明确的 balanced unit-restricted block 上均有任意 log saving。

## 7. 验证与引用定位

[verify-B17.mjs](verify-B17.mjs) 实际 V8 执行、无外部依赖，[verification.json](verification.json) 保存结果：2070 组正负 \(\nu\)、小模的 shifted-residue 精确整数相位系数等式；4764 个非单位小分母样本；414 组 gcd-class residue norm 一致；50 个高矩整数产品对角检验、3385 个产品，全部通过。代码只验证代数/计数，不证明 GRH、L bounds 或渐近式。无 Lean 运行或形式化结论。

Hughes v1 pp.28–30 admissibility、Lemma29/30、(U1)–(U5)；pp.36–37 (8.13)–(8.15) 原 major arcs 与 prime factor extraction；本稿替换其高模 \(q^6\) 展开及 t 长均方。标准 GRH conductor estimates 亦见 [Pearce-Crump, Negative discrete second moments of Dirichlet L-functions](https://arxiv.org/abs/2606.25094) Lemma19；本稿 §4.1 另给自足论证。所有新结论均限于本稿明确的条件与参数。
