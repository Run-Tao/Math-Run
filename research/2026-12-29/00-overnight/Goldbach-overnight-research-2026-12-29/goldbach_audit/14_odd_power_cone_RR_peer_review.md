# 第十一轮独立审稿：奇滞后非负锥证书、RR 归一与人工对抗例

2026-12-29。审查 odd-power-cone-and-rough-rr.md。主要数学均通过；需明示三个精度/范围细节：旧 Gamma 条件阈值的指数间隔，粗权锥距离的精确 1/2 因子，以及人工模型仅保留普通 residual energy 而非 reflected odd/even 能量。此证书记载点态充分条件，未得到每个偶 N 的统一认证误差与距离下界，不是 Goldbach 的证明。

## 1. RR 统计与 exact 目标粗权：通过

N 为充分大偶整数，$I=\{2,\ldots,N-2\}$，$v(n)=\log n\,1_{\text{true prime}}$，必须保留2；$A(n)$ 表示 B-rough，$Q=A/u_B$，n<2 都置0，$B=\lfloor\exp(\log N/(\log\log N)^2)\rfloor$，$u_B=\prod_{p\le B}(1-1/p)$。$B\ge2$ 时 Q 在偶下标恒零；v 的唯一偶下标2，故 E=v−Q（或 E*）唯一非零偶锚2。在 N 大偶数时，N−2 为偶且>2，当然不是真素数；保留2不会形成 (2,N−2) 正对。N=4 未纳入渐近范围。不能改为删去全部≤B 素数的 V 作同一锚。

$\mathcal R=\{n\in I:A(n)A(N-n)=1\}$ 反射封闭，$C=|\mathcal R|,\ W=\sum_{\mathcal R}v(n)$。前轮已逐式审过的实际 CRT/Bonferroni/BV 给 $C=u_B^2G+O_A,\ W=u_BG+O_A$，$G=N\mathfrak S(N)\gg N$，$O_A=O_A(N/\log^A N)$；C,W 均充分大时正。W 是一侧真大素数和另一侧 rough 的线性加权和，不是未知的两素数对。若从 [v,A] 转成 W，少量 p≤B 本身非 rough 的项≤$B\log B=N^{o(1)}$，吸收。

定义 $Q^*=(W/C)1_\mathcal R$，$E^*=v-Q^*$，$G^*=W^2/C$。由于 $JQ^*=Q^*$，普通及反射内积两边交叉精确为0：
$$
\langle E^*,Q^*\rangle=[E^*,Q^*]_N=0,\qquad
[E^*,E^*]_N=R_v(N)-G^*,\quad R_v=\sum_Iv(n)v(N-n).
$$
这不是用渐近 G 替换真实目标。$G^*=G+O_A$ 是正确的（在 W,C 使用更高 log 精度作除法，吸收 u_B^{-2} 的对数损失）；而 G 与 G* 的 O_A 差即使 A 任意固定也未必是 N^θ,θ<1 的误差。精确 $W²/C$ 作门槛可避免偷换，不产生 R_v 的新正下界。

## 2. 奇自相关恢复及误差常数：通过

取 y>0，r=E 或 E*（全轴在 n≥2 定义并指数衰减，或有限 I 外延零；两者恢复真实 RR 子集皆可），$r_y(n)=e^{-yn}r(n)$，$F=\sum_n r_y(n)e^{in\alpha}$，$a=(\log2)e^{-2y}>0$，测度 dα/(2π)。对正奇数 d，$\widehat{|F|²}(d)=\sum_n r_y(n+d)r_y(n)$。仅 n=2 可能为偶锚，n+d=2 会迫使 n<2（已置零），故
$$
\widehat{|F|²}(d)=a\,r_y(d+2).
$$
r 可有负值，恒等式只需实系数和奇偶支集。若漏删 n=1，会产生 d=1 的额外项，所以原稿该假设重要。

对实近似功率 $\widetilde C$，只需 $D_{RR}=\{n-2:n\in\mathcal R\}$ 正奇频（与反射对应），定义 $\delta_{RR}^2\ge\sum_{d\in D_{RR}}(|\widehat{\widetilde C-C_F}(d)|²+|\widehat{\widetilde C-C_F}(-d)|²)$。因误差 Fourier 系数共轭，构造
$$
b_n=e^{-yn}Q(n)+a^{-1}\Re \widehat{\widetilde C}(n-2),\quad
\|b-v_y\|_{\ell²(\mathcal R)}\le\frac{\delta_{RR}}{\sqrt2 a}=\varepsilon_{RR}.
$$
Q 也可换 Q*。$\sqrt2$ 必从正/负频双计而来；若数据误差只定义在正频，就不能使用该因子。求实部、逐坐标 clip 到非负都是非扩张（真值非负）。

