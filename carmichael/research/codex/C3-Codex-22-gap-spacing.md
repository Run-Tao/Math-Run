# C3-Codex-22 · Spacing of differences with the gap retained

1 January 2027 · Codex · PROVED for the stated spacing problem · independent AI review passed · external review pending

Base 7944c68f42, draft #11 at b4fdc91a88, Dot 022cefdb10. The application is the smooth mixed radical chart of C3-377, C3-383 and C3-394. This note proves the spacing statement separately, with no hypotheses from that chart.

## 1. Statement and comparison

Put $e(t)=\exp(2\pi i t)$ and $f_\alpha(t)=t^\alpha$ for $\alpha\in\{1/2,-1\}$. Fix positive compact intervals for $n/M,(n+h)/M,h/H$. Let $M\ge2$, $1\le H\le M$ and
$$
 d_\alpha(n,h;M)=f_\alpha((n+h)/M)-f_\alpha(n/M).
$$
For any $w>0$ the number of ordered pairs of such integer labels $(n,h),(n',h')$ satisfying $|d_\alpha(n,h;M)-d_\alpha(n',h';M)|\le w$ is
$$
 \boxed{\ \ll_\epsilon M^\epsilon MH(1+w M^2).\ } \tag{1}
$$
Constants can depend on the fixed intervals. A gap of bounded constant times $M$ is also allowed by adjusting the upper compact interval for $h/H$. Positive gaps are required. In particular $h=0$ is excluded.

