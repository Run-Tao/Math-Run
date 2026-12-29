# 第六轮独立审稿：CRT 双线性、Möbius 截断及后续探针（待追加高径均方）

对象：goldbach_alt/round3 的 crt-bilinear-theorem.zh.md、mobius-truncated-main.zh.md、centered-truncated-von-mangoldt.zh.md、asymmetric-tail.zh.md；另核 phase/round4 的 discrete-hahn-and-phase-counterexample.md 与 uncond 的 moments-and-midpoints.md、euler-phase-probes.md。结论：所核主定理在各自参数下通过；未发现致命漏洞；以下明确可验证的输入、应修改的表述和不等于 Goldbach 的边界。没有宣称发表优先权或整条解析证明的 Lean 认证。

## 1. 真正的 CRT 双线性余项：审稿通过

### 计数尖锐边界及 g 分组

g=(d,e)。若 g∤X 无正解，两项皆0；若 g|X，设 a=d/g,b=e/g,K=X/g，(a,b)=1。对 a,b≥2，令 u₀∈[1,b]、v₀∈[1,a] 为对应正同余代表元。$(K-au_0-bv_0)/(ab)$ 为整数 t>−2，故 t≥−1；正解由 u=u₀+bk,v=v₀+al,k,l≥0,k+l=t 描述。因此 C=K/(ab)+1−u₀/b−v₀/a 对 t=−1 也恰为0。整数逆元相位时正代表取模数而非0；归一化 sawtooth ψ(整数)=0，故
\[
 C_X-X/[d,e]=-\psi(K\bar a/b)-\psi(K\bar b/a)-\tfrac12(1_{b|K}+1_{a|K})
\]
符号、两端点和 gcd 条件正确。a 或 b=1 另用实整数区间计数 $|C_X-X/[d,e]|\le2$，不硬用无意义模逆。

若 DE≤X^.99 平凡绝对误差 O(DE)，其余 dyadic 块有 min(D,E)≳X^.485。g>G=X^.05 时每块实际 g≤2min(D,E)，故每 g 的对数 $(D/g+1)(E/g+1)\ll DE/g²$（避免漏掉短端 "+1"），再求 g>G 得 O(X^.96)。g≤G 的正互素 a,b≥cX^.435，无 a,b=1；末截尾直接将 BC 的相应系数置零。

### BC 2015 参数：亲核原论文