若先有 F 的一般 L² 近似，投影至 affine fixed anchor $a e^{2i\alpha}$ 加实系数正奇频 n≥3 的闭实 Hilbert 子空间，不增加对真 F 的 L² 距离。记误差 h 只在正奇频。平方功率的 odd 部分差精确 $2\Re(a e^{-2i\alpha}h)$，因奇−奇频差都是偶，其他交叉不参与。正奇频 h 的平移仍为正奇频，无与共轭负频重叠，故 $\|\Pi_{\rm odd}(\widetilde C-C_F)\|_2=\sqrt2a\|h\|_2$。即使全功率仅 L¹，odd 分量也由相应 Fourier parity 投影（或 $(C(\alpha)-C(\alpha+\pi))/2$）严格是 L²；不需错乘一般非结构化功率差的 sup norm。这是一个真正的结构化稳定性改进。

## 3. 非负无表示锥距离与有序表示：通过

对任一 reflection-closed finite J⊂I，$C_N(J)=\{z\ge0:z_n z_{N-n}=0\}$ 为闭集（非凸锥）。每个非中央无序配对 {i,N−i} 的可行集合是两条非负轴的并，最近距离平方恰
$$
(b_i^-)²+(b_{N-i}^-)²+\min((b_i^+)²,(b_{N-i}^+)²).
$$
中央 i=N/2 若在 J，必须为0，代价 $b_i²$；此规则对任意正负输入均精确。全距离 D(b) 平方逐对可分，故无需非凸数值优化。到闭集的距离（非空）由三角不等式 1-Lipschitz，得 $D(v_y)\ge[D(b)-\varepsilon_{RR}]_+$。对任何非负 x，
$$
R_x=2\sum_{i<N/2}x_i x_{N-i}+x_{N/2}²
\ge2D(x)^2-x_{N/2}²\ge D(x)^2.
$$
若中心权为0，可用2倍因子，两个相同正坐标达到最紧常数；中心若真素数则其 p+p 已是表示。也可改 weighted distance D_*，非中央每坐标权2、中央权1，得 $R_x\ge D_*(x)^2$ 且 weighted error≤√2ε，不把中心误乘2。

固定 n+m=N 时 $e^{-yn}e^{-ym}=e^{-yN}$，精确。因此 RR 证书为
$$
R_v(N)\ge e^{yN}[D(b)-\delta_{RR}/(\sqrt2a)]_+^2,
$$
中心为零可乘2；用 RR 时仍为全 I R_v 的下界。如果 $D(b)>\delta_{RR}/(\sqrt2a)$，此 N 的真素数表示存在。输入误差 δ 与 b 的距离是需要实际独立核验的两项；并未知道所有 N 都通过。对 exact target residual 另减 G* 即得同样的真实 signed lower bound。

**旧 Gamma 归约需保留指数间隔。** 原 conditional (15) 有截断、主弧误差 $O(N^{5/6+\sigma+o(1)})$ 等，严格素数幂误差 $O(\sqrt N\log²N)$。若证书给 $R_v\ge N^{5/6+\delta}$ 且 δ 严格大于主误差超 5/6 的指数，则只能直接推出 $Z_m+N\mathfrak S(N)\ge(1-o(1))N^{5/6+\delta}$；要字面满足系数1的同 δ 阈值，可改用较小固定 δ'（仍大于误差超指数）或认证 $R_v\ge2N^{5/6+\delta}$。不得把 exact G* 的意义混成原 (15) 误差被消除，也不能消掉其 RH/GRH 条件。此为原稿表达应注明的精度修复。

## 4. 真实尺度与 RR 精度：通过

无条件 Goldbach 上界筛给 $R_v\ll G$。若某正正对一端≤$N/\log^K N$，总加权≤$O(N/\log^{K-2}N)$（固定 K≥4，每个小整数唯一反射）。其余两真素数 log 权之比 $1+O_K(\ell/\log N)$，故 $\min(v_i²,v_j²)=v_iv_j(1+O(\ell/\log N))$，中心项的双计误差 O(log²N)。于是
$$
2D(v)^2=R_v+O(G\ell/\log N).
$$
限制 RR 去掉一端≤B 的真 prime pair（至多 $B\log²N$），同一误差吸收。若 y=1/N，加权后精确乘积虽是 e^-1，但两坐标权比可改变常数，只有 $e^{-2}D(v)^2\le D(v_y)^2\le D(v)^2$；因此不能说 2D(v_y)^2 与 e^-1 R_v 有小相对误差。若实际 R_v 在 G 级，则 D(v_y) 在 √G 级；这只是对未知 R_v 的条件关系，非调用 HL 得正性！此时证书容许 odd-power error $o(\sqrt G)$；若实际只有孤立 prime pair，距离仅 logN 量级。与全局 Cauchy 在 N 级 margin 需要 $o(\sqrt{N/\log N})$ 的 perturbation 精度相比，确有量级改善，但都不是统一的 positivity guarantee。

