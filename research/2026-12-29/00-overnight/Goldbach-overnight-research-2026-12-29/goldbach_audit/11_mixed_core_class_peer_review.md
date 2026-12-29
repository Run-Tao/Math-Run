# 第八轮独立复核：慢增 cutoff 的 mixed-core 任意子类筛展开

2026-12-29。核查 root 的 mixed-core-class-sieve.md，以及 subpower-smooth-elimination.md 新增大 core 尾部。本报告复核数学、一致误差、适用范围；不作发表新颖性或强哥德巴赫已证明的主张。

## 1. 大 smooth 核的 Rankin 删除：通过

固定 $\ell=\log\log N,\ B=\lfloor \exp(\ell^3)\rfloor$，$P=P_B=-\sum_{d\mid n,d\le B}\mu(d)\log d$，$L=\Lambda-P$，$\|L\|^2\ll N\log N$（已在10审稿验证）。对混合整数 n=ab，a 为完整 B-smooth 部分且 b>1 为 B-rough 部分，$L(n)=-P_B(a)$ 恰好成立。这里 a 可以远大于 B，但混合 n 仍非完全 smooth。若 $a>A_0=\exp(C_A\ell^4)$，对每个 a 最多有 N/a 个 n，故
$$
\sum_{n\le N,\ {\rm mixed},a(n)>A_0}|L(n)|^2
\le N(\log B)^2\sum_{a>A_0,\ P^+(a)\le B}{\tau(a)^2\over a}.
$$
取 $\delta=(\log B)^{-1}$，$B^\delta=e$，充分大 N 有 $1-\delta\ge3/4$。Rankin 权 $a^\delta/A_0^\delta$ 与 $\tau^2$ 乘性给
$$
\sum_{a>A_0,\ {\rm smooth}}{\tau(a)^2\over a}
\le A_0^{-\delta}\prod_{p\le B}\sum_{k\ge0}(k+1)^2p^{-k(1-\delta)}
\ll (\log N)^{-C_A+o(1)}(\log B)^C.
$$
Euler log 由 $\sum_{p\le B}p^{-1+\delta}\le e\sum_{p\le B}p^{-1}\ll\log\log B$；$A_0^{-\delta}=\exp(-C_A\ell+o(1))$。全部 $\log B$ 因子是 $\ell$ 的固定幂，故能量 $\ll N(\log N)^{-C_A+o(1)}$。Cauchy 对真实固定反射 n→N−n 与整个 L 的能量相乘开根，选择 $C_A>2A+4$ 即得 $O_A(N/\log^A N)$。两端对称处理。不依赖 N 取平均，不需假定 primes in short intervals；$C_A$ 可随指定 A 变化，但对全部 N 固定。

完全 B-smooth 端点和严格幂已在10报告删除。故 $V$ 为真素数>B 的 log 权，余下
$$
M(n)=-\sum_{1<a\le A_0,\ P^+(a)\le B}P_B(a)M_a(n),\quad M_a(n)=1_{n=ab,\ b>1,\ P^-(b)>B},
$$
各 M_a 不交（完整 smooth 核唯一）。任何低于给定 log 精度的反射误差由 $L-V-M$ 支集上的上述绝对界控制，包括把 L 替换成 V+M 两端时的重复项，因 $V+M$ 在保留域上正是 L、域外 0。遂
$$
L*L=V*V+2V*M+M*M+O_A(N\log^{-A}N).
$$

## 2. Bonferroni 截断及误差一致性：通过，建议标明 e_{m+1}

令 m=⌈ℓ⌉，每个小素数 p 的坏事件局部密度非负，且 $g_p\le2/p$（p=2 的特例已排除全禁，故≤1/2）。设 $S=\sum_{p\le B}g_p=O(\log\log B)=O(\log\ell)$。总 r 次交集的主项是 elementary symmetric sum e_r(g)。Bonferroni 在 m,m+1 两级截断夹住真实计数及乘积模型（后者为独立 Bernoulli 事件空间），两级的模型差**准确为** $e_{m+1}(g)$；若稿中写 e_m，可直接更正下标（亦可用 $e_{m+1}\le S e_m/(m+1)\le e_m$ 对充分大 N）。由于
$$
e_{m+1}\le{S^{m+1}\over(m+1)!}\le
\left({eS\over m+1}\right)^{m+1}
=\exp(-\Omega(\ell\log\ell)),
$$
误差小于任意固定 $\log^{-D}N$。全部被纳入的平方自由 r 满足 $\omega(r)\le m+1$、$r\le B^{m+1}=\exp(O(\ell^4))=N^{o(1)}$。这里局部密度允许随 N 和 core 变化，常数只从统一上界得到，不需额外的分布假设。后文乘绝对权，严格使用两级截断同时取误差上界，而非将有符号权错误放到不等式同一端。

