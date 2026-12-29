# 第三轮：真正 Möbius 的小—小块点态主项

依赖 crt-bilinear-theorem.zh.md。令 X 为偶整数，B=⌊X^{101/200}⌋，s=c/log X（任意固定 c>0），定义

    P_s(n) = Σ_{d|n,d≤B} μ(d)d^{−s},
    W_s(n) = Σ_{d|n} μ(d)d^{−s} = ∏_{p|n}(1−p^{−s}),
    H_s(n)=W_s(n)−P_s(n).

严格证明

    T_P(c;X):=Σ_{2≤n≤X−2} P_s(n)P_s(X−n)
       = (c²+o_c(1)) 𝔖(X)X/(log X)²,                                (1)

其中 o_c(1) 随偶 X 一致，且固定 c=0 时 T_P(0;X)≪_A X/(log X)^A 对任意 A>0。这里 𝔖(X) 是原二元奇异级数（√X以上截断也不是素数指示符）。由 (1)，二参数差的这个截断块已经具有正确的主项常数：

    T_P(c/2;X)−(3/16) T_P(c;X)
          = (c²/16+o_c(1)) 𝔖(X)X/(log X)².                          (2)

然而 P_s 是有符号的，实际选择器 A_c(X) 使用 W_s，不可用 (2) 取代整个选择器。

## 1. 精确主项

可先取所有 n,m≥1,n+m=X 再去端点 1（其权 P_s(1)=1，|P_s(X−1)|≤τ(X−1)，误差 O(X^ε)）。由第三轮 CRT 定理展开截断卷积：

    T_P(c;X)=X M_B(s;X)+O(X^{1−1/400}),
    M_B=Σ_{d,e≤B,(d,e)|X} μ(d)μ(e) (d,e)/(de)^{1+s}.

注意权界 |μ(d)d^{-s}|≤1（s≥0），因此第三轮任意复权估计可直接应用。对平方自由 r 设

    h_X(r)=∏_{p|r} (p·1_{p|X}−1).

若 g 平方自由，则 g·1_{g|X}=Σ_{r|g}h_X(r)。因为 μ 非零时 d,e 都平方自由，置 d=ra,e=rb 即得

    M_B(s;X)=Σ_{r≤B} μ²(r) h_X(r) r^{-2-2s}
                                      [Q_s(B/r;r)]²,                  (3)
    Q_s(Y;r)=Σ_{a≤Y,(a,r)=1} μ(a)/a^{1+s}.

这一分解不需要假设 μ(d) 和 μ(e) 随机。

## 2. 统一补齐 Möbius 截断

取 R=X^{1/100}。由于 |h_X(r)|≤(r,X)，且 |Q_s|≤1+log B，(3) 中 r>R 的绝对贡献为

    ≪ (log X)² Σ_{r>R}(r,X)/r² ≪ τ(X)(log X)²/R.

最后不等式由 (r,X)≤Σ_{g|r,g|X}g，然后分 g≤R 或 g>R（两种情况内层 ∑_{k>R/g}g^{-1}k^{-2}≪1/R）。固定 τ(X)≪_ε X^ε，取 ε<1/100，即有幂节省。

对于 r≤R,Y=B/r≥c₀X^{.495}，我们要统一估计 Q_s 的截断误差。记 K(r) 为所有素因子均整除 r 的正整数（含1）。Möbius 的卷积恒等式
    μ(n)1_{(n,r)=1} = (μ * 1_{K(r)})(n)
可逐素因子检查：在 p|r 的局部 Euler 因子 (1−p^{-z})(1−p^{-z})^{-1}=1；其余 p 保持 μ 因子。故

    Q_s(Y;r)=Σ_{k≤Y,k∈K(r)} k^{-1-s} Σ_{j≤Y/k} μ(j)j^{-1-s}.

经典 Mertens 和的零点自由区结论 M(t)≪t exp(−a√log t)（无 RH），经部分求和给
    Σ_{j≤U} μ(j)j^{-1-s} = ζ(1+s)^{-1} + O(exp(−b√log U))
对 0<s≤1 一致（尾积分 ∫_U∞exp(−a√log t)dt/t 给此型，缩小 b 即可）。这同样可令 s↓0 并使用 ζ(1+s)^{-1}→0。

