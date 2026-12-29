# D6：真实半素数预算在几乎所有偶数上的常数是 log 2

2026-12-29。[B29](../29-exact-center-ramp/B29/B29-exact-center-weighted-ramp-GRH-zh.md) 的真实坏项（不是奇偶模拟）
$$Q(N)=\sum_{\substack{r<s,\ r,s\ {\rm primes}\\rs<N,\ (rs,N)=1}}\Lambda(N-rs)\log r,\quad S(N)=2C_2\!\prod_{p\mid N,p>2}\frac{p-1}{p-2}.$$
此处 $r,s$ 为两个相异真素数；$n=N-rs$ 先保留 von Mangoldt 的全部素数幂。B29 中所有两个素因子的对象都属于其 unmarked 条件，不额外筛掉小 $r$。若只留 $n$ 真素数，差异为 $O(\sqrt N\log^3N)$，不改结论。

**定理。** 对任意固定 $\epsilon,A>0$，当 $X$ 足够大时，所有 $N\in[X,2X]$ 中的偶数，除至多 $O_{\epsilon,A}(X/(\log X)^A)$ 个以外，满足
$$\left|Q(N)/(NS(N))-\log2\right|\le\epsilon.\tag{1}$$
这是**无条件**结论（Siegel–Walfisz 常数可无效）。若假设全部 Dirichlet GRH，例外数可换成 $O_\epsilon(X^{1-c_\epsilon})$，某 $c_\epsilon>0$。用项目 [B32](../32-large-prime-marker/B32/B32-grh-semiprime-sieve-and-marker-obstruction-zh.md) 已审的 GRH 分片上界，可给具体例：除 $O(X^{0.976})$ 个例外外，
$$Q(N)<0.79\,N S(N).\tag{2}$$
该定理不禁止每个倍增区间都有一个例外；即使在良好 $N$ 也**没有**估计 B29 的另一个正项 $V(N)$。它不是逐点哥德巴赫证明。不声称“几乎全部 Goldbach”的老结果是新的；这里算的是不同的、显式 $\log r$ 权的半素数主常数。

## 1. 小素因子全体 $N$ 统一的代价

记 $M=\lfloor2X\rfloor$，$L=\log M$，固定 $0<\alpha\le1/20$，$Y=M^\alpha$。去掉 $r\le Y$ 的部分，绝对代价
$$0\le Q_{\le Y}(N)\le C(\alpha+L^{-1})\,NS(N)+o(NS(N))\tag{3}$$
其中 $C$ 是不依赖 $\alpha$ 的绝对常数。逐个 $N$ 证明：首端为高次素数幂者至多 $O(\sqrt M\log M)$ 个，按 $n$ 唯一的 $m=N-n$ 最多一个有序 $r<s$ 分解，每项权 $\le L^2$。$n<M^{.01}$ 或 $s<M^{.01}$ 时，分别 $n<M^{.01}$ 或 $m<M^{.02}$，也是幂小。$r\mid N$ 已从 $Q$ 中去掉。对每一相异奇素 $r\le Y$ 且 $r\nmid N$，在长 $K=M/r\ge M^{.95}$ 的完整区间双线性上筛 $s,N-rs$。截断 $w=M^{.001}$，存留素数均大于 $w$；$\ell=r$ 若进入小筛仅有一根，额外因子 $(r-1)/(r-2)\le2$。$r=2$ 在偶 $N$ 不会贡献互素项。由 D1 §3 的 Selberg 估计，计数 $\ll S(N)M/(rL^2)$，这里绝对常数不受 $\alpha$ 影响。乘 $L\log r$ 并用 $\sum_{r\le Y}\log r/r\le\log Y+O(1)$，即得 (3)。删除整个卷积中 $(m,N)>1$ 的差也为 $O(\sqrt M L^3)$：真素数 $n$ 时 $n\mid N$，只有 $O(\log N)$ 个；高次幂已计。全推导不放宽 $r<s$ 变成无序双计。

## 2. 截断后 $b(m)$ 的两个自然主弧信号

