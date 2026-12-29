# 第四轮：真实低素数阶的谱分解与粗素数预测权 Q（跳出 P(p)=0 家族）

## A. 摘要与最优正向结果

取偶整数 X→∞，ℓ=loglog X；在本文件取比上一份 slow cutoff **更大**的
    B=⌊exp(log X/ℓ²)⌋，  u_B=∏_{p≤B}(1−1/p)，
    Q(n)=u_B^{-1}1_{(n,∏_{p≤B}p)=1}。
可不实际构造巨大 primorial；这里仅指没有 ≤B 的素因子。Q 是 rough predictor。区间 I=2,…,X−2，R=Λ−Q，V=log n·1_{n真素数>B}。对每个固定 A>0，所有偶 X 一致地有（误差 O_A(X/log^A X)；每式可提高基础误差指数吸收有限个 log 因子）

    ‖Q‖²=X/u_B+O_A，
    <Q,Λ>=X/u_B+O_A，
    [Q,Q]_X=𝔖(X)X+O_A，
    [Q,Λ]_X=𝔖(X)X+O_A。                                            (1)

Euler 奇异系数与完整 𝔖(X) 的尾差也能支付任意固定 log 幂。令 G=𝔖(X)X。由反射奇偶能量公式（符号 e/o 与正负部不同），

    ‖R_o‖²=‖Λ_o‖²−X/(2u_B)+G/2+O_A，
    ‖R_e‖²=‖Λ_e‖²−X/(2u_B)−G/2+O_A。                              (2)

Mertens 给 u_B^{-1}∼e^γ logB∼e^γ logX/ℓ²，G≪Xℓ，所以 (2) **确实降低**反射奇与偶能量约 e^γ XlogX/(2ℓ²)，不同于上一份 P(p)=0 的多尺度截断反而必增加奇能量。它仍无法降低主要 XlogX/2 的尺度。

Q 的正向改善远不止普通能量：除了真素数及严格素数幂，所有非 rough 整数的 R 都严格为0；rough 合数有同一负权 −1/u_B。去掉稀疏异常后，尾部的两个负相关号的质量各为 G+o(G)，正正部分恰好是真素数表示数+o(G)。因此 Q 不会证明 Goldbach，但给出极简未知项所在的位置。

更进一步，在固定增长类 h(a) 的 **任何本地 smooth-part 函数** T 上，R 同时近乎普通、反射正交（见 D 部分）。Q 是近乎最优普通 predictor，也分别近乎最优反射奇/偶能量 predictor；不能再靠添加这样一个局部 predictor 来减奇能量，除以任意 log 幂的小误差。这一结论不扩展到直接使用真素数信息、非本地频率或任意大的查表权，更不声称得到真 prime–prime 的相关。

取一般 B=exp(log X/(ℓ H(ℓ)))，其中 H→∞ 且 log B/ℓ→∞，以下全部证明也成立，反射能量下降相应为 X·logB/2 的 e^γ 倍。为清晰起见下文固定 H=ℓ；若 H 为常数，则不能声称同一定 B 覆盖任意 A 的所有误差。

## B. 两个 rough 主项和精确符号预算

### B1. 小素数 Bonferroni（不需额外基本引理）

所有 p≤B 的筛位，设其局部禁类密度 g(p)≤2/p，对于 p=2≤B 也必须 g(p)<1。令 M 为约 C_A ℓ 的偶整数，其中常数 C_A 足够大。对某个确定样本，排除所有坏条件的指示是布尔积；奇偶截断给标准 Bonferroni 上下界。对概率主项，此两界的间距可由下一 elementary symmetric sum 支配：

    e_{M+1}({g_p}) ≤ (Σ_{p≤B}g_p)^{M+1}/(M+1)!
                  ≤ (e Σ g_p/(M+1))^{M+1} ≪_A (log X)^{-A}。

因 Σ g_p≪loglog B≤Cℓ，选 C_A 足够大使括号底数<1且指数满足 A。所有涉及的平方自由除数 d 是 ≤M+1 个≤B 素数的积，故
    d≤ B^{M+1}=exp(O_A(log X/ℓ))=X^{o(1)}。
CRT 直接计数有误差≤ρ(d)（模 d 的坏类个数≤2^{ω(d)}≤2^{M+1}）；全部加总 X^{o(1)}，吸收入 X/log^A。该证明对本文件所有参数精确适用，不是在大素数上假设独立随机。

