# 异号零点：去掉中心弧之后，与全窗的障碍不同

沿用真实核 $K_N(\rho,\rho')$。令 $V_N$ 是满足 $|V_N|\le C$ 且支于 $c_0N^{\kappa-1}\le|\nu|\le C_0$ 的任意有界窗，常数 $c_0,C_0,\kappa>0$ 固定，$0<\kappa\le1$。不要求窗光滑。对所有异号纵坐标的有序对定义
\[
 A_{\rm opp}=\sum_{\gamma\gamma'<0}|K_N(\rho,\rho')V_N((\gamma+\gamma')/N)|.
\]
这是覆盖所有角度而非只限于一条角带的绝对值和。令 $D(\sigma)=\min(3(1-\sigma)/(2-\sigma),30(1-\sigma)/13)$，则无条件
\[
 A_{\rm opp}\ll_\varepsilon N^{H(\kappa)+\varepsilon},\quad
 H(\kappa)=\max_{1/2\le\sigma\le1}\{\sigma+\kappa(D(\sigma)-1)\}.
\]
具体地，$\kappa\ge1/2$ 时可取 $71/130+\varepsilon$，$\kappa\ge1/4$ 时可取 $3/4+\varepsilon$。故原稿的 $W_m$ 包含零频孔（$b=1$ 于中心附近且含 $0/1$），不受全窗共轭项所给绝对值障碍影响。

**证明。** 写 $g=\min(|\gamma|,|\gamma'|)$，$G=\max(|\gamma|,|\gamma'|)$，$s=G-g$；对应实部分别为 $\beta_g,\beta_G$。Stirling 的粗绝对值界连同 $1/\Gamma$ 在小参数上的有界性给出
\[
 |K_N|\ll N^{\beta_g+\beta_G-1}e^{-\pi g}(1+g)^{\beta_g-1/2}(1+G)^{\beta_G-1/2}(1+s)^{1/2-\beta_g-\beta_G}.
\]
$g>\log^2 N$ 时，因 $G\le g+C_0N$，经零点计数（每单位间隔至多 $O(\log(2+G))$）和上述多项式因子求和后，尾部小于 $O_B(N^{-B})$。若 $g\le\log^2 N$，由 $s\ge c_0N^\kappa$，有 $s\asymp G$，$G\ll N$。于是
\[
 |K_N|\ll e^{-\pi g}(1+g)^{1/2} G^{-\beta_g}N^{\beta_g+\beta_G-1}
 \ll e^{-\pi g}(1+g)^{1/2}\,N^{\beta_G}/G,
\]
因为 $(G/N)^{1-\beta_g}\ll1$。先对所有小高度求和只付常数。对大高度 $G$ 按 $T\le G\le2T$ 分析，$T\ge c N^\kappa$。$\beta_G\le1/2$ 用 $O(T\log T)$ 个直接计数，贡献 $\ll\sqrt N\log N$；对 $\beta_G>1/2$ 用 Ingham、Guth–Maynard 的较优零密度界与分层积分，每界被积的幂为 $N^\sigma\,T^{D(\sigma)-1+\varepsilon}$。因 $D(\sigma)\le1$、$cN^\kappa\le T\ll N$，这至多 $O_\varepsilon(N^{\sigma+\kappa(D(\sigma)-1)+\varepsilon})$。有限固定网格可确保常数对 $\sigma$ 的一致性；对数损失吸进 $\varepsilon$ 即得通式。

对 $\kappa\ge1/2$，指数不超过 $\tfrac12(2\sigma-1+D(\sigma))\le71/130$。对 $\kappa\ge1/4$，由 $D(\sigma)\le3(1-\sigma)$ 有
$\sigma+\frac14(D(\sigma)-1)\le\frac12+\frac14\sigma\le3/4$。两条特殊界证毕。对于 $W_0(0)=1$ 的全窗，不能在 $s=0$ 使用这个论证，前稿共轭精确反检验依旧有效。该结论独立于算术大弧评估，也不表明 $\eta=N^{-3/4}$ 符合原稿非线性窗公式 (13)。

特别地，反向构造的 $W^*$ 若非真的在零频邻域恒零，不能仅以近似支于小弧来调用此定理；应另行证明其近零尾泄漏。
