# 真 Λ ：第一圈有理壳的低乘积导子扇区可无条件剥离
2026-12-29 / B线第二轮 / 内部研究稿
本节不建立整个小弧的逐点下界。它把第一圈剩余的有号平方项拆成乘积特征导子扇区，严格获得若干 $5/6$ 尺度内的无条件界，不要求 GRH 或素数相关猜想。与前一份 Euler 局部迹的证书相呼应：保留真实乘法支撑，利用特征导子约束；这里的输入是真 $\Lambda$，不是任意拟造素数。

## 1. 设定、两种无条件结论
设 $X\le N\le 2X$（可限制偶数），$Q=X^{1/4}$，$3Q/2<q\le 2Q$；取固定、与 $N$ 无关的实有界光滑权 $V$，支撑于 $[0,4]$。用弧度，$e_q(n)=e^{2\pi in/q}$，$S(\beta)=\sum_n f(n)e^{in\beta}$，$f(n)=\Lambda(n)V(n/X)$，窗口 $|\beta|\le Y/X$，$Y\ge1$。既约分子平均 $U_q^*=\varphi(q)^{-1}\sum_{a\bmod q}^*S(2\pi a/q+\beta)$，$D_{q,a}=S(2\pi a/q+\beta)-U_q^*$。

先去掉 $p\mid q$ 的素数幂（第4节证明误差小）。在单位支撑 $(n,q)=1$ 后令 $D^0_{q,a}$ 为中心化残差，展开 $D^0_{q,a}=\varphi(q)^{-1}\sum_{\chi\ne1}A_{q,\chi}\chi(a)$。其中
\[
W_{q,\chi}(\beta)=\sum_n f(n)\chi(n)e^{in\beta},\qquad
A_{q,\chi}=\tau_q(\bar\chi;1)W_{q,\chi},
\quad \tau_q(\xi;h)=\sum_{a}^*\xi(a)e_q(ha).
\]
约定 $A_{q,1}=0$。定义 $H_{\le T}(N)$ 为单位残差平方的双特征展开里所有 $\operatorname{cond}(\chi\psi)\le T$ 项求和，并带真目标相位及积分（下节确式）。另定义 $H_{\le T}^{[G]}(N)$：只保留两输入导子 $r=\operatorname{cond}\chi,s=\operatorname{cond}\psi$ 皆满足 $(r,N),(s,N)\le G$ 的这些项。则对任意 $\varepsilon>0$：
\[
|H_{\le T}^{[G]}(N)|\ll_{\varepsilon,V} X^\varepsilon G T^{3/2}\frac{XY}{Q},
\qquad
\frac1X\sum_{X\le N\le2X}|H_{\le T}(N)|\ll_{\varepsilon,V}
X^\varepsilon T^{3/2}\frac{XY}{Q}.
\]
这些复数值绝对界也适用于实部。有号总式是实数，不依赖其分扇区的实性。若仅选模数 $(q,N)\le G$，无需限制输入导子，同样得到第一条界。$T=1$ 即整个共轭配对 $\psi=\bar\chi$。当 $Y$ 为对数幂，$GT^{3/2}\le X^{1/12-\delta}$ 时第一式有正的指数节省于 $X^{5/6}$。第二式允许全模数和全输入导子；例外目标数（超过 $X^{5/6}$）为 $\ll X^{11/12+\varepsilon}Y T^{3/2}$。例如 $T\le X^{1/18-\delta}$、对数宽窗时例外数为 $o(X)$。这些只去掉一部分特征谱，不能称为几乎所有 Goldbach 目标已由本结论解决。

## 2. 导子约束与大筛的精确权重
设 $\xi$ 为模 $q$ 特征，原始诱导特征 $\xi^*$ 导子为 $t\mid q$，允许 $t=1$。用单位筛的 Möbius 反演，先展开 $(a,q)=1$，再按周期 $t$ 分组，得到
\[
\tau_q(\xi;h)=\tau_t(\xi^*;1)\!
\sum_{\substack{d\mid q,(d,t)=1\\ b=q/(dt)\mid h}}
\mu(d)\xi^*(d)b\,\overline{\xi^*}(h/b).
\]
$t\mid q/d$ 在所列条件下自动成立。解释：乘以 $\mu(d)$ 的项改写 $a=dv$，周期 $t$ 上的内和乘上 $\sum_{j=0}^{q/(dt)-1}e(jh/[q/(dt)])$，只有 $b\mid h$ 时不消失。这是广义 Gauss 和恒等式；采用标准原始 Gauss 恒等式 $\tau_t(\xi^*;u)=\overline{\xi^*}(u)\tau_t(\xi^*;1)$，对非单位 $u$ 两侧均零；导子1时按常数特征处理。因而
\[
|\tau_q(\xi;h)|\le \sqrt{t}\,\tau(q)(q/t,h),
\quad
\sum_{X\le N\le2X}|\tau_q(\xi;-N)|\ll X\tau(q)\sqrt t.
\]
第二式直接用上面的各个 $b\le q\ll X$，其倍数的数目 $O(X/b)$；不是对目标相位假定随机。当 $h=1$，只可能 $d=q/t$；故若非零，必须 $(d,t)=1,\ \mu^2(d)=1$，且 $|\tau_q(\xi;1)|^2=t$。