查 [Bettin–Chandee, Trilinear forms with Kloosterman fractions, Theorem1](https://arxiv.org/pdf/1502.00769#page=2)。原式的 θ 因子 $(1+|\vartheta|A/(MN))^{1/2}$、两个幂式 $(AMN)^{7/20+\epsilon}(M+N)^{1/4}$、$(AMN)^{3/8+\epsilon}(AM+AN)^{1/8}$ 均与稿相符。M,N,A 采用半开或闭 dyadic 区间不改变（末端权置零）；A=1,ν₁=1 是允许的特例。θ=hX/g 非零整数且随 X 增长，不能用只对固定 θ 的结果；BC 正好明确包含增长。原 §6 的多项式范围在此可选固定 C=3，因为 M,N≳X^.435，|θ|≤X^1.02≲M³。利用系数范数积≤√(MN) 得
\[
 \sqrt{MN+|h|X/g}\ll B\sqrt{|h|}/\sqrt g .
\]
乘 BC 两幂式给 (3) 的 $B^{39/20}g^{-29/20}$ 与 $B^{15/8}g^{-11/8}$，都乘 $\sqrt h\,X^{1.01\epsilon}$。两个 g 负幂绝对可和，无漏算 gcd。换模数方向、复权、全1权皆由相同定理允许。

### Vaaler 正误差和幂账

原文使用整数处取0的 Vaaler sawtooth，标准 Theorem18 可用 $|\hat\psi_H(h)|\ll1/|h|$、非负 Fejér 误差 $F_H/(2(H+1))$。我核对该标准公式，原论文 DOI 页面未能直接打开，故不宣称亲见其全文；该已知公式不需新证明。整数处的正代表元修正已单独计入。对任意复权必须先用 $|\sum \alpha\beta(\psi-\psi_H)|\le\sum E_H$，然后用全1权的 BC 估正误差，不能让带符号权乘非负上界；稿件正确。零频误差 $O(B²/H)$，非零频 $\sum_{h≤H}h^{-1/2}$ 或 $H^{-1}\sum\sqrt h$ 为 O(√H)。整数相位 b|K 的个数≤τ(X)，每 g 的 a 数≤O(B/g)，总 O(Bτ(X)²)。两种方向都处理。

B=X^.505,H=X^.02,G=X^.05，主要幂分别 .99、.96、.99、.99475、.956875，端点 .505+o(1)。BC ε=1/4000 的附加≤.000253，dyadic log²X 用 O(X^.001) 吸收，剩余严格小于 .9975=1−1/400。原定理成立，未误用平方根界包整个除数范围。

### 已有相关成果和优先权

BC 原文 Corollary1 本身应用于有权行列式型计数；[Coppola–Laporta, arXiv:1003.0302v2](https://arxiv.org/pdf/1003.0302) §5 已明确对 sieve functions 的小移位 a=o(N) 的相关和用 DFI 并指出 BC 将 Δ 改为1/20；跨平方根的 Bernoulli/Kloosterman 方法并非本工作首创。当前锐端点反射 $n+m=X$、增长 θ 及真实正参数 μ 主项配置有独立的可复核推导，但是否已被前人包含仍未知。不能据“超过平方根”单独声称可发表的新定理。搜索出现若干第三方镜像与相应 arXiv ID 的标题矛盾，未将其作为数学文献。参考可追溯的真论文上述两篇即可。

## 2. 正参数截断 Möbius 主项

真实 μ 支撑仅平方自由项。定义 $h_X(r)=\prod_{p|r}(p1_{p|X}-1)$ 后对平方自由 g 有 $\sum_{r|g}h_X(r)=g1_{g|X}$。d=ra,e=rb，$\mu(ra)=\mu(r)\mu(a)1_{(a,r)=1}$，故 $M_B=\sum\mu²(r)h_X(r)r^{-2-2s}Q_s(B/r;r)^2$ 精确。端点 n=1 删除仅 O(τ(X−1))；CRT 权 $|\mu(d)d^{-s}|\le1$ 在 s≥0 成立。|h|≤(r,X)。按 g|r,g|X 展开 $\sum_{r>R}(r,X)/r²\ll\tau(X)/R$；g≤R 或 g>R 两种内和均按 1/R 计，R=X^.01 得幂节省。

互素屏蔽恒等 $\mu_r=\mu*1_{K(r)}$ 逐素因子正确。r≤R，Y=B/r≥cX^.495；小 k≤√Y 由 Mertens 尾统一压 μ(j)/j^{1+s}，总 k 权≤r/φ(r)；大 k 用 Rankin η=1/√logX，$Y^{-\eta/2}\prod_{p|r}(1-p^{-1+\eta})^{-1}$。p≤log²X 时 p^η≤2；p=2 单独用固定常数，p≥3 log 因子≤O(1/p)；p>log²X 最多 O(logX) 个，各 p^{-1+η}≪log^{-2+o(1)}X。故尾 e^{-b√logX}。补全 r 时不能粗用 τ(X) 乘上述指数衰减，原稿正确使用 $\sum_r(r,X)/r²\ll\sum_{g|X}1/g≤X/\phi(X)$；r 大的真尾用 $\ll_\epsilon\tau(X)R^{-1+\epsilon}$ 为幂节省。

Euler 乘积 $\zeta(1+s)^{-2}\prod[1+h_X(p)/(p^{1+s}-1)^2]$；在 s=0 时，p|X 因子 p/(p−1)，p∤X 因子 p(p−2)/(p−1)²（后者 p≥3，因为 X 偶），恰 𝔖(X)。log 导数在前类≪logp/p，后类≪logp/p²；$\sum_{p|X}\log p/p\ll\log\log X$。s=c/logX 固定 c，故真主项 c²𝔖(X)X/log²X。据一致 Mertens 尾也可在 s→0 连续取值，得到 P₀*P₀ 为任意对数幂节省。此处原稿引用 Mertens 的网页是 PhD abstract；直接研究 Lee–Leong arXiv:2208.06141v5 更合适。主定量合法，不意味着 P_s 是正的素数指示函数。

## 3. 居中截断 Λ_B 及 BV 混合项

**居中差商：通过。** 写 ν_c(d)=(d^{-c/logX}−1)/c，ν_0(d)=−logd/logX，|ν|≤1。μ_r 互素卷积可证明对 r≤t^C 一致 M_r(t)≪_C t e^{-b√logt}（小 k 与 Rankin 大 k 同上），对 j=0,1 的部分求和尾统一给 $\sum_{a>Y,(a,r)=1}\mu(a)(\log a)^j/a^{1+u}\ll_C e^{-b'√logY}$，0≤u≤1。令 Q_u(Y;r) 的补齐误差 E_u，则 $\partial_u E_u$ 也统一受控。这使真实差商
\[
 [r^{-s}E_s-E_0]/c=(\log X)^{-1}\int_0^1 r^{-ts}(\partial_u E_{ts}-\log r E_{ts})dt
\]
在 c→0 不损失 1/c；无需把同一参数 c² 的 Taylor 项不合法地当混合二阶导数。Q_0(∞)=0，Q_0'(∞)=r/φ(r)，故居中主项为 𝔖(X)X/log² X，c=0 即 Λ_B*Λ_B=𝔖 X+o(𝔖 X)。s=c/logX,0<c≤1/2 的误差对 c 一致；B 从 X^.4 到 X^.505，无条件。真素数 p>B 时 Λ_B(p)=0；p≤B 的有序对权绝对和≪B X^ε log²X=o(X)，故合数—合数有号和仍是同主量级，不能据此认成真实素数表示。

radical 转换的 strict endpoint k<rad(n)/B（d>B）正确，μ(d)=μ(rad n)μ(k)；rad(n)≤X^{1−δ} 则平方自由 a≤rad n，n=ab² 的计数≤Σ_a√(X/a)≪X^{1−δ/2}，足以乘 divisor-subpower 权而忽略。中心平方自由两侧 k=l=1 的 μ(n)μ(X−n) 权相关客观存在，不能用固定差 Chowla 或平均结果宣布其逐点抵消，亦不要求必须逐项独立解决因其他项可能精确抵消。

**BV 归约：通过。** 取 B0=floor(√X/log^K X)，固定 A=4，K≥max(K_A,4)。查 [Kedlaya, Theorem18.4](https://kskedlaya.org/ant/chap-bombieri2.html)，BV 对所有模 d≤√X/log^{K_A}X 的既约最大余数同时给 ψ(X;d,a)−X/φ(d) 之和 O(X/log^A X)。P*Λ 的展开对 d 既约 X 时正好用此，去 m=1（Λ=0）, X−1,X 各≤logX，外乘 logd 后总 O(B0log²X)。BV 权乘 logd 损一 log 得 O(X/log³X)。非既约 g>1 时 g|m，若 Λ(m)非零则 g 必是同一 p 的幂，因此固定 d 的所有这类 m 的总 Λ 权≤logX，故总 O(B0log²X)；不需假设非既约类也满足 BV。不能说任意同一个 K 能覆盖任意 A。

两 log 权的 P*P 在此 B0 已可用平凡 CRT 误差 O(B0²log²X)=o(X)，不依跨平方根 BC。与上一小节相同 gcd 展开，$\sum_{(a,r)=1}\mu(a)\log(ra)/a=-r/\phi(r)$ 由 j=0,1 统一尾证；平方再求和给 $\prod(1+h_X(p)/(p-1)^2)=\mathfrak S(X)$。

P*Λ 的主和 $-\sum_{(d,X)=1,d≤B0}\mu(d)\log d/\phi(d)$：稿件定义 b_X，p|X 时 b_X(p^j)=p^-j，p∤X 时 b_X(p^j)=−p^-j/(p−1)，由局部乘积恰有 $\mu(d)1_{(d,X)=1}/\phi(d)=(\mu(n)/n)*b_X$。$\sum|b_X(k)|k^\eta$ 的 Euler p∤X 部分为1+O(p^{-2+\eta})，p|X 用此前 Rankin 界，整体 polylog。展开 log d=log j+log k；k≤√B0 时 Σ μ(j)/j=0+指数尾，Σ μ(j)logj/j=−1+指数尾；大 k 有 polylog 内和且 Rankin 尾指数衰减。故主和趋 Σ b_X(k)=G_X(0)。G_X 的 p|X 因子 p/(p−1)，p∤X 为 p(p−2)/(p−1)²，恰 𝔖(X)，而非只算出有界倍数。得到 P*Λ=𝔖 X+o(X)；P*P 同理。P*L=P*Λ−P*P=o(𝔖 X)，展开 R=𝔖 X+L*L+o(𝔖 X)。这只是无条件把混合块隔离，**尚缺 L*L 的点态单边下界**。因 BV 只给对数节省，不能冒充原误差 X^5/6。该 BV 混合思想与 Goldston–Yıldırım 的经典截断除数和混合 correlation 方法相关，不应声称首创。

若 p>X/B0 为 n 的素因子则唯一且 a=n/p≤B0<p，所有截断除子均避开 p，故 P(n)=Λ(a)。a=1 时 L=logp>0；a≥2 时 m 不是素数幂，L=−Λ(a)≤0。这显示 L 真实权有正有负，不给负尾符号。

## 4. Discrete Hahn 与同谱中点矩（额外核验）

对真实纵坐标的 λ 加权一维 Riemann–von Mangoldt 误差经 Stieltjes 积分给任意 [0,2T] 子区间 discrepancy O(loglog T+1)，低端另常数。Gamma 反射使 A(s,k) 在角端区别于不统一 Stirling，M_j 由 Pochhammer 商固定阶导数 O(T^-1)；沿固定 s 的 k 或固定 x 的 y 方向总变差 O(T^-1)。先 y 后 x 的 BV 分部各支付正确项，外层核变差 O(H/T)，不随 H 多乘一份。continuous Hahn Plancherel 可直接核对：令 t=e^u/(2cosh u)，F_j 是 $P_j(\tanh u)\operatorname{sech}u(2\cosh u)^{-is}$ 的 Fourier，Plancherel 用 t'=tanh u 给 $4π/(2j+1)\delta_{jl}$，同号域变换 Jacobian1/2；|k|>s 尾指数小，故离散 DG 主项正确。想让 Gram 条件数→1 要明确 $H/D_T\to\infty$，不只模糊写 $H\gg D_T$。角密度反模型 $p=1−εC\cos Θ$ 保持真实 Gamma 相位，内支集 Θ'_0 有正下界，BV/非驻相给 discrepancy O(1) 和 Gram O(1/s)；但 Kp 的交叉恒等产生负主项 −(ε/2)√(2πs)∫C。quantile 由单区间误差 O(1/logs) 保住负值；signed K 的 TV=O(√s) 不能偷用 Gram 的低 TV，原文已另证。模型非真实 ζ 全对序列。

Prouhet 同谱模型：J 奇使 B−=(2^J−1)−B+，公共底位 C 缺1，镜像 H−C 不同，排除平移/反射。二进制积恒等给每个 q|W 上两列复导数到 J−1 阶相等，DFT 等价于剩余类 raw 矩。靶和低位无进位，j+j'=L−1、b=b'=0、c+c'=H 的 H−1 对，只有 B+ 存在。homometric-minor 中大弧主项 LM²/P+O(E) 与广义构造同样适用；M²/(PH)→1/16，故 I+、I− 分别 15/16、−1/16 的 LH 尺度。LCM 每倍增只引入各 prime 至多一层且整分中央二项式，故 W≤4^D≤√P。真实素数的共同模统计没有被模拟，不能扩大反例结论。

按差值的中点矩是不同数据：C=|F|²,M_N=2Im(F'conjF)−NC，U=e^{-iNα}F/conjF 依 $U'=i(M_N/C)U,U(0)=1$。真实根 α0 分解 F=(α−α0)^kG，沿实轴的实幂在 ratio 中取消，F'/F 的极部实数所以 M_N/C 可去。这证明真实根处的解析延拓与相位积分恢复目标 $e^{-iNα}F²=C\exp(i\int M_N/C)$；没有假设 C>0。该额外矩未被普通功率谱确定，亦无已证的真实素数控制。

## 5. Euler 相位探针与坏集

查原稿 euler-phase-probes.md。若非负 v_n 仅有一个非零偶项 v₂=a，所有正奇差的 c_d=a v_{d+2} 精确，L² 功率误差 ε 由实谱共轭和 Parseval 控制 E≤ε/(√2a)；PNT 证纯素数权 ‖V‖₂²∼NlogN/2，解析相位读取不提供正性。真实 Λ 半周期 S(α+π)=2E2−S；h=|E2|²+(C−C(α+π))/4，D=|E2|² C−h²。解析根 q 的取向由 0处导数：S 的加权平均下标∼N，E2 的 O(N/logN)，正。真实解析 S 保证 q 存在，不能对近似非正 D 直接开主值根。

两删除谱中 h_p=(C−C_p+|E_p|²)/2=Re(S conjE_p)，Δ=Im(E3 conjE2)，精确恒等 i(h3 E2−h2 E3)=Δ S（E2=1,E3=i 为符号检验）。α=π/2 时 E₂ 实且 ≫logN；E₃ 纯虚负，奇 j 取 1/9<3^j/N≤1 给一个正差 e^-3^j/N−e^-3^{j+1}/N≥e^-1(1−e^-2/9)，故 sup|Δ|≫logN。作为独立锚点，频率 d=1 的 Fourier 系数也有正模下界：3^a−2^b=1 至少(3,2),(9,8)，相反 −1 只有(3,4)（2^b=3^a+1 当 b≥3 模8不可能）；截断含这些小幂时差系数严格离0。无需 Catalan 假设。

M=3κN log³N 截断 Euler 幂，其绝对尾 O(e^-M/N)；Δ−T=O(logN e^-M/N)。T 至多 m=O(log²N) 不同实频率的三角多项式，首要是上面 sup 锚点，不取可能指数小的最高频系数。亲查 [Nazarov 1993 原论文](https://www.mathnet.ru/links/035ada174a00aa95c9daaf9d265772bc/aa397.pdf) 的任意实区间/可测子集且纯虚指数的 Turán–Remez；频率可为任意实数，α 用弧度和周期圆都可取 I=[−π,π]，绝对常数与次数上限而非最大频率有关。设 τ=e^-κlog³N，坏集 |Δ|≤τ 上 sup|T|≤2τ，Remez 给 |B|≪(2τ/∥T∥∞)^(1/(m−1))，取固定 κ 足够大即 O_A(N^-A)。PNT/ Chebyshev 和分部求和给 ∥S∥∞≪N，故坏集目标系数误差 O(N^{2−A})。参量 ‖E_p‖₂²=(log p)log N+O_p(1) 与 ‖S‖₂²∼NlogN/2 正确。良集若 h_p **均匀**误差≤ε，S恢复差≤b=O(logN ε/τ)，平方积分代价 2b‖S‖₂+b²，正如原稿；若另声称仅 L¹ 误差同样成立，则须先将近似 S 投影到已知 O(N) 圆盘才可控制平方项。当前稿没有作错这个条件。结果说明给极高精度探针可稳定恢复目标，而不提供实际目标正性。

Mellin 版 S−E_p 对应 ζ 的主特征修正 −logp/(p^s−1)，只删除实际 Euler 项。移线至 Re s=−1/2 经过0处 Γ 留数 −log(2π)，未越过负偶零点。−∂_z 给真实 T，而 R_j 仍需保留。Stirling 在 Re s=−1/2 给 t^{j-1}log t e^-κt 的余项，零点截高由 Γ(ρ) 的最坏 γ^.5、单位 log 计数和 |z|^-β 比较给原 Γ 尾。α≍1 时 κ≍1/N，不能用低高度截断来冒充高精度。以上各式合法。



## 6. 高径真实零点小弧均方 MS0/MS1（最后追加独立审稿）

对象 goldbach_phase/round4/high-radial-minor-mean-square.md。在 $0<a≤1/4,2a≤\tau<1/2$、足够小 c 的宽孔条件下，MS0 与 MS1 均通过本轮核算。这是定量高径真实谱的均方尾限制，不是全 Goldbach 例外集定理。

**实际 N 变窗转移。** $f$ 固定离原点，$B_0=fW_0$ 不必 cardinal；周期化为固定 $A(\alpha)=\sum_k B_0(\alpha+2\pi k)$，真实物理主符号是 $A(1-P_{Q_N,\eta_N})$，并非简单 $1-P_{Q_N,\eta_N}$。在 X≤N≤2X 共用实际 von Mangoldt 的 $S_X=\sum\Lambda(n)V(n/X)e^{in\alpha}$，V=1于[0,3]，因原 g_N 支撑 $m≤3N/2≤3X$，离散卷积两因子都保留。U16 的真实部 Taylor 和异号孔条件对固定 B0 与依 N 的 Q,η 一致；$Q²η$ 有界、η≥N^-1/2（τ<1/2而 c固定，N充分大）。原物理符号逆 Fourier 必先用 $S_X(-\alpha)^2e^{iN\alpha}$、再换号；原 g_N 不是偶函数，文稿保持正确。非零窗的端点误差由在 u 变量对 carrier e^{-iθu} 分部，半尾 $\ll(\eta/|\theta|)(1+\eta|t|)^{-M}$，每非零 θ 付 $O(\log N/|\theta|)$；求 θ 的倒数 $O(Q²\log Q)$，固定基底及零窗用 $O(\eta^{-1}\log N)$；$W_N(0)=0$ 完全消去 ψ 主项。故 T1 的点态误差 $O_\epsilon((Q²+\eta^{-1})\log²N+N^{77/130+\epsilon})$ 正确。不优化端点时也有 T0 的 O(X^{2τ+ε}+X^{77/130+ε}) 比较。

**Vaughan 与共同安全集合。** q≤floor((2X)^a)、η≤cX^-τ 的全部孔在一周期互斥；最小内孔 η_-/2。故所有参数的掩膜补支撑、q>Q_- (Q_-=floor X^a) 的单孔、各 q 的宽度导数过渡带都落在固定 U（离 q≤Q_- 的所有中心至少 η_-/2）。Dirichlet 逼近选择 R=ceil(16π/η_-)；若 q≤Q_-，角距离≤2π/(qR)<η_-/2 矛盾，故 X^a≪q≤O(X^τ)，且 |ξ−r/q|≤q^-2。经典 Vaughan 定理的 $(Y/\sqrt q+Y^{4/5}+\sqrt{Yq})\log^4(2Y)$ 对 q≤Y 适用；q>Y 时平凡 $Y\log Y\le\sqrt{Yq}\log Y$ 足够。部分求和加固定 V 给 $\sup_U|S_X|\ll_\epsilon X^{1-a/2+\epsilon}$（a≤1/4,τ<1/2）。结合 $\int|S_X|²\ll X\log²X$，$\int_U |S_X|⁴\ll_\epsilon X^{3-a+\epsilon}$。经典公式见 Montgomery–Vaughan 或 Davenport 专著；相关原始研究可查 [Helfgott, Minor arcs for Goldbach's problem](https://arxiv.org/abs/1205.5252)。未调用更强而条件不同的分布结论。

**真 N 变窗，非直接 Parseval。** 固定 v=η/η_-，每个 q 前缀可拆至多 L=1+ceil(log₂(Q_++1)) 个 dyadic 编号区间，Cauchy 付 L；对所有 n 作 Parseval，每一层因各 q 频域支撑不交付 $\sum\|H_q\|_2²$，共有 L 层，故最大前缀付 L²。对 I_{Q,v} 以 Q_- 基底加 q>Q_- 孔差处理；基底与每个孔都在 U。对 ∂_v I，$\partial_v b(\zeta)=-(\zeta/v)b'(\zeta)$ 的全部支撑在过渡带，v∈[1,2^τ]，范数一致。FTC 后 Minkowski 的 n-ℓ² 范数 ≤固定 v 的最大前缀范数+积分导数范数，皆 O(L E_X^{1/2})。所以可以在每个实际 N 选 Q_N,v_N，不偷冻结原窗。MS0 点态差求平方加 X^{1+4τ+ε}+X^{1+77/65+ε}；a=1/6,τ=5/12 得 17/6，a=2/9,τ=4/9 得25/9，算术正确。

**增强的 Taylor 物理符号余项。** 令 e=(Nη)^-1,r=e/η。换 u=ηN log(1+t/N)，gθ 的 Jacobian 全消，傅里叶为
\[
 \int\check b(u)e^{i\zeta u}\chi(e^{eu})
  \exp(i(\zeta+\theta/\eta)R_e(u))\,du,\quad
 R_e(u)=(e^{eu}-1)/e-u.
\]
e→0 时 χ 的各阶正导数在基点1处为0。第 j≥1 Taylor 系数每项含 (ζ+θ/η)^{r1}b^{(j+r1)}(ζ) 与稿中组合/i 因子：r1≤j且 j+r1≥2，所以严格支于平顶的过渡带，不是猜测。统一余项必须用 z=ηt 的 H_k(z)：$v_k(z)=z\int_0^1(1+t k z)^{-1}dt$；在 cutoff 及导数支集分母有固定正下界，$v_k\asymp z$，$\partial_k^l v_k=(-1)^l l!z^{l+1}\int_0^1t^l(1+t k z)^{-l-1}dt$ 多项式有界。无 k 导数的相位 z 导数含 k/η≤1；每个 k 导数最多付 η^-1 与多项式，χ、雅可比导数有同样界。乘 check b 的 Schwartz 衰减，确得所有固定 z 半范数 $\|\partial_k^J H_k\|\ll\eta^{-J}$。Taylor 积分余项为 O(r^J) Schwartz，Fourier 尾为 O(r^J(1+|ζ|)^-M)，周期化中心壳和有界。

原稿将 $A_\theta=B_0(\theta+\eta z)b(z)$ 拆为 $B_0(\theta)b+R_\theta$；Rθ 各固定半范数 O(η)，A1 频差 O(η r)；这样的剩余成本有效。更直接的等价补充是对完整各窗展开：$e^j(\zeta+\theta/\eta)^{r1}A_\theta^{(j+r1)}(\zeta)=N^{-j}\alpha^{r1}W_\theta^{(j+r1)}(\alpha)$（真实轴代表）。按 θ 线性相加即恢复完整 $W_N^{(j+r1)}$，在内孔严格恒零；包括 B0 导数在内也成立，可省 Rθ 拆分。无论采用哪种，固定 v 后的各 q 支撑分离，且都位于 U；N^-j 从对应的 N-th Fourier coefficient 外提出 $(N/X)^{-j}$ 后不再有 N 隐含变化。取 v 导数时 ζ'=-ζ/v，α=ηζ+θ 不变，乘子与导数同阶 O_j((Xη_-²)^-j)，仍在 U；据前面 q-prefix/FTC 估计每阶 ℓ² 范数≪Lr^j E_X^1/2。有限 J 求和，逐点微小余项的成本 O((1+η^-1+Nr^J)log²X)；因 τ<1/2 固定，可取 J>2/(1−2τ)。T1 与余项合计平方成本 O(X^{1+2τ+ε}+X^{1+77/65+ε})，均低于 X^{3−a}。因此 MS1 通过，τ=1/2 的边界 r 不趋0 则明确不能据此推出。若作者采用上述完整 W_N Taylor 简化，逐项核查的链如上也合法。

**边界及已有工作。** Vaughan 与 Parseval 的四阶频带积分控制本身是经典例外集论证的构件，已有 [Montgomery–Vaughan 1975](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/27/0/100637/the-exceptional-set-of-goldbach-s-problem)、[Pintz, arXiv:1804.09084](https://arxiv.org/abs/1804.09084) 等关于真正 Goldbach 例外整数的更深研究；后者报告的是 $X^{.72}$ 的真实例外集界，和此处统计量不同。当前所得 $O_\epsilon(X^{3/4+\delta})$ 仅针对高径真实谱 |Z_f|≥c₁X 的集合，不应叫新的 Goldbach 例外数上界。它是在 U16 无条件真实零点转移之后对该谱局部量的有用限制；未处理完整主弧、其它径向区及稀少异常 N 的逐点符号。未做发表新颖性认定。

## 7. 小 cofactor 的真实负权预算（顺带附审）

small-cofactor-tail.zh.md 核验通过。令 for n=ap，p>max(B,X/B)>√X、2≤a≤Y=X^ε、m=X−ap>B 真素数。n 的截断除子全避开 p，故 Λ_B(ap)=Λ(a)，而 Λ(ap)=0，所以 L_B(ap)=−Λ(a)；m 则 L_B=logm。对 (a,X)=1，因 X 偶 a 奇。模 ℓ：ℓ|a 或 ℓ|X 仅一禁根，其余两根，2 仅一根，筛容许。奇异级数相对 𝔖(X) 只多 p|a,p>2 的 (p−1)/(p−2)，除以 a/φ(a) 的比积绝对收敛。用 Ford Thm2.4 直接取 T=X/a,z=T^1/4，统一 g≤min(2/p,2/3)、CRT r_d≤d、真素数≤z 的例外≤2z，故计数≪𝔖(X)X/(φ(a)log²X) 对 a≤X^ε, ε≤1/4 一致。非互素 (a,X)>1 迫 m 若为真素数则 m≤a<B，实际排除。用 Σ_{2≤a≤Y}Λ(a)/φ(a)≤2ΣΛ(a)/a≪logY=εlogX（Λ 非零仅素数幂）给真权负量≪ε𝔖(X)X；Y<2 空，而 Y≥2 才需吸收 strict primepower m 的 O(√Xlog³X)，此时 ε≥log2/logX，有余量。p>√X 保证每 m 至多一个这样的 p。

soft 参数的 V_c(ap)=−p^-s W_s(a)/c≤0，V_c(m)=(1−m^-s)/c∈[0,1]。正 Dirichlet 级数 $K_s(z)=Σ W_s(a)(a/φ(a))a^{-z}$ 的 Euler 因子与 ζ(z)/ζ(z+s) 比逐项 ≤1+C(1−p^-s)p^-2，积 1+O(s)。取 δ=1/logY、z=1+δ，Rankin n≤Y 时 n^δ≤e，故所需和 ≤e(K_s(z)−1)/c。ζ 比减1≤s Σlogn n^-1−δ /ζ(1+δ+s)≪s(δ+s)/δ²≪s/δ，因 s/δ=cε≤1/8；0<c≤1/2, Y≥2 全部一致，c=0 可取有限和逐项极限。最终负正片段绝对量≤C ε𝔖(X)X/log²X，只涵盖指定的大 p、小 cofactor 区，未控制其它双尾。

**本轮总论：** 真实 CRT 与 μ 局部主项、BV 混合消去、高径谱均方、Euler 探针、两类反模型及小 cofactor 的部分预算都在写明的限制内合法；本轮没有得到 L*L 或真实谱整体的逐点一侧下界。错误修正主要为明确 DG 的 H/D_T→∞、固定 K 的 BV 仅针对指定 A、精确或均匀误差的探针不混作 L¹ 未剪裁反演，以及与已有文献相比不得作首创声明。无 Goldbach 证明、无独立发表认定、无完整 Lean 核验。