RR 上 $\sum v(n)^2\sim W\log N$：n≥N/log^K N 时 log n=log N−O_K(ℓ)，其余加权总≤N/log^{K-1}N=o(u_BG)$，W∼u_BG。Q=c_B=1/u_B 于 RR，故
$$
\sum_{\mathcal R}E^2=\sum v^2-2c_BW+c_B^2C
=(1+o(1))u_BG\log N
$$
（后两项 G 级，$u_B\log N\asymp\ell²\to\infty$）。Exact Q* 同样；指数权保持同阶。odd RR Fourier data 能量精确 $2a²\sum_\mathcal R r_y²\asymp G\ell²$。所以 δ=o(√G) 是这一 RR 数据相对于自身 L² norm 的 o(1/ℓ) 精度；若每个 ±coeff 的 absolute error 一致 o(1/u_B)，因 C∼u_B²G，立即可得此 δ。尚无真实 ζ 估计能达标，不能把目标精度当作已知。

粗权 Q 在 RR 的 cone distance **精确** $D(Q)^2=(C+1_{N/2\in\mathcal R})/(2u_B²)=(1/2+o(1))G$（若原稿“≈G”为同阶则无误，若意指渐近等价需更正为 G/2）；而 RR ordinary residual norm $\asymp\sqrt G\,\ell$，故把 Q 当真值直接运行证书确实不够。

## 5. Mellin/Gamma 输入的真实条件：通过