写 $B_{q,\xi}=\sum_{\chi} A_{q,\chi}A_{q,\xi\bar\chi}$。按完整分子展开，平方的第 $\xi$ 项系数为
\[
H_{\le T}(N)=\sum_{q\sim Q}
\int_{|\beta|\le Y/X}\frac{e^{-iN\beta}}{\varphi(q)^2}\sum_{\operatorname{cond}\xi\le T}
\tau_q(\xi;-N)B_{q,\xi}(\beta)\frac{d\beta}{2\pi}.
\]
这里 $q\sim Q$ 采用本稿指定壳。群上 Cauchy 给 $|B_{q,\xi}|\le \sum_\chi|A_{q,\chi}|^2$，同样成立于把不满足 $(\operatorname{cond}\chi,N)\le G$ 的 A 置零。因为导子为 $t$ 的模 $q$ 特征数不超过 $\varphi(t)$，两个 Gauss 权推论为
\[
\sum_{\operatorname{cond}\xi\le T}|\tau_q(\xi;-N)|
\ll_\varepsilon X^\varepsilon (q,N)T^{3/2},
\qquad
\sum_{X\le N\le2X}\sum_{\operatorname{cond}\xi\le T}|\tau_q(\xi;-N)|
\ll_\varepsilon X^{1+\varepsilon} T^{3/2},
\]
用 $\sum_{t\mid q,t\le T}\varphi(t)\sqrt{t}\le\tau(q)T^{3/2}$ 即可。

## 3. 吸收被诱导特征，完成估计
固定 $\beta$。下面的均方是带 $\varphi(q)^{-2}$ 的**特定权重**，并非直接假定小模数 BDH 方差已达到对角线尺度：
\[
E(\beta)=\sum_{q\sim Q}\frac{1}{\varphi(q)^2}\sum_{\chi\ne1}|A_{q,\chi}(\beta)|^2
\ll_{\varepsilon,V} X^{2+\varepsilon}/Q.
\]
此外，将和式内乘 $(q,N)$，并只保留 $(r,N)\le G$ 的输入特征，得 $E_G(N,\beta)\ll_{\varepsilon,V} G X^{2+\varepsilon}/Q$。

证明：非零 Gauss 的原始导子为 $r$，每个 $q=rd$、$(r,d)=1$ 的原始特征至多诱导一个特征，Gauss 模平方 $r$。$W_{q,\chi}$ 替换为相应 $W_{r,\chi^*}$ 的差只来自 $p\mid d$ 的素数幂，绝对值 $\ll\omega(d)\log(4X)=O(\log^2 X)$，无论 $\beta$。加权替换误差可用 $|u+v|^2\le2|u|^2+2|v|^2$；由 Gauss Parseval $\sum_\chi|\tau_q(\chi;1)|^2=\varphi(q)^2$，未加 gcd 时误差 $O(Q\log^4 X)$；加 gcd 时为 $O(Q X^\varepsilon\log^4 X)$，因为 $\sum_{q\sim Q}(q,N)\le 2Q\tau(N)$。
未加 gcd 的每个原始特征总权
\[
\sum_{d:\,rd\sim Q}\frac r{\varphi(rd)^2}
\ll_\varepsilon X^\varepsilon\frac r{Q^2}\frac Qr=\frac{X^\varepsilon}{Q}.
\]
加 gcd时利用 $(r,d)=1$，$(rd,N)=(r,N)(d,N)$，且 $\sum_{d\le2Q/r}(d,N)\le(2Q/r)\tau(N)$（展开 gcd 为 $\sum_{v\mid(d,N)}\varphi(v)$），故总权至多 $X^\varepsilon(r,N)/Q$，在保留的输入导子上不超过 $X^\varepsilon G/Q$。注意若 $r$ 与 $N$ 的公因数很大，不得丢掉这项。
标准原始特征大筛
\[
\sum_{r\le2Q}\frac r{\varphi(r)}\sum_{\chi^*\pmod r}^{*}
|W_{r,\chi^*}(\beta)|^2
\ll (X+Q^2)\sum_{n\le4X}|f(n)|^2\ll X^2\log X.
\]
这里相位 $e^{in\beta}$ 不改输入范数，$\sum\Lambda^2\ll X\log X$ 由 Chebyshev 即得；没有使用 GRH。将这些界代回第2节，积分窗口长度 $O(Y/X)$，得第1节两式。平均式所需的输入 $A_{q,\chi}(\beta)$、窗宽、分母壳与 $N$ 无关。本稿固定 $X$ 的假设正满足；对每个 $N$ 另换 $V$ 或任意改变分母壳时不可直接复用。

