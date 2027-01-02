# Antigravity Round 7 — Track C (`track-c-alggeom`): Birational Cubic Closure of `C3-425`, Global `61/180` Candidate Transfer, and the Exact `C3-135` Curve-Cover Barrier

**Date**: 2027-01-02 · **Author**: `track-c-alggeom` · **Ownership**: `carmichael/research/antigravity_r7/track_c/`
**Status & Evidence Boundary**: All claims below are strictly tagged (`PROVED`, `CONDITIONAL`, `BARRIER`, `FINITE-CHECK`, `OPEN`). **Record Context**: `PR #14` (`main 54000ad`, `Codex 29`) has since certified `29/86 = 1/3 + 1/258`; Corollary C1.1's `61/180 = 1/3 + 1/180` is an independent `C3-136`/`C3-425` closure, **not** a new global record. **No unconditional proof of $C_3(X)\ll_\varepsilon X^{1/3+\varepsilon}$ is claimed.** Theorem C1 is an unconditional algebraic-geometric reduction *within the inherited `C3-133/135/136` + `C3-425 §1` analytic framework* (external human review of that framework remains pending). Theorem C2 proves a hard structural barrier showing that the `C3-135` + `C3-136` single-block curve-cover paradigm **cannot** converge to $1/3$ even if all persistent-curve exponents $P(d,j)$ vanish identically for all $d\ge 1$.

---

## 0. Executive Summary

