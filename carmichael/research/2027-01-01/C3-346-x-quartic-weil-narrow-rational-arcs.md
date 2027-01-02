# Quartic-Weil cancellation on narrow rational arcs of the direct x covariance

January 1, 2027. A restricted signed major-arc estimate in a polynomial-determinant Fourier representation of C3-323. The complete modular sums exhibit genuine quartic cancellation after completing the two carrier variables. It does not cover the full major/minor-arc decomposition or prove the generic centered x variance.

## 1. Exact determinant Fourier representation and selected arcs

Use adjacent scales \(H=A^2K/B\), \(P\asymp H C_0\), \(C_0=R/B\), \(1\lesssim C_0\lesssim\rho^{-1/3}\), \(\mathcal L=AKH\). The parameters have fixed dyadic positive scales and \(A\ll H\), \(K\ll B\). Retain arbitrary compactly supported smooth normalized weights \(\alpha(a/A,k/K,h/H)\) from C3-323, including the smooth cutoff that \(x=(1+a^2 k)/h-a\asymp B>0\). All constants may depend polynomially on finitely many normalized derivative bounds.

By Plancherel, the uncentered discrete-discrete part of the x variance is
\[
 \frac1P\|\sigma_x*\kappa_{1/P}\|_2^2
 =\sum_{a,k,h,a',k',h'}\alpha\,\overline{\alpha'}
       \int W(\tau)e(\tau P(x-x'))\,d\tau ,
\]
where \(W\) is the smooth compact frequency weight \(|\widehat\kappa|^2\), with a possible change of sign in its argument according to Fourier convention. Put
\[
 d=a-a',\quad D=1+a^2k,\quad D'=1+a'^2k',\quad
 z=D h'-D' h-d h h',\qquad x-x'=z/(hh').
\]
Changing the integration variable separately in each term to \(t=P\tau/(hh')\) gives the exact representation
\[
 \sum_{a,a',k,k',h,h'}\alpha\,\overline{\alpha'}
        \frac{hh'}P\int_{\mathbb R} W(t hh'/P)e(t z)\,dt .
 \tag{1}
\]
On the support, \(|t|\lesssim C_0/H\). In this representation \(z\) is an integer polynomial in the label variables; in particular the constant \(+1\) in \(D,D'\) is retained.

Fix \(0<\eta_0\le1\) (a width factor, not an exponent) and consider the disjoint arcs
\[
 t=p/q+\beta,\qquad |\beta|\le c\,\eta_0/(B H^2),
 \tag{2}
\]
where \(q\) is squarefree, \((q,6)=1\), \(q\lesssim H\), \(p\ne0\), \((p,q)=1\), and \(|p|\lesssim q C_0/H\). Fixed constants in the ranges may be chosen to include all arcs with potentially nonzero \(W(t hh'/P)\) and \(q\lesssim H\); in particular \(q\gtrsim H/C_0\). Reduced rationals of denominator at most a fixed multiple of H have pairwise spacing \(\gg H^{-2}\), so the much narrower arcs (2) are disjoint for sufficiently large \(B\).

Within each such arc retain only outer choices \(d,k,k'\) with
\[
 (d k k',q)=1.
 \tag{3}
\]
These are masks on *outer* variables, independent of the integers \(a,h,h'\) that will be completed. We call the resulting part of (1) the good narrow-arc sector. No claim is made that the complement of (2)--(3) is bounded by this result. In particular (3) is not an arbitrary nonsmooth filter in the variables to be completed.

## 2. The exact complete modular sum

Fix \(d,k,k',p,q,\beta\) in this sector, and substitute \(a'=a-d\). Since \(|z|\ll B H^2\) and all its normalized derivatives in \(a/A,h/H,h'/H\) have the same bound, the finite factor \(e(\beta z)\) has uniformly bounded normalized derivatives on (2), even when \(\eta_0\) tends to zero. Likewise \(W(t hh'/P)\) has bounded derivatives there. Absorb these factors, the two \(\alpha\)-weights, and \((hh'/H^2)\) into a compact smooth function of the three normalized variables, leaving the common prefactor \(H^2/P\asymp H/C_0\). The fixed normalized weight bounds are uniform in all the chosen outer parameters. Smooth support for \(a'=a-d\) is retained by the original weight.

For dual residues \(u,v,w\bmod q\), consider the exact complete sum
\[
 \mathcal T_q(u,v,w)=
  \sum_{a,h,h'\bmod q}
  e_q\big(p[D h'-D'h-d h h']+u a+v h+w h'\big),
 \quad D'=1+(a-d)^2 k',
\]
where \(e_q(s)=e(s/q)\). For fixed \(a\), summing \(h'\) first gives zero unless
\[
 pD+w-p d h\equiv0\pmod q.
\]
Since \((pd,q)=1\), there is precisely one such \(h\). Thus the h,h' complete summation is exact and yields
\[
 \mathcal T_q(u,v,w)
 =q\sum_{a\bmod q}
    e_q\!\left(ua+(v-pD')(pD+w)\overline{p d}\right).
 \tag{4}
\]
The displayed polynomial in \(a\) has degree four and leading coefficient
\(-p\,\overline d\, k k'\) modulo q. It is a unit at every prime dividing q by (2)--(3), and q has no prime factors 2 or 3. Thus at each prime \(s\mid q\) its complete additive sum is bounded by \(3\sqrt s\) by the classical degree-four polynomial Weil bound. This is the polynomial special case of, for example, the primary theorem of T. Cochrane and C. Pinner, *Using Stepanov's method for exponential sums involving rational functions*, J. Number Theory **116** (2006), 270--292, Theorem 1.1 (author PDF https://www.math.ksu.edu/~cochrane/research/stepmix.pdf). Here the leading pole order four at infinity is prime to the characteristic \(s\). Chinese remainder factorization only changes the additive characters by unit multipliers, preserving the degree-four unit coefficient. Therefore uniformly in all three dual residues,
\[
             |\mathcal T_q(u,v,w)|\ll_\epsilon X^\epsilon q^{3/2}.
 \tag{5}
\]
The CRT constant \(3^{\omega(q)}\) is absorbed in \(X^\epsilon\). No independent random phase assumption is used; the bilinear h,h' completion reduces exactly to the quartic sum.

## 3. Smooth completion and aggregate scales

Let \(\Omega(a/A,h/H,h'/H)\) be the normalized smooth weight just described. Ordinary Poisson completion modulo q in these three variables gives
\[
 \sum_{a,h,h'}\Omega(a/A,h/H,h'/H)e_q(p z)
 =\frac{A H^2}{q^3}\sum_{u,v,w\in\mathbb Z}
       \widehat\Omega(Au/q,Hv/q,Hw/q)\,\mathcal T_q(u,v,w),
\]
with sign choices of the dual indices immaterial. Rapid decay of the smooth Fourier transform gives the absolute weight sum bound
\[
 \sum_{u,v,w}|\widehat\Omega(Au/q,Hv/q,Hw/q)|
    \ll(1+q/A)(1+q/H)^2 .
\]
Here \(q\gtrsim H/C_0\gg A\) (because \(H/A=K\rho\) is larger than \(C_0\) by a fixed power), and \(q\lesssim H\). Thus (5) yields the signed estimate
\[
 \left|\sum_{a,h,h'}\Omega(a/A,h/H,h'/H)e_q(p z)\right|
       \ll_\epsilon X^\epsilon H^2 q^{-1/2}.          \tag{6}
\]
This retains all smooth weights and the exact finite digit in D.

Restore the prefactor \(H/C_0\) from (1), sum \(O(A)\) differences d and \(O(K^2)\) choices of \(k,k'\), and integrate over one arc (2). For fixed \(p,q\) the resulting signed contribution is bounded by
\[
 \ll_\epsilon X^\epsilon\,
    A K^2 \frac H{C_0}\frac{H^2}{\sqrt q}
             \frac{\eta_0}{B H^2}
   =X^\epsilon \eta_0\,\frac{A K^2 H}{B C_0\sqrt q}.
\]
The exclusions in (3) only decrease the number of choices in this triangle bound; they have already been used to obtain (4)--(5). On a denominator dyad \(q\asymp Q\), \(H/C_0\lesssim Q\lesssim H\), there are \(O(Q^2 C_0/H)\) eligible reduced fractions, since the numerator range is \(O(Q C_0/H)\) and is at least a fixed constant whenever the dyad is occupied. Hence the total good-arc signed contribution on that dyad is
\[
 O_\epsilon\!\left(X^\epsilon\eta_0\, A K^2 Q^{3/2}/B\right).
\]
Summing the denominator dyads gives the final bound
\[
 \boxed{\displaystyle
  O_\epsilon(X^\epsilon\eta_0\, A K^2 H^{3/2}/B).
 }
 \tag{7}
\]

At exact balance \(A=B=T^3,K=T,H=T^4\), \(\eta_0=1\) meets the diagonal target \(\mathcal L=AKH\). Throughout the adjacent scales, the ratio of the bound with \(\eta_0=1\) to \(\mathcal L\) is
\[
 K\sqrt H/B=\rho K^{3/2}/\sqrt B=T^\delta .
\]
Thus it is larger than the allowed factor \(\rho^{-1/3}=T^{\delta/3}\) by \(\rho^{-2/3}\). Taking \(\eta_0\le\rho^{2/3}\) in the arc widths gives a uniform endpoint-compatible
\[
 O_\epsilon(X^\epsilon AKH\rho^{-1/3})
\]
bound for these narrower good arcs. This explicit width limitation is substantive; no claim that the original, wider major arcs meet the required scale at general adjacent exponents follows.

## 4. Scope of the centered representation

The theorem bounds a signed part of the discrete-discrete energy after the exact variable change (1). It does not replace a positive pair count by its main term. The continuous reference terms can still be treated collectively in the original Fourier variable \(\xi=P\tau\): on the arcs (2) one has \(|\xi|=|t|hh'\gg H\), while the smooth continuous reference Fourier transform is arbitrarily power-small for \(|\xi|\gg H\). Thus these arcs lie in the high-frequency discrete portion of the centered problem. We do not insert the integer gcd masks (3) into continuous density integrals, or assert that the variable-dependent arc decomposition corresponds to an identical decomposition of the continuous reference.

The remaining rational arcs with nonsquarefree denominators or nonunit d,k,k', wider neighborhoods, and generic minor arcs are not estimated by (7). In particular a standard broad Dirichlet approximation \(|t-p/q|\lesssim H^{-2}\) creates a residual phase with derivatives of order B in normalized variables, which cannot be absorbed as the bounded smooth weight used in §3. One would need an additional treatment of those oscillatory residual weights, not simply increase the widths in (2). No complete centered x covariance or global C3 exponent change is asserted.

Independent mathematical cross-checks: two reviewers verified the exact complete sums, unit leading coefficient, smooth completion, arc counts, width loss and limitation to the discrete selected arcs. No arbitrary mask-union or global endpoint claim.
