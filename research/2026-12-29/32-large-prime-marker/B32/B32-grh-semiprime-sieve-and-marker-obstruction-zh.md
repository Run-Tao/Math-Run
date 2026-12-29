# B32：真双素数乘积的 GRH 显式上筛、large-marker 局部修补与四角色剩余障碍

2026-12-29｜接 [B27](../../27-dominant-and-semiprime/B27/B27-dominant-prime-and-semiprime-GRH-zh.md)、[B29](../../29-exact-center-ramp/B29/B29-exact-center-weighted-ramp-GRH-zh.md)、[B31](../../31-parity-model-geometry/B31/B31-parity-model-geometry-barrier-zh.md)。这里不再构造模拟权，而直接使用真 primes p,q、GRH twisted PNT。得到 B27 的 nonnegative physical semiprime 预算的明确常数上界；另证明 polynomial size prime marker 的 raw/comparison primitivity exception 在固定小幂次范围可清除，精确暴露尚缺的全图矩、四角色混合相位消去。**不证明**所需单侧常数 <1、不证明 Goldbach、不给未证大尺度 amplified theorem。

## 1. 结果：GRH 下真实 semiprime exponent slices 的明确上界

保留偶 N，L=log N，P=N−n，中央域 n,P≥N/L^C，unit (P,N)=1。设 I 为任一中央整数子区间，0<a<b≤1/2 固定，
\[
 \mathcal Q_{a,b}(N;I)=
 \sum_{\substack{p<q\ {\rm primes},\ (pq,N)=1\\
       N^a\le p\le N^b,\ n=N-pq\in I}}
 \Lambda(n)\frac{p-2}{p-1}\log p .
\]
（这是 B27 exact center 的 semiprime 项；局部权 \((p-2)/(p-1)\) 可用 ≤1 作 upper bound。）在全部 Dirichlet GRH 下，
\[
 \boxed{\mathcal Q_{a,b}(N;I)
 \le 4\,|I|\mathfrak S(N)\log\frac{1-a}{1-b}
           +o(N\mathfrak S(N)).}\tag{1}
\]
其中 absolute o-error 统一 I（不为所有短 I 声称相对误差）。这将 B27 未写常数的 \(O(NS)\) 改为实际可计算函数。特别由 B27 uniform 粗 sieve 清除 p<N^a（先固定 a 再令 a→0），给
\[
 \limsup_{N\to\infty,\ N\ {\rm even}}
     \frac{\mathcal Q(N)}{N\mathfrak S(N)}\le4\log2
       =2.772588722\ldots .
\]
这里利用**两 prime variables 都作 GRH twisted PNT**，不是固定 p 后对 q 单独 sieve；后者只给约 \(4\int dt/(1-t)^2\)，在近平衡更差。

### 1.1 真 prime 乘积的 progression main（rectangles）

取任意实区间 U⊂[A,2A]、V⊂[B,2B]，A,B≥N^{c0}（固定 c0>0），AB≤O(N)，且所用 rectangle 见 §1.4，AB≫N/L^C。记其长度 u,v，单位模 r⊥N（r≤N），
\[
 C_r(U,V)=\sum_{x\in U,y\in V}\Lambda(x)\Lambda(y)
                   1_{xy\equiv N\ ({\rm mod}\ r)}.
\]
Λ 权包括 proper prime powers。仅用于正 upper bound，不会漏掉真 primes。由 (r,N)=1，xy≡N 强制各自单位，故精确 normalized character 展开
\[
 C_r(U,V)=\frac1{\varphi(r)}\sum_{\chi\bmod r}
       \overline{\chi(N)}
       X_U(\chi)Y_V(\chi).
\]
Dirichlet GRH 的标准 explicit formula 对任意 χ 模 r≤N、任意前缀，然后取两前缀差，给
\[
 X_U(\chi)=1_{\chi=\chi_0}u+O(\sqrt A\, L^2),\qquad
 Y_V(\chi)=1_{\chi=\chi_0}v+O(\sqrt B\, L^2).
\]
包括 imprimitive χ（原始导子≤r；删模 r 中 extra prime powers 代价 O(L²)），短区间仍以 A,B 为统一绝对误差规模。主χ乘积误差两项为 \(A\sqrt B+B\sqrt A\) 乘 polylog，除 φ(r)；其余χ 的每一乘积≪√(AB)L^4，归一化后不产生角色个数。于是
\[
 C_r(U,V)=\frac{uv}{\varphi(r)}
 +O\left(\frac{(A\sqrt B+B\sqrt A)L^4}{\varphi(r)}
           +\sqrt{AB}L^4\right).\tag{2}
\]
(2) 是用真双 primes 的实质新输入。即使 r 大于两个短区间之一，也没用错 AP 长区间近似；误差统一以外尺度，不假设对短区间相对渐近。由 A,B≥N^{c0}，AB≪N，主角色误差分子≪N^{1-c0/2}L^4。