### B2. rough–rough 与单 rough

单 rough 的 local density 为 g(p)=1/p；故 #rough_I = X u_B+O_A(X/log^A X)。正的 u_B^{-1}=O(log B)≪log X，因此 ‖Q‖²=(1/u_B²)#rough=X/u_B+O_A。普通 <Q,Λ> 的非零点是基素数 >B 的素数幂，权为 1/u_B；ψ(X)=X+O(X e^{-c√log X}) 由 PNT 的经典零点自由区域，去掉小基素数≤B 的全部素数幂误差 ≤B log X=X^{o(1)}，区间端点亦可忽略。因此 <Q,Λ>=X/u_B+O_A。

rough–rough 条件 n,m=X−n 都 rough，p|X 时两个禁类重合（ρ(p)=1），否则不同（ρ=2）；偶 X 确保 2 的局部不退化。B1 给
    #rough–rough =X ∏_{p≤B}(1−ρ(p)/p)+O_A(X/log^A X)。
乘 u_B^{-2}，主项= X𝔖_B(X)（截断奇异级数）。完整尾：
- p>B,p∤X：因子 1−1/(p−1)² 对数绝对和≪1/B；
- p>B,p|X：对数和≪Σ_{p|X,p>B}1/p≤ log X/(B log B)。
由于 logB=logX/ℓ²≫ℓ，两者均比任意 log^-A 小；𝔖(X)≪ℓ，故 [Q,Q]=G+O_A。

### B3. rough–真素数，用 BV

对 m 遍历真素数 >B，sift n=X−m 不含 p≤B。若 p|X，n≡0 mod p 时 m≡0 mod p 不可能（m>B），故禁类为空；若 p∤X，则 m≡X mod p 为既约 residue，其加权密度为 g(p)=1/(p−1)。偶 X 使 p=2|X，其他 g≤1/2。对 Bonferroni 集中的平方自由 d，若与 X 互素，用
    ψ(X;d,X)=X/φ(d)+E_d。
经典 BV 以 d≤B^{M+1}=X^{o(1)}，远低于√X/log^K X（任何所需固定 K），对全部 E_d 求和给 O_A(X/log^A X)。从 ψ 去掉严格素数幂（每 d 至多 O(√Xlog³X) 权）与 m≤B 或 I 端点（每 d≪B logX），乘 d 的总数 X^o 仍为幂节省。非既约 d 精确为空（真素数 m>B）。故 B1 的主项= X V'_B，其中
    V'_B=∏_{p≤B,p∤X}(1−1/(p−1)).
而 V'_B/u_B 与 𝔖_B 因子完全相同：p|X 得 p/(p−1)，p∤X 得 p(p−2)/(p−1)²。所以 [Q,V]=G+O_A，把严格素数幂/小素数补回真实 Λ 仍是同样误差。这证 (1)。

### B4. 真实 R 的符号部分（包括阈值）

Q 在非 rough 整数上为0，因此 R 在非 rough 的非素数幂合数上为0 精确。Q 在 rough 上恒为 u_B^{-1}，故 rough 合数（非素数幂）的 R=−u_B^{-1}。真素数 p>B 的 R=log p−u_B^{-1} **不一定正**。取某固定常数 C>e^γ（例如 10），p>B^C 时由 Mertens 确实 log p−u_B^{-1}>0；剔除 p≤B^C 及所有严格素数幂的总 support≤B^C+O(√XlogX)，权≤O(log X)，故其所有反射项误差 O_A(X/log^A X)。这一步不能用 p>B 直接保证正号。

令 𝓟 为 p>B^C 的真素数，𝓒 为 rough 的非素数幂合数。忽略上述稀疏异常后 R_+ 与 R_- 分别为 (log p−1/u_B)1_𝓟 与 u_B^{-1}1_𝓒。由 B2/B3 记
    C_RR=#rough–rough =u_B²G+O_A(X/log^A X)，
    W_RP=Σ_{m prime>B, n rough}log m =u_B G+O_A(X/log^A X)。

无权 C_RP 的小 p≤√X 部分≤√X；其余由 log p≥.5log X 得
    C_RP≪ u_B G/log X+O(√X)，
