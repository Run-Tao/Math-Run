# D4：指定同余纤维内的真实陈筛质量，以及乘积二次符号的谱间隙

2026-12-29。**无 GRH**。D1–D3 的原命题只保证“许多”因子剩余类，本稿的关键增量是：在指定的端点/乘积剩余类上取得同一粗糙样本的下界；把几乎所有模数的结果送回所有小模数；因而真正的半素数支在 Goldbach 稀薄时也不能一致模拟任何一组低导子二次符号的固定符号。此处“符号”是 Dirichlet 特征，**不是** Liouville 函数，不能拿来宣布筛法奇偶障碍已破。

## 1. 同一个真实样本，不能每个模数另造权

$N$ 偶且充分大，$L=\log N$, $\gamma=1/10.93$, $z=N^\gamma$，$S(N)=2C_2\prod_{\ell\mid N,\ell>2}(\ell-1)/(\ell-2)$，$H_N=S(N)N/L^2$。定义 $\mathcal C_N$ 为所有真实整数 $m=N-p$ 满足：

- $p$ 是素数、$p\nmid N$，$p,m\ge N^{1/3}$；
- $m$ 平方自由、$\Omega(m)\in\{1,2\}$，并且每个素因子 $\ge z$。

$\mathcal T_N=\{m\in\mathcal C_N:\Omega(m)=2\}$ 是**恰有两个相异真素因子**的支，$G$ 是按首端计的全部纯素数对数，所以 $|\mathcal C_N\setminus\mathcal T_N|\le G$。样本随 $N$ 变化，但**不随 $q$ 变化**。

记 $X=N^{1/37}$，
$$\mathcal U_N(q)=\{v\bmod q:\gcd(v(N-v),q)=1\},\quad
A_N(q)=|\mathcal U_N(q)|=q\prod_{\ell\mid q}(1-\nu_N(\ell)/\ell),\quad
\nu_N(\ell)=1_{\ell\mid N}+2\,1_{\ell\nmid N}.$$
$U_q$ 为 $\mathcal U_N(q)$ 上的均匀概率分布。（固定单位 $a\bmod q$，指定 $rs\equiv v$ 就唯一规定 $s\equiv v/a$，而不规定 $a$ 本身。）

**定理。** 存在绝对常数 $0<c<C$ 和一组模数 $\mathcal Q_N\subset[1,X]$，其补集有 $O(X/L^5)$ 个，且可取 $\mathcal Q_N$ **包含每个** $q\le L^4$。有 $|\mathcal C_N|\le C H_N$，且对每个 $q\in\mathcal Q_N$、**每个** $v\in\mathcal U_N(q)$，
$$\#\{m\in\mathcal C_N:m\equiv v\bmod q\}\ge c H_N/A_N(q). \tag{1}$$
对所有 $m\in\mathcal C_N$，$p$ 及 $m$ 的素因子均大于 $q$，故其像一定在 $\mathcal U_N(q)$ 中。没有宣称所有多项式模数都好。$L^4$ 不是优化指数。

### 原文核验

Lu–Cai, *Chen's theorem in arithmetical progressions*, Sci. China Ser. A 42 (1999), pp.561–569，[期刊原文扫描](https://files.sciengine.com/pdfs/1006-9283/F7uXvE8XGALZNrTfe.pdf)。用**定理 2 式 (0.3)** 的定量表述，不使用摘要对固定 $N$ 的“无穷多个解”措辞。对除 $O(X/L^5)$ 个坏模数外的各 $q\le X$，$p\equiv N-v$, $m\equiv v$ 的 Chen 型计数 $\ge 0.001 C(N,q)N/(\phi(q)L^2)$；坏模数由引理 4 的最大剩余类误差控制，§3 式(3.2)、(3.6)、(3.9)后的余项统一于代表类。归一化为
$$ C(N,q)=C_2\prod_{\ell\mid Nq,\ell>2}\frac{\ell-1}{\ell-2},\qquad
\frac{C(N,q)}{\phi(q)}=\frac{S(N)}{2A_N(q)},$$
后一式逐素数可验。

