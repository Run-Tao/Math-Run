# Chen 型定量下界的真实混合支障碍，与同一筛权的奇偶升级
2026-12-29 · B线新轮。三项独立成果：真实混合项已在正密度目标饱和Chen常数；保留原Wu/Li筛权的带符号缺口；一个具有真实半素数因子及粗糙性但不冒称真prime的标签反例。本稿未证明强哥德巴赫。 

## 1. 归一化与真分支
用 $\mathfrak S(N)=2 C(N)$ 为标准 Goldbach 奇异级数，$C(N)$ 为 Chen、Wu、Li 采用的不含前置2的因子。令
\[
H_N=\mathfrak S(N)\frac N{\log^2 N},\qquad
M_\kappa(N)=\#\{p \text{ 真素数}:\ N-p=rs,\ r,s\text{ 真素数},\ \min(r,s)>N^\kappa\}.
\]
只计 prime 首端的一种方向；两个半素因子不排序重复计数；允许平方。$r(N)$ 指有序真 prime+prime 计数。Li 2026 正式刊发的 Thm 1.1（[期刊原文](https://imar.ro/journals/Mathematical_Reports/Pdfs/2026/1_2/3.pdf)，[arXiv:2405.05727v4](https://arxiv.org/html/2405.05727v4) 式(3)）是
\[
D_{1,2}(N)\ge1.9728\,C(N)N/\log^2N=0.9864 H_N.
\]
并不是 $1.9728H_N$。它是**全局** prime+at-most-two-primes 的总质量，没有证明上一轮需要的粗糙阈值 $N^\alpha>\sqrt[3]N$ 上的局部质量。该证明的初始筛参数约 $1/11.49,1/6.18$。

上一轮对任何 $z>N^{1/3}$ 的反射粗糙交集精确拆分：令 G 是真 PP 有序计数，M 是 P 首端-P2 另一端混合计数（一个方向），D 是双 P2 有序计数，中央若存在按真实坐标计一次。候选总数 $C_{\rm cand}=G+2M+D$，prime 首端边际 $J=G+M$。平方 P2 单独取 Liouville 偶号（并入 M,D），不错误使用 $\mu(p^2)$。在粗糙区乘积奇偶 $\lambda=(-1)^{\Omega}$，分别有 $\sum_A\lambda=D-G,\ \sum_A\lambda(n)\lambda(N-n)=G-2M+D$。因此 $G=2J+D-C_{\rm cand}$。只有 J 的正下界不能令此式为正。

## 2. 真实、无条件的正密度混合分支定理
固定 $0<\kappa<1/2$，设 $L_\kappa=\log((1-\kappa)/\kappa)$。则
\[
\sum_{\substack{X<N\le2X\\N\ {\rm even}}} M_\kappa(N)
\sim \tfrac32 L_\kappa X^2/\log^2X .
\tag{2.1}
\]
且每个充分大的倍增区间中，对任何固定 $c<L_\kappa$，满足 $M_\kappa(N)>cH_N$ 的偶数有 $\gg_{\kappa,c}X$ 个。
证明完全使用真实素数，不要求任何 prime-pair 预测。

**宏观半素数密度。** 对任意固定 $v,b>0$，最小素因子 $>bX^\kappa$ 的半素数≤vX之计数为
\[
\sum_{bX^\kappa<r\le\sqrt{vX}}
\{\pi(vX/r)-\pi(r^-)\}
\sim \frac{vX}{\log X}L_\kappa .
\]
下限项总 $O(X/\log^2X)$。对上限项用 PNT 一致于 $\frac{vX}{r}\ge\sqrt{vX}$ 的参数，偏和把素因子 r 的和变为
$vX\int_{bX^\kappa}^{\sqrt{vX}}du/(u\log u\log(vX/u))$，换变量 $\log u/\log X$ 即得。固定小区间由累计式相减得到。交换所有真实 p,m 的和：宏观二维区域 $u,v>0,1<u+v\le2$ 的面积为3/2；先限两端≥εX，用矩形近似与两种密度（prime 为 $1/\log X$）求计数，再放宽 ε→0。小端遗漏 $O(\varepsilon X^2/\log^2X)$，动态阈 $N^\kappa$ 在 $X^\kappa$ 与 $(2X)^\kappa$ 之间，二者上面的主项相同。所有非平凡端点皆奇，所以自动计入偶 N。得到(2.1)。

**奇异级数的均值与平方均值。** 设 $C_2^*=\prod_{p>2}(1-1/(p-1)^2)$。偶数 N=2m 时
\[
\mathfrak S(2m)=2C_2^*\sum_{\substack{d|m\\d\ {\rm odd,squarefree}}}h(d),
\quad h(p)=1/(p-2).
\]
正项积 $\sum h(d)/d=\prod_{p>2}(1+1/[p(p-2)])=(C_2^*)^{-1}$ 收敛。逐 d 平均、用 $\lfloor Y/d\rfloor/Y\le1/d$ 支配收敛得到 $\sum_{m\le Y}\mathfrak S(2m)\sim2Y$，偏和给 $\sum_{X<N\le2X,\ N even}H_N\sim3X^2/(2\log^2X)$。平方同法用 $h_2(p)=(1+1/(p-2))^2-1=O(1/p)$，$\sum h_2(d)/d<\infty$，故 $\sum_{N\sim X}\mathfrak S(N)^2\ll X$。

**统一实际混合上筛。** 写 m=rq，r 为小素因子，$N^\kappa<r\le\sqrt N$。先删首素数 p≤w，最多w个（每个仅一反端），其中 $w=N^{\kappa/1000}\ll r$。q 与 N−rq 同时无 ≤w 素因子：按 CRT，每个小素数 ℓ 的禁余类为0、$Nr^{-1}\bmod\ell$，故与 N 的通常二维密度相同，约束数 $\nu_N(\ell)\le2$。固定 r 以 q≤N/r 的区间、水平 $D=(N/r)^{1/2}$，使用标准二维上筛基本引理（Ford Thm3.6）；$\sum_{d\le D}\nu_N(d)\ll D\log D$，远小于主项 $O(\mathfrak S(N)(N/r)/\log^2N)$。含积因子的 Mertens 计算同前轮筛法报告；w 与 D 选择比实际粗糙阈保守。对 r 求和，素数倒数和 $O_\kappa(1)$，故
$M_\kappa(N)\le K_\kappa H_N$（K_\kappa 固定，未计算数值）。
令 $\mathcal H=\{N:M_\kappa(N)>c H_N\}$。由(2.1)及均值，
$\sum_{\mathcal H} M_\kappa \ge\sum (M_\kappa-cH_N)\gg X^2/\log^2X$，故 $\sum_{\mathcal H}\mathfrak S(N)\gg X$。与上面的平方均值 Cauchy 即得 $|\mathcal H|\gg X$；甚至可写下依赖K和平方均值常数的正下界。这些是加权平均/正密度，而非逐点主项。

取 $\kappa=1/4$，$L_\kappa=\log3\approx1.0986>0.9864$，甚至大于HL真计数归一化1。因此正密度**真实目标**中，仅真实混合分支（最小因子都>N^1/4）已超过公布的 Chen 质量下界。将来即使 Chen 总常数涨到HL的1，仅凭该总质量也不能算作证明更近；若想直接以统一“混合分支小于陈常数”的上界扣除全部半素数，所需断言事实上是**假的**。不是说这些目标没有真 prime+prime，而是已知陈下界在这些目标对此没有强制信息。注意本节 κ=1/4 与上轮 α>1/3 的粗糙几何条件不同。

## 3. 保留真正 Chen 乘法权的升级，而非用想象的权
Wu [arXiv:0709.3764](https://arxiv.org/pdf/0709.3764) §2 Lemma2.1 式(2.1) 点权有简单解释。固定 $0<\kappa<\sigma\le1/3$，对平方自由 n≥2、$(n,N)=1$ 且所有素因子≥$N^\kappa$，设其升序因子 $p_1<\cdots<p_k$，a 为其中 $p_i<N^\sigma$ 的个数；若不足两个因子，令 b=0，否则 $b=\mathbf1_{p_1p_2^2<N}$。定义
\[
w_{\kappa,\sigma}(n)=2-a-2\mathbf1_{a=0}b-\mathbf1_{a=1}b+(a-2)_+ .
\]
对不符合粗糙/平方自由/互素条件者置0，n=1也置0。
与 Wu 的四个筛项逐点相符：S1 数 a；S2 对应 a=0且 b=1，S3对应 a=1且 b=1；其筛掉 $p_2$ 以下除 $p_1$ 的素因子，故两个因子只能是真前两小；S4同样固定前两小，第三因子可从剩余 a−2 个小于 $N^\sigma$ 的因子中择任一个，因此是 $(a-2)_+$，不是 $\binom a3$。对于 k≥3，若 a=0/1，严格 $p_1p_2^2<n<N$ 使 b=1，w=0；若 a≥2，直接相消至0。对 k=1/2，w∈[0,2]。较大素数 $n\ge N^\sigma$ 有 w=2。这里排除项损失可控：原筛中出现且有重复因子者在粗糙范围必有平方因子≥$N^\kappa$，其计数≤$N\sum_{j\ge N^\kappa}j^{-2}=O(N^{1-\kappa})$；所有系数有界于只取固定个大因子的组合数（常数依 κ）。$(n,N)>1$ 且 n=N−p、p 为 prime 时只有 p|N，$O(\log N)$。

取 Li 的 $\kappa_1=1/11.49=100/1149,\ \kappa_2=1/6.18=50/309$，$\sigma_1=1/3,\ \sigma_2=1/2-3\kappa_1=183/766$，定义
\[
W(n)=w_{\kappa_1,\sigma_1}(n)+w_{\kappa_2,\sigma_2}(n).
\]
这里不能仅从 D 的总下界推知 W 下界；需核对**原加权筛本身**。Wu Lemma2.2 证明的(2.3)起可直接从第二个 w 的 S1..S4 展开、丢掉非负 S4 项，再由 Buchstab 同样重排到(2.4)；第一个 w 的展开中，σ1=1/3使 S2 范围为空，正对应(2.5)右侧。加起来沿(2.6)及 $\Delta_2$ 的非负部分舍弃/四重筛界，给 \(\sum_{p<N}W(N-p)\) 不小于 Lemma2.2 的原 RHS，减上述排除损失。Li Lemma3.1 明确把 κ 参数代入 Wu Lemma2.2，只进一步细分若干域；Li §4 最后给该 RHS≥$7.8912 C(N)N/\log^2N$。引用其已发表的解析估计（这里没有独立重审所有分布结果及数值积分），于是
\[
U_W(N):=\sum_{p<N,\ p\ {\rm prime}} W(N-p)
\ge (7.8912-o(1))C(N)N/\log^2N.
\tag{3.1}
\]
 
真正保留同一算术权的带符号缺口是
\[
L_W(N)=\sum_{p<N,\ p\ {\rm prime}}W(N-p)\lambda(N-p),\qquad
U_W(N)-L_W(N)=8r(N)+O(N^{1/3}).
\tag{3.2}
\]
因为 W 只支持平方自由 P/P2，distinct P2 的 $\lambda=+1$ 恰消去，而 prime 的 $\lambda=-1$，且 n≥$N^{1/3}$ 时 W=4。小prime端数≤N^1/3，gcd排除只$O(\log N)$，因此恒等式的误差只为该级；原筛重复因子剔除是(3.1)的误差，不要再次加入(3.2)。若能证固定 η>0 的逐目标
$L_W(N)\le(7.8912-\eta)C(N)N/\log^2N$，
则(3.1)-(3.2)给真 Goldbach。此要求的是**同一具体 Chen 权的带符号上界**，而不是所有整数 Liouville 相消；现有 BV 保证的是没有 λ 的算术级数计数，不能偷换成此项。若直接将对 d 的 prime AP计数加到小因子范围，规模为 $N/\log N$（$\sum_{r\in[N^\alpha,\sqrt N/\log^B N]}1/r$常数级），较需要的 $N/\log^2N$ 大一个 log，需要另一端的因子/奇偶信息。已知 Möbius-twisted EH 条件能推出 Goldbach（见末节），但并不是已证。

### 同一实际权的真实混合上量也足以饱和其下界
定义 $M_W(N)=\sum_{p\ {\rm prime},\ N-p\ {\rm distinct\ semiprime}}W(N-p)$。在宏观 n=rq≥εX、N∈[X,2X]，较大 q≥√(εX)>N^{1/3}$，且 $r q^2=n q>N$，所以每个 w 在该分支简化成
$\mathbf1_{r\ge N^\kappa}+\mathbf1_{r\ge N^\sigma}$（原两个 b 项皆0，小因子数0或1）。因此对宏观区间的真实混合 W 求和，使用第2节四个阈值，得到
\[
\sum_{\substack{X<N\le2X\\N\ {\rm even}}}M_W(N)
\sim \tfrac32 L_W^* X^2/\log^2X,\quad
L_W^*=\log(10.49)+\log2+\log(5.18)+\log(583/183)
=5.84707569\ldots .
\]
截断小 n 的代价同第2节（权≤4），平方 P2 排除总 $O(X^{3/2})$、gcd排除 $O(X\log X)$，均低阶。上界 $M_W\le4M_{\kappa_1}(N)$，故同一正密度证明表明：正密度实际目标的**具体 Chen 加权 mixed 部分**已超过 $4.5H_N$，甚至大于(3.1)的 $7.8912 C(N)N/\log^2N=3.9456H_N$。综上，不仅总计常数，连这一原始筛权的正下界本身也不能当作PP；确实需要(3.2)的有号信息。

## 4. 算术标签放松层的显式规模反例（不是伪造真素数）
只为排查“反射、粗糙性、乘法因子容量和Chen式边际”是否足以导出PP。以下占位端点**不要求真 prime**，不声称满足原 Chen 的真素数输入、所有AP信息等，完全不同于第2及3节的真实计数。

令 $z=N^{0.1}$。外侧选择真半素数 n=rq∈[N/5,2N/5]，其中 r prime、$N^{1/8}<r<N^{3/8}$，q prime，并要求反端 N−rq 只需 z-rough（不称真素数）。去掉 r|N 或 q|N 仅低阶损失，确保与 N 互素。r为唯一较小因子、所有 n 不重。
固定 r，令 $\mathcal L=N/r$，q 的区间 $[\mathcal L/5,2\mathcal L/5]$。对素数 q 避开 N−rq 的≤z素因子：对 ℓ≤z、ℓ∤N（此时 r>z 可逆）的单个非零余类，密度 $1/(\ell-1)$；ℓ|N 自动避开，因为 q 大 prime。线性筛乘积 $V(z)\sim e^{-\gamma}\mathfrak S(N)/\log z$：除 Mertens 积后，p=2贡献2；p∤N 的比值为 $1-1/(p-1)^2$，p|N 的比值为 p/(p−1)；N的大于z素因子遗漏影响 $o(1)$。BV 在尺度 \(\mathcal L\)、最大余类与端点上给 $D=\mathcal L^{1/2}/\log^B\mathcal L$ 的余项和 $\ll_A \mathcal L/\log^A\mathcal L$，与 r,N 无关；累加用 $\sum_{r}1/r=O(1)$。指数 t=log r/log N 在[1/8,3/8]，故 $s=\log D/\log z=(1-t)/0.2+o(1)\in[3.125-o,4.375+o]$。标准线性筛下函数在 $2\le s\le4$ 为 $2e^\gamma\log(s-1)/s$，单增，故 f(s)>.8（例如 s≥3.1）。均匀下筛再对 r 求和给≥
\[
\left(0.2\,e^{-\gamma}\frac{0.8}{0.1}
\int_{1/8}^{3/8}\frac{dt}{t(1-t)}+o(1)\right)H_N
=(1.289\ldots+o(1))H_N
\]
个彼此不同的真半素数、粗糙反端配对。可择取恰 $0.9864H_N$ 量级，给真半素数端其真因子标签，给另一端 P-like 标签；所有实际整数满足粗糙性、反射关系、因子互素及可证因子图上界，标签PP为0。但这是**弱标签图**，其反端未必 prime，不能用此冒称真实 Chen 反例。

还可在同个目标加真实双P2中心边：设 $T_X$ 为[.48X,.52X]内、较小prime因子∈[$X^{1/8},X^{1/4}$]的实际半素数，PNT 给 $|T_X|\sim .04\log(7/3)X/\log X$。所有有序和 N∈[.96X,1.04X]偶；删去共享因子边数最多 $2\max_d \deg(d)\,|T_X|\ll X^{7/8}X/\log X=o(X^2/\log^2X)$。因此在这一固定倍数区间，$\sum_N D_{T_X}(N)\gg X^2/\log^2X$；由 $\sum_N H_N\ll X^2/\log^2 X$，某个N有 $\gg H_N$ 个真双P2有序边，端点位置都在[.4615N,.5417N]。其所有因子大于 $N^{0.1}$，且与N互素。该N也具有上一段均匀外侧构造；外侧[.2N,.4N]/[.6N,.8N]与中心不相交。择取后，弱图同时具有Chen级混合标签、正比例真双P2边、实际乘积/rough/反射约束，却不需要任何PP标签。这个反例只针对放松后的聚合信息；真实 prime 条件/整个素数AP分布未被满足，不可据此反驳Chen定理。

## 5. 复核与真正边界
- 数值脚本为整数真筛、prime+semiprime 直接配对枚举和Wu简化点权对原S1..S4的逐点独立组合复核。以 X=10^4,3·10^4 的偶数倍增区间，分别5000、15000个目标：真实 $M_{1/4}/H$ 的合并归一化平均0.99454、0.98653（渐近目标 log3）；超过0.9864的目标2891、7886。真实W-mixed归一化平均5.18809、5.24081（渐近5.84708）；超过4.5的目标4500、14203。在额外6个N内，101092项点权比较一致，带符号整数差也一致。奇异级数积截断、对数边界用浮点，不是区间认证。此次云位重置未恢复Lean；附核心有限代数草案，**未声称编译**，可在恢复工具链后验证。
- 近邻文献：Wu 2007上引论文；Li 2026正式刊论文；[Huixi Li, On the connection between Goldbach and Elliott-Halberstam](https://arxiv.org/abs/2005.03811) 已讨论 Möbius-twisted EH 能打破奇偶障碍；[Murty–Vatwani, Twin primes and the parity problem](https://www.sciencedirect.com/science/article/pii/S0022314X17302135) 给出相邻机制。BV与线性筛条件可核查 [Tao, The linear sieve and Chen’s theorem](https://terrytao.wordpress.com/2015/01/29/254a-supplement-5-the-linear-sieve-and-chens-theorem-optional/)；二维上筛采用 [Ford, Sieve Methods, Thm3.6](https://ford126.web.illinois.edu/sieve2023.pdf)。这些工具不是本项目发明。本文新增的是对本项目的真实混合规模反证、实际Wu/Li权的带符号预算及标签约束的精确审查；未宣称全新筛法或超越现有研究结果。
- 下一条最小数学任务不是提高 Chen 总数常数，而是对(3.2)给一个在任意大偶数都有效的带符号上界，或者找到另一些独立于总质量的可证奇偶敏感信息。本轮没能证明该上界。


补充验证回执：host-checked.json 为宿主V8对同一 check.js 核心代码的已执行结果；云端 Node 已重新实际运行 check.js 并退出0，checked.json 的全部整数计数和归一化平均与独立宿主结果一致（理论 log3 的最后一位浮点差除外）。
