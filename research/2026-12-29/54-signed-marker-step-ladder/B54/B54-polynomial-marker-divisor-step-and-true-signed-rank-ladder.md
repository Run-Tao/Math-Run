# B54. 截断 divisor-step 的真实 polynomial-marker 主项与恒定有号 rank 信号（无 GRH）

接 [B53](../../53-semiprime-macroscopic-short-coupling/B53/B53-semiprime-deficit-forced-macro-positive-short-ramp.md)。本稿不需要半素数亏口或小的 $G_\Lambda(N)$。在普通 BV 水平以内，固定 polynomial marker tuple 的**全部子集和**精确控制同一真实 ramp 的符号主项。通过让这个主项与「只有已知小标记」时的逐样本符号相反，强制实际 prime $n$ 的 $P=N-n$ 含额外真正 polynomial 素因子，并有 **固定 NS 尺度的有号量**。它不是整体 $\mu(P)$ 的奇偶持平；仍不能从这些低阈值 signed moments 推出中心 $R(P)$ 的期望符号。

## 1. 真算术通用公式

沿 B53 的 $N$ 偶、$L=\log N$、$S=\mathfrak S(N)$、$w=\Lambda(n)$、$P=N-n$、中央整数区间 $I=\{N/L^{10}\le n,P\}$、$\sigma=1/4,\ y=e^{L^\sigma}$。保留原真实样本 $\mathcal C=\{n\in I,(P,N)=1,\mu^2(P)=1,P^->y\}$。

取固定 $j$ 个互不重叠的正幂素数区间 $\mathcal I_i=[N^{a_i},N^{b_i}]$，所有 $a_i\ge \epsilon_0>0$（这里 powers 与 threshold 可以是小的固定常数，不随 $N$ 移动），固定 $B=\sum_i b_i$。令 $u=\prod_i p_i$，$p_i\in\mathcal I_i$ 真实素数且 $p_i\nmid N$，可配任何 fixed 1-bounded tuple 权 $\xi(u)$（允许符号）。不同区间保证给定乘积的标号唯一。定义 $F_z(P)=\sum_{d|P}\mu(d)(z-\log d)_+$。设 $0<\theta<1/2$，$B+\theta<1/2$。再假设整个角盒中的每个子集的幂和与 $\theta$ 有固定 gap $c>0$（包括空集；不同子集可以位于阈值上下两边）。于是
\[
 \boxed{
 \begin{aligned}
 &\sum_{P\in\mathcal C}w(P)
    \sum_{\substack{u|P\\p_i\in\mathcal I_i}}\xi(u) F_{\theta L}(P)\\
 &\quad=|I|S\sum_{u}\frac{\xi(u)}{\prod_{p|u}(p-2)}
       \sum_{\substack{s|u\\\log s<\theta L}}\mu(s)
       +O_{A,\mathbf a,\mathbf b,\theta,c}(NL^{-A})\qquad(\forall A>0).
 \end{aligned}}\tag{1}
\]
注意本式保留 **$F_{\theta L}(P)$**，其中 divisor $d$ 可以与标记 $u$ 共享因子，不能假装相互独立，也不同于 B37 的 $F_{\theta L-\log u}(P/u)$（那里原本规定 $d\perp u$）。正是这里允许重叠，才出现截断子集 step，而不是只有正主项。

### 证明