这里不能只靠定理 2 的结论强加粗糙性。引理 5 的证明（原扫描 p.564–565）以 $\sum_{(m,P(z))=1}\lambda(m)$ 计数，$\lambda(m)=1_{\Omega(m)\le2}$，再限制 $(m,Nq)=1$、插入 $\mu^2(m)$，得到实际估计的筛权下界，误差 $O(N^{1-\gamma})$。在该受限集合上每一项筛权被平方自由的粗糙 $P_2$ 指示函数上界；§3 (3.1)、(3.4)、(3.7)、(3.13)、(3.14) 对该组合给出上述主量。参数是 $z=N^{1/10.93}$、切换点 $N^{1/3.3}$（印刷原件；文本 OCR 会把后者错作 $N^{1/3}$）。$m\equiv v$ 单位自动和 $q$ 互素，$p\mid N$ 至多 $O(\log N)$ 项；若 $p\nmid N$ 则 $(m,N)=1$。平方因子 $d^2\mid m,d\ge z$ 累计 $O(N^{1-\gamma})$，去掉两端至多 $O(N^{1/3})$。这些全球粗误差仍比**单个类**的最小主量 $N^{1-1/37}/L^2$ 小一个幂次，故仍得 (1)（取略小的绝对常数）。这与 D1 中 BJS 的 $N^{1/8}$ 是不同的粗糙阈值，不能混用。

上界 $|\mathcal C_N|\ll H_N$：取 $w=N^{1/200}<z$。每个样本通过 $p,N-p$ 两线性式的所有小素数筛；D1 §3 的区间 Selberg 上界和局部因子给 $\ll N\prod_{\ell<w}(1-\nu_N(\ell)/\ell)\ll H_N$。因此归一化的真实概率分布满足 $\mu_{\mathcal C,q}(v)\ge (c/C)U_q(v)$。

### 从“几乎所有模数”降回“每个小模数”的精确提升

若 $q\mid k$，$\mathcal U_N(k)\to\mathcal U_N(q)$ 满射且每纤维恰有 $A_N(k)/A_N(q)$ 个点。理由：已有素数幂的每级提升不引入新限制，新素数幂的可选剩余类个数与原类无关，CRT 给乘积。若 $q\le L^4$，$[1,X]$ 中的倍数 $\lfloor X/q\rfloor\ge X/L^4-1$ 多于所有例外 $O(X/L^5)$；所以有至少一个好倍数 $k$。只用**这一个** $k$，在 $v$ 所有可容许提升上加 (1)，得 $c H_N/A_N(q)$。提升类互不交；所用是真正同一 $\mathcal C_N$，不会因 $k$ 改变定义。不能把此论证用于任一固定正幂范围，其中的单个模数或许没有非例外倍数。

## 2. 真实半素数的二次符号不能定号

取 $q\in\mathcal Q_N$，选 $q$ 的任意非空组不同的素因子 $J$，全 $\ge5$。在单位上令 $\chi(v)=\prod_{\ell\in J}(v/\ell)$（Legendre 符号）。令 $m_\chi=\mathbb E_{U_q}\chi$。CRT 精确给出
$$m_\chi=\prod_{\ell\in J}
\begin{cases}0,&\ell\mid N,\\
-(N/\ell)/(\ell-2),&\ell\nmid N.\end{cases}$$
因为 $\ell\nmid N$ 时允许所有非零类除 $N$，去掉的那一项恰为 $(N/\ell)$。故 $|m_\chi|\le1/3$。$U_q$ 下 $\chi=+1$ 和 $-1$ 各有概率至少 $1/3$。由 (1)，$\mathcal C_N$ 在两端各至少 $cH_N/3$ 个样本。若 $G\le cH_N/6$，删去全部纯素数对后，$\mathcal T_N$ 在**两端各有** $\ge cH_N/6$ 个真样本。再用 $|\mathcal T_N|\le C H_N$，
$$\left|\frac{1}{|\mathcal T_N|}\sum_{rs\in\mathcal T_N}\chi(r)\chi(s)\right|
\le 1-\frac{c}{3C}.$$
同一个 $\mathcal T_N$、绝对谱间隙，在所有上述 $q,J$ 上统一。同时性是对每个投影的陈述，并不声称所有标记相互独立。$\ell=3$ 不可无条件加入：若 $3\nmid N$，模 3 的允许乘积类只有一个，Legendre 符号确定，给出直接反例。即使全局 $G$ 很小，**单个** $\mathcal T_N(v)$ 下界也只能由 $cH_N/A_N(q)-G(v)$ 给出，不得平白保留所有纤维。