## 3. Mixed–mixed：通过，包括不同 cores 与可选 ordered pair 子类

$a,c\le A_0$ 为允许的 smooth cores，g=gcd(a,c)。若 g∤N 无任何解；若 g|N，整数解 b=b0+(c/g)t, d=d0−(a/g)t，b,d≥2 的 t 区间整数点数 $T=N g/(ac)+O(1)$：连续长度扣去 $2g/c+2g/a\le4$，取整另 O(1)。对 p≤B，坏类为 p|b 或 p|d；任何函数在模 p 恒零都会造成全禁，或者两坏类已覆盖全部剩余类（尤其 p=2），均实际无解。否则 $\rho_p\le\min(2,p-1)$，CRT 给
$$
T\,\rho(r)/r+O(\rho(r)),\quad \rho(r)=\prod_{p\mid r}\rho_p.
$$
非退化的主项 $S_{ac}(N)=\prod_{p\le B}(1-\rho_p/p)$，退化或不兼容令 0。Bonferroni e 水平误差如第2节，加上所有本次纳入的 squarefree r 计数余项
$$
\sum_{r\le B^{m+1},\ \omega(r)\le m+1}\rho(r)
\le B^{m+1}2^{m+1}=N^{o(1)}.
$$
所以
$$
M_a*M_c=\frac{Ng}{ac}S_{ac}(N)+
O_D\!\left(\frac{Ng}{ac}\log^{-D}N+N^{o(1)}\right)
$$
兼容情形成立，精确无解情形两项 0。上式没有把 N/g/… 误写为独立概率卷积。每个 core 只决定完整因子化，因而事件 b rough,d rough 精确实现 M_a,M_c。

允许 arbitrary ordered pair 子类 $\mathcal C_N\subset\{(a,c)\}$ 在已知 N 后选择：误差对整个允许集合绝对求和。主相对误差乘
$$
\sum_{a,c\ {\rm smooth}}|P_B(a)P_B(c)|\frac{\gcd(a,c)}{ac}
\le(\log B)^2\prod_{p\le B}\sum_{j,k\ge0}
\frac{(j+1)(k+1)}{p^{\max(j,k)}}\ll(\log B)^C.
$$
因 max(j,k)=h 的权总和 O((h+1)^3)，局部剩余 h≥1 几何衰减给 1+O(1/p) 绝对一致；Mertens 完成 Euler bound。这也解释为何 gcd 权虽不分离仍可乘性处理。加性 $N^{o(1)}$ 误差抵 $A_0^2=N^{o(1)}$ 个 core pair 与单项 $P_B(a)\le\log B\,\tau(a)=N^{o(1)}$ 后仍为 $N^{o(1)}$。选 e 截断余项的任意固定 D' 足以吸收 $\log B$ 的固定幂。因而对任意 $\mathcal C_N$
$$
\sum_{\mathcal C_N}P_B(a)P_B(c)(M_a*M_c)
=N\sum_{\mathcal C_N,g\mid N}
P_B(a)P_B(c)\frac g{ac}S_{ac}(N)+O_D(N\log^{-D}N).
$$
注意这个结论允许由 N 选择 core pair 集，不等于可选择任意构成一个 core 的个别 b,d 的子集；后者会改变筛计数域，未证明。

## 4. Mixed–prime：通过，普通 BV 已足够

如果 $(a,N)>1$，任何真素数 m>B 与 m≡N mod a 不可能（因 m 必整除 a 的小素因子，实际应 m 等于其中之一，并≤B）。对 $(a,N)=1$，坏事件 p|b 相当于 m≡N mod ap，任意 squarefree d 的交集为 m≡N mod ad。若 $(ad,N)>1$，真实 m>B 同理精确排除，所以不能对 nonreduced 类代入 N/φ(ad)。这在稿中处理正确。以全部 m≡N mod a 的真素数 log 权主项 N/φ(a) 为参考，新增坏类的密度
$$
g_a(p)=
\begin{cases}
0 & p\mid N,\\
1/p & p\mid a,\ p\nmid N,\\
1/(p-1)&p\nmid aN.
\end{cases}
$$
由于 ad 新增各 p 一次，$\varphi(a)/\varphi(ad)=\prod_{p\mid d}g_a(p)$ 对既约交集成立；非既约交集物理计数与该乘积皆 0。$g_a(2)=0$（N 偶）。这个精确局部乘积非独立性假设，而来自 φ 的乘性与 CRT。因此 $T_a(N)=\prod_{p\le B}(1-g_a(p))$ 满足第2节夹逼。

