# 19. 完整临界 Farey 窗负尾无界：独立审稿通过
2026-12-29。核验 goldbach_overnight/full-critical-negative-leakage.md，建立于已独立审查的固定 AP 泄漏公式（审稿16，含完整 W₀ 延拓）及标准 Ramanujan 奇异级数。无 RH/GRH。它是**实际完整谱**的反定理，不是人工零点，不是单一角带，不是 Goldbach 的反例。未确立发表优先权。

## 1. 结论和条件

令 W₀ 非负、实偶、固定 C_c^∞，supp W₀⊂(−2π,2π)，且 Σ_k W₀(α+2πk)=1。b 实偶 smooth plateau，0≤b≤1，支[−1,1]，内[−1/2,1/2]恒1，质量 m_b=∫b≤11/10（可使过渡仅在 [.5,.55] 及反射上；亦可用任意固定 Gevrey-s, s>1 的缩放 bump，故是合法非空条件）。原形完整 W_N=W₀(1−P_{Q_N,η_N})，Q_N=⌊N^1/4⌋、η_N=N^-1/2。Z_m^true(N) 取实际 β 的同号双零点 Gamma 和。

**成立：** 对每个固定 C>0，所有充分大的 dyadic 区间 [X,2X] 至少有一个偶 N 满足
\[
 Z_m^{\rm true}(N)<-C N\mathfrak S(N),
\qquad
\liminf_{\substack{N\to\infty\\2\mid N}}\frac{Z_m^{\rm true}(N)}
{N\mathfrak S(N)}=-\infty .
\]
前一结论比“无限多个”略明确，依 C 的起点及进程模数允许极大但固定。严格只适以上改到 raw critical 的完整窗口及所给 b 类，不自动适任意 b，也不说明 original Q=N^1/6, η=N^{-1/2+σ} (0<σ<1/12) 或相应 5/6 边界比较失败。与审稿18的 Gevrey 对数退让正面均方定理不矛盾。

## 2. Fresnel 负 Fourier 模确为 real even index

K(θ)=∫\check b(u)e^{iθu²/2}du 全部 real θ 上 C∞：任意有限 θ 导数乘 u^{2j}，\check b Schwartz，绝对积分。K(0)=b(0)=1；b 实偶 ⇒ \check b 实偶 ⇒ K(−θ)=overline K(θ)。对非零 θ，已审 Fresnel 阻尼给 |K(θ)|≤m_b/√(2π|θ|)。

周期 profile L(α)=Σ_k W₀(α+2πk)(1−K(α+2πk))。局部有限个项、周期光滑；L(−α)=bar L(α)，所以 Fourier 系数 \ell_j=(2π)^−1∫L(α)e^{−ijα}dα 实值（**不必**有 \ell_{−j}=\ell_j）。C∞ 给绝对可和及 e^{ijα} 展开逐点成立。W₀ 支严格在(−2π,2π) 排除 α=0 的 ±2π 等别名，cardinal 则 W₀(0)=1，因此 L(0)=0。

L_e=(L(α)+L(α+π))/2 筛出 j 偶；周期和共轭性质确给 L_e(0)=L(π)/2 实、L_e(π/2)=Re L(π/2)。在 π 上各别名绝对值≥π，在 π/2 上各别名绝对值≥π/2；W₀ 的非负权和为1，故
\[
L_e(0)\le(1+m_b/(\sqrt2\pi))/2,\quad L_e(\pi/2)\ge1-m_b/\pi .
\]
后者严格大：需 m_b(2+1/√2)<π，m_b≤1.1 给左侧<2.98<π。经 Fourier，
\[
0<L_e(\pi/2)-L_e(0)=-2\sum_{j\equiv2\pmod4}\ell_j.
\]
因绝对收敛和所有 \ell_j 实，某个固定非零偶 j₀≡2 mod4 的 \ell_{j₀}<0。符号并未把实部的偶对称性偷当 L 自身为偶函数。

## 3. 固定进程 AP 公式的相位与 Euler 放大