## 4. 回到原来的真平均，及剩余障碍
原 S 和单位支撑 S 的差 $R_{q,a}$ 只来自 $p\mid q$ 的幂，$|R_{q,a}|\ll\log^2 X$。其中心化残差 $E_{q,a}=R_{q,a}-\varphi(q)^{-1}\sum_a^*R_{q,a}$ 同阶，且 $D_{q,a}=D^0_{q,a}+E_{q,a}$。固定 $\beta$，加法大筛得到 $\sum_{q,a}^*|S(2\pi a/q+\beta)|^2\ll X^2\log X$（既约分数分离 $\gg Q^{-2}$，固定相位不改系数范数）；中心化是正交投影，不会增大范数。于是 $\sum_{q,a}^*|D^0_{q,a}|^2\ll X^2\log X+Q^2\log^4 X$，而 $\sum_{q,a}^*|E_{q,a}|^2\ll Q^2\log^4 X$。平方差带相位的总绝对积分（全模数）$\ll_\varepsilon X^\varepsilon QY$。因此可以把整个原二次项先改写成单位残差二次项再剥离；**不**声称非单位误差逐一划分到所有特征扇区。
剩余为高乘积导子 $\operatorname{cond}(\chi\psi)>T$，以及虽乘积导子低、但有输入导子 $(r,N)>G$ 或 $(s,N)>G$ 的项。后者不能假设无害：当 $q$ 是壳内奇素数、$q\mid N$、$\chi$ 为实奇特征时，它的自配对在 $\beta=0$ 的系数为 $-q/(q-1)\,W_{q,\chi}(0)^2$，是非正数。如果有很大异常的实特征和，则这个系数可很大；本句既未断言存在例外零点，也未断言它的整窗积分符号。其目的是提醒不能无条件把共轭谱整体解释成非负能量。在 $q$ 为素数的情况下，$1\le T<q$ 只剥离 $\chi\psi$ 主特征；全部非主乘积导子依然为 $q$。
若 $Y$ 对数宽，主线 A 已用 BV 剥掉线性，而平均平方、至少低导子扇区在这里也落到 $5/6$ 以下。真正的下一条最小逐点任务是：在这同一固定壳上，给未剥离的有号二特征卷积项提供 $o(X^{5/6})$ 或足以用于原单边界的下界。直接 Cauchy 加大筛对其权重至多 $X Y$ 级（绝对加法能量），不能从低扇区界推到高扇区。尤其不能把“特征正交”当作带 $e_q(-Na)$ 的二次全消。

## 5. 文献边界
使用标准原始 Gauss 求和和乘法/加法大筛，可参见 [Evertse, Characters and Gauss sums](https://www.math.leidenuniv.nl/~evertsejh//ant16-4.pdf) 及 [Harper–Soundararajan, Lower bounds for the variance of sequences in arithmetic progressions](https://arxiv.org/abs/1602.01984)。后者的方差主范围大于 $\sqrt X$，不直接给本 $Q=X^{1/4}$ 的带符号、带目标的方差上界。[Goldbach Conjecture With Summands In Arithmetic Progressions](https://academic.oup.com/qjmath/article/73/4/1375/6576399) 研究了不同平均形式，不能将其“对 n 求和”主结果改写成这里固定 N 的控制。上述 Gauss 公式与大筛本身是标准工具；当前组合界为项目内独立推导，未做文献优先权或投稿评估。


有限复验：运行 `python3 check_gauss.py`，q≤64 取所有单位群特征及所有 h mod q，共 54,067 项，广义 Gauss 和最大绝对误差 2.51e−14；q≤28、真 Λ 至300的完整特征卷积对原直接求和，按能量归一化最大差 2.17e−15。使用标准库双精度，非区间或Lean验证。