若某个 $N$ 真有 $G=0$，则每个允许的 $v$ 皆由至少 $cH_N/A_N(q)$ 个真实 $rs$ 表示。对于任意指定的各 $\ell\in J$ 符号表，均可在每个 $\ell\ge5$ 处选一个有该符号、且非 $0,N$ 的类（每种符号原有至少两类）；CRT 补齐其它因子，得到至少一个允许 $v$。各符号组合在同一批真实 $r,s$ 中出现。即使如此，每一个 $rs$ 都有 $\lambda(rs)=+1$，故这与改变因子数奇偶的所需估计是两码事。

## 3. 指定乘积类也有真正质数矩形

固定好 $q$ 及 $v$，若当地 $G(v):=\#\{m\in\mathcal C_N\setminus\mathcal T_N:m\equiv v\bmod q\}<cH_N/(2A_N(q))$，则当地真半素数总数 $\gg H_N/A_N(q)$。重做 D1 §3 的上界：小因子 $r\ge N^\gamma$，$q\le N^{1/37}$ 使 $\log(R/q)\ge(\gamma-1/37)L$；固定 $r$，$H=\lceil N^{2/3}\rceil$ 的 $p$ 区间留 $H/(rq)\gg N^{1/6-1/37}$ 的 $s$ 参数宽度，所有余因子均超过上筛截断。其他局部因子与 D1 完全一致，逐细格上界为 $C S(N)H/(L^3\phi(q)A_N(q))$。固定 $v$ 后只有 $\phi(q)$ 个 $(a,b)$，均为 $(a,v/a)$。两端短格与全部壳相加给 $\ll(\eta+H/N)H_N/A_N(q)$，所以小绝对 $\eta$ 后可留中心 $p$。由同一容量计数，至少 $c' L\phi(q)$ 个不同 $(j,a)$ 的中心真实边数各 $\gg H_N/(L\phi(q)A_N(q))$。

这些格中 D2 的真实素数图仍有密度 $\gg1/L$；$m_{\rm left}\gg N^{\gamma-1/37}/L^2$，$m_{\rm right}\gg N^{1/2}/(qL^2)$。D2 的不放回平均与 D3 的两尺度 Roth 瓷砖因而逐格适用：存在同余 $(a,v/a)$ 的完整素因子矩形，及横纵均三项等差的 $3\times3$ 素因子阵列，所有交叉的 $p$ **都在预先指定的 $N-v\bmod q$ 类中**。绝不是预先任意指定 $a$ 都行，更不是存在 $p+p'$。局部 $G(v)$ 大则直接得到该类的真素数对，不用假设全局稀薄。

[Lean 4.19](ChenSigns.lean) 已编译验证删除有限总质量后二侧符号计数不等式（未形式化陈筛）。[有限验证](verify_d4.cjs) 验 CRT 等纤维及符号均值；[回执](d4-check.json)。这些只验证有限代数公式。D4 的价值是给真实有号相位测试一个严格的低导子基准；没有控制高频零点相位、Liouville 符号或证明常数级所需的独立相关性。