因此 u_B^{-2}C_RP≪G/(u_B logX)+o(G)=o(G)。经典 Goldbach 上界筛（例如 Ford Thm2.5）给真正的有序素数对**个数** C_PP≪G/log²X；换权的误差 ≤(2u_B^{-1}log X+u_B^{-2})C_PP=O(G/(u_B log X))=o(G)，剔除 p≤B^C 同样低阶。

所以：
    [R_-,R_-]=u_B^{-2}·#𝓒–𝓒 = G+o(G)，
    [R_-,R_+]=u_B^{-1}Σ_{n∈𝓒,m∈𝓟}(log m−u_B^{-1}) = G+o(G)，
    [R_+,R_+]=R_true(X)+o(G)，
其中 R_true 为全体两真素数加权表示数，最后一式仍**没有证明它为正的主项量级**。例如负负式从 C_RR 去掉 rough-prime 两方向及 sparse exceptions，再加重叠 PP；负正式从 W_RP 去掉真素数端对端、稀疏异常、以及 u_B^{-1}×C_RP 的常量权；所有已列误差 o(G)。这也精确给 [R,R]=R_true−G+o(G)。没有从两个已知的 G 跨过第三个未知纯真素数项。

## C. 模型的精确 local valuation law + 反射谱

令 p≤B，v=v_p(X)。两个整数 n,m=X−n 的局部 p-adic valuation i,j 的 joint probability ω_p(i,j) 是该事件在 p^{max(i,j)+1} 的精确剩余类比例（若出现不可实现情形即零；这里的“概率”是 CRT local model 算术比例）：

- 若 i<j 且 i=v：ω=(1−1/p)p^{-j}；若 j<i 且 j=v：ω=(1−1/p)p^{-i}。
- 若 i=j<v：ω=(1−1/p)p^{-i}。
- 若 i=j=v：ω=(1−2/p)p^{-v}。
- 其他为0。

证明：不同估值时和的估值等于较小者，所以只需固定较大端的 valuation。相同估值 i<v 时 n/p^i 为 unit 即保证 m/p^i 同为 unit；i=v 时两端 unit 要排除两个模 p 根；i>v 不可能。边际均为 π_i=(1−1/p)p^{-i}，可逐项也可由任一侧整数均匀性看出。各 p 的 CRT 乘积是模型（对全部局部类型不声称完整周期 W_B 在 [1,X] 可被跑完）。

对 valuation 本身，条件核 K(i,j)=ω(i,j)/π_i 可逆对称（以 π 为平稳测度）：
- i<v 的每个 singleton 是独自吸收的特征值1态。
- i,j≥v 的尾按 v 平移及重新正规 π 后就是 v=0 核。此时 i≥1 必到0；从0 到0概率(p−2)/(p−1)，到≥1 总概率1/(p−1)，正阶的条件分布与 π 一致。二状态（0,positive）的特征值为1与 −1/(p−1)，在 positive tail 上的零 π-均值波动子空间被映为0。因此谱为1（含若干单点）、−1/(p−1)、0。

对 P_B 或 Q 只依赖**整除 bits**而非具体正 valuation，这一谱更简单。令 I_p=1_{p|n}, I'_p=1_{p|m}，用 Bernoulli(1/p) 上的标准正交变量
    X_p=(p I_p−1)/√(p−1)。
