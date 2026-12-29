# 17. Li–Liu Hardy 中心压缩：独立原文审查与 SB 改进
2026-12-29。审查对象：goldbach_phase/round6/li-liu-hardy-compression.md。复核了公开原文 [Li–Liu, A conditional proof of the Goldbach conjecture, Hexagon:2612.01076v1](https://hexagonmath.org/pdf/2612.01076v1) 的 Lemmas 7.1–7.2、Propositions 7.3–7.4、Theorem 7.1 的关键等式与证明，以及 [Ford, Sieve Methods (2023) Thm 2.5](https://ford126.web.illinois.edu/sieve2023.pdf#page=19)。这是一份数学内部审稿，不是外部同行评审，不是 Lean 全证明，不声称独立发表优先权。
 
**判定：** 中心压缩的积分核与单侧阈值成立；短区间总变差和 PSD—矩形论证成立，而且原 SB 指数 1/4 可从同一证法严格加强为 1/3。仍然未证明实际有害正谱满足阈值，不能据此证明强哥德巴赫。GRH(N) 是与 Li–Liu 原 Hardy 算子一致的逻辑输入。

## 1. 原文的符号和非对称 real weight

原 (7.5) 对角 integral 为 D(N)，(7.6) Beta 模型积分为 −c_ϕ𝔖。残差 E_N=P_N−D_N−K_N，所以算术 r(N)=c_ϕ𝔖−𝒢_ϕ，Theorem 7.1 表为 <T_N v_N,v_N>。**坏的是 T_N 正谱**；与原加法 Fourier 小弧负尾不必同一算子；Hyp S 用 T_N² 丢失符号。Li–Liu 已在原文指出单一 Rayleigh 的单边上界足够，所以本文的新候选是具体压缩核，不是发现这个逻辑事实。

为推广到任意 real compact ϕ 于 (0,b), b<1，须保留真实 J(1)=∫ϕ(u)ϕ(1−u)du，不能仍写 ∫ϕ²。逐项核原证：
- 奇特征平均的两个 congruence 条件为 n≡m mod N 与 n≡−m mod N，因实权支持 n,m<bN<N，仅允许前者 n=m、后者 n+m=N。平方不需权非负。原 Lemma 7.1 的 Mellin 衰减、移线、交换按每个固定光滑权做；这里不要求对新权族无端的一致 Mellin 常数。
- 原 (7.7) 两条 Euler 积分只要求 ϕ 的正轴紧支与适当 contour 实部。C(y)=∫ϕ(u)ϕ(u+y)du,J(y)=∫ϕ(u)ϕ(y−u)du 两式的 Mellin 关系 (7.8) 无需反射对称。C(k)=0 (k≥1), J(k)=0 (k≥2)，这是 b<1 的支持性质。
- (7.10) 的 ∫C=(∫ϕ)^2/2、∫J=(∫ϕ)^2 即使实权有符号也由区域对称和普通 Fubini 成立，故 \widetilde H(1)=0（H=2C−J）。\widetilde H(w) 在 Re w>0 全纯，紧子带纵向快降；原 (7.9),(7.12) 的绝对 majorant、w=s+z 变换与移到3/2皆有效。先移线再展开 S_N(w) Dirichlet series，不能对 2σ<1 的裸和直接交换。
- 原唯一依赖 ϕ(1−u)=ϕ(u) 的结论是 J(1)=c_ϕ；去掉该对称则模型积分精确为 −𝔖J(1)。于是推广 residual 的确是 ∫ϕ(u)ϕ(1−u)dμ_N(u)，其中 μ_N 为 𝔖du − N^-1 weighted coprime ordered prime-power-pair counting measure。未把 conjectural PC 当已知。原 PDF pp.47–49（PDF indices 46–48）可直接核对上述编号。

## 2. Hardy 等距、截端与核的归一

原 Lemma 5.2/Proposition7.4 的 Fourier–Laplace 表示取 Uψ=(2π)^−1/2∫ψ(τ)e^(sτ)dτ，空间范数 ∫|ψ|² w_N dτ，w_N=e^(2α_Nτ)+e^(2βτ)。取 α_N=1/logN, β=1/8，τ=−log(Nu), dτ=−du/u。压缩区间 J_N 对应 a=1/3≤u≤b=2/3。ψ_h=√(u/w_N) h(u) 是从 L²(du) 到该 density 子空间的真等距满射（反变量的方向不带负范数）。
 
原 Proposition7.4 proof 给定 V=Φ−uΦ′，线性 functional 在 Uψ 上为 (2π)^−1/2∫ψ V(e^−τ/N)dτ；Riesz density 为 V/(√(2π)w_N) 对实 V。将它与 ψ_h 对齐得 V=√(2πuw_N)h，Volterra 反演 Φ(u)=u∫_u^b V(t)/t² dt。这样 Φ−uΦ′=V 且 ϕ_h=Φ/√u。h 光滑紧支于 [a,b] 内时，Φ 在 0 附近为 constant times u，故 ϕ_h=O_h(√u)，并不满足原固定 symmetric support，截端步骤必要。
 
固定 N 取 Φ_ε=χ_ε Φ。V_ε−V=−uχ'_ε Φ 于 [ε,2ε]，大小 O_h(ε)；其余无差，因 V 支于 [a,b] 且 ε<a/2。Riesz 密度范数差平方恰 (2π)^−1∫|V_ε−V|² w_N(−log(Nu))^-1 du/u。由 w_N^-1≤(Nu)^(2α_N) 得趋零。每个 ε 的 compact weight 先已应用第1节，然后才 ε→0；右侧只需 u 与1−u 都≤b，即 [a,b]，那里 ϕ_ε=ϕ_h 恒等。左侧因 T_N 有界取极限合法。这里无需控制未延拓 ϕ_h 自身的裸 Beta 双积分。
 
ϕ_h(u)ϕ_h(1−u)=√(u(1−u))∫_{u≤t≤b} √(2π w_N(t))t^-3/2 h(t)dt × ∫_{1−u≤r≤b} √(2π w_N(r))r^-3/2 h(r)dr。为简写此处 w_N(t)=w_N(−log(Nt))。将有限符号 measure 积分交换，ν_N=√(u(1−u))μ_N 的 kernel 正为
\[
K(t,r)=2\pi\frac{\sqrt{w_N(t)w_N(r)}}{(tr)^{3/2}}\,
{\bf1}_{t+r\ge1}\nu_N([1-r,t]).
\]
因此 2π 与 N^-1 因子、区间方向均正确。反射 ν_N(A)=ν_N(1−A) 源于有序 pair 对称以及同一互素条件，确保 kernel Hermitian。闭开端点变化仅在有限条横、竖坐标线上，无 L² kernel 影响。w_N(t) 在固定中心区间上下界一致；有限符号测度使 kernel 属 L²。由光滑实 h 的二次型和实极化等于压缩，趋密延拓；原 E_N 的实共轭对称保证 T_N 与实结构相容（或直接复极化），不能从任意非 real-preserving operator 的实对角数据推出虚交叉项，但这里该条件满足。可无条件独立定义这个 finite-measure kernel；它等同 Li–Liu T_N 压缩须注明 GRH(N)。

## 3. POS 阈值及 counterfactual prime-power 误差

若无中心 coprime 真素数对，实际 μ_N 的离散部分只有严格幂配对；≤N 的严格幂数量 O(√N)，有序配对至多两倍，每项 ≤log²N，因此 total variation O(N^-1/2 log²N)。固定比例中心核 prefactor 有界，同阶 operator norm error。若 p,q 是真素数而 (pq,N)>1，则 p|N=p+q ⇒p=q=N/2，这本身已提供真正 Goldbach 表示；不能把 coprime count 的零与所有中央 count 的零不加说明等同。阈值证明保留 coprime。

取 h 在 [7/12,2/3] 的 L² 归一指示，区间长1/12，t+r−1≥1/6；√(u(1−u))≥√2/3，(tr)^(3/2)≤8/27，w_N(t)≥e^-2。Rayleigh 下界 c_0𝔖，其中 (1/12)(27/8)(√2/3)(1/6)=√2/64，故 c_0=2πe^-2√2/64。符号与二次型正确。于是 λ_+(C_N)≥c_0𝔖−O(N^-1/2 log²N)，无对的必要条件；任何独立的 λ_+≤(c_0−δ)𝔖 对充分大偶 N 便排除无对。λ_+是 max(0,sup spectrum)。单侧压缩 determinant 以 (C_N^+)² 形成 trace-class，在正阈值 M 与 δ_N²/(4M²) 的二次根之间与 Li–Liu Theorem6.1 的零区代数等价，且不要求 h(N)→∞；M≈𝔖 时小根渐近 ∼log³N/(N𝔖)。这只削弱充分假设，不证明实际 λ_+ 小于 M 或原 S 失败。

## 4. Short interval 筛、PSD 与改进 SB

Ford Thm 2.5 明确常数只依线性型的个数 k，其 gcd 条件、行列式与可允许性在 n+h₀, N−(n+h₀) 上成立（系数 ±1，行列式绝对值 N；N 偶 p=2 仅禁一根，p≥3 禁至多2）。平移到长度 L 的正整数区间，局部因子 p|N 为1根、p∤N为2根，恰同 𝔖(N)。注意用第一条含 singular series 的估计，不换成可能损失额外 N/φ(N) 的粗式。L≥√N 时 √N 以上的绝对尺度与两素数均在中心 O(N) 保证 log²N/log²L≪1；较短区间扩大到 √N 而可留在正中央邻域内，整数端点的 O(1) 也吸收；strict prime-power 全域异常另 O(√Nlog²N)。故归一 ω_N=ν_N/𝔖 的任意区间 TV≤C(|I|+δ)，δ=N^-1/2log²N；同时 ||ω_N||_TV≪1，𝔖≳1。这一步完全不使用 Goldbach 下界。

记 H=C_N/𝔖，x=||H||，ε=λ_+(H)≤x。按半区分解 H=[[0,B],[B*,D]]。低低块为0（仅端点 (1/2,1/2) 无关几乎处处），εI−H≥0。对低上单位 f,g，
 |<Bg,f>|² ≤ ε(ε−<Dg,g>) ≤ ε(ε+||D||) ≤2εx.
 PSD Cauchy–Schwarz 没有绝对值的符号错误。原稿直接用 x≪1 得 ||B||≪√ε；下面保留 x 能更强。
 
任意 u<v≤1/2 的低区累积差 h=|F(v)−F(u)|，若 h≫δ，则 v−u≫h，取 U,V 端侧或双侧小区间各长 c h，保持顺序并留半区；从 TV modulus 与端点原子 ≤Cδ，所有 [u′,v′] 质量皆与原差同号，大小≳h。prefactor 均正且下界统一。用 V 与1−U 的归一化指示作交叉测试，||B||≥c′ h√(|U||V|)≥c″h²。不是将 pointwise kernel 误认为 operator norm。h≲δ 时无需矩形。故低半区任意区间累积差 ≪√||B||+δ，闭端点加 O(δ)。反射后高半区同界，跨中心区间分两半（中心原子重复至多 Oδ）。于是全积分核 sup≪√||B||+δ，x同界。

原 SB 的 ε^(1/4) 因而通过。但结合保留 x 的 PSD 可**严格加强**：
\[
x\le C\{(2\epsilon x)^{1/4}+\delta\}.
\]
若 x≤2Cδ 已够。否则移 δ 得 x⁴≪εx；除 x>0 后 x³≪ε，所以
\[
\boxed{\ \frac{\|C_N\|}{\mathfrak S(N)}\ll
\left(\frac{\lambda_+(C_N)}{\mathfrak S(N)}\right)^{1/3}+N^{-1/2}\log^2N\ }.
\]
统一绝对常数仅依窗口区间与筛法。未宣称 exponent1/3 最优；即使改进仍不是实际谱界。relative o(𝔖) 意义的局部 one-sided 与双侧 full norm 等价，固定 c₀ 以下的 existence 门槛仍弱于 o(𝔖)。切勿把 local equivalence 说成全域 T_N 的 S 或 additive o(1) 的 PC。

## 5. 与固定权整体相对主项、rough/odd 关系

上述 sup interval 累积差控制所有固定 smooth 中央权的 normalized weighted HL relative error；反向要说明是一**族**测试而非单一 ϕ。μ 对称，所有固定 smooth 对称权的平方测试通过实极化与平滑截端分离连续对称测试，连续近似 indicators 加 TV modulus 一致得到弱及区间收敛；√(u(1−u)) 在中心区间光滑正有界，乘除不影响此逻辑。单一固定权的 PC 不足以推出该族断言，relative 也不自动升级为 additive o(1)。

rough 预测器关系：应明确 v=log p·1_{真素数且互素} 为未乘 ϕ 的序列，V_ϕ=v·ϕ。RR 池联合两端粗数和互素条件，且 ϕ=ϕ反射。W=Σ_RR v_nϕ²,C=Σ_RRϕ²,c*=W/C,Q*_ϕ=c*ϕ·1_RR。真中心 prime-pairs 对于 subpower B 都在 RR 内，于是 [V_ϕ,Q*_ϕ]=c*W、[Q*,Q*]=(c*)²C、[V−Q*,V−Q*]=R_{v,ϕ}−W²/C。对固定非零 smooth ϕ 部分求和，已审 CRT/BV 类估计给 W²/(NC)=c_ϕ𝔖+O_A(log^-A N)（u_B 的倒数与实际分母的 polylog 因子可另加精度吸收；若无需互素限制做原始计数，>B 的 p|N 删去至多 N·log N/(B log B) 个数，任意对数精度）。Strict prime-power 匹配另付 O(N^-1/2log²N)。它们不产生逐点 R_{v,ϕ} 正性，更不等价 Hardy 全谱。带权 odd-anchor 证书必须先恢复未加中心权且保留 prime 2 的完整真实 v；中心权若先删2则 anchor 丢失。其真实 Rayleigh 下界仅适用于该单一权，不得据此声称 λ_+ 上界。

**最终审稿结论。** Volterra 中心压缩、POS、SB及其上述 1/3 改进，是在 Li–Liu 既有谱等式和标准上界筛基础上成立的新推导候选。它们把需要研究的算子缩小并严格说明单侧极限何时不弱于双侧，尚缺独立解析估计 λ_+(C_N)<(c_0−δ)𝔖，或任何真权有正性证书。在没有该条件前，不将这条路线描述为 Goldbach 证明或已证 PC。


## 6. 最终更新：真实 Volterra 结构给尖锐 1/2 指数（独立复核）
上文第4节先将原稿 1/4 严格加强至 1/3，更新后的 phase 稿 §4.5–4.6 又利用上半 rank-two 给 **1/2**，已另行逐式审查，成立。以 c=1/2、p(t)=√(2π w_N(t))/t^(3/2)，p 在中心箱内一致上下正界。仍记 ω=ν_N/𝔖, δ=N^-1/2log²N, F(r)=ω((c,r]), m₀=ω({c})=O(δ), H=||F||₂，x=||H_N||，ε=λ_+(H_N)。
 
上上对角块 D(t,r)=p(t)p(r)[F(t)+F(r)+m₀]（下半积分用反射；边界原子在像集坐标的有限线无关 a.e.，但中心原子 m₀ 在整个上上块必须保留）。由 rank-one 分解 ||D||≪H+δ。反射低端 t↦a′=1−t，将 mixed block 视为 low 输入、upper 输出，核为 p(r)p(1−a′)[F(r)−F(a′)]1_{r≥a′} a.e.（方向正确；端点原子仅零测线）。其 HS≤C H，且总 kernel norm≪1，x≤C(H+δ)。更重要的是 ||B||≥c H^{3/2}（若 H≫δ），证明如下：
- TV modulus 得 |F(a′)|≤L(a′−c+δ)。取 h=κH,κ小固定，若 H≫δ 则在 [c,c+h] 有 |F|≤ε₀ H。H 一致有界，故 h≤半区间长度的一半。
- 取 g(a′)=1_[c,c+h]/p(1−a′)，norm∼√h。这精确抵消低端 p，不把 Hardy 权假设成常数。对 r≥c+h, (Bg)(r)=p(r)h(F(r)−avg_[c,c+h] F)。去掉头段的 F 的 L² norm≤ε₀ H√h，扣均值的 L² 误差≤ε₀ H√(b−c)；合计在 κ 与 δ/H 足够小时 <H/2。因此尾输出 norm≥c hH，除输入 norm 得 ||B||≥c√h H=c′H^{3/2}。
- H≲δ 时 ||D||≪δ，且 ||B||≪1；无论何者 x≪||B||^{2/3}+δ，前述 H 小可直接由 x≤||B||+||D|| 处理。PSD 的 ||B||²≤ε(ε+||D||)≤2εx。若 x≫δ，移项得 x³≪||B||²≪εx，所以 x²≪ε。
 
最终正确强化：
\[
\boxed{\frac{\|C_N\|}{\mathfrak S(N)}\ll
\left(\frac{\lambda_+(C_N)}{\mathfrak S(N)}\right)^{1/2}
+N^{-1/2}\log^2N.}
\]
这比第4节 1/3 更强，不需要额外算术输入，利用 real compression 的 Volterra 结构。relative o(𝔖) 的局部坏谱与两侧 norm 仍等价，且有量化。仍不是实际坏谱 o(𝔖)。
 
**尖锐性（仅限一般对称 bounded-density 模型）。** 取 ω_h=−1_{|u−c|≤h}du，F(r)=−min(r−c,h)，m₀=0，δ=0。记 d(r)=max(0,h−(r−c))、e=p restricted to upper half，低半反射权 e_l(a′)=p(1−a′)。上上块为 −2h e⊗e+(ed)⊗e+e⊗(ed)，mixed B=−(e_l d)⊗e（依方向可转置）+R，其中 R 只在 a′,r∈[c,c+h]，核 O(h)，故 ||R||≤||R||HS=O(h²)。因为 d 支长 h 幅 ≤h，||ed||₂,||e_l d||₂≪h^{3/2}。整个 operator 二次型对于 norm1 向量可写为 −2h|z|²+2Re(z \bar v)+O(h²)，其中 z=<e, upper input>，|v|≪h^{3/2}。完成平方最大 ≤|v|²/(2h)+O(h²)≪h²。另一边取 tail [c+h,b] 上与 p 同向的单位 test，二次型负且绝对值≳h。总 kernel O(h) 给 norm≍h；刚证 SB (δ=0) 又推出 λ_+≳h²，故 λ_+≍h²。等价于 phase 更新稿 long-upper/cross/boundary decomposition。于是指数 α>1/2 的普遍关系 ||K||≪λ_+^α 在该类不可能；人工负密度不是 Goldbach 数据，额外算术结构仍可能给更强。未把 counterexample 当成实际 T_N 的失败。

## 7. 有限 N=1,000,000 整数证书：独立代码审查与复跑
最终 certify_one_local_norm.py 已在 scratch 副本独立实跑，exit0，3386 个 coprime 中央有序坐标，strict_power_atoms=0（脚本含精确 assert）。归一 HS 上界精确分数
\[
6362757344289/400000000000000=0.0159068933607225
<93/5000<c_0.
\]
独立检查关键舍入及误差链：
1. 埃氏筛列真 p，再枚各 p^k 的 base；[ceil(N/3),floor(2N/3)] 与 gcd(n,N)=1 的整数筛条件准确，后者亦等价两端互素。在该有限 N 下 strict-power=0 已验证（不能推广）。
2. log 整数用 n=2^k y,1≤y<2，log(y)=2Σa^{2j+1}/(2j+1),a=(y−1)/(y+1)≤1/3。12 项至 a^23 后余项≤2a^25/[25(1−a²)]；scaled D=10^12 的 floor/ceil 全为有理整数，k log2 同向区间。sqrt_interval 的 isqrt(floor(D²num/den)) 与+1 确为上下界。奇异级数 S 用 finite product 的逐步下/上取整，p>P 尾 \prod(1−(p−1)^-2)≥1−\sum_{k≥P}k^-2≥(P−2)/(P−1)，再乘已知 p|N 因子。normalized atomic weight 的 D³ 乘积除 D·N·scaled S 得 D times actual mass，方向正确（原子为负，先记录 positive absolute）。
3. Continuum f=√(u(1−u)) 的 |f″|=1/[4(u(1−u))^{3/2}]<3。半格 δh=1/(6M) midpoint 误差≤δh³/8；连续 prefix 上下有理舍入和该误差。格点原子 le/lt 由整数 floor(N*num/den) / floor((N*num−1)/den) 分别 bisect，闭区间原子扣 inclusive upper − exclusive lower，不漏中点。step kernel 取 midpoint interval 绝对值最大上下界，向上圆整到 dsmall。每行 squared sums 显式 guard <2^63，总和 Python int 安全。乘固定 Aupper=36、h=1/(3M) 及上整 sqrt 得 step_HS≤2062707/250000000。
4. 对实际 t,r 与 midpoint 的 interval [1−r,t]，闭格 normalized TV η_i+η_j（反射保 TV）控制移动端差，跨 t+r=1 的局部也同理（若 midpoint interval 空且中心差≥h，则除格边外真实亦空；在对角格内两端都在邻同一区，仍可由闭格 TV 控）。端点原子计入相邻闭格是保守上界。HS ≤2 Amax √(h L Ση_i²)；q floor 的 isqrt 后+1 上界精确。prefactor A(t,r)=p(t)p(r)，导数对每变量 ≤(β+3/2)Amax/t≤(39/8)Amax，midpoint 两坐标总移动≤h，interval 质量≤Ση_i；在 L×L 箱的 HS ≤(39/8)Amax h L Ση_i。脚本公式同。有限 N=1e6 的 Amax=36 由 2π27w(1/3)，w≤exp(−2+2log3/logN)+(N/3)^−1/4 < .162+1/24 （logN>13,log3<1.1 等常数用有理 Taylor lower 与 e<2.72 核），安全。c₀ 的下界 93/5000 由 2πe^-2√2/64 与 π>3.14,e<2.72,√2>1.41 严格得。代码全部认证比较用整数/Fraction，没有把浮点显示值当证明。
 
此证书精确复跑结果只证明一个**已枚举**真实有限 N 的归一 local HS 小于阈值（较强于 λ_+ 小），因此不靠浮点特征值误认为认证。由于实际 prime-pair 数据是输入，它并非独立从零点获得该 N 的一个新表示，也不能对全部 N 或全域 T_N 推广。其价值是验证压缩门槛形式和有限 rigorous norm 计算方式。综合最终版本，正文初审1/3 已由上面1/2取代；真实 λ_+(C_N) 的 uniform 阈值仍未证明。