For context see O. Robert and P. Sargos, [*Three-dimensional exponential sums with monomials*](https://perso.univ-st-etienne.fr/rool6510/robert-2006-crelle.pdf), J. reine angew. Math. 591 (2006), 1–20, [DOI](https://doi.org/10.1515/CRELLE.2006.012), §1 equations (1.2), (1.5)–(1.6), §4 Lemma 6 and §5 Theorem 2. Their unrestricted four-variable bound loses the ratio $H/M$ if used directly here. Taking $n=m-q,h=2q$ and discarding parity in the upper bound gives the scale of their (1.2) for these two exponents. We make no priority claim. The argument below recurses on a two-dimensional sum and keeps the gap on both sides. We give all spacing steps, without assuming any short-gap conjecture.

## 2. Preliminary reductions

For a finite multiset of real values let $E(w)$ count ordered differences of absolute value at most $w$. In consecutive half-open bins of width $w$ with counts $a_i$,
$$
 \sum_i a_i^2\le E(w)\le 3\sum_i a_i^2,\qquad
 E(rw)\ll (1+r) E(w)\quad (r>0).
$$
Indeed only $O(1+r)$ shifts of the bins are involved, each bounded by Cauchy. For a union of lists the square root of its energy is at most $\sqrt3$ times the sum of the square roots, by the triangle inequality on bin counts. A cross count between two lists is at most three times the geometric mean of their energies. Multiplicities are included.

Fix $0<\eta<\min(\epsilon,1/4)$. We prove simultaneously for both exponents, real $M\ge 1$ and $1\le H\le M$, the canonical estimate
$$
 E(M^{-2+\eta})\le K_\eta MH M^\eta,\qquad
 M\le n\le 2M,\quad H\le h\le2H.                         \tag{2}
$$
There is no extra constraint on $n+h$. The bin bound then gives (1). We spell out how to use (2) on the differently sized intervals arising during induction. All constants below are independent of $K_\eta\ge1$.

Let $V$ be bounded below by a positive constant and $0<b\le1$, with integer endpoints $a,a+j\asymp V$ and positive $j\asymp bV$. Here and below comparability constants are fixed. If (2) holds through scales $C V$ for a sufficiently large fixed $C$, then for $d_\alpha(a,j;V)$
$$
 E(V^{-2+\eta})\ll K_\eta\, b V^{2+\eta}.                \tag{3}
$$
Bounded $V$ follows directly, since nonempty lists have $bV\gg1$. Cover $a$ and $j$ separately by boundedly many dyads with lower endpoints $M'\asymp V$ and $H'\asymp bV$ at least one. If $H'\le M'$, (2) applies after rescaling the differences and tolerance by bounded factors. If $H'>M'$ then $b\gg1$. Enlarge the list to all pairs of endpoints in the comparable range. Divide the endpoints into a bounded number of dyadic intervals, and first restrict the two endpoints separately to two fixed intervals $I,J$. The condition on the difference of two pairs now compares an internal difference from $I$ with an internal difference from $J$. Within either interval the zero difference has multiplicity $O(V)$. Split nonzero differences by sign and dyadic absolute gap $H''$ up to the interval length. Estimate (2) applies to each internal list since the interval is dyadic. The square roots of the bounds sum geometrically to $O(\sqrt{K_\eta} V^{1+\eta/2})$. The bin cross bound gives (3), and the bounded union costs a fixed factor. The same argument extends the final canonical theorem to the fixed compact intervals in §1.

## 3. The joint transform

Write $b=H/M$, $u=n/M$, $v=h/H$ and
$$
 \phi_b(u,v)=\frac{f_\alpha(u+bv)-f_\alpha(u)}b.
$$
Let $W$ be fixed smooth, nonnegative, compactly supported in the positive quadrant, at least one on $[1,2]^2$. Define
$$
 S(x)=\sum_{n,h\in\mathbb Z} W(n/M,h/H)e(x b\phi_b(n/M,h/H)),
$$
with the phase used only on the support. All fixed derivatives of $\phi_b$ are bounded uniformly down to $b=0$ by the integral difference formula. Both first partials are bounded away from zero in absolute value. Crucially
$$
 \phi_u=\frac{f'(u+bv)-f'(u)}b,\quad
 \phi_v=f'(u+bv),\qquad
 \det \phi''=-f''(u)f''(u+bv).
$$
The Hessian is uniformly invertible, even as $b$ tends to zero. The gradient is injective since $\phi_v$ and $\phi_v-b\phi_u$ recover the two endpoint derivatives, and at $b=0$ the gradient is $(vf''(u),f'(u))$.

If $0\le xb\le c M$ with $c$ sufficiently small, then
$$
 |S(x)|\ll_J MH(1+xb)^{-J}.                              \tag{4}
$$
For $xb\le1$ this is trivial. Otherwise Poisson sum in $n$ at each fixed $h$. The zero frequency has normalized derivative of size $xb$, and nonzero frequency $p$ has derivative of size $\asymp M|p|$. Repeated integration by parts and summation give (4).

On a dyad $x=Zt$, $t$ in a fixed compact positive interval, $Zb\gtrsim M$, use Poisson in both labels. Write $V=Z/M$ and $\lambda=Zb$. Each integral has prefactor $MH$ and phase
$$
 \lambda\left(t\phi_b(u,v)-\frac{p}{bV}u-\frac qV v\right),\qquad p,q\in\mathbb Z.
$$
The stationary equations are
$$
 f'(u+bv)=q/(Vt),\qquad f'(u)=(q-p)/(Vt).
$$
Consequently $q$ and $q-p$ have the same fixed sign and size $\asymp V$, while $|p|\asymp bV$ with fixed nonzero sign. The smaller absolute endpoint $a$ and gap $j=|p|$ have bounded multiplicity. In particular the dual zero gap is absent. Put $\beta=\alpha/(\alpha-1)$, which interchanges $1/2$ and $-1$. The stationary action is
$$
 Z(1-\alpha)|\alpha|^{-\beta}t^{1-\beta}
 \big[(|q|/V)^\beta-(|q-p|/V)^\beta\big].               \tag{5}
$$
This follows by subtracting the two endpoint actions $f(s)-s f'(s)=(1-\alpha)s^\alpha$. Endpoint order is fixed for either exponent.

For precision, smooth stationary phase gives, up to arbitrarily small $O_B(M^{-B})$ on $Z\ll M^2$, a sum of these exponentials with prefactor
$$
 MH/\lambda=M^2/Z
$$
and smooth amplitudes with bounded derivatives in $t$ to any prescribed fixed order. Here are uniformity details. Use a slightly enlarged compact positive support in $(u,v)$ and localize the normalized dual vector to its gradient image with a smooth margin. On this image the inverse and its fixed derivatives are uniformly bounded by the Hessian test and compactness including $b=0$. A smooth partition around the unique critical point leaves a separated gradient elsewhere. In the local Morse coordinates the quadratic form has opposite signs with bounded changes of variables. The stationary expansion is the usual two-dimensional Gaussian expansion. Fourier invert the smooth local amplitude in these coordinates, integrate the quadratic phase, and Taylor expand the resulting exponential of a quadratic form in the Fourier variable divided by $\lambda$. Rapid Fourier decay bounds the remainder after $J$ terms by $O_J(\lambda^{-1-J})$ before the prefactor $MH$. The coefficients are smooth in the compact parameters, extended by zero with the cutoff. Outside the enlarged image integration by parts gives arbitrary inverse powers of $\lambda$, with further summable decay in $1+|p|/(bV)+|q|/V$ for remote modes. Since $\lambda\gtrsim M$ and there are $O((1+bV)(1+V))$ central modes, a sufficiently long expansion suffices. This also explains why differentiating a cutoff of width $H/M$ in two independent endpoint variables would be unnecessary.

## 4. Closing the induction

At width $w_0=M^{-2+\eta}$ use a triangular integral with $R=c_1/w_0$ for sufficiently small fixed $c_1$:
$$
 E(w_0)\ll R^{-1}\int_{-R}^{R}(1-|x|/R)|S(x)|^2\,dx.
$$
The Fourier transform of the triangle after division by $R$ is a squared sinc, nonnegative everywhere and bounded below on the desired interval. The weight $W$ is nonnegative. By symmetry it suffices to show the unnormalized integral on $[0,R]$ is $O(K_\eta b M^4)$ with a sufficiently small coefficient of $K_\eta$ for the induction. Equation (4) costs $O((MH)^2/b)=O(b M^4)$ there.

Majorize the remaining range by smooth nonnegative dyadic cutoffs, with $Zb\gtrsim M$ and $Z\ll M^{2-\eta}$. By (5), integration in $t$ in each squared sum costs a kernel
$$
 \ll_J (1+Z |d_\beta(a,j;V)-d_\beta(a',j';V)|)^{-J}
$$
because the derivative of the common $t^{1-\beta}$ is bounded away from zero on the compact interval. The bounded number of stationary expansion terms is harmless. We have $V\ll M^{1-\eta}$ and $Z=VM\gtrsim V^{2-\eta}$. Thus (3) and the bin enlargement estimate, summed against the rapid kernel decay, give
$$
 \int_{x\asymp Z}|S(x)|^2\,dx
 \ll_\eta K_\eta\frac{M^4}{Z}\,b V^{2+\eta}+O(M^{-10})
 \ll_\eta K_\eta\, b M^4\, \frac{Z^{1+\eta}}{M^{2+\eta}}+O(M^{-10}).
$$
Here $CV\le M/2$ for all sufficiently large $M$. The dyadic sum of the ratios is $O_\eta(M^{-\eta^2})$. After the fixed triangle constants, the resulting inequality is
$$
 E(w_0)\le (C_1+C_2 K_\eta M^{-\eta^2})\,MH M^\eta .
$$
Choose the initial threshold so the second coefficient is at most $1/2$ and the smaller-scale condition holds. Choose $K_\eta\ge2C_1$ to cover all bounded scales up to that threshold by trivial counting. Induction on doubling intervals now proves (2). The reductions of §2 give (1).

## 5. Scope and verification

The proof uses the full interval of base integers in the smoother upper majorant and retains a nonzero gap on both sides. For the count, deletions or coefficients of subpower absolute size can be paid after taking absolute values. It supplies no improvement below the dense term when $w M^2$ is large. Only the two stated exponents are used.

[Finite check](check_gap_spacing.py) · [Run record](22-verification.txt). Algebraic identities and small enumerations are checks only. No Lean formalization is claimed.

## Independent review

On 1 January an independent AI reviewer checked the large-gap reduction including the zero differences, both Poisson transforms, the induction margin and the comparison with Robert–Sargos (1.2). The reviewer reran the finite checks and obtained the recorded output with exit code 0. [Codex 23](C3-Codex-23-top-gap-transfer.md) uses the resulting estimate in the mixed chart.