均值0、方差1，且
    λ_p=E[X_p X'_p] =1 (p|X),  −1/(p−1) (p∤X)。
p|X 时 bits 相同；p∤X 时两个 bit 不会同时1。从独立的 local CRT 因子构造有限 tensor basis X_S=∏_{p∈S}X_p（空集为1），任何实 bit 函数 f,g 展开为 hat f(S), hat g(S) 即得到精确模型恒等式

    E[f(n)g(m)]=Σ_S hat f(S)hat g(S)∏_{p∈S}λ_p。                  (3)

这是 local model 中真正的谱分解（不对所有全局整数点 f 的相关自动精确化）。偶 X 使 p=2|X，所以 bit 骨架的所有负特征绝对值≤1/2。若 p₀ 是 ≤B 内最小的 p∤X（不存在则全谱=1），对 f₀=E[f|X 的素数因子处的bits]，

    E[f(n)f(m)] ≥ ‖f₀‖²− (‖f‖²−‖f₀‖²)/(p₀−1)。

这只是本地条件下的符号下界，不是一般实际 Λ 的谱界；具体 valuation 核的 p=2 tail 可能有 −1，不能把 bit 的≤1/2 误套到所有 valuation 函数。

可直接核查 P_B 的本地 Fourier coefficient：S 对应 r=∏_{p∈S}p，
    f̂(S)=−μ(r)√φ(r)/r ·Σ_{a≤B/r,(a,r)=1} μ(a)log(ra)/a。
（r>B 时0），因为 I_p=(1+√(p−1)X_p)/p；代入 P_B 的逐 d 展开，恰使 (3) 的权平方等于前文 gcd h_X(r) 的连续 CRT 主项。Q 在本地因子上等于 ∏_{p≤B}(1−I_p)/(1−1/p)=∏[1−X_p/√(p−1)]，故 (3) 给
    E Q(n)Q(m)=∏_{p≤B}(1+λ_p/(p−1))=𝔖_B(X)，
    E Q(n)^2=u_B^{-1}。
这些模型与 B 中严格算术计算一致。与任意 uncontrolled bit/valuation 函数的全局有限区间近似不同，下节针对有固定增长的函数提供严格误差。

## D. 所有有控制增长的 local predictor 的普通/反射近正交最优性

### D1. 真实 Prime 普通 L² 的精确本地投影

对任意区间 J⊂I（例如 J=[X/2,X−2]），把 integers 按所有 p≤B 的完整 valuation（或 bits）分类。V(n) 在除了“全0（rough）”之外的全部类上为0，因为 V 只是真素数 >B 的权。于是 V 对所有 class-constant functions 的普通 L² 投影精确是：
    Q_J^*(n)= c_J 1_{rough}(n)，
    c_J=(Σ_{p∈J,p>B}log p)/#rough_J
（若 rough_J 为空则投影0）。这是每一类用平方损失的平均值最小化，不用增长限制或线性假设。精确最小 residual energy =
    Σ_{p∈J,p>B}(log p)² − (Σ_{p∈J,p>B}log p)²/#rough_J。
对 J 的长度为 X 的固定正比例时，由 PNT、B1 的 uniform interval CRT，c_J=u_B^{-1}+O_A(log^{-A}X)，能量减少约 |J|/u_B。任意 valuation bits 的非线性函数也不能改善这个普通平方投影。但剩余实际真素数权能量仍∼|J|log X，不是小尾。

### D2. 定量增长条件与除去大 smooth part

本节取整个 I。令 a(n)=∏_{p≤B}p^{v_p(n)} 为全部 B-smooth part，T(n)=h_X(a(n))。允许 h 依赖 X，且只需固定 D,k≥0 的一致增长
    |h_X(a)|≤(log X)^D τ(a)^k
对于 a≤X 的 B-smooth a。所有维数可以随 B 增长，也无“固定本地函数”限制。结论：

    <V−Q,T>=O_{A,D,k}(X/log^A X)，
    [V−Q,T]_X=O_{A,D,k}(X/log^A X)                                 (4)

对任意固定 A>0 及整个上述函数类一致。

先允许 A₀=B^{C_Aℓ}=X^{o(1)}。对 a>A₀ 的 T 普通能量，用正 Rankin δ=1/logB：
    Σ_{n≤X,a(n)>A₀}|T(n)|²
      ≤X(log X)^{2D} Σ_{a>A₀,a B-smooth} τ(a)^{2k}/a
      ≤X(log X)^{2D} A₀^{-δ}∏_{p≤B}Σ_{j≥0}(j+1)^{2k}p^{-j(1−δ)}
      ≪_{D,k} X (log X)^{2D+C_k−C_A}。
解释：p^δ≤e 对所有筛 p，局部 log O_k(p^{-1+δ})，乘积≪(logB)^{C_k}≤(logX)^{C_k}；A₀^{-δ}=e^{-C_Aℓ}=log^{-C_A}X。取 C_A 足够大，Cauchy 及 ‖V‖²,‖Q‖²≪Xlog X 使 a>A₀ 的普通和反射交叉都 O_A(X/log^A)，因此只须 a≤A₀。所有所需除数上界仍 subpower。

### D3. 逐个 class 的反射主项，其误差随任意 h 汇总

固定 a≤A₀ B-smooth。n=ab 且 b rough 表示 n 的 exact small part 是 a，包含 b=1 时的 smooth n（无须删它，因为 T 任意）。若 (a,X)>1，则 m=X−ab 被某 p≤B 整除，既不是 rough 也不是真大素数；对两种相关这一类都严格0。

若 (a,X)=1：
- **rough 对端 Q:** 计数 b 与 X−ab 同时 rough。b 的参数范围长度 X/a+O(1)；对 p≤B，若 p|a 或 p|X，则禁止1个根，否则2。Bonferroni 取 M=C_Lℓ 使误差 log^{-L} 可任意小，d≤B^{M+1}=X^o。CRT 逐 d 余项≤2^{ω(d)}。于是该类计数主项
       (X/a)∏_{p≤B}(1−ρ_a(p)/p),
  误差 O((X/a)log^{-L}X+X^{o(1)})。乘 Q 的常量1/u_B。
- **真大素数对端 V:** 用 m≡X mod a 的真素数加权，并 sift b=(X−m)/a。对平方自由 d，d|b iff m≡X mod ad；当 (d,X)>1 m>B 不可能。其余 local sieve 密度
       g_a(p)=φ(a)/φ(ap)=1/p (p|a), 1/(p−1) (p∤a,p∤X), 0 (p|X)。
  主项为
       X/φ(a) ·∏_{p≤B}(1−g_a(p))。

后一类误差依赖 BV，**不能逐个 a** 宣称相对误差都由 BV 自动均匀。这里证明加权汇总的统一界。Bonferroni 余项所有模数 q=ad≤A₀ B^{M+1}=X^{o(1)}。令 ℰ(q)=max reduced residue |ψ(X;q,r)−X/φ(q)|。对任意上述 h，聚合误差至多
    Σ_{a≤A₀}|h(a)| Σ_{d≤B^{M+1}}ℰ(ad)
       ≤(log X)^D Σ_{q≤A₀B^{M+1}} τ(q)^{k+1}ℰ(q)。
（因 a|q 至多 τ(q) 个，τ(a)≤τ(q)。）Cauchy 上界是
    (log X)^D (Σℰ)^{1/2} (Σ τ(q)^{2k+2} ℰ(q))^{1/2}。
BV 第一项任意 log 幂节省；第二项用 ℰ(q)≪X τ(q)log X/q（q=X^o，地板 prime weight 粗界及 q/φ(q)≤τ(q)）和初等 divisor harmonic moment
    Σ_{q≤Q₀} τ(q)^j/q ≪_j(log X)^{C_j}。
后者可由 Rankin δ'=1/log X 及 Euler factor 1+2^j/p^{1+δ'}+O_j(p^{-2}) 得到。因此取 BV 指数足够大后汇总误差 O_A(X/log^A X)（这里模数 subpower，远低于任何固定 K 的 √X/log^K）。对每个模数去掉 ≤B 的 prime、strict prime powers 与 m∉I 的端点总误差≪B logX+√Xlog³X+logX；参数 (a,d) 与权的增长皆 X^o，所以整体幂节省。

