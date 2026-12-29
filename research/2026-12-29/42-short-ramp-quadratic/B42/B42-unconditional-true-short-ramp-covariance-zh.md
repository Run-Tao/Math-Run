# B42：真 Λ 的短 ramp 二次协方差（无条件）、rough 子集与 polynomial marker 局部方差

2026-12-29｜接 [B33 centered powers](../../33-centered-power-geometry/B33/B33-centered-powers-and-large-factor-positive-GRH-zh.md)、[B34 rough reduction](../../34-rough-centered-residual/B34/B34-single-small-prime-elimination-GRH-zh.md)、[B37 localized tuples](../../37-localized-factor-geometry/B37/B37-polynomial-factor-localized-moments-GRH-zh.md)、[B41 common positive marker model](../../41-positive-polynomial-marker-model/B41/B41-nonnegative-common-prime-support-model-GRH-zh.md)。本稿在真正 \(\Lambda(N-P)\) 权下，证明 short divisor ramp 的二次协方差 **min(t,s)**（Brownian covariance form），及条件 polynomial marker 的 interval-overlap/triangular covariance。ordinary BV 足够，解析 T^a uniform 仅用经典 ζ zero-free PNT；**本稿定理无条件**，无需 B20 / Dirichlet GRH（虽前面 rough/mark 选参原用于条件性甲路线）。它给出真正实际素数正性、平方 moment 与 parity 的 Bessel 约束；还精确分离 B41 的 prime-support marker 模型和 B39 的 unsigned 条件。中心 D1、signed parity 仍未解。

## 1. 定理

N偶，L=logN,ℓ=logL,S=𝔖(N)，P=N−n，I任意中央整数子区间，n,P≥N/L^C。令 \(F_t(P)=\sum_{d|P}\mu(d)(t-\log d)_+\)。
两种求和支撑：
* 全 unit \( \mathcal C(I)=\{n\in I:(P,N)=1\}\)；
* 或 B34 rough+few-mark \( \mathcal W(I)\)，但**此处重选共同 base band 参数 \(0<\kappa<\vartheta<1/5\)**（B20/B33 允许，η∈(ϑ,1/3)，K0固定，\(y=e^{L^\sigma},\sigma<\vartheta\)；若以前选择较大 ϑ，本 extension 不擅自覆盖）。此处只需 small bands 总 prime ≤\(\exp(L^\vartheta)\)、K0 fixed；不用 GRH comparison 定理。

对任意 fixed θ,ψ>0, θ+ψ<1/2，令 t=θL,s=ψL（可统一于有固定安全余量的 compact ranges），对上述任一支撑 \(\mathcal A(I)\)，
\[
 \boxed{\sum_{n\in\mathcal A(I)}\Lambda(n)\mu²(P)F_t(P)F_s(P)
       = |I|S\,\min(t,s)+o(NS L).}\tag{1}
\]
特别 θ<1/4 时真实 **variance** \(\sum\Lambda\mu² F_{\theta L}^2=|I|S\,\theta L+o(NSL)\)。误差 uniform I，非短 I 相对 claim。 
再取 polynomial prime marker interval \(\mathcal P=[N^a,N^b]\cap\mathbb P,\ 0<a<b<\min(\theta,\psi)\)，且 θ+ψ+b<1/2，p⊥N，任意 bounded \(\xi_p\)（实或复，统一 bound）。定义 \(h(p)=(p-1)/(p(p-2))\)。则
\[
 \boxed{\sum_{p\in\mathcal P,p\nmid N}\xi_p
    \sum_{\substack{n\in\mathcal A(I)\\ p\mid P}}
          \Lambda(n)\mu²(P)F_t(P)F_s(P)
   = |I|S\sum_{p\in\mathcal P,p\nmid N}
          \xi_p h(p)(\log p-|t-s|)_+ + o(NSL).}\tag{2}
\]
此为**aggregated** marker formula，不宣称每个 p 的 \(O_A(NL^{-A})\) 误差相对于 \(N/p\) 小。θ=ψ 时 main=\(|I|S\sum \xi_p h(p)\log p\)。与 (1) 比较，marker covariance 为 triangular kernel（交叠窗），具有真正 prime-factor 局部区分能力。两式不使用 μ(P) 全体 sign cancellation。

