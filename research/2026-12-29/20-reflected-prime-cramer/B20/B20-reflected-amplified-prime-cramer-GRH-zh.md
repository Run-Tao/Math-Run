# B20：真实反射 \(N-n\) 的 amplified prime–Cramér 比较（单位中心区，GRH）

2026-12-29｜接 [B19 宏观位移单位 Type II 全幂范围](../../19-unbalanced-unit-bilinear/B19/B19-unbalanced-unit-bilinear-GRH-zh.md)。本文独立改写 Hughes [arXiv:2612.15815v1](https://arxiv.org/pdf/2612.15815v1) §3 Type I、(2.2) 的第二条比较式及 Vaughan 分解，真正用于增长的负反射 \(\nu=-N\)，而不把固定 shift 的 Type I 结论无理由代入。核心是以 \(P=N-n>0\) 做 Type I 的变量，\((n,N)=1\) 等价于 \((P,N)=1\)；单位限制进入任意 bounded cofactor，不进行大小可能达到 N 的 rad(N) 剩余类分裂。原 \(\log(an+\nu)=\log n+O(1)\) 的固定 shift 近似也被按真实 n 区间的 partial summation 取代。

**本稿只证明 amplified \(\Lambda-\Lambda_w\) 的中心单位版本**。使用 GRH 条件性的 B19（Type I 本身按原 classical 大筛路线；GRH 不被本稿证明）。未证明所有 multiplicative f 的 unmarked 比较，也未对真正 B9/B10 点态核或 Goldbach 的主项作错误替代。以下 N 是目标偶数或任意正整数，不依赖 primorial。

## 1. 明确目标

固定 \(0<c_0<1/2,\ X=N\to\infty,\ L=\log X\)。令 \(I\subset[c_0X,(1-c_0)X]\) 为任意实区间（整数支撑，统一端点），\(P=N-n\) 也在同一中心可比范围。用原参数 \(0<\kappa<\vartheta,\ 2\vartheta+3\kappa<1,\ f\ge L^{C_\flat},\ Z=e^{L^{1-\kappa}},\ U=X^{1/5},\ E=X^{1/100},\ Q=X^{9/20}\)。bands 保留 \(f<p\le e^{L^\vartheta}\) 且 \(p\perp N\)，每 band harmonic mass \(V_i\asymp1\)（B16 删素数证明），\(\mathcal A_T\) 是固定 K0 个 bands 每个选一个 prime 的产品集。取
\[
 F(P)=\sum_{a h=P,\ a\in\mathcal A_T}\xi(a)\gamma(h),\quad
 |\xi(a)|,|\gamma(h)|\le1,\quad \xi(a)=\prod_{p|a}\xi(p).
\]
\(\Lambda_w(n)=c_w1_{(n,\prod_{p\le w}p)=1},\ c_w=\prod_{p\le w}(1-1/p)^{-1}\) 原模型，不修改 p|N 的归一化因子。由于 a⊥N，\(1_{(n,N)=1}F(P)=F^\star(P)\)，其中 \(F^\star\) 刚好用 \(\gamma(h)1_{(h,N)=1}\) 替换 \(\gamma\)；没有额外的剩余类展开，也没有 N 级权损失。下文把已吸收的 F★ 简记 F（它在 \(P\not\perp N\) 自动为0）。

**定理（GRH 条件）。** 任意固定 \(A_*>0\)，固定选足够大 \(K_0,B_*,C_\flat\) 后，统一于 N、I、所给 bands、ξ/γ 及 \(L^{B_*}\le w\le Z\)，
\[
 \boxed{\sum_{\substack{n\in I\\(n,N)=1}}
 (\Lambda(n)-\Lambda_w(n))F_{\rm orig}(N-n)\ll X L^{-A_*}.}\tag{1}
\]
这是宏观反射中原 (2.2) 第二式的 amplified、单位、中心 analogue。ξ 乘性用于 Type II 的 B19；Type I 可任意 ξ。

## 2. Type I 大筛输入可真正移植：仅用正变量 P

令 \(J=N-I\)，取任意区间 \(J'\subset J\)。总有 \(|F(P)|\le\tau(P)\) 且 \(\sum_{P\ll X}|F(P)|\ll_K X\)（每个 a 的 cofactor 长度 O(X/a)，\(\sum_a1/a=\prod_i V_i\asymp_K1\)，\(\#\mathcal A_T=X^{o(1)}\)）。更关键，若 \(y\le Q\)，
\[
 \sum_{\substack{P\ll X\\P\equiv N\pmod y}}|F(P)|\ll_K X/y . \tag{2}
\]
每 a 的条件 \(ah\equiv N\bmod y\)：若 \((a,y)>1\)，由于 \(a\perp N\) 无解；否则 mod y 唯一 h 类，计 \(O(X/(ay)+1)\)。综上 +1 总 \(\ll X^{o(1)}\ll X/Q\)。该结论对 y 不需先假为与 N 互素（低 conductor 展开则会要求该条件），无 \(\tau(N)\)、rad(N) 或 \(|\nu|\) 损失。

**Lemma21 的原证明完全 uniform。** 记 \(S(\chi)=\sum_{P\in J'}F(P)\chi(P)\)。其 high-conductor 大筛说：\(R\le Q\) 时
\[
 \sum_{y\le Q}\phi(y)^{-1}
  \sum_{\chi\bmod y,\ {\rm cond}\chi\in(R,2R]} |S(\chi)|
 \ll XL^3(R^{-1}+f^{-1/2}).\tag{3}
\]
为核一致性，若 \(\chi\) 由 primitive \(\psi\bmod r\) 诱导，\(y=r y'\)，则 \(\chi(P)=\psi(P)1_{(P,y')=1},\ \phi(y)\ge\phi(r)\phi(y')\)。固定 \(y'\)，依 a∼Y 拆 O(L) 层，P 的区间条件用半整数端点的截断 Mellin/Perron 形式分开（下一节具体证明；L1 O(L)，点误差 \(O(X^{-2})\)），得到 a 长度 O(Y) 与 h 长度 O(X/Y) 的 bounded 系数，且 \(\sum_{y'\le Q}1/\phi(y')\ll L\)。乘法大筛+ Cauchy 给 dyadic primitive r 的 a,h product 和
\[
 \frac1R[(R^2+Y)Y(R^2+X/Y)(X/Y)]^{1/2}
 \ll RX^{1/2}+(XY)^{1/2}+XY^{-1/2}+X/R.
\]
因 R≤Q=X^.45，Y=X^{o(1)}, \(Y\gg f\) 且 \(f=X^{o(1)}\)，头两项可吸收于 \(X f^{-1/2}\)。所有步骤只依正变量 P=ah、arbitrary bounded cofactor 与 mod q 的因子分配，不依 N 固定，因此 (3) uniform。此处引用原 multiplier large sieve（Hughes §3 pp.19–20），不是新假设。

**Lemma22 的低 conductor 归约。** 对 \(W_y\) 支撑 \(y\le Q,(y,N)=1,\ |W_y|\le L^C\tau_C(y)\)，取 \(1\le R_0\le f^{1/10}\)，原证明给统一式
\[
 \sum_y W_y \sum_{\substack{P\in J'\\P\equiv N(y)}}F(P)
 =\sum_{r\le R_0}\sum_{\psi\bmod r}^*
 \overline{\psi(N)}\sum_{P\in J'}F(P)\psi(P)V_r(P)
 +O(X L^{C_2}R_0^{-1/3}),\qquad
 V_r(P)=\sum_{\substack{r|y\\(y,P)=1}}\frac{W_y}{\phi(y)}. \tag{4}
\]
因为 \((y,N)=1\) 且 P≡N(y) 给 \((P,y)=1\)，有限角色正交完全成立，\(\overline{\psi(N)}\) 模≤1。截掉高 conductor 的证明如下（和原 Lemma22 同）：以 \(\Delta_R(y)\) 为 (R,2R] conductor 部分，点态 \(|\Delta_R(y)|\ll XR\tau(y)/\phi(y)\)（最多 O(Rτ(y)) 个角色），(3) 给无权平均。令 \(R_1=f^{1/10}\)，对 \(R_0\le R\le R_1\) 用 Hölder 指数3,3/2 及 \(\sum_{y\le Q}\tau_C(y)^3\tau(y)/\phi(y)\ll L^{O_C(1)}\)，得带权误差 \(\ll XL^{O_C(1)}R^{-1/3}\)。对 >R1 的全部剩余，点态 \(|\Delta_{>R_1}(y)|\ll X/y+XR_1\tau(y)/\phi(y)\) 来自 (2) 与减掉低 conductor；无权平均由 (3) 的 O(L) 个块 \(\ll XL^4/R_1\)（\(f^{-1/2}\ll R_1^{-1}\)）。同 Hölder 得 \(\ll XL^{O_C(1)}R_1^{-1/3}\)。总即 (4)。无处使用 N 的素因子数为常数。\(C_2\) 只依权的固定类指数，K0 影响隐常数。

## 3. Vaughan 恒等式与所有 smooth 截尾

令 \(R_Z(m)=1_{P^-(m)>Z}\)。在中心区，\(\Lambda(n)\) 非零且不 rough 必为 \(p^j\sim X,\ p\le Z,\ j\ge2\) 的素数幂，个数 O(ZL)=\(X^{o(1)}\)；\(\Lambda\le L,\ |F(P)|\le\tau(P)=X^{o(1)}\)，因此移除这些项的误差 \(X^{o(1)}\)（远小于 (1)）。无需假定 P,N0 的相互关系；单位已吸收。

对 n>U，原 Vaughan 恒等式精确为
\(\Lambda=\mu_{\le U}*\log-\mu_{\le U}*\Lambda_{\le U}*1+\mu_{>U}*\Lambda_{>U}*1\)（右侧与 \(\Lambda1_{>U}\) 相等，由 \(\log=\Lambda*1,\ \mu*1=\delta\) 直接展开）。乘 \(R_Z(n)\)，组成
\[
 \begin{split}
 T_1&=\sum_{dk\in I,d\le U}\mu(d)R_Z(d)R_Z(k)\log k\,F(N-dk),\\
 T_2&=\sum_{d\ell k\in I,d,\ell\le U}\mu(d)\Lambda(\ell)R_Z(d\ell)R_Z(k)\,F(N-d\ell k),\\
 T_3&=\sum_{dk\in I,d,k>U}\mu(d)R_Z(d)c_U(k)R_Z(k)\,F(N-dk),\quad
 c_U(k)=\sum_{\ell|k,\ell>U}\Lambda(\ell)\in[0,\log k].
 \end{split}
\]
\(\sum_{n\in I}\Lambda(n)F(N-n)=T_1-T_2+T_3+X^{o(1)}\)。

对 T1、T2 里 RZ(k) 精确用 \(\sum_{e|k,e|\Pi_Z}\mu(e)\)，\(\Pi_Z=\prod_{p\le Z,p\nmid N}p\)；因 F(N−n) 自带 \((n,N)=1\)，k 自动单位，p|N 不需进入这一筛积。Cramer 同样在单位支撑上 \(\Lambda_w(n)=c_w\sum_{e|n,e|\Pi_w}\mu(e)\)，\(\Pi_w=\prod_{p\le w,p\nmid N}p\)，**不**要求 w 大于 N 的每个素因子。

各展开均截 e≤E。丢失 e>E 的 n 必有 Z-smooth part \(s_Z(n)>E\)，数
\[
 \ll X\sum_{a>E,a\ {\rm smooth}}\frac1a
 \ll X L^{O(1)}e^{-c L^\kappa}
\]
由 Rankin 指数 \(1/\log Z\)（B17 §4.2），每 smooth a≤O(X) 的整倍 n 数 ≤O(X/a)。每个被截 n 的全部原权与展开权绝对值之和 \(\ll L^{O(1)}\tau(n)^{O(1)}\tau(N-n)\)：所有分解及 e 是 n 的因子，Vaughan 仅多固定个 divisor/prime-log 权。Cauchy/Hölder 和标准 divisor moments \(\sum_{m\ll X}\tau(m)^C\ll_C XL^{O_C(1)}\) 因而给总截尾 \(\ll_A XL^{-A}\) 任意固定 A。该论证同时处理 T1、T2 和 Cramer，包括非互素 d,\(\ell\) 和真实中心反射，没有用固定 shift 的一阶矩。截后 Type I moduli \(y=de\) 或 \(d\ell e\)，至多 \(U^2E=X^{.41}<Q\)，且 \((y,N)=1\) 可直接附加（F 已强制）。

## 4. T3 是 B19 的真实负反射应用

展开 F(N−dk)：
\[
 T_3=\sum_{d,k>U,\ dk\in I}\mu(d)R_Z(d)c_U(k)R_Z(k)
 \sum_{a h=N-dk}\xi(a)\gamma^\star(h).
\]
换 \(h'=-h\)，即 \(dk-N=a h'\)，\(\gamma'(h')=\gamma^\star(-h')\) 在 h′<0 支撑，bounded；正负域完全精确，无 h=0（中心区 N−dk>0）。由于 F★，可显式加 \((dk,N)=1\)，所以 d,k 分别 ν-unit，满足 B19 的单位假设。

按 d,k 的 dyadic 区间分 O(L²) 块，非空 central product 的 MN'∼X、\(M,N'\ge U/2\gg X^{1/6}\)。\(\alpha_d=\mu(d)R_Z(d)1_{d>U}\) 为 B19 admissible（s(d)=1；若不是 rough 则0），\(\beta_k=c_U(k)R_Z(k)1_{k>U}\ll L\)；区间和单位限制都允许。

还需准确分开 dk∈I，不能粗用固定 shift 的正域近似。将 I 的端点移到等价半整数 \(a_0,b_0\)。对支撑 \(z=dk\asymp X\) 的整数，
\[
 1_{z\in I}=\frac1{2\pi}\int_{|t|\le X^4}
 z^{-it}\frac{b_0^{it}-a_0^{it}}{it}\,dt+O(X^{-3}).
\]
这是 log 变量的截断 Fourier indicator：全积分分离端点，两者与 \(\log z\) 距离≥\(c/X\)，对尾 sine integral 分部积分得 \(\ll1/(X^4\cdot X^{-1})\)。核在0的值 \(\log(b_0/a_0)\) 有界，L1 \(O(L)\)（\(\min(O(1),2/|t|)\)）。故精确引入 \(d^{-it}k^{-it}\)（\(|t|\le X^4\)），符合 B19 的 arbitrary fixed-polynomial height 约束。点误差乘 \(\sum_{n\ll X}L\tau(n)\tau(N-n)\ll XL^{O(1)}\) 幂小。每 dyadic × t 的 B19 (1) 任意 log saving、乘 O(L³) 代价后得到
\[
 T_3\ll_A X L^{-A} \quad\text{对任意固定 A，在 GRH 下。}\tag{5}
\]
这一步是完整的 B19 实际应用，未把 \(n+\nu<0\) 当成原 F 的正 argument；用的是真实 P=N−n 及反射后的 h'。

## 5. Rough 模 d 的低 conductor 因子：uniform 于 \(PN\)

记 \(K=PN\le X^2\)（此 K 不同于 K0）。对任意 K≤\(X^2\)：
\[
 D(K)=\sum_{\substack{d\le U,P^-(d)>Z\\(d,K)=1}}\frac{\mu(d)}{\phi(d)},
 \quad E(K)=-\sum_{\substack{d\le U,P^-(d)>Z\\(d,K)=1}}\frac{\mu(d)\log d}{\phi(d)}.
\]
（函数 E(K) 与截断数 \(E=X^{1/100}\) 用上下文区别）。Hughes Lemma23 的原证明可在 K≤X² 上统一复现，得
\[
 D(K)\ll_A L^{-A},\qquad E(K)=c_Z\{1+O(L/Z)\}+O_A(L^{-A}). \tag{6}
\]
为避免 K 改变造成误用，展开细节：对应无 d 上界 Dirichlet series
\[
 \sum_{\substack{P^-(d)>Z\\(d,K)=1}}\frac{\mu(d)}{\phi(d)d^s}
  =\zeta(1+s)^{-1}\sum_{v\ge1}u(v)v^{-s},
\quad
 u(p^j)=
 \begin{cases}p^{-j},&p\le Z\ \text{或}\ p|K,\\
 -p^{-j}/(p-1),&p>Z,\ p\nmid K,\end{cases}\quad j\ge1 .
\]
Euler factors 直接验证。以 \(\epsilon=1/(2\log Z)\)，\(\sum_v|u(v)|v^\epsilon\ll L^{O(1)}\)：p≤Z 时 Euler log \(\ll\sum p^{-1+\epsilon}\ll\log\log Z\)，p|K 且 p>Z 的素数数≤\(2L/\log Z\)，每项 \(O(Z^{-1+\epsilon})\)，其余项 \(\sum_p p^{-2+\epsilon}\) 收敛。故 v>U^.5 的绝对 tail（亦乘 log v）\(\ll L^{O(1)}e^{-c L^\kappa}\)（log v 可用 \(v^{\epsilon/2}/\epsilon\) 吸收）。
由 ζ 的标准零自由区/PNT，\(\sum_{\ell\le H}\mu(\ell)/\ell\ll \exp(-c\sqrt{\log H})\)，\(\sum_{\ell\le H}\mu(\ell)\log\ell/\ell=-1+O(\exp(-c'\sqrt{\log H}))\)；也可直接在本稿 GRH 假设下由 B17 的 reciprocal L 界和 Perron/partial summation 得幂尾，值分别来自 \(1/\zeta(1)=0\) 与 \((1/\zeta)'(1)=1\)。将上面卷积代入 D(K) 和 E(K)，按 v≤U^.5 与其余拆分：前者 \(\ell\) 上界 U/v≥U^.5，前缀值误差任意 log saving，后者已由 Rankin 控制（前缀与 log v 加权可用收敛/绝对粗和）。得到 \(D(K)\ll_A L^{-A},\ E(K)=\sum_v u(v)+O_A(L^{-A})\)。求 Euler product 的 s=0 值
\[
 \sum_v u(v)= c_Z
 \prod_{\substack{p>Z\\p|K}}\frac p{p-1}
 \prod_{\substack{p>Z\\p\nmid K}}\left(1-\frac1{(p-1)^2}\right)
 =c_Z(1+O(L/Z)).
\]
最后等号利用 \(\log K\le2L\)，不使用 N 的 radical 小或其因子都≤Z。由此 (6) 真正适用于反射低 conductor。

## 6. 比较 T1、T2 的 Type I 主项与 Cramér

将 T1 的 \(\log k=\log n-\log d,\ n=dk=N-P\) 精确拆成 T1D（\(\log n\)）和 T1E（\(-\log d\)）。按 §3 截尾后，两块 Type I 权为
\[
 W_y^D=\sum_{\substack{y=de,\ d\le U,\ e\le E\\P^-(d)>Z,e|\Pi_Z,(y,N)=1}}\mu(d)\mu(e),\quad
 W_y^E=-\sum_{\substack{y=de,\ \cdots}}\mu(d)\log d\,\mu(e).
\]
T2 的权
\(W_y^2=\sum_{y=d\ell e,\ d,\ell\le U,\ e\le E,\ P^-(d\ell)>Z,\,e|\Pi_Z,\,(y,N)=1}\mu(d)\Lambda(\ell)\mu(e)\)；
Cramer 权 \(W_y^{w}=c_w \mu(y)1_{y\le E,y|\Pi_w}\)。它们均符合 (4) 的固定 divisor 和 log bound，支撑 y≤Q。

取 \(R_0=L^B\) 足够大（依目标 A* 和固定权指数 C2）、\(C_\flat\) 使 \(R_0\le f^{1/10}\)，最后要求 \(w\ge L^{2B}\)。如此 \(r\le R_0<Z,w\) 的每个 prime≤w，故 \(r|d\ell e\) iff \(r|e\)（d,\(\ell\) rough）。记
\[
 \mathcal D_{r,z}(P)=\sum_{\substack{e|\Pi_z,\ e\le E\\ r|e,(e,P)=1}}\frac{\mu(e)}{\phi(e)} .
\]
绝对值≤\(\prod_{p\le Z}(1+1/(p-1))=c_Z\ll L\)。将 e 上界 E 移除的绝对尾 \(\ll_A L^{-A}\)：Rankin 权 \(1/\log Z\)，乘积 ≤\(L^{O(1)}\)，E 是正幂，指数 \(e^{-cL^\kappa}\)。因此
\[
 V_r^D(P)=D(PN)\mathcal D_{r,Z}(P),\quad
 V_r^E(P)=E(PN)\mathcal D_{r,Z}(P),\quad
 V_r^w(P)=c_w\mathcal D_{r,w}(P).
 \tag{7}
\]
均精确于截尾范围，因 rough d 与 smooth e 互素，且 \((y,P)=1\) 和 \((y,N)=1\) 的 d 部分合即 \((d,PN)=1\)。

T2 的 \(V_r^2(P)\) 可以拆为 D(PN) 乘 \(\sum_{\ell\le U,\ P^-(\ell)>Z,\ (\ell,PN)=1}\Lambda(\ell)/\phi(\ell)\) 乘 \(\mathcal D_{r,Z}(P)\)，至多 \(O(L^{O(1)}/Z)\) 的误差：
若 \((d,\ell)=1\)，\(\phi(d\ell)=\phi(d)\phi(\ell)\) 精确。若不互素且 \(\mu(d)\Lambda(\ell)\ne0\)，则 \(\ell=p^j,p>Z,\ d\) squarefree 且 p|d，\(\phi(d\ell)=\phi(d)\phi(\ell)p/(p-1)\)。将其 reciprocal 替换为 \(1/(\phi(d)\phi(\ell))\) 的差即使以全部正绝对和粗估，仍
\[
 \sum_{p>Z}\sum_{\substack{d\le U\\p|d,\ \mu(d)\ne0}}\frac1{\phi(d)}
       \sum_{j\ge1}\frac{\log p}{\phi(p^j)}
 \ll L\sum_{p>Z}\frac{\log p}{(p-1)^2}(1-1/p)^{-1}
 \ll L^{O(1)}/Z.
\]
乘 e 的绝对和 O(L) 也只加 log。这里 \(\sum_{d'≤U}1/\phi(d')\ll L\)，\(\sum_{\ell≤U} \Lambda(\ell)/\phi(\ell)\ll L^2\) 的平凡 log 乘 bound 足够。故由 (6)，\(V_r^D,V_r^2\ll_A L^{-A}\) uniformly P,r。再由 (4)，\(\sum_{n\in I'}\sum_{y|n}W_y^D F(N-n)\ll XL^{-A_*}\) 对任意中心子区间 I'（小 conductors 数≤R0²，取 (6) 的 A 足够大；(4) 误差依 B）。对 T1D 的 \(\log n\) 用**真实 n** 在中心区的 Abel：任意前段 I' 的同一界、端点 log=O(L)、变化 \(\int_{c_0X}^{(1-c_0)X}dn/n=O_{c_0}(1)\)，故只损 O(L)。这修复固定 shift 原 p.34 的 log N/log h 近似，而不是以 \(\log n\approx\log(N-n)\) 误求 cancellation。T2 亦 \(\ll XL^{-A_*}\)，通过取 B 大可预留任意固定对数余量。

最后比较 T1E 与 Cramer。令
\[
 \mathcal P_{r,z}(P)=\frac{\mu(r)}{\phi(r)}1_{r|\Pi_z,(r,P)=1}
    \prod_{\substack{p\le z\\p\nmid rNP}}\left(1-\frac1{p-1}\right).
\]
直接 Euler 展开给 \(\mathcal D_{r,z}(P)=\mathcal P_{r,z}(P)+O_A(L^{-A})\)。\(r\le R_0\le w\le Z\)，r 指示在 z=Z,w 相同，若 p=2 造成局部零亦**两边同时为零**，不除以它。否则
\[
 \frac{c_Z\mathcal P_{r,Z}(P)}{c_w\mathcal P_{r,w}(P)}
 =\prod_{\substack{w<p\le Z\\p\nmid NP}}
   \left(1-\frac1{(p-1)^2}\right)
   \prod_{\substack{w<p\le Z\\p|NP}}\frac p{p-1}
 =1+O( L/w).
\]
最后 \(\log(NP)\le2L,\ \sum_{p|NP,p>w}1/p\ll L/w\)，\(w\gg L^B\)；没有要求 p|N 均≤w。用 \(c_w/\phi(r)\ll L/\phi(r)\) 为 \(|V_r^w|\) 上界、(6),(7)，统一得到
\[
 |V_r^E(P)-V_r^w(P)|\ll \frac{L^2}{w\phi(r)}+L^{O(1)}/Z+O_A(L^{-A}).
\]
代至 (4)，\(\sum_P|F(P)|\ll X,\ \#\{\psi\bmod r\}^*\le\phi(r)\)，故低 conductor 差 \(\ll X R_0 L^2/w+X R_0^2(L^{O(1)}/Z+O_A(L^{-A}))\)。由 \(w\ge R_0^2,\ Z=e^{L^{1-\kappa}}\)，B,A 充分大，即 \(\ll XL^{-A_*}\)。选 \(B_*=2B\)。结合 Type I 的 large-conductor 错误 \(\ll XL^{C_2}R_0^{-1/3}\)，即
\[
 T_{1E}-\sum_{n\in I}\Lambda_w(n)F(N-n)\ll XL^{-A_*}.
\]
加上 T1D 与 T2 的 log 级可忽略、T3 的 (5)、prime powers 和 smooth truncation，得到 (1)。

## 7. 下一步的真实限制

- (1) 已证明的是真实反射坐标 N−n、任意固定中心 comparable 区间、**放大后的** prime–presieve 对数精度比较，不再只是抽象 Type II block。
- 要得到普通乘性 \(f(N-n)\) 而不是 F，仍需以 marked band identity / amplifier 装回并严格估少标记、平方因素和非单位端点；对实际 f=μ 等还需评估 Cramér 模型下的签名主项规模。这里不冒认这些为已完成。
- 对 Goldbach 需要正性的二素数主项，或与 B9/B10/B13 的最小相关余项精确等价的单边点态控制。不能从放大 prime-vs-Cramér 的比较孤立得出这些量的符号。它只是一个可继续用的算术引擎。

## 8. 有限核验与原文位置

[verify-B20.mjs](verify-B20.mjs) 实际 V8 运行，[verification.json](verification.json)。整数精确检查：3003组 Vaughan 卷积恒等式（691组 rough 位置），用形式变量 log(p) 的整数系数而非浮点对比；5992组 unit equivalence，14848组除去 p|N 的 Cramér 展开；20730组低 conductor Euler product 计数（含5097组 p=2 零因子），138组 shared prime φ(dℓ) 恒等式。全部通过。仅核代数，不验证 GRH 或渐近定理；未运行 Lean。

原文：§1 p.1 Λw 定义；§2 pp.7–8 (2.1),(2.2)、U/E/Q；§3 pp.19–20 Lemmas21/22；p.20 Lemma23；pp.22–23 Vaughan 分解、Cramer model 的低 conductor 比较。本文对这些证明逐项保证 N 增长、真实反向区间、unit cofactor 和参数一致性。