先处理 rough mask/squarefree/unit，完全在真实序列而非 Cramér model。标记 tuple 数每个 $P$ 最多 $\prod_i\lfloor 1/a_i\rfloor=O_{\mathbf a}(1)$。因此：
- 原 rough 支撑下去掉 squarefree 多计整数 $O(N/y)$，权 $\ll L^2\tau(P)$ 乘固定常数；Cauchy 给任意 log 小。先将 divisor $d$ 限至 $(d,N)=1$、rough mask 中去除 $p|N$，放开 unit 只多 $n=q^k,q|N$ 的 $O(L^2)$ 非零权项，省幂。
- 对 $\Pi=\prod_{p\le y,p\nmid N}p$ 用 $\omega(v)\le J=\lceil C_A\ell\rceil$ 的 Bonferroni。与 B53/D13 同一 omission 估计 $NL^3(2\sum_{p\le y}1/p)^{J+1}/(J+1)!$ 吸收固定 marker tuple 数和 kernel；$v=N^{o(1)}$。所有 $u\perp v$，因为标记均为固定正幂。
- 展开实际留数 $n\equiv N\pmod q$，$q=[u,d,v]\le N^{B+\theta+o(1)}$ 且 $(q,N)=1$。每组 $u,d,v$ 均是 $q$ 的 divisor，给定 $u$ 的标记分配唯一，因此 per-modulus 重计至多 $\tau(q)^3$，不可对每个 marker 再分别付一个 BV 误差。权 $\xi(u)\log(N^\theta/d)$ 至多 $L$。按 B53/D13 的 divisor 权 cutoff 用普通最大 BV、区间两前缀差，替换为 $|I|/\phi(q)$ 总损 $O_A(NL^{-A})$。这里确是 $(B+\theta)<1/2$，不冒用 D14–D19 大模因子化，也不需要 GRH。

令 $X=N^\theta$。固定 $u,v$，分解 $d=s m$，$s=(d,uv)|uv$，$(m,Nuv)=1$，则平方自由导致 $\phi([u,d,v])=\phi(u)\phi(v)\phi(m)$。主部精确为
\[
 |I|\sum_u\frac{\xi(u)}{\phi(u)}
       \sum_{\substack{v|\Pi\\\omega(v)\le J}}\frac{\mu(v)}{\phi(v)}
       \sum_{s|uv}\mu(s)T_{Nuv}(X/s),\qquad
 T_Q(z)=\sum_{m\le z,(m,Q)=1}\frac{\mu(m)}{\phi(m)}\log(z/m).
\]
若 $z<1$ 定义为零。再写 $s=s_u s_v$，$s_u|u,s_v|v$；这一步**不能**像不含 polynomial 标记的 B53 直接令每个 $s$ 都在 $X$ 下。按 gap 假设：
- $s_u$ 在 $\theta-c$ 下，则所有 $s_v\le v=N^{o(1)}$ 使 $X/(s_u s_v)\ge N^{c/2}$；D13 的无条件 Euler 引理统一给 $T_{Nuv}(X/(s_u s_v))=\mathfrak S(Nuv)+O_D(L^{-D})$（$Nuv<N^2$）。
- $s_u$ 在 $\theta+c$ 上，则每个 $s_v$ 都使 $X/(s_u s_v)<1$，无项。
- 无未处理的阈值小窗，盒固定 gap。每个 $v>1$ 的主项因 $\sum_{s_v|v}\mu(s_v)=0$ 精确取消，而 $s_u$ 的 truncated step 留下。

误差绝对和由 $\sum_u|\xi(u)|/\phi(u)=O_{\mathbf a,\mathbf b}(1)$（固定幂 prime reciprocal measure）、$\sum_v \tau(v)/\phi(v)\ll L^{2\sigma}$、固定 $2^j$ 支付；可任意 log 小。仅 $v=1$ 主项留下，且 $\mathfrak S(Nu)/\phi(u)=S/\prod_{p|u}(p-2)$。证 (1)。

对于有限个不跨子集阈值的盒，公式可逐盒相加；若盒本身跨 hyperplane，不能援引 gap 版本直接作一致余量，此处不需要那个扩展。

## 2. 第一个真实宏观正冲量，不依赖 prime-pair 量

