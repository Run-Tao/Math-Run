# A29: Localize the dual second derivative to true external primes and high conductors

**Post-GRH status.** A28 expressed the actual reflected ratio second derivative as a centered Ramanujan-weighted dual correlation of external prime powers times modulus-supported smooth multipliers at scale $N^2$. This note proves that proper external prime powers, large smooth multipliers, small prime scales and small conductors are negligible at power accuracy under GRH, by an exact unit-character Gauss expansion and standard GRH prime estimates. It also computes the four-sign spectral factors and an exact positive-kernel limitation. This isolates genuine true-prime, high-conductor critical-scale data; it does not estimate that remaining signed correlation to $o(1)$, nor prove an inverse-parity ratios hypothesis or Goldbach. No Lean certification is claimed.

## 1. Input and precise target

Use A28 (28.11) at $X=N$, writing $\phi=\varphi(N)$,
$$
 K_N(z_1,z_2)=c_N(z_1+z_2)-c_N(z_1)c_N(z_2)/\phi .
$$
With the fixed compact smooth Mellin-zero $W$ (e.g. A26's separated double-zero detector), put
$$ B_0(x,y)=\int_{u,v>0}W(u,v)u^{-1}v^{-1}
             e^{-2\pi i(x/v+y/u)}\,du\,dv.$$
This is a Schwartz function on $\mathbb R^2$ by the reciprocal-coordinate change; its derivatives of all orders are Schwartz. The actual reflected derivative is
$$
J_N^{\vee\,\prime\prime}(N,0)
=-\frac2{N^3}\sum_{z_1,z_2\ne0}\Lambda_N^\star(|z_1|)
      \Lambda_N^\star(|z_2|) B_0(z_1/N^2,z_2/N^2)K_N(z_1,z_2)
 +O_{W,\eta}(N^{-1+\eta}),
 \tag{29.1}
$$
for every fixed $\eta>0$ under the A28 dependencies. Here $\Lambda_N^\star(m)=\Lambda(m_{\perp N})$, with $m_{\perp N}$ obtained by removing the prime-power factors whose primes divide $N$. Thus write the nonzero coefficients uniquely as
$$ z_i=\varepsilon_i M_i p_i^{a_i},\quad
 \varepsilon_i\in\{1,-1\},\quad M_i\text{ supported on primes dividing }N,\quad
 p_i\nmid N,\quad a_i\ge1.$$
Their weights are $\log p_i$. (A pure $N$-supported-smooth index has zero $\Lambda_N^\star$ and is not included here.)

Fix any $0<\Delta<1/2$ and sufficiently small fixed $0<\nu<\min(\Delta/8,1/100)$. The aim is to restrict (29.1), with a power-small error, to:
- $a_1=a_2=1$ (both external primes are actual primes);
- $M_i<N^\Delta$ and $p_i>N^{2-\Delta}$, and, if desired, $|z_i|>N^{2-\Delta}$;
- the unit-character expansion with primitive conductor $r>N^{1-\Delta}$ and effective moduli $q_i>N^{1-\Delta}$.

The harmless upper truncation $|z_i|\le N^{2+\nu}$ is understood. Together these put the residual actual prime pair at exponent scale very close to 2 and the conductors at exponent scale very close to 1. The threshold parameters are fixed before the limit; they may be chosen arbitrarily small fixed values. This is a localization result, not a bound for the remaining critical-scale sum.

## 2. The exact centered expansion for arbitrary multipliers

For a unit-group character $\chi\bmod N$ define
$$G_N(C,\chi)=\sum_{a\in(\mathbb Z/N)^*}\chi(a)e^{2\pi i C a/N}.$$
For units $x,y$ modulo $N$ and arbitrary integer multipliers $C_1,C_2$, orthogonality on the unit group gives
$$
c_N(C_1x+C_2y)=\frac1\phi\sum_{\chi\bmod N}
                G_N(C_1,\bar\chi)G_N(C_2,\chi)
                \chi(x)\overline{\chi(y)}.
$$
Indeed expand each exponential $e_N(C_i a)$ in the multiplicative character basis on the units, then sum the product over $a$ in the definition of the Ramanujan sum. Since $c_N(C_i x)=c_N(C_i)$ for unit $x$, removing the principal term gives the **exact centered** identity
$$\boxed{
K_N(C_1x,C_2y)=\sum_{\chi\ne\chi_0\bmod N} A_\chi(C_1,C_2)
                           \chi(x)\overline{\chi(y)},\qquad
 A_\chi=\frac{G_N(C_1,\bar\chi)G_N(C_2,\chi)}\phi .
}\tag{29.2}$$
We take $C_i=\varepsilon_i M_i$, $x=p_1^{a_1},y=p_2^{a_2}$, all base primes external, hence units. This expansion incorporates the principal subtraction of A28 exactly; no separately assumed cancellation of the uncentered kernel is needed.

### 2.1 Effective moduli and coefficient bounds

For $C\ne0$ put $g=(N,C)$, $q=N/g$, $C'=C/g$, a unit modulo $q$. The map $(\mathbb Z/N)^*\to(\mathbb Z/q)^*$ is surjective, by the prime-power decomposition of both groups (one can choose unit lifts independently at all primes dividing $N$). Its fibers all have size $\phi(N)/\phi(q)$. Since $e_N(Ca)=e_q(C'a)$ is constant on these fibers, $G_N(C,\chi)$ vanishes unless $\chi$ is trivial on the fiber kernel, i.e. factors through a character $\chi_q\bmod q$. In that case
$$G_N(C,\chi)=\frac{\phi(N)}{\phi(q)}\,G_q(C',\chi_q).$$
For any character $\chi_q$ (not necessarily primitive), additive Parseval gives
$$\sum_{b\bmod q}|G_q(b,\chi_q)|^2=q\phi(q).$$
When $b$ varies over units the magnitudes are all identical, by multiplication of the character argument by the unit. Hence $|G_q(C',\chi_q)|\le\sqrt q$ for unit $C'$. This also handles induced characters without invoking a primitive Gauss formula incorrectly. If $q=1$, only the principal character factors through it and contributes nothing in (29.2).

For $g_i=(N,M_i)$, $q_i=N/g_i$, a nonzero $A_\chi$ requires $\chi$ to factor through both $q_i$. Thus its primitive conductor divides each and there are at most $\min(q_1,q_2)$ eligible characters. The size bound becomes
$$|A_\chi|\le\frac{\phi(N)\sqrt{q_1q_2}}{\phi(q_1)\phi(q_2)}
       \le\frac{N^{1+o(1)}}{\sqrt{q_1q_2}},\qquad
 \sum_{\chi\ne\chi_0}|A_\chi|\le N^{1+o(1)}.\tag{29.3}$$
The last inequality uses $\min(q_1,q_2)/\sqrt{q_1q_2}\le1$; the subpower bounds for the totients are standard and uniform for $q_i\mid N$. Also
$$M_i q_i\ge N. \tag{29.4}$$
This simple inequality will sharpen exceptional-character estimates. Signs $\varepsilon_i$ have no effect on $g_i,q_i$ or magnitude bounds.

## 3. Uniform smooth prime estimates and weighted pair bounds

The indices in (29.1) can be restricted to $|z_i|\le N^{2+\nu}$ with error $O(N^{-B})$ for any desired fixed $B$, by the rapid Fourier decay, $|\Lambda_N^\star(m)|\le\log m$, $|c_N|\le\phi$ and a sufficiently high decay order. Then $M_i\le N^{2+\nu}$ and there are $N^{o(1)}$ possible $M_i$, uniformly by the Rankin estimate on integers supported on primes of $N$ (A28 §5.1). Also $a_i\ll L=\log N$, so finite sign/exponent sums cost at most a subpower. Put
$$R_i=(N^{2+\nu}/M_i)^{1/a_i}.$$
The individual prime ranges have upper bound $R_i$.

For nonprincipal $\chi\bmod N$, GRH gives
$$\sum_{\substack{p\le R\\p\nmid N}}\chi(p)\log p
       \ll R^{1/2}\log^2(2N(2+R)).\tag{29.5}$$
This is the usual GRH prime number theorem in character form: the truncated explicit formula for $\psi(R,\chi)$ with height comparable to $R$ uses zeros on real part $1/2$ and their unit-bin counts $O(\log(N(2+|\gamma|)))$, giving the indicated square-root times log-squared bound. Proper prime-power terms removed from $\psi$ and omitted Euler factors of an imprimitive character cost at most the same order, by their elementary counts and the $O(\log N)$ number of possible omitted primes. For small $R$ the bound is trivially adjusted. It applies to $\chi^a$ whenever that character is nonprincipal, even if $\chi$ itself has larger conductor. If $\chi^a$ is principal, use the elementary bound $O(R\log(2R))$. The analogous statements hold for conjugates.

For each pair of exponents, signs and smooth multipliers, the $\chi$ term in (29.2) is a double prime sum with smooth test
$B_0(\varepsilon_1 M_1 p_1^{a_1}/N^2,\varepsilon_2 M_2 p_2^{a_2}/N^2)$. The two-variable Abel summation bound is the product of the largest one-variable partial-sum bounds (29.5) or their elementary analogues times a fixed total-variation constant. This constant is **uniform even in the exponents and multipliers**: each coordinate map $t\mapsto \varepsilon_i M_i t^{a_i}/N^2$ is monotone, and its derivative disappears under the change of integration variable in the first and mixed derivative integrals. The relevant bound consists of the supremum of $|B_0|$, single-coordinate integrals of $|\partial_i B_0|$ uniformly in the other variable, and the integral of $|\partial_1\partial_2 B_0|$; all are finite because $B_0$ is Schwartz. The hard upper prime cutoffs and possible additional rectangular cutoffs introduce only the usual endpoint terms, controlled by the same variation constant. Thus no uncontrolled $a_i$ factor or smoothing-loss power is introduced. All fixed logarithmic factors in (29.5) and the finite multiplier/exponent counts may be recorded as $N^{o(1)}$ for the power comparisons below.

## 4. All proper external prime powers are negligible

We bound the contribution to the sum normalized by $N^{-3}$; the outside factor $-2$ in (29.1) is harmless.

### 4.1 An exponent at least three

If one exponent is $a_i\ge3$, its elementary weighted prime count is $\le N^{(2+\nu)/3+o(1)}$ (regardless of $\chi^{a_i}$). For the other side:
- if its exponent is 1, the character is nonprincipal in (29.2), so (29.5) gives size $\le N^{1+\nu/2+o(1)}$;
- if its exponent is at least 2, even the trivial count is $\le N^{1+\nu/2+o(1)}$.

Using the total absolute coefficient bound in (29.3), the normalized contribution is
$$ \ll N^{-1/3+5\nu/6+o(1)},$$
after summing signs, multipliers and allowed exponents. This is power-small for the chosen $\nu$. There is no need to count exceptional characters of potentially growing order here.

### 4.2 Squares and the quadratic exceptions

It remains to treat $a_i\in\{1,2\}$ with at least one 2. If $\chi^2$ is nonprincipal, the weighted prime sum on a squared side has length at most $N^{1+\nu/2}$ before the square-root cancellation of (29.5), hence size at most $N^{1/2+\nu/4+o(1)}$. On a prime side the size is at most $N^{1+\nu/2+o(1)}$, and if both are squared the product is even smaller. With (29.3) the normalized contribution is
$$ \ll N^{-1/2+3\nu/4+o(1)}.$$

If $\chi^2=\chi_0$ and $\chi\ne\chi_0$, we cannot use GRH on the squared side. The number of such characters is $\le 2^{\omega(N)+1}=N^{o(1)}$: by the CRT the group of characters of order dividing 2 at an odd prime-power modulus has size at most 2 and at a power of 2 at most 4 (equivalently count the roots of $x^2=1$ in the finite unit group). For these characters, a squared side by the trivial count and a prime side by (29.5) both have the sharper individual upper bounds
$$ N^{1+\nu/2}M_i^{-1/2}N^{o(1)}
       \le (N^{1+\nu}q_i)^{1/2} N^{o(1)},$$
using (29.4). The product multiplied by the *per-character* coefficient of (29.3) is at most $N^{2+\nu+o(1)}$. After division by $N^3$ and summing the subpower number of quadratic characters and smooth multipliers, this is
$$\ll N^{-1+\nu+o(1)}.$$
The argument is symmetric in the two variables and covers both squares, not just one quadratic exceptional square matched with a prime.

All three cases give a power saving. With $\nu<1/100$ the combined proper-power contribution is, for example, $O(N^{-1/4})$. This includes arbitrarily high exponents because their count is $O(\log N)$; only squares required the special finite-root bound. No assumption on cancellation of a squared principal character was made.

## 5. Localization of the remaining true-prime pair

We now have $a_1=a_2=1$. For each contributing nonprincipal character the two prime estimates (29.5) give a product bound
$$ \ll \frac{N^{2+\nu+o(1)}}{\sqrt{M_1M_2}}.$$
Using the total absolute coefficient bound of (29.3), the normalized contribution for any fixed pair of smooth multipliers is at most
$$ \frac{N^{\nu+o(1)}}{\sqrt{M_1M_2}}.$$
If either $M_i\ge N^\Delta$, this is $O(N^{\nu-\Delta/2+o(1)})$ after summing the subpower number of such smooth multipliers. Thus large multiplier factors may be removed with power accuracy by the prescribed $\nu<\Delta/8$.

A similar bound applies to small prime values. If one side is restricted to $p_i\le N^{2-\Delta}$, (29.5) on that side improves to $N^{1-\Delta/2+o(1)}$ while the other side retains at most $N^{1+\nu/2+o(1)}$. With the total coefficient bound, the normalized contribution is $O(N^{(\nu-\Delta)/2+o(1)})$, uniformly after the multiplier sum. If instead $M_i p_i=|z_i|\le N^{2-\Delta}$, the same conclusion follows at least as strongly because $M_i\ge1$. All such cutoffs can be made directly in the rectangular prime sums using the uniform Abel-summation argument of §3; no estimates on pointwise prime correlations are assumed to delete them.

Finally low-conductor or low-effective-modulus terms are small without any assumption on the multiplier size. Combine the *per-character* factor in (29.3) with the above prime product and (29.4):
$$ |A_\chi|\cdot \frac{N^{2+\nu+o(1)}}{\sqrt{M_1M_2}}
 \le \frac{N^{3+\nu+o(1)}}{\sqrt{q_1q_2M_1M_2}}
 \le N^{2+\nu+o(1)}.$$
If the primitive conductor $r\le N^{1-\Delta}$, the number of such characters modulo $N$ is at most $\sum_{r\mid N,r\le N^{1-\Delta}}\phi^*(r)\le N^{1-\Delta+o(1)}$. If instead $\min(q_1,q_2)\le N^{1-\Delta}$, the support bound in (29.3) gives the same estimate for their number. After normalization these contributions are $O(N^{\nu-\Delta+o(1)})$, also uniform in the allowed smooth multiplier sums. A low character conductor is removed here **in the actual centered character expansion**, not by claiming that a character subfamily has the same pointwise Ramanujan projector.

Combining these bounds proves the claimed localization in §1 with positive power margin depending on $\Delta,\nu$, including the initial A28 derivative error. For instance the overall errors are $O(N^{-c_\Delta})$ for sufficiently small fixed $\nu<\min(\Delta/8,1/100)$ and some fixed $c_\Delta>0$; one can take a value below $\min(1/4,\Delta/4)$.

What survives is precisely a high-conductor joint correlation of true external primes with small-to-$N$ smooth modifiers, at the near-$N^2$ prime/dual-index scale, with the explicit sign-sensitive coefficient $A_\chi(\varepsilon_1M_1,\varepsilon_2M_2)$. The available individual GRH prime estimates do not provide a further fixed-constant saving there. In particular for unit multipliers at prime modulus $q=N$, the sum over $\asymp q$ characters of products of two size-$q$ error terms with order-one coefficient remains at the critical scale $q^3$ before normalization. The log losses in GRH estimates do not supply the needed $o(1)$.

## 6. Signed Mellin factors: what the detector actually annihilates

For signs $\varepsilon_1,\varepsilon_2\in\{1,-1\}$ and $\Re s,\Re t>0$,
$$\boxed{\begin{aligned}
\int_0^\infty\!\!\int_0^\infty
 B_0(\varepsilon_1 x,\varepsilon_2 y)x^{s-1}y^{t-1}dx\,dy
 =\Gamma(s)\Gamma(t)(2\pi)^{-s-t}
  e^{-i\pi(\varepsilon_1 s+\varepsilon_2 t)/2}\,
  \widetilde W(t,s).
\end{aligned}}\tag{29.6}
$$
To verify absolute/conditional convergence correctly, first multiply the left integrand by $e^{-\epsilon(x+y)}$ for $\epsilon>0$. Interchanging with the compact $u,v$ integral is then justified absolutely. Each single integral is a gamma integral, with factors $(\epsilon+2\pi i\varepsilon_1/v)^{-s}$ and $(\epsilon+2\pi i\varepsilon_2/u)^{-t}$ on the continuous right-half-plane branch. Taking $\epsilon\downarrow0$ gives the phase and $v^s u^t$ factors uniformly on the compact $u,v$ support. The original left limit is dominated by the Schwartz $B_0$ and the positive real Mellin exponents. This proves the identity without an illicit interchange of a nonabsolute inner oscillatory integral.

Gauss coefficients satisfy $G_N(\varepsilon M,\chi)=\overline{\chi(\varepsilon)}G_N(M,\chi)$ for $\varepsilon=\pm1$ by a unit change of variable. Values at signs are real; hence after summing all four signs in (29.2), the Mellin phases become products of the two factors
$$ \sum_{\varepsilon=\pm1}\chi(\varepsilon)e^{-i\pi\varepsilon s/2}
=\begin{cases}
2\cos(\pi s/2)&\text{if }\chi(-1)=1,\\
-2i\sin(\pi s/2)&\text{if }\chi(-1)=-1.
\end{cases}$$
Thus the phase products are respectively $4\cos(\pi s/2)\cos(\pi t/2)$ and $-4\sin(\pi s/2)\sin(\pi t/2)$, times the common gamma/Mellin factors and multiplier/prime-scale powers. On the GRH pair plane $s=1/2+i\gamma_1,t=1/2+i\gamma_2$, none of these single sine/cosine factors or gamma factors vanishes.

The original Mellin-zero detector $\widetilde W(t,s)=(s+t-1)\widetilde V(t,s)$ (and the extra A26 zero at $s+t=0$) therefore kills matching-sum contributions with $\gamma_1+\gamma_2=0$ on this plane. It does **not** kill arbitrary distinct zero pairs. If a fixed compact smooth test were required to vanish on the entire two-real-dimensional pair plane, Fourier inversion after taking logarithms of the arithmetic variables would force $W=0$, inconsistent with a positive Goldbach boundary. Additional isolated Mellin zeros may help selected configurations but do not supply uniform arithmetic cancellation of the critical plane.

### 6.1 Exact parity sign geometry and why a PSD shortcut fails

For illustration, on a prime modulus $q=N$ and the remaining unit multiplier block $M_1=M_2=1$, both characters in (29.2) are primitive nonprincipal. The standard Gauss identity gives
$$ A_\chi(1,1)=q\,\chi(-1)/\phi(q).$$
After summing the four signs directly in the defining integral of $B_0$, an even character contributes a cosine–cosine product; an odd character gives a minus sign from the two factors $-2i\sin$, which is canceled by $\chi(-1)=-1$. Thus the unit-block signed correlation has the exact same-prefactor form
$$
\frac{4q}{\phi(q)}
 \sum_{\chi\ne\chi_0}\int W(u,v)
       P_\chi(v)\overline{P_\chi(u)}\,\frac{du\,dv}{uv},
\tag{29.7}
$$
where $P_\chi(t)$ is the finite (or real smoothly truncated) external prime sum with coefficient $\chi(p)\log p$, and cosine $(2\pi p/(q^2 t))$ for even $\chi$ or sine for odd $\chi$. Use finite cutoffs as above (and a symmetric prime cutoff on both sides); then the termwise integral giving (29.7) is justified. One must not assert that the inner infinite oscillatory prime sums themselves converge pointwise; the original absolutely decaying double Fourier-weighted sum permits the finite cutoff limit in the complete expression.

If a real symmetric or complex Hermitian continuous compact kernel $W$ were positive semidefinite, the integrals in (29.7) would be nonnegative (with the positive integration measure $du/u$). This looks like a possible direct sign tactic. But any such **nonzero** kernel is incompatible with the Mellin-zero form used here. Indeed $W(u,u)\ge0$ for a positive semidefinite kernel and $W=-(\mathcal R+1)V$ implies $\int_0^\infty W(t,t)dt=0$ by the diagonal integration by parts from A20. Continuity forces $W(t,t)=0$ for every $t$, and the $2\times2$ positivity test $|W(u,v)|^2\le W(u,u)W(v,v)$ then forces $W\equiv0$. Thus a universal PSD compact test supplying the desired sign cannot coexist with this Mellin zero and positive Goldbach boundary. This does not rule out problem-specific positivity of the summed arithmetic values for an indefinite test.

For example if $V=f\otimes\bar f$ is chosen positive semidefinite, then $W$ is the scale derivative at $\lambda=1$ of $V_\lambda(u,v)=\lambda^{-1}V(u/\lambda,v/\lambda)$. Its quadratic form is the derivative of a nonnegative norm-square family, not itself a nonnegative quantity without a genuine monotonicity theorem. Longitudinal scale averaging would require a separately controlled relation to the fixed Goldbach detector and its possible multiple aliases. No such monotonicity or alias-free averaging conclusion is obtained here.

## 7. Literature boundary, status and verification

The available pair-correlation literature does not supply the remaining fixed-modulus signed estimate automatically. [Chandee–Lee–Liu–Radziwiłł, Simple zeros of primitive Dirichlet L-functions and the asymptotic large sieve](https://arxiv.org/abs/1211.6725) computes its $q$-analogue in a primitive-character family average in the open range $|\alpha|<2$; this is not a uniform fixed-modulus theorem at the dual length $N^2$ boundary $\alpha=2$, and not the parity-weighted compact detector here. [Kandhil–Languasco–Moree, Math. Ann. 394, 43 (2026)](https://doi.org/10.1007/s00208-026-03383-y), Theorem 1 (their statement of Yıldırım) has $q\le\sqrt{x}/\log^3x$ and $T\ge(x/q)\log x$; their own Theorem 3 also requires a logarithmically smaller modulus than $\sqrt{x}$ and $T\ge x/\varphi(q)$. These are not the low-height fixed-modulus boundary $q\asymp N,x\asymp N^2$ of our dual test. In addition the test and sign/character weights differ. These distinctions prevent replacing the remaining signed correlation by a result in an averaged, interior-support, or larger-height regime.

The actual reflected second derivative has now been reduced to a signed true-prime pair correlation at the near-$N^2$ dual scale, with explicit centered Gauss coefficients, small smooth multiplier factors and high primitive conductors. All proper prime powers and the stated subcritical scale regions have proved power-small error. The four-sign transform illuminates why simple parity averaging or universal positive-semidefinite Mellin-zero weights do not automatically control the residual off-diagonal spectral terms.

The finite JS program checks unit-quotient fiber counts, the quadratic root-count bound, the multiplier/effective-modulus inequality and the rational exponent comparisons used for proper-power deletion. It is not proof of the analytic GRH estimates, actual ratio values or Lean formal verification. The signed high-conductor true-prime pair estimate (and the actual inverse-weighted ratios error) remains unproved.
