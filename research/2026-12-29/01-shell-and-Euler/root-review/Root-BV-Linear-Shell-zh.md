# 第一圈 log 厚度：真素数的线性误差可无条件消去，精确剩余二次反射协方差

2026-12-29 下午，主代理提出、A 线独立复核。仅在 \(|\beta|\le Y/X\)、\(Y=(\log X)^B\)（固定 \(B\ge0\)）及第一圈 \(3Q/2<q\le2Q,\ Q=X^{1/4}\) 的全部既约分子上。不是整个临界小弧，也不宣称误差为 \(X^{5/6}\)。

令 \(A_d(r,\beta)=\sum_{n\equiv r(d)}\Lambda(n)V(n/X)e^{in\beta}\)、\(S=S(\beta)\)，
\[
E_d(r,\beta)=A_d(r,\beta)-\frac{S}{\varphi(d)}1_{(r,d)=1}.
\]
普通最大型 Bombieri–Vinogradov、PNT 和对权 \(V(n/X)e^{in\beta}\) 的分部求和给任意 \(A>0\)
\[
\sum_{d\le2Q}\max_r|E_d(r,\beta)|
\ll_A(1+X|\beta|)X(\log X)^{-A}.
\tag{1}
\]
这里使用通常 BV 的模数上限 \(\sqrt X/\log^C X\)，足以涵盖 \(2X^{1/4}\)。若 \((r,d)>1\)，可能的项仅为 \(p\mid d\) 的素数幂，其模数总权 \(O(\omega(d)\log X)\)，求和仍被 (1) 吸收。既约类把连续主项改为 \(S/\varphi(d)\) 的误差由 q=1 的 PNT 与 \(\sum_{d\le2Q}1/\varphi(d)\ll\log^C X\) 吸收；常数可依赖固定 V。

写
\[
U_q^*=\varphi(q)^{-1}\sum_a^*S(2\pi a/q+\beta),\quad
e_q=U_q^*-\mu(q)S/\varphi(q)=O(\log^2 X),
\]
以及 \(D_a=S(2\pi a/q+\beta)-U_q^*\)。对所有 \(q\)（不必平方自由），
\[
T_q(N,\beta)=\sum_a^*D_a e^{-2\pi iNa/q}
=\sum_{d\mid q}d\mu(q/d)E_d(N,\beta)-c_q(N)e_q .
\tag{2}
\]
证明：展开 \(c_q(n-N)\) 并消去主项，乘法恒等式
\[
\sum_{d\mid q,(d,N)=1}\frac{d\mu(q/d)}{\varphi(d)}
=\frac{\mu(q)c_q(N)}{\varphi(q)}
\]
逐素数成立；\(q=p^k,k\ge2\) 时若 \(p\nmid N\) 两项均为 \(p/(p-1)\) 相消，若 \(p\mid N\) 均无。另一方面 \(e_q=O(\log^2 X)\) 来自对既约 \(a\) 平均的 Ramanujan 和，非互素的坏幂总质量 \(O(\omega(q)\log X)\)。

在完整分子和中，线性交叉项为
\[
\int_{|\beta|\le Y/X}e^{-iN\beta}
\sum_{q\sim Q} 2U_q^* T_q\,\frac{d\beta}{2\pi}.
\]
用 (2) 与 \(|U_q^*|\le |S|/\varphi(q)+O(\log^2 X)\)。调换 d,q 求和，
\[
\sum_{q\sim Q,d\mid q}d/\varphi(q)\ll\log^C X,\qquad
\sum_{q\sim Q,d\mid q}d\ll Q.
\]
故含 \(E_d\) 项绝对值（积分前）\(\ll (|S|\log^C X+Q\log^2X)\sum_d|E_d|\)。\(|S|\ll X\)，结合 (1) 积分宽度 \(Y/X\)，取任意大的 A，得到对每个 \(K>0\)
\[
\boxed{\left|\int e^{-iN\beta}\sum_{q\sim Q} 2U_q^* T_q\,d\beta/(2\pi)\right|
\ll_{B,K} X/\log^K X.}
\]
漏写的平均误差项也可控制：\(\sum_{q\sim Q}|c_q(N)|\ll Q\tau(N)\)，交叉积分至多 \(X^{o(1)}Y\) 乘对数，远小于所需界。

**精确二次项。** 令 \(D'_a=S(2\pi a/q+\beta)-\mu(q)S/\varphi(q)\)，于是 \(D_a=D'_a-e_q\)。\(D'_a\) 是模 q 权 \(E_q(r,\beta)\) 的加法 Fourier 变换。在 d|q 时把 \(E_q\) 按模 d 聚合恰得 \(E_d\)，因为既约类上均匀质量的投影仍均匀。因此
\[
\begin{aligned}
\sum_a^*(D'_a)^2e^{-2\pi iNa/q}
&=\sum_{r,s\bmod q}E_q(r,\beta)E_q(s,\beta)c_q(r+s-N)\\
&=\sum_{d\mid q}d\mu(q/d)C_d(N,\beta),\\
C_d(N,\beta)&=\sum_{r\bmod d}E_d(r,\beta)E_d(N-r,\beta).
\end{aligned}
\]
注意这是 \(E_dE_d\) 的有号反射乘积，不是 \(|E_d|^2\)；复权时也不能偷换为共轭内积。将 \(D'\) 改回 \(D\) 的交叉与平方修正用 (1)、\(e_q\) 和上式的线性探针控制，在 log 厚度积分后同样为 \(O_{B,K}(X/\log^K X)\)。

换序后，除上述小误差外，第一圈原有号余项还需控制
\[
\boxed{\int_{|\beta|\le Y/X} e^{-iN\beta}
 \sum_{d\le2Q} d \left(\sum_{k:\,3Q/2<dk\le2Q}\mu(k)\right)
 C_d(N,\beta)\frac{d\beta}{2\pi}.}
\]
这使障碍更具体：真正算术级数的反射协方差，乘一个明确的 Möbius 壳权。普通 BV 只控制一阶最大偏差；取 \(C_d\) 绝对值后会引入多余的 Q 量级，不能把它当作已控制的二次项。尤其 \(d\asymp Q\) 时内层 \(k\) 只有极少整数，不能指望普通长区间 Möbius 相消。

本轮仅证明线性项为任意对数节省、给出二次项精确恒等式。若能证明右框对每个目标为 \(o(X)\)，即可剥离该窄有理壳；若要恢复原 \(5/6\) 余量仍需明确的幂节省。即便此壳剥离，其他小弧仍存在。