取两组真实标记（端点以精确幂定义）
\[
 r\in[N^{.19},N^{.23}],\quad p\in[N^{.06},N^{.09}],
 \qquad \theta_1=.05,\quad\theta_2=.10.
\]
$B+\theta_2=.23+.09+.10=.42<.5$，$r>\theta_2$，$p$ 完全位于两阈值之间，固定 gap。记 $M_+(P)=\#\{(r,p):rp|P,\text{指定两盒}\}\le 5\cdot16=80$，$H_+(P)$ 暂命名为有号函数 $F_{.05 L}(P)-F_{.10 L}(P)$（下文正部明确写作 $[H_+]_+$）。在 (1) 的子集 step：
\[
 S_u(\theta_1)=1,\quad S_u(\theta_2)=1-1=0 .
\]
由 ordinary prime reciprocal measures / Mertens，删有限 $p|N$ 的比例误差至多 $O(L N^{-\epsilon_0})$，两个区间 disjoint，
\[
 \sum_{P\in\mathcal C}w M_+(P) H_+(P)
 =\left[\log\frac{23}{19}\log\frac32+o(1)\right] NS.\tag{2}
\]
严格 $\log(23/19)\log(3/2)>.076$（每项取 $\log(a/b)=2\operatorname{atanh}((a-b)/(a+b))$ 的首个正项）。所以实际 $\sum w[H_+]_+\mathbf1_{M_+>0}\ge .076 NS/80+o(NS)=.00095 NS+o(NS)$。

逐样本判别：设 $K(x)=(.05-x)_+-(.10-x)_+$，为负常数再单调增至零。若只有已知小标记 $p$（其它均 $>N^{.10}$），则 $H_+/L=K(0)-K(\log p/L)\le0$。所以正 H 必有至少另一素因子 $q\le N^{.10}$，不同于 $p,r$。三者乘积 $\le N^{.42}$，中央 $P\ge N/L^{10}$，必还有另一因子，故 **$\omega(P)\ge4$**。

从 B53 §3 的统一 absolute transfer（不是中心 D10 的偷换），真实径向 $s,t$ 在 $[.001,.999]$，故取原可执行 $K_*=20000,\alpha_*=10^{-5000}$，删除 $k\ge K_*$ 或 $\log P^-/L<\alpha_*$ 的真实 rough 权 $|H_+|$ 总量 $<10^{-6}NS+o(NS)$。本处先以 $M_+\le80$ 提取**不含 marker 重数**的实际正预算，尾估计不再乘80，故更安全。删反射 proper powers 省幂。于是逐个足够大偶数，在 $M_+>0,\ 4\le\omega(P)<K_*,\ P^-\ge N^{\alpha_*},\ H_+>0$ 的实际真素数样本中，
\[
 \sum \Lambda(n)[H_+(P)]_+\ge .0009 NS.
\]
因此至少 $0.009\,2^{-K_*}NS/L^2$ 个不同真素数 $n$，有这两个真正较大幂标记、额外 $q\le N^{.10}$、有限 rank、非 dust。用 $|H_+|\le .10L\,2^{K_*}$，$\Lambda\le L$ 即可。

## 3. 第二个真实宏观负冲量：标记子集跃变强制再添一个因子

取三组 disjoint 真素数标记
\[
 r\in[N^{.15},N^{.24}],\quad
 p_1\in[N^{.025},N^{.045}],\quad
 p_2\in[N^{.055},N^{.075}],
 \qquad \theta_1=.077,\quad\theta_2=.125.
\]
$B+\theta_2=.24+.045+.075+.125=.485<.5$，$r>\theta_2$，两个 $p_i$ 各自**低于** $\theta_1$，但它们乘积幂和 $\in[.080,.120]$ 完全在两阈值之间（最小 gap .002）。$M_-(P)$ 是这些指定真实 tuple 数 $\le6\cdot40\cdot18=4320$，设有号 $H_-(P)=F_{.077L}(P)-F_{.125L}(P)$。在 (1) 的两个子集 step：
\[
 S_u(\theta_1)=1-1-1=-1,\quad S_u(\theta_2)=1-1-1+1=0 .
\]
因此
\[
 \sum_{P\in\mathcal C}wM_-(P)H_-(P)
 =-\left[\log\frac85\log\frac95\log\frac{15}{11}+o(1)\right] NS.\tag{3}
\]
三 log 的首项下界 $6/13,4/7,4/13$，积 $96/1183>.08$。所以真实负预算去重后 $\sum w[-H_-]_+\mathbf1_{M_->0}\ge .08 NS/4320+o(NS)=NS/54000+o(NS)$.

