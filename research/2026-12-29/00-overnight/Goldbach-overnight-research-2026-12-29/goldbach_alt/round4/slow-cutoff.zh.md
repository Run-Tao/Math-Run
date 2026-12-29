# 第四轮：两种可证明的 cutoff 改进及其严格限制

本补充继承 multiscale-rank-one-and-energy.zh.md 的符号。已知对于保留混合主项与自相关主项的 P，负正质量≥𝔖(X)X 且净复合尾=−𝔖(X)X+o(X)，所以不能通过 cutoff 直接证明强 Goldbach。下面给出两种真正改善普通/反射能量上界的选择，防止将限制误解为“所有优化无效”。

## 1. 固定 power 下限：平滑多尺度把硬 cutoff 的额外方差降一整个 log

任何 B≤√X/log^K X 的硬截断
    P_B(n)=−Σ_{d|n,d≤B}μ(d)log d
都有普通平方和的**下界**

    ‖P_B‖² ≫ X log² B                                                (1)

当 B→∞、X 充分大、K≥2。证明：展开同点平方，使用楼梯计数和精确 gcd=Σ_{r|gcd} φ(r)，得到（在 1≤n≤X 上，去 I 的有限端点误差 X^{o(1)}）

    ‖P_B‖²
      = X Σ_{r≤B} μ²(r)φ(r)/r² [Σ_{u≤B/r,(u,r)=1} μ(u)log(ru)/u]²
         + O(B²log²B + X^{o(1)}).

这里主项是非负的逐项平方，对 B/2<r≤B 时内和仅 u=1，严格为 log r。且该区间内存在正比例的 r 同时平方自由、φ(r)/r≥c>0：平方自由个数 ∼B/(2ζ(2))；又
    Σ_{r≤B} r/φ(r) ≤ B Σ_{d≥1} μ²(d)/(d φ(d))≪B
（逐素数可展开，Euler 乘积收敛），Markov 以足够大常数界排除小于一半的平方自由个数。故该区间 Σ μ²(r)φ(r)/r²≫1。由于 K≥2，误差低于 Xlog²B，证 (1)。若 B≥X^η（固定 η>0），这就是 Xlog²X 的额外人工方差，比真正 Λ 的 Xlog X 还高至少一个 log。已知 P_B 的反射自相关只有 G_X=o(Xlog X)，所以其反射偶奇能量都至少为 Ω(Xlog²X)。

### 1.1 明确权函数

选固定 0<η<β<1/2，整数 A=⌈X^η⌉, B=⌊X^β⌋，记 a=log A,b=log B。取累积 cutoff 权

    F(d)=1                                d≤A，
         [a/(b−a)]·(b−log d)/log d        A<d≤B，
         0                                d>B。

在区间内 F 从1单调降到0。设 w_j=F(j)−F(j+1)（A≤j≤B），则每个 w_j≥0，Σ w_j=1（总变差=1），而 Σ_{j≥d}w_j=F(d)，尤其对 d≤A 为1。于是合法的多尺度权正好给

    P=Σ_{j=A}^B w_j P_j
      =−Σ_{d|n} μ(d) log d F(d)。

令经典 Goldston–Yıldırım 的对数平滑截断
    S_R(n)=Σ_{d|n,d≤R} μ(d)log(R/d)。
逐点核对对数折线公式
    u F(e^u)=[a/(b−a)](b−u)_+−[b/(b−a)](a−u)_+
即得精确等式
    P=[b/(b−a)] S_A − [a/(b−a)] S_B。                            (2)

系数都 O_{η,β}(1)。这里不需要负的 cutoff 混合权；负号仅在把结果重写为两个经典平滑权时出现。Goldston–Yıldırım, *Higher correlations of divisor sums related to primes I: Triple correlations*，Integers 3 (2003) A05, Thm 5.1 (5.3)，https://emis.de/ft/19680#page=31 ，证明

    Σ_{n≤X} S_R(n)²=X log R+O(X+R²)。

由于 A,B≤X^β，R²=o(X)，故由 (2) 及 (u+v)²≤2(u²+v²) 有

    ‖P‖²=O_{η,β}(Xlog X)。                                        (3)