审稿16第七节已证完整窗允许 B₀=W₀：T1 的零 carrier 单独代价 O(η^-1logN)，连续总质量 center0 与 base 相消；非零 carrier 按 Σ|θ|^-1≪Q²logQ；共振 θ=0 的 K(0)=1 取消。故真实固定 AP 公式对任意固定 modulus D,r 成立。这是 full actual β、非零孔/异号处理、真实 q^4 cutoff 的分析 theorem。

令 D 偶方自由，S_D(t)=Σ_{q|D} μ²(q)c_q(t)/φ²(q)。取 h∈C_c^∞((1,2))、h≥0非零，I_h=∫th(t)dt>0。在 AP Fresnel 公式中每个真实 θ=2πk/D 的项为 W₀(θ)(1−K(θ))e^{+iθr} μ²(q)/φ²(q)，加周期别名即 L(2πk/D)。这里 chirp 依真实 θ，不可先将 K 降到一个周期；只有在 L 定义后方可合代表。按既约分母分组，利用 L=e^{+ijα} 展开（绝对可和）：
\[
 A_D(r):=\sum_{q|D}\frac{\mu(q)^2}{\phi(q)^2}
 \sum_{a\bmod q,\ (a,q)=1} L(2\pi a/q)e^{2\pi iar/q}
 =\sum_j\ell_j S_D(r+j).
\]
q=1 的代表0，L(0)=0；等式仍包含它（Σ_j \ell_j=0）。相位指数的同号决定 r 选择 −j₀，而非 +j₀。由原 AP theorem，
\[
 X^{-2}\sum_{N\equiv r(D)} h(N/X)Z_m^{true}(N)\to I_h A_D(r)/D .
\]

方自由 D 允许 S_D(t)=∏_{p|D}(1+c_p(t)/(p−1)²)。p|t 因子 p/(p−1)，否则 p(p−2)/(p−1)²（p=2 后者为0），因此 0≤S_D(t)≤S_D(0)。取 D_Y=2∏_{3≤p≤Y}p，r_Y≡−j₀ mod D_Y。对固定 j≠j₀，t=j−j₀ 若奇数，S_D(t)=0；若非零偶数，只有有限 p|t，余下每个比值 S_D(t)/S_D(0) 的因子恰 (p−2)/(p−1)=1−1/(p−1)，乘积趋0，因 Σ_p1/p=∞；j=j₀ 比值1。所有比值在[0,1]，绝对 Fourier 系数提供 summable dominating function，DCT 得 A_D(r_Y)/S_D(0)→\ell_{j₀}<0。S_D(0)=∏_{p≤Y}(1−1/p)^−1→∞。由于 r_Y 偶且 S_D(r_Y)=S_D(j₀)>0，其上界为∏_{p|j₀}p/(p−1)<∞，故 A_D(r_Y)/S_D(r_Y)→−∞。这里 D_Y→∞ **仅用于选择一个固定进程**；绝不把仅固定 D 的 AP theorem 套到 D growing with X。

## 4. 奇异级数在同一进程的真实平均

原系列 \mathfrak S(N)=Σ_q μ²(q)c_q(N)/φ²(q) 逐个固定 N 绝对收敛，例如 |c_q(N)|≤(q,N)≤N（仅方自由 q 需考虑）、Σ μ²(q)/φ²(q)<∞。对固定偶方自由 D、偶 r，需 justification 交换 N-average 与无限 q：
\[
 X^{-1}\sum_{N\le2X}(q,N)=X^{-1}\sum_{e|q}\phi(e)\lfloor2X/e\rfloor
 \le2\sum_{e|q}\phi(e)/e\le2\tau(q).
\]
乘 bounded weight h(N/X)N/X，且 AP restriction 只能降低绝对值和。故 dominating series Σ μ² τ(q)/φ²(q)=∏_p(1+2/(p−1)²)<∞。固定 q squarefree，沿 N≡r(D)，平均 c_q(N) 由 CRT：q|D 时恒为 c_q(r)；有 p|q 且 p∤D 时其 p 位分布均匀且 c_p 平均0，其余 CRT 位不改变这个零。平滑 h(N/X)N/X 在固定 lcm(q,D) 子格的 Riemann sum 确给 I_h/D 因子，DCT 所以
\[
 X^{-2}\sum_{N\equiv r(D)}h(N/X)N\mathfrak S(N)\to I_h S_D(r)/D .
\]
这不是 Hardy–Littlewood 的 pointwise 假设；只是 singular series 的已知 Euler expansion 的加权平均。无需对 growing D 做 PNT-AP。

