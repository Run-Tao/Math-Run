# D8：每个偶数的无条件六因子正预算上界

**结论。** 沿用 [D7](D7-fixed-layers-and-favorable-four.zh.md) 的真实非负层 \(T_k^\pm\)、实角积分 \(c_k^\pm\) 和偶数奇异级数 \(\mathfrak S(N)=2C_2\prod_{\ell|N,\ell>2}(\ell-1)/(\ell-2)\)。对每个固定 \(k\ge2\)，
\[
 \limsup_{N\to\infty,\ 2\mid N}\frac{T_k^\pm(N)}{N\mathfrak S(N)}\le 4 c_k^\pm .
 \tag{1}
\]
**逐个目标整数，无异常集，不假设 GRH**。非负子集（例如 B29 unmarked）同样受控。未给目标 \(N\) 的渐近等式；常数/阈值依 \(k\)，不交换 \(k\to\infty\)。第2节专对 \(k=6\) 得可认证的严格数值上界。另在 \(k=2\) 恢复 \(\limsup Q/(N\mathfrak S)\le4\log2\) 的无条件版本；它仍大于 1。本文的 sieve 是标准技术在这些 specific signed-ramp 分层上的应用，不将 convolution BV 称为新定理。

## 1. 无条件多素数矩形的 progression 大筛

