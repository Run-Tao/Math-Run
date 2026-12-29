# 第二十二至二十四轮：反射长块局部化、全部素导子与固定复合层

2026-12-29 18:08（北京时间）。**强哥德巴赫仍未证明。** 解析实际 joint arithmetic sum 得到严格的长块删减；双曲余项的真实原始导子已控全部素数及任意预先固定的素因子数，growing-ω 层仍未控。

## A22：实际 reflected joint dyadic block 界和极端块删除

[完整证明](A22-joint-blocks/REFLECTED_DYADIC_DELETION.md)、[代码](A22-joint-blocks/verify.mjs)。接 A21 有限长同余，按 numerator d,e dyadic 尺度 D,E，保**centered** 非主角色表示；对 separable W=f×g，其中 d/k 和 e/r "cross" factors 分别
\[
S_{\chi,g}(D,w)=\sum_d U(d/D)\chi(d)d^{-1-w}\psi_{Y,M}(d)M_{\bar\chi,g}(Xd),\quad
M_{\chi,f}(R)=\sum_k\mu(k)\chi(k)f(k/R).
\]
GRH 固定线 θ=1/2+δ 的 L 和 1/L uniform subpower 有自足 smoothed log Euler contour 证明。Smooth Möbius sum 及全部固定 log-derivatives ≪ R^θ N^η，进而对 d 的依 χ smooth weights 再做 numerator Mellin shift 得 (S\ll X^\theta N^\eta D^{2\theta-1-u})；Pólya–Vinogradov 加 Abel 给 (S\ll X^\theta N^\eta D^{\theta-1-u}\sqrt r)（r=character conductor，imprimitive inclusion-exclusion 成本 N^o），两者取 min。任意 compact W 通过 log coordinate Fourier superposition，L¹ against fixed polynomial weights，保持两个 cross sums 的真实相关结构：
\[
 |J_{D,E}|\ll X^{2\delta}N^\eta(DE)^{2\delta}(E/D)^u
 \min(1,\sqrt{N/D})\min(1,\sqrt{N/E})
 e^{-c((D/Y)^M+(E/Y)^M)}.
\]
其中 u=Rew。实际 centered dyadic exponent D=N^d,E=N^e 的主不等式
\(B=u(e-d)-\tfrac12[(d-1)_++(e-1)_+]\)。
任意固定负 slack 区域可幂省删除：纯imaginary或 u=O(1/logN) 任一 d,e>1+ν（ν固定任意小正）；固定 complex disk |w|≤.01 时统一删 d,e≥1.03（一般 ν>1/49）。A21的长 cutoff 可从 N^1.1 降至 N^1.03 的实际 arithmetic blocks，低导子版本也有幂小区域。若 w-dependent 删除集合，不能直接用于Cauchy导数；需 fixed uniform set。GLOBAL integrated bound (N^{|\Re w|+\epsilon})（固定任意 ε>0）非 o(1) 且可由粗 FE 取得，不夸称为突破；真实剩余 D,E≤N 的非零 congruences、signed parity inverse 的 exponential amplifier 未被控制。主审重跑 865314 exact integer exponent checks。

## B22：实际尖层取到原临界精度

[完整证明](../22-balanced-prime-conductor/B22/B22-actual-B10-layer-GRH-zh.md)。B21 所得 Lμ=o(N) 不是原 B10 层充分条件。针对真 r∼√N/log^B N prime、primorial N、P=rj∈[N/3,2N/3]：bounded marker A_R(P)≤2、bands小于r故 A_R(ah)=A_R(h)，marked B20 比较任意log save。真少 mark 每 r 在 j 长 J~N/R 用 residue upper sieve (n=N−rj prime 单禁类、band p⊥N,r 再禁 j=0 两类)，保真实首端 1/L；Cramér 少mark 可用 max c_w。实际 signed Cramér 用 e≤N^.01 的 AP，再模 e r N µ character mean GRH 幂节约，保 unit/r∤j；M1 的 log(j/J)=log(P/N)−log(r/R) 用 Abel。得 |M0|+|M1|≪N L^-1−γ，原 B10 E_sub=o(N/L) 与 parity ratio=o(1/ℓ)。**只在实际指定子层成立，不等于全 E。**

## B23：全部 prime 原始导子 (E_{\rm prime}=o(N\mathfrak S(N)))