两边 Bonferroni 主乘积的截断误差也同样汇总：Σ_{a smooth}|h(a)|/a 及 /φ(a) 均≪(log X)^{D+C_k}（正 Euler 乘积局部1+O_k(1/p)），故 L 取大可任意 log 幂节省。rough–rough class 的绝对 CRT 余项 X^o 乘 a 数 X^o 与 h 权 X^o，仍低阶。整个证明允许 h 的任意 N 依赖及符号。

现在比较**两处主项完全相同**：
    (X/(a u_B))∏_{p≤B}(1−ρ_a(p)/p)
       = (X/φ(a))∏_{p≤B}(1−g_a(p))。
逐局部核查：p|X 时左侧 rough 因子除以 1−1/p 得1，右侧 g=0；p∤aX 时左侧得(p−2)/(p−1)，等于右侧；p|a 时左侧得1，右侧 phi(a) 修正 (1−1/p)^{-1} 与 g_a(p)=1/p 正好抵消。这也可写成 n 的 valuation i、m 的 valuation0 的局部 law 除以 m 为 unit 的边际 1−1/p（见 C）。所以加权 T 对 prime V 与 rough Q 的反射主项一致，误差任意 log 幂小，证 (4) 第二式。第一式更直接，V 和 Q 都只在 a=1 有权，<V−Q,T>=h(1)(ΣV−ΣQ)，用 B2/PNT 就够。

