# B28：少标记的双重 sieve、全锐核边界消去与两个中小因子的复合扇区

2026-12-29｜接 [B25 全低导子 Euler affine 核](../../25-full-cutoff-euler/B25/B25-full-cutoff-euler-and-sign-barrier-zh.md)、[B26 全 marked/Cramér 消去](../../26-full-marked-residual/B26/B26-full-marked-and-cramer-residual-GRH-zh.md)、[B27 真 prime/semiprime 与 dominant-prime](../../27-dominant-and-semiprime/B27/B27-dominant-prime-and-semiprime-GRH-zh.md)。本稿提供两个新的**实际、非固定 \(\omega\)** 缩减：
1. 对所有少标记 P（无需先找特殊 prime），在真实 \(\Lambda\) 权下，B25 的 low near-divisor error 与 high q-window near-divisor 全部为 \(o(N)\)。于是全 unmarked 剩余变成精确 affine ramp 加显式 partial Möbius step（不再只是 B25 的 crude error）。
2. 对少标记、squarefree、单位 P，如果 P 有两个不同 \(p_1,p_2\le f\)（bands 起点之外），且 \(p_1p_2\ge L^{B_m}\) 某固定充分大 B_m，则这部分完整 low+high signed contribution 为 \(o(N\mathfrak S(N))\)。特别涵盖两个中素数 \(L^B\le p_i\le f\)，还允许一个较小而另一个足以使 product 大。

局部 sieve 与 kernel 消去本身无条件；之所以只需剩余 unmarked，是 B26 的 GRH 条件性 theorem。仍不宣称已处理剩余 rough P、semiprime Q 的临界常数或 Goldbach。

## 1. 设定、结论