## 2. Actual weighted BV 与平方自由 Euler（joint d,e,v）

统一把 rough+few-mark 条件用 B34 exact occupied-set 展开乘 rough avoidance；每项就是 \(1_{P\perp\Pi}\)，Π 是部分旧 band union 和 small primes≤y 的 union。所有 primes ≤exp(L^ϑ) 且⊥N，H_Π=∑1/p≤ϑℓ+O(1)。even Bonferroni m=O(ℓ)（足够精度）展 \(\sum_{v|P,v|\Pi,\omega(v)≤m}\mu(v)\)。全 unit 情况就是 v=1，无需 avoidance expansion。|B_m|≤τ(P)，omitted degree m+1 的 absolute error 用 \(|F_tF_s|\le L²\tau(P)^2\)，Λ≤L，\(\sum_{P≤N,v|P}\tau(P)^2\ll \tau(v)^2 NL³/v\)，故 factorial \((4H_\Pi)^{m+1}/(m+1)!\) 给任意 log 小。带一个 p marker 时额外 sum bounded \(\sum_{p|P}1≤τ(P)\)，只将 fixed divisor moments 与 factorial 中常数增大。截 μ²(P)=∑_{j²|P}μ(j) 到 j≤L^B，tail 按 \(\tau(j²)^C N/j²\) 的 fixed divisor moments 亦任意 log 小。

模 \(l=[d,e,v,j²]\le N^{\theta+\psi+o(1)}\)（有 marker p 时乘 p≤N^b，故 l≤N^{θ+ψ+b+o}）。所有 d,e,j,v,p⊥N（unit P）；实际 n≡N mod l reduced，ordinary maximal BV 落固定小于 .5 的范围。给定 l，d,e,v,j,p均是 divisors l，重计≤τ(l)^5（无 marker 4），log weights≤L²。ordinary BV weighted with fixed τ powers 由 threshold \(\tau(l)^5≤L^M\) 和 tail \(E(l)\ll NL/l\)、\(\sum_{l≤N}\tau(l)^{10}/l=L^{O(1)}\) 得。去 explicit unit mask（保留各 d,e,v,j,p⊥N），实际 exception Λ(n)>0 with (P,N)>1 仅 prime powers of primes dividing N，总 N^o（含 fixed τ powers），不依 GRH。

平方自由 Euler 的 aggregate absolute budget：设 conditioned squarefree \(c=v\)（或 c=p v，p与v disjoint，因为 polynomial p≫all avoidance primes）。对 d,e 分 d=d1 d2,e=e1 e2，d1,e1|c，(d2 e2,c)=1；\([c,d,e]=c[d2,e2]\) squarefree。对 squarefree j，
\[
 \frac1{\phi([j²,c,d,e])}
 =\frac{\phi((j,c))\phi((j,[d2,e2]))}
        {j\phi(j)\phi(c)\phi([d2,e2])}.
\]
将 d2,e2 以 gcd g 及两个余因子（squarefree成对互素）分解，再正放宽各个和，使用
\[
 \sum_{k≤N,\ \mathrm{sqfree}}\frac{\phi((j,k))}{\phi(k)}
 \le\sum_{a|j}\phi(a)\sum_{k≤N,a|k}1/\phi(k)
 \ll\tau(j)L
\]
（\(\phi(ak)\ge\phi(a)\phi(k)\)）。故全 d,e sum ≤\(L^3\tau(c)^2\phi((j,c))\tau(j)^3/(j\phi(j)\phi(c))\)。v放宽至所有 avoidance prime products：
\[
 \sum_{v|\Pi}\tau(v)^2\phi((j,v))/\phi(v)
 \le 5^{\omega(j)}L^{O(1)}.
\]
有 marker p 时另乘 ≤4 的 τ(p)^2，并
\(\sum_{p∈\mathcal P}\phi((j,p))/\phi(p)\ll 1+\omega(j)\)（p polynomial harmonic，p|j count）；全 j 的 absolute budget \(\ll L^{O(1)}\) 乘收敛 \(\sum_j\tau(j)^3 5^{ω(j)}(1+ω(j))/(j\phi(j))\)，j>B_s 尾给 \(B_s^{-1/2}\)；故扩 j至无穷仍任意 log 小。这里不能把 v 的 N^o 个各自误差独立乘起来。