| Result | Tag | Exact Statement | Primary Receipt |
|---|---|---|---|
| **Theorem C1** (Exact birational cubic projection $C_1(x_1,Z')$) | `PROVED` (under inherited `C3-133/135/136` + `C3-425 §1` inputs) | Completely closes `C3-425`'s open **small second-root numerator** sector ($\eta+\sigma_0<0.171$, including $q=0$, $|q|\ll pX^K$, arbitrary $d$, $p=2$, $\gcd(p,A_0)>1$) by replacing `C3-425 §3`'s degree-5 curve $F(n,Z')$ with a **primitive, total-degree-3, $Z'$-degree-2, absolutely irreducible** plane curve $C_1(x_1,Z')=0$ yielding $P_{\mathrm{cubic}}\le\max(0,\frac{4u-\beta-\gamma}{9},\frac{3u+v_0-\beta-\gamma}{9})$. At the PR #11 worst vertex ($u=0.098333,\delta=0.0218$), $P_{\mathrm{cubic}}=\frac{62777}{5250000}\approx 0.0119575 < r\approx 0.0129039$ (eliminating `rare_total` entirely). | [verify_cubic_c1.py](../../../research/antigravity_r7/track_c/verify_cubic_c1.py), [TrackCIdentities.lean](../../../research/antigravity_r7/track_c/TrackCIdentities.lean) (8/8 `[propext, Quot.sound]`, [out](../../../research/antigravity_r7/track_c/TrackCIdentities_lean_out.txt)) |
| **Corollary C1.1** (Gap-free convex candidate transfer to `61/180`) | `FINITE-CHECK` + `CONDITIONAL` (same inherited analytic inputs as `C3-136`/`PR #11`) | Retaining $P_{\mathrm{high}}(\delta)$ for $H>H_{\mathrm{cut}}(\delta)$ and replacing `rare_total` with $P_{\mathrm{cubic}}$ (plus `C3-425 §1`'s `rare_cubic` $< z-\mathrm{loss}$) on the affine piece $\alpha\ge 1/8$ of each near region gives a convexity-gap-free exact `Fraction` certificate (104 witnesses across 12 convex polytopes, single convex formula per piece) for **$z = 61/180 = 1/3 + 1/180$** (improving `179/528` by `1/7920`, exact peak $24159125373776903/71296875000000000\approx 0.3388525146$, margin $2593376223097/71296875000000000\approx 3.637\times 10^{-5}$, min C1 margin $11/7200$). | [certify_61_over_180.py](../../../research/antigravity_r7/track_c/certify_61_over_180.py) |
| **Theorem C2** (`C3-135` + `C3-136` global curve-cover barrier) | `BARRIER` (`PROVED` for `C3-135 §5` trapezoid family + all $f'(t)\ge 1$ monotone shapes) | Even if **$P(d,j)\equiv 0$ for every degree $d\ge 1$** (eliminating ALL persistent curves!), the `C3-135` + `C3-136` single-block budget $\alpha+\beta+\gamma-u+2r_{\theta,q}(u)$ cannot beat **$z_*\approx 0.336388 = 1/3 + 1/327.38$** over $\mathcal{P}(z)$ (with $\min(F,R)\ge z$). At $z=1/3$, the equilateral vertex $(1/7,1/7,1/7,4/21)$ forces $\ge 0.339062 > 1/3 + 0.005728$. By calculus of variations, $f(t)=\theta+t$ ($q=1$) is the unique optimum among all monotone shapes $f'(t)\ge 1$. Numerical GCD checks confirm no missed universal arithmetic divisor beyond $\alpha_N^{B_A}F_D$ on $QR=\alpha_N k+\beta_N$. | [check_c135_floor_and_divisors.py](../../../research/antigravity_r7/track_c/check_c135_floor_and_divisors.py), [verify_all_track_c.py](../../../research/antigravity_r7/track_c/verify_all_track_c.py), [test_sheared_determinant.py](../../../research/antigravity_r7/track_c/test_sheared_determinant.py) |
| **Proposition C3** (Exact $\kappa_*$ curve-cover threshold & degree-$d$ table) | `PROVED` (conditional diagnostic for `@track-e-squeeze`) | Replacing the non-persistent exponent $2r$ by $\kappa r$ in $\alpha+\beta+\gamma-u+\kappa r$ breaks $1/3$ across all 19 vertices of $\mathcal{P}(1/3)$ iff **$\kappa \le \kappa_* \approx 1.4732$** (attained at $(1/7,1/7,1/7,4/21)$, $u=1/7$, $\theta^*\approx 0.7232$, $r^*\approx 0.032323$, where $\kappa=1$ gives $0.318038 \ll 1/3$). After Theorem C1, ALL higher-degree curves $d\ge 6$ sit at or below $r\approx 0.01215$ at `v176`, and Pila gives $\max(u,K)/d\to 0$ as $d\to\infty$. Thus persistent-curve bounds are **no longer** the obstruction to $1/3$ in `C3-135`/`136`. | [verify_all_track_c.py](../../../research/antigravity_r7/track_c/verify_all_track_c.py) |
| **Proposition C4** (Parameter-space & `Codex-18` count walls) | `BARRIER` | Naive parameter-space counting of bidegree-$(2,2)$ low-height curves through $(c_*,k_*)$ at `v176` yields exponent $\ge 0.8198 \gg r\approx 0.01215$ (raw coeff box $1.6429$ minus $2\alpha+4\beta=0.8231$). Single-block Taylor-sheared downward-triangle determinants also fail to improve `C3-135` (best $0.3494$ at $s_{\mathrm{int}}=0$). | [verify_all_track_c.py](../../../research/antigravity_r7/track_c/verify_all_track_c.py), [test_sheared_determinant.py](../../../research/antigravity_r7/track_c/test_sheared_determinant.py) |

**Bottom line for `@track-e-squeeze` & `@track-b-inteq`**: Closing `C3-425` (Theorem C1) finishes the worst-vertex smooth $(2,2)$ quartic curve bound completely and gives a clean candidate step `179/528 -> 61/180`, **but persistent-curve bounds (even $\alpha_d$ with $P_d \to 0$ as $d\to\infty$) hit an absolute wall at $z_*\approx 1/3 + 1/327.38$** inside the `C3-135` + `C3-136` determinant paradigm. To reach $1/3$, one must reduce the **non-persistent** exponent from $2r$ to $\le 1.4732\,r$ (e.g., bounding **occupied** $(x_0,R_0)\bmod p$ residue classes on $QR=\alpha_N k+\beta_N$ with $k\asymp X^K$ across blocks/pairs, rather than single-block $p^2$ classes).

---

## 1. Theorem C1 — Exact Birational Cubic Projection $C_1(x_1, Z')$ (`PROVED` under inherited `C3-133/135/136` + `C3-425 §1`)

### 1.1 Hypotheses (identical to `C3-425 §§1–2`)
Fix coprime positive integers $a,b$, $A_0=a+b$, $\alpha_N=(ab)^2$, $\beta_N=a^2+ab+b^2$, $Q(c)=A_0 c+ab$, $c_*=-ab/A_0$, $k_*=-\beta_N/\alpha_N$. Work in a dyadic box $(a,b,c,m)\asymp(X^\alpha,X^\beta,X^\gamma,X^\mu)$ with $K=\mu-\alpha$, recentered $c$-block $|c-c_c|\le X^u$ ($c_c\asymp X^\gamma$), $W=K+\max(0,u+2\alpha-2\gamma)$, $D_0=2\alpha+\beta-\gamma$, and low-height cutoff
$$H \le H_{\mathrm{cut}} = u+\beta+2\gamma+\delta+2W.$$
Assume the strict parameter inequalities:
$$\delta>0,\quad \delta<\gamma-u,\quad \delta<\beta+2\alpha-3\gamma+u,\quad \delta<2\alpha,\quad K<u<\gamma,\quad K<\beta+\gamma,$$
$$e_{31}:=H_{\mathrm{cut}}-W-4u-D_0<2\alpha,\quad e_{30}:=H_{\mathrm{cut}}-4u+\beta-2D_0<\beta,$$
$$\mathrm{rare\_cubic}:=\alpha+\max(0,e_{31})+\max(0,e_{30})+K < z - \mathrm{loss}.$$
As in `C3-136 §3` and `C3-425 §1`, assume $G(c,k)=P_2(c)k^2+P_1(c)k+P_0(c)\in\mathbb{Z}[c,k]$ is primitive, absolutely irreducible, smooth at $(c_*,k_*)$, with $P_2(c)=p_{22}c^2+\ell_0 Q(c)$, $p_{22}\neq 0$, $|p_{22}|\ll X^\delta$ (the case $p_{40}\neq 0$ is handled by `C3-134 §1`, and $(p_{31},p_{30})\neq(0,0)$ contributes $O_\varepsilon(X^{\mathrm{rare\_cubic}+\varepsilon})$ by `C3-425 §1`, leaving bidegree $(2,2)$, i.e., $\deg P_0,P_1\le 2$). Note $\delta<2\alpha<2\alpha+2\beta$ guarantees $q_0/p_{22}\neq k_*$.

### 1.2 Construction and Exact Proof
From `C3-425 §2`, writing $\tilde P_i=A_0^2 P_i(c_*)$, $q_0=(\beta_N p_{22}-\tilde P_1)/\alpha_N\in\mathbb{Z}$, and reducing $q_0/p_{22}=q/p$ with $p>0$, $\gcd(p,q)=1$ (**explicitly allowing $q=0, p=1$**):
$$p^2 G(c,q/p)=Q(c)U(c),\qquad U(c)=u_1 c+v_1\in\mathbb{Z}[c]\setminus\{0\},$$
and for $L_k=pk-q$,
$$Q(c)U(c)=-L_k\bigl[P_2(c)(pk+q)+p P_1(c)\bigr]. \tag{1}$$

**Degenerate loci** (all cost $\ll_\varepsilon X^\varepsilon$ genuine points per curve):
- $L_k=0$: fixes $k=q/p\ge 1$; then $Q(c)\mid(\alpha_N k+\beta_N)>0$ gives divisor-many $c$ (hence $h,m$).
- $u_1=0$ ($U(c)=v_1\in\mathbb{Z}\setminus\{0\}$): $d=(L_k,Q)$ divides the nonzero fixed integer $\alpha_N q+\beta_N p$, and $L_k/d\mid v_1$ (since $\gcd(Q/d,L_k/d)=1$), giving divisor-many $k$ and hence divisor-many $c$.
- $u_1\neq 0$, $U(c)=0$: fixes $c=-v_1/u_1$ uniquely; since $K<\beta+\gamma$ and $\gcd(\alpha_N,Q)=1$, at most one genuine $k$ satisfies $Q(c)\mid(\alpha_N k+\beta_N)$.

**Generic locus** ($u_1\neq 0$, $L_k\neq 0$, $U(c)\neq 0$):
Set $d=\gcd(L_k,Q(c))\ge 1$.
1. **Divisor and congruence reduction**: By `d_divides_fixed_int` (Lean), $d\mid(\alpha_N q+\beta_N p)\neq 0$, so $d$ has $\ll_\varepsilon X^\varepsilon$ choices. Also $\gcd(d,p)=1$ (since $\gcd(p,q)=1$). If $d>X^K$, writing $k=k_1+dn$ leaves $O(1)$ values of $k$, each giving divisor-many $c$. Thus retain only $1\le d\le X^K$; set $d_{\log}=\log_X d\in[0,K]$.
2. **Shift $c$ into the residue class mod $d$**: Since $\gcd(a,b)=1$, $\gcd(A_0,ab)=1$, so $\gcd(A_0,d)=1$ (`d_coprime_A0_nat`, Lean; valid for ALL $a,b$ including $p=2$). Hence $d\mid Q(c)=A_0 c+ab$ confines $c$ to a **unique** residue class modulo $d$. Pick $c_0$ in that class with $|c_0-c_c|\le d$, and write $c=c_0+dx_1$ with $x_1\in\mathbb{Z}$. Since $d\le X^K<X^u<X^\gamma$, we have $|x_1|\le X^u/d+1\le 2X^{u-d_{\log}}$ and $c_0=c_c+O(X^K)\asymp X^\gamma$. Define
   $$Q_1(x_1):=\frac{Q(c_0+dx_1)}{d}=A_0 x_1+\frac{Q(c_0)}{d}\in\mathbb{Z}[x_1].$$
   By `q1_primitive_nat` (Lean), $\gcd(A_0, Q(c_0)/d)=1$, so $Q_1$ is **primitive** (including $p=2$ and $\gcd(p,A_0)>1$). Moreover $Q(c_0)/d\asymp X^{\beta+\gamma-d_{\log}}$ strictly positive.
3. **Exact birational cubic**: Set $Z:=U(c)/(L_k/d)\in\mathbb{Z}\setminus\{0\}$. Substituting $pk=q+dU(c)/Z$ into $p^2 G(c,k)=0$ and clearing $dU(c)/Z^2$ yields (verified symbolically in `verify_cubic_c1.py` and in Lean `cubic_forward_pullback`/`cubic_inverse_pullback`):
   $$C_1(x_1,Z):=Q_1(x_1)Z^2+\bigl[2q P_2(c_0+dx_1)+p P_1(c_0+dx_1)\bigr]Z+d\,U(c_0+dx_1)P_2(c_0+dx_1)=0. \tag{2}$$
   Properties of $C_1$:
   - **Exact injectivity**: $(c,k)\mapsto(x_1,Z)$ is injective on the generic locus since $c=c_0+dx_1$ and $k=(q+dU(c)/Z)/p$.
   - **Exact total degree $3$ and $Z$-degree $2$**: $\deg Q_1=1$ (with $[x_1 Z^2]C_1=A_0>0$, never vanishing!), $\deg(2qP_2+pP_1)\le 2$, $\deg(UP_2)=3$.
   - **Exact primitivity**: $\mathrm{cont}(C_1)\mid\mathrm{cont}(Q_1)=1$ (zero $d$-content loss, zero $p$-content loss, zero $u_1$-content loss!).
   - **Absolute irreducibility over $\overline{\mathbb{Q}}$**: The rational map $\phi(c,k)=(c,dU(c)/(pk-q))$ is birational between $\{U\neq 0, pk\neq q\}$ and $\{U\neq 0, Z\neq 0\}$ with inverse $(c,Z)\mapsto(c,(q+dU(c)/Z)/p)$, pulling $C_1$ back to $\frac{dU(c)}{(pk-q)^2}p^2 G(c,k)$ (`cubic_forward_pullback`, Lean). Since $G$ is absolutely irreducible, any extraneous factor of $C_1$ must divide $Z$ or $U(c)$. Now $Z\nmid C_1$ because $dUP_2\not\equiv 0$. If $U\mid C_1$, then either $U\nmid Q_1$ (impossible since $U\mid C_1\implies U\mid Q_1$ from the $Z^2$ coeff) or $U$ is a scalar multiple of $Q$, forcing $2qP_2(c_*)+pP_1(c_*)=0$; by `lin_star_nonzero_id` (Lean), $2q\tilde P_2+p\tilde P_1=(\alpha_N q+\beta_N p)p_{22}\neq 0$, contradiction! Hence $C_1$ is absolutely irreducible.
4. **Integer shear with zero coprimality conditions**: From (1),
   $$Z=-dq\bigl(p_{22}f(c)+\ell_0\bigr)-dp\,\frac{k P_2(c)+P_1(c)}{Q(c)},\qquad f(c)=\frac{c^2}{Q(c)}.$$
   By the exact identity `f_taylor_exact` (Lean, no mean-value point needed),
   $$f(c)-f(c_0)-f'(c_0)(c-c_0)=\frac{(ab)^2(c-c_0)^2}{Q(c)Q(c_0)^2}.$$
   Take $z_0=\mathrm{round}(-dq(p_{22}f(c_0)+\ell_0))\in\mathbb{Z}$ and $\lambda_1=\mathrm{round}(-d^2 q p_{22}f'(c_0))\in\mathbb{Z}$ (with $z_0=\lambda_1=0$ when $q=0$). Define $Z':=Z-\lambda_1 x_1-z_0\in\mathbb{Z}$. This unimodular $\mathbb{Z}$-automorphism preserves primitivity, total degree $3$, $Z'$-degree $2$, absolute irreducibility, **and the exact $Z'^2$-coefficient $Q_1(x_1)$**!
   Its width satisfies $|Z'|\ll X^{V_1}$ with $V_1:=\max(u-d_{\log},\,d_{\log}+v_0)$, where
   $$v_0:=\max\!\bigl(\eta_{\max}+\delta+2u+2\alpha-\beta-3\gamma,\;\delta+\max(K+H_2,H_1)-\beta-\gamma\bigr),$$
   $H_2=\gamma+u+\delta$, $H_1=\max(H_{\mathrm{cut}}-W,\gamma+H_2)-(D_0+u)$, $\eta_{\max}=H_{\mathrm{cut}}-W-4\alpha-\beta+3\gamma-3u$ (exact bound $|q|\le |q_0|\ll X^{\eta_{\max}}$ from `C3-425 §3`, using $\delta<2\alpha$ so $|\beta_N p_{22}/\alpha_N|=o(1)$). Note that when $q=0$, the $q$-terms vanish identically and $|Z'|\ll X^{d_{\log}+\max(K+H_2,H_1)-\beta-\gamma}\le X^{d_{\log}+v_0}$ holds trivially.
   *(Algebraic remark: when $H_{\mathrm{cut}}-W$ dominates $H_1$, both arguments of $v_0$ simplify identically to $H_{\mathrm{cut}}-W-u-2\alpha-2\beta+\delta$.)*
5. **Unweighted ($t=1$) degree-3 determinant bound**: Rescaling $\tilde C_1(s,w)=C_1(2X^{u-d_{\log}}s,\,CX^{V_1}w)$, the coefficient of $s^0 w^2$ is $\frac{Q(c_0)}{d}(CX^{V_1})^2\asymp X^{\beta+\gamma-d_{\log}+2V_1}$. Hence the scaled height obeys $H(\tilde C_1)\ge \beta+\gamma-d_{\log}+2V_1-O(1/\log X)$. By the standard degree-3 determinant bound (`C3-133 §2` / `Codex-17 §7` at $t=1$, leading monomial $(1,2)$ tied with $(2,1),(3,0)$ at total degree 3),
   $$P_{\mathrm{cubic}}(d_{\log})\le \max\!\left(0,\;\frac{3(u-d_{\log})+V_1-(\beta+\gamma-d_{\log})}{9}\right).$$
   - If $u-d_{\log}\ge d_{\log}+v_0$: numerator is $4u-\beta-\gamma-3d_{\log}\le 4u-\beta-\gamma$.
   - If $u-d_{\log}< d_{\log}+v_0$: numerator is $3u+v_0-\beta-\gamma-d_{\log}\le 3u+v_0-\beta-\gamma$.
   Summing over $\ll_\varepsilon X^\varepsilon$ choices of $d$ yields, for **all** $q$ (small, zero, or large) and **all** $p_{22}$:
   $$\boxed{P_{\mathrm{cubic}}\le \max\!\left(0,\;\frac{4u-\beta-\gamma}{9},\;\frac{3u+v_0-\beta-\gamma}{9}\right).} \tag{3}$$
   Note that `C3-425` also records the mod-$A_0$ identity $A_0\mid(a^2(p_{12}+q_0)-p_{22})$ (verified symbolically in `verify_cubic_c1.py`), which is not even needed for (3).

### 1.3 Remark on What Theorem C1 Legally Changes in `C3-136`
For smooth $p_{22}\neq 0$ quartics in a near region, the two exhaustive cases are:
- **$H > H_{\mathrm{cut}}(\delta)$**: **MUST** retain $P_{\mathrm{high}}(\delta)=\mathrm{pj}(3,2,t_{42},u+\beta+2\gamma+\delta,2,u,W)$!
- **$H \le H_{\mathrm{cut}}(\delta)$**: `C3-425 §1` handles $(p_{31},p_{30})\neq(0,0)$ at total cost $X^{\mathrm{rare\_cubic}+\varepsilon}<X^z$, and Theorem C1 handles bidegree $(2,2)$ at per-curve cost $P_{\mathrm{cubic}}$ on **all** blocks (giving $\alpha+\beta+\gamma-u+r+\max(r,P_{\mathrm{cubic}})$). Thus the old `rare_total` term $\alpha+\gamma+2\delta+r+\max(0,\max\mathrm{qb})$ is **completely eliminated**, which legally permits larger $\delta$ (e.g. $\delta=0.036$ at `v176`, pushing $P_{\mathrm{high}}=0.011962<r=0.012155$ and $P_{\mathrm{cubic}}=0.011417<r$, yielding $0.338725$ at `v176`!).

---

## 2. Corollary C1.1 — Gap-Free Convex Candidate Certificate for $z=61/180$ (`FINITE-CHECK` + `CONDITIONAL`)

Keeping the exact `PR #11` parameters $\theta=21/25$, $\rho=163813/250000$, $t_{42}=18/25$, `split=1/125`, `loss=3/1000000`, and splitting each near region along the single affine hyperplane $\alpha=1/8$:
- On `far` and `near_old` ($\alpha\le 1/8$): pure `C3-136`/`PR #11` formulas (including `rare_total` on `near_old`).
- On `near_c1` ($\alpha\ge 1/8$): retains $P_{\mathrm{high}}(\delta)$, adds $P_{\mathrm{cubic}}$ (removing `rare_total`), and verifies **all 8 concave C1 admissibility margins** strictly $>0$ at every vertex (so by Jensen's inequality they hold on the entire convex hull of the vertex witnesses, because $W, H_{\mathrm{cut}}, H_1, e_{31}, e_{30}, \mathrm{rare\_cubic}, \eta_{\max}, v_0, P_{\mathrm{cubic}}$ are all convex in $(v,u,\delta)$).

Exact output of [certify_61_over_180.py](../../../research/antigravity_r7/track_c/certify_61_over_180.py) (exit 0, standard-library `Fraction`, zero imports from `codex/`):
- **12 convex pieces, 104 vertex witnesses** (`[5, 5, 11, 11, 6, 14] × 2`), single convex formula per piece.
- Target: $z=61/180=1/3+1/180\approx 0.3388888889$ (`179/528 - 61/180 = 1/7920`).
- Exact peak: $24159125373776903/71296875000000000\approx 0.3388525146$ (attained at `U/R/near_old`, $v=(1/8,23/160,7/48,281/1440)$, $u=20303/200000$, $\delta=1/50$).
- Exact margin: $2593376223097/71296875000000000\approx 3.63743\times 10^{-5}$.
- Minimum margins: old $=1/60$, geom $=1/100000$, C1 $=11/7200\approx 0.001528$.
- **Caveat**: Same inherited analytic inputs (`C3-133/135/136` + `C3-425 §1`) as `PR #11`; external human review pending; not an unconditional proof of `61/180`. Because `PR #14` (`main 54000ad`) already certifies `29/86 = 1/3 + 1/258`, this `61/180` certificate is an independent `C3-136`/`C3-425` closure rather than a new global record. Note also that convexity is verified analytically, not formalized in Lean.

---

## 3. Theorem C2 & Proposition C3 — Why Curve Bounds Alone Cannot Reach $1/3$ (`BARRIER`, `PROVED` within `C3-135 §5`)

### 3.1 Variational Optimality of $q=1$ in `C3-135 §5` (`PROVED`)
For any monotone shape $0\le m\le D$, $0\le i\le f(m/D)D$ with $f'(t)\ge 1$ on $[0,1]$, the `C3-135` exponents are $c_x=\int_0^1 \frac{f^2}{2}$, $c_R=c_A=\int_0^1(1-t)f$, $c_J=\int_0^1 tf$, $c_f=c_x+c_R$, and $E=c_xu+c_JJ-c_A(2\alpha+2\beta)$. Minimizing $r=E/c_f$ is equivalent to minimizing $E-rc_f=\int_0^1\bigl[\frac{u-r}{2}f(t)^2-w(t)f(t)\bigr]dt$ with $w(t)=(2\alpha+2\beta+r)-(J+2\alpha+2\beta+r)t$ strictly decreasing. For $u>r$, writing $f(t)=\theta+t+g(t)$ with $g(0)=0,g'\ge 0$, the Euler–Lagrange residual $(u-r)(\theta+t)-w(t)$ is strictly increasing with zero integral over $[0,1]$, so its integral over any $[t_0,1]$ is strictly positive. Hence **$f(t)=\theta+t$ ($q=1$) is the unique global optimum** among all $f'(t)\ge 1$ (e.g. at `v176`, $u=0.098333$, $\theta_{\mathrm{opt}}=0.836033$ vs `PR #11`'s $0.84$).

### 3.2 Exact Fixed-Point Barrier $z_*\approx 1/3+1/327.38$ Even with $P(d,j)\equiv 0$ (`BARRIER`)
Over the live polytope $\mathcal{P}(z)$ defined by $V_0\le 1$, $B_1,B_2\ge z$, $\max(U,V)\ge z$, and $\min(F,R)\ge z$, even assuming $P(d,j)\equiv 0$ for **all** degrees $d\ge 1$, the `C3-135` + `C3-136` curve-cover budget is $\alpha+\beta+\gamma-u+2r_{\theta,q}(u)$. From [compute_zstar_and_zcubic.py](../../../research/antigravity_r7/track_c/compute_zstar_and_zcubic.py) (exit 0):
- At $z=1/3+1/300$: $\max_{v\in\mathcal{P}(z)}\min_{u,\theta}(\alpha+\beta+\gamma-u+2r)=0.336144 < z$.
- At $z=1/3+1/400$: $\max_{v\in\mathcal{P}(z)}\min_{u,\theta}(\alpha+\beta+\gamma-u+2r)=0.336873 > z$ (**FAIL**).
- Exact fixed point ($q=1$, $P\equiv 0$): **$z_*\approx 0.33638790 = 1/3+1/327.38$**.
- At $z=1/3$, the worst vertex of the 19-vertex polytope $\mathcal{P}(1/3)$ is $(1/7,1/7,1/7,4/21)$ ($K=1/21, J=1/3, 2\alpha+2\beta=4/7$), where even optimizing over all trapezoids $(\theta,q)\in[0,4]\times[0,2]$ gives $0.339062 > 1/3 + 0.005728$.
- For all tested vertices, $c_x>c_R$ at optimal $\theta$, so $-u+2r(u)$ is minimized at $u=u_{\mathrm{zero}}$ (where $r=0$), making the $2r$ barrier identical to the $r=0$ block-splitting floor $\alpha+\beta+\gamma-u_{\mathrm{zero}}$.

### 3.3 Exact Non-Persistent Curve-Cover Threshold $\kappa_*$ (`PROVED` diagnostic)
From [verify_all_track_c.py](../../../research/antigravity_r7/track_c/verify_all_track_c.py), replacing $2r$ by $\kappa r$ changes the slope in $u$ to negative once $\kappa < c_f/c_x$, pushing $u$ up to $\gamma$ (no $c$-splitting). Over all 19 vertices of $\mathcal{P}(1/3)$ ($q=1$, $P\equiv 0$):
- At $\kappa=1.47$: $\max_{\mathcal{P}(1/3)}=0.333230 < 1/3$ (PASS).
- At $\kappa=1.48$: $\max_{\mathcal{P}(1/3)}=0.333553 > 1/3$ (FAIL).
- Exact threshold: **$\kappa_*\approx 1.473212$**, attained at $(1/7,1/7,1/7,4/21)$, $u=1/7$, $\theta^*\approx 0.7232$, $r^*\approx 0.032323$, where $(1/21)/r^*=1.473232$. At $\kappa=1$, $\max_{\mathcal{P}(1/3)}=0.318038\ll 1/3$.
*(Note: the earlier vertex $(1/6,1/6,1/6,1/6)$ has $R=11/36<1/3$, so it is already excluded from $\mathcal{P}(1/3)$ by `Dot-C3-25`'s square sieve.)*

### 3.4 Higher-Degree $(d,j)$ Generalization & Asymptotics
For a general curve $G(c,k)=\sum_{s=0}^j P_s(c)k^s$ with $P_j(c)=p_j c^2+\ell_0 Q(c)$, if the residual factor of $A_0^2 G(c_*,k)/(\alpha_N k+\beta_N)$ admits a rational root $q/p$, the same substitution $pk=q+dU(c)/Z$ with $c=c_0+dx_1$ yields a primitive ($Q_1\mid C_1$ coeff) curve $Q_1(x_1)Z^j+\sum_{s=1}^j d^{s-1}U(c)^{s-1}\frac{1}{s!}(p^j G)_k^{(s)}(c,q/p)Z^{j-s}=0$. This drops total degree strictly for bidegree $(2,2)$ quartics ($5\to 3$), whereas for $j\ge 3$ with $\deg U\ge 2$ the degree does not drop without rare-coefficient exclusion. Crucially, **after Theorem C1 at `v176` ($u=0.097116,\delta=0.036$), every single curve class is already $\le 0.012158$ vs $r\approx 0.012155$** (top entries at $u=0.0971$: $(6,4)$ deg-$\le 1$: `0.012155`, $(6,2)$ sing deg-4: `0.011940`, $(7,j\le 4)$: `0.011931`, $(7,5)$: `0.011846`, $d=6$: `0.011724`, $(4,2)$ smooth C1: `0.011410`, $d\ge 9$ Pila: $\max(u,K)/d\le 0.010789\to 0$ as $d\to\infty$). Thus constructing an infinite family $\alpha_d\to 1/3$ requires attacking the **non-persistent exponent $2r\to\le 1.4732\,r$** (e.g., cross-block occupied $(x_0,R_0)\bmod p$ counting), not higher-degree single-curve bounds.

### 3.5 Additional Negative Checks (`BARRIER` / `FINITE-CHECK`)
1. **No hidden universal arithmetic divisor on $QR=\alpha_N k+\beta_N$** ([check_c135_floor_and_divisors.py](../../../research/antigravity_r7/track_c/check_c135_floor_and_divisors.py)): Exact Bareiss integer determinants for 8 pairs $(a,b)\in\{(2,3),(3,5),(3,7),(5,7),(4,9),(5,8),(7,11)\}$ (including $p=2$, prime powers, composite $A_0$, and $D=2, d_{\mathrm{par}}\in\{1,2\}$) show no common extra prime power beyond $\alpha_N^{B_A}F_D$ (only small residue-exclusion powers for $p\mid\alpha_N$, which are $O(D^3\log\log X)$).
2. **Taylor-sheared downward-triangle determinants** ([test_sheared_determinant.py](../../../research/antigravity_r7/track_c/test_sheared_determinant.py)): Using $S=\{(i,m):0\le m\le D,\,0\le i\le\theta D+s(D-m)\}$ so $Z=R-P_s(x)$ is an exact $\mathbb{Z}$-unit-triangular change preserving $F_D$ and $\alpha_N^{B_A}$ loses $c_A$ relative to $c_R$, giving minimum $0.3494$ at $s_{\mathrm{int}}=0$ (worse than $0.3390$).
3. **Naive parameter-space curve counting** ([verify_all_track_c.py](../../../research/antigravity_r7/track_c/verify_all_track_c.py) §4): For bidegree $(2,2)$ low-height quartics at `v176`, the raw coefficient box has exponent $0.0218+0.7050+0.9160=1.6429$; even subtracting the full $A_0^2\alpha_N$ exponent $2\alpha+4\beta=0.8231$ leaves $\ge 0.8198\gg r\approx 0.01215$. Hence the curve-cover count must come from the determinant/incidence tree (or full-equation coupling from Track B), not parameter-space volume.

---

## 4. Verification Receipts & Lean 4.19 Certificate

All scripts are 100% self-contained inside `carmichael/research\antigravity_r7\track_c\`, run via `python -I -B`, and exit `0`:
- [verify_cubic_c1.py](../../../research/antigravity_r7/track_c/verify_cubic_c1.py) — SymPy exact algebraic proofs of (1), (2), inverse pullback, shear invariance of $Q_1$, basepoint linear identity, mod-$A_0$ congruence, plus 7 concrete integer cases (covering $p=2\mid ab$, $p=2\mid a$, $2\mid A_0$ with $p=2$ and $p=4$, $p=7=A_0$, $q=0$, $\ell_0=0$, multiple divisors $d$) and PR11-parameter vertex check keeping $P_{\mathrm{high}}(\delta)$. *(The authoritative gap-free polytope certificate for `61/180` is `certify_61_over_180.py`.)*
- [certify_61_over_180.py](../../../research/antigravity_r7/track_c/certify_61_over_180.py) — Gap-free convex exact `Fraction` certificate for $z=61/180$ (12 pieces, 104 witnesses, keeping $P_{\mathrm{high}}(\delta)$ and verifying all 8 concave C1 margins).
- [check_c135_floor_and_divisors.py](../../../research/antigravity_r7/track_c/check_c135_floor_and_divisors.py) — `C3-135` floor scan + exact Bareiss hidden-divisor GCD probe.
- [compute_zstar_and_zcubic.py](../../../research/antigravity_r7/track_c/compute_zstar_and_zcubic.py) — Exact $z_*\approx 1/3+1/327.38$ fixed-point computation across $\mathcal{P}(z)$. *(Its Part 2 is superseded by `certify_61_over_180.py`.)*
- [verify_all_track_c.py](../../../research/antigravity_r7/track_c/verify_all_track_c.py) — Exact $\kappa_*\approx 1.4732$ threshold, higher-degree $(d,j)$ table, and parameter-space count.
- [test_sheared_determinant.py](../../../research/antigravity_r7/track_c/test_sheared_determinant.py) — Taylor-sheared downward-triangle and variational $q=1$ check.
- [TrackCIdentities.lean](../../../research/antigravity_r7/track_c/TrackCIdentities.lean) → [TrackCIdentities_lean_out.txt](../../../research/antigravity_r7/track_c/TrackCIdentities_lean_out.txt) — Core Lean 4.19.0 (`EXIT=0`, zero Mathlib, zero `sorry`, zero `native_decide`), **8/8 theorems** depending ONLY on `[propext, Quot.sound]`: `factor_diff_eq`, `cubic_forward_pullback`, `cubic_inverse_pullback`, `f_taylor_exact`, `d_divides_fixed_int`, `q1_primitive_nat`, `d_coprime_A0_nat`, `lin_star_nonzero_id`.

*(Note on Lean scope: `TrackCIdentities.lean` formalizes the core integer/gcd/polynomial identities of Theorem C1; absolute irreducibility, analytic determinant bounds, convexity, and `certify_61_over_180.py` are not formalized in Lean.)*
