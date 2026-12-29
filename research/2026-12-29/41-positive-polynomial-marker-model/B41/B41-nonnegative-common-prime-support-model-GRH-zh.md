# B41：跨多个中心、真实 prime support、非负 polynomial-Q exact AP 模型（GRH）

2026-12-29｜接 [B40 true cross-center deletion Gram](../../40-cross-center-true-prime-spectral/B40/B40-cross-center-prime-supported-spectral-obstruction-GRH-zh.md)。B40 的 polynomial conductor common reweighting 只能 signed。本稿换用**正 polynomial prime-divisor marker weight**（不再尝试从 L² 得 L¹ positivity），直接以实际 primes 支撑、共同删除有限多个反射中心的全部 prime pairs，先获得 polynomial ordinary maximal BV，再由 GRH 使其共同 primitive-character Gram 近恒等并小幅 exact correction，得到**真非负**、polynomial Q、跨多个中心的共同权重。仍不是原 Λ、不是 all centered moments 的模型；进一步说明正性、prime support 与跨有限 N 的低模约束本身不足，需实际更高相关信息。

## 1. Setting 和定理

X→∞，固定 \(r\ge1\) 个偶中心 \(N_1,\ldots,N_r\asymp X\)，共同 macro integer interval I，\(|I|\asymp X\)，每 n∈I 及 i 均
\(c_* X\le n,\,P_i=N_i-n\le C_*X\)（上下界对 n 与 P_i 都成立）。actual first primes \(\mathcal P(I)=\{n\in I:n\ {\rm prime}\}\)。固定
\[
 0<\alpha<\beta<1,\qquad Q=X^\alpha,
\]
选 r 个 **两两不交**固定指数区间 \([a_i,b_i]\subset(\alpha,\beta)\)（i=1..r），至少 positive width。记
\[
 \mathcal R_i=\{p:X^{a_i}<p\le X^{b_i},\ p\ {\rm prime},\ p\nmid N_i\},
 \quad H_i=\sum_{p\in\mathcal R_i}\frac1{p-1}
    \longrightarrow\log(b_i/a_i)>0 .
\]
删 p|N_i 的 harmonic≤\(O(L/X^{a_i})=o(1)\)，L=logX。所有 marker primes >Q、distinct 跨 i，且远小于 macro P_i（β<1）。定义共同基本 positive weight
\[
 \boxed{
 a_*(n)=\Lambda(n)1_{n\in\mathcal P(I)}
      \prod_{i=1}^r H_i^{-1}\!\sum_{\substack{p\in\mathcal R_i\\p\mid N_i-n}}1.}\tag{1}
\]
（I 外置0。）每 n 的一个 marker count≤\(\log(C_*X)/(a_iL)\ll1/a_i\)，故 \(0\le a_*(n)\ll_{\rm fixed}\Lambda(n)\)，常数不依 N_i。不假设 a_* 近原 Λ；它可能在多数 primes 上为0。若 a_*(n)>0，则 n 真 prime，且 **每个** \(P_i=N_i-n\) 各有一个 proper prime divisor p_i（P_i≫p_i），故均非 prime。一次构造同一个 n-weight 对所有 r 个 centers 同时删除 pairs。

