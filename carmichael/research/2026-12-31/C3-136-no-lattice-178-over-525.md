# C3-136: Second projection, factorial determinant and center rarity yield \(1/3+1/175\)

**Unconditional upper-bound proof candidate, independently AI-cross-audited, 31 December 2026.**
\[
 \boxed{C_3(X)\ll_\varepsilon X^{178/525+\varepsilon}
 =X^{1/3+1/175+\varepsilon}.}
\]
This is a no-affine-lattice transfer. It combines the [integral-coordinate factorial determinant C3-135](C3-135-integral-coordinate-factorial-determinant.md), earlier analytical bounds and [curve estimates C3-133/134](C3-134-no-lattice-158-over-465.md) with a second birational projection and a uniform exceptional-center estimate. External human review of the complete analytic chain remains pending. The \(1/3\) endpoint is not proved.

## 1. The second birational projection

Retain \(Q=A_0x+Q_c,\ L=L_1x+L_c,\ J=x+J_c,\ F=Qw-Ly-J\) as in C3-133. To avoid conflating the integral global coordinate of C3-135 with the denominator here, put
\[
 R_0=A_0w-L_1y-1,\quad S_0=J_c+L_cy-Q_cw,\quad V_0=\alpha_Ny+\beta_N=A_0S_0+Q_cR_0.
\]
On the surface \(xR_0=S_0\), \(QR_0=V_0>0\) at actual points, so \(R_0\ne0\). Write \(G(x,y)\) for a primitive absolutely irreducible persistent curve of degree \(d\) through \(P_*\), with degrees \(i=\deg_xG,j=\deg_yG\), multiplicity \(r_*\) at \(P_*\), and leading \(x\)-coefficient \(P_i^{(x)}(y)\) of degree \(\tau\). For \(d\ge2\), neither \(G(x,y_*)\) nor \(G(x_*,y)\) is the zero polynomial, hence \(r_*\le\min(i,j)\).

Set
\[
 N_2=R_0^iG(S_0/R_0,y),\qquad T=N_2/V_0^{r_*}.
\]
The substitution is invertible over every \(\mathbb F_p(y)\), since its Möbius determinant is \(\pm V_0\), nonzero modulo every prime by \(\gcd(\alpha_N,\beta_N)=1\). Thus \(N_2\) is primitive. At \(R_0=0\), evaluation of \(N_2\) gives \(P_i^{(x)}(y)(V_0/A_0)^i\ne0\), so no extra \(R_0\) factor occurs. At \(y=y_*\), the variation \(x-x_*=V_0/(A_0R_0)\) and \(y-y_*=V_0/\alpha_N\) inserted in the lowest nonzero homogeneous Taylor form of \(G\) give a nonzero rational function of \(w\) (since \(R_0\) there is nonconstant in \(w\)). Exactly \(V_0^{r_*}\) divides \(N_2\). Hence \(T\) is integral primitive and absolutely irreducible by birational localization. Its degree \(d'\) satisfies \(i\le d'\le i+j-r_*\); its highest \(w^i\)-coefficient \(A_0^iG(x_*,y)/V_0^{r_*}\) is nonzero.