设 \(L=\log N\)，暂限 \(p_i>N^\alpha\)，固定 \(0<\alpha<1/k\)。取 k 个乘法比至多 \(1+L^{-4}\) 的素数区间 \(I_i\subset[A_i,2A_i]\)，其中 \(A_i\gg N^\alpha,\ \prod A_i\ll_k N\)。盒内不强加排序；每个变量权为素数指示函数，不含真幂。设 \(M_0=\prod_i\#\{p\in I_i\}\)，\(C_q(a)=\#\{(p_1,\ldots,p_k)\in\prod I_i :\prod p_i\equiv a\bmod q\}\)。每个 \(H>0\) 有 \(B=B(H,k,\alpha)>0\)，统一
\[
 \sum_{q\le D}\tau_3(q)\max_{(a,q)=1}|C_q(a)-M_0/\phi(q)|\ll_{\alpha,k,H} N L^{-H},
 \quad D=N^{1/2}L^{-B}. \tag{2}
\]
这里 \(D\) 是平方权展开后的模数，不是 Selberg 权本身的长度。

**证明 (2)。** 先去 \(\tau_3\)。单位 character orthogonality 精确展开 \(C_q(a)\)。主角色：\(\prod p_i\) 与 q 不互素的元组至多 \(\ll_k N^{1-\alpha} L^{O(k)}\)：在某个 \(I_i\) 中指定一个整除 \(q\) 的素数（\(\ll L\) 种），其余变量放宽到整数。除以 \(\phi(q)\) 后所有 q 总和省幂。

对非主角色 \(\chi\bmod q\)，记原始导子 \(r>1,\ q=hr\)。由于 \(\chi^*\) 自身在与 r 不互素处为零，有 \(\chi(n)=\chi^*(n)1_{(n,h)=1}\)，不要求 \(h,r\) 互素；\(1/\phi(hr)\le1/[\phi(h)\phi(r)]\)。若 \(r\le L^J\)，任一素数区间上的非主 \(\chi^*\) 和由 Siegel–Walfisz 与分部求和为 \(O(A_iL^{-K})\)，固定 \(J,K\) 任意（区间用两前缀差，\(A_i\gg N^\alpha\)）。额外删 \(p|h\) 只损 \(O(L)\)；其余段平凡，故一个角色的乘积为 \(O(NL^{-K}+N^{1-\alpha}L^{O(k)})\)。所有小导子归一化权重总和 \(\ll L^{J+1}\)，选足够大 \(K\)。

余取 \(r\sim R>L^J/2\)。将盒分为两个非空组，其系数分别是 prime tuples 按乘积计数，支持 \([1,X],[1,Y]\)，取 \(X,Y\) 为各组上端点之积，\(XY\ll_k N,\ \min(X,Y)\gg N^\alpha\)。每项绝对值 \(\le k!\)：给定一个整数，其具有指定数目素因子的有序分解只差排列；乘 \(1_{(n,h)=1}\) 后平方和仍 \(\ll_k X,\ll_k Y\)。固定 h，乘法大筛
\(\sum_{r\le 2R}(r/\phi(r))\sum^*_{\chi\bmod r}|\sum_{n\le X}u_n\chi(n)|^2\ll(X+R^2)\|u\|_2^2\)
及 Cauchy 给该导子块（去 h 的权）的归一和
\[
 \ll_k \frac{\sqrt{XY}}R\sqrt{(X+R^2)(Y+R^2)}
 \ll_k N/R+N^{1-\alpha/2}+\sqrt N R.
\]
因此 \(L^J\ll R\le D\) 各块有任意所需对数节省，选 \(J,B\) 足够大，\(\sum_{h\le D/R}1/\phi(h)\ll L\)，再和 \(O(L)\) 块。估计全过程忽略 \(\overline\chi(a)\) 相位，用绝对值，故统一 reduced \(a\)，包括随 \(N\) 变的 \(a=N\bmod q\)。

最后 \(\tau_3(q)\le L^E\) 用已经证明的 stronger-log 估计。尾部用每整数的真素因子排序至多 \(k!\)，故 \(C_q(a)\ll_k N/q+1\)，以及 \(M_0/\phi(q)\ll_k NL/q\)。由 \(\tau_3^2\le \tau_9,\ \sum_{q\le D}\tau_9(q)/q\ll L^9\)，加权高尾 \(\ll_k NL^{10-E}\)。先按 \(H\) 选 \(E\)，再选 \(J,B,K\)。这证 (2)。相关原始论文的 products-of-primes BV 路线见 [§3, Bounded gaps between products of distinct primes](https://link.springer.com/article/10.1007/s40993-017-0089-3)；这里直接给出需要的矩形、统一留数和 divisor-weight 版本。

**Selberg 转换。** 用 [B32 §1.2–1.3](../32-large-prime-marker/B32/B32-grh-semiprime-sieve-and-marker-obstruction-zh.md) 的 *同一* exact weights：\(z=\sqrt D,\ |\lambda_d|\ll L,\ d\le z,\ (d,N)=1\)，主二次型恰为 \(1/G_N(z)=(4+o(1))\mathfrak S(N)/L\)。对 \(N-P\) 是 \(>z\) 的素数，\(1\le(\sum_{d|N-P}\lambda_d)^2\)。扩展成全盒非负平方，\([d,e]=q\le D\)；squarefree q 的有序 \(d,e\) 数不超过 \(3^{\omega(q)}=\tau_3(q)\)，由 (2) 统一误差 \(O(NL^{-H+2})\)。故该盒“反射为真素数”的元组数
\[
 \le M_0/G_N(z)+O(NL^{-H+2}). \tag{3}
\]
注意 (3) 不把 level \(N^{1/2}\) 当成能用下筛证素性的 level。奇异级数包含所有 \(\ell|N\)；统一 \( \mathfrak S(N)G_N(z)=\log z+O(\log L)\) 来自 B25，而非假设局部独立。

**几何及边缘。** 对 \(\pm R_k\) 正部作此处唯一方向的上包络。其度数一、在对数坐标 \(k\)-依赖 Lipschitz，每盒幅度 \(O_k(L^{-4})\)，上界 \(O_k(L)\)。全盒数 \(O_k(L^{5k})\)，可自由选 \(H\) 吸收盒数和权。求和时使用所有有序元组除以 \(k!\)，只在 overcount 中允许重复素数；把 \(\prod p_i\le N\) 放至 \((1+O_k(L^{-4}))N\) 的额外项 \(O_k(NL^{-3})\)，因为每个整数至多 \(k!\) 元组、权 \(O_k(L)\)。最小素因子 \(\ge N^\alpha\) 下非 squarefree 产品数 \(\ll N\sum_{m\ge N^\alpha}m^{-2}\ll N^{1-\alpha}\)。故普通素数乘积的盒主质量除以 \(k!\) 为 \((c_{k,\alpha}^\pm+o(1))N\)（\(c_{k,\alpha}^\pm\) 是角积分限制全部 \(t_i\ge\alpha\)），见 D7/F4 的 PNT 与首 \(k-1\) 因子 \(dp/p\) 连乘；积端 \(P=o(N)\) 可先截 \(P\ge\delta N\)，再 \(\delta\downarrow0\)，在 \(p_i\ge N^\alpha\) 此遗漏 \(\ll_{\alpha,k}\delta N\)（固定前 \(k-1\) 个，末素数粗 PNT 与 \(w\ll L\)）。反射 prime 乘 \(\Lambda\le L\)。\(N-P\le N/L^{10}\) 和非素真幂在原始统计分别仅 \(O_k(NL^{-8})\)、\(O_k(\sqrt N L^{O(1)})\)，因原始 \(P\) 唯一分解且 \(w=O_k(L)\)。不用对 \(\prod p_i\) 和 \(N-P\) 假设独立。D7 §1 已有无条件逐 N 真双线性上筛清除 \(p_1<N^\alpha\)，代价为
\(O_k(\alpha(1+\log(1/\alpha))^{k-2}N\mathfrak S(N))+o(N\mathfrak S(N))\)，其常数与小 \(\alpha\) 无关。先固定 \(\alpha\) 再送零得到 (1)。限制任意有 Jordan 边界的固定角域，证明相同（加厚边界微层）；所有常数仍按固定域和固定 k 使用。

## 2. 六因子：不靠抽样的有限常数

设六个有序正数为 \(a\le b\le c\le d\le e\le f\)。二重差分
\((u)_+-(u-a)_+-(u-b)_++(u-a-b)_+\) 是三角/梯形帐篷，令
\(K_{a,b}(\Delta)=\min(a,((a+b-|\Delta|)/2)_+)\)，上式为 \(K_{a,b}(2u-a-b)\)。再按后四个因子的符号合并互补项：全同号为 0，四种 1 对 3 配对的帐篷以负号出现，三种 2 对 2 帐篷以正号出现；因此逐点
\[
 (R_6)_+\le 2[K_{a,b}(f+e-c-d)+K_{a,b}(f+d-c-e)+K_{a,b}(f+c-d-e)].\tag{4}
\]
这只是一边界，未将负项符号平均化。六数相等时右端为 \(6a\) 且达到，可作尺度检验。

使用 [F4 立方体参数](../F-independent-audit/F4-real-mean-obstruction-test.md)，令 \(f=1,\ e=x,\ d=xD,\ c=xC,\ b=xB,\ a=xA\)，
\(D=y,\ C=ty,\ B=sty,\ A=vB\)。五个比 \(v,s,t,y,x\in[0,1]\)；\(c_6^+\) 的被积式为 \( (R_6)_+ /[a(1+x(1+D+C+B+A))]\)，测度为这五个比的普通体积。将 \(K/a\) 写为 \(\int_0^1 1_{|\Delta|/x\le B+A(1-2h)}dh\)，设 \(w=1/x,\ S_0=1+B+C+D\)，并只在有利的 upper 方向舍去分母中的 \(A\)。于是 (4) 的积分进一步至多
\[
 2\!\!\int_{[0,1]^5}\sum_{T\in\{C+D-1,\;1+C-D,\;1+D-C\}}
 \int_{\substack{w\ge1\\|w-T|\le B[1+v(1-2h)]}}
       \frac{dw}{w(w+S_0)}\,dv\,ds\,dt\,dy\,dh. \tag{5}
\]
它不含 \(1/a\) 奇点，且 \((s,t,y)\) 格子内 \(T\) 的极值均能由单调性表示。没有未核的经验分布。

[全整数验证器](verify_d8.py) 对 (5) 作逐盒向外上界：
1. \(s,t,y\) 各等分 \(M\) 份，\(v,h\) 各等分 \(B_0\) 份。后两维影响阈值仅通过 \(1+v(1-2h)\)：每盒取上端，若 \(1-2h\) 为负即用 v 的下端，再向上圆整到 \(1/R\) 单位，按相同阈值的精确频数汇总。
2. 在 \(s,t,y\) 盒上取 \(B\) 上端、\(S_0\) 下端，并取各 \(T\) 的上下端。特别 \(C-D=-(1-t)y\)，不能把两个相关量当作独立样本。下界、上界分别向下、向上圆整到 \(1/G\)，使每个 \(w\) 区间外扩。若上端≤下端则用零宽区间。
3. 在每个 \(w\)-网格 \([i/G,(i+1)/G]\)，对 \(j/G\le S_0\) 的积分上界是 \(G/[i(i+j)]\)，再取 \(\lceil KG/[i(i+j)]\rceil/K\)；整数前缀和求任意整格区间，乘盒数和频数、求和即可。所有圆整均向外。
4. NumPy 只用于定长整数向量：本次参数满足 \(KG<2^{63}\)、中间乘法界及 \(6KM^2 B_0^2<2^{63}\)，每个固定 y 层的整数和不会溢出；最外围总 numerator 用无上限 Python int。小网格亦可逐项核对。最终基于整数分子分母比较，不以浮点值形成证明。

结果见 [回执](d8-check.txt)。因此这是每一个充分大偶数的、关于真实素数反射的一个固定层的额度上界，不是随机样本，未声称 \(Q+V\) 整体低于 1。单独控制六因子，即使降到真实大多数目标的 \(\approx .11\)，也不能支付未知的 semiprime 和所有更高偶层；本上筛绝不能换向推出 \(W_4\) 的逐点下界。


第一组已跑的较快参数 \(M=100,B_0=56,R=64,G=512,K=2^{28}\) 给
\[
c_6^+\le 110798851231689068/841813590016000000<0.13162;
\quad \limsup T_6^+/(N\mathfrak S(N))<0.52648 .
\]
门槛由 Siegel–Walfisz 引入无效常数，故不能据此宣称某个给定小偶数已经处在渐近范围。更细网格如另有验证数值，以回执的实际整数为准。[SixFactorTents.lean](SixFactorTents.lean) 在 Lean 4.19.0 已运行，形式化任意有序非负整数上的两因子帐篷、互补分组后六阶正部的三个正帐篷上界；无 sorry，依赖 propext, Quot.sound。它不形式化解析大筛证明，也不代替网格回执。