## 5. 严格负尾与一个直接计数补充

给定 C>0，先选择固定 sufficiently large Y 使 A_D(r)<−C S_D(r)，D=D_Y,r=r_Y even。再 X→∞；两平均合并的极限 I_h(A_D+C S_D)/D<0。h≥0，因此任何足够大 [X,2X] 含 N≡r(D) with Z_m^true(N)+C N𝔖(N)<0；这些 N 为偶数，逐次 X 倍增即可选无限多个。这证明 liminf=−∞，不在单个实际 N 上提出未经证明的 correlate positivity。

**可选更强计数（独立直接推论）：** 前轮 R2 k=0 与 true-beta density moment 71/65 已允许完整 W₀(1−P)：W_N 在中心孔严格零，S≈T 的 dyadic 支满足 c√N≲T≲CN，curved mask scale h=Nη/T≥c T^−1/2；Stirling e^{πγ/2}Γ(ρ) 权乘 (N/T)^{β−1/2}≤CN^{max(β−1/2,0)}，R2 的 √T 消 T^-1/2，T dyadic log 损吸到 ε，得 |Z_m^true(N)|≪_ε N^(71/65+ε)。选上述固定 D,r 后，负加权总量至少 κ X²；在 B_N=Z_m^true+C N𝔖<0 的点处 −B_N≤|Z_m^true|。故这些点的数目至少 ≫_{C,ε,W₀,b,h}X^(59/65−ε)（可取小 ε），都在那个固定 AP 中。RH-only 对真实 ζ 给 k=0 的每 T 块 O(Tlog² T)，dyadic 聚合 O(Nlog²N)，则该 count≥c_C X/log²X，但这一加强显式依 RH。它同样不计 Goldbach exceptions，只计原形临界谱的真实大负泄漏。无条件的 liminf 主定理本身**不**需要 k=0 点态界。

## 6. 审稿结论

所有关键步骤（alias、Hermitian Fourier mode、负偶系数、AP 相位、primorial 放大、fixed D 与 growing Y 分离、奇异级数 DCT）均严格成立，未发现遗漏。尤其这已经超出单个子窗的反例，表明原形**完整**临界小弧对象不能有带有限固定奇异级数倍数的一般下界。如果误换成 Goldbach 猜想的 R(N) 非负性或旧原稿窄参数的 spectral tail，将是对象混淆；完整 raw endpoint 的物理弧还含 Fresnel 污染，不能沿用旧的 R=N𝔖+Z+o(N) 的归约。推荐作为正反技术论文候选重点，仍需外部查新与同行审查。 


## 7. 最终追加：增长对数模数与每个大 dyadic 区间的 \log\log\log X 负幅

逐项复核 root 稿 §§4–6 的 uniform extension。**成立。** 对每个固定 A₀>0，若 2≤d≤log^{A₀}X（这里取偶方自由 d），固定平滑 h，则 spectral 和 arithmetic AP 公式分别一致为
\[
X^{-2}\sum_{N\equiv r(d)}h(N/X)Z_m^{true}(N)
=I_h A_d(r)/d+o(1/d),\quad
X^{-2}\sum_{N\equiv r(d)}h(N/X)N\mathfrak S(N)
=I_h S_d(r)/d+o(1/d).
\]
统一于全部此范围 d、r；常数允许依 A₀、h、W₀、b。不宣称任何 polynomial moduli uniformity。以下是独立重点核验。