At \(w_0=(L_1y+1)/A_0\) we have the exact identity
\[
 T(y,w_0)=P_i^{(x)}(y)V_0^{i-r_*}/A_0^i.
\]
With scaled radii \(X^K,X^W\), the evaluation \(w_0\) costs at most \(X^{i(\gamma-u)+o(1)}\) in Mahler height, since \(|L_1|\ll X^{\max(\beta,2\alpha+\beta-\gamma)+o(1)}\) and \(W\ge K+\max(0,u+2\alpha-2\gamma)\). The full coefficient product therefore gives
\[
 H_T\ge \tau K+(i-r_*)(2\alpha+2\beta+K)-i(\beta+\gamma-u)-o(1).
\]
This is a new ordinary determinant bound \(\max(0,(d'(K+W)-H_T)/d'^2)\); it does not rely on an assumed distribution of residues. For smooth \(r_*=1\), apply to \((d,j)=(5,2),(6,2),(6,3)\), \(d-j\le i\le d\), \(\tau\ge j\) if \(i=d-j\) (a degree-\(d\) term must then be \(x^iy^j\)), and \(\tau\ge0\) otherwise. Max over the allowed \(i,d'\).

## 2. Complete persistent-curve envelope

Use the weighted formula of C3-133, written for leading monomial \(x^iw^j\) and actual \(w\)-degree \(J_0\), with projected height \(H_x+J_0W\):
\[
 \mathrm{PJ}(i,j,t,H_x,J_0)=
 \frac{iWt^2+ju+(iu+jW-H_x-J_0W)t}{(it+j)^2}.
\]
Take the maximum with zero. The projection uses a primitive shear as in C3-133 (small-content shears with subpower loss suffice). For \(j=1\) use the rational graph bound \(\max(0,K-\beta)\) of C3-134. For degree \(d\ge9\), Pila gives \(\max(u,K)/9\). For \(d=7,8\), \(j\le d-3\) use the weighted original-curve bound: maxima of \((K/7,u/16+K/12)\) for \(d=7\) and \((K/8,u/20+K/12)\) for \(d=8\). These are homogeneous concave harmonic tangents or bounds from the minimum weighted top monomial. For \(j=d-2\), apply the C3-132 degree-two leading-coefficient congruence with appropriate \(j\); as in C3-134, if that actual leading coefficient has degree at most one, use the rootzero and nonzero rational-root height bound. The four ordinary caps are
\[
 \frac{(d-2)u+2K-\beta-2\alpha+2\gamma}{d^2},\
 \frac{(d-1)u+2K-\gamma}{d^2},\
 \frac{du+2K-\beta-\gamma}{d^2},\
 \frac{(d-1)u+2K-2\alpha-\beta+\gamma}{d^2}.
\]
For degrees 2,3 and the \(j\ge d-1\) cases in degree 4–8, ordinary bounds from C3-133 apply; in degree 4 keep \(j=2\) separate.

For \(d=4,j=2\), write \(P_2=p_2x^2+p_1x+p_0\). If constant, use \((4u+2K-2\alpha-2\beta)/16\). For degree one singular nonzero specialization, use \((3u+2K-4\alpha-3\beta+\gamma)/16\). For degree one and smooth, the first projected residual's \(w^2\)-coefficient is \(P_2Q\). Its \(3:4\) leading monomial is either \(x^4w\) or \(x^5\); use PJ for both possibilities and \(H_x=2(\beta+\gamma)\) if rootzero, \(u+2\alpha+2\beta\) if nonzero. For \(p_2\ne0\) singular, repeated-root height gives \((2u+2K-4\alpha-2\beta+2\gamma)/16\); if \(P_2(x_*)=0\) the specialization has degree at most one and is smooth. For \(p_2\ne0\) smooth, first projection \(x^3w^2\) uses \(H_x=\min(2u+2\alpha+2\beta-\gamma,u+\beta+2\gamma)\) by C3-125 congruence and full Mahler product. This is the case strengthened below.

For degree five \(j=2\) singular (actual specialized degree at least two), repeated-root bound gives \((2u+3K-4\alpha-\beta+3\gamma)/25\). Smooth case is section 1. Degree five \(j=3\), the top quadratic \(P_3\) has direct congruence height; smooth first projection \(x^4w^3\) uses \(H_x=\min(2u+2\alpha+3\beta,u+2\beta+3\gamma)\). The repeated-root singular bound above applies to \(j=3\) as well, since actual degree at least two and \(\deg P_\ell\le5-\ell\). Constant \(P_3\) uses \((5u+2K-2\alpha-2\beta)/25\). For degree one smooth, highest coefficient \(P_3Q^2\), \(H_x=3(\beta+\gamma)\) if rootzero or \(u+2\alpha+3\beta+\gamma\) otherwise; the possible leading monomials in \(3:4\) are \(x^5w^2,x^6w,x^7\). At a tie order by larger \(x\)-degree.

For degree six \(j=2,3\) smooth, section 1; singular highest actual specialization degree \(\ell\ge2\), apply repeated-root rational-root divisibility. When \(\ell=2\) and actual \(P_2\) has degree four, the congruence of C3-125 generalizes: \(A_0^4P_2(x_*)/\alpha_N^2\equiv p_4\bmod A_0\); either the quotient differs, costing height \(4u+\beta+4\alpha-4\gamma\), or equality and the nonzero leading coefficient imply height at least \(3u+\gamma\). With \(2K\) added, ordinary bounds \((2u+4K-\beta-4\alpha+4\gamma)/36,(3u+4K-\gamma)/36\). In the remaining repeated-root cases with actual \(\ell\ge3\) or degree of \(P_2\le3\), worst ordinate \((3u+4K-4\alpha-\beta+3\gamma)/36\). Degree six \(j=4\), if \(P_4\) actual degree at most one use \((6u+2K-\beta-\gamma)/36,(5u+2K-2\alpha-\beta+\gamma)/36\). If quadratic and singular it is covered by the repeated-root bounds; if smooth the projected LM \(x^5w^4\), \(H_x=2u+3(\beta+\gamma)\). The full finite envelope in the attached checker also includes the harmless \(K/6\) bound. Pure top or constant/fixed-coordinate cases are subsumed by the stated weighted or divisor arguments.

## 3. A uniform exceptional-center lemma

Fix \(a,b\) and a grid of horizontal intervals of length \(O(X^u)\); choose any occupied integer anchor \(s_c\), and write \(c_c=s_c-b,\ Q_c=A_0c_c+ab\). Focus on the smooth quartic with nonzero quadratic coefficient \(p_2\). Suppose
\[
 H(P_2)\le \gamma+u+\delta,
 \quad \delta>0,\quad \delta<\gamma-u,\quad
 \delta<\beta+2\alpha-3\gamma+u,
\]
with fixed strict margins. Here \(H(P_2)\) is the logarithmic scaled univariate Mahler height, with arbitrarily small constant losses.

Coefficient bounds are \(|p_2|\ll X^{\gamma-u+\delta}, |p_1|\ll X^{\gamma+\delta}, |p_0|\ll X^{\gamma+u+\delta}\). As before \(z_*=A_0^2P_2(x_*)/\alpha_N\in\mathbb Z\), \(z_*\equiv p_2\bmod A_0\). The coefficient bounds give \(|z_*|+|p_2|\ll X^{3\gamma-2\alpha-u+\delta}=o(A_0)\). Hence \(z_*=p_2\). Because \(c_c+x_*=-ab/A_0\), the difference \(P_2(x)-p_2(c_c+x)^2\) vanishes at \(x_*\) and has degree at most one. Thus
\[
 P_2(x)=p_2(c_c+x)^2+\ell Q(x),\qquad \ell\in\mathbb Z .
\]
Comparing coefficients,
\[
 p_1-\frac{A_0p_0}{Q_c}=p_2c_c(2-A_0c_c/Q_c).
\]
The bracket times \(c_c\) is comparable to \(X^\gamma\), so \(|p_2|\ll X^\delta\). And
\[
 \left|p_2c_c^2/Q_c+\ell\right|\ll X^{u-\beta+\delta}.
\]
For fixed \(p_2\ne0,\ell\), eligible anchors are contained in an interval of length \(O(X^{u+\delta}/|p_2|)\), because \(c^2/(A_0c+ab)\) has derivative comparable to \(X^{-\beta}\) in the box. This meets \(O(1+X^\delta/|p_2|)\) original grid blocks, even with arbitrary anchors inside occupied blocks. Since \(\delta<\gamma-u\), one has \(O(|p_2|X^{\gamma-\beta})\) choices for \(\ell\). Summing over \(0<|p_2|\ll X^\delta\) proves that all such exceptional blocks together number at most
\[
 O(X^{\gamma-\beta+2\delta+\varepsilon})
\]
per fixed \(a,b\). This is a uniform count of centers admitting *any* low-height curve, not a probability model.

On all other blocks the projected smooth \(p_2\ne0\) curve height is at least \(u+\beta+2\gamma+\delta+2W\), so insert the stronger PJ bound \(H_x=u+\beta+2\gamma+\delta\). On the exceptional blocks retain the old two full-content PJ values. Only smooth \(p_2\ne0\) quartic persistent factors use this rare-block count. All other factors and nonpersistent points use the ordinary full-block budget. With root factor count \(X^r\) per block, the exceptional exponent is
\[
 \alpha+\gamma+2\delta+r+\max(0,P_{\mathrm{quad,old}}).
\]
The ordinary good/all-other-factor budget is \(\alpha+\beta+\gamma-u+r+\max(r,P_{\mathrm{good}})\).

## 4. Exact convex global transfer

Use C3-135's factorial chart \(q=1,\theta=41/50,\ c_f=22343/15000\), and \(\rho=671355/10^6>1/c_f\). Set \(E_{\rm int}\) as in C3-135 and \(r=\rho\max(0,E_{\rm int})\). The actual curve exponent \(W\) retains its clamp. Split the four C3-124 raw/optimized \(U,V\) regions at \(\gamma-\beta=1/125\). On the far regions use the old full-content quartic bound; on the near regions use section 3 and allow both \(u,\delta\) to vary. Every width and resonance constraint is affine; every budget is convex, including the rare term, since the coefficients of the actual \(W\) in the PJ expressions are nonnegative. Thus affine interpolation of rational vertex witnesses is valid uniformly.

The [exact standard-library Python certificate](C3NoLattice175Certificate.py) enumerates the \(8,5,10,11,8,5,10,11\) vertices, selects rational widths and resonance parameters and verifies all strict margins. The old analytic minimum is \(3/175\), the minimum checked width/resonance margin \(9/875000\). With \(3\cdot10^{-6}\) safety loss, the exact maximum is
\[
 37078884167611/109375000000000 ,
\]
attained at \((22/175,1/7,1/7,103/525)\), \(u=3073/31250,\delta=21/1000\) in the near region. The strict gap to \(178/525\) is
\[
 13347497167/328125000000000\approx0.0000406781>10^{-5}.
\]
The exact checker ran successfully in independent executions by the review, energy and coordinating agents; additional agents cross-checked the second projection and exceptional-center argument. The finite arithmetic does not formalize the analytic bounds. This remains an internally audited proof candidate, not a claim of peer-reviewed publication or a proof of the conjectural endpoint.

The [compiled Lean witness certificate](C3Factorial175Certificate.lean) contains 69 finite arithmetic declarations (68 selected vertices plus the reciprocal bound); Lean 4.19.0 exited successfully. Enumeration completeness, convexity and the analytic arguments are not formalized there.
