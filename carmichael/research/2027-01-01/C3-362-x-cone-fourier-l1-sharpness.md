# Sharpness of the homogeneous cone Fourier completion loss

January 1, 2027. This is a structural obstruction for absolute Fourier-weight estimates in the widened rational-arc method (C3-357), not a lower bound for the centered arithmetic covariance. It explains why the \(\Theta\) Fourier \(\ell^1\) cost in the cone argument reflects real curvature and cannot uniformly be removed by more derivative or patch estimates. The missing step for broad arcs is *signed* correlation between the complete modular sums and the conormal Fourier coefficients.

## 1. The cone has two genuine curved angular directions

Use the normalized cone chart of C3-357:
\[
 Z_0=r^3(L(x,y)v_0-M(y)),\quad
 L=c x^2-\rho x+\rho y,\quad M=b y^2,
 \qquad f(x,y)=\frac{b y^2}{L},
\]
where \(c,b\asymp1\) are positive normalized \(k,k'\)-parameters. Put \(L_0=c x^2-\rho x\), \(P_0=2cx-\rho\), so \(L=L_0+\rho y\). On the actual positive center support \(x>0\) and \(L_0\) bounded away from zero: indeed the original x-center normalized by \(B\) is \(r x(cx-\rho)=rL_0\), up to the finite \(+1\) correction of polynomially small size. Choose a sufficiently small fixed angular patch in this interior region, and take \(r\) in a compact positive interval. Direct differentiation yields
\[
 f_{xx}=\frac{2b y^2(P_0^2-cL)}{L^3},\qquad
 f_{xy}=-\frac{2b yP_0L_0}{L^3},\qquad
 f_{yy}=\frac{2b L_0^2}{L^3}.
\]
Consequently
\[
 \boxed{\det\operatorname{Hess} f=-\frac{4b^2 c\,y^2 L_0^2}{L^5}<0.}\tag{1}
\]
All these quantities are uniformly bounded, and the determinant is bounded away from zero on the chosen patch. The angular Hessian has exactly two nonzero eigenvalues of opposite signs. The only flat direction of the cone is the common radial direction; it is not an everywhere-developable angular graph.

## 2. Positive fixed weights with large sampled Fourier \(\ell^1\)

Choose a compactly supported smooth nonnegative label amplitude on a sufficiently small neighborhood of one interior cone point, positive there. Such amplitudes can be chosen from the original two positive label weights: small product neighborhoods in \((\alpha_1,r)\) and \((\alpha_2,r')\) intersect the cone in an arbitrarily small neighborhood of an interior point, and the frequency weight can be restricted to an interval where it is nonzero. It suffices even to take \(k=k'\) at a fixed normalized value and a patch at \(x=y\) with \(cx>\rho\); then \(f(x,x)=1\). Choose the radial support deliberately short, \(|r-r_0|\le\varepsilon_0\) with \(\varepsilon_0>0\) a fixed small number. Choose a fixed nonnegative smooth arc bump \(\chi\) which is strictly positive at some interval of positive \(s\)-values inside its support. For clarity the Fourier estimate below assumes these positive amplitudes; it does not assert a lower bound for every possible signed input weight.

In four normalized coordinates \(\mathbf y=r(x,y,1,f(x,y)+n)\) the Jacobian is \(r^3\), and \(Z_0=r^3 L n\). The integrated residual weight has the exact form
\[
 \Omega_\Theta(\mathbf y)=
 \int G(s,r,x,y,n)e(s\Theta r^3 L n)\,ds ,
\]
where \(G\) includes the smooth bump, the positive label weight and a nonvanishing nonnegative frequency weight. As in C3-357 the finite digit \(Z_1=(r'-r)/(BH)\) appears only here as the factor \(e(s\Theta Z_1)\). For \(1\ll\Theta\lesssim B\) this is \(1+O(1/H)\) with small normalized derivatives. The slow \(s\)-dependence of the nonnegative frequency weight is allowed; its derivatives remain bounded. We work in any dyadic regime with fixed positive normalized parameters as above. The following lower bound is uniform as \(\Theta\to\infty\) if the chosen patch positivity and derivative bounds are uniform.

Let \(\xi=(\xi_1,\xi_2,\xi_3,\xi_4)\). For \(\xi_4\asymp\Theta\) change variables \(u=\Theta r^3 L n\) in the normal integration of the Fourier transform. The oscillatory \(s\)-integral is a Schwartz function of \(u\), uniformly with any fixed derivatives in the other variables, because the bump is smooth. Replacing its smooth \(n=u/(\Theta r^3 L)\) by zero costs \(O(\Theta^{-1})\) in the resulting amplitude with each fixed number of \((r,x,y)\) derivatives: use the mean-value formula in \(n\) and rapid \(u\)-decay. Thus Fourier inversion in \(u\) yields
\[
 \widehat\Omega_\Theta(\xi)=\Theta^{-1}
 \int \frac{G(s_0,r,x,y,0)+O_{C^m}(\Theta^{-1})}{L}
 e\big(-r(\xi_1x+\xi_2y+\xi_3+\xi_4 f(x,y))\big)\,dr\,dx\,dy,
 \quad s_0=\frac{\xi_4}{\Theta r^2L}.
 \tag{2}
\]
Here \(m\) can be taken arbitrarily large fixed, and the error amplitude has fixed compact support (one can retain an enlarged fixed cutoff). Since \(r,L\) lie in compact positive intervals, choose \(\xi_4/\Theta=\lambda\) in a small positive fixed interval such that \(s_0\) lies in the positivity region of the bump on the relevant patch. This is possible by shrinking the original patch around a fixed positive point.

By (1), shrink the angular patch so that the gradient of \(f\) is injective there, by the inverse function theorem. Let \((x_0,y_0)\) vary in a still smaller fixed compact interior angular rectangle where the amplitude is positive on a fixed radial subinterval. Take the conormal frequencies
\[
 \xi_1=-\xi_4 f_x(x_0,y_0),\quad
 \xi_2=-\xi_4 f_y(x_0,y_0),\quad
 \xi_3=-\xi_4\big(f(x_0,y_0)-x_0f_x(x_0,y_0)-y_0f_y(x_0,y_0)\big)+\eta ,
 \tag{3}
\]
where \(\eta\) lies in any bounded fixed interval.

For every \(r\) in the fixed radial support, the angular phase in (2) has one nondegenerate critical point \((x_0,y_0)\) and no others on the support. Two-dimensional stationary phase gives the leading term
\[
 \widehat\Omega_\Theta(\xi)=
 \frac{\Theta^{-1}\xi_4^{-1}}{\sqrt{|\det \operatorname{Hess}f(x_0,y_0)|}}
 \int \frac{G(s_0,r,x_0,y_0,0)}{rL(x_0,y_0)}
       e(-r\eta)\,dr
 + O(\Theta^{-3}).
 \tag{4}
\]
The error is uniform in the indicated compact parameter intervals; use the ordinary uniform stationary-phase theorem for the smooth compact amplitudes in (2), nondegenerate Hessian bounded below, and parameter \(\xi_4 r\asymp\Theta\). The leading phase factor from the Hessian has signature zero by (1). The critical value from (3) is exactly \(\eta\), producing the radial factor shown. The finite digit in \(G\) only changes the leading radial integrand by a uniform \(O(1/H)\) in absolute value; this is not treated as a change in the modular arithmetic.

Fix \(C>0\) at will, and choose the original fixed radial support short enough that \(2\pi C\varepsilon_0<\pi/6\). Multiplying the radial integral by \(e(r_0\eta)\), its real part is then bounded below by a fixed positive constant for \(|\eta|\le C\) and the chosen interior angular parameters, for sufficiently large \(H\). This uses the nonnegative amplitudes and a fixed radial subinterval where they are bounded below; the \(O(1/H)\) complex perturbation is negligible. Hence (4) proves
\[
 |\widehat\Omega_\Theta(\xi)|\gg \Theta^{-2}
\]
throughout the frequency tube (3).

The tube is substantial. The mapping \((x_0,y_0,\lambda,\eta)\mapsto \xi\) has absolute Jacobian \(\xi_4^2\Theta|\det\operatorname{Hess}f|\asymp\Theta^3\): use the first two angular equations, the \(\xi_4\) equation, and the independent unit \(\eta\)-derivative of \(\xi_3\). It is injective on this parameter patch. Therefore
\[
              \int_{\mathbb R^4}|\widehat\Omega_\Theta(\xi)|\,d\xi
                  \gg\Theta .\tag{5}
\]
This is the same power as the upper bound from the conic patches of C3-357.

More specifically the actual sampled Fourier bound is sharp for denominators \(q\asymp H\). The sampling spacings in the first two axes are \(A/q\ll1\), and in the last two axes \(H/q\asymp1\). Choose \(C\) bigger than the bounded last-axis spacing. There are \(\gg\Theta q/H\) choices for the sampled \(\xi_4\) in the selected interval. For each, the scaled negative gradient image in (3) contains a rectangle of sides comparable to \(\Theta\), giving \(\gg\Theta^2(q/A)^2\) sampled choices of \((\xi_1,\xi_2)\); the unique angular critical point is in the positive interior patch. For each such choice, round the desired \(\xi_3\) in (3) to the nearest point of its sampling grid: the error \(\eta\) is bounded by half the fixed spacing, so belongs to the allowed interval. Thus the total number of these sampled frequencies is \(\gg\Theta^3(q/A)^2(q/H)\), and each satisfies the lower bound following (4). Since \(q/H\asymp1\), we obtain
\[
 \boxed{\displaystyle
  \sum_{u,\ell,v,w}
     |\widehat\Omega_\Theta(Au/q,A\ell/q,Hv/q,Hw/q)|
        \gg \Theta(q/A)^2.}\tag{6}
\]
All coordinates here are in the \((a,a',h,h')\) normalized variables. An integral linear substitution \(a'=a-d\) only permutes the dual lattice coordinates because their first-two spacings agree. No arithmetic primality or point-distribution assumption enters (6).

## 3. Exact amount of signed cancellation still needed in broad arcs

The lower bound (6) is only for absolute Fourier weights, and specifically for some admissible positive smooth choices. It does not show large arithmetic covariance, since the modular complete sums can have correlated signs with these Fourier coefficients. But it proves that a uniform improvement to \(o(\Theta)\) in the absolute Fourier sampling bound is impossible in this general setting. The conic-rank patch count is not merely a sloppy derivative estimate.

For a prime denominator \(q\asymp H\) and good coefficients, let \(\mathcal U_q(\mathbf m)\) be the four-dimensional complete sum of C3-357 expressed in the \((a,a',h,h')\) coordinates. Its normalized version \(\mathcal U_q/q^2\) is uniformly bounded. In the main conormal frequency tube (3), the leading Fourier coefficient has size \(\Theta^{-2}\) and phase given explicitly by the radial factor in (4), with \(\eta\) the rounding error to the dual graph. The Fourier \(\ell^1\) argument simply takes absolute values of
\[
 \sum_{\mathbf m\in\mathbb Z^4}
 \widehat\Omega_\Theta(A m_1/q,A m_2/q,H m_3/q,H m_4/q)
            \frac{\mathcal U_q(\mathbf m)}{q^2}.
 \tag{7}
\]
For genuine broad width \(\Theta=B\), even after the cone gain the aggregate bound has ratio to \(AKH\rho^{-1/3}\) equal to
\[
 T^{-1+4\delta/3}B^2=T^{5+4\delta/3}.
\]
Thus a signed estimate must supply a substantial additional saving, either in the conormal sum (7), in its averaging over the actual \((p,q,k,k')\), or in a different transform; a small improvement in the patch count cannot suffice. The tube contains \(\asymp \Theta^3(q/A)^2\) sampled modes for \(q\asymp H\), so there is room in principle for significant signed improvement, but neither independence of the modular traces nor a random-sign model is justified. No such covariance estimate follows from this note.

Independent mathematical cross-check passed the angular saddle, normal inversion, positive radial amplitude, sampled conormal tube and rounding. The lower bound concerns absolute Fourier weights for admissible choices, not arithmetic covariance.