### 1.2 exact Selberg weights 与 aggregate gcd 预算

z=N^{1/4}/L^{B_1}，B_1 固定充分大。筛素数 ℓ≤z、ℓ∤N，特别 N 偶所以自动 ℓ≠2。原本的单位条件 pq⊥N 可在 upper bound 中删去，因为筛选条件 \(pq\equiv N\bmod r\) 正确（r⊥N），删除是加非负项，不是误改局部密度。n prime 且中央 n≥N/L^C≫z 时，对任何 λ1=1 的实 Selberg λ_d（squarefree 支持 d≤z, d⊥N）
\[
 1_{\{n\ {\rm prime,\ central}\}}
 \ \le\left(\sum_{d|n}\lambda_d\right)^2 .
\]
即使 rectangle 外有 n≤0 或不在 I，右边仍为非负；不能据此推得这些点 prime，只用于 overcount。对 n=N−xy，将平方展开为 C_[d,e](U,V) 可直接用 (2)。

取 \(g(d)=1/\phi(d), h(d)=\prod_{\ell|d}1/(\ell-2)\) 在 squarefree support。令
\[
 G_N(z)=\sum_{d≤z,(d,N)=1}\mu²(d)h(d),\quad
 \lambda_d=\frac{\mu(d)h(d)}{g(d)G_N(z)}
              \sum_{\substack{k≤z/d\\(k,dN)=1}}\mu²(k)h(k)
\]
（其余 d λ=0）。λ1=1。exact quadratic identity
\[
 Q=\sum_{d,e}\lambda_d\lambda_e g([d,e])
   =\sum_\ell h(\ell)^{-1}
             \Big(\sum_{\ell|d}\lambda_dg(d)\Big)^2
\]
（只在上述 squarefree support，\(\sum_{\ell|v}1/h(\ell)=1/g(v)\)）。对所取 λ，内和=μ(ℓ)h(ℓ)/G_N；可由 Möbius inversion 确认，遂 Q=1/G_N。无需要引用非显式 sieve optimal constant。

系数界 \(|\lambda_d|\le h(d)/g(d)=\prod_{\ell|d}(\ell-1)/(\ell-2)\ll L\)（Mertens product，逐素数 ≤z）。重要：主χ误差含 1/φ([d,e])，不能粗乘 z²，从而需聚合
\[
 \sum_{d,e≤z,\ \mathrm{sqfree}}
 \frac{|\lambda_d\lambda_e|}{\phi([d,e])}
 \ll L^2 \sum_{g,u,v≤z}\frac1{\phi(g)\phi(u)\phi(v)}
 \ll L^5 .
\]
这里 d=g u,e=g v,g,u,v 成对互素原支持（sqfree），故 exact φ(lcm)=φ(g)φ(u)φ(v)，再放宽到正和；\(\sum_{k≤z}1/\phi(k)\ll L\)。
非主χ误差总≤√(AB)L^4 (∑|λ_d|)^2 ≪√N z² L^6=N L^{6-2B1}。
主χ误差总≪N^{1-c0/2} L^9。这样一个 rectangle 内
\[
 \sum_{x\in U,y\in V}\Lambda(x)\Lambda(y)
       1_{\{N-xy\ {\rm prime,\ central}\}}
 \le \frac{uv}{G_N(z)}
   +O(N^{1-c0/2}L^9+NL^{6-2B1}).\tag{3}
\]
 