沿 B26 锐截断：偶 N 趋大、\(L=\log N,\ell=\log L,X=N,\ P=N-n,\ \alpha=\sqrt N/L^D,\ R=R_{\rm low}=\sqrt N\exp[-C_A\ell^2/\log\ell],K=\lfloor N/\alpha\rfloor\)。标准 bands \(f=e^{L^\kappa}\), \(w_1=L^\kappa,w_{i+1}=8c w_i\), \(p\le e^{L^\vartheta}\) 且 p⊥N，原条件 \(0<\kappa<\vartheta,\ 2\vartheta+3\kappa<1\)。选择固定 \(\vartheta=1/4\)，c 足够大（任意固定≥2），及 \(\kappa>0\) 充分小，使
\[
 \delta=\frac{(\vartheta-\kappa)\log c}{\log(8c)}>\kappa .
\]
比如先选 c 后让 \(\kappa\) 远小于 \(\vartheta\log c/\log(8c)\)，与 \(2\vartheta+3\kappa<1\) 同时可行。所有 B20/B26 其它参数按该 band range 选固定足够大。记 \(H=1+\log(K/R)+C'\ell^2/\log\ell=O(1+\ell^2/\log\ell)\), \(x_0=e^{C'\ell^2/\log\ell}\) 为 B25/B27 uniform Euler 阈值（C' 固定随误差 A）。保留 B26 真正 low/high kernels \(K_L(P),K_H(P)\) 和 r=1 correction。 
物理域只需 P unit、squarefree、\(\varpi(P)<K_0\)，以及 n,P≥N/L^{C_b} 的 polylog central 区（B26 已把外端/非单位/prime powers 按 \(\tau(P)L^4\) 的绝对界付成任意 log 小量；本稿同样可单独用该界估外端）。对每个这样的 low mark configuration，存在 \(|T'|<K_0\) 的 allowed band subset，使 P 避开其余所有 bands 的产品 \(\Pi\)。配置数 \(\ell^{O(K_0)}=L^{o(1)}\)，并且一致 
\[
 \sum_{p|\Pi}1/p=\delta\log L+O_{K_0}(1),\quad
 \prod_{p|\Pi}(1-1/p),\quad \prod_{p|\Pi}(1-1/(p-1))\ll L^{-\delta}.
 \tag{1}
\]
以下绝对 upper bound 可逐配置计数并累加，真实 P 会被重计 ≤配置数，故合法。

## 2. 自足的 uniform upper sieve（小禁类数、真实 growing coefficient）

此节给后续 subpower divisor ranges 所需的 elementary upper bound，避免把 fixed coefficient 的筛 theorem 错用。对整数 J\(\asymp N^{1/2+o(1)}\)（取相邻整数不影响），在 \(1\le h\le J\) 对每 prime \(p\le y\) 禁 \(\nu(p)\le2\) 个类，\(\nu(p)<p\)。选 sieve \(z=J^{1/100},\,y=z^{1/8}\)；允许 \(\nu(p)=0\) 的 primes 不纳入 sieve 权。令 \(\mathcal P=\{p\le y:\nu(p)>0\},\, f_s(p)=\nu(p)/p,\ g_s(p)=f_s(p)/(1-f_s(p))\)，在 squarefree products of \(\mathcal P\) 上乘法延拓。定义
\[
 G(z)=\sum_{d\le z,\ d|\prod_{p\in\mathcal P}p}\mu^2(d)g_s(d)
 \ \ge\ \tfrac12\prod_{p\in\mathcal P}(1+g_s(p)).
\]
后一不等式：以总 Euler 乘积归一给独立 subset，p 被选的概率 \(f_s(p)\)，则 \(\mathbb E\log d\le 2\sum_{p\le y}\log p/p=2\log y+O(1)<\frac12\log z\)，Markov 丢失 d>z 的概率<1/2。此独立 subset 仅是归一权数学恒等式，不假设 h 的算术事件独立。

取 Selberg 权 \(\lambda_d=\mu(d)g_s(d)/[f_s(d)G(z)]\sum_{k\le z/d,(k,d)=1}\mu^2(k)g_s(k)\)，限定 d,k 是 \(\mathcal P\) squarefree products。则 \(\lambda_1=1,\ |\lambda_d|\le g_s(d)/f_s(d)\ll(\log z)^2\)（p≥3 每因子 ≤\((1-2/p)^{-1}\)，p=2 的最多一类单列，Mertens）。对任意允许 h，\(\sum_{d≤z:\ h\text{ 满足 }d\text{ 上全部禁类}}\lambda_d=1\)（仅 d=1），所以平方的和值 upper bounds 人数。
CRT 每 \([d,e]\) 的相应交事件数为 \(J f_s([d,e])+O(\nu([d,e]))\), \(\nu([d,e])\le\tau(d)\tau(e)\)。主二次型
\[
 \sum_{d,e\le z}\lambda_d\lambda_e f_s([d,e])
 =\sum_{\ell\le z} g_s(\ell)^{-1}\Big(\sum_{d\le z,\ell|d}\lambda_d f_s(d)\Big)^2=1/G(z).
\]
第一等式来自 \(1/f_s((d,e))=\sum_{\ell|(d,e)}1/g_s(\ell)\)；第二由 divisor inversion，内和 \(=\mu(\ell)g_s(\ell)/G(z)\)（代 \(\lambda_d\) 即其逆变换）。因此人数
\[
 \ll J\prod_{p\le y}(1-\nu(p)/p)+O(z^2(\log z)^{O(1)}).
\]
因每 p≤y 至多2类（p=2至多1），乘积 \(\gg1/\log^2(2y)\)，remainder 幂小可吸收。得到**同一绝对常数**的 uniform 界
\[
 \#\{\text{admissible } h\le J\}\ll J\prod_{p\le y}(1-\nu(p)/p). \tag{2}
\]
y≥全部 bands primes（exp(\(L^\vartheta\))=N^{o(1)}），这一自足证明不需未知 growing residue estimates。

两个具体用法：
1. 普通整数 \(d\) 避开 Π：令唯一禁类 \(d\equiv0\) 于每 p|Π，其他0。对 \(D=N^{1/2+o(1)}\) 长度，一次 (2) 给 \(\#\{d\le2D,(d,\Pi)=1\}\ll D L^{-\delta}\)。故对任意 \(D_1\le D_2\) 均 \(N^{1/2+o(1)}\)，dyadic 分割一致
\[
 \sum_{\substack{D_1<d\le D_2\\(d,\Pi)=1}}\frac1d
 \ll (1+\log(D_2/D_1))L^{-\delta}. \tag{3}
\]
不依赖真正区间的相对长度；用 dyadic 完整块上界即可。
2. 固定 \(A\perp N\Pi,\ A=N^{1/2+o(1)},\ J=N/A\)，数 n=N−Ah 真 prime、\(h\le J\)、h⊥Π，并限定 n 中央使 n>y。若 p|A，则 n 为 mod p 非零常数、p不在 Π，\(\nu(p)=0\)。若 p∤A，prime n>y 给禁 \(h\equiv N A^{-1}\pmod p\) 一类；p∈Π 时额外禁 h=0，因 p⊥N,A 两类不同，p>2。p=2|N 不在 Π，只一类。于是
\[
 \prod_{p\le y}(1-\nu(p)/p)
 =\prod_{p\le y}(1-1/p)
   \prod_{p\le y,p|A}(1-1/p)^{-1}
   \prod_{p|\Pi}(1-1/(p-1)).
\]
且 \(A/\phi(A)\ll\ell\) uniformly \(A\le N^{O(1)}\)（Mertens p≤L、大 prime 数量上界）。乘 \(\Lambda(n)\le L\)、\(\log J\asymp L\)，由 (1),(2) 得
\[
 \sum_{\substack{h\le N/A,(h,\Pi)=1\\N-Ah\ {\rm prime,\ central}}}\Lambda(N-Ah)
 \ll \frac{N}{A}\frac{A}{\phi(A)}L^{-\delta}
 \ll \frac{N}{A}L^{-\delta}\ell. \tag{4}
\]
这个 h 只要求 prime n 与 avoidance，不要求 h 是 prime；与 B27 两 linear prime 的 \(1/L\) 版本不同。两个独立**物理因子** d 与 h 都避免 Π，才产生下面双 harmonic saving；单独对 P 做 divisor-weighted sieve 的一次 \(L^{-2\delta}\) 不会提供同样的小窗口精度。

## 3. 全 unmarked 的 near-divisor error 已可删除（无需两个选定 prime）

令 \(P=d h\)，d∈\((R/x_0,K]\)，则 \(d,h\asymp N^{1/2+o(1)}\) 在 central P，且 unit P 给 d⊥N、unmarked fixed Π 给 d,h⊥Π。按 (4) 对每 d 求 h 域的 Λ 质量，再以 (3)：
\[
 \sum_{\substack{n\ {\rm prime,\ central}\\ P\perp N\Pi}}
 \Lambda(n)\,\#\{d|P:R/x_0<d\le K\}
 \ll N \ell L^{-\delta}\sum_{\substack{R/x_0<d\le K\\(d,\Pi)=1}}1/d
 \ll N(H+1)\ell L^{-2\delta}.
\]
配置数 poly(ℓ)，因此全 unmarked
\[
 D_{\rm near}^{\Lambda}:=\sum_{n\,{\rm prime,\ central},\ (P,N)=1,\ \varpi(P)<K_0}
 \Lambda(n)\#\{d|P:R/x_0<d\le K\}
 \ll N L^{-2\delta+o(1)}. \tag{5}
\]
任何固定 H、\(\ell\) 幂仍吸收于 \(L^{o(1)}\)，nonprime 首端和外端已有 B26 绝对界。 
**Low 全部**：B25 (6) 的误差 \(O_A(\tau(P)\ell L^{-A}+(H+\ell) D_{\rm near}(P))\)，在这里对所有 unmarked P 的真实 \(\Lambda\mu\) 累加，第一项由 \(\sum\Lambda \tau(P)\ll NL^2\) 小，第二由 (5) 变 \(o(N)\)。所以可将真实 \(K_L(P)\) 换为以下 affine divisor ramp，产生总 \(o(N\mathfrak S(N))\)（事实上 oN）：
\[
 \boxed{K_L^{\rm aff}(P)=
      \sum_{\substack{d|P,d\le R}}\mu(d)\left(\log(R/d)+c_N+
                 \sum_{p|d}\frac{\log p}{p-1}\right)-\mathfrak S(N),}
 \tag{6}
\]
此处仅 unit P，所有 d⊥N 自动；\(c_N=\gamma_{\rm E}+\sum_{p|N}\log p/(p-1)\)。不能漏 \(-\mathfrak S(N)\)：它来自 r=1 排除，但在 unmarked 权下 B21 正质量给这常数项亦 negligible。

**High 全部**：B26 (1) 中固定 d 的 q-window positive absolute bound \(O((1+H)^3)\)（B27 (7) 的理由，不乘 τ）；若 \(d>R/x_0\)，由 (5) 该部分总 oN，可以掉。若 \(d\le R/x_0\)，对于固定 e⊥dN，\(\mathcal D_{deN}(x)\) 的 B27 (5) uniform affine slope \(\phi(deN)/(deN)\) 在所有 \(q\ge R/d≥x_0\) 适用；对 monotone ramp Abel 后令 \(u=dq\)，得与 d 无关积分
\[
 I(P,e)=\int_R^K \log(P/(u e\alpha))_+\,du/u,\quad 0\le I(P,e)\ll H^2,
\]
误差 \(O_A(H L^{-A})\) 每 d,e，sum e weight ≤O(H)，sum d ≤τ(P)，依总 weighted τ 任意 log 小。主权
\[
 \frac{\phi(N)}N
 \sum_{\substack{e\le E_H\\(e,N)=1}}\frac{\mu(e)}e I(P,e)
 \sum_{\substack{d|P,d\le R/x_0\\(d,e)=1}}\mu(d)\frac{\phi(d)}d.
\]
再次用 (5) 将 d cutoff 补到≤R（每 d 时外层绝对 ≤\(O(H^3)\)，差仅近 divisor），得到可替换整个 high 的显式 step kernel：
\[
 \boxed{K_H^{\rm step}(P)=\frac{\phi(N)}N
  \sum_{\substack{e\le E_H\\(e,N)=1}}\frac{\mu(e)}e I(P,e)
  \sum_{\substack{d|P,\,d\le R\\(d,e)=1}}\mu(d)\frac{\phi(d)}d .}\tag{7}
\]
其 error 在**所有未标记物理 P**上的真实 \(\Lambda\mu\) 加权为 oN。结合 B26（GRH）得锐全余项简化为
\[
 \mathcal E_\alpha(N)=-
 \sum_{\substack{n<N,\ (P,N)=1\\\varpi(P)<K_0}}
 \Lambda(n)\mu(P)\big(K_L^{\rm aff}(P)+K_H^{\rm step}(P)\big)
 +o(N\mathfrak S(N)).
 \tag{8}
\]
这里没有宣称 affine ramp 或 high step 的有号和已经小；新结果是 B25 的 near divisor cumulative error **确实在剩余未标记域被双筛消去**，不再需要将 crude \(N H^2\) 上界当最终障碍。

## 4. 具有两个 sub-f prime 因子的更强实际扇区（低核 double pair）

现取一个实际 P unit squarefree unmarked，且存在不同 primes \(p_1,p_2\le f\) 满足 \(b=p_1p_2\mid P,\ b\ge L^{B_m}\)（固定 \(B_m>3\)，例如10）。p_i 可一个很小，只需 product 大；二者不在任何 band。选 canonical pair（例如 lexicographically first feasible）用于 pointwise far bound；对 near positive 上界稍后扩成所有 feasible pairs。 
设 \(d_0|P/b\)。由于 \(f_{p_i}(P)=-1\)，原 **全** low sum \(G_R\) 可精确 pairing：
\[
 G_R(P)=\sum_{d_a\mid b}\mu(d_a)\,H_{R/d_a}^{(b)}(P),\qquad
 H_X^{(b)}(P)=\sum_{\substack{r\le X,\mu^2(r)=1\\(r,Nb)=1}}f_r(P).
\]
对 \(r\perp b\), \(f_r(P)=f_r(P/b)\)，以 B25 exact expansion 展开 H：
\[
 H_{R/d_a}^{(b)}(P)=
 \sum_{\substack{d_0|P/b,\ d_0\le R/d_a}}\mu(d_0)b_{\rm wt}(d_0)
       \mathcal C_{N b d_0}(R/(d_a d_0)),
\]
其中 \(b_{\rm wt}(d)=\prod_{p|d}(p-1)/(p-2)\) 区别 product b。由于 P squarefree, unit，\(d_0\perp bN\)。
设 \(D_1=R/(b x_0)\), \(W=\log(b x_0)\le2 L^\kappa+O(H)\)。
若 \(d_0\le D_1\)，四项 \(d_a|b\) 均入且 \(R/(d_a d_0)\ge x_0\)，B25 Euler 渐近统一适用。乘 \(\mathfrak S(N)b_{\rm wt}(d_0)\)，主项为
\[
 b_{\rm wt}(b)^{-1}
 \left[\log(R/d_0)-\log d_a+c_{N b d_0}\right].
\]
其四项 \(\mu(d_a)\) 交替和精确为0（\(\omega(b)=2\)，常数与 prime-additive log 都消失）。误差总 \(\ll_A\tau(P)\ell L^{-A}\)。若 \(D_1<d_0\le R\)，仅 d_a 满足正区间时有贡献，B25 global \(\mathfrak S(Q)\mathcal C_Q(x)\ll\log(2x)+\ell\) 给每项乘 S(N)b_wt(d0) 后 \(\ll W+\ell\)（\(1/b_{\rm wt}(b)\le1\)；\(x≤R/d_0< b x_0\)）。因此实际
\[
 |\mathfrak S(N)G_R(P)|\ll_A\tau(P)\ell L^{-A}
      +(W+\ell)\#\{d_0|P/b:D_1<d_0\le R\}. \tag{9}
\]
减 r=1 的 \(-\mathfrak S(N)\) 在 unmarked 正质量 B21 下 \(o(N\mathfrak S(N))\)，保持真实 K_L。

## 5. High 扇区的 exact d_a normalization 与 far gcd 降阶

在 B26真实 high (1) 拆 \(d=d_a d_0,\ d_a|b,\ d_0|P/b\)。**不删 q 与 d_a 的互素条件**，固定 d0、da,e，q 的限制仍 \((q,N d_0 d_a e)=1\)，且 \(e\perp Nd_0 d_a\)。若 \(d_0\le D_1=R/(b x_0)\)，q-window \([R/(d_0 d_a),K/(d_0d_a)]\) 的下端≥x0，B27 的 \(\mathcal D_{N d_0 d_a e}\) affine (5)、Abel 同样 uniform，主积分恰 \(I(P,e)\) 不依 d0,da。该主项的 \(\mu(d_a)\) 加和使用 \(\phi(N d_0 d_a e)/(N d_0 d_a e)\)：因 \(d_0\perp d_a,\ d_0d_a\perp eN\)，确为
\[
 \frac{\mu(d_0)\phi(N)}N\frac{\phi(d_0)}{d_0}
  \sum_{\substack{e\le E_H\\e\perp N d_0}}
  \frac{\mu(e)}e I(P,e)\sum_{\substack{d_a\mid b\\(d_a,e)=1}}\mu(d_a)\frac{\phi(d_a)}{d_a}
 =
 \frac{\mu(d_0)\phi(N)}N\frac{\phi(d_0)}{d_0}\frac1b
 \sum_{\substack{e\le E_H\\e\perp N d_0}}\frac{\mu(e)\gcd(b,e)}e I(P,e).
\]
这是实际 high normalization \(\mu(d)/\phi(q)\) 导出的 \(\phi(d_a)/d_a\)，不是错误地用 low b(d_a) 权配对。因 \(b\) squarefree、2 primes distinct，\(\sum_{d_a|(b), (d_a,e)=1}\mu(d_a)\phi(d_a)/d_a=(e,b)/b\)。
\(\,I(P,e)\ll H^2,\ \sum_{e≤E_H}\gcd(b,e)/e\ll\tau(b)(1+\log E_H)\ll H+1\)，遂每个 far d0 的真实 high contribution ≤\(O(H^3/b)+O_A(L^{-A})\)。对 canonical pair \(b\ge L^{B_m}\)，far d0≤τ(P)，故其 weighted absolute 总
\(\ll N L^2 H^3/L^{B_m} + O_A(N L^{2-A})=o(N)\)，用 \(\sum\Lambda\tau(P)\le L\sum\tau(P)\ll NL^2\)。这里 B_m>3 足够，不需要对所有 pair 再累加（若两 p 均≥L^B 更强）。

近处 \(D_1<d_0\le K\)，每 d_a 的 q-window harmonic (6) ≤O(H)，e harmonic O(H)，ramp O(H)，故每 d0 的真实贡献 ≤O(H³)（最多四项）。因此实际 high 满足
\[
 |K_H(P)|\ll \tau(P)H^3/b+O_A(\tau(P)L^{-A})
      +O(H^3)\#\{d_0|P/b:D_1<d_0\le K\}, \tag{10}
\]
并已控制前两项的绝对 Λ-weighted sum。

## 6. near double-sieve 的最后计数（真实二 selected-prime sector）

对 (9),(10) 的正 near divisor count，允许把 canonical pair 放宽成遍历所有 distinct eligible p1,p2≤f、b≥L^{B_m}，只会增大 upper bound。固定 p1,p2 及一个 missing Π，split \(P=b d_0 h\)，\(d_0\in(D_1,K]\)，\(P\perp N\Pi\) ⇒ \(A=b d_0\perp N\Pi,\ h\perp\Pi\)；p_i≤f 不在 bands，单位 P 确保 b⊥N。又 \(b\le e^{2L^\kappa}=N^{o(1)}\)，
\[
 A\ge b D_1=R/x_0=N^{1/2-o(1)},\quad A\le bK=N^{1/2+o(1)}
\]
所以 \(J=N/A=N^{1/2+o(1)}\)，精确满足 §2 uniform sieve 的长度。应用 (4) 对 h 计真 prime \(\Lambda(N-Ah)\)，得到 \(\ll N\ell L^{-\delta}/(p_1p_2 d_0)\)。再应用 (3) 对 d0 的 harmonic near interval（width \(\log(K/D_1)=O(W+H)\)），且 d0⊥Π，得到
\[
 \sum_{\substack{\text{此扇区 squarefree }P,\,n\ {\rm prime}\\\varpi(P)<K_0}}
 \Lambda(n)\#\{d_0|P/(p_1p_2):D_1<d_0\le K\}
 \ll N L^{-2\delta+o(1)} (1+L^\kappa+H).
\]
上式实际是先固定 p1,p2 加权再 sum 整个 pair 扇区；记号 \(p_1,p_2\) 可取 canonical，upper 通过遍历所有 pair 乘 \(\sum_{p_1,p_2\le f}1/(p_1p_2)\ll\ell^2\) 与配置数 poly(ℓ)，都已吸入 \(L^{o(1)}\)。平方与 \((d_0,h,b)=1\) 等限制可放宽做 upper bound，不增加遗漏。 
将 \(W+H=O(L^\kappa+H)\) 代 (9),(10)：low near \(\ll N L^{2\kappa-2\delta+o(1)}=o(N)\)，high near \(\ll N L^{\kappa-2\delta+o(1)}=o(N)\)，因固定 κ<δ 且 H=L^{o(1)}。Prime powers n 总 \(\sqrt N L^{O(1)}\) 乘真实 (3) 为幂小，不需 sieve；outer endpoint 由 B26 (3) 同样已付。Far error 与 r=1 correction 如上，所以此整个实际 unmarked squarefree 扇区的 **signed contribution**（甚至除常数 correction 外按绝对）为 \(o(N\mathfrak S(N))\)。

## 7. 新余项分界及诚实障碍

结合 B26/B27：
- marked physical P 的真 prime signed portion 与 Cramér model 已在 GRH 下消去；
- prime P 的 favorable 约 half Goldbach 项、semiprime 的显式 \(\mathcal Q(N)\)、dominant large-prime/h-small 的 ≥3-prime sector 已由 B27 隔离；
- 本稿进一步删除剩余 unmarked 物理 P 中有两个 ≤f distinct primes、其 product≥\(L^{B_m}\) 的全部低高贡献；并对**所有剩余 P**将 kernel 精确简化为 (6),(7)，near-boundary total 已通过双重 sieve 消去。

仍剩真正 rough 或单-medium prime（若多个都极小、两两乘积 \(<L^{B_m}\) 也未由本稿覆盖）的 composite P，以及 B27 的 \(\mathcal Q(N)\) 必要单侧常数。全 \(\mathcal E_\alpha\) 的符号未证。二个 sub-f prime 不是“正态独立事件”；真实消去来自两个 prime 的 exact low 交替、actual high gcd/b 与同时 d0,h 都避开其余 bands 的两次 harmonic saving。不能把它泛化为只有一个这样的 prime 时的低核取消，因为此时 affine \(\log d_a\) 的 first difference 不消失。

## 8. 检验

[verify-B28.mjs](verify-B28.mjs) 与 [verification.json](verification.json) 是实际 V8 执行：189组真实 low two-prime pairing 的共同公分母整数核验，4200组 high \(\sum_{d_a|b,(d_a,e)=1}\mu(d_a)\phi(d_a)/d_a=\gcd(e,b)/b\)，564组普通/局部合并类及44组 p|A 无禁 n 类，15组 Selberg 归一化 \(\lambda_1=1,Q=1/G\) 的有限浮点容差检查。有限 tests 核代数和局部常数，不代替上面的完整分析证明/GRH。未运行 Lean。