1. **精确格点差分普适常数。** 已证 carrier-free A_{m,θ}(t) 的 ∂_t^j 界 ≤C_{j,L} X^{-(j+1)/2}(1+|t|/√X)^-L，与 d 无关。写 Δ_d^j A(t)=∫_{[0,d]^j}A^{(j)}(t+v₁+...+v_j)d\boldsymbol v，对任意 shifted d-lattice 的 envelope 和≪1+√X/d（一致于积分位移）。所以其格点 ℓ¹≤C_j[d^{j−1}X^(-j/2)+d^j X^(-(j+1)/2)]。非共振 θ=2πa/q 的 dθ mod2π 不为0，分母≥c/q（**绝对** c，无需固定 d）。全格 Abel j 次于是≤C_j(dq/√X)^j；乘 O(X^1/2) 孔，总 O(X^(1/2−j/4)log^{jA₀}X)，如 j=4 渐近有固定 power saving。远尾将所有 |t|>X^(1/2+ε₀) 的 d-step 减少到全整数上界仍可任意负幂，乘孔数无损。一次跳变 q^4 的边界项≤CX^-1/2，加 Δ_d ℓ¹ 同界（d≪√X）。g=(d,q)；a↦da mod q 的 q/g 可取剩余类各 g 重数，把 reduced a 扩到全 a（排除 exact resonance） gives sum of 1/|1-e^{-idθ}|≤C g(q/g)log(2q/g)≤Cqlog(2q)，且有限实轴别名安全。因此 jumping family 的总体 O(X^-1/4logX) 均匀 d。这一步不是把只在固定 d 声明的常数误用到增长 d。

2. **所有 resonance 的近似有定量余项。** q|d≤log^{A₀}X≪Q_-，故这些孔全存在。θ=2πk/d 在 W₀ 的固定支附近 O(d) 个实代表；θ 始终绝对有界。设 t=z√m，m~X，N=m−t。|z|≤X^{ε₀} 时 u=t−t²/(2m)+O(t³/m²)，η_N√m=1+O(|z|/√X)，η_Nu=z+O(poly(|z|)/√X)，θ(t−u)=θz²/2+O(|z|³/√X)，A_{θ,η_N}−W₀(θ)b 的任意固定 Schwartz 半范数 O(X^-1/2)。再乘 hχ 等 smooth profiles，\sqrt m times carrier-free amplitude 在此区域以 O(X^-1/2 poly(|z|)) 逼近 h(m/X)W₀(θ)\check b(z)e^{iθz²/2}。取固定 ε₀ 足够小、然后两尾由 uniform Schwartz 可任意负幂，则全 L¹ 差 O(X^-c)；这些近似一律对 m、θ 一致。d/√m 间距的 Riemann sum（任意起点）误差 ≤该间距 times derivative L¹，恢复系数1/d 后为 O(X^-1/2)。故 O(d) 共振孔的 summed error≤O(d X^-c)，仍 power-small；真实别名各自用 K(θ)。固定 base 的 \check W₀(u_N) 与 \check W₀(t), h(N/X) 与 h(m/X) 在单位尺度的格点和误差 O(X^-1)，由 fixed Schwartz seminorm 及在 |t|≤cX 的差值均 ≤X^-1 poly(|t|)·快速衰减，外尾超任意负幂。使用 fixed base 的 d-lattice Poisson 本是精确，完全均匀 d。于是整个内和误差 O(X^-c′)=o(1/d)，乘 Σ_{m≤3X}R(m)≪X² 得所需 normalized 精度。T1 真 β 等误差即使按所有 N 而非 AP 个数求和仍 O(X^{1+77/130+ε})=o(X²/d)。