逐样本符号恰相反：如果所有 $\le N^{.125}$ 的素因子仅两个已知 $p_1,p_2$，其子集 ramp 可直接计算，令 $x_i=\log p_i/L$，
\[
 H_-(P)/L=K(0)-K(x_1)-K(x_2)+K(x_1+x_2)
 =x_1+x_2-.077\ge .003.
\]
$K(x)=(.077-x)_+-(.125-x)_+$，前两个单项为同一负常数；何时含二元子集是本式关键。故实际负 H 必有至少第三个不同素因子 $q\le N^{.125}$，不同于所有指定标记。$r p_1 p_2 q\le N^{.485}$ 与中央 P 同阶矛盾若没有再一个因子；所以 **$\omega(P)\ge5$**。这一结论不是对「恰5或6因子」或它们的奇偶比例作断言。

B53 的统一 tail 仍适用 $\eta=.001$；先去掉 marker 重数再删高阶或过小角，少于 $10^{-6}NS+o(NS)$，除 proper powers，保留
\[
 \sum_{\substack{M_->0,\ H_-<0,\ 5\le\omega(P)<K_*\\
               P^-\ge N^{\alpha_*},\ n\text{ 真素数}}}
       \Lambda(n)[-H_-(P)]\ge 1.7\cdot10^{-5}NS .
\]
由 $|H_-|\le.125L\,2^{K_*}$，存在至少 $1.36\cdot 10^{-4}2^{-K_*} NS/L^2$ 个不同真素数样本，含这三个指定的大幂标记、一个额外因子 $\le N^{.125}$ 及至少再一因子，全部 prime factors $>N^{\alpha_*}$。常数很保守但非零，$\alpha_*,K_*$ 均固定，绝非默认 subpower dust。

### 一般的 rank 反号机制

若固定一组 $k$ 个 marker subsets，其全部 proper 子集幂和都小于 $\theta_1$，而总和在 $(\theta_1,\theta_2)$，其它指定 marker 都大于 $\theta_2$，则
\[
 S_u(\theta_1)=-(-1)^k,\ S_u(\theta_2)=0.
\]
只有这 $k$ 个 subthreshold factors 时，真实 ramp 差 $F_{\theta_1L}-F_{\theta_2L}$ 等于
\[
 (-1)^k(\log u_{\rm small}-\theta_1 L)
\]
（用 $k\ge1$ 时全子集交错和0）。恰与 (1) 的真实平均符号相反。只要共同模数指数 $B+\theta_2<.5$，就强制额外小于 $\theta_2$ 的实际因子。这里是**局部 marker rank 的反号**，不是对所有因子的整体 Möbius sign 估计。任给固定 k 可选很小但正的分离盒，有限常数依赖 k，不能让 k 随 N 增长。前两例特意选较大的固定宏观标记，而不是为每个 k 一直缩至亚幂。

## 4. 当前用途及精确剩余

B53 的整体 H 归一主项为零，所以与低 prime-pair 假设下的真实 semiprime 负份额相抵；本稿在同类真正有号回路中注入已知 marker，主项由子集 step 决定，可以**无条件**得到有正或负的实际宏观样本。除先有局部无符号存在之外，多得「若还没有 extra factor，逐样本 sign 与整个 actual mean 矛盾」，因此必须添因子。这可用于 A/F/C 的约束和新的局部 signed optimization。

这些例子没有钉住额外大 factor 的个数奇偶，特别不能将 $H_+>0$（其四因子子层可有利）直接换成 $R(P)$ 的负部。要支付中心 Goldbach 的常数预算，还需要将实际 positive ranks 投到精确 even favorable angular sector，或从另一条真算术信息限制 competing odd ranks。式 (1) 的条件 $B+\theta<.5$ 也明确说明，不能直接令两标记总幂 $>.5$ 再声称 BV 已控制；例如真实两大素因子和近半的 reflected cofactor 仍缺新的分布输入。

附 \`verify-B54.mjs\`：实际 V8 有限精确 step/pointwise sign、gap、指数、log 首项下界及一般 rank 反号式。无 Lean run；有限检验不代替解析 BV/D9/D11。