其权和=1、范围与总变差都满足已证秩一主项条件。因此既保留 P*P∼G_X、P*Λ∼G_X，却把硬 cutoff 的额外 Xlog²X 方差降至 O(XlogX)。这一应用的 L² 上界对任意固定 η,β 成立；前份不可移动半素数区给对应 Ω_η(XlogX)，所以在这个固定 power family 内已达到量级 Θ(XlogX)。它是真实的非循环优化，而不是全局双尾负相关解决。所有普适混合主项、负正≥G_X 及净复合尾=−G_X 的结论仍然适用。

## 2. 让 cutoff 远小于任何固定幂，且所有已知主项仍保留

取任意固定 κ>0，记 ℓ=loglog X，定义整数 cutoff B=⌊exp(κℓ³)⌋。渐近时它小于 X^η 对任意 η>0，又比任意固定 log^A X 大。对任意固定 A>0，无条件证

    [P_B,P_B]_X = 𝔖(X)X+O_{κ,A}(X/log^A X),
    [P_B,Λ]_X  = 𝔖(X)X+O_{κ,A}(X/log^A X)。                      (4)

这比固定 power 的多尺度结果更灵活，尤其可选 B 避开额外的正比例 Xlog X 半素数下界。

### 2.1 对 X 的所有素因子统一的 Rankin

设 δ=1/ℓ（X 足够大使 δ≤1/4），有
    Σ_{g|X} g^{-1+δ} ≤ ∏_{p|X}(1−p^{-1+δ})^{-1} ≪ ℓ^C。        (5)

证明：p≤(log X)² 时 p^δ≤e²，log乘积≪Σ_{p≤log² X}1/p≪logℓ；其余 p 个数≤log X/log 2，每个 p^{-1+δ}≤e²/(log X)²，和有界。常数绝对。于是对 R=B^{1/4}，
    Σ_{r>R}(r,X)/r²
      ≤R^{-δ} Σ_r(r,X)/r^{2−δ}
      ≤R^{-δ} ζ(2−δ) Σ_{g|X}g^{-1+δ}
      ≪ ℓ^C exp(−κℓ²/4+o(1))。
这里 (r,X)≤Σ_{g|r,g|X}g。若需额外 (loglog(3r))² 因子，可用 (1+log r)²≪δ^{-2}r^{δ/2} 吸收，换 R^{-δ/2} 仍同型。不能使用 τ(X)/R 的粗尾界：τ(X) 的最坏增长对这种 B 过大；(5) 是缓慢 cutoff 能保持一致首项所需的实际修正。

### 2.2 相同解析主项，误差超过任意 log 幂节省

按 multiscale 证明的 gcd/log 导数公式处理 P_B*P_B：r>R 尾用 (5)（有限内和≪log²B，乘法误差只添 ℓ 的幂），无限补齐仍用带 δ/2 的 Rankin。r≤R,Y=B/r≥B^{3/4}，由 μ_r 导数尾
    Σ_{u>Y,(u,r)=1} μ(u)(log u)^j/u ≪ exp(−c√logY)， j=0,1,
这里 r≤Y^{1/3}，确实满足前证条件。误差至多 exp(−c_κℓ^{3/2})，乘上 logB、Σ(r,X)/r²≪X/φ(X)≪ℓ 后仍小于 exp(−Aℓ)=log^{-A}X 对任意固定 A。主项 Euler 仍精确为 𝔖(X)。平凡 CRT 楼梯误差 O(B²log²B)≪X/log^A X，因为 logB=κℓ³=o(log X)。

与真 Λ 的混合主项直接用前述 BV，对任意 A 选择其固定 K_A，而 B=o(√X/log^{K_A}X)。余项 X/log^A 通过提高 BV 指数保证。补齐 μ/φ 的 b_X(k) 系数同 asymmetric-tail.zh.md：
    b_X(p^j)=p^{-j} (p|X),  −p^{-j}/(p−1) (p∤X)。
