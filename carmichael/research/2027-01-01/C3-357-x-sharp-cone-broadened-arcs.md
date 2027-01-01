# Conic-homogeneity refinement for smooth and sharp all-denominator rational arcs

January 1, 2027. This extends the [all-denominator broadened arc theorem, C3-355](C3-355-x-all-denominator-broadened-sheaf-arcs.md), retaining its definitions, exact determinant, unmasked complete estimate (8), denominator average (9), and adjacent scales. The proof below gives an improved width factor Θ up to T^(1/2−2δ/3), even for sharp residual intervals, via the conic geometry and oscillatory boundary terms. It does not estimate the full minor-arc complement.

## 8. Conic-homogeneity refinement of the widened smooth arcs

This section strengthens the widened estimate when the arc is selected by a smooth bump, rather than a sharp indicator. It uses the exact common-dilation homogeneity of the leading determinant term; there are only two curved angular coordinates transverse to the radial direction. The finite \(+1\) contributions remain in the exact modular phase and in a small smooth perturbation; no digit has been dropped from the arithmetic.

Let \(\Theta\ge1\), and use a fixed \(C_c^\infty([-1,1])\) bump \(\chi\) in the widened window \(\beta=t-p/q\), replacing its sharp indicator by \(\chi(\beta BH^2/\Theta)\). Keep \(\Theta\lesssim B\), with a sufficiently small width constant if disjointness of all selected arcs is required. Write normalized variables
\[
 \alpha_1=a/A,\quad\alpha_2=a'/A,\quad r=h/H,\quad r'=h'/H,\qquad
 Z=z/(BH^2).
\]
All four variables have compact positive support bounded away from zero. Put \(\kappa=k/K,\kappa'=k'/K\) and \(c_*=A^2K/(BH)\asymp1\). The exact decomposition is
\[
 Z=Z_0+Z_1,\qquad
 Z_0=c_*(\kappa\alpha_1^2r'-\kappa'\alpha_2^2r)
       -\rho(\alpha_1-\alpha_2)r r',\qquad
 Z_1=(r'-r)/(BH).
\]
Thus \(Z_0\) is genuinely homogeneous cubic under common dilation of the four normalized variables, including the \(d h h'\) term. The shape of the zero surface is consequently a cone. Also all normalized derivatives of \(\Theta Z_1\) are \(O(\Theta/(BH))=O(1/H)\) throughout \(\Theta\lesssim B\).

After integrating the residual \(\beta\), extracting its factor \(\Theta/(BH^2)\), and retaining the rational modular factor \(e_q(pz)\), the new normalized weight is of the form
\[
 \Omega_\Theta(\mathbf y)=\int_{-1}^1
       G(s,\mathbf y)e(s\Theta Z_0(\mathbf y))\,ds ,
 \qquad \mathbf y=(\alpha_1,\alpha_2,r,r').
 \tag{10}
\]
Here \(G\) includes \(\chi(s)\), the original smooth compact label weights and \(rr'\), the factor \(W((p/q+s\Theta/(BH^2))hh'/P)\), and \(e(s\Theta Z_1)\). Its normalized derivatives of any fixed order, including in \(s\), are uniformly bounded. For the \(W\)-factor this follows from \(|p/q|\lesssim C_0/H\), \(hh'/P\asymp H/C_0\), and \(\Theta\lesssim B\). No arbitrary unsmoothed masks are introduced.

We claim the sharper sampled Fourier bound
\[
 \boxed{\displaystyle
  \sum_{u,\ell,v,w\in\mathbb Z}
  \left|\widehat{\Omega_\Theta}(Au/q,A\ell/q,Hv/q,Hw/q)\right|
  \ll \Theta(1+q/A)^2(1+q/H)^2.}
 \tag{11}
\]
Changing from \((a,d)\) to \((a,a')\) is an integral linear substitution and only changes the dual indices in the previous complete bound, so we use \((a,a')\) here.

### Cone patch argument

Set \(x=\alpha_1/r,\ y=\alpha_2/r,\ v_0=r'/r\), so that
\[
 Z_0=r^3\big(L(x,y)v_0-M(y)\big),\quad
 L=c_*\kappa x^2-\rho(x-y),\quad M=c_*\kappa' y^2.
\]
All \(r,x,y,v_0\) lie in fixed compact positive intervals and \(M\) is bounded below. If \(L\) is too small to be positive and bounded below, \(L v_0-M\) is uniformly bounded away from zero. Choose a smooth partition to this region and to a region \(L\ge c>0\) (with a fixed overlap). On the first region, repeated integration by parts in \(s\) in (10) gives rapid decay in \(\Theta\), with every fixed normalized derivative, since the normalized derivatives of \(Z_0\) are bounded. This contributes \(O_N(\Theta^{-N})\) times the standard Fourier sampling density in (11).

On the second region set \(f(x,y)=M(y)/L(x,y)\). It and its derivatives of each fixed order are uniformly bounded on the relevant compact positive angular set; \(Z_0=r^3 L(v_0-f)\). Choose a smooth partition of the \((x,y)\)-box into squares of side \(\Theta^{-1/2}\), using \(O(\Theta)\) such cutoffs with bounded overlap, each centered at some \((x_0,y_0)\). The centers can be chosen in the enlarged region \(L\ge c/2\) of a nonempty patch for sufficiently large \(\Theta\), and the bounded range of smaller \(\Theta\) can be handled by a fixed number of patches. Also introduce a smooth translated partition of the normal variable \(\Theta(v_0-f)\) into intervals centered at integers \(J\), with fixed bounded side lengths. There are only \(O(\Theta)\) potentially occupied normal layers, but their contribution is summable in \(J\).

Fix one angular patch and one layer. Define a linear tangent basis in the original normalized \(\mathbf y\)-coordinates:
\[
 \begin{split}
  w_0&=(x_0,y_0,1, f(x_0,y_0)+J/\Theta),\\
  w_1&=(1,0,0, f_x(x_0,y_0)),\quad
  w_2=(0,1,0, f_y(x_0,y_0)),\quad
  w_3=(0,0,0,1).
 \end{split}
\]
The basis and inverse have uniformly bounded norms (the unscaled determinant has absolute value one). The actual coordinates in this basis are
\[
 \mathbf y=r w_0+\eta_1w_1+\eta_2w_2+\eta_3w_3,\quad
 \eta_1=r(x-x_0),\quad\eta_2=r(y-y_0),
\]
\[
 \eta_3=r\big(v_0-f(x_0,y_0)-J/\Theta
                 -f_x(x_0,y_0)(x-x_0)-f_y(x_0,y_0)(y-y_0)\big).
\]
Taylor's theorem in the two angular variables and the normal cutoff show \(\eta_1,\eta_2=O(\Theta^{-1/2})\), \(\eta_3=O(\Theta^{-1})\). In particular the patch is contained in a *linear* box, with common radial side of order one, two angular sides of order \(\Theta^{-1/2}\) and one normal side of order \(\Theta^{-1}\). There is no subdivision of the radial variable.

In these scaled linear coordinates every fixed-order derivative of the cutoffs is uniformly bounded. To see this explicitly, \(x-x_0=\eta_1/r\), \(y-y_0=\eta_2/r\); the Taylor remainder in \(f\) after subtracting the two linear terms has size \(O(\Theta^{-1})\) and likewise has derivatives \(O(\Theta^{-1})\) in the scaled coordinates. This follows also directly from Taylor's integral remainder with uniformly bounded derivatives of \(f\). Hence \(\Theta(v_0-f)-J\) and all its fixed-order derivatives in these coordinates are \(O(1)\). The same applies to \(\Theta Z_0-r^3 L J\), while derivatives of \(r^3 L J\) are \(O(1+|J|)\). On the support, \(|\Theta Z_0|\asymp |J|\) when \(|J|\) is larger than a fixed constant, since \(r,L\) are bounded below. Differentiate (10) any fixed number of times in the scaled coordinates, then integrate by parts in \(s\) sufficiently many times. The derivative growth \(O((1+|J|)^m)\) just described is absorbed by the arbitrarily rapid decay from the smooth bump. Every fixed scaled derivative of this patch weight is therefore \(O_N((1+|J|)^{-N})\) for any fixed \(N\), upon taking enough derivatives of the input weights. This is the point where smooth rather than sharp widened arc weights are used.

### Sampling a tilted Fourier box

Write the linear change as \(\mathbf y=V\mathbf t\), with columns \(w_0,\Theta^{-1/2}w_1,\Theta^{-1/2}w_2,\Theta^{-1}w_3\). Then \(|\det V|=\Theta^{-2}\) and \(\|V\|\ll1\). The scaled patch weight has fixed compact support and the derivative bounds just proved. Its Fourier transform at \(\xi\) is bounded by
\[
 O_N\big((1+|J|)^{-N}|\det V|(1+\|V^T\xi\|)^{-N}\big).
\]
The number of sampling-grid points \(\xi=(Au/q,A\ell/q,Hv/q,Hw/q)\) in \(\|V^T\xi\|\le L_0\), \(L_0\ge1\), is
\[
 O\big((1+q/A)^2(1+q/H)^2\,|\det V|^{-1}(1+L_0)^4\big).
\]
For an elementary proof, pack disjoint axis-aligned boxes of side comparable to \(\min(1,A/q)\) in each of the first two directions and \(\min(1,H/q)\) in each remaining direction about the grid points. Adding such a box expands \(\|V^T\xi\|\) by only a bounded constant because \(\|V\|\ll1\). Thus the combined volume lies inside the ellipsoid of radius \(L_0+O(1)\), whose volume is \(O(|\det V|^{-1}(1+L_0)^4)\). Divide by the small-box volume for the asserted bound. This argument does not require the tangent basis to be axis aligned with the grid.

Sum the preceding Fourier decay over dyadic \(L_0\) with \(N>4\): the determinant factors cancel. Each patch contributes at most \(O((1+|J|)^{-N}(1+q/A)^2(1+q/H)^2)\). Sum over \(J\), using \(N>1\), then over the \(O(\Theta)\) angular patches. This completes the proof of (11).

### Aggregate

Now use the all-denominator unmasked complete estimate (8) and denominator-weight average (9) from section 6. The sampled Fourier bound (11) costs only the factor \(\Theta\) beyond the original completion, and the integrated residual supplies another factor \(\Theta\) in its width. Consequently the total signed contribution of these smoothly widened unmasked arcs is
\[
 \boxed{O_\epsilon(X^\epsilon\Theta^2 K^2H^2/B).} \tag{12}
\]
All normalized derivative constants depend on the choice of the fixed smooth bump, not on the center fraction or its denominator. It meets the adjacent endpoint budget \(\mathcal L\rho^{-1/3}\) for \(\Theta\le T^{1/2-2\delta/3}\), since the ratio prior to widening is \(T^{-1+5\delta/3}\). Use of a smooth nonnegative bump is permitted (and it may equal one on a central subinterval), but this does not prove the same estimate for sharply cut off widened intervals by positivity: the label sum is signed. The sharp-interval result in section 7 and smooth-cone result here are therefore distinct scoped improvements.

Even these widened arcs have width a small power times \(1/(BH^2)\), far below the full Dirichlet-approximation width \(H^{-2}\). The theorem leaves a genuine broad/minor arc problem and makes no global covariance claim. Independent internal mathematical cross-check passed.

## 9. Sharp widened intervals with the same cone power (up to logarithms)

The smooth cone gain extends to the actual sharp residual interval if its oscillatory boundary terms are retained. For each dyadic off-cone layer, subdivide the radial and normal coordinates just enough to make the phase affine up to a bounded smooth error. This gives the same power as section 8, with an extra logarithm rather than the larger power from a generic four-dimensional derivative estimate.

Use the normalized coordinates and exact decomposition \(Z=Z_0+Z_1\) of section 8, but replace the smooth bump by the interval \([-1,1]\) in the residual variable \(s\). Formula (10) holds with \(G(s,\mathbf y)\) smooth on the closed interval, without necessarily vanishing at its endpoints. Let \(\Phi=\Theta Z_0\). Extracting the factor \(\Theta/(BH^2)\) from the residual integral is unchanged. The \(+1\) digit, and the \(s\)-dependent frequency weight, are retained in \(G\) as before, with uniform normalized derivatives. We prove the sampled Fourier estimate (11) with an extra factor \(O(1+\log\Theta)\). By section 6 this restores the sharp-arc aggregate (12) up to \(X^\epsilon\).

On the graph region \(L\ge c>0\), the central normal layer \(|\Theta(v_0-f)|\lesssim1\) uses exactly the angular partition and linear tangent boxes of section 8, with only \(O(1)\) layers. No integration by parts in \(s\) is needed there, since all rescaled derivatives of \(\Phi\) are \(O(1)\), so the sharp interval integral is itself a bounded smooth function of the scaled label variables.

For the remainder use a smooth dyadic partition \(|\Theta(v_0-f)|\asymp J\), \(1\lesssim J\lesssim \Theta\). In the relevant compact set this ensures \(|\Phi|\asymp J\). On such a layer integrate by parts once in \(s\):
\[
 \int_{-1}^1 G(s,\mathbf y)e(s\Phi)\,ds
 =\frac{G(1,\mathbf y)e(\Phi)-G(-1,\mathbf y)e(-\Phi)}
        {2\pi i\Phi}
 -\frac{1}{2\pi i\Phi}
       \int_{-1}^1\partial_sG(s,\mathbf y)e(s\Phi)\,ds .
 \tag{13}
\]
We do not discard either boundary term. The following Fourier bound applies uniformly to the oscillatory weights on the right, including each fixed \(s\in[-1,1]\) in the last term.

### Rescaled affine phase on an off-cone patch

Partition \(x,y\) into the same \(\Theta^{-1/2}\)-squares as in section 8. Subdivide the radial interval \(r\) into intervals of length \(J^{-1/2}\), and the normal range \(v_0-f\) of size \(J/\Theta\) into intervals of width \(\sqrt J/\Theta\). This produces \(O(\Theta J)\) patches on the dyadic layer, using smooth cutoffs with bounded overlap. For a fixed patch write its angular center \((x_0,y_0)\) and its normal center \(\lambda_0=J_c/\Theta=O(J/\Theta)\). As before use the tangent basis
\[
 w_0=(x_0,y_0,1,f(x_0,y_0)+\lambda_0),\quad
 w_1=(1,0,0,f_x),\quad w_2=(0,1,0,f_y),\quad w_3=(0,0,0,1).
\]
Then its support is contained in the box about its radial center \(r_0 w_0\) with coordinates
\[
 r-r_0=O(J^{-1/2}),\quad
 \eta_1,\eta_2=O(\Theta^{-1/2}),\quad
 \eta_3=O(\sqrt J/\Theta).
\]
Indeed the angular Taylor remainder \(O(\Theta^{-1})\) is at most the new normal width. The smooth cutoffs have uniformly bounded derivatives in these scaled linear coordinates: the angular quotient uses \(1/r\) with \(r\) bounded away from zero; the normal cutoff uses \((\Theta/\sqrt J)(v_0-f-\lambda_0)\), with bounded derivatives by the same Taylor remainder argument; the dyadic normal cutoff uses the wider scale \(J/\Theta\), so its derivatives are bounded as well.

Here are exact derivative bounds for the cubic phase in these coordinates. Homogeneity makes \(Z_0(r,\eta_1,\eta_2,\eta_3)\) a cubic polynomial with bounded coefficients. Its \(r^3\) coefficient is \(O(J/\Theta)\), being its value in the center direction \(w_0\) off the zero cone by \(\lambda_0\). The coefficients of \(r^2\eta_1,r^2\eta_2\) are \(O(J/\Theta)\): at \(\lambda_0=0\) the derivative of \(L v_0-M\) along each graph tangent vanishes, and dependence on the small displacement \(\lambda_0\) has bounded derivative. The coefficient of \(r^2\eta_3\) is \(O(1)\); all remaining coefficients are \(O(1)\). Importantly, terms containing \(\eta_3^2\) are identically absent, since \(Z_0\) is linear in \(r'\) in the original coordinates and \(w_3\) is vertical. On the patch, \(\eta_1,\eta_2=O(\Theta^{-1/2})\) and \(\eta_3=O(\sqrt J/\Theta)\). With \(\partial_r,\partial_{\mathrm{ang}},\partial_{\mathrm{nor}}\) denoting the unscaled derivatives and with scales \(J^{-1/2},\Theta^{-1/2},\sqrt J/\Theta\) respectively, these coefficient facts imply that *every* scaled second and third derivative of \(\Phi=\Theta Z_0\) is \(O(1)\):
- For the radial-radial derivative, the coefficient bound is \(O(J/\Theta+\sqrt J/\Theta+\Theta^{-1/2}J/\Theta)\); after multiplying by \(\Theta/J\) it is \(O(1)\).
- For a radial-angular derivative it is \(O(J/\Theta+\Theta^{-1/2}+\sqrt J/\Theta)\); multiplying by \(\Theta/\sqrt{J\Theta}\) gives \(O(1)\), since \(J\lesssim\Theta\).
- Radial-normal, angular-angular and angular-normal derivatives are bounded respectively by a constant times \(1,1,\sqrt{J/\Theta}\) after inserting the scales. Normal-normal derivatives vanish.
- For third derivatives, the monomials \(r^3,r^2\eta_i,r^2\eta_3,r\eta_i\eta_j,r\eta_i\eta_3,\eta_i\eta_j\eta_k,\eta_i\eta_j\eta_3\) (angular indices \(i,j,k\in\{1,2\}\)) give scaled bounds, respectively, \(O(J^{-1/2}),O(\Theta^{-1/2}),O(J^{-1/2}),O(J^{-1/2}),O(\Theta^{-1/2}),O(\Theta^{-1/2}),O(\sqrt J/\Theta)\). All higher derivatives vanish.

The first scaled derivatives are \(O(J)\), also directly from these monomial coefficients (the radial and normal first derivatives are \(O(\sqrt J)\), while angular first derivatives are \(O(J/\sqrt\Theta+1+\sqrt{J/\Theta})\)). Thus the dyadic lower bound \(|\Phi|\asymp J\) implies that every fixed scaled derivative of \(1/\Phi\) is \(O(J^{-1})\). All other amplitudes on the right of (13), including \(\partial_sG\), have bounded scaled derivatives, so their amplitude derivatives after division by \(\Phi\) are \(O(J^{-1})\).

Subtract the affine Taylor polynomial of \(\Phi\) at the center of the scaled box. By the second and higher derivative bounds just proved, the remainder has uniformly bounded derivatives of all fixed orders on the scaled box, including its value and first derivatives. For each \(s\), \(e(s\Phi)\) is therefore a linear modulation times a bounded smooth function in the scaled coordinates. This modulation merely translates the Fourier sampling grid; it cannot increase its packing bound. The tilted-box sampling proof from section 8 applies unchanged to a translated grid and to widths \((J^{-1/2},\Theta^{-1/2},\Theta^{-1/2},\sqrt J/\Theta)\). Indeed all these widths are \(O(1)\), the linear map has bounded operator norm, and its determinant factors cancel in the sampled Fourier absolute sum exactly as before. Each patch of (13) therefore contributes
\[
 O\big(J^{-1}(1+q/A)^2(1+q/H)^2\big)
\]
uniformly in \(s\); the \(s\)-integration itself costs only a fixed factor. With \(O(\Theta J)\) patches, each dyadic layer has the desired \(O(\Theta)\) times the sampling density. Summing over \(J\) costs \(O(1+\log\Theta)\).

On the region where \(L\) was too small and \(|\Phi|\asymp\Theta\), the same once-integrated identity (13) applies. No cone is needed there: simply subdivide all four bounded normalized coordinates into \(\Theta^{-1/2}\)-boxes, \(O(\Theta^2)\) patches in total. Scaled quadratic and higher derivatives of the cubic phase are bounded, the first derivatives are \(O(\sqrt\Theta)\), and \(1/\Phi\) has derivatives \(O(\Theta^{-1})\) in those coordinates. Linear modulation and the same sampling argument give \(O(\Theta^{-1})\) times the density per patch. This adds only \(O(\Theta)\) times the density.

We have proved
\[
 \sum_{u,\ell,v,w}|\widehat{\Omega_\Theta}(Au/q,A\ell/q,Hv/q,Hw/q)|
 \ll \Theta(1+\log\Theta)(1+q/A)^2(1+q/H)^2
 \tag{14}
\]
for the actual sharp interval. In particular the sharp broadening does not need a smooth bump. The proof crucially uses the oscillatory boundary terms in (13); the sharp interval was not dominated by a smooth arc weight.

Together with the independently audited all-denominator complete estimate and modulus average, this gives
\[
 \boxed{O_\epsilon(X^\epsilon\Theta^2 K^2H^2/B)}
\]
for the entire unmasked sharp rational-arc sector of widths \(\Theta/(BH^2)\) in the stated denominator range. The additional logarithm is absorbed in \(X^\epsilon\). The endpoint-compatible width again reaches \(\Theta\le T^{1/2-2\delta/3}\), and remains far smaller than \(\Theta\asymp B\) necessary for the broad Dirichlet-approximation regime. Independent internal mathematical cross-check passed.

Independent review: multiple reviewers independently checked the smooth cone partition, modulation and tilted-grid packing. For sharp intervals, the dyadic normal, radial and angular subdivisions and bounded scaled cubic derivatives were independently derived and checked. No positivity or smooth-majorant inference for a signed sum is used. The candidate global exponent remains unchanged.
