# 第二十轮：实际 direct ratios 积分与真实反射放大模型

2026-12-29 17:52（北京时间）。**尚未证明强哥德巴赫。** 本轮两条是正向结果：解析路线首次直接证明临界 compact integrated untwisted ratios 的模型一致性（不是假设）；几何路线把 B19 双线性定理接回真实 N−n 的 amplified prime-vs-Cramér 归约。

## A20：临界 X=N 的真实 untwisted joint ratios

[完整证明](A20-critical-direct/CRITICAL_DIRECT_RATIOS.md)、[代码](A20-critical-direct/verify.mjs)。设 X≤N、X≥N^κ，σ=1/2+1/logN、固定 |w|≤.01，V∈C_c∞((0,1)^2)，W=−(u∂u+v∂v+1)V。实际非主角色（含 imprimitive）比值 \(R_\chi(s,w)=L(s+w,\chi)/L(s,\chi)\)，用 (Xφ(N))^-1 归一化双 Mellin：
\[
I_N^{(0)}=\frac{1}{X\varphi(N)(2\pi i)^2}\sum_{\chi\ne\chi_0}\iint X^{s+t}\widetilde W(s,t)R_\chi(s,w)R_{\bar\chi}(t,-w)dsdt.
\]
GRH 使实际比值可将两 base contours 移到2再联合 Dirichlet series 展开，\(a_w(n)=\sum_{d|n}\mu(n/d)d^{-w}\)，compact 支持使 n,m<N，positive congruence 恰整数对角（再扣主角色）。\(a_w(p^k)a_{-w}(p^k)=2-p^w-p^{-w}\)，Euler factorization：
\[
\mathcal D_N(\lambda,w)=\frac{\zeta_N(\lambda)^2}{\zeta_N(\lambda-w)\zeta_N(\lambda+w)}\,E_N(\lambda,w),
\quad E_N=\prod_{p\nmid N}\left(1+\frac{(p^w+p^{-w}-2)p^{-2\lambda}}{(1-p^{-\lambda-w})(1-p^{-\lambda+w})}\right).
\]
For h(u)=W(u,u), \(\widetilde h(1)=0,\widetilde h'(1)=\int V(u,u)du\)，因此 double pole 的 logX 项和 simple coefficient 消掉，得到真实对角常数。主角色的双 residue 按 (X\varphi(N)) 归一化严格计算：
\[
I_N^{(0)}=A_N(w)\int V(u,u)du-\frac{X}{\varphi(N)}C_N(w)\widetilde V(1-w,1+w)+O_{V,\kappa}(N^{-\min(\kappa/8,1/5)}),
\quad C_N=\frac{(\varphi(N)/N)^2}{\zeta_N(1-w)\zeta_N(1+w)},\quad A_N=C_NE_N(1,w).
\]
w=0 两主 pole 可去，有限 Euler factors subpower。这个结论是 arbitrary even N 全非主直接平均的真实定理，不是 primitive-only 预测。

更进一层：在 **prime q=N** 时，Gou–Wang–Xu [原稿 §2.1、§3](https://arxiv.org/html/2611.18825v1) 的整个 two-term **direct untwisted** model 在相同 test 下与 actual integral 差 O(q^-1/5)，仍仅使用 GRH。反射模型 kernel 的 Gamma **sum**（与 parity difference 区分）转化成 difference Mellin–Barnes kernel (\iint W(u,v)(v/u)^w|u-v|^{z-1}du dv)；两 Beta integral \,B(1-a,z)+B(a-z,z) 核得 cos(π(a-b)/2)/sin(π z/2)。算术 factor 为 ζ(z)(1−q^{z−1}) 乘 Euler product（每局部 z=1 值1）/ζ_q(1±w)。其差卷积严格支持 x<1，右移使正整数 coefficient sum 为零、只留负 residue，恰抵销 removed principal main（计数系数 φ*/φ 与 φ/q 差1/[q(q−1)]）。主审重跑 24691 有限精确恒等式。

**不能偷换实际 reflected ratio**：反射 main term 在 direct model 内是明确算术函数；实际 R^vee 的 numerator real parts 与 denominator 相反，无法共同移到绝对 Dirichlet series 区域。Compact W 的 Mellin rapid decay 也不能直接吸收 parity inverse 对反方向高度的指数放大；A16 rational tests 不严格低于模数。真实 parity projector 在 X≤N/2 时 full signed coefficient=0，np sum=-principal；X=N complementary windows 则只剩真实 (T_N=N^{-1}\sum_{m+n=N,(mn,N)=1} a_w(n)a_{-w}(m)W(n/N,m/N))，二阶导恰 −2 倍加权 Goldbach。这个精确临界边界尚无有号相关估计，而不是 direct model 已通过即证明 ratios。下一轮推进 actual reflected 共同变换、Abel cutoff 与长期 Möbius 相关块。

## B20：真实反射的 amplified Cramér 比较

[完整证明](../20-reflected-prime-cramer/B20/B20-reflected-amplified-prime-cramer-GRH-zh.md)、[代码](../20-reflected-prime-cramer/B20/verify-B20.mjs)。设 X=N，固定中心可比区间 I⊂[c0N,(1−c0)N]，P=N−n、F(P)=∑_{a h=P,a∈A_T}ξ(a)γ(h)，原 bands/polynomial parameter T，单位 n⊥N。使用 Dirichlet GRH 加 B19 完整单位 Type II，则任意固定 A，在给定 ξ乘性、γ任意有界、w为够大 polylog 至 Z 下：
\[
\boxed{\sum_{n\in I,(n,N)=1}(\Lambda(n)-\Lambda_w(n))F(N-n)\ll NL^{-A}.}
\]

主审确认 B20 把 unit restriction 直接放 (gamma(h)1_{(h,N)=1})，因为 a⊥N、P=N−n，避免原 fixed shift 的巨大 residue rad(N) 拆分。Type I Lemmas21/22 在正 P 变量、(P\equiv N\bmod y)、y⊥N、y≤N^.45 下 uniform，原大筛无增长位移损失。Vaughan rough 恒等式分 T1,T2,T3，exp smooth 截尾 e≤N^.01 由 Rankin 和 divisor moment 合成；T3 负 h′、ν=−N，真实中心 n∈I 用半整数端点 truncated Mellin 分离、L¹ O(L)，B19 直接用于原 admissible d,k，非形式套引。Rough kernel 的 D(PN),E(PN) 在 PN≤N²、p|N 可能任意大时仍统一，p>Z 的 Euler因子总 1+O(L/Z)，T2 shared prime p>Z 错误 O(log^C/Z)。log n 不取 fixed-shift 近似，严格 Abel over actual n intervals。模型 e primes 只 p≤w,p⊥N，局部零双方同时零、不除零因子；p>w 的比值误差 O(L/w)，R0 polylog 下可吸收。得到同一目标全部放大后的 prime-vs-Cramér 比较，不只是 graph block。

主审独立重跑 3003 Vaughan formal log(p) 恒等式（691 rough）、5992 unit、14848 Cramér、20730 Euler local（5097零项）、138 shared φ tests 全通过。

## 后续与新 B21

B21 已进一步将本结论对真实 f=μ 装回：marked Lemma14 + square-band control、少标记 BV Bonferroni 绝对质量、unmarked Cramér signed 模型用小 e AP + GRH mod eN reciprocal，中心 N log^-γ，PNT外端后给逐个 N 的 \(L_\mu(N)=\sum_{n<N}\Lambda(n)\mu(N-n)=o(N)\)。[独立完整证明](../21-reflected-mobius/B21/B21-reflected-mobius-correlation-GRH-zh.md) 已主审，追加 B21 报告。B6 的旧最坏正余量 eγ N/L 现在提升为 \(N\mathfrak S(N)(1-o(1))\)，**完整点态 signed Eα 仍待证**。B22 在攻真实近平衡 prime-factor marker r 的 B10 余项子层，不能把这一子层替换全 E。

本轮没有新增实际 Lean 编译。