对 reduced AP 中事件，使用 ψ(N;ad,N mod ad) 替代真实的 m>B、b≥2 的 prime log-weight sum，要扣 m≤B 与 m>N−2a(含端点细差)，代价 $O((B+2a)\log N)$；严格素数幂每类至多 $O(\sqrt N\log^2N)$。所有 a≤A0,d≤B^{m+1} 为 N^o(1)，权 |P_B(a)|≤N^o(1)，故总端点/素数幂误差 $N^{1/2+o(1)}$。此处不可在 nonreduced 类使用 ψ 主项，先精确排除已做到。

对于每个 modulus q=ad，$q\le Q_{\max}=A_0 B^{m+1}=\exp(O_A(\ell^4))$，小于任何固定 BV 水平 $\sqrt N/(\log N)^K$ 当 N 足够大。定义 $E(q)=\max_{(r,q)=1}|\psi(N;q,r)-N/\varphi(q)|\ge0$。每种分解 a|q 对应 d=q/a 唯一；各 Bonferroni 系数绝对值1，连同 |P_B(a)|，所以一类 q 的总权至多 $(\log B)\sum_{a\mid q}\tau(a)\le(\log B)\tau(q)^2$。择两级夹逼时最多额外常数2。于是加权 BV 误差至多
$$
(\log B)\sum_{q\le Q_{\max}}\tau(q)^2E(q)
\le (\log B)\left(\sum E(q)\right)^{1/2}
                 \left(\sum \tau(q)^4E(q)\right)^{1/2}.
$$
对 q≤N，平凡 ψ≤$(N/q+1)\log N$，又 $N/\varphi(q)\le N\tau(q)/q$，故 $E(q)\ll N(\log N)\tau(q)/q$。第二因子的平方
$$
\sum\tau(q)^4E(q)\ll N\log N\sum_{q\le Q_{\max}}\tau(q)^5/q
\le N\log N\prod_{p\le Q_{\max}}\sum_{k\ge0}(k+1)^5p^{-k}
\ll N(\log N)^C.
$$
这里 C 是某绝对常数，无需最优化。第一个因子平方由普通 BV（max reduced residue）≤$O_J(N/\log^J N)$ 对任意固定 J；因为 Qmax subpower，随 J 变化的 K 全满足。于是选 $J>2D+C+4$ 足够所有 $\log B$ 因子和所需 log 精度，不调用加权 BV 或假定 Elliott–Halberstam。

剩余 Bonferroni 模型误差乘 $N\sum_{a\ {\rm smooth}}|P_B(a)|/\varphi(a)\ll N(\log B)^C$，Euler local $\sum_{k\ge1}(k+1)/\varphi(p^k)=O(1/p)$。统一误差已绝对求和于全 core，故对任意随 N 选取的 $\mathcal A_N$，
$$
\sum_{a\in\mathcal A_N}P_B(a)(M_a*V)
=N\sum_{a\in\mathcal A_N,(a,N)=1}
\frac{P_B(a)}{\varphi(a)}T_a(N)+O_D(N\log^{-D}N).
$$
左边用 P_B 正号书写，实际 $V*M$ 是全 core 左边的**负值**；另一侧 mixed–mixed 两个负号抵消，符号一致。

## 5. 结论及严格边界

全部定理通过；e_m 下标文字可作所述小修正，不是实质漏洞。本文在非常慢的 sieve-level 用 elementary inclusion–exclusion、CRT、经典 BV，得到 mixed 部分的 signed 任意 core 子类局部乘积近似，强于仅知道总交叉主项。仍须明确这是子类按 smooth-core 分类的**确定性主项恒等式/估计**，不是对 prime–prime 的下界。对完整 core 家族，上述表达与原来的 $V*U=-G+o(G),U*U=G+o(G)$ 一致；通过大 core、完全 smooth、严格幂等删除可给任意预定对数精度。合计
$$
L*L=V*V-G+O_A(N\log^{-A}N)
$$
（K/BV 参数或 A0 常数按目标精度选择；G=N𝔖(N)）。因此即使全部 composite 子类已独立算清，$V*V$ **仍是原始真正的加权大素数表示**，未获正性；已知的混合负主项和 composite 正主项抵消之前的 G，不能将这种精确抵消误认作 Goldbach 的证明。

小 sieve-level 下的 Bonferroni/CRT 及 BV 权界都是经典技术；与 Selberg parity problem 相关的文献见第10期最终审稿，未验证新的发表优先权。此结果作为实际 arithmetic partition 的局部控制是正确而有用的，尤其为后续点态相位或真实 prime–prime 信息准确定位障碍。

