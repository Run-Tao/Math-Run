# 完整原形临界小弧谱的无条件负尾反定理：相对奇异级数无下界

这一结果只涉及**原形零点窗在自然尖锐端点**的双零点统计量，不是素数表示数。它将 endpoint-major-arc-leakage.md 的固定 AP Fresnel 平均公式从局部高径权 f 推到完整原 W₀，并用 primorial 算术进程放大一个负 Fourier 系数。与此前局部窗的正、负平均均不同，本定理确实针对完整非负 cardinal 小弧窗。它不影响更宽窗口的 U16−MS1 或原 5/6 参数归约；不反驳强哥德巴赫猜想。

## 定理

设 W₀ 为原稿非负实偶 C_c^∞ cardinal 窗，支于 [−π−Δ,π+Δ]，0<Δ<π，且 2π 平移和恒1。取 b 实偶 C_c^∞([-1,1])，0≤b≤1、在 |t|≤1/2 恒1，并要求
$$
 B=\int b(t)dt<\frac{\pi}{2+1/\sqrt2}\quad(\text{例如 }B≤1.1).
$$
这样的 b 合法：将支于 ±0.025 的光滑偶概率密度与 [-0.525,0.525] 指示函数卷积，即在 ±0.5 平顶，支仅 ±0.55，积分1.05。规定尖锐端点参数
$$
Q_N=\lfloor N^{1/4}\rfloor,\qquad \eta_N=N^{-1/2},\qquad W_m=W_0(1-P_{Q_N,\eta_N}),
$$
P 为全部既约有理中心的周期平滑掩膜。真实双零点谱
$$
Z_m(N)=\sum_{\gamma\gamma'>0}N^{\rho+\rho'-1}
\frac{\Gamma(\rho)\Gamma(\rho')}{\Gamma(\rho+\rho')}W_m((\gamma+\gamma')/N).
$$
ρ、ρ′ 保留真实非平凡零点的 β、重数。记通常的 Goldbach 奇异级数
$$
\mathfrak S(N)=\sum_{q\ge1}\frac{\mu(q)^2}{\phi(q)^2}c_q(N).
$$
则无条件地
$$
\boxed{\liminf_{\substack{N\to\infty\\2\mid N}}\frac{Z_m(N)}{N\mathfrak S(N)}=-\infty.}
$$
精确地，对任何固定 C>0，都存在**一个固定偶模 d 与固定偶剩余类 r**，使某非负非零固定 h∈C_c^∞((1,2))（事实上任意这样的 h）满足
$$
\sum_{N\equiv r\,(d)}h(N/X)\big[Z_m(N)+C N\mathfrak S(N)\big]
\sim -\kappa_{C,d,r,h}X^2,
\qquad\kappa_{C,d,r,h}>0.
$$
由此在每个充分大的 dyadic 段存在该 AP 内的偶 N 使 Z_m(N)<−C N\mathfrak S(N)，且该和的负部均方≳_C X³。d 可以很大，选定后不随 X 变化。该 theorem 否定的是把近端点估计或原 5/6 归约无声搬到**尖锐原形窗**，绝不宣称真 R(N) 为负。

## 1. 完整窗口是否仍可使用固定 AP 公式？

定义
$$
K_\theta=\int\check b(u)e^{i\theta u^2/2}du,
\qquad
L(\alpha)=\sum_{k\in\mathbb Z}W_0(\alpha+2\pi k)(1-K_{\alpha+2\pi k}).
$$
重要：K 的参数是真实实轴代表，而非先 mod2π。对固定 d,r，原 endpoint 证明的 AP 公式在 B₀=W₀（非离0）时为
$$
\sum_{N\equiv r(d)}h(N/X)Z_m(N)
 =\frac{X^2}{d}\left(\int_1^2 s h(s)ds\right) A_d(r)+o(X^2),
$$
$$
A_d(r)=\sum_{q\mid d}\frac{\mu(q)^2}{\phi(q)^2}
 \sum_{a\bmod^*q}L(2\pi a/q)e^{2\pi iar/q}. \tag{1}
$$
这里单独核查 B₀ 含原点的变更。其物理核仍是
$$
g_N(t)=\frac{\chi(1+t/N)}{1+t/N}\check W_m(N\log(1+t/N)).
$$
真实谱变换 U16 的 (S) 在完整 W_m 本来成立，因为 0 孔令 W_m 在固定倍 η 邻域恒零；同号 R2 曲率估计的 dyadic 宽度条件 η≥N^-1/2 也恰成立。无条件误差为 O_ε(N^{77/130+ε})（Ingham + Guth–Maynard 的上述密度输入）。算术侧不能用 U16 最后物理到经典窗的 O(η^-2) 比较：这里保留准确 g_N，需 T1 的较细算术端点处理。

完整 base W₀ 及 θ=0 孔的全质量均为1+O_A(N^-A)，因为 ∫g=∫χ(e^{u/N})w(u)du、W₀(0)=1、θ=0 孔 A(0)=1，截断只在 |u|≫N，Schwartz 尾和 Nη=√N 给任意负幂。故 dx⊗dx、Λ⊗dx 等的阶跃主项 (N−2ψ(N)) 对 base 和0孔**完全抵消至任意负幂**，0孔半轴尾剩余 O_M((1+η|t|)^-M)（无需振荡）产生 O(η^-1 log N) 成本。非零 θ 的质量均为 O_A(N^-A)；在 u 变量对载波 e^{-iθu} 分部一次，半轴尾 ≪η|θ|^-1(1+η|t|)^-M，按实代表 |θ| 有界、Σ_{θ≠0}|θ|^-1≪Q²log Q，合计 O(Q²log²N)。含显式公式的低阶端点分布 E 的各项逐孔 O(log N)，沿用 U16 审稿。故 (T1) 对完整窗确给
$$
Z_m(N)=\sum_m R(m)g_N(m-N)+O_\epsilon(N^{77/130+\epsilon}+(Q^2+\eta^{-1})\log^2 N).
$$
与原 AP 证法的差别只有 θ=0。交换 N,m 有限（χ 令 m∈[X/2,3X]）。格点 t=m−N≡m−r (d)，去载波振幅的导数界 (D) 对所有有界 θ（也包括0）均成立；非共振、单个 q 截断的差分控制与第8节完全一样。θ=0 是一个新的共振中心，K_0=b(0)=1；固定 base 与0孔在 t 子格上产生相同的 1/d 主项而取消。其他共振 θ 的相位 e^{-iθ(m-r)} 和 Kθ 不变，固定 q 的 PNT AP 配对仍给 μ²(q)/φ²(q)。因此前稿第8节原形证明逐字推广为 (1)，没有假定实际 Goldbach 点态主项成立。

## 2. 不可避免的负 Fourier 系数，且序号为非零偶数

Kθ 关于实 θ 是 C∞（任何固定阶的 u^{2j}\check b(u) 绝对可积）。W₀ 紧支，故 L 为 C∞ 周期函数；并有 L(−α)=conj L(α)。因为 Δ<π，0 的唯一非零 W₀ 实代表是 θ=0，K_0=b(0)=1，所以 L(0)=0。这三点给 Fourier 级数
$$
L(\alpha)=\sum_{j\in\mathbb Z}\ell_j e^{ij\alpha},\qquad
\ell_j\in\mathbb R,\quad\sum_j|\ell_j|<\infty.
$$
实系数来自共轭对称，而非错误假设 L 实偶（实际上 K 有虚部）。Fresnel 公式给对 θ≠0，
$$
 |K_\theta|≤B/\sqrt{2\pi|\theta|}.
$$
取偶下标部分 L_e(α)=(L(α)+L(α+π))/2。π 的实代表只有 ±π、W₀ 各为1/2，由 L(0)=0，
$$
L_e(0)=\tfrac12(1-\Re K_\pi)≤\tfrac12(1+B/(\sqrt2\pi)).
$$
π/2 的实代表至少有 |θ|≥π/2。W₀ 非负且别名和1，故
$$
L_e(\pi/2)=\Re L(\pi/2)≥1-B/\pi.
$$
在给定 B 阈值下，右端严格大于上面的 L_e(0) 上界。展开绝对收敛级数，
$$
L_e(\pi/2)-L_e(0)
=-2\sum_{j\equiv2\,({\rm mod}\,4)}\ell_j>0.
$$
所以存在**一个固定 k₀≡2 mod4**，ℓ_{k₀}<0；特别 k₀≠0。并未依赖挑样本 Fourier 系数。

## 3. Primorial 算术进程放大那一个负系数

取 d=d_Y=2∏_{3≤p≤Y}p（平方自由），r≡−k₀ mod d，r 偶。定义有限奇异级数
$$
S_d(t)=\sum_{q\mid d}\frac{\mu(q)^2}{\phi(q)^2}c_q(t)
=\prod_{p\mid d}\left(1+\frac{c_p(t)}{(p-1)^2}\right).
$$
(1) 的有限分母求和与 L 的绝对收敛展开直接交换得
$$
A_d(r)=\sum_{j\in\mathbb Z}\ell_jS_d(r+j)=
\sum_j\ell_j S_d(j-k_0).
$$
所有 S_d(t)≥0（偶 t 的2因子为2，奇 t 为0），且 S_d(t)≤S_d(0)。奇 p|t 时局部因子与0相同 p/(p−1)；p∤t 时与0因子的比恰为 (p−2)/(p−1)。因此对任意固定非零 t，S_d(t)/S_d(0)→0：奇 t 已恒零，偶 t 只有限多个 p 整除它，其余比值乘积趋零，由素数倒数和发散。对 t=0 比恒1。由 |ℓ_j| 可和、支配收敛：
$$
\frac{A_{d_Y}(r_Y)}{S_{d_Y}(0)}\to\ell_{k_0}<0.
$$
进一步 S_{d_Y}(0)=2∏_{3≤p≤Y}p/(p−1)→∞；而 r_Y≡−k₀ 或 S_d(k₀) 所用 k₀ 为**固定非零偶整数**，其有限个素因子贡献固定，其他局部因子 1−(p−1)^{-2} 的乘积收敛为严格正数。因此 0<lim_Y S_d(r_Y)<∞，并有
$$
\boxed{A_{d_Y}(r_Y)/S_{d_Y}(r_Y)\to-\infty.}
$$
这里 Y 只是先选一个固定足够大的模数；在第4节令 X→∞ 时 Y、d、r 均固定。没有未经证明的增长模素数均匀性。

## 4. 真正 N𝔖(N) 在同一固定 AP 的平均，然后从平均推出无限负尾

对任意固定 d,r，h 如前，
$$
\sum_{N\equiv r(d)} h(N/X)N\mathfrak S(N)
=\frac{X^2}{d}\left(\int_1^2 s h(s)ds\right)S_d(r)+o(X^2).
$$
证明如下。平方自由 q 上 |c_q(N)|≤gcd(q,N)（局部 p−1 或1）。恒等式 gcd(q,N)=Σ_{e|q,e|N}φ(e) 给出
$$
 X^{-1}\sum_{N≤2X}|c_q(N)|
 \le 2\sum_{e|q}\phi(e)/e\le2\tau(q).
$$
乘固定有界 h(N/X)·N/X 并限制 AP 不增这个支配界；Σ_q μ²(q)τ(q)/φ²(q)=∏_p(1+2/(p−1)^2)<���。因此可交换 q 的无穷求和与 X→∞ 的加权均值。固定 q 内每个既约 a，e^{2πiaN/q} 在 N≡r mod d 的步长 d 上，只有 q|d 时共振；其余几何和有固定界，再对 N h(N/X) 一次分部求和，除 X² 后趋0。共振者的 Riemann 和给 d^{-1} c_q(r)∫s h(s)ds。于是所述平均成立。对固定偶 N，通常奇异级数 Σ_q 本来绝对收敛且为严格正数（有限 p|N 的因子和其余 ∏_{p>2} (1−1/(p−1)^2) 的正积）；不存在除零问题。

现在任给 C>0，取 Y 足够大使固定 d=d_Y、r=r_Y 满足 A_d(r)+C S_d(r)<0。将 (1) 与此节平均相加，即得到定理中的严格负加权平均常数。由于 h≥0，若某 dyadic 段所有该 AP 内的偶 N 都有 Z_m(N)+C N𝔖(N)≥0，平均不可能严格负。故无限多个偶 N 使 Z_m(N)/(N𝔖(N))<−C。C 任意，取增长 C 的子列即得 liminf=−∞。负部均方下界同样由 Cauchy–Schwarz 和 ∑h²=O(X) 立得。

## 5. 真正含义与不能得出的结论

这里被否定的原形窗参数**确为** Q=N^{1/4}、η=N^{-1/2}、b 的积分较小但完全合法，以及完整 W₀ 原窗。此前原参数 Q=N^{1/6}、η=N^{-5/12} 的物理 r→0，不适用此反 theorem；特别不能把本端点的强负尾结论拿去反驳原 5/6 归约。尖锐端点的真实统计量有强算术泄漏，不能直接视为 R(N)−N𝔖(N)。无条件证明 Goldbach 所需的估计依旧没有得到。采用对数退让（logarithmic-farey-endpoint.md）或重新构造 warped/inverse-chirped mask 产生不同对象；这两个正面方向完全不与本反 theorem 冲突。

复现数值仅检查合法示例的 L Fourier/AP 系数及同一 primorial 上的卷积公式，数学结论不依赖数值。这份独立证明不预设该结论在文献中的新颖性，也不声称已经由 Lean 形式化。

## 6. 定量加强：每个足够大 dyadic 段均有 −c logloglog X 级相对负尾

下面把固定 d 的平均严谨推广到 d≤(log X)^D 的任意**固定指数** D。只调用 Siegel–Walfisz 的对数模数范围；不把 PNT AP 错用于幂次大模数。此加强不影响前五节全然固定模的独立证明。

**(a) 物理格点和的统一性。** 沿用 endpoint AP 证明，第 4 节的 H_{m,θ}(t) 导数界
$$
|\partial_t^j H_{m,\theta}(t)|\ll_{j,L}X^{-(j+1)/2}(1+|t|/\sqrt X)^{-L}
$$
对全部有界 θ、m∈[X/2,3X] 一致。步长 d 的 j 次差分由长度 d 的 j 重积分表示；在任意步长 d 格点上按尾壳数求和，粗界 ||\Delta_d^j H||₁≪_j d^j X^{-j/2}，对 d≤(log X)^D 统一。若 θ=2πa/q 非共振（q∤d），|1−e^{-idθ}|≥c/q，故完全存在的孔和≤C_j(dq/√X)^j。全孔 O(Q²)=O(X^{1/2})，取 j=8 后合计为某固定负幂，所有 log 因子可吸收。若 q 出现唯一可能的 q⁴ 跳变，截断格点和一次分部的边界是 O(X^-1/2)，而变差 Σ|H(t+d)−H(t)|≤∫|H'|=O(X^-1/2)，**此处不损 d**。对这一个 q 的非共振求和：
$$
\sum_{(a,q)=1,\,q\nmid d}|\sin(\pi da/q)|^{-1}\ll q\log(2q).
$$
证明：g=gcd(d,q)，q'=q/g≥2，映 a→(d/g)a mod q' 每个纤维至多 g 个；对 q' 个非零格点的正倒数正弦和≤C q' log(2q')。乘 g 即得，完全无需假设 d 固定。实别名数有界。截断孔族合计 O(X^{-1/4}log X)。其余 q⁴ 远离 m 超过 X^{1/2+δ₀}（固定 0<δ₀<1/4）时，替换为全孔或零孔的 Schwartz 尾可压任意负幂，且仍最多一个近跳变 q。

共振 θ∈(2π/d)Z 共有 O(d) 个相关实代表；其 q|d<Q_N，始终存在。Riemann 和差
$$
\left|\sum_{t≡m-r(d)}H(t)-d^{-1}\int H\right|≤\int|H'|\ll X^{-1/2}
$$
来自逐长度 d 单元平均比较。共振积分也有统一的 O(X^-1/2) 近似：令 z=t/√X、s=m/X，限制 |z|≤X^{1/16}（外尾任意负幂），N/X=s−z/√X，χ=1，η_Nu_N=z/√s+O(X^-1/2(1+z²))，θ(t-u_N)=θ z²/(2s)+O(X^-1/2 |z|³)，h、η 前因子误差 O(X^-1/2(1+|z|))。逆变换 \check A_θ,N 及其导数与 W₀(θ)\check b 的差为 O(X^-1/2) 乘任意 Schwartz 权；在两个相近、同号且同尺度的参数间用导数估计，再以 |e^{ia}-e^{ib}|≤|a-b|，各误差皆成 X^-1/2 乘可积的多项式×Schwartz，故积分误差 O(X^-1/2)。所有 θ 统一。固定 base 则在 |t|≤X^{1/16} 对 u_N=t+O(t²/X) 与 h(N/X) 作同样比较；按整个整数格点求 Schwartz 和，误差 O(X^-1)，不依赖 d。于是完整 AP 内核（含 θ=0 的 K_0=1 消除）有**带幂次统一误差**
$$
\sum_{N≡r(d)}h(N/X)g_N(m-N)
=\frac{h(m/X)}{d}\sum_{θ∈(2\pi/d)\mathbb Z}
 W_0(θ)(1-K_θ)e^{-iθ(m-r)}+O_D(X^{-1/5}).
$$
具体 1/5 仅取保守值，兼容上述 X^-1/4 log X、O(dX^-1/2) 和全孔尾。

**(b) 真算术平均在对数模数下统一。** 对 θ=2πa/q 的任何既约实代表、q≤(log X)^D，Siegel–Walfisz 给任意 A>0
$$
\sum_{n≤t}\Lambda(n)e^{-iθn}
=\frac{\mu(q)}{\phi(q)}t+O_{A,D}(X(\log X)^{-A}),\qquad 0≤t≤3X,
$$
一致于 a,q,t。说明：t<X^{1/2} 时用 PNT 的粗 ψ(t)≪t，误差可吸收；其他 t 有 log t≍log X，Siegel–Walfisz 对 q≤(log t)^{D+1} 的进程余项取目标 A+D+3 的对数节省，乘 ≤φ(q) 个剩余类也足够。非互素项 q 的素因子幂总权 O(log q log X) 可吸收。对此累计式分别在 n,n' 上作 Stieltjes 分部求和，h((n+n')/X) 及其积分的一阶总变差由固定 h 控制，得到
$$
\sum_m R(m)e^{-iθm}h(m/X)
=\frac{\mu(q)^2}{\phi(q)^2}X²\int_1^2s h(s)ds+O_{A,D}(X²(\log X)^{-A})
$$
一致。具体第一次对 n 固定 n' 使用 ∫|∂_t h((t+n')/X)|dt≤C 并用 Σ_{n'≤3X}Λ(n')≪X 吸收误差；第二次应用累计式到 ∫ h((t+n')/X)dt 这个大小 O(X)、变差 O(X) 的函数，给同样误差。共振 θ 仅 O(d) 个，除以 d 后误差不变。加上 (a) 与 T1 的原谱余项（均带幂次节省），于是对全部 d≤(log X)^D、r 有
$$
\sum_{N≡r(d)}h(N/X)Z_m(N)
=\frac{X^2}{d}\Big(\int_1^2s h(s)ds\Big)A_d(r)
+O_{A,D}(X²(\log X)^{-A}). \tag{2}
$$

**(c) 奇异级数平均同样统一。** 对 q>Q_*=(log X)^B 的尾，用上节支配界 Σ μ²τ/φ² 估计，归一化后≪_ε Q_*^{-1+ε}。其中平方自由 q 的 τ(q)(q/φ(q))²=∏_{p|q}2(1−1/p)^{-2}≪_ε q^ε（大 p 局部因子≤p^ε，有限小 p 吸入常数）。令 B 足够大于 D,A，则尾 O(log^-A X)。对 q≤Q_*，不共振的几何和对步长 d 至多 O(q)，对 N h(N/X) 分部一次成本 O(Xq)；乘既约 a 数目和权后即使粗加 O(X Q_*²) 也足够忽略。若 q|d≤Q_*，其 AP Riemann 和主项 d^{-1}c_q(r)X²∫sh，误差 O(X|c_q(r)|)；所有这类误差亦为 X·polylog。故
$$
\sum_{N≡r(d)}h(N/X)N\mathfrak S(N)
=\frac{X^2}{d}\Big(\int_1^2s h(s)ds\Big)S_d(r)
+O_{A,D}(X²(\log X)^{-A}). \tag{3}
$$

**(d) 选择缓增的 primorial。** 令 Y=loglog X，d_X=2∏_{3≤p≤Y}p，r_X≡−k₀ mod d_X。由 Chebyshev 或 PNT，log d_X=O(Y)，故 d_X≤(log X)^D 某绝对固定 D；(2)(3) 的统一结论正可使用。第3节的纯 Fourier/DCT 结果随 Y→∞ 保持，
$$
A_{d_X}(r_X)≤-c_1 S_{d_X}(0),\quad 0<c_2≤S_{d_X}(r_X)≤c_3 .
$$
Euler 有限乘积 S_d(0)=∏_{p≤Y}(1−1/p)^{-1} 展开包含所有 n≤Y 的倒数，故 S_d(0)≥Σ_{n≤Y}1/n≥log Y（甚至不需要 Mertens 精确常数）。取 c₄>0 足够小，使 C_X=c₄ logY 满足 A_d(r)+C_X S_d(r)≤−c₅ logY。用 (2)(3) 相加，选择 A>D+3 后余项（包括被 C_X 放大的 (3) 余项）为 o(X²/d_X)，所以加权平均严格负。对**每个充分大 X**，存在偶 N∈[X,2X]、N≡r_X mod d_X，满足
$$
\boxed{\frac{Z_m(N)}{N\mathfrak S(N)}\le -c_4\log\log\log X.}
$$
这比固定模的 liminf 更量化，仍是完整临界原形谱，不是对 R(N) 的命题。若另外使用已审 R2 + 密度的全角点态上界 |Z_m|≪_ε N^{71/65+ε}，则该负平均 X²logY/d_X 还迫使每段至少 ≫_ε X^{59/65−ε} 个上述偶 N（吸收 d_X 的 polylog 到略调小 ε），因为 G=N𝔖>0 使每个加权负贡献≤‖h‖∞|Z_m|。这只是对原形污染统计量的数量结论，不是实际 Goldbach 例外集下界。

## 7. 条件加强（Dirichlet GRH）：双重对数级相对负尾

在**广义黎曼假设 GRH**（所有 primitive Dirichlet L-函数，包含非主角色）下，还可将第6节 Y 的选择提高到 c₆ log X。此处明确保留为条件结果，与前六节无条件部分独立；不因任何软件或外部报道而将 GRH 当成已证输入。

固定 0<κ<1/4（例如 1/20），允许 d≤X^κ。第6节 (a) 仍给内核的 O(X^{-δ}) 误差且某个 δ>κ：全孔非共振总界 X^{1/2+j(κ−1/4)} 取固定大 j 足够小；截断唯一 q 的界 X^{-1/4}log X=o(X^{-κ})；共振 θ 共有 O(d)，各积分、Riemann 和差 O(X^-1/2)，合计 O(d X^-1/2)=O(X^{-1/2+κ})=o(X^{-κ})。固定 base 与远尾更小。真实谱 T1 总误差 O(X^{1+77/130+ε}+X^{3/2}log²X)=o(X^{2−κ})（ε 固定够小）。全部物理步骤未用 GRH。

算术侧改变：GRH 的角色显式公式给 Ψ(t,χ)=δ_{χ₀}t+O(√t log²(qt)) 对 primitive 及诱导角色均可用，后者另差模 q 素因子幂的 O(log q log(t+2))。把非互素素因子幂单独去除后，对既约 a/q 的加性和作乘法角色展开。主项 Gauss 权为 μ(q)/φ(q)，且
$$
 \sum_{\chi \bmod q}|\tau_q(\chi)|^2=\phi(q)^2
$$
（乘法角色 Parseval）。于是对 0≤t≤3X，
$$
\left|\sum_{n≤t}\Lambda(n)e^{-2\pi i an/q}
-\frac{\mu(q)}{\phi(q)}t\right|
\ll X^{1/2}q^{1/2}\log^2 X
$$
（对 t 很小用 trivial，分母 q≤X^κ；若 q=1 则普通 RH）。经两次与前节同样的 Stieltjes 分部求和，配对误差 O(X^{3/2}q^{1/2}log²X)，共振 O(d) 项并除 d 不增加幂次。因此总误差 O(X^{3/2+κ/2}log²X)=o(X^{2−κ})（实际只需 κ<1/3）。(2) 的首项由此仍成立，一致余项 O(X^{2−κ−ε₀}) 某固定 ε₀>0。

奇异级数的 (3) 统一推导改取 Q_*=X^{κ+ε₁}。先选小固定 ε₁>0，再选足够小 ε₂>0，令 (κ+ε₁)(1−ε₂)>κ 且 (κ+ε₁)(1+ε₂)<1−κ。于是 q>Q_* 尾归一化 ≪Q_*^{-1+ε₂}=o(X^-κ)，低 q 非共振 Abel 总误差 O(X∑_{q≤Q_*}q/φ(q))≪XQ_*^{1+ε₂}=o(X^{2−κ})。共振主项的步进 Riemann 误差也更小（Σ_{q≤Q_*}1/φ(q)≪Q_*^{ε₂}）。故 (3) 同样有固定幂次余量。

现在令 Y=c₆ log X，c₆>0 足够小使 Chebyshev 上界下 d_X=2∏_{3≤p≤Y}p≤X^κ。r_X≡−k₀ mod d_X，仍有 A_d(r)/S_d(r)≤−c₇ logY。因 logY=loglog X+O(1)，上述误差远小于 X²/d（包括乘 c log Y 后的 (3) 误差），从加权平均严格负迫使在每个充分大的 X≤N≤2X 内有真偶 N 满足
$$
\boxed{Z_m(N)/(N\mathfrak S(N))\le -c_8\log\log X\qquad (\text{条件：Dirichlet GRH}).}
$$
这是临界原形窗失败现象的更快速定量率，不改善也不涉及实际哥德巴赫正性。
