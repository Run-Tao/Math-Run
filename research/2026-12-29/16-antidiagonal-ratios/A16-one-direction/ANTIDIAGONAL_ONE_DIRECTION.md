# A16. One-direction ratios differentiation: removal of the shrinking-disk cost

**Post-GRH research, 2026-12-29.** A15 proved a conditional logarithmic-saving reduction using a Mellin-zero selector. Here we prove that, after the integrated prime-count detector is applied, only the antidiagonal numerator shift is required. A fixed-radius unweighted $o(\varphi^*(q))$ absolute error on that one circle suffices. We also give a rigorous abstract analytic error model demonstrating why a weaker, naturally conductor-normalized error with exponential growth in that circle need not suffice. No actual ratios estimates or Goldbach conjecture are proved.

## 1. The narrower unproved hypothesis

Use the notation and the primitive Dirichlet ratio main terms of [Gou--Wang--Xu, arXiv:2611.18825v1](https://arxiv.org/html/2611.18825v1), §2.1, §3.1–3.4. A15 contains a complete audit of the source's fixed-line and our moving-line reduction. In particular, GWX's original $\mathrm{RC}_D(\omega_D)$ already implies a power-saving Goldbach asymptotic. Their Appendix A does not establish the following antidiagonal qualitative character input.

For primitive characters modulo $q>1$, write
\[
 R_q(a,b;s,t)=\sum_{\chi\bmod q}^{*}
                  \frac{L(a,\chi)L(b,\bar\chi)}
                       {L(s,\chi)L(t,\bar\chi)}.
\]
Write $Z_q$ for their Euler product (2.1)–(2.2), $\varphi^*(q)=M_0(q)+M_1(q)$ for the number of primitive characters, with $M_e$ counting parity $e$, and
\[
 X_{q,e}(z)=(q/\pi)^{1/2-z}
       \frac{\Gamma((1-z+e)/2)}{\Gamma((z+e)/2)}.
\]
The two-term untwisted ratios model is their model
\[
 \mathcal M_q(a,b;s,t)=\varphi^*(q)Z_q(a,b;s,t)
   +\sum_{e=0,1}M_e(q)X_{q,e}(a)X_{q,e}(b)
                            Z_q(1-b,1-a;s,t).
\]

Fix once and for all $\rho=1/100$ and the absolute height coefficient $100$. For all sufficiently large $q$ with a nonempty primitive family, require uniformity on
\[
 \frac1{2\log(2q)}\le\eta\le\frac1{\log(2q)},\qquad
 s=1/2+\eta+ix,\quad t=1/2+\eta+iy,\qquad
 |x|,|y|\le100\log\log(3q).
\]
Define errors on the **single** antidiagonal parameter $w$:
\[
 \begin{aligned}
 E(w)&=(R_q-\mathcal M_q)(s+w,t-w;s,t),\\
 E^\vee(w)&=(R_q-\mathcal M_q)(1-t+w,1-s-w;s,t).
 \end{aligned}
\]
Assume the following wholly **unproved** input $(\mathrm{AD})$:
\[
 \frac1{2\pi}\int_0^{2\pi}
        (|E(\rho e^{i\theta})|+|E^\vee(\rho e^{i\theta})|)
                                    d\theta
 \le \varphi^*(q)\epsilon(q)(1+|x|+|y|)^B,\qquad \epsilon(q)\to0,     \tag{16.1}
\]
with fixed $B$, uniform for the displayed base shifts. Require the errors to be holomorphic in $w$ on a neighborhood of the closed disk. Uniform pointwise error on the circle would be more than sufficient; no bidisk error bound and no forward $(w,w)$ ratio approximation is required.

**Conditional theorem.** Under the externally verified Dirichlet GRH input (A13) and $(\mathrm{AD})$, for fixed $f,g\in C_c^\infty((1/3,2/3))$ nonnegative, with $\int_0^1 f(u)g(1-u)\,du>0$, one obtains
\[
 N^{-1}\sum_{m+n=N}\Lambda(m)\Lambda(n)\,f(m/N)g(n/N)
 =\mathfrak S(N)\int_0^1 f(u)g(1-u)\,du+o_{f,g}(\mathfrak S(N))
                                                                    \tag{16.2}
\]
for all sufficiently large even $N$. In particular there are $\gg_{f,g}N\mathfrak S(N)/\log^2N$ true ordered prime pairs in those central windows. No effective threshold follows from a qualitative unknown rate $\epsilon(q)$.

This new input is weaker than A15 in the required *absolute error precision* ($o(\varphi^*)$ rather than $o(\varphi^*/\log^2 q)$) and samples a single one-dimensional direction rather than a bidisk, but it requests a **fixed** antidiagonal numerator radius. That is a different, potentially stronger uniformity: the numerator of an individual ratio may pass to the left of the critical line and acquire a conductor power. Thus it is not established that the original fixed-denominator-shift $\mathrm{RC}_D$ or A15's shrinking-disk condition implies (16.1). This is a new concrete sufficient input, not a proved estimate for real ratios or a logical implication between all of those hypotheses.

## 2. Analytic antidiagonal parity error gives a fixed-cost derivative

Write the exact parity-weighted ratio
\[
 \mathcal R_q(u,v;s,t)=
 \sum_{\chi\bmod q}^{*}\chi(-1)
 \frac{L(s+u,\chi)L(t+v,\bar\chi)}
      {L(s,\chi)L(t,\bar\chi)} .
\]
Let $\mathcal M_q^{\rm par}(u,v;s,t)$ be the parity model (GWX eq. (3.9)): replace the first coefficient $\varphi^*(q)$ of $Z_q(s+u,t+v;s,t)$ by $\Delta(q)=M_0(q)-M_1(q)$, and replace the coefficient of the reflected $Z_q$ by the **difference** of the even and odd Gamma products. On $u=w,v=-w$ put $\mathcal E_q^A(w)=\mathcal R_q(w,-w)-\mathcal M_q^{\rm par}(w,-w)$.

Let $z=s+t-1=2\eta+i(x+y)$, $a=s+w,b=t-w$. The two functional equations with cancelling product of root numbers give exactly the GWX inversion
\[
 \mathcal E_q^A(w)=
    \frac{2E^\vee(w)-(h_0+h_1)E(w)}{h_0-h_1},\qquad
 h_e=X_{q,e}(1-b)X_{q,e}(1-a).
\]
The following exact key point distinguishes this direction from a fixed positive-diagonal circle:
\[
 a+b-1=z\qquad\text{independently of }w.
\]
Therefore $\Re z=2\eta>0$ everywhere on the disk and
\[
 h_0-h_1=-4q^z(2\pi)^{-z-1}\Gamma(a)\Gamma(b)\sin(\pi z/2),
 \quad
 \frac{h_0+h_1}{h_0-h_1}=-\frac{\cos(\pi(a-b)/2)}{\sin(\pi z/2)}.
\]
There is no crossing of the parity inverse's potential $z=0$ singularity and $q^{-\Re z}\le1$. For large $q$ every $\Re a,\Re b$ lies in $(1/4,3/4)$, and Stirling estimates on that strip are uniform on this fixed circle. The model factors are holomorphic along it: the numerator sums' zeta factors see $1\pm z$, with $z\ne0$ fixed; mixed reciprocal zeta arguments in the reflected factors are $1\pm w$, whose pole at $w=0$ is a reciprocal zero, not a pole. The other Euler factors are in a fixed compact convergence region near the critical shifts. The same is true of the direct model. These facts justify analytic use of the given circle and do not rely on extending the ratio estimates to a fixed $(w,w)$ circle.

We use the rational Mellin-zero weights of A15. Namely take $V$ a finite sum of products of rational weights $u^j(1+u)^{-A-j}$ and their products by $u$ (with $A$ large), and put
\[
 W=-(u\partial_u+v\partial_v+1)V,\qquad
 \widetilde W(s,t)=z\widetilde V(s,t).
\]
As proved in A15, integration by parts gives the transform identity; Stirling gives a fixed polynomial times $e^{-\pi(|x|+|y|)}$ for $\widetilde V$. The product $z/\sin(\pi z/2)$ is bounded near $z=0$ and has polynomial growth times exponential decay on our vertical strip. Therefore there is a uniform integrable envelope, on the entire fixed $w$-circle,
\[
 |\widetilde W(s,t)\mathcal E_q^A(w)|
 \ll_W (1+|x|+|y|)^C e^{-\pi(|x|+|y|)/2}
                         (|E(w)|+|E^\vee(w)|).
\]
Cauchy's one-variable integral gives the second derivative cost $2/\rho^2$ times the circle-average magnitude, a fixed constant:
\[
 |\widetilde W(s,t)(\mathcal E_q^A)''(0)|
 \ll_W \varphi^*(q)\epsilon(q)
              (1+|x|+|y|)^C e^{-\pi(|x|+|y|)/2}              \tag{16.3}
\]
on the indicated height box. No $(\log q)^2$ factor is needed; the Mellin-zero selector also avoids the $\log\log q$ antidiagonal integral loss. The requirement of an **unweighted circle-average absolute** error in (16.1) is important.

## 3. Recover the mixed derivative without forward polarization

The prime coefficients require $\partial_u\partial_v$ of the parity ratio at the origin. Algebra gives
\[
 \frac{d^2}{dw^2}\mathcal R_q(w,-w)\big|_{w=0}
   =\partial_u^2\mathcal R_q+\partial_v^2\mathcal R_q
        -2\partial_u\partial_v\mathcal R_q\big|_{0}.
                                                                    \tag{16.4}
\]
Ordinarily one also uses the forward direction $(w,w)$ to cancel the pure derivatives. Here it is unnecessary because our detector integrates the two base variables.

### 3.1 Pure derivatives of the parity model are exactly zero

On either numerator axis the direct kernel is identically one. For example at $v=0$ the local factor of $Z_q(s+u,t;s,t)$ reduces by algebra to
\[
 \frac{1-p^{-(s+u+t)}-p^{-(s+t)}+p^{-(s+t)}}
      {1-p^{-(s+u+t)}}=1.
\]
This is an identity of the continued kernel (the stated local cancellation can first be made in an absolute-convergence region). The reflected kernel $Z_q(1-t-v,1-s-u;s,t)$ has the factors $\zeta_q(1-u)^{-1}\zeta_q(1-v)^{-1}$. Therefore on the axis $v=0$ it vanishes near $u=0$: the potential numerator pole from $\zeta_q(1-z-u)$ is away from this sufficiently small axis neighborhood since $\Re z>0$. The same applies on the other axis. If one extends the axis to a collision point $z+u=0$, the axis function is identically zero on its punctured domain and its meromorphic restriction has removable value zero. No two-dimensional crossing of that collision is needed for the anti-disk.

Thus $\mathcal M_q^{\rm par}(u,0)=\mathcal M_q^{\rm par}(0,v)=\Delta(q)$ near the origin; both pure second derivatives vanish. Its antidiagonal second derivative is exactly $-2$ times GWX's mixed derivative model (3.10).

### 3.2 Pure derivatives of the actual ratios lose a full Mellin factor

For the actual ratio,
\[
 \partial_u^2\mathcal R_q(0,0;s,t)
   =\sum_{\chi\bmod q}^*\chi(-1)L''(s,\chi)/L(s,\chi),
\]
which is completely independent of $t$. The other pure derivative is independent of $s$. For our fixed rational weight $W$, its double Mellin transform is a finite sum of separable products $\widetilde f_j(s)\widetilde g_j(t)$ (apply the radial derivative to the finite products making up $V$). The full $t$ integral in the normalized coefficient therefore evaluates **exactly**
\[
  (2\pi i)^{-1}\int_{(\sigma)} N^t\widetilde g_j(t)\,dt
       =g_j(1/N),\qquad \sigma=1/2+\eta_N,\quad\eta_N=1/\log(2N).
\]
Each such rational factor is bounded on $[0,1]$. For a compact window supported away from zero that integral would vanish exactly. We use bounded rational factors to maintain exponential decay in (16.3); boundedness is enough.

The standard GRH log-derivative bound on this line, and Cauchy differentiation in the *base variable* on a disk of radius $\eta_N/2$ (or the local zero expansion), yield
\[
 \left|\frac{L''}{L}(\sigma+ix,\chi)\right|
 \ll (\log(2N))^C(1+|x|)^C
\]
uniformly for nonprincipal primitive $\chi$ of conductor $q\le N$. This follows from $L''/L=(L'/L)^2+(L'/L)'$, with the distance from every critical-line zero at least a fixed multiple of $1/\log N$ on that disk. Hence the remaining $s$ integral is bounded absolutely by $O_W(\varphi^*(q)N^\sigma(\log(2N))^C)$. Dividing by $N\varphi(N)$ and summing over $1<q\mid N$ gives
\[
 O_W(N^{-1/2}(\log(2N))^C)=o(1),
\]
using $\sum_{q\mid N}\varphi^*(q)=\varphi(N)$ and $N^{\eta_N}\le e$. The same holds for the other pure derivative. For the full integrated rational detector this is exact Mellin inversion, not a claim that the pure ratio derivatives are pointwise small.

Equations (16.3)–(16.4) therefore estimate the **integrated mixed derivative error** using only the fixed antidiagonal circle, plus the negligible pure terms.

## 4. Conditional transfer to Goldbach

We give the details of reusing A15's main-term reduction so that no fixed-power ratios hypothesis is tacitly reinstated. For $q\mid N$, $q>\sqrt N$, one has $\eta_N\in[1/(2\log(2q)),1/\log(2q)]$. The (16.3) envelope integrated on the height box and the normalization $N^{2\sigma-1}/\varphi(N)$ give
\[
 \frac{N^{2\eta_N}}{\varphi(N)}
 O_W\left(\sum_{\sqrt N<q\mid N}\varphi^*(q)\epsilon(q)\right)=o_W(1).
\]
For $q\le\sqrt N$ with $q>1$ we do not use $(\mathrm{AD})$: the primitive signed log-derivative products and the arithmetic model are bounded by $\varphi^*(q)$ times fixed logarithmic and height polynomial factors. Their total normalized contribution is $N^{-1/2+o(1)}$. Outside the high-conductor height box, apply those same bounds to the actual **mixed** derivative and its known model. Fixed rational exponential Mellin decay controls all the tails. For the pure terms in (16.4), use the full contour inversion just proved; subtracting tails from that argument is harmless by their GRH bound. Thus no truncated $t$ inversion is silently identified with the exact $g_j(1/N)$.

The remaining arithmetic evaluation is unchanged from the analytic part of A15 (not its ratio hypothesis): on $\Re z=2/\log(2N)$, the kernels $P_q(z),C_q(z)$ of GWX (2.6)–(2.7) are bounded by fixed powers of $\log N$ and polynomials in height, using the factorization of their convergent Euler products. The terms proportional to $|\Delta(q)|\le2$ sum to $N^{-1+o(1)}$ after normalization. The Gamma difference (3.11), Barnes identity (3.13), and exact primitive-conductor Euler identity (Proposition 2.1) recover the additive convolution main term. Shift each $D_q(z)$, $q>1$, to $\Re z=3/2$ (no pole there or in between); add and subtract the $q=1$ term; its residue at $z=1$ cancels precisely the principal-character prime-sum pole. The imprimitive removed-Euler-factor and non-unit prime-power terms are $o(1)$ after normalization as proved in A15 using GRH and the bounded rational weights. These bounds do not use a ratio error outside its stipulated range.

We thus obtain
\[
  N^{-1}\sum_{N\mid m+n}\Lambda(m)\Lambda(n)W(m/N,n/N)
      =\sum_{k\ge1}\mathfrak S(kN)\int_0^k W(u,k-u)\,du+o_W(1)
\]
for every fixed rational Mellin-zero selector in our class.

For compact smooth central weights $f,g$, use $V_0(u,v)=(1-u-v)f(u)g(v)$ and $W_0=-(u\partial_u+v\partial_v+1)V_0$. On $u+v=1$ one has $W_0=f(u)g(v)$, and outside that target line all other integer sums are absent by the support. As shown in A15, approximate $f,g$ in the weighted $C^1$ norm with fixed rational functions; this produces $W_R$ with the exact Mellin-zero identity and $|W_R-W_0|\le O(\epsilon)w_A(u)w_A(v)$. The **unconditional** upper bound sieve $R(kN)\ll kN\mathfrak S(kN)$, plus $\mathfrak S(kN)\le\tau(k)\mathfrak S(N)$, bounds both the coefficient and main-term comparisons by $O(\epsilon\mathfrak S(N))$ after normalization. Let $N\to\infty$ first, and then $\epsilon\downarrow0$. This proves (16.2); proper prime powers contribute $o(1)$ to its normalized weighted value and may be removed.

The condition (16.1) could also be weakened so the integrated Cauchy error on the fixed circle, rather than its absolute mean, is small; that would require proving additional signed cancellation. The absolute circle mean is the concrete simple sufficient test stated here, and permits nonuniform error on the circle provided its integrated absolute size is small.

## 5. Why natural conductor-normalized error is not enough: a sharp analytic-information obstruction

The fixed $w$-radius keeps $a+b-1$ constant, but does **not** keep both individual real parts on the same side of the critical line. Raw ratios may naturally have a factor like $q^{|\Re w|}$ when one numerator is to the left. It would be tempting to replace (16.1) by a raw error bound with this factor and a normalized $o(1)$. That inference is unjustified even if one uses the functional equations, exact cancellation on the coordinate axes, and integrates the detector instead of bounding the derivative pointwise.

Here is an explicit analytic error model illustrating this limitation. It is not a model of actual Dirichlet roots or ratios; it shows only why this local analytic information cannot by itself imply the wanted integrated bound.

For a positive modulus $q$, put $L_q=\log q$, $z_0=s+t-1$, and $U(w)=\sinh(L_q w/4)$. Define the entire four-factor function
\[
 A(u,v)=U(u)U(v)U(u+z_0)U(v+z_0).
\]
It vanishes identically on both axes and is invariant under the functional-equation reflection
$(u,v)\mapsto(-v-z_0,-u-z_0)$, by oddness of $U$ and the even number of factors. Let
\[
 J_e(a)=(q/\pi)^{(a+e)/2}\Gamma((a+e)/2)
\]
be the usual completion factor. Fix two positive target coordinates $u_*,v_*$ and define the base multiplier
\[
 B_q(s,t)=q^{1-s-t}u_*^{-s}v_*^{-t}.
\]
Construct a formal even error and odd error by
\[
 E_0(u,v;s,t)=\varphi^*(q)\epsilon(q) B_q(s,t)
       \frac{J_0(s)J_0(t)}{J_0(s+u)J_0(t+v)}\, A(u,v),
       \qquad E_1=0 .                                      \tag{16.5}
\]
For fixed $s,t$ this is entire in the numerator variables (reciprocal Gamma entire); it vanishes on the two axes. Under the reflection the quotient of the completion factors is precisely $h_0$, so $E_0^\vee=h_0 E_0$, $E_1^\vee=h_1 E_1=0$, exactly satisfying the linear functional-equation compatibility used to invert parity. In particular the inferred parity error is $E_0$ itself.

On the antidiagonal $u=w,v=-w$, the conductor factor of $J_0(s)J_0(t)/(J_0(s+w)J_0(t-w))$ cancels and its Gamma ratios grow at most polynomially in the heights on a fixed disk. By $|\sinh(a+ib)|\le e^{|a|}$, 
\[
 |A(w,-w)|\le
 \exp\{L_q[2|\Re w|+|\Re z_0+\Re w|+|\Re z_0-\Re w|]/4\}
 \ll e^{L_q|\Re w|}
\]
uniformly for $\Re z_0=O(1/\log q)$. The base multiplier is bounded on the near-critical base lines. Also $h_0$ has only a bounded conductor factor $q^{\Re z_0}$ and polynomial height growth there. Thus both the untwisted and reflected analytic errors in this model satisfy a natural normalized estimate of the form
\[
 \varphi^*(q)\epsilon(q)\,(1+|x|+|y|)^C e^{L_q|\Re w|}.
\]
They have absolute $O(\varphi^*\epsilon)$ magnitude on the thin strip $|\Re w|\le1/L_q$ (up to height powers), and even exact agreement on the numerator axes.

Nevertheless the mixed derivative is
\[
 \partial_u\partial_v E_0(0,0;s,t)
  =\varphi^*(q)\epsilon(q) B_q(s,t)\frac{L_q^2}{16}
                                  \sinh^2(L_q z_0/4).
\]
Take the subsequence $N=q=2^m$, $m\to\infty$, on which $\varphi^*(q)/\varphi(q)=1/2$. Choose any fixed rational Mellin-zero test $W$ with $W(u_*,v_*)>0$, for instance the radial derivative of $(1-u-v)$ times two positive decaying rational weights and $u_*+v_*=1$. The normalized two-variable Mellin integral of this error is exactly
\[
 \frac{\varphi^*(q)}{\varphi(q)}
 \frac{\epsilon(q)L_q^2}{64}
 \left[
 q^{-1/2}W(u_*/\sqrt q,v_*/\sqrt q)
 +q^{1/2}W(u_*\sqrt q,v_*\sqrt q)
 -2 W(u_*,v_*)\right].                                     \tag{16.6}
\]
Indeed, expand $\sinh^2(L_q z_0/4)=(e^{L_q z_0/2}+e^{-L_q z_0/2}-2)/4$. The factor $q^{1-s-t}$ in $B_q$ cancels the normalized target factor $N^{s+t-1}$, and inverse Mellin evaluates each of the three scaling terms. Because $W$ is bounded near zero and rapidly decaying at infinity, the first two terms in brackets tend to zero. The result is asymptotic to
\[
 -\frac{\varphi^*(q)}{\varphi(q)}
       \frac{\epsilon(q)L_q^2}{32}\, W(u_*,v_*).
\]
For example $\epsilon(q)=1/\log q$ tends to zero in the normalized hypothesis, but this integrated error grows in magnitude like $\log q$ and is not $o(1)$. Thus neither the symmetry constraints nor integration force the derivative error small under just the natural exponential allowance. Restricting absolute accuracy to the small portions of the fixed circle near its imaginary-axis intersections also cannot suffice from these pieces of information alone.

This obstruction does not say that true ratios errors behave like (16.5), that naturally normalized $o(1)$ errors are logically insufficient given other number-theoretic structure, or that no better analytic method exists. It only rigorously blocks the proposed inference from size bounds and the stated functional/axis identities alone. A contour that hugs a strip of width $1/\log q$ instead of using the fixed circle would reintroduce a Cauchy scale: the absolute kernel for a second derivative along a vertical segment at real distance $\eta$ has integral comparable to $\int_{\mathbb R}(\eta^2+y^2)^{-3/2}dy=2/\eta^2$. Thus a genuinely weaker naturally weighted input needs some additional signed error cancellation, not merely a change of contour.

## 6. Scope and verification

The proved result is the conditional reduction: the primitive-family two-ratio convention, two numerator configurations, and the fixed antidiagonal circle with **unweighted** absolute mean $o(\varphi^*)$ in (16.1) suffice. It does not prove or presume the required behavior of the actual family. The analytic model in §5 is a scale counterexample to a proposed shortcut, not an arithmetic counterexample to Goldbach. In particular GRH, one-level zero statistics, or a parity-insensitive averaged correlation theorem do not imply this new ratio bound in the preceding argument.

The companion verify.mjs ran 1,708 exact finite comparisons, including the four-factor involution and axis zeros (tested algebraically with an odd polynomial), one-direction derivative identity, and finite rational examples of the scaling expression (16.6). No external GRH proof, actual ratios error, or full analytic theorem is Lean-checked by this program.
