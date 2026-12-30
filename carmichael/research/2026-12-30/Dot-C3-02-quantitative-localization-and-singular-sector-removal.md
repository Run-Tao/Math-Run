# C3-02｜瓶颈箱的定量定位及奇异参数扇区幂次删除

日期：2026-12-30。状态：**严格归约与局部计数定理**，不是 7/20 的全局改进。和 [C3-01](Dot-C3-01-source-audit-Weil-and-rational-strips.md) 合用。不接触、覆盖本地另一研究者的源文件。

## 1. 精确的瓶颈稳定性，不止唯一极值点

C3-01 给出合法的三个第三界分支 MA、A^{3/2}(BC)^{1/2}、A^{1/2}BC，前两个分支分别不超过 1/3、11/32。故仅在最后分支讨论可行 box 计数指数 z。设
\[
v=1-\alpha-\beta-\gamma-3\mu,\quad d=\gamma-\beta,
\quad s_1=\beta+\mu-z,\quad s_2=2\mu+\alpha-\beta-z,\quad
s_3=\tfrac12\alpha+\beta+\gamma-z.
\]
均非负；dyadic 常数和 x^ε 只贡献可吸收的误差。精确恒等式是
\[
\delta:=\frac7{20}-z
=\frac7{20}v+\frac3{20}d+\frac{11}{20}s_1+\frac14s_2+\frac15s_3. \tag{7}
\]
由后三个 slack 方程解出
\[
\begin{aligned}
7\mu&=4z+5s_1+s_2+2d-2s_3,\\
7\beta&=3z+2s_1-s_2-2d+2s_3,\\
7\alpha&=2z-8s_1+4s_2-6d+6s_3,\quad \gamma=\beta+d.
\end{aligned}
\]
于是按 (7) 的正权分别最大化/最小化线性表达（每个 slack 的线性系数除以它在 δ 预算中的权重），有
\[
\begin{array}{ll}
.1-6\delta\le\alpha\le .1+4\delta,\quad&
.15-\tfrac73\delta\le\beta\le .15+\delta,\\
.15-\delta\le\gamma\le .15+\tfrac{13}3\delta,\quad&
.2-2\delta\le\mu\le .2+\tfrac43\delta.
\end{array} \tag{8}
\]
这同时给出唯一极值以及**显式**集中域。核心方程还给 \(k\asymp m/a\)，故 \(\kappa=\mu-\alpha+o(1)\)。例如若希望排除所有计数指数≥.34999 的箱，只需要在 δ≤10⁻⁵ 的微小指数邻域继续找新的局部幂次节省。不是一组有限数值箱等价于证明；这里是严格线性不等式。

## 2. 大公因子扇区可以用除数界直接删掉

a,b,c 两两互素，令 s=b+c, f=bc, h=ak−m。核心方程 modulo a 给 \(mf+s\equiv0\pmod a\)。由于 \((a,f)=1\)，恒等式
\[
\gcd(a,s)=\gcd(a,m)=\gcd(a,h),\qquad
\gcd(a,s)\mid\gcd(m,h). \tag{9}
\]
类似的循环身份适用于 b,c 与另两因子的和。

记 \(H_0\asymp MA/B\) 为 h 的上界（不是 Poisson cutoff F/M）。对 \((a,s)\ge R\) 的实际样本，HB 第二种计数的唯一改动是先限制 \((m,h)\ge R\)。直接
\[
\sum_{e\ge R}^{\min(2M,CH_0)} \lfloor2M/e\rfloor\lfloor CH_0/e\rfloor
\ll MH_0/R
\]
当 R≥2。每个固定 (m,h) 有 Oε(x^ε) 个参数 (a,k)（由 ak=m+h），每个 (m,h,a) 又有 Oε(x^ε) 个 (b,c)（由正因子恒等式 (1)）。于是
\[
N_{\gcd(a,b+c)\ge R}\ll_\varepsilon x^\varepsilon M^2 A/(BR). \tag{10}
\]
对 R=x^η 的子集，在 A^{1/2}BC 主分支用 (7) 原估计的第二界改进 η，得指数≤7/20−η/4；其余两分支保持原改进后的 ≤11/32，故全局异常子集指数≤max(11/32,7/20−η/4)。

## 3. 大平方因子扇区也是严格稀薄的