$z=y-i\alpha,\ \Re z>0$，利用 Möbius 在幂次数上反演
$$
V(s)=\sum_{k\ge1}\mu(k)(-\zeta'/\zeta)(ks),\qquad
A_Q(s)=u_B^{-1}[\zeta(s)\prod_{p\le B}(1-p^{-s})-1],\quad \Re s>1.
$$
前式绝对级数，按 prime 幂 exponent 的 $\sum_{k\mid m}\mu(k)$ 提取 m=1；后式 -1 正确去 n=1。s=1 两简单极点 residue=1；Q 的有限 Euler 乘积与 ζ 在非平凡零点解析且不产生抵销 Λ 对应 pole 的项。不能据此把整个 Q Euler 乘积在左线估为小，亦不能不加论证直接移线整个 V(s) 的多重 ks。稿采用已核过 Λ 的 Mellin（第09报告），移到 $\Re s=-1/2$，保留主留数、非平凡零点、s=0 Γ 的常数及该线余积分，再减严格 prime powers 与已知 Q 指数和；有限 Q* 则减其多项式。这是正确路线。可在整个正轴 v 上做 Mellin，再读取 RR 所需有限系数；有限截断的信号若要直接套 Mellin 需另处理截断尾，此处无必要。

Stirling 统一 $0<\beta<1$、$|\gamma|$ 大，$|\Gamma(\beta+i\gamma)z^{-(\beta+i\gamma)}|\ll N|\gamma|^{1/2}\exp[-(\pi/2-|\arg z|)|\gamma|]$，因为 $|z|\ge1/N$ 且 $\alpha\in[-\pi,\pi],y=1/N$。角差 $\kappa\gg1/N$，零点每单位高度（含重数）$O(\log(2+m))$；所以尾界 $N\sum_{m\ge H}m^{1/2}\log(2+m)e^{-cm/N}$. 取 H=C_A N logN 确可取得任意 N^-A 尾误差。无需 RH，但须完整高达该高度的实际零点 β,γ（或有实质覆盖的 certified 替代分析），还须余积分准确估计；不能使用当前少量低零点数据宣称已达到所需 δ。

## 6. 同局部 joint-class 数据的合成对抗例：通过（范围需保持诚实）

基础 $\bar v$ 删 I 中 p≤√N 的真素数但保留2；N大偶数，2 的反射 N−2 不可能为另一真素数，故不会阻碍将全部正正对搬进 RR 的操作，不必额外删 N−2（若写明删去亦仅删除原本0坐标）。所有其余非零权 log p∈[.5 logN,logN]，对应 p>B 为 rough。删改平方范数 $O(\sqrt N\log²N)=o(G)$，对增长受控的 h(a(n)) 或 h(a(N−n)) 线性测试变化 $N^{1/2+o(1)}$。在 RR 余占据 P 个，$\bar W=W+O(\sqrt N\log N)\sim u_BG$，故 $P\asymp u_BG/\log N$, $C/P\asymp u_B\log N\asymp\ell²\to\infty$。若排除小端≤√N 的 RR 池位置，最多2√N 个，远少于 C（C≥const·Nℓ⁴/log²N），也远少于 P。

第一 synthetic v−：由真实上界 sieve $R_v\ll G$ 和每个 $\bar v$ 非锚正权≥.5logN，所有正正 pair（含中央若有）的数目 O(G/log²N)；皆 RR。每对搬一个权（中央搬其唯一权），分别移入完全空的 reflection pair 的一侧，且一对只使用一个新位置。空对≥(C−1)/2−P，远大于所需，锚2不动，其余外部点原样；故 R_{v-}=0 恰好。第二 synthetic v+：从 v− 的不同 RR 占据对取 2K 权，K=⌊c0 G/log²N⌋ 固定足够小 c0>0；因为 P/K∼u_B log N→∞，有足够点；把权移到 K 个预先完全空、不涉及旧位置、非中央的 pair，两端各赋迁入一个权。新出现正正 pair 恰 K，故 $R_{v+}\asymp G$（每乘积 [.25log²N,log²N]，有序计2）。中心始终不额外使用。

所有搬迁源/目的都在**同一真实 joint rough-class** a(n)=a(N−n)=1，迁入权值保持原数值 log p，不冒称对应新的真素数，也不要求等于新索引的 log。故二者每一个 joint class 的取值多重集精确相同，所有 h(a(n)) 或 h(a(N−n)) 的普通/反射线性测试、ordinary 平方范数、ordinary local projection 与 ordinary residual 平方范数、W,C,G* 精确相同。**反射 odd/even 能量并不相同**，因为 signed reflection 已被改变；稿“残差能量相同”须限定 ordinary $\ell²$，绝不能说保留全部有号反射及非线性 prime-specific 数据。这是人工序列之间的信息不足结论，与真实 v 的原始数据仅差所述小删/搬成本，而非对真实 Goldbach 的反例。

v+/v− 差恰在 2K source 与 2K target 的 O(K) disjoint 坐标，权≥.5logN；在 y=1/N 指数权 bounded constants，故 $\|E_y^+-E_y^-\|_2\asymp\sqrt G$（Q或Q* 两序列相同抵消）。差只奇频且发生于 RR，anchor 共用，精确 odd power 公式复得 $\|\Pi_{\rm odd}(C_+-C_-)\|_2=\sqrt2a\,\|E_y^+-E_y^-\|_2\asymp\sqrt G$。两者到真实 v 的差至多 O(√G)（移权数目 O(G/log²N)，删小素数成本 o(G)），共享同一非负功率近似 $(C_++C_-)/2$，其 odd L² 误差是 Θ(√G)；**不声称 even/full power 的误差同阶**。完全精确 odd spectrum 有唯一锚可恢复序列，因此这绝非 exact nonidentifiability，只是 coarse-scale odd data 加全部 local linear/class 数据无法担保有 pair 的结论。构造对足够大每个偶 N 适用，仅用真实 Goldbach 上界，不要求原始 R_v 正。

## 7. Majority 门槛：通过，条件不可外推

RR 反射 involution 若真素数顶点集合 P 的数目 >C/2，则 $P\cap J P\ne\emptyset$，即有真实 prime pair（中央亦可）。因为每权≤log N，$W>(C/2)\log N$ 足以推出 |P|>C/2。若 $W\ge(1/2+\delta)C\log N$ 固定 δ>0，则交集至少2δ C，得相应多个有序 pair，所有 RR prime>B。这是直接的真实可检验权阈值，不调用 HL。subpower B 下 $W/(C\log N)\sim 1/(u_B\log N)\sim e^\gamma/\ell²\to0$，自身无法提供门槛。若**仅作启发假设** fixed-power B=N^θ 仍套当前已证的 subpower 公式，会预测密度 e^γθ，阈值 θ>e^-γ/2≈0.28073；这个外推未经证明且一般 rough count 存在 Buchstab 修正（RR 两端更须另算），Bonferroni 模数 B^{O(ℓ)} 不再 subpower。对 prime–rough 的一维 BV linear sieve 层深 $s\simeq1/(2\theta)$，θ超过此候选阈值时 s<2，从标准线性筛不再给正的下界。这只是解释旧技术边界而非断言所有 sieve 途径不可能；不能把未证明的 fixed-power 模型当作 Goldbach 证明。真实 W,C 可任何 B 直接计算，精确 majority 条件仍真，但要证明所有 N 条件成立正是真实未知统计问题。

## 8. 最终结论

真实奇滞后读出公式、点态锥距离，以及面向实际 RR 数据的误差门槛均正确，给定经认证 δ 时可做严格的逐点真素数配对证书。这种非凸配对距离改进是数学上有用的，但尚未建立足够精确的真实 Γ/ζ odd 数据，更未获得统一的正距离下界。明确可检验余量 ≠ 已证余量。此前真实 Q 投影与局部主项消去乃正向分析，合成例只证明粗精度和所保留信息不足。无 RH/GRH 假作已证，无发表优先权主张。至此封存。

