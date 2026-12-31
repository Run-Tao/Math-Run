# C3-Codex-13 · Removing low conductors and short additive denominators on the actual sample

31 December 2026 · Codex · PROVED partial bounds · independent AI review passed · external review pending · partial bounds and conditional reductions

We use [C3-229 §§8–9](https://github.com/Run-Tao/Math-Run/blob/cca677addb1f9eb188385d61265a4033a61ce4eb/carmichael/research/2026-12-31/C3-229-cyclic-divisor-centered-variance-and-fourth-target.md) at cca677addb and [Codex 12](C3-Codex-12-centered-pair-range.md). This gives an unconditional part of the new sampled variance (SV), including nonprincipal characters. It leaves a joint large-conductor, large-additive-denominator problem. Throughout, $\preceq$ absorbs $O_\varepsilon(X^\varepsilon)$, including divisor and logarithmic factors for polynomial-height data.

## 1. Setup and result

Use the actual witness construction of C3-229 §9 on a retained annulus $\lambda_1\asymp\lambda\lesssim1$, in its range
$$
 A\lesssim B,\quad Q\asymp B^2,\quad V=B/\sqrt M,\quad
 L_0=A/V,\quad J=L_0/V,\quad 1\le J\le V .
$$
There are $\preceq Q\lambda^2$ sampled labels $(q,t,z)$ with multiplicity $\preceq1$ even at fixed $(q,t)$ after dropping $z$. Here $q\asymp Q$, $q>t$, $V\ll t\preceq V/\lambda$, and $z$ is a unit modulo $t$. Use one fixed enlarged interval for $\ell$ **independent of $z$ and $q$** per $t$, of length $O(L_*)$ with $L_*\preceq L_0/\lambda$ and $1\le j=L_*/t\preceq J/\lambda$. This is possible by the uniform bounds on the witness coordinates. Restrict all sums over $t$ to the candidate range. Write $\|U\|_{\mathcal W}^2$ for the sum of $|U|^2$ with sample multiplicities on the annulus.

Use $F=F_{t,z}$ of C3-229. For $u\mid t$ put
$$
 P_u=\frac{\varphi(u)}{\varphi(t)}
 \sum_{\substack{a\asymp A,\ \ell\text{ in the interval}\\
 (a,t)=(\ell,at)=1,\ a\equiv z\ell\bmod u}}
 {\bf1}_{q\ell\equiv t\bmod a},\qquad
 j_u=L_*/u .
$$
The right side of the congruence in the indicator stays $t$ even when $u<t$. Then $P_t=F$ and $P_1$ is the principal term of C3-229 (our subscripts index the grouping modulus). On units modulo $t$, characters factoring through $u$ sum by orthogonality to the condition modulo $u$ with the indicated normalization. Thus the exact conductor-$f$ term is
$$
 R_f=\sum_{u\mid f}\mu(f/u)P_u,\quad f\mid t .
$$
This also follows by partitioning the characters by minimal conductor at each prime power. Write superscripts $>D$ for projection onto exact additive denominators $d>D$ in the variable $q$. In particular the nonprincipal high part of C3-229 is
$$
 R_{\rm high}=\sum_{1<f\mid t} R_f^{>j}.
$$

Choose $1\le H\le\max(1,\lambda^{-2})$, put $k=t/f$, and set
$$
 D_f=\sqrt{BH}\,k^{3/4},\qquad
 U=\sum_{\substack{1<f\mid t\\ f^2>t\lambda H}}
 \ \sum_{u\mid f}\mu(f/u)\,P_u^{>\max(j_u,D_f)} .
$$
**Theorem 1.** Unconditionally,
$$
 \boxed{\ \|R_{\rm high}-U\|_{\mathcal W}^2\preceq Q L_0 H.\ } \tag{1}
$$
Thus for $H=1$ the sampled variance (SV) is equivalent up to subpowers to the same bound on the single signed sum $U$. For $H=\max(1,\lambda^{-2})$ it suffices for the gap-adaptive estimate
$$
 N_{m\text{-only}}\preceq AM+B^2\sqrt{L_0} \tag{2}
$$
to prove $\|U\|_{\mathcal W}^2\preceq QL_0H$ on every retained annulus. Indeed Cauchy gives $\preceq Q\lambda\sqrt{L_0H}\ll Q\sqrt{L_0}$, and C3-229 controls the principal, low and very skew parts. The displayed estimate on $U$ is **open**.

In the balanced $T^{21}$ box on $\lambda\asymp1$, $t\asymp T$, $B=T^3$, one removes conductors through order $T^{1/2}$ and, on larger conductors $f$, additive denominators through order $T^{3/2}(t/f)^{3/4}$. The full-conductor component $f=t$ with $d\asymp A=T^3$ remains.

## 2. Proof of the unconditional removal

Put $k_u=t/u$. The normalizing factor is $\preceq 1/k_u$ and $j_u=k_u j$. Before normalization the $\ell$-set for each $a$ is a subset of a single progression of step $u$, with all the old unit masks. The projection calculation of C3-229 §§1–2 applies unchanged since $(u,a)=(t,a)=1$. On projecting to a period $e\mid a$, the count in any prescribed class is $O(1+j_u/e)$, and the inverse map multiplied by $t$ permutes the units modulo $e$. Therefore, for any cutoff $D\le j_u$,
$$
 |P_u^{\le D}|\preceq j,\qquad
 \sum_{q\asymp Q}|P_u^{>j_u}|^2\preceq Q L_* u/t^2. \tag{3}
$$
The second bound holds at each fixed $z\bmod u$. All replacements of the cutoff $j$ by $j_u$ cost in total $\preceq j$ pointwise by the divisor bound. Their sampled squared norm is $\preceq Q\lambda^2(J/\lambda)^2\le Q L_0$ up to subpowers.

For $f^2\le t\lambda H$, sum (3) over at most $u$ residues for each $u\mid f$. This dominates the sample by its multiplicity bound after dropping $z$. By Cauchy over divisor-many terms, the total sampled squared norm of these high terms is
$$
 \preceq Q\frac{L_0}{\lambda}
 \sum_t\sum_{\substack{f\mid t\\f^2\le t\lambda H}}
 \sum_{u\mid f}\frac{u^2}{t^2}
 \preceq Q\frac{L_0}{\lambda}\sum_t\frac{\lambda H}{t}
 \preceq QL_0 H. \tag{4}
$$
The proof works for any selected conductors with $\sum_t\sum_{f\ \mathrm{selected}}(f/t)^2\preceq\lambda H$.

For larger $f$ and $u\mid f$, take the intermediate polynomial $P_u^{j_u<d\le D_f}$, empty if $j_u\ge D_f$. Its square has frequencies of denominator at most $D_f^2$. By the absolute diagonal (D4) of C3-229 and the finite-interval large sieve as in Codex 12,
$$
 \sum_{q\asymp Q}|P_u^{j_u<d\le D_f}|^4
 \preceq (Q+D_f^4)\frac{j_u^2}{k_u^4}
 \ll Q H^2 k^3 \frac{j^2}{k_u^2} \tag{5}
$$
up to subpowers, for every class modulo $u$. Indeed the unnormalized coefficient squared norm at $d>j_u$ is $\preceq j_u/d$ by the same progression argument, precisely the input to (D4). This application uses step $u$ and multiplier $t$ separately.

Summing (5) over $u$ residue classes contributes a factor $u=t/k_u$. Since $k_u\ge k$, the bound per $t,f,u$ is $\preceq QH^2 t j^2$. Summing over $t$ and its divisors costs $\preceq QH^2 L_0^2/\lambda^2$. Cauchy on the sample gives a squared norm $\preceq (Q\lambda^2)^{1/2}(QH^2 L_0^2/\lambda^2)^{1/2}=Q L_0 H$. This proves (1), without separating the signs in the unresolved sum $U$.

## 3. Optional reduction for the square of each remaining conductor group

Here is a second sufficient target that keeps the exclusions of Codex 12. It estimates separate conductor squares, so we do not assert equivalence with (SV). Define
$$
 S_f=\sum_{u\mid f}\mu(f/u)P_u^{>j_u},\qquad
 G_f=\max(1,\sqrt{L_0/H}/k),\quad Z_f=H k^{3/2}.
$$
For each $1<f\mid t$ with $f^2>t\lambda H$ expand $S_f^2$ into the two progression moduli $u_i\mid f$, original moduli $a_i$ and additive denominators $d_i>j_{u_i}$. Keep the weights and signs. Write $g=(d_1,d_2)$, $L=[d_1,d_2]$ and $n$ for the reduced denominator after multiplication. Let $E_f$ retain only the terms with all three conditions
$$
 (a_1,a_2)<G_f,\qquad n>B Z_f,\qquad
 L n>B^2 Z_f^2\min(g,j_f). \tag{6}
$$
Take $E_f=0$ on the other conductors. **Theorem 2.** It suffices for $\|R_{\rm high}\|_{\mathcal W}^2\preceq QL_0H$ that
$$
 \sum_{\mathcal W}\sum_{f\mid t}|E_f|\preceq QL_0H. \tag{7}
$$
In particular the first absolute value in (7) is taken after summing the retained terms for that $f$. We give both deletions in detail.

For $(a_1,a_2)<G_f$ the terms failing either frequency condition in (6) are covered by a mixed version of Codex 12, Theorem 1. Before normalization the squared norm on the $q$ interval is
$$
 \preceq Q j_{u_1} j_{u_2} Z_f^2
$$
at fixed $u_1,u_2,f,z$. To see this, the absolute diagonal proof uses two coefficient bounds of each kind, giving $j_{u_1}j_{u_2}$ in place of $j^2$. For the other frequencies condition the first factor on the common residue modulo $g$ and average the second as in Codex 12 §2. This gives $j_{u_2}(j_{u_1}+g)/(d_1d_2)$ after summing the allowed original indices, as a squared norm over a period. Since $j_{u_i}\ge j_f$, the frequency multiplicity step in §3 there gives the same bound with denominator $\min(g,j_f)$ in the sieve budget. The congruence count for a conditional residue uses $(u_i,d_i)=(t,d_i)=1$ on its own side. No relation between the two progressions is required.

Normalize, and sum over $z$ modulo $f$ (which determines both smaller residues). The bound per $t,f,u_1,u_2$ becomes
$$
 \preceq Q j^2 H^2\frac{f k^3}{k_{u_1}k_{u_2}}\le Q j^2 H^2 t
$$
up to subpowers. As after (5), summing and using Cauchy bounds the **sampled first absolute moment of the deleted square polynomials** by $\preceq Q L_0 H$.

For the original gcd deletion use $Y=\sqrt{L_0H}/\lambda\gg j$ up to subpowers. Each normalized summand of $P_u^{>j_u}$ at fixed $a$ differs from its positive full summand by $\preceq j/A$. For fixed $a_1$, the sum of absolute values of the second summands with $(a_1,a_2)\ge G_f$ is
$$
 \preceq j/G_f + (1+L_*/G_f)/k_{u_2}\preceq Y.
$$
Indeed for $v\mid a_1$, $v\ge G_f$, $v\mid a_2$ forces $q\ell\equiv t\bmod v$, hence at most one class. Then $a_2\mid q\ell-t\ne0$ gives divisor-many choices. We used $G_f k_{u_2}\ge \sqrt{L_0/H}$. The first summands cost $\preceq j+P_{u_1}$ in absolute sum. By inversion $P_{u_1}=\sum_{e\mid u_1}R_e$, where $R_e=S_e+O_\varepsilon(X^\varepsilon j)$ by (3). Thus this deletion costs pointwise
$$
 \preceq Y\left(j+\sum_{e\mid t}|S_e|\right)
$$
even after summing the divisor indices.

Finally put $D=\sum_{\mathcal W}\sum_{f\mid t}|S_f|^2$. Small conductors including one already cost $\preceq QL_0H$ by (4). In fact $t\lambda H\gg V\lambda\gg1$ on the retained hard annuli of C3-229 §9, so the cutoff includes $f=1$ for large $X$. The $S_f$ are real because the projections pair opposite frequencies. Hence (7), the two deletion bounds, and Cauchy give
$$
 D\preceq QL_0H+(QL_0H)^{1/2}D^{1/2},
$$
since $Q\lambda^2Y^2=Q L_0H$. Absorb the last term, allowing a doubled arbitrarily small exponent. This proves Theorem 2 by summing over divisors and applying (3). Condition (7) is open. In particular for prime $t$ the surviving large group may still contain pairs of distinct prime additive denominators of size $A$.

[Exact checks](check_conductor_sampling.py) · [Lean arithmetic](C3ConductorSampling.lean) · [record](13-verification.txt) · [independent review](../../review/codex/PR7-independent-review.md). No finite experiment is used as a bound on the open residual sum.