B31 exact Euler:
\[
 A_0(N)=\prod_{p\nmid N}(1-1/[p(p-1)]),\quad
 a(p)=\frac{p-1}{p²-p-1},\quad a(d)=\prod_{p|d}a(p)\ {\rm(squarefree)} .
\]
\(\sum_{(j,N)=1}\mu(j)/\phi([j²,c,d,e])=A_0(N)a([c,d,e])\)（p∤[c,d,e] factor 1−1/[p(p−1)]；p|则1/p，a ratio）。因此每 conditioning c 的 main 是 \(|I| A_0(N) Q_c(t,s)\)，其中
\[
 Q_c(t,s)=\sum_{d≤e^t,e≤e^s;(de,N)=1}\mu(d)\mu(e)\,
               a([c,d,e])(t-\log d)(s-\log e).
\]
（d,e indices distinct于 exp notation；均 squarefree由 μ。）下面求值完全 Euler/实二次型。

## 3. 自足 unconditional analytic input（uniform Q≤N^C）

令 \(h(p)=a(p)/(1-a(p))=(p-1)/(p(p-2))\)，在 squarefree support multiplicative。定义
\[
 T^a_Q(x)=\sum_{d≤x,(d,Q)=1}\mu(d)a(d)\log(x/d),\qquad
 C^h_Q(x)=\sum_{r≤x,(r,Q)=1}\mu²(r)h(r)
\]
（x<1 时 T=0）。Q偶、Q≤N^C fixed。
\(\prod_{p\nmid Q}(1-a(p)p^{-s})=\zeta(1+s)^{-1}H^a_Q(s)\)；
\(\prod_{p\nmid Q}(1+h(p)p^{-s})=\zeta(1+s)H^h_Q(s)\)。
H^a系数：p|Q 时 \(p^{-j}\) at p^j；p∤Q 时 \(-p^{-(j-1)}/[p(p²-p-1)]\)。H^h系数：p|Q 仅 hcoef(p)=−1/p；p∤Q 仅 hcoef(p)=h(p)−1/p=1/[p(p−2)], hcoef(p²)=−h(p)/p。其余0。故 H^a(0),H^h(0) positive 且
\[
 H^h_Q(0)=1/H^a_Q(0),\qquad
 A_0(N)H^a_N(0)=S(N),\qquad 
 H^a_{N r}(0)=H^a_N(0)\prod_{p|r,p\nmid N}(1-a(p))^{-1}.
\]
第一式逐素数 \((1-1/p)(1+h(p))=(1-1/p)/(1-a(p))\)。absolute sums of H coefficients at 0≪\(\ell\)（finite product over Q primes 由 Mertens 最大阶 bound Q/φQ≪ℓ；非 Q factors绝对收敛）。同 \(\log p/(p−1)\) 等求和至多 O(ℓ)（小 p≤L² 用 weighted Mertens，大 p 用 ∑logp≤CL），非 Q derivatives tail收敛，所以 \((H^h_Q)'(0)\ll H^h_Q(0)\ell\)。

**Unconditional T_base:** 经典 de la Vallée Poussin zero-free region for ζ 给 \(M(x)=\sum_{n≤x}\mu(n)\ll x e^{-c\sqrt{\log x}}\)（标准 PNT zero-free consequence，非 Dirichlet GRH）。Abel partial summation 与 Dirichlet limit \(1/\zeta(1+s)\to0\) imply \(A(x)=\sum_{n≤x}\mu(n)/n=O(e^{-c'\sqrt{\log x}})\)：M bound 保证 A limit exists；Abel limit 识别为0。又 \(\int_1^\infty A(u)du/u=\lim_{s↓0} [s\zeta(1+s)]^{-1}=1\)（A tail绝对收敛，dominated convergence）。故
\(T_1^*(x)=\int_1^x A(u)du/u=1+O(e^{-c''\sqrt{\log x}})\)，globally bounded。此是 classical ζ input，与 B17 GRH reciprocal 不同。

取保守 \(x_0=\exp(\ell^4)\)（log x0=o(L)），\(\sigma_0=\log\ell/(2\ell)\)。两 H absolute Rankin sums ≤\(\exp(O(\ell\log\ell))\)：p|Q, p≤L²，\(p^{\sigma_0}≤\ell\)；p>L² count O(L/ell)，contribution O(1/L)，其余 Euler factors absolute uniformly convergent。于是 \(r>\sqrt x\) 的 H coefficient tails（含 log r factor）对 x≥x0 以 Rankin 任意log小（\(\sigma_0\log x0\gg\ell\log\ell\)）。convolution with \(T_1^*(x/r)\) 或 harmonic \(\sum_{n≤y}1/n=\log y+\gamma_{\rm E}+O(1/y)\) 给
\[
 T^a_Q(x)=H^a_Q(0)+O_A(L^{-A}),\qquad
 C^h_Q(x)=H^h_Q(0)(\log x+\gamma_{\rm E})+(H^h_Q)'(0)
                    +O_A(L^{-A})\quad(x\ge x_0).
 \tag{3}
\]
small-x 全域 \(T^a_Q(x)\ll\ell\)（卷积 bounded T_base ×absolute H sum）；h 其正 harmonic interval \(\sum_{A<r≤B} \mu²(r)h(r)\ll1+\log(B/A)\) uniformly A>0 (A≥1 亦可)，因 h(p)≤1/(p−2)，B25 elementary harmonic convolution positive bound。这个 interval bound 用于 transition，不能逐个 r 贴点态误差。全部 (3) 是**无条件**，只引用 classical ζ/Mertens 与 ordinary BV。

## 4. Exact positive Selberg quadratic identity 和窗口求值

拆 d=d1 d2,e=e1 e2，d1,e1|c，d2,e2⊥cN，
\(a([c,d,e])=a(c)a([d2,e2])\)。定义
\(\lambda_t^{(c)}(d2)=\mu(d2)\sum_{d1|c}\mu(d1)(t-\log d1-\log d2)_+\)。
由 \(1/a((d2,e2))=\sum_{r|(d2,e2)}1/h(r)\)，exact bilinear Selberg identity 给
\[
 \boxed{Q_c(t,s)= a(c)\sum_{\substack{r\le e^{\min(t,s)}\\(r,cN)=1}}
     \mu²(r) a(r)\!\prod_{p|r}(1-a(p))\,
       U_{N c r,c}(e^t/r)\, U_{N c r,c}(e^s/r),}\tag{4}
\]
其中 \(U_{Q,c}(x)=\sum_{d1|c}\mu(d1)T_Q^a(x/d1)\)。
**记号** \(a(r)\prod_{p|r}(1-a(p))\) 是逐素数乘积，不是整体 \(a(r)(1-a(r))\)；它来自 \(a(r)^2/h(r)\)。这是 r 支撑绝对和收敛区间的真实权。t=s 右侧非负，arbitrary t,s 为 bilinear form。

### 4.1 full c=1

r≤\(e^{\min(t,s)}/x_0\)，两 T 大 x ≈H_Nr^a。由 exact local identities，
\(a(r)^2/h(r)\cdot(H_{Nr}^a(0))²=(H_N^a(0))² h(r)\)。
(3) 给 harmonic r sum main \(H_N^h(0)\min(t,s)\)（减 log x0、constant O(polyℓ) 皆 o(L)），乘 A0 H_N^a² 即 S min(t,s)。near endpoint r∈(\(e^{\min(t,s)}/x_0,e^{\min(t,s)}\)] 的宽 logx0=ℓ⁴，用 T small-x O(ℓ)、h harmonic interval，cost O(ℓ^6)=o(L)。大 x 余量任意 log 乘 fixed polylog和普通 O(L) harmonic，可吸收。得 full (1)。

### 4.2 c=v with nontrivial avoidance

v>1、log v≤m L^ϑ=O(ℓ L^ϑ)，则 r≤\(e^{\min(t,s)}/(v x_0)\) 时每个 U 中所有 T large-x、constant \(\sum_{d1|v}\mu(d1)=0\)；U≪τ(v)L^-A。在剩余 r 窗（宽 log v+log x0），U的 absolute≤τ(v)O(ℓ)。故 aggregate error \(\ll a(v)\tau(v)^2\ell^{O(1)}(1+\log v+\log x0)\)（plus low-r 任意 log，根据同 weighted budget吸收）。所有 avoidance v 即便放宽全 Π：
\[
 \sum_{v|\Pi}a(v)\tau(v)^2=\prod_{p|\Pi}(1+4a(p))
 \ll L^{4\vartheta+o(1)} .
\]
因 H_Π≤ϑℓ+O(1) 和 a(p)=1/p+O(1/p³)；union of rough and band primes 仍≤exp(L^ϑ)，不能把 overlapping harmonic 重算两倍。故全部非空 v contribution ≤\(L^{5\vartheta+o(1)}=o(L)\)，proper eps/ℓ absorbs; exact occupied-set expansion 的 poly(ℓ) 项仍不改固定幂裕量。v=1 的净系数1（B31/B34 exact combinatorics）。乘 |I| A0≤N，即真 rough+unmarked (1) 完成，不靠 marked prime comparison；若已有不同大 ϑ parameters，不能偷用这个 extension，须重选 \(ϑ<1/5\)。

### 4.3 真 conditional polynomial p，c=p

p∤N, p∈[N^a,N^b], b<min(θ,ψ) fixed。此时 (4) 的 \(U_{Npr,p}(x)=T^a_{Npr}(x)-T^a_{Npr}(x/p)\)。除两段 transition（x∈[1,x0] 或 [p,p x0]，各 log-width≤logx0）外：
- x≥p x0，difference negligible；
- x0≤x<p，first T≈\(H^a_{Npr}(0)\)，second=0。

所以 r 的两个主 log intervals \((t-\log p,t]\) 与 \((s-\log p,s]\) 的**交**给 exact length \((\log p-|t-s|)_+\)，误差由 fixed endpoints transition widths O(logx0)，uniform p（所有 endpoints 的 r scale≥\(N^{\min(\theta,\psi)-b}\) 或更大且≫x0；交为空时仍正上界 transitions）。由 (3) harmonic差在该交的 main \(H^h_{Np}(0)\)×length，constant cancellation；乘 \(a(p)(H^a_{Np})²A_0\) 得 \(S h(p)\)×length。每 p 的 Euler analytical error \(\ll a(p)\ell^{O(1)}\)。加总 bounded ξ_p，\(\sum_{p∈[N^a,N^b]}a(p)\ll1\)，所以 o(NSL)。**actual BV error已 aggregate**，不声称每单个 p 下 main >N L^-A；故 full (2)。

加 rough+few-mark avoidance v>1，c=p v，p polynomial≫v=N^o，disjoint。U_{Q,pv}(x)=\(\sum_{d1|v}\mu(d1)[T_Q^a(x/d1)-T_Q^a(x/(p d1))]\)。
除两 transition windows \(1≤x≤v x0\), \(p≤x≤p v x0\) 外：v x0≤x<p，first common constant cancel，second0；x≥p v x0，两个共同 constant (each negligible difference)。这两窗转为 log r windows around t 与 t−logp，各宽 \(\log v+\log x0\)，对 t-side U 已足使 product 只在这些窗需 crude bound（s-side O(τ(v)ℓ) globally）。outside tiny × globally bounded，任意 log余量。于是 \(v>1\) 的 weighted error同 §4.2 额外 a(p) factor，sum p O(1)；v total L^{5ϑ+o}=o(L)。empty v coefficient1，证 rough+unmarked (2)。poly marker p|N excluded，原 y/mark overlap deduplicate，p polynomial与 v 无重叠。

## 5. 真实正性与 parity 能量约束

fixed θ<1/4 的 unsigned first moment 在上述 full 或 rough+unmarked 支撑同样**无条件**：
\(\sum\Lambda\mu² F_t=|I|S+O_A(NL^{-A})\)。
理由 ordinary maximal BV on [d,v,j²]（d≤N^θ、v=N^o），squarefree Euler 和 \(U_{Nv,v}(e^t)\) 同 B34；非空 v 时 t≫logv+logx0，constant恰消，aggregate \(\sum a(v)\tau(v)\) polylog；empty coefficient1。不需要 B20 在固定 short cut。 
结合 (1) Cauchy，在宏观 I，
\[
 \sum_{\substack{n\in\mathcal A(I)\\F_t(P)>0}}
       \Lambda(n)\mu²(P)\ge (1-o(1))\,\frac{|I|S}{t}.
\]
正 part ≥全 first moment。proper prime powers n 的代价 N^{1/2+o(1)}L^C（τ(P)=N^o），因此至少 \(\gg NS/L²\) 个真正 prime n、squarefree P，在真实 rough+few-mark 支撑亦成立。不是 prime P existence。

对 fixed partition \(0=\theta_0<\theta_1<\cdots<\theta_k<1/4\)，(1) 给 increments \(F_{\theta_j L}-F_{\theta_{j-1}L}\) 在真实 Hilbert space \(\langle f,g\rangle=\sum_{\mathcal A}\Lambda\mu² f\bar g\) **asymptotically orthogonal**，squared norms \((1+o(1))|I|S L(\theta_j-\theta_{j-1})\)（F0=0）。故对 actual parity \(P_j=\sum_{\mathcal A}\Lambda\mu(P)F_{\theta_j L}(P)\)，Bessel Gram 给
\[
 \sum_j\frac{|P_j-P_{j-1}|²}{|I|S L(\theta_j-\theta_{j-1})}
 \le (1+o(1))\sum_{\mathcal A}\Lambda\mu²(P).
\]
这是实际 parity variation 的 energy constraint，而非 unsigned model tautology；但若右侧至多 N L^{-δ}（few marks），仍仅得 P_j≪N S^{1/2} L^{(1-δ)/2}，**并非** o(NS)，且 θ≤1/4，不能冒作 center parity estimate。fixed gaps; 本公式不声称 shrinking Δθ 的 relative error。

## 6. B41 polynomial marker model 的精确可分离测试

单中心，B41 正权 \(A_*(n)=\Lambda(n)1_{n\ {\rm prime}}\sum_{p\in[N^a,N^b],p|P}1/H_{\rm mark}\)，\(H_{\rm mark}=\sum 1/(p-1)\to\log(b/a)\)。取 fixed \(0<a<b<\theta,\ 2\theta+b<1/2\)。
- Actual conditional first moment 对 p|P 的 nonempty c=p：\(A_0 a(p)[T^a_{Np}(\alpha)-T^a_{Np}(\alpha/p)]\) 的 constants cancel，α/p polynomial；BV aggregate θ+b<.5。Hence model 的 full/unit（或 rough+unmarked）unsigned short first moment任意log小，而真 Λ 为 |I|S。这是 explicit separation，不需未知 parity。
- 由 (2) t=s，model second moment main
\[
 |I|S \frac{\sum_{p\in\mathcal P}h(p)\log p}{H_{\rm mark}}
   \sim |I|S L\,\frac{b-a}{\log(b/a)}
   < |I|S\,\theta L ,
\]
真实 full 或 rough+unmarked 的是 θL；logarithmic mean strictly between a,b。此 gap 是真正 quadratic 区分，非仅 mean。B41 later exact moment correction 的 sup=o(1) power-saving；模型 second moment positive故 relative o(1)，first moment 的 correction 用 Cauchy 及 base mass O(N) 给 o(NS)，都不补上述 gap。

更一般非负 bounded polynomial marker mixtures \(\sum_p w_p1_{p|P}\)，若 normalized \(\sum_p w_p h(p)\to1\)，同 θ>b 下 conditional variance upper coefficient ≤b<θ；covariance (2) 在 |θ−ψ|≥b 时甚至主项0、full covariance 仍 min(θ,ψ)。这严格分离**此类** positive reweightings（需安全 BV range，不能外推到任意 nonlinear marker model、marked p>√N 或 B39 parity model）。

## 7. finite checks

[verify-B42.mjs](verify-B42.mjs)、[verification.json](verification.json)：实际 V8 exact rational algebra 检验1728个 conditional v/p Selberg bilinear form identity（包括 c≠1，t≠s，synthetic integer logs），5个 exact local h=a/(1−a)。全部通过；无Lean，有限检查不证明 BV/GRH/asymptotic。本稿 (1),(2) 本身只用 unconditional ordinary BV 与 classical ζ zero-free Mertens，并以 ϑ<1/5 为可选 rough extension 的明确范围。真正 center D1 signed bound 仍未得。