[完整证明](../23-all-prime-conductors/B23/B23-all-prime-conductors-GRH-zh.md)、[代码](../23-all-prime-conductors/B23/verify-B23.mjs)。任意偶 N，原 B9 α=√N/L^D、R_low=√N exp(−Cℓ²/logℓ)；low prime r 的真实局部 (f_r(P)=-1) if r|P else (1/(r-2))，和 C_R−A_R(P)，C_R≪ℓ、A_R(P) 是加性权≤2ω(P)。扩 B20/B21 到 polylogarithmic endpoints：Type I global N、第III类 X′∈[N/L^C,N]，ν/X′ only polylog，B19 root geometry (|z_2|\ll AB/|ν|\), B17 Q≥N and X′/ν bounded，h Cauchy log-cost、Vaughan exact interval。全 Lμ≪N L^-γ。加性 marker 在 squarefree marked P=ah 拆 A(a)+A(h)，选定 band 的 prime weight 独立，h cap、ω² BT moment 与少 mark Cauchy，Cramér direct expand r≤R_low yields power saving by GRH one-variable. 得 ∑Λ μ A_R=oN；outer n 或P≤N/L^C 粗抛 O(N L^{2−C})。故低 prime 子和 o(NS)，高 r 以新 B21 margin 只需 absolute BT 每r ≪N/r，并且 Σ_{R_low<r≤K prime} 1/r ≪(1+ℓ²/logℓ)/L=o(1)。真正全部 prime 原始导子已消。主审实跑 113739 prime marker/相等、223363 additive、98967 μsplit checks。

## B24：任意固定 (omega(r)=k) 的 squarefree 原始导子真子和

[完整证明](../24-fixed-omega-conductors/B24/B24-fixed-omega-conductors-GRH-zh.md)、[代码](../24-fixed-omega-conductors/B24/verify-B24.mjs)。低导子展开 (f_p=c_p-b_p1_{p|P}), (c_p=1/(p-2),b_p=(p-1)/(p-2))：
\[
F_{k,R}(P)=\sum_{d|P,\omega(d)\le k}\mu(d)b(d)
\sum_{q\le R/d,(q,dN)=1,\omega(q)=k-\omega(d)} c(q),
\]
均 squarefree, d⊥N。marked P=ah 时 d=d_a d_h，2^{K0} band subset，解除 q⊥d_a 误差 f^-1 ℓ^O(k)，其余 gcd 真保留；半整数 product threshold Perron 统一 t≤N⁵，选中 band 权保持乘性ξ，h remainder 以 (|H_{m,t}(h)|\ll_k(1+\ell+\omega(h))^k) 截帽 L⁴。BT 固定 2k 次矩（小prime≤N^{1/(4k)}，product≤√N、较大 distinct primes≤4k）与 few mark Cauchy 保尾 oN；marked B20 任意log savings。Cramér 全 signed F 通过原 d-sum 分裂 μ(P)=μ(d)μ(j) for gcd(d,j)=1，e与d共prime无解，归一 AP GRH µ mod e d N 得幂小；端点和 prime powers absolute negligible。固定 k high r 的 absolute envelope (2^k/\varphi(r))，分最大 prime≥N^{c/k}，每 dyadic ∑1/r≪ℓ^{k−1}/L，累计 o(NS)。

因此**每个固定 k（包括复合 k≥2）、任意固定有限 k 集合的实际原始导子子和 (E_{[k]}=o_k(N\mathfrak S(N)))**，GRH 条件。仍不允许 k 随 N 无界。真实 growing k 反例级绝对预算：L<p≤exp(L/(4ℓ)), p⊥N，harmonic H=ℓ−2logℓ+O(1)，k≈H，r≤N^{1/4+o}<R_low，unordered distinct primes 的 ∑1/r∼H^k/k!≈L/ℓ^{5/2}；重复损 O(1/L)。中央 prime P∼N 不含这些 p，f_r(P)≥1/r，所以点态 actual coefficient 绝对质量发散。此不是 Λ-weighted 有号下界，不得反推 Goldbach 反例，也不能免费删 growing-k tail。主审实跑14063局部、3327 fixed k、25364 marked threshold、1386shared e,d checks。

## 下一真正缺口

B25 研究全部 cutoff 的有号生成函数 (sum_r mu^2(r)f_r(P)r^{-s}) Euler factorization 与 Mellin smoothing、few-mark正重绝对规模障碍；需要 growing-(omega) 的真实取消，不能从 fixed k 无限求和。A23 尝试在 A21–22 的剩余长同余中找实际可证间距/固定 linear form block，亦研究 B19 的宏观 TypeII 与反射 μμ 的可能连接。主余量因 B21 为 N S(1-o(1))，但剩余复合 many-prime 导子可能在该尺度，须继续估计。没有新增实际 Lean 编译。