Σ |b_X(k)|k^δ≪ℓ^C，由 (5) 与其余 p 的绝对收敛局部 p^{-2+δ} 给出。故 k>√B 的 Rankin 尾为 exp(−Ω_κ(ℓ²))；内层 k≤√B 的普通 μ 导数截断误差同样 exp(−Ω_κ(ℓ^{3/2}))。补齐常数仍为 𝔖(X)。非既约类/端点余项 O(Blog²X)≪X/log^A X。得到任意固定 A 下 (4)。

### 2.3 能量规模显著改善（但非全局符号控制）

绝对展开同点平方（楼梯≤X/[d,e]）：

    ‖P_B‖² ≤ X log² B Σ_{d,e≤B} 1/[d,e]
       ≪ X log² B Σ_{g≤B} g^{-1}(Σ_{a≤B/g}1/a)^2
       ≪ X(log B)^5 ≪_κ Xℓ^{15}=o(Xlog X)。

于是 L=Λ−P_B 的反射奇能量由上一份普适恒等式仍满足
    ‖L_o‖²=‖Λ_o‖²+‖P_{B,o}‖²+G_X+o(X)，
但新增 P_B 能量已经 o(XlogX)，不像固定 η 家族的正比例下界。即

    G_X+o(X) ≤ ‖L_o‖²−‖Λ_o‖² ≪ X(loglog X)^{15}，
    ‖L_o‖²,‖L_e‖² ∼ Xlog X/2。

同时三块 V/U 净补偿和负正质量≥G_X 的障碍全部保留（(4) 保持 t=1）。这个方法真正缩小了附加方差，却仍不能把双尾的**有号差**控制到所需正裕量。

## 3. 慢 cutoff 的尾部支撑进一步大幅缩小

以下仅对第2节的慢 B。令 σ=1−c₀/ℓ²，固定 c₀>0 满足 κc₀<1，X 大使 σ>1/2。写 P⁺(n) 为最大素因子。

### 3.1 完全 B-smooth 整数可删