### 1.3 主项精确常数

此 G_N(z) 恰等于 B25 的正 Euler \(\mathcal C_N(z)\)；因 z 是固定正幂，B25 uniform harmonic convolution（对 Q=N）给
\(\mathfrak S(N)G_N(z)=\log z+O(\ell)\)，包括 p|N 的 local factors，统一偶 N。因此 \(1/G_N(z)=(4+o(1))\mathfrak S(N)/L\)。z 取 N^.25 / polylog 是实际误差允许的尺度，不是假定 sieve levels>√N。

### 1.4 polylog thin rectangles 与真实双曲边界

设 δ=L^{-B_2}，B2 固定（例如10），对 [N^a,N^b] 的 p 区间和 [N^{1-b}/(2L^C),2N^{1-a}] 的 q 区间，独立用不交乘法比≤1+δ的区间（末端裁切）分块。分别 O(L/δ) 个，共 O(L^{2B2+2}) rectangles。只保留至少与原支撑 pq∈J=N−I, p<q 相交的 rectangles。数格子而不声明对 p,q 独立区间的素数分布相对误差。因 p,q 区间外 scale 比固定常数且 pq≤N，任一保留 rectangle 有 AB≪N、AB≫N/L^C，A,B≥N^{c0}，可取 c0<min(a,1-b)。实际 p/q 都大于2，p=2 的局部权在完整 Q 中为0。所有 r⊥N 的筛模 residue 条件精确。

任一保留 rectangle 整体 pq 落入把 J 左右各放宽 O(δ N+1) 的 J+；允许 relax p<q 只增加上界。对原真 p,q 及真 n，
\[
 \Lambda(n)\frac{p-2}{p-1}\log p
 \le \frac{L}{\log q}\Lambda(p)\Lambda(q).
\]
在整个 rectangle 的权用 \(L/\inf_{q\in V}\log q\) 作 upper bound；对所有保留点 log q=L−log p+O(ℓ)（pq≥N/L^C，紧邻中央域），故它一致等于 \((1+o(1))/(1-\log p/L)\)，误差相对 o(1)，因 b≤.5。于是主项面积和≤
\[
 (1+o(1))\int_{N^a}^{N^b}
      \frac{|I|+O(\delta N+1)}{p(1-\log p/L)}\,dp
  =(1+o(1))(|I|+O(\delta N+1))L\log\frac{1-a}{1-b}.
\]
(3) 乘此权（O(1)），然后遍历 rectangles，取 \(B_1> B_2+10\)（可继续增大），总误差 o(N)，主χ误差则任何固定 polylog 格数后仍省幂。proper prime power n 的原始 Q 权加起来≤N^{1/2+o(1)}，因为 squarefree semiprime factorization p<q 唯一，weight≤L²；非任何 rectangle 都人为作 prime。故 (1) 证明完成。

完整 p range：外端 n 或 P<N/L^C（C大）总量 O(N L^{2-C})，每 P 至多一 semiprime factorization。p<N^a 的 B27 (8) uniform upper sieve 给 \(\ll N\mathfrak S(N)L^{-1}\sum_{p<N^a}\log p/p\ll(a+o(1))NS\)，常数独立固定 a∈(0,.5)，局部乘 b(p) 与本 \((p-2)/(p-1)\) 势消；取 a→0 后即 4log2。这里不能把 \(4\log2\) 声称为 conjectured 或满足 Goldbach预算的常数。若假想**同一正上筛二次型**的合格分布级别 D=N^θ（θ≤1）可将 z 提高至√D/polylog，系数只改为 2/θ；即使 θ=1 仍有 \(2\log2=1.38629\ldots>1\)。此为这条直接 upper sieve 路线的尺度警告，**不是任何 sieve 或更精细条件必然下界**。

