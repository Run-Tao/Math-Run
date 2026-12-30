# C3-01｜原论文核对、Weil 完备化与有理斜条带计数

日期：2026-12-30。状态：**已完整推导的局部改进；尚未突破全局 7/20**。不声称文献优先权。

源：[Heath-Brown, 2007，原发表页](https://hrj.episciences.org/156)，[作者上传的论文全文](https://www.researchgate.net/publication/242087001_Carmichael_number_with_three_prime_factors)。[Nagaraj 2025](https://www.sciencedirect.com/science/article/abs/pii/S0022314X24001756) 仍明确列 7/20 为已知最优渐近指数；未发现更优的已发表全局界。Weil–Estermann 经典任意模 Kloosterman 界见 Iwaniec–Kowalski, *Analytic Number Theory*, Cor. 11.12；也可对照 [近期研究中所用经典公式 (1.4)](https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/jlms.70291)。

## 1. 原始归约和两处代数勘误

设 A≤B≤C，a∼A,b∼B,c∼C,m∼M,k∼K；正整数 a,b,c 两两互素且
\[
m(ab+ac+bc)+a+b+c=abck,\quad M^3ABC\le x,\quad K\ll M/A.
\]
Korselt 判据给出这条必要条件。反之，若 am+1,bm+1,cm+1 为相异素数，该条件也充分；不把丢番图方程的所有解称为 Carmichael 数。

令 s=b+c, f=bc, p=am+1, h=ak-m，则
\[
hbc=p(b+c)+a,\qquad (hb-p)(hc-p)=p^2+ha. \tag{1}
\]
另外直接展开可得
\[
\{abk-1-(a+b)m\}\{(a+b)c+ab\}=a^2b^2k+a^2+b^2+ab. \tag{2}
\]
式 (1) 的符号不是减号；例如 561=3·11·17 对应 (a,b,c,m,k)=(1,5,8,2,3)，h=1，左边 (5−3)(8−3)=10=9+1；减号给 8。式 (2) 同样可用这个真例核验：左边为 106，最后一项为 ab 而不是 abk。正 RHS 保证普通除数界合法，无零分支。无论原文显示/转录怎样，后续都用直接展开所得恒等式。

HB 的 (6),(10) 给出 Nbox≪ε x^ε min(BM,M²A/B)。**注意原发表文献 (11) 的最后一项是 A²(BC)^{1/2}，不是 A^{3/2}(BC)^{1/2}。** 本地初稿及 LP 文件将后一项输入了 LP，因此它的精确分数对所输入 LP 正确，却不能直接作为 HB 原文的第三分支复现。下面独立证明改进后的 T3b 才能合法使用。

写 (α,β,γ,μ)=(log_x A,log_x B,log_x C,log_x M)。原两条可能支配的误差指数 .5α+β+γ 及 2α+.5(β+γ)，在同一唯一瓶颈 (1/10,3/20,3/20,1/5) 都等于 7/20。第一条的正对偶权 (11/20,1/4,1/5)，第二条 (3/4,3/20,1/10)，相应 β≤γ 权 3/20 和 3/10；因此未修正的证明仅改第一条不足以降低全局指数。

## 2. 无条件局部改进：第三分支的 A² 改为 A^{3/2}

**命题。** 对同一 dyadic box，不改变 HB 的基本必要条件，
\[
N_{\rm box}\ll_\varepsilon x^\varepsilon\{MA+A^{1/2}BC+A^{3/2}(BC)^{1/2}\}. \tag{3}
\]
这不是全局纪录，因为中间平方根对角项保持不变。证明取经典 Weil–Estermann bound，并平均 a_1,a_2 的最大公因数。

### 2.1 Poisson 与原始二阶矩

F=BC，H=F/M。由核心同余 m≡−\overline{a}−\overline{b+c} mod bc。高斯正上包、Poisson 求和以及把 b,c 合为 f=bc（每个 f 至多 τ(f) 种分解）可按 HB §11–16 推出
\[
N_{\rm box}\ll_\varepsilon x^\varepsilon\left(MA+\frac{M}{F}\sqrt{S_1 S_2}\right)
\]
其中 S_1≪FH，
\[
S_2=\sum_{F<f\le4F}\sum_{n\ge1} w(n)
 \left|\sum_{\substack{A<a\le2A\\(a,f)=1}} e_f(-n\overline a)\right|^2,\quad
w(n)=e^{-c(n/H)^2}.
\]
c>0 为固定常数，e_q(t)=exp(2πit/q)。n=0 的原项是 O(MA)，所有负频率可共轭处理。若 H<1，上述 Gaussian 总和仍≪H；不要求 H≥1。

展开 S_2，枚举 a_1,a_2。对角 a_1=a_2 本身至多 O(A F H)。

### 2.2 非对角：先互反，再完成不到一个周期的尾巴

令 g=a_1a_2∼A²，d=a_1−a_2≠0，r=nd。互反律把 f 上的相位转为 e_g(r\overline f)e(δ/f)，其中 |δ|≪n/A。符号更换不影响下列界。对 f 区间的任何前缀，完整 g 周期贡献至多 (F/g)·(r,g)，剩余不足一周期的区间以 DFT 补全：零频项≤(r,g)，非零频的 Fourier 权绝对和 O(log(2g))。经典
\[
|S(r,v;g)|\le \tau(g)g^{1/2}(r,v,g)^{1/2}
\]
给出剩余项 ≪ε g^{1/2+ε}(r,g)^{1/2}，零频也在此界内。于是经 partial summation，
\[
|S_3(a_1,a_2;n)|\ll_\varepsilon
 x^\varepsilon\left(1+\frac{n}{AF}\right)
 \left\{\frac F{A^2}(g,nd)+A(g,nd)^{1/2}\right\}. \tag{4}
\]
这里只对未完成周期使用 Weil；若直接对整个长 f 区间使用不完全和的单周期界是错误的。因 a_1,a_2≤2A，g∼A²，且 F≥A²，完整周期次数确实为 O(F/A²)。这一点即使 H 很小亦成立。

### 2.3 关键平均，不用最坏 gcd

设 d_0=(a_1,a_2)。写 a_1=d_0 u,a_2=d_0 v,(u,v)=1，则
\[
(g,a_1-a_2)=d_0\,(d_0,u-v)\le d_0^2,\qquad
(g,nd)\le (g,n)(g,d).
\]
对 j∈{1/2,1}，由 (g,n)^j≤Σ_{e|g,e|n}e^j 及 Gaussian 求和，
\[
\sum_{n\ge1}(g,n)^j w(n)(1+n/(AF))
\ll H(1+H/(AF))\sum_{e|g}e^{j-1}
\ll_\varepsilon H x^\varepsilon.
\]
其中对每个 e，Σ_{s≥1}w(es)≪H/e，Σ_{s≥1} es w(es)≪H²/e，两个估计对 H/e≤1 也由高斯尾成立；H/(AF)=1/(AM)≤1。

跨 a 对求和：
\[
\sum_{a_1\ne a_2} (g,d)^{1/2}\ll
\sum_{d_0\le 2A} d_0 (A/d_0)^2 \ll A^2\log(2A),
\quad
\sum_{a_1\ne a_2}(g,d)\ll
\sum_{d_0\le2A}d_0^2 (A/d_0)^2\ll A^3.
\]
区间内的倍数个数≤2A/d_0，零或单个倍数不造成额外误差。换序及三角上界合法，所有 n 加权和绝对收敛。代入 (4)：
\[
S_2 \ll_\varepsilon x^\varepsilon\big\{AFH+(F/A^2)HA^3+AH A^2\big\}
 \ll_\varepsilon x^\varepsilon(AF^2/M+A^3F/M).
\]
最后用 Cauchy 和 S_1≪F²/M，即得 (3)。

**含义：** 本地初稿的 A^{3/2}sqrt(BC) 不是原文公式，但是经本引理可成立。故其 11/32 LP 第三分支现在有真正的解析输入。它所用对偶权及顶点经实际 LP 文件精确算术运行确认；与 7/20 仍相差 1/160。

## 3. 独立新结构：有理条带计数，无需指数和

给定正整数 u,v，令整数偏差 D=vc-ub；若 u,v≤x^O(1)，并将 D 限在某个含至多 J 个整数的集合，则
\[
N_{\rm strip}\ll_\varepsilon x^\varepsilon AKJ\ll_\varepsilon x^\varepsilon MJ. \tag{5}
\]
这里 u,v 固定；可随后由 union bound 对有限个 u,v 相加。特别 b,c 的绝对差在 1≤c−b≤B x^{−δ} 的部分有 Oε(x^ε MB x^{−δ}) 个解，忽略 J<1 的空集例外。证明连素性条件都不需要。

由核心方程令 t=a²k+1，得到
\[
h(f+as)=ts+a,\quad f=bc,\ s=b+c. \tag{6}
\]
固定 a,k,u,v,D。以 b 为变量，c=(ub+D)/v，于是
\[
v(f+as)=P(b):=ub^2+[D+a(u+v)]b+aD,\qquad
v(ts+a)=L(b):=t(u+v)b+tD+av.
\]
因此 P(b)>0 且 P(b)|L(b)。设 E=t(u+v)>0,F_0=tD+av；以 B_0 为抽象变量，线性 L(B_0)=E B_0+F_0，故 P(b) 必整除常数
\[
R=E^2P(-F_0/E)=uF_0^2-[D+a(u+v)]E F_0+aDE^2.
\]
证明 R≠0：取实数 b_0=-F_0/E,c_0=(ub_0+D)/v，则 b_0+c_0=-a/t；由实数不等式 b_0c_0≤(b_0+c_0)^2/4，
\[
P(b_0)/v=b_0c_0+a(b_0+c_0)
 \le a^2/(4t^2)-a^2/t<0
\]
因为 t≥1。于是 R 为非零整数且 |R|=x^{O(1)}。每个 a,k,D 固定时，P(b) 是 |R| 的正因子；每个因子最多产生两个 b。随后 c、h（由 (6)）、m=ak−h 都唯一。故 (5)。

对于 u=v=1，亦可直接以 s=b+c 得 (s²+4as−D²)|4(ts+a)，相应非零因子常数为 a²−4a²t−D²t²；上述一般 P(b) 证明消除了各种 4 因子细节。

**工具化含义：** 极值箱可以先删掉任意一批足够窄的有理斜条带；对 u,v≤x^ρ 及 |vc−ub|≤B x^−τ 的并集，最多 Oε(x^ε MB x^{2ρ−τ})（若 Bx^−τ≥1），τ>2ρ 时确有幂次节省。Dirichlet 的一般近逼仅提供 τ≈ρ，不能由此覆盖所有 (b,c)。这一结果不宣称多数样本必在条带内，也不宣称新的全局纪录。后续可把这些严格稀薄的近有理区域从有符号相位估计中分离。

## 4. 下一步：必须去掉什么

由 (3) 和本地已验证的 LP，唯一仍达 7/20 的项确为 A^{1/2}BC。两条其余上界已严格低于 7/20。用严格正对偶权可定量集中：若 volume 亏损、γ−β 或任一三条 bound slack 超过固定正量，则指数已低；余下仅需在极值点的固定小邻域求幂次节省。其自然尺度 A=x^.10,B=C=x^.15,M=x^.20, H=BC/M=x^.10。

在该箱 Poisson 后完整的符号
\[
\frac{M}{F}\sum_{a,b,c}\sum_{n\ne0} e_{bc}(-n(\overline{b+c}+\bar a))e^{-(\pi nM/(bc))^2}
\]
不能在每个 b,c,n 上先取绝对值。按 a 的互反律以及 s=b+c（bc≡−b² mod s），相位模 1 精确为
\[
n\overline{bc}^{(a)}/a-n(\bar b^{(s)})^2/s
 -n\{1/(abc)+1/(sbc)\}.
\]
使用 (a,bc)=1 与 (s,bc)=1，不需要假设 (a,s)=1；符号应按上述公式保留。余项在自然频率 n≤H·log x 上远小于 1。这里比只保留 e_{bc}(-n\bar a) 多一个真实的 b,c 相位；仅用绝对值/Cauchy 的对角不能自动被消去。另一个方向是利用完整 Korselt 模 a 的条件，而非只使用 bc 模。

**最小剩余引理（充分条件）：** 在上述固定邻域，对真实符号和取得任意固定幂次的上界节省，或在 BM / M²A/B 任一真正计数界取得局部幂次节省，则通过 compactness 与严格对偶权可得全局指数 <7/20。尚未证明该节省。下一轮需查阅现代 bilinear/trilinear Kloosterman-fraction 定理的全部参数及其非分离权适用性，不可仅凭 Weil 或随机相位假设宣布突破。