Rankin 及 τ(n)² 的局部函数给
    Σ_{n≤X,P⁺(n)≤B} τ(n)²
       ≤ X^σ ∏_{p≤B} Σ_{k≥0}(k+1)²p^{-kσ}
       ≪ X exp(−c' log X/ℓ²)。

局部 Σ(k+1)²u^k=(1+u)/(1−u)^3，log 因子≪u 对 σ>1/2 一致。故 log 乘积≪Σ_{p≤B}p^{-σ}≤B^{c₀/ℓ²}Σ_{p≤B}1/p ≪(log X)^{κc₀} logℓ=o(log X/ℓ²)，由 κc₀<1。于是全 B-smooth 上的 |L(n)|² 总量≤(log X+logB)²Σ_smoothτ(n)²=X log^{-A}X·o(1) 对任意固定 A。且由 (3) 或上一段 ‖L‖²≪Xlog X；Cauchy 因此给所有含一侧完全 B-smooth 的反射 L(n)L(X−n) 的绝对总量≪_A X/log^A X。

### 3.2 巨大的 B-smooth part 也可删

对任意 n，把它精确分为 n=a b，a=∏_{p≤B}p^{v_p(n)} 是整数的全部 B-smooth part，b 的素因子全部 >B。若 a,b 均>1，则 n 不是素数幂，且任何 d|n,d≤B 只能整除 a，因此
    P_B(n)=P_B(a),    L(n)=−P_B(a)。
这是真实乘法恒等式，不需随机。对这类 n，|L(n)|≤log B·τ(a)。固定 ε>0，a>X^ε 的总平方能量至多
    X(log B)² Σ_{a>X^ε,P⁺(a)≤B} τ(a)²/a
    ≤ X(log B)² exp(−c₀ ε log X/ℓ²)
           ×∏_{p≤B} Σ_{k≥0}(k+1)²p^{-kσ}
    ≪_{κ,ε} X exp(−c_ε log X/ℓ²)。
其中前一步是每个 a 的参数 n 至多 X/a，后一步 Rankin 与 §3.1 完全相同。用 Cauchy 仍可把一侧是这种巨大 smooth part 的反射尾定义域从主项尺度删掉。注意固定 ε>0 后取 X→∞；没有宣称 ε(N) 可以任意快减小。

### 3.3 只有 small part 非平凡的混合整数仍可能惹麻烦

若 a=1（整个 n 是 B-rough），所有 d≤B 的除子只有1，P_B(n)=0，故 L(n)=Λ(n)；对于 B-rough 的合数（非素数幂）尾权严格为0，素数幂例外总体已可扣。若 b=1 则是完全 B-smooth，已按平方能量删掉。结合 §3.2，对除真正大素数端外的尾，可忽略所有 a>X^ε，仅余
    2≤a≤X^ε 为完全 B-smooth， b>1 为 B-rough 的混合整数 n=a b，
其 L(n)=−P_B(a) （可正或负）。a≤B 时 P_B(a)=Λ(a)≥0；a>B 时不能用 Λ(a) 替代。这些 mixed integers 的全相关仍未控制。去掉大块的意义在于慢 B 彻底偃息全部 B-smooth 负尾及过大 smooth part，尤其绕开先前固定幂 B 数值上显著的 smooth triple；但是 cutoff 改变后剩余结构也相应改变，绝不能从此推断 Goldbach。

## 结语

针对固定 power 家族，平滑权从硬截断的 Ω(Xlog²X) 方差降至可证最优量级 Θ(XlogX)；针对慢增长 B，进一步使新增方差 o(XlogX)，并严格删除两个 large smooth 定义域。普适的净复合尾=−𝔖X、负正质量≥𝔖X 以及反射奇能量增加至少 𝔖X 仍不变。需在剩余混合 smooth/rough 定义域证明真正非循环的整体有号差异，不能再只靠减少一个普通范数或一个负正质量。这些可审查的改进与限制不是强 Goldbach 证明。


### 3.4 更锋利的 small smooth part 阈值（可保留任意预定 log 精度）

固定目标误差指数 A>0；取 δ=1/log B，选择常数 C_A≥2A+4 足够大，
    A₀=B^{C_A loglog X}=exp(κ C_A ℓ⁴)=X^{o(1)}。
于是
    Σ_{a>A₀,P⁺(a)≤B} τ(a)²/a
      ≤ A₀^{-δ} ∏_{p≤B} Σ_{j≥0}(j+1)²p^{-j(1−δ)}
      ≪ (log X)^{-C_A}(log B)^{C},
因为此时 p^δ≤e，故 log Euler 只增 O(Σ_{p≤B}1/p)=O(loglog B)。由 mixed a,b>1 的 L(n)=−P_B(a)，
    Σ_{n≤X,mixed,a>A₀}|L(n)|²≪X(logB)^{C+2}/log^{C_A}X，
结合 ‖L‖²≪Xlog X，用 Cauchy 得任意指定 O(X/log^A X) 的一侧反射尾精度（若 C_A=2A+4 不够覆盖小常数，可再增固定量，所有额外 (log B)^C 都只是 ℓ 的固定幂，低于 logX）。这比 §3.2 的 fixed X^ε 强很多。故可在所需精度下将真实余尾限制为：大真素数，以及 n=a b (2≤a≤A₀ 完全 B-smooth,b>1 B-rough) 权−P_B(a)。真实素数幂例外、完全 B-smooth、B-rough 合数和巨大 small part 各自已控制或严格为0。剩余 mixed 片仍有有号质量，不能从该缩小支撑自动推出其负正抵消。

另，第三轮 fixed BV cutoff B₀ 的 smooth triple k0/k1 特定小因子负尾预算由独立数值分析子代理成文（SMOOTH_TRIPLES.md）：k1（pq≤B₀）总 n≤B₀² 为端部 o(X)；k0、最小素因子 p≤X^ε 的真素数反射负权借固定 p,q 的二元上界筛为 O_K((ε+log²logX/logX)𝔖(X)X)。与本节慢 cutoff 在问题上互补，但 B 不同，不能把两个局部估计合并成全局负尾估计。

