# A10. An annular beat-frequency obstruction and the local Haar limit of fast phases

**Status.** Unconditional harmonic analysis of a finite positive cosine packet, not an estimate for actual Dirichlet zeros. The new implication relative to A9 is that a persistent obstruction must contain a *nonzero, bounded beat*, not merely an exact relation or a high carrier. This note makes no priority claim for the component Fourier/torus arguments and does not prove Goldbach.

## 1. Finite annular inverse statement

Let
\[
 C(t)=\sum_{j=1}^J w_j e^{-d_jt}\cos(tg_j),\qquad
 M(t)=\sum_{j=1}^J w_j e^{-d_jt},
\]
where $J\ge1$, $w_j>0$, $d_j\ge d_0>0$ and $g_j$ are real. Conjugate heights can and should be combined as a single weighted cosine. Put $I=[a,b]\subset[0,1)$ with $a<b$, $s=(a+b)/2$ and $h=(b-a)/2$. Suppose
\[
 |C(1)|\ge1-\eta,\qquad C(t)\le 1+\epsilon\quad(t\in I),\qquad
 M_*=(1-\eta)e^{d_0(1-b)}>1+\epsilon,\quad 0\le\eta<1,\ \epsilon\ge0.
\]
The early bound is one-sided; stationarity is not required. Choose any $0<\delta<\pi/2$ with $M_*\cos\delta>1+\epsilon$, e.g. $\cos\delta=(1+(1+\epsilon)/M_*)/2$. Write
\[
 q=(1+\cos\delta)/2,\quad \beta_K=4^{-K}{2K\choose K},\quad
 c_0=\beta_K^J,\quad \Delta=c_0-q^K.
\]
Choose an integer $K\ge1$ with $\Delta>0$, and put $D=\Delta/(1-c_0)$. There is $0\ne k\in\mathbb Z^J$, $\|k\|_\infty\le K$, such that, with $\nu=k\cdot g$,
\[
 \cos(s\nu)\operatorname{sinc}(h\nu)\le-D,\qquad
 \frac{\pi}{2s}<|\nu|\le\frac{1}{hD}.                    \tag{1}
\]
Here $\operatorname{sinc}(x)=\sin(x)/x$, continuously extended at zero. In particular an exact relation $\nu=0$ **does not count**. When all individual frequencies tend to $+\infty$ in a family with fixed $J$ and uniform parameters, a subsequence has one fixed vector $k$ with both signs and $k\cdot g$ converging in a compact interval disjoint from zero. (The strict lower bound in (1) also stays strict in the limit, by the negative margin and continuity.)

**Proof.** For $t\in I$,
\[
 M(t)\ge e^{d_0(1-b)}M(1)\ge M_* .
\]
All phases cannot simultaneously lie within distance $\delta$ of $0\bmod 2\pi$, since then $C(t)\ge M_*\cos\delta>1+\epsilon$. Consequently on $I$,
\[
 0\le P_K(tg):=\prod_{j=1}^J\left(\frac{1+\cos(tg_j)}2\right)^K\le q^K.
\]
Expanding using $(1+\cos\theta)/2=(2+e^{i\theta}+e^{-i\theta})/4$, the Fourier coefficients of $P_K$ are
\[
 c_k=\prod_{j=1}^J4^{-K}{2K\choose K+k_j},\quad |k_j|\le K;
 \qquad c_k\ge0,\quad\sum_kc_k=1.
\]
Since $\beta_K$ is the largest of $2K+1$ coefficients of a probability polynomial, $\beta_K\ge(2K+1)^{-1}$. It suffices to choose $q^K(2K+1)^J\le1/2$. For example with $\lambda=-\log q$ any integer
\[
 K\ge \max\{1,16J^2/\lambda^2,2\log(2)/\lambda\}
\]
works: $\log(2K+1)\le2\sqrt K$ for $K\ge1$ by differentiation, and hence $J\log(2K+1)+\log2\le\lambda K$. This bound is intentionally not optimized.

Averaging the finite Fourier series over $I$ and taking its real part gives
\[
 q^K\ge c_0+\sum_{k\ne0}c_k\,\mathcal K(k\cdot g),\qquad
 \mathcal K(u)=\cos(su)\operatorname{sinc}(hu).
\]
The off-zero coefficients sum to $1-c_0$, hence one contributing kernel value is $\le-D$. For $|u|\le\pi/(2s)$ both factors are nonnegative since $0<h\le s$. For $u\ne0$, $|\mathcal K(u)|\le 1/(h|u|)$. These give (1). If $D>1$, the assumptions are inconsistent. For positive diverging component frequencies a bounded nonzero combination needs mixed signs; the finite box and compactness finish the subsequence claim. ∎