## 2. polynomial prime marker 的图方法：两个原始局部损失可修，完整矩仍未证

希望把 B20 \(\Lambda-\Lambda_w\) 比较推广到真实 p~Y=N^t（固定小 t>0），γ(h) 为 prime h 的权。参考 Hughes [arXiv:2612.15815, §4, §8, (4.5),(8.1),(8.10)–(8.12)](https://arxiv.org/pdf/2612.15815) 的 graph proof，B15–B19 已处理宏观 ν=−N 的小 band case。不能把 polynomial p 放进原 subpower bands 后声称该证明自动工作。以下局部 patch 明确限制 0<t<1/5，a,b∈[Y,CY] 两不同 primes、a,b⊥N，系数仍 polylog bounded，β 支持 Z-rough（Z 是原 subpower、超所有 log 幂）。此处 a,b 是 marker primes，与 §1 exponent a,b 不同。实际 m k,r s≈N 且单位。用 \(k'=mk,\ \ell'=rs\)，不改原行列式符号归一；comparison kernel 由 B16 pullback 支持 \(t'=(b k'-a\ell')/\nu\in\mathbb Z,\ |t'|\ll Y\)（ν=−N），并 \(|H_\nu|\ll L^{O(1)}/Y\)。

### 2.1 elementary reduced-AP divisor moment

对单位 class mod a，X≫1，a≤X^{1/4}，
\[
 \sum_{\substack{u≤X\\u\equiv c\bmod a}}\tau(u)^2\ll (X/a)(\log(2X))^3.
\]
证明 τ²≤τ4；四有序因子删最大者，余三乘积 d≤X^{3/4}，故 \(\tau_4(u)\le4\sum_{d|u,d≤X^{3/4}}\tau_3(d)\)。d⊥a（reduced class），其余因子落单一 class，计数≤X/(a d)+1。加总即 \(O(X L^3/a+X^{3/4}L^2)\)，而题设可吸收第二项。uniform 短区间可放宽至此前缀。若 X=N/r (r≤O(Y))，a≍Y 时 \(a\ll N^t\ll N^{(1-t)/4}\lesssim X^{1/4}\) 恰由 t<1/5；不把本 elementary lemma 用到更大 t。

### 2.2 raw common-prime/primitivity

原 raw term 折射 \(n_a=N-ah,n_b=N-bh\)。若某 prime r0>Z 同时整除 n_a,n_b，unit ⇒ r0⊥N，而 r0∤h（否则 r0|N），故 \(r0|a-b\)，r0≤|a-b|≪Y，r0⊥ab（a,b 是不同 primes）。写 n_a=r0u，u≡Nr0^{-1} mod a 是 reduced。由 §2.1，\(\tau(n_a)^2≤4\tau(u)^2\)，restricted h 总矩≪(N/(Y r0))L³；n_b 同。Cauchy 得每 a,b 的 raw weighted bad sum \(\ll (N/Y)L^{O(1)}\sum_{r0|a-b,r0>Z}1/r0\ll (N/Y)L^{O(1)}/Z\)。于是全部≤NY L^{O(1)}/Z，超任意 log saving；dyadic band 归一 V^-2=O(L²) 仍吸收。a=b diagonal 只有 O(Y) pairs，同 reduced AP moment（X=N）给 ≪N L^{O(1)}，也是相对 NY 任意 log 小。

Graph positions P=(Dbm,s), Q=(Dar,k) 的 primitive 例外：r0|(m,s) ⇒ r0|n_a,n_b，上述；b|s raw 与 b⊥n_b 矛盾，另一边同。auxiliary D-letter collision r0|D,s 或 D,k：原 D-list harmonic draws 独立（weight 1/(pV)；此 dyadic V≍1/L），一个 s≤N 中该大 prime band 的因子数 O(1/t)；J_draw 次 draws 撞上的总归一质量 \(\ll J_{\rm draw} L^{O(1)}/Y\)（即使 J_draw 为 polylog）。**在原 signed mass 之前取 absolute over draws**，可在局部 reassembly 上删去，未证明长路径 trace 同样可去。

### 2.3 comparison common-prime/primitivity

若 t'≠0 且 r0>Z 除 gcd(k',ℓ')，unit r0⊥ν ⇒ r0|t'，所以 r0≤O(Y) 自动满足 §2.1 的范围。写 k'=r0u, ℓ'=r0v，则 \(bu-av=\nu(t'/r0)\)。由于 \(0<|t'/r0|\ll Y/Z<\min(a,b)\)，且 a,b,ν pairwise coprime（a,b distinct, each ⊥N），u mod a、v mod b 均 reduced；包括 r0=a 或 b 时除 r0 后同式仍正确。每组 (a,b,t',r0) 的 u,v weighted τ moments ≤\(N L^{O(1)}/(Y r0)\)。固定 r0，t' 的非零倍数数≪Y/r0。乘 |Hν|≪L^{O(1)}/Y，求 r0>Z 得每 a,b bad comparison \(\ll(N/Y)L^{O(1)}\sum_{r0>Z}1/r0²\)，全部 \(\ll NY L^{O(1)}/Z\)。如此不能把 determinant 绝对值 |ν|Y 错用于 r0 上界：使用的是已拉回的整数 t'，单位条件才使 r0|t'。

b|s 或 a|k 意味 b|t' 或 a|t'，对每 a,b 仅 O(1) 个 t'。这时相应 ℓ'、k' 被 marker b、a 整除；除去该 prime 并在另一侧按 progression（若另一 residue 也0 同样除相应 marker）用 §2.1，得 τ² product moment ≪N L³/Y；乘 Hν 后 per pair ≪N L^{O(1)}/Y²，总 N polylog negligible。t'=0 直接 k'=a v, ℓ'=b v，v≪N/Y, τ(a v)τ(b v)≤4τ(v)²，亦同。同样可对辅助 D-letter collision 在 reassembly 前作绝对 weighted harmonic probability。这里已证明原 raw/comparison primitivity 技术部件可修复在 t<1/5 内；**不宣称**这推出 graph norm 的小量。

### 2.4 仍严格失败的主图尺度

Hughes §4 (4.5) 的模型矩 bound 中有 \((R(J_{\rm list}+1)^{-K})^{1/2}\)。仅 K=1 真 prime marker，要得到任意 log 小需要 J_list 相对 R 增长至少 log 幂；既有 proof 的 harmonic-list product \(d_0\) 量级至少 \(Y^{J_{\rm list}}\)。原 §8 U2 trace-to-pairings 的位置维数因子 \((d_0Y)^{1/(2R)}\) 要有界，要求 log(d0Y)/R=O(1)（原证 o(1)）。但固定 t>0，log(d0Y)≥t(J_list+1)L，故 R必须与 L(J_list+1) 同级或更大。这与 K=1 时希望 R/(J_list+1) 小直接相冲突。另 §8 U3 路径用至多 J_list+1+2R primes，其 modulus 不能再统一为 N^{o(1)}；原 B15 root Kloosterman 密度误差及枚举总质量没有这种范围。这是当前证明的真实参数矛盾，而非说别的 spectral proof 不可能。即使 fixed short R,J_list 保证了某些 local graph roots 的模数小幂次，也不会由既有 (4.5)+trace pairing 获得任意 log saving。γ 为 prime 在 Cauchy 第一步可能省密度，但此位置维数是幂级损失，不能靠一份 log 密度自动填平。**不把本节局部正面修补外推到完整 large-marker Type II。**

## 3. 真实四角色 mixed moment：明确新目标，不假装 GRH 已给 extra cancellation

对任何不交 rectangles U_m,U_k,U_p,U_q，保证 \(0<mk<N,0<pq<N\) 在全支撑，以及 mk,pq⊥N，实际式
\[
 \mathcal T=\sum_{\substack{m,k,p,q\\mk+pq=N}}
    \alpha_m\beta_k\Lambda(p)\Lambda(q)
\]
有精确代数转写（p,q 在各自 rectangles；prime-only 权也可替代 Λ）
\[
 \mathcal T=\frac1{\phi(N)}\sum_{\chi\bmod N}\chi(-1)
        A_M(\chi) B_K(\chi)\overline{P_\chi Q_\chi},
\quad
 A_M=\sum_{m\in U_m}\alpha_m\chi(m),\ 
 B_K=\sum_{k\in U_k}\beta_k\chi(k),\
 P_\chi=\sum_{p\in U_p}\Lambda(p)\chi(p),\
 Q_\chi=\sum_{q\in U_q}\Lambda(q)\chi(q).
 \tag{4}
\]
因为在 (0,N) 两正项的和位于 (0,2N)，mod N 的相等恰等价原等式，且单位字符正交归一精确。具体全曲线还须边界分割或 Mellin masks；(4) 是 exact block identity，不声称已经付全曲线 remainder。

在 MK≈PQ≈N，单块长度 M,K,P,Q 均≤N，α、β bounded by log powers，非主χ由 GRH \(|P_\chi|\ll\sqrt P\,L^2,\ |Q_\chi|\ll\sqrt Q\,L^2\)。A,B 在 mod N 的 ordinary normalized L² 精确≤∑|α|²、∑|β|²（各变量的支撑长度<N，不同正整数不会同余）。用两 prime 的上述 sup 和 A,B Cauchy，仅给
\[
 \frac1{\phi(N)}\sum_{\chi\ne\chi_0}
        |A_M B_K P_\chi Q_\chi|\ll
 (\sqrt{PQ})\sqrt{MK}\,L^{O(1)}\asymp NL^{O(1)} .
\]
主χ若 α 为 B17 admissible μ type，可已有任意 log saving；关键仍为非主**四因子相位混合矩**，它不是单一 GRH 界或 sparse-character 高次矩自动收敛。不能将 \(|P_\chi|/P\ll L^{-A}\) 的弱归一界代入造成丢掉实际 P−1/2 的尺度，然后声称总小。即便在这种结论的 proof route 中，仍必须证明真正的 cancellation 或额外算术结构。原 B20 小带任意 log saving 不能直接等同 (4) 的 p,q 均 polynomial prime 的 case。

相邻文献核查：Yang [arXiv:2608.13299v2, (1.2), Theorem 1.4](https://arxiv.org/pdf/2608.13299) 有 convolution-type well-factorable BV 的高 level，但其展示的 l∼L 无任意 prime coefficient，且 error 常数依 residue a；不能未经改证用于 l 真 prime 且 a=N 与 x 同阶的反射。即使获得更高的合适 level，§1.4 的单一正上筛系数也未达到目标。这里不调用该外部定理作为已证步骤。

## 4. 有限复验

[verify-B32.mjs](verify-B32.mjs)、[verification.json](verification.json) 保存实际执行的 V8 检验：168 个 exact rational Selberg Q=1/G，473 个 unit product CRT 局部计数，676 个 raw common-prime congruence，564 个 comparison divided reduced congruence，166649 个 macro mod-N equality 检验。全部通过；并给 factor4 log2、ideal-level factor2 log2 数值。不是 GRH/asymptotic 的机器证明，无Lean运行。

B32 的新增正结果是真 p、q 加权乘积在任意实际中央区间和 exponent slice 的 (1)，以及明示可修的 polynomial marker primitivity local 技术；下一核心不是再一次把所有 remainder 配平，而是证明 (4) 中真正非主混合相位 cancellation，或在 B29 center sign budget 中得到有实际 prime arithmetic 的 favorable even-four-factor lower bounds/相关性。B31 表明只增加 normalized factor geometry 矩不足。