3. **Siegel–Walfisz 与卷积。** 对 q|d（实际 reduced θ denominator）而 y=tX, 0≤t≤3，若 y≥X/log^L X，则 log y~log X，q≤(log y)^{A₀+1}，经典 SW 任意固定 log 节省加 residue decomposition（最多 φ(q)≤d 个）；对非互素的 Λ 项另付 O(ω(q)log X)，即贡献来自 p|q 的 prime powers。若 y <X/log^L X，Chebyshev Σ_{n≤y}Λ(n)≪y，主项也≤y，取 L>A。因而 normalized signed/complex measure 的累积函数在 [0,3] 与 μ(q)/φ(q) 倍 Lebesgue 差 O_A(log^-A X)，uniform q,θ。其总变差 O(1)。比较 μθ⊗μθ 与 λθ⊗λθ，可写成 (μθ−λθ)⊗μθ+λθ⊗(μθ−λθ)，对 h(u+v) 就差的一变量 Stieltjes 分部（固定有界 derivative 与端点）再配另一变量的 TV，误差 O_A(log^-A X)。乘积而非共轭给 (μ/φ)²。O(d) real aliases 乘共同1/d 与有界 W₀(1−K) 后仍 O_A(log^-A X)，选 A>A₀+2 即 o(1/d)。没有对 q 属 power X 模数调用 SW。

4. **真实 singular series 均值。** 沿 AP 的 q-tail 仍由第4节不带 d 节省的绝对上界 Σ_{q>Q₀} μ²(q) τ(q)/φ²(q) 控；取 Q₀=log^K X, 由 φ(q)≫_εq^{1−ε}, τ(q)≪_εq^ε（调整 ε）得 tail≪_ε Q₀^{-1+ε}，取 K(1−ε)>A₀ 且 K>A₀，即 o(1/d)，并保证所有 q|d 已包括。对 q≤Q₀,q∤d 的 reduced additive a，d-step 不共振，分母≥c/q。Nh(N/X) 的 supremum 与该格的 total variation O_h(X)，故单次 Abel O_h(Xq)，完全一致于 d。乘 μ²/φ² 及 Σ_a φ(q)，再 Σ_{q≤Q₀} normalized error O(X^-1Σ q/φ(q))=o(1/d)。对 q|d，平滑 progression sum=I_h X²/d+O_h(X)，误差均匀（格点 Riemann error h D? 实际 d/X 间距先付 O(d/X)，乘 X²/d 即 O(X)）；乘 finite sum |c_q(r)|/φ²≤Σ_{q≤Q₀}φ(q)^−1≤polylog。这给完全 uniform arithmetic formula。PNT-AP 没参与这个 arithmetic 证明。

5. **增大 D 的真实 quantitative 结果。** Y=loglog X, d=D_Y, log d=\vartheta(Y)≪Y，故 d≤log^{A₀}X 对固定 A₀（可用任何充分大的常数）。r≡−j₀(d) 偶。原 Fourier/primorial DCT 已是 d→∞ 的真实数列，无 uniform X 问题；Mertens product 得 S_d(0)≍log Y=logloglog X, A_d(r)≤−c₂ logloglog X, 0<S_d(r)≤c₃。于是选固定 c_*<c₂/(2c₃) 后，weighted total
\[
 X^{-2}\sum_{N\equiv r(d)}h(N/X)
    (Z_m^{true}(N)+c_* \log\log\log X\ N\mathfrak S(N))
\le -c_4\log\log\log X/d
\]
对大 X 成立：两个 uniform o(1/d) 余项乘 C_X∼logloglog X 后为 o(logloglog X/d)，不会吞掉主项。h≥0 证得每个充分大的 [X,2X] 存在真偶整数 N 的完整谱
\[
\boxed{Z_m^{true}(N)/(N\mathfrak S(N))
< -c_* \log\log\log X.}
\]
另外结合第5节已审 k=0 pointwise O_ε(X^{71/65+ε})，负括号处绝对值≤|Z_m^{true}|，故这样的 N 在同一（现为 log-growing）AP 至少 ≫_{ε} X^{59/65−ε} 个（细式是 X^{59/65−ε′} logloglog X/d，polylog 被 ε−ε′ 吸收）。这仍只是原形临界谱 negative leakage 点的下界，绝非 Goldbach 例外点。

**最终结论升级：** fixed progressions 已经足够 liminf=−∞；新增 uniform 版本无条件给每个大 dyadic 的 \log\log\log X 负幅，全部 SW 模数仅 polylog。没有更快速度或 polynomial d 的声明，亦未核验发表优先权。 