**Multiplicity form.** Let $E=\{k:\mathcal K(k\cdot g)<0,\ \pi/(2s)<|k\cdot g|\le2/(h\Delta)\}$. Then $\sum_{k\in E}c_k\ge\Delta/2$. Indeed the total negative contribution (in absolute value) must be at least $\Delta$; beyond the stated outer radius it is at most $\Delta/2$ by the envelope and total mass one. Distinct integer vectors in this count need not give distinct beat frequencies.

**Effective support / remainder.** The same argument can be run on just $S\subset\{1,\ldots,J\}$ if $\sum_{j\notin S}w_j e^{-d_jt}\le R$ on $I$ and $M_*\cos\delta-(1+\cos\delta)R>1+\epsilon$. If all $S$ phases align, summing the retained cosines below by $\cos\delta$ and the other cosines below by $-1$ contradicts the upper bound. In the Fourier coefficients and $K$ use $|S|$ instead of $J$. More generally the inverse argument needs only a known lower bound for $M$ on $I$ and a uniform upper bound for $C$ there. If the gap disappears, no claim follows.

## 2. Local Haar classification

Let $(g_n)$ be any sequence in $\mathbb R^J$ with $J$ fixed. A subsequence admits a subgroup $L\le\mathbb Z^J$ and a homomorphism $\ell:L\to\mathbb R$ for which
\[
 k\cdot g_n\to \ell(k)\quad(k\in L),\qquad |k\cdot g_n|\to\infty\quad(k\notin L).
\]
There is $v_0\in\mathbb R^J$ with $k\cdot v_0=\ell(k)$ on $L$. Define
\[
 H=\{z\in\mathbb T^J:k\cdot z=0\bmod 2\pi\text{ for all }k\in L\},\qquad
 \mathbb T=\mathbb R/(2\pi\mathbb Z).
\]
There are widths $u_n\downarrow0$ such that for every fixed $t$ the law of $(t+U_n)g_n\bmod2\pi$, $U_n$ uniform on $[-u_n,u_n]$, converges weakly to Haar probability on $tv_0+H$.

**Proof.** Diagonal compactness in the extended real line gives the limits for countably many integer linear forms. Those with finite limits form a saturated subgroup: $m k\in L$, $m\ne0$ implies $k\in L$. Extend $\ell$ from an integer basis by solving a full-row-rank real linear system. The integer rank of integer rows equals their real rank by elimination over the rationals. By Smith normal form a saturated subgroup is carried by an integral invertible change of basis onto $\mathbb Z^r\times0$ (all nonzero elementary divisors are one). Thus $H$ is a connected subtorus whose annihilator is precisely $L$. Enumerate $k\notin L$ and choose $n_m$ so that the absolute frequencies of the first $m$ are at least $m^2$ from $n_m$ onward. Set $u_n=1/m$ on these successive blocks; when the list is empty take $u_n=1/n$. A Fourier moment is
\[
 e^{it k\cdot g_n}\operatorname{sinc}(u_n k\cdot g_n).
\]
For $k\in L$ it tends to $e^{it\ell(k)}$; otherwise it tends to zero. These are exactly the translated Haar moments (translation by a point of $H$ annihilates every nontrivial character integral). Approximation by trigonometric polynomials on the compact torus proves the assertion. The same subsequence and widths work for every fixed $t$. ∎

**Uniform bounds and saturation.** Suppose now $w_{j,n}\to w_j$ and $d_{j,n}\to d_j$ are finite, and $C_n$ has the above cosine-packet form. Put $F(t,z)=\sum_jw_j e^{-d_jt}\cos z_j$. If $|C_n(t)|\le1+o(1)$ uniformly on an open interval $U$, then
\[
 |F(t,z)|\le1\qquad(t\in U,\ z\in tv_0+H).
\]
On each shrinking window the amplitudes differ from their values at $t$ by $o(1)$ uniformly, by the finite coefficient limits. A point where the inequality fails would supply a relatively open portion of the coset of positive Haar measure where it fails by a margin, contrary to weak convergence and the uniform bound. The same statement holds for an upper bound alone, with only $F\le1$.