GRH 下：
1. 若 \(\alpha+r\beta<1/2\)，则对所有 reduced AP 与 arbitrary prefix/interval，
\[
 \boxed{ \sum_{q≤Q}\max_{(b,q)=1}\sup_{J\subset I}
          \left|\sum_{\substack{n\in J\\n\equiv b(q)}}a_*(n)
                      -\frac{|J|}{\phi(q)}\right|
           \ll X^{1/2+\alpha+r\beta+o(1)}
           =o(XL^{-A}) }\tag{2}
\]
任意固定 A。即 nonnegative actual-prime-supported common weight，ordinary maximal BV polynomial Q，所有 centers 的真 prime counterpart weighted count 为0。
2. 若 \(2\alpha+r\beta+1/2<\gamma<1-\alpha\) 固定，partition I into blocks \(J\) 各长 \(X^\gamma\) 至 \(2X^\gamma+O(1)\)，存在另一个共同非负 weight \(a'(n)=(1+g_J(n))a_*(n)\) on J，\(\sup |g_J|=o(1)\)，support 保持 (1)，并且每 block **exact** 匹配 original true prime weights 的所有 primitive Dirichlet character moments of conductor≤Q（含 trivial）。因此每 complete block 的每 reduced AP q≤Q exact，任意 interval 的 aggregate discrepancy O(Q X^γ)=power-small。这在任意 \(\alpha<1/[2(r+3)]\) 可选 β>α 与 γ满足（以及 r 个互不交 exponent subinterval）；不是 √X level、不是 r growing。与 B40 不同，本非负性不靠 L² sign balance，来自以正 marker measure 为基准且 sup correction o(1)。

权始终只支持实际 prime n，但不能由 prime-support 误称仍然是原 Λ；新权可用来构造跨有限 N 的 common obstruction，**不证明**任何一个 Ni 是 exceptional，也不声称所有 B39/B37 的 unsigned centered/local tests 自动匹配。

## 2. Exact normalized CRT and actual prime AP

(1) 展 exp 为 r-tuples \(p_i\in\mathcal R_i\)（各 distinct，由 disjoint intervals）。每 tuple 需 n≡N_i mod p_i 对所有 i，d=∏p_i≤\(X^{r\beta}\)。若 p_i 恰除另一个 N_j（j≠i），完全不影响其它 distinct moduli CRT：唯一需要 p_i⊥N_i 在选带定义中已保证。对 q≤Q and (b,q)=1，所有 \(p_i>Q\) ⇒ d⊥q，且 all imposed residues reduced。CRT n 落一个 reduced residue mod q d。

GRH Dirichlet PNT for mod≤X^{O(1)}（对两前缀差 uniform，短 J 也给绝对误差），
\[
 \sum_{\substack{n\in J,\ n\ {\rm prime}\\
                   n\equiv b\bmod q,\ n\equiv N_i\bmod p_i\ (\forall i)}}
       \Lambda(n)
      =\frac{|J|}{\phi(q)\prod_i(p_i-1)}
          +O(\sqrt X L²).
\]
proper prime powers 原 ψ error 内单列、总 O(√X L²) per tuple；保留真 prime n 对 (1) 的支撑关键。**归一化的 exact main**
\[
 \left(\prod_i H_i^{-1}\right)
      \sum_{p_1,\dots,p_r}\prod_i\frac1{p_i-1}=1 .
\]
H_i 用的是实际 finite progression-density harmonic，不以 \(\log\log\) 渐近替代精确归一，尤其对后 exact moments。tuple数≤\(X^{r\beta}\)，normalizing product bounded by constants fixed；合成
\[
 \sum_{\substack{n\in J\\n\equiv b\bmod q}}a_*(n)
    =|J|/\phi(q)+O(X^{1/2+r\beta}L²)
\]
一致 q,b,J（无因 q-依赖区间失控）。再 Q 次求和即 (2)。这通过**正 multiplier weight** 避免 B40 的负重权风险；它不是删除后试图保持近Λ的小修正。

## 3. 精确 positive correction at polynomial Q

取所有 primitive chars conductors≤Q 的共轭封闭集合 \(\mathcal X_Q\)，incl conductor1, K≪Q²。在每 block J（length ≍H=X^γ），用 actual n∈P(I) 的 marker measure 定义
\[
 G^*_{\chi,\psi}(J)=\sum_{n\in J}a_*(n)\bar\chi(n)\psi(n).
\]
同一个 tuple CRT：χψ quotient conductor divides lcm(qχ,qψ)≤Q²，d=∏p_i 与所有 conductors coprime（p_i>Q）；用模 d chars **归一化 1/φ(d)** 施加 reduced class \(n\equiv N_i\bmod p_i\)（d 的组合 residue），与 χψ product。principal 总项仅 χ=ψ 且 AP char principal，因为 distinct primitive char quotient 非主、并且 modulus groups coprime。GRH twisted prime PNT+proper powers deletion 对每 tuple error O(√X L²)，sum tuples 后
\[
 G^*_{\chi,\psi}=|J|1_{\chi=\psi}+O(X^{1/2+r\beta}L²).
\]
Hermitian operator row sum error ≤\(K X^{1/2+r\beta}L²\ll X^{1/2+r\beta+2\alpha+o(1)}=o(|J|)\)。故 Gram invertible、\(\lambda_{\min}\asymp |J|\)，**不需当近真Λ measure**；是 marker construction 的独立 exact expectation。

令 desired moment discrepancy
\[
 d_\chi=\sum_{\substack{n\in J\\ n\ {\rm prime}}}\Lambda(n)\bar\chi(n)
         -\sum_{n\in J}a_*(n)\bar\chi(n).
\]
同一 CRT/GRH argument 对 a* 的单 character，各主项为 \(|J|1_{\chi=1}\)，原 actual prime PNT 亦同，故
\[
 \sup_\chi |d_\chi|\ll X^{1/2+r\beta}L²,\quad
 \|d\|_2\ll\sqrt K X^{1/2+r\beta}L² .
\]
解 \(G^* c=d\)，取 \(g_J(n)=\sum_{\psi}c_\psi\psi(n)\)。唯一性与共轭 family 强制 \(c_{\bar\psi}=\overline{c_\psi}\)，g_J real。蕴含
\[
 \sup_n |g_J(n)| \le \sqrt K\|c\|_2
       \ll \frac{K X^{1/2+r\beta}L²}{|J|}
       \ll X^{1/2+r\beta+2\alpha-\gamma+o(1)}=o(1).
\]
这次与 B40 的不同在 **discrepancy d 不是删除质量 M_J 的粗上界**，而是 exact CRT main cancellation 后的 GRH character error；因此即使 polynomial K，sup correction 也 power-small。定义 \(a'(n)=a_*(n)(1+g_J(n))\)（n∈J；其它0），真实非负，且所有 prime counterpart exclusions 保留（原支撑不扩大）。Exact target
\[
 \sum_{n\in J}a'(n)\bar\chi(n)
   =\sum_{\substack{n\in J\\n\ {\rm prime}}}\Lambda(n)\bar\chi(n)
 \quad\forall\chi\in\mathcal X_Q
\]
因为 correction matrix G*c=d；不是渐近，目标亦明确 true-prime weight 不包括 proper powers。

任何 Dirichlet char mod q≤Q 诱导自 primitive conductor≤q；对 prime n macro≫Q，两个 char 值相同。归一化正交性⇒每 complete J 的 reduced AP exact matching。nonreduced AP 双方都0（n prime>q）。对任意 J′⊂I，完整 blocks exact，至多2个边缘块。由于 conductor1 已匹配，a′ positive total mass每块等于 true prime Λ mass≈H；原 true prime Λ mass也是 O(H)。故 AP boundary absolute error≤O(H)，加总 Q：
\[
 \sum_{q≤Q}\max_{(b,q)=1}\sup_{J'\subset I}
\left|\sum_{n\in J',n\equiv b(q)}
        (a'(n)-\Lambda(n)1_{\{n\ {\rm prime}\}})\right|
 \ll QH\ll X^{\alpha+\gamma}=o(XL^{-A}),
\]
ordinary maximal BV vs original prime weights。γ选择及 α条件如 §1；各块 replicate，同一 n 的重权必须依其所属 block，但所有 Ni 一起由同一 n weight 避免。不是一个每 Ni 单独改变的 per-N model。

## 4. 此模型没有宣称通过 B39 的全部 short/localized tests：真实限制

B41 与 B39 是互补的障碍，而非无条件组合。B39 可满足广泛 band/unsigned tests 及 ordinary BV every fixed-power .5−δ，却不是真的 prime support；B41 确实支持在真实 primes n 上、joint finite centers 非负、poly AP matching，但目前**没有**证明 B30/B33/B37 的全部 centered/localized moments 或所有 B20 comparisons。

事实上可明确看到 B41 polynomial marker 可能改变这些额外观测：单中心时令 marker range \(p\in[X^a,X^b]\)，short-ramp cutoff \(\alpha_{\rm ramp}=X^\theta\) 若 θ>b 固定，B34/B37 conditional true short Euler calculation 对 p|P 的 **nonempty conditional main cancellation** (\(d=d_1 d_2,\ \sum_{d_1|p}\mu(d_1)=0\)) 可能把本 A* 的 short unsigned main 降低；要在整个 p interval 下实际 BV 搭配时仅在 θ+b<.5 的安全模范围内使用这一计算（不能把 polynomial p≤α 随意带入 cutoff 太高）。在这个合法范围内（可取足够小 a,b 并选 b<θ<.5−b），A* 甚至可以使真实 full short ramp main 消失而真实Λ本身的 full short main为 |I|S。故 **B41 并不冒称通过完整 B39 矩族**；一个模型强真prime support/跨N，另一个强其他 constraints。

单中心 hybrid \(Λ(n)[1-R_Z(P)+R_Z(P)W_{\rm poly}(P)]\) 可以保留所有 small-band comparisons（R_Z off marked support），但同样有上述 extra short-moment 非平凡限制；且保持所有 θ<.5 若尝试 forcing marker p>√X，又超出当前 CRT 每 tuple GRH error 合并预算。此处不宣称 hybrid 已满足 B39 全 constraints。

结论：nonnegative true-prime-supported、finite multi-center common weight 加 ordinary polynomial-level AP moments，确实不足以推出这些中心有 prime counterparts；该结论使用 actual primes 和 GRH，没有造假 prime支持。若要证明原 Λ 的 Goldbach pair positivity，必须使用它未经 marker weight 修改的真实算术身份，及更强 joint/short-divisor constraints；闭合这一 combined obstacle 仍需新内容。B41 是明确的 cross-N/positive-model 不足性说明，不是证明 Ni exceptional 或 Goldbach 失败。

## 5. 有限复验

[verify-B41.mjs](verify-B41.mjs)、[verification.json](verification.json) 实际 V8 integer/rational finite checks：432 个 disjoint conductor CRT orthogonality，3 个 exact marker normalization，93 个真实 finite prime-support no-counterpart examples，4 个可解有限 Gram blocks 的16个 exact rational moment equality。小规模中3个 correction 后非负、1个非负未满足，脚本诚实记载；定理的 positivity 是**大 X asymptotic** via sup correction o(1)，不声称任意 finite toy block 都非负。有限权重测试用 unit weights，不是 GRH Λ asymptotic 验证。无Lean运行。