k≤√Y 的内和误差因此≤exp(−b'√log X)，k 权总和≤r/φ(r)≪loglog(3r)。k>√Y 则用内和绝对上界 1+log Y。取 η=(log X)^{-1/2}，Rankin 尾界为

    Σ_{k>√Y,k∈K(r)} k^{-1-s}
       ≤ Y^{-η/2} ∏_{p|r}(1−p^{-1+η})^{-1}
       ≪ exp(−b''√log X).

其中 Euler 乘积至多 (log X)^C：p≤(log X)² 时 p^η≤2（X足够大），故 log 乘积≪Σ_{p≤(log X)²}1/p≪logloglog X；p>(log X)² 的个数≤log X/log 2，每个 p^{-1+η}≤(log X)^{-2+o(1)}，总贡献有界。Y≥c₀X^{.495} 给足够指数衰减。还用同一尾界补齐主项 k 和。于是对 r≤R、0<s≤1 一致有

    Q_s(Y;r) = Q_s(∞;r)+O(exp(−b₀√log X)),
    Q_s(∞;r)=ζ(1+s)^{-1}∏_{p|r}(1−p^{-1-s})^{-1}.                   (4)

平方误差乘以 O(log X) 仍是指数衰减，且全部系数绝对值和
    Σ_r (r,X)/r²≪Σ_{g|X}1/g≤X/φ(X)≪loglog(3X)，
因此总误差也为 exp(−b₁√log X) 型（不能粗乘 τ(X) 再称指数衰减，这里特意用了更精细的 σ_{−1} 界）。

把 r>R 的已证小尾亦补齐到无穷：|Q_s(∞;r)|≤r/φ(r)≪loglog(3r)，尾由
    Σ_{r>R}(r,X) r^{-2+ε}≪_ε τ(X)R^{-1+ε}
控制（同样先按 g|X, g|r 拆分）；固定 ε 足够小有幂节省。故

    M_B(s;X)=ζ(1+s)^{-2} ∏_p
                [1+h_X(p)/(p^{2+2s}(1−p^{-1-s})²)]
                   + O(exp(−b₂√log X)).                              (5)

适用于 0<s≤1 一致。在 s=0 可由连续极限取值（左侧有限和，全证明误差一致；ζ(1+s)^{-1}→0，Euler 因子保持有界）。所用 Mertens 和初始上界参考研究论文 *On some effective results involving zeros of the Riemann zeta function* 所列经典界：https://www.cambridge.org/core/journals/bulletin-of-the-australian-mathematical-society/article/on-some-effective-results-involving-zeros-of-the-riemann-zeta-function/8D885EAF542CEA62250CDF37719DC7B0 。

## 3. 精确常数

令 f_p(s)=1+h_X(p)p^{-2-2s}(1−p^{-1-s})^{-2}。其在 s=0 的乘积恰好是二元奇异级数

    ∏_p f_p(0)=𝔖(X)
      =∏_p [(1−ρ_X(p)/p)/(1−1/p)²],    ρ_X(p)=1 (p|X),2 否则.

偶 X 使 p=2|X，所有 f_p(s)>0。对 p∤X（p≥3），导数 |(log f_p)'(s)|≪log p/p²；对 p|X，≪log p/p（都随 s∈[0,1] 一致），由直接微分可见。因此

    log[∏ f_p(s)/𝔖(X)] = O(s[1+Σ_{p|X}log p/p])
                        = O(s loglog(3X)).

最后一式把 p≤log X、p>log X 分开，前者由素数粗上界分部求和 O(loglog X)，后者≤Σ_{p|X}log p/log X≤1。固定 c, s=c/log X 时，Euler 乘积因而是 𝔖(X)(1+o_c(1))。同时 ζ(1+s)^{-1}=s+O(s²)，与 (5) 及 CRT 的 O(X^{1−1/400}) 结合，即证 (1)。s=0 时 (5) 的主项严格为0，两种已证误差都低于 X/(log X)^A 对任何固定 A。

## 4. 剩余块和不可跳过的真实素数条件

令

    T_cross(c;X)=Σ_{2≤n≤X−2} P_s(n)H_s(X−n),
    T_large(c;X)=Σ_{2≤n≤X−2} H_s(n)H_s(X−n).

则真实软筛 A_c = T_P + 2 T_cross + T_large。任何声称由 (2) 证明 Goldbach 的做法都必须控制
    [2T_cross(c/2)+T_large(c/2)]−(3/16)[2T_cross(c)+T_large(c)]
的**点态负尾**。若要达到上轮的定量目标，充分条件例如该式 ≥−(1/32)c²𝔖(X)X/log²X 对所有充分大偶 X。这是真正新的剩余区，不是已证下界。

两种逐项反例说明不能靠 P_s 与 W_s 的简单顺序：
- n=p>B 为素数时，P_s(p)=1，而 W_s(p)=1−p^{-s}<1。
- n=pq>B，为不同素数 p,q≤B 的乘积（且 n≤X），P_s(n)=1−p^{-s}−q^{-s}<0 对 0<c≤1/2（每个 p^{-s}≥e^{-c}>1/2），而 W_s(n)=(1−p^{-s})(1−q^{-s})>0。
因此 P_s−W_s 可能任意一边；交叉及大大块并没有逐项单向的符号。

特别地 c=0 的结论把这一补偿结构揭示得更直接：若 p>B，则 P_0(p)=1，但全截断卷积却=o(X/log^A X)，必有含合数项的有符号抵消，不能解释成真正的素数对下界。

**独立价值：** 现在已经无条件找到了全点态、主项常数准确、略超平方根除数截断的正结果；剩余困难集中于至少一个原大除数的混合块和大大块，而不是整片 CRT 余项。证明还可用于其他有界分离权的二元除数相关估计；是否具备可独立发表的新颖性仍需文献核对。