If $1\in U$ and $|C_n(1)|\to1$, extract $g_n\bmod2\pi\to z_*$ with $z_*\in v_0+H$ (test $k\in L$), and write $\sigma=F(1,z_*)\in\{-1,1\}$, $A_j=w_j e^{-d_j}$. For every $v\perp\mathrm{span}_{\mathbb R}L$ and real $u$, put $r_j=u(v_0)_j+v_j$. Along $t=1+\tau u$, $z=z_*+\tau(uv_0+v)$, the smooth function $\sigma F$ has a two-sided maximum at zero, so
\[
 \sum_j A_j(d_ju\cos z_{*,j}+r_j\sin z_{*,j})=0,
\]
\[
 \sigma\sum_jA_j\big[(d_j^2u^2-r_j^2)\cos z_{*,j}+2d_jur_j\sin z_{*,j}\big]\le0 .
\]
In particular, the fast tangent directions obey an explicit positive-semidefinite quadratic-form constraint. This conclusion requires the *two-sided bound in a neighborhood*, not merely the early-interval assumptions of §1; no derivatives of the original fast packets are interchanged with limits.

Under the uniform gap hypotheses of §1 it is necessary that $\ell\ne0$. Indeed (1), the finite box, and a subsequence produce one $k\in L$ with $\mathcal K(\ell(k))\le-D<0$. This rules out pure diverging frequencies with no bounded forms, and also rules out homogeneous drift $\ell=0$ even if arbitrarily many exact relations are present. As a model for nonzero drift, $g_n=(n,n+1)$ has $L=\mathbb Z(1,-1)$, $\ell(1,-1)=-1$, $H=\{(x,x)\}$ and coset $\{(x,x+t)\}$. The classification does **not** assert that nonzero drift is sufficient for saturation.

## 3. Checks, scaling and the missing arithmetic input

*Exact, elementary example.* Take $J=1$, $w=e,d=1,g=2\pi$, $I=[7/10,4/5]$. Then $C(1)=1$. On $I$, $|C(t)|\le e^{3/10}\sin(\pi/10)<1$ (e.g. $e^{3/10}\le 10/7$ by its series and $\sin(\pi/10)<4/10$). Also $(9/10)e^{1/5}>1$, so choose $\cos\delta=9/10$, $q=19/20$, $K=160$. The companion integer test checks $2(321)19^{160}<20^{160}$ and $\beta_{160}<1/4$. Thus $0<D<1/3$. The first harmonic has zero average on $I$, but $k=2$ gives $\mathcal K(4\pi)=-\operatorname{sinc}(\pi/5)<-1/3$ by $\sin x/x\ge1-x^2/6$ on $[0,\pi/5]$. This illustrates why a short integer combination need not be an individual height. The example does not purport to satisfy A9's bound at every earlier time or its resolvent conditions.

*Arithmetic reading.* If $g_j=\gamma_j\log X$ come from a justified finite positive packet of zero ordinates, (1) translates into
\[
 \frac{\pi}{2s\log X}
   <\left|\sum_j k_j\gamma_j\right|
   \le \frac{1}{hD\log X}.
\]
Uniform constants require uniform effective $J,d_0,I,\eta,\epsilon$ and a fixed positive gap. Translating a high carrier does not generally remove bounded differences; A9 deliberately inserts an offset, so A10 is consistent with A9. On the other hand, bounded zero density alone counts the number of zeros but does not automatically give a quantitative exclusion of these additive combinations at the mean-spacing scale. A single favorable combination proves neither saturation nor an arithmetic counterexample. Growing $J$, an exceptional near-real zero with $d\to0$, a changing $I$, uncontrolled tails, complex phases/amplitudes, and varying conductors require separate work.

For this finite-packet route one sufficient additional arithmetic lemma would exclude, uniformly for all admissible candidate packets with a verified mass gap, the frequencies in the explicit negative kernel window (1), or bound their total negative kernel contribution strictly below $\Delta$. This is a *sufficient* target, not necessary for a proof of prime overlap: true spectra might have such beats while the signed term or another constraint still prevents saturation. Passing from a packet to the actual character sum and on to Goldbach remains unproved here.

**Verification scope.** The companion verify.mjs uses only exact integer pass/fail conditions for the coefficient expansion, normalization, central coefficient bound, numerical-choice inequalities, and elementary example of drift. It is not a proof of the analytic transfer, a Lean check of this manuscript, or a test of actual zeros.