定义 $e(t)=e^{2\pi it}$，支撑于整数 $1\le n,m\le M$：
$$A(\xi)=\sum_n\Lambda(n)e(n\xi),\qquad B(\xi)=\sum_{r<s,\,Y<r,\,rs\le M}\log r\,e(rs\xi)
=\sum_m b(m)e(m\xi).$$
$b(m)\le L$，故 $\int_0^1|B|^2\le ML^2$。$A B$ 的第 $N$ 个系数即截断卷积（上节已界处理互素和素数幂）。设
$$F(v)=\sum_{Y<r\le\sqrt v}\log r\, [\mathrm{Li}(v/r)-\mathrm{Li}(r)],\qquad
f(v)=\sum_{Y<r\le\sqrt v}\frac{\log r}{r\log(v/r)}.$$
$F(v)=\int_0^v f(t)\,dt$，$v<Y^2$ 时均0。在 $[0,M]$ 内 $f$ 有界且总变差 $O_\alpha(1)$：每素 $r$ 初次出现跳幅 $1/r$，之后单调递减，$\sum_{Y<r\le\sqrt M}1/r=O_\alpha(1)$。令
$$V_1(\beta)=\int_0^M e(t\beta)\,dt,\qquad V_b(\beta)=\int_0^M f(t)e(t\beta)\,dt.$$
两者绝对值 $\ll_\alpha\min(M,|\beta|^{-1})$。对 $X\le N\le 2X$，
$$F(N)=N\log(2(1-\alpha))+O_\alpha(N/L).\tag{4}$$
确证：$\sum_{r\le\sqrt N}\log r\,\mathrm{Li}(r)=O(N/L)$（$\sum_{r\le u} r\ll u^2/\log u$）。另一项用 $\mathrm{Li}(N/r)=(N/r)/\log(N/r)+O((N/r)/L^2)$；PNT 加分部求和，或用 $\sum_{r\le u}\log r/r=\log u+O(1)$ 加 Abel，把倒数权主和换成 $\int_Y^{\sqrt N}du/[u\log(N/u)]=\log\{2(1-\log Y/\log N)\}$，误差 $O(1/L)$。这一步不是把有限 $N$ 的整个系数直接设成 $\log2$。

