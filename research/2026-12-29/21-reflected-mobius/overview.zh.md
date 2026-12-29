# 第二十一轮：点态反射 Möbius 已得较大主项，实际 reflected ratios 的有限算术目标

2026-12-29 17:59（北京时间）。**强哥德巴赫仍未证明。** 本轮两条独立结果分别压缩此前余量条件和反射比值的真正无穷展开难点；都没有将假设、模糊启发或有限实验冒称最终证明。

## A21：实际 reflected ratios 无需分开 mollify 的有限长同余

[完整证明](A21-regularized-joint/FINITE_REFLECTED_CORRELATION.md)、[代码](A21-regularized-joint/verify.mjs)。对 all-nonprincipal χ mod N，实际 (J_N^\vee(X,w)) 是在 A20 同样 compact Mellin-zero W、归一化 (1/(X\varphi(N))) 上，反射 numerator (L(1-t+w,\chi)L(1-s-w,\bar\chi)) 与原 denominator 的积分。

直接同时绝对展 numerator、denominator 不可能。采用 (psi_{Y,M}(d)=\exp(-(d/Y)^M)) 平滑 numerator，Y=N^{1+ε}。先在 GRH 下移动 s,t 到 Re=1+c（c=.02>|Re w|），对平滑误差 Mellin Γ(v/M)/M 移至−A，0<A<M，非主 numerator 无额外 pole，FE 与 imprimitive omitted Euler factors 严格给 (N^{1/2+c+A\pm\Re w+o}) 界。误差
\[
\ll X^{1+2c}N^{1+2c+o(1)}[(N/Y)^A+(N/Y)^{2A}],
\]
可选固定 Aε>2+4c+B 达任意所需逆幂；例 ε=.1,A=40,M=41 给 O(N^-1)。此在固定右线估计，非假定 nearline tail。

绝对展开、单位角色正交和 Mellin inversion 得**精确**平滑比值表示
\[
\frac1X\sum_{(derk,N)=1}\frac{\mu(r)\mu(k)\psi(d)\psi(e)}{d^{1+w}e^{1-w}}
 W(r/(Xe),k/(Xd))\,[1_{dr\equiv ek\pmod N}-1/\varphi(N)].
\]
截 d,e≤Y log²N 的误差 (O(XY^2e^{-(\log N)^{2M}/2}))，r,k≤X D 是 compact support 的明确限制。X=N 时实例中 d,e≤N^{1.1+o},r,k≤N^{2.1+o},products≤N^{3.2+o}。**主角色减项必须始终 centered 保留**：其平滑 numerator 有额外 pole v=1-u 和 Y^{1-u}，不能在移线后直接忽略。

所有真等式 dr=ek 可严格消去：d=g a,e=g b，(a,b)=1，r=bℓ,k=aℓ；μprod=μ(ab)μ²(ℓ) on squarefree coprime；Wdiag=h(ℓ/(Xg))，∫h=0；coprime squarefree count error O(τ(Nab)√(Xg))，因此整 equality indicator O(X^-1/2 τ(N)Y^{ρ+o})，X=N 时 O(N^−.45)。另 lcm(d,e)<N/(hX), h<1 为固定 |u−v| 支撑上界时，非零同余 |dr−ek|≥gN 矛盾；该 block 的 independent centered background 用 GRH 1/ζ_N Mellin 移.75 得 O(N^-0.24+o X^-0.26)。故真正剩余有限长、非零 (ar-bk=jN,j\ne0) 的 Möbius product 及原 centered subtraction；参数化 r=r0+bℓ,k=k0+aℓ，真实形式系数与 determinant 增长，不能用 fixed-form/log averaged Chowla 或 contiguous shift averaging 直接替换。未证该长块或 parity inverse amplified error。主审重跑 77698 finite exact checks。补充观察 (a_{i\tau/L}(n)) squarefree 的 sin product 与 ω(n) 阶零点：任何包含至少两种 marker 素因子的 (T_N(w)) 项对二阶 derivative 严格为零，因此不能从标记支持上的强抵消自动推出素数对。

## B21：真实逐个目标 Lμ=o(N)（GRH）

[完整证明](B21/B21-reflected-mobius-correlation-GRH-zh.md)、[复现](B21/verify-B21.mjs)。对实际 μ(N−n)，标准 band start (f=e^{L^\kappa})，w=polylog，先限 n,N coprime。原 marked 第一 K0 bands 的恒等式写成 ξ(a)=μ(a)、γ(h)=μ(h)ρ_T(h)，由 B20 真实 reflected amplified prime comparison 到任何 log saving，band-square 例外 N/f+N^o。少标记的真实 Λ 用 uniform BV 及 O(loglogN) 阶 Bonferroni（各 divisor X^o，余类 N mod d 约化），主 density L^-γ0；Cramér absolute 直接整数筛与 c_w≪loglogN，故总 comparison 中心 N L^-γ for fixed γ>0。全实际 Cramér signed μ 模型由 e≤N^.01 小模展开 + AP 角色正交，以 χ mod e 乘 χ_{0,N} 作为模 eN 角色（仍只除 φ(e)），GRH reciprocal Perron 得幂节约。非单位 Λ prime powers 权 O(log²N)，外端区用 PNT 令 c0→0，得到对 N 逐个：
\[
L_\mu(N)=\sum_{n<N}\Lambda(n)\mu(N-n)=o(N).
\]
独立验证 70,000 amplifier（9207 无 band square、5793 exceptional）、482 Bonferroni、3656 unit finite samples 均通过。

应用到 B6 已修端点的精确分解 (G_\Lambda(N)=\mathfrak S(N)(N-L_\mu(N))+\mathcal E_\alpha(N)+o(N/L^A))，原最坏 e^γ N/L 的正 margin 现在提升至 (N\mathfrak S(N)(1-o(1)))。新的充分目标为 (mathcal E_\alpha(N)\ge-(1-\eta)N\mathfrak S(N)) 固定 η>0。**这一目标未证；点态 Lμ=o(N) 不能代替 EHμ 或全 signed Eα。**

## B22 实际尖坡层已经完成

[单独 B22 完整证明](../22-balanced-prime-conductor/B22/B22-actual-B10-layer-GRH-zh.md)，本轮 B21 后继续所获。原 B10 真 primorial N、素 r∼√N/log^B N、rj∈[N/3,2N/3]、r∤j，M0,M1 通过 bounded prime marker A_R(P)≤2（r 大于所有 band primes，A_R(ah)=A_R(h)）进 B20；少 mark 真Λ 逐 r 的 j 上筛，两禁类给额外 1/L，Cramér signed µ(j) 模 e r N 归一化角色，E 截尾在真实 P 上不再乘 #r。严格 M1 用 log(j/J)=log(P/N)−log(r/R) 和 Abel。具体得到 |M0|+|M1|≪N L^-1−γ，于 B10 的真正 (E_{\rm sub}=-\ell H_0 M_0-\rho_0 M_1+O(N/(L\ell))) 给 E_sub=o(N/L)，等价其尖层 parity P_N(−1)/P_N(1)=o(1/ℓ)。主审实跑213848 marker、27305 log split、170 r²、756 local (340 degenerate)、259 residue checks。**仅该实际尖坡子层，不是全部 r 或全 Eα。** B23 正审全部 prime conductor 子和（高r absolute under new margin、低r additive marker＋polylog endpoints），然后复合 r。

本轮没有新增实际 Lean 编译。