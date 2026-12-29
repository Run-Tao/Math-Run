# 第二轮补充：固定正参数的精确平均、及逐点困难的位置

对每个固定 c>0，令 W_s(n)=∑_{d|n} μ(d)d^{-s}=∏_{p|n}(1−p^{-s})，A_c(N)=∑_{n+m=N,n,m≥2}W_{c/log N}(n)W_{c/log N}(m)，D_c=A_{c/2}−3A_c/16。无条件有

    Σ_{Y≤N≤2Y,N偶} A_c(N) ∼ (3/2)c²Y²/log²Y，
    Σ_{Y≤N≤2Y,N偶} D_c(N) ∼ (3/32)c²Y²/log²Y。

这只是平均而非逐点精确谱值。证明如下。

用经典零点自由区域的 Mertens 和界 M(t)=∑_{n≤t} μ(n)≪t e^{-a√log t}（参考 https://www.cambridge.org/core/journals/bulletin-of-the-australian-mathematical-society/article/on-some-effective-results-involving-zeros-of-the-riemann-zeta-function/8D885EAF542CEA62250CDF37719DC7B0），对 0<s≤1 一致证

    Σ_{n≤X}W_s(n)=X/ζ(1+s)+O(Xe^{-b√log X}),
    Σ_{n≤X,n奇}W_s(n)=X/[2(1−2^{-1-s})ζ(1+s)]+O(Xe^{-b√log X}).

展开除子和，把 d≤√X 的 ⌊X/d⌋ 换成 X/d+O(1)，以 Mertens 和经分部求和补齐 ∑ μ(d)/d^{1+s}=1/ζ(1+s)，尾界 ∫_{√X}∞exp(−a√log t)dt/t；d>√X 换序为 ∑_{m≤√X}∑_{√X<d≤X/m} μ(d)d^{-s}，内和部分求和≪X/m ·exp(−a'√log X)。吸收 log X 得上述误差。奇数版限制 d,m 均奇，奇 μ 部分和是 Σ_{k≥0}M(t/2^k)（用 μ(2m)=−μ(m) 对奇 m），亦满足同型衰减；奇 m 计数 X/(2d)+O(1)，奇 Euler 和等于 [ζ(1+s)(1−2^{-1-s})]^{-1}。

置 s=c/log Y。对每个固定 0<t≤2，奇数的 W_s 权和∼ctY/log Y，偶数权总量=o(Y/log Y)（两主公式相减）。W_s≥0，由此正规化奇整数正测度 (logY)/(cY)∑_{n≤2Y,n奇}W_s(n)δ_{n/Y} 弱收敛到 [0,2] 上 Lebesgue 测度，偶整数测度总质量趋零。两侧乘积测度在 1≤x+y≤2 中面积 3/2，矩形夹逼证明，边界二维零测度；排除 n=1 只减去趋零质量。实际 N 偶等价于 n,m 同奇偶，故冻结 s=c/logY 的卷积已得第一主项。对 Y≤N≤2Y，s_N=c/logN；有
    0≤∂_{log s} log(1−p^{-s})=s log p/(exp(s log p)−1)≤1。
又 ω(n)=O(logY/loglogY) 对 n≤2Y 一致（r 个不同素因子积≥(r+1)!），故 W_{s_N}(n)/W_s(n)=1+o(1) 一致。由正权可换回真实 s_N。二参数相减得到 D_c 的精确总体平均。

## 固定 c 的逐点难项

大参数证明截断 p≤z=N^δ，筛基本引理的相对误差依赖 s≈1/(3δ)；大素因子补权误差至多 O(δ^{-1} e^{-cδ})。δ固定只给固定常数误差；δ→0 时虽筛参数→∞，但固定 c 的 cδ→0，大素因子补因子 (1−e^{-cδ})^{2/δ}→0，无法忽略。因此不能把这些在 c 上小的常数解释为 N→∞ 的 o(1)。

进一步精确定位：对 n,m=N−n，将 W_s(n)W_s(m) 拆为小素因子权 F^{≤z}(n) 乘两侧全部 p>z 的 (1−p^{-s})。展开大素数因子乘积的二阶交叉项，取 p,q>N/3 且 n,m∈(N/3,2N/3)：
    Σ_{中心 n} F^{≤z}(n) Σ_{p|n,p>N/3}p^{-s} Σ_{q|m,q>N/3}q^{-s}
     = Σ_{p+q=N,p,q∈(N/3,2N/3)}(pq)^{-s}
     = e^{-2c}(1+O_c(1/logN)) R_center(N).
第一等式因中心 n 若含 p>N/3 则 n=p，且小素因子权=1。R_center 是中心有序真素数 Goldbach 计数。已知上界只给 O(𝔖(N)N/log²N)，所以固定 c 时该项可能处于主项尺度，不能忽略；可能有其他校正的抵消但须严格证明。这解释了为何精确固定参数**平均**和大正参数的点态双重极限都不是小正参数的点态正性，或固定开区间的精确点态极限。