对 $q\le R<Y$，$\gcd(a,q)=1$，主弧 $\xi=a/q+\beta$。两端主项分别是 $(\mu(q)/\phi(q))V_1(\beta)$ 与 $(\mu(q)/\phi(q))V_b(\beta)$。说明精度：在单位类展开为 Dirichlet 角色，主角色 Gauss 和为 $\mu(q)$；由角色正交和 Cauchy，Gauss 系数绝对值和除以 $\phi(q)$ 至多 $\sqrt q$。$b$ 的两因子均 $>q$，**没有**单位类以外的 $b$ 质量。$A$ 中非单位的 $\Lambda$ 仅能来自整除 $q$ 的素数的幂，总量 $O(L^2)$（$q\le M$）。
- 无条件：对 $R=L^B$（$B$ 固定）及任意 $D>0$，两个误差都可取 $\ll_{\alpha,B,D} M L^{-D}(1+M|\beta|)$。对每 $\chi\bmod q$，Siegel–Walfisz 给 $\Lambda$ 前缀的主项 $v$ 或零；$v$ 很小时用平凡界。对 $b$，先固定 $Y<r\le\sqrt v$，在 $r<s\le v/r$ 上用普通素数版本的同一定理，其两端皆 $\ge M^\alpha$，故模数仍为允许的对数幂范围。主角色给 $F(v)$，非主无主项；误差和 $\ll M L^{-D'}\sum\log r/r$，能吸收任意预定对数。再 Abel 处理 $\beta$，以及前述 Gauss 系数。
- 在 Dirichlet GRH 下：$\Lambda$ 前缀的角色误差 $\ll \sqrt M L^2$；普通素数求和在 $r<s\le v/r$ 的角色误差 $\ll\sqrt{v/r}\,L^2$。因此 $b$ 的每角色前缀误差 $\ll M^{3/4}L^{O(1)}$，用 $\sum_{r\le\sqrt M}\log r/\sqrt r\ll M^{1/4}$。两端加法和误差分别 $\ll M^{1/2+o(1)}\sqrt q(1+M|\beta|)$ 与 $\ll M^{3/4+o(1)}\sqrt q(1+M|\beta|)$。主项对每个对数截断、每个 $q$ 是同一个 $f$。所用经典显式公式/PNT 条件估计见 Montgomery–Vaughan, *Multiplicative Number Theory I*, §13；普通 PNT 与 SW 为标准的无条件输入。

## 3. 主弧、奇异级数与绝对尾

取全部 $(a,q)=1,\ q\le R$，各半宽 $R/M$（环上含 $0$），其中 $2R^3<M$ 以保持不交。GRH 情形令 $R=M^\delta$，$0<\delta<\min(\alpha,1/20)$；在此范围，积分中用主项替换 $A B$ 的**逐 $N$** 总误差
$$\ll M^{3/4+(9/2)\delta+o(1)}=o(M).$$
理由：总弧长 $O(R^3/M)$，$\sqrt q(1+M|\beta|)\ll R^{3/2}$，另一因子或主项绝对值用 $O_\alpha(ML)$ 即可。无条件的 $R=L^B$ 时由前节任意对数精度使误差 $O_{\alpha,B}(M/L)$，不需要小弧也逐点可控。

求和 $a$ 给 $c_q(N)$（Ramanujan 和）。$V_1V_b$ 可积，延长 $\beta$ 到实轴的误差每系数 $\ll_\alpha M/R$，主积分由傅里叶卷积反演等于 $F(N)$（卷积连续且 $N\le M$）。对偶数 $N$，
$$\sum_{q\ge1}\frac{\mu(q)^2c_q(N)}{\phi(q)^2}=S(N),\qquad
T_N=\sum_{q\ge1}\frac{\mu(q)^2|c_q(N)|}{\phi(q)^2}\ll S(N).$$
绝对级数与有号级数在 $p\mid N$ 局部相同，在 $p\nmid N$ 的比值乘积为收敛的绝对常数（偶 $N$ 时 $2\mid N$）。用此绝对级数归一化得到随机平方自由 $q$，有 $\mathbb E\log q\ll \sum_{p\mid N}\log p/p+1\ll\log L$：$p\le L$ 用 Mertens，$p>L$ 用 $\sum_{p\mid N}\log p\le\log N$。因此 $q>R$ 的绝对尾 $\ll S(N)(\log L)/\log R$。这避免了把 $R=L^B$ 时的统一尾草率写成 $o_B(1)$；这里是 $O(1/B)$，可按目标误差选 $B$。总主弧贡献为
$$ S(N) F(N)+O_\alpha(MS(N)[R^{-1}+\log L/\log R])+o(M).\tag{5}$$

## 4. 小弧只由均方控制，例外指数如何产生

由 Dirichlet 逼近，非主弧 $\xi$ 有最简 $a/q$ 满足 $R<q\ll M/R$、$|\xi-a/q|\le 1/q^2$。可取逼近分母上限 $\lceil M/R\rceil$，故若 $q\le R$ 距离本应 $\le R/M$；所以不漏间隙。Vaughan 的素数指数和估计（[R. C. Vaughan, *The Hardy–Littlewood Method*, 2nd ed.](https://www.cambridge.org/core/books/hardylittlewood-method/5B45E102D5AFAD6FADDD66E4B510E7FA)，三素数定理章节）给
$$|A(\xi)|\ll (M q^{-1/2}+M^{4/5}+\sqrt{Mq})L^{O(1)}
\ll (M/\sqrt R+M^{4/5})L^{O(1)}.$$
于是小弧系数 $E_N=\int_{\mathfrak m}A(\xi)B(\xi)e(-N\xi)d\xi$ 满足
$$\sum_{N\in\mathbb Z}|E_N|^2
=\int_{\mathfrak m}|A B|^2
\ll \big(M^3/R+M^{13/5}\big)L^{O(1)}.\tag{6}$$
对 $R=L^B$，为给定误差、给定例外集对数幂选足够大的 $B$；对 $R=M^\delta$，各 $|E_N|>\eta M$ 的数目至多 $O_\eta(M^{1-\delta+o(1)})$。因为 $S(N)\gg1$、$N\asymp M$，该阈值可作为 $NS(N)$ 的任一固定小倍数。首先按 $\epsilon$ 取小固定 $\alpha$ 控制 (3) 及 $\log(1-\alpha)$，然后选 $B$ 或 $\delta$，再令 $X$ 大，由 (4)–(6) 证 (1) 两版本。条件版可取任意 $c_\epsilon<\delta$；不能将这条均方估计改读成“任一反例必不在例外集”。

## 5. 具体 0.79 上界以及最小剩余输入

若进一步依 [B32, §1–3](../32-large-prime-marker/B32/B32-grh-semiprime-sieve-and-marker-obstruction-zh.md) 的 GRH 切片上界，$r\le M^{.03}$ 的权贡献满足
$$\limsup Q_{\le M^{.03}}(N)/(NS(N))\le4\log(1/.97).$$
推法：对任意固定 $0<a<.03<b$，在 $r<N^a$ 用 (3) 的 $O(a)$，在 $[N^a,N^b]$ 用 B32 的 $4\log((1-a)/(1-b))$；B32 的 $\Lambda(n)\log r\cdot(r-2)/(r-1)$ 改为本项少量 $O(NS(N)/L)$（B29 §5；亦由 §1 上筛及 $\sum_r\log r/[r(r-1)]<\infty$）。顺次 $a\downarrow0$、$b\downarrow.03$，涵盖 $M\simeq N$ 的截断；两个端点 $n$ 与 $N-n$ 的 polylog 端区至多 $O(N L^{2-C})$（按 $n$ 唯一 $r,s$）。取 $\delta=.025$，对截断大因子项应用 (4)–(6)（固定足够小的误差）。合计上限常数 $\log(2\cdot .97)+4\log(1/.97)=\log2-3\log(.97)<0.785$；$O(X^{.975+o(1)})$ 可宽记为 $O(X^{.976})$，留下裕度即 (2)。这里的“截断大因子项”包括 $r>s$ 的镜像吗？**不包括**，全程严格 $r<s$，因此恰是 $\log2$ 而无多出的 2 倍。

具体作用：在 (2) 的良好 $N$ 上，若还证 $V(N)\le(0.21-\eta)NS(N)$（任一固定 $\eta>0$），则 B29 的条件下有正的真 Goldbach 主尺度。任意 $\epsilon$ 的稀薄例外版本对应预算 $1-\log2-\epsilon$。**要逐点，尚缺**：对固定每一目标 $N$ 的小弧系数真实单边上界（不需全弧绝对值小），以及同一 $N$ 上的 $V$ 正部或合并 $Q+V$ 的界。没有用 D3 的轨道或 D4 的二次符号虚构这个缺失的有号输入。

[复核代码](verify_d6.py)、[有限回执](d6-check.json)：独立枚举 $r<s$、无回卷积系数、有限小弧 Parseval 及 792 组局部 Euler 恒等式。它们不验证渐近结论或 GRH。