若一个正整数 n≤Y 含平方因子 e²≥x^η，且 e≥x^{η/2}，这样的 n 数量≤Σ_{e≥x^{η/2}}Y/e²≪Yx^{−η/2}。注意这是关于大平方因子存在性的 union bound，不要求 n 本身平方自由。

### 3.1 a 或 b 中大平方因子
HB 第一种计数穷举 (a,b,k)，固定每组三变量后由正整数因子式 (2) 得 Oε(x^ε) 组 (c,m)。限制 a 或 b 的大平方因子，给
\[
N_{\text{sq}(a)\text{ 或 }\text{sq}(b)\ge x^\eta}
\ll_\varepsilon x^\varepsilon ABKx^{-\eta/2}
\ll_\varepsilon x^\varepsilon BMx^{-\eta/2}. \tag{11}
\]
中间分支全局节省 11η/40 或由其他分支 11/32 控制。

### 3.2 c 或 s=b+c 中大平方因子
对 c 用交换 b,c 的第一种计数，穷举 a,c,k。对 s 用 (6) \(h(f+as)=ts+a\), t=a²k+1。固定 a,k,s 后，f+as 是正整数 ts+a 的因子，确定 f，再由二次方程 z²−sz+f=0 确定 b,c（至多两种顺序）。故两情形都得到
\[
N_{\text{sq}(c)\text{ 或 }\text{sq}(s)\ge x^\eta}
\ll_\varepsilon x^\varepsilon M C x^{-\eta/2}. \tag{12}
\]
若 γ−β≥η/4，由 (7) 原主分支已节省 3η/80；若 γ−β<η/4，(12)≤x^ε BM x^{−η/4}，由权 11/20 节省 11η/80。故此异常子集的全局指数≤max(11/32,7/20−3η/80)。每个式子都先约束实际计数，不是概率猜想。

综上，若选择固定很小 η>0，真正可能阻止全局改进的参数可同时假设：
- 在 (8) 的固定小邻域；
- gcd(a,b+c)<x^η；
- a,b,c,b+c 的最大平方因子都<x^η；
- C3-01 的任何预选足够窄的有理条带之外。

由最大平方因子约束，任一整数 t 的非平方自由支撑 \(\prod_{p^e\parallel t,e\ge2}p^e\) ≤(最大平方因子)^{3/2}<x^{3η/2}。这给后续 prime-power/平方自由模数分解提供真实算术依据。不能把这些限制当成已经排除所有困难样本。

## 4. 保留原完整符号的合并模数

令 f=bc，s=b+c，d=(a,s)，l=lcm(a,s)=as/d。因为 (f,as)=1，有互反相位
\[
 e_f(-n(\bar a+\bar s))
 =e_l\big(n(a+s)/d\cdot\overline f^{(l)}\big)
   \cdot e\left(-n\left[\frac1{af}+\frac1{sf}\right]\right).
\]
证明：对 a,s 分别使用模 f 的互反律，再把 mod a、mod s 的逆元视为模 l 逆元的还原，合并两个相位即可；不要求 (a,s)=1。实际临界区域 l≈x^{.25}（相差 d 的幂次），频率 n≤F/M·log x≈x^{.10}，合并分子 n(a+s)/d≈x^{.25}。余相位本身小到 O((AM)^{-1}log x)，不能把主要项的非可分离权忽略。

以 a,b,c,s 各 moduli 的大平方因子已经有救的事实，可以尝试 composite trace 分解及随模数平均，但尚需新的有符号估计。Pascadi 2026 [Sums of Kloosterman fractions and applications](https://arxiv.org/abs/2611.34917) 的平衡型经典形式是分离的三系数 \(\alpha_m\beta_n\nu_j\) 乘 \(e(j\bar m/n)\)，短第三变量定理要求其长度≪主变量长度的 1/14 次方。这里分子同时依赖 a,s 和频率 n，分母也依赖 a,s，且 f=bc 与 s=b+c 绑定；不能把三重系数写成互相独立、也不能直接套平衡定理。该文的更一般 Corollary 4.8/4.10 值得仔细重排后再检验。没有把通用上界的弱幂次节省直接加进 LP。

## 5. 最小缺口

对上述 compact、低公因子、低平方部的极值域真实计数取得固定幂次 ε₀ 的改善；异常子集已经由 (10)–(12) 和 (5) 确实排除。此后才有资格用 (7) 得 **全局** 7/20−δ。当前不宣称已经得到该 δ。
