# 一个由分类实验指出的可证明片段：剥离平滑三素因子中很小的素因子

这段是对双尾上界筛路线的数学补充，不是依赖数值的证明。未作全球新颖性查重。它借用第三轮 small-cofactor 证明已用过的经典二元上界筛。

## 1. 精确符号

记 P_B(n)=−∑_{d|n,d≤B} μ(d)log d，L_B=Λ−P_B。令 p<q<r≤B 为三个不同素数，n=pqr>B。此时所有一次素因子均在截断中，三次乘积不在。三个二次乘积依次 pq<pr<qr。设 k=# {pq,pr,qr≤B}。逐项相加给
```
k=0: L_B(n)=−log(pqr)
k=1: L_B(n)=−log r
k=2: L_B(n)=+log p
k=3: L_B(n)=+log(pqr).
```
这不是概率模型。若 n≤B，Λ(n)=P_B(n)=0。对平方自由半素数 p<q≤B<n=pq，同理 L_B(n)=−log n。

因此 k=0,1 是 smooth squarefree triple 的真正负权；k=2,3 是完全不同方向。结构实验对所有上述支集内整数逐项核对了此恒等式。在 X=524288、B=724 的最低1%负尾中，k=0、1 的负权端各占整个 −2L+*L− 绝对质量的 23.39% 与 8.30%，合起来是光滑负权端超过一半。这仅提示去研究该类。

## 2. 一个可严格控制的部分

固定 K≥1，取充分大的 X，任意偶数 N∈[X,2X]，B≥sqrt(X)/(logX)^K（B≤X^.505 即已足够；下述证明实际上不需 B 的上界）。固定 0<ε≤1/8，考察互补数 m=N−pqr 为真素数且 m>B、p<q<r≤B、p≤X^ε、pq>B 的对。则
$$
\sum_{\substack{p<q<r\le B,\ p\le X^\varepsilon,\ pq>B,\ m=N-pqr>B\ \mathrm{prime}}}
\log(pqr)\log m
\ll_K \left(\varepsilon+\frac{(\log\log X)^2}{\log X}\right)\mathfrak S(N)N.
$$
这里 p,q,r 均为素数。常数对 0<ε≤1/8、N、B 统一。对两个卷积方向一起算只乘 2。此命题处理 k=0 的真正负权，并允许先固定任意较小 ε 使该片段的渐近预算任意小。**它不控制 k=1，不控制 p>X^ε 的三素因子，亦不控制其余 smooth 负权和与非真素数正端的卷积。**

证明：对固定 p,q，令 a=pq，T=N/a。由 q<r、pqr<N 得 q<sqrt(N/p)，且 pq>B 给 q>B/p。故
$$
B/p<q<(N/p)^{1/2},\qquad T>\sqrt{N/p}\ge X^{7/16}.
$$
若 gcd(pq,N)>1，则 m 为素数必等于 p 或 q，不可能 m>B。否则对 r 与 N−ar 用与早前 small-cofactor 定理完全相同的经典二元上界筛：局部禁止剩余类的根数在 ℓ|a 或 ℓ|N 时是 1，其他素数是 2；ℓ=2|N。均匀的局部因子比至多常数 × a/φ(a)。故 r 的个数至多
$$
C\,\mathfrak S(N)\frac{N}{\varphi(pq)\log^2 X},
$$
其中已用 T≥X^(7/16) 和 T≤2X；可按既有 small-cofactor 证明用长度 T、筛级 T^(1/4) 确保动态 a 也适用。组合权≤log²(2X)，得到上界 C 𝔖(N)N∑_{p≤X^ε}∑_{B/p<q<√(N/p)}1/φ(pq)。两素数不同，1/φ(pq)≤4/(pq)。

设 A=B/p、C0=sqrt(N/p)；若 C0≤A 则该 q 区间空。否则从 Chebyshev π(t)≪t/log t 及 Abel 求和，
$$
\sum_{A<q\le C_0}\frac1q
\ll\frac1{\log C_0}+\int_A^{C_0}\frac{dt}{t\log t}
\ll\frac{1+\log(C_0/A)}{\log A}.
$$
由 B≥sqrt(X)/log^K X 和 p≤X^ε，log A≥(3/8)log X−K loglog X≫log X，
$$
\log(C_0/A)\le K\log\log X+\tfrac12\log p+O(1).
$$
所以
$$
\sum_{p\le X^\varepsilon}\frac1p\sum_{B/p<q<\sqrt{N/p}}\frac1q
\ll_K
\frac{1}{\log X}
\left[\sum_{p\le X^\varepsilon}\frac{\log p}{p}
+(1+\log\log X)\sum_{p\le X^\varepsilon}\frac1p\right]
\ll_K \varepsilon+\frac{(\log\log X)^2}{\log X}.
$$
最后又用 Chebyshev 与分部求和的标准界。若 X^ε<2，初始和为空，同一结论成立。证毕。

参考二元上界筛现成陈述见 [Ford, Sieve Methods, §2](https://ford126.web.illinois.edu/sieve2023.pdf)，前一第三轮小 cofactor 证明已经核过相同的局部因子、T^(1/4) 筛级和统一误差，不另假定固定参数渐近。此扩展真正节省来自 pq>B 和 q<r 的联合限制逼 q 进入 (B/p, sqrt(N/p)]，而不是假定三素数独立出现。

主代理补充的一点使 k=1 在真正的对数下方截断 B≲sqrt(X)/log^K X（K>1）时更容易：pq≤B、r≤B 导致 n=pqr≤B²，此类负端与真素数正端的总权至多 O(B² log² X)=o(X)。无需另做二元筛。原来的 X^.505 或倍数平方根数值区间没有这一小误差结论。结合第 2 节，当 B≈sqrt(X)/log^K X 时，smooth squarefree triple × 真素数的独立难点收缩为 k=0 且 **最小素因子也大于 X^ε** 的全中尺度部分。不可将该结果误用到其它负权分类或任意正端。