strict prime powers 与 p≤B 的 Λ 相对 V 的异常 support≤X^{1/2+o(1)}，而 T 的最大值 X^{o(1)}（固定 D,k）。故将 (4) 中 V 改为 Λ 也成立。

### D4. 局部预测器的反射奇/偶能量最优性

把 R=Λ−Q，T 任意上述增长类函数。由 (4) 同时控制普通内积和带 J 的反射内积，

    <R_o,T_o>= ( <R,T>−[R,T] )/2 =O_A(X/log^A X)，
    <R_e,T_e>= ( <R,T>+[R,T] )/2 =O_A(X/log^A X)。

因此 Q+T 作为新的局部 predictor，必有

    ‖(Λ−Q−T)_o‖²
       = ‖(Λ−Q)_o‖²+‖T_o‖²+O_A(X/log^A X)，
    ‖(Λ−Q−T)_e‖²
       = ‖(Λ−Q)_e‖²+‖T_e‖²+O_A(X/log^A X)。

这是对真实数论数据的可证结论：**在这个受控增长的所有本地估值函数类内，Q 已近乎同时最小化反射奇与偶能量**。不能进一步通过添加局部 predictor 来实质缩减奇能量；但此处最优的是每个平方范数而不是两者差。改变已知的谱部分仍可能改变有号差（两分量都增加时，其差可正负），不会改变未知的 true prime–prime 成分。对函数增长不受限制的 ordinary L² 精确投影仅由 D1 给出，反射最优性不作该扩展，更不适用于任意非局部频率或跨全尺度素因子特征。

## E. 审查边界

本结论通过完全真实的 local CRT、Bonferroni、PNT、BV 证明；没有把 Chowla、HL 或零点独立性当成条件引理。Q 极性结构把所有 mixed 和 smooth composites 的附加尾都真正删掉，且显著降低奇/偶能量。但负负、负正两类的精确 G 主项必留下一个 −G 级有号尾与未知的纯真素数正正项。局部谱/局部 projection 可近乎确定全部其它结构，**不能由此预测每个偶数的 true prime–prime 是否存在**。这不是强 Goldbach 完成，而是与原课题“用正定性/谱结构控制负尾”直接相关的新路线与精确限制。


## F. 嵌套筛阈值的正交能量增量

设 B₁<B₂ 随 X 增长，均满足 log B₁/ℓ→∞、log B₂=o(log X/ℓ)。记 u_i=∏_{p≤B_i}(1−1/p),Q_i=u_i^{-1}1_{B_i-rough}。这些条件保证统一 Bonferroni（M=C_Aℓ）模数 B₂^M=X^o 及 B₁ 的奇异级数截断尾可小于任意 log 幂。

对反射 n,m=X−n，n 仅 B₁-rough 而 m 要 B₂-rough，p≤B₁ 同双 rough 的 ρ(p) 禁类，B₁<p≤B₂ 只禁 m 的一个剩余类。因此直接 CRT–Bonferroni 主项
    [Q₁,Q₂]= [X·∏_{p≤B₁}(1−ρ/p)·∏_{B₁<p≤B₂}(1−1/p)]/(u₁u₂)+O_A
            = X𝔖_{B₁}(X)+O_A=G+O_A。
同理 [Q_i,Q_i]=G+O_A，均指 O_A(X/log^A X)。普通内积则因为粗数集合嵌套（B₂-rough⊂B₁-rough），
    <Q₁,Q₂>=X/u₁+O_A，  ‖Q_i‖²=X/u_i+O_A。
令 D=Q₂−Q₁，遂得到
    ‖D‖²=X(u₂^{-1}−u₁^{-1})+O_A，  <D,Q₁>=O_A，
    [D,D]=O_A， [D,Q₁]=O_A，
    ‖D_e‖²=‖D_o‖²+O_A=X(u₂^{-1}−u₁^{-1})/2+O_A。
误差是绝对的，若两个阈值极接近不宣称相对精度。由于 [Λ,Q_i]=G+O_A、<Λ,Q_i>=X/u_i+O_A，Λ−Q₂ 在普通及反射两内积上也与 D 近正交；于是从 Q₁ 升级 Q₂ 所节省的普通能量是 ‖D‖² 的主项，反射奇/偶各节省其一半。本地 filtration 新增的预测能量在目标反射相关中没有新的主项；这准确表明仍需超出该 local information 的实际 prime-prime 残差。

