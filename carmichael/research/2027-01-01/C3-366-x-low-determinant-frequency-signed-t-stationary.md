# Low determinant frequencies by genuine h,h'-and-t signed stationary integration

January 1, 2027. This is a restricted but uniform signed result on a common low nonzero determinant-frequency interval, beyond the exact centered zero region. It does not assume equidistribution, does not insert arithmetic masks after Poisson, and does not prove the remaining global variance.

## 1. Setup and result

Use the centered x determinant expression of C3-323/C3-355, with
\[
 A=T^{3-\delta},\ B=T^3,\ K=T^{1+4\delta/3},\ \rho=A/B,
 \quad H=A^2K/B,\quad P=HC_0,\quad 1\lesssim C_0\lesssim \rho^{-1/3},
 \quad 0\le\delta\le1/10 .
\]
The smooth label weight is supported on a,a'~A, k,k'~K, h,h'~H and both physical centers x=D/h-a, x'=D'/h'-a' positive comparable to B, with D=1+a²k, D'=1+a'²k'. The common t expression has factor H²/P=H/C0 and smooth amplitude (including hh'/H² and W(thh'/P)) of uniformly bounded normalized derivatives. Put d=a-a', z=Dh'-D'h-dhh'.

Fix a positive t dyad t~T_t with T_t≳1/(BH), T_t≲C0/H, and \(\mathfrak m=T_t BH\gtrsim1\). Fix a nonzero gap dyad |d|~J with 1≤J≲A. Let the t and d cutoffs be smooth normalized dyads (a sharp fixed t interval within the dyad is also permitted). The signed contribution from this common selected region of the centered determinant expression satisfies
\[
 \boxed{\quad
 |E_{J,\mathfrak m}|
 \ll_\epsilon X^\epsilon
  \frac{A K^2}{C_0}\sqrt{\frac{HJ}{B}}\,
          \mathfrak m^{1/2}(1+\mathfrak m J/B).
 \quad}                                                     \tag{1}
\]
For all nonzero d together, the right side is bounded by
\[
 X^\epsilon \frac{A K^2}{C_0}\sqrt{H\rho}\,
       \mathfrak m^{1/2}(1+\mathfrak m\rho).
 \tag{2}
\]
This meets the required variance scale \(X^\epsilon AKH\rho^{-1/3}\) throughout
\[
 1\lesssim \mathfrak m \lesssim
 (B/K)^{1/3}\rho^{-5/9}C_0^{2/3}.                    \tag{3}
\]
At balance this gives the entire nonzero-d low-frequency range up to \(\mathfrak m\lesssim B^{2/9}\), i.e. \(|t|\lesssim B^{2/9}/(BH)\). These frequencies are well below the nonzero rational arcs starting at |t|~1/H. The exact centered zero arc treats smaller t. The d=0 sector is not involved in this statement.

## 2. Unmasked central h,h' Poisson and uniform expansion

By swapping the labels it suffices to take d>0 and, using conjugate weights, t>0. All terms of the exact centered common-t tensor difference containing a continuous label block are rapidly negligible by integration in that block's k-variable, whose normalized phase derivative has size
\[
 t A^2K H \asymp \mathfrak m H.
\]
The frequency and d masks are independent of k and the smooth cutoffs have uniformly bounded derivatives. Thus it suffices to bound the discrete-discrete term on this region.

Poisson jointly in h,h'. Write the integer dual modes as (-j,ell), so the phase becomes
\[
 (tD-\ell)h'+(j-tD')h-tdhh'.
\]
All noncentral modes, where |j| or |ell| exceeds a sufficiently large constant times \(\mathfrak m\), sum to rapidly small error by integration by parts in h or h' and then in the other far coordinate, as needed. Indeed the normalized original phase derivatives have size O(H\mathfrak m), and the derivative of a far Fourier mode has size \(\gg H(|j|+\mathfrak m)\) or \(\gg H(|\ell|+\mathfrak m)\); the mixed derivative is O(H\mathfrak m). Thus one may restrict to O((1+\mathfrak m)^2) central dual pairs.

The exact stationary point is
\[
 h_*=\frac{D-\ell/t}{d},\qquad h'_*=\frac{j/t-D'}d,
\]
and the exact action is
\[
 F(t)=\frac{Dj+\ell D'-tDD'-\ell j/t}{d}.              \tag{4}
\]
The normalized quadratic parameter \(\Lambda=tdH^2\asymp
 \mathfrak m JH/B\) is uniformly power-large, even for J=1,
because H/B=K\rho²=T^{1-2\delta/3}.

Here is a uniform expansion including absent stationary points. In normalized h/H,h'/H coordinates, translate by the stationary point, leaving the bilinear phase \(-\Lambda u v\). For the smooth compact amplitude, extend by zero to the plane. The exact bilinear Fourier transform identity yields \(\Lambda^{-1}\) times the inverse Fourier integral of its Fourier transform, multiplied by \(e(\xi_1\xi_2/\Lambda)\) and evaluated at the translated center. Taylor-expand this multiplier to arbitrary fixed order N. Each term is \(\Lambda^{-1-r}\) times a constant times the mixed derivative of order (r,r) of the original normalized amplitude at the stationary point. The remainder is \(O_N(\Lambda^{-1-N})\) by the rapid weighted Fourier decay, uniformly in the stationary point; this follows directly by bounding the absolute Fourier integral of the Taylor remainder. The ordinary h,h' Jacobian H² therefore makes each retained term
\[
 (td)^{-1}\Lambda^{-r}\, V_r(t,h_*/H,h'_*/H)e(F(t)),
 \qquad 0\le r<N ,
\]
where V_r has bounded fixed-order derivatives in the normalized variables and t/T_t. Each term is zero unless the stationary point is on the physical compact support. Multiplying the uniform remainder by the polynomial number of labels/modes and the t length makes it negligible for N large; likewise the noncentral tails.

## 3. Count occupied modes, then exploit the exact t phase

Occupied modes necessarily have
\[
 \ell=t(D-dh_*)=th_*(x+a')\asymp\mathfrak m>0,
 \qquad j=t(D'+dh'_*)=th'_*(x'+a)\asymp\mathfrak m>0.
\]
Moreover
\[
 \frac j\ell=\frac{D'+dh'_*}{D-dh_*}
            =\frac{D'}D+O(J/B),
\]
since D,D' and D-dh_* are all comparable to BH and h_*,h'_*~H. The ratio condition has no t dependence. For each ell~\(\mathfrak m\), the admissible integer j thus lies in an interval of length \(O(\mathfrak m J/B)\). For fixed actual a,a',k,k' this bounds the union over the whole t dyad by
\[
 O\bigl(\mathfrak m(1+\mathfrak m J/B)\bigr).           \tag{5}
\]

The crucial gain comes from integration in the actual shared t variable, not from an absolute pointwise h,h' bound. By (4),
\[
 |F''(t)|=\frac{2\ell j}{dt^3}\asymp\frac{\mathfrak m^2}{JT_t^3};
\]
in normalized t/T_t units it is comparable to \(\mathfrak m BH/J\). The smooth weight of each retained term, after removing the dyadic constants \((T_t J)^{-1}\Lambda_0^{-r}\) with \(\Lambda_0=T_tJH²\), has bounded total variation in t. To see this without losing B/J, the normalized stationary coordinates h_*/H and h'_*/H are monotone in t (opposite signs). Each V_r is smooth with compact coordinate support, and the integral of the absolute derivative of either coordinate over the portion of the t dyad on which that derivative term is supported is O(1): a monotone coordinate crosses its fixed compact range at most once. The explicit t/T_t derivative costs O(1) in total variation. The factors (t/T_t)^(-1-r) are likewise bounded-variation. Smooth or sharp dyadic t cutoffs both preserve this conclusion.

The ordinary second derivative bound for a one-dimensional oscillatory integral with bounded-variation amplitude therefore gives for each occupied mode and each retained term
\[
 \ll_r \frac{T_t}{T_tJ}\Lambda_0^{-r}
      (\mathfrak m BH/J)^{-1/2}
 \ll_r (\mathfrak m BH J)^{-1/2}.
\]
There are O(AJ) ordered label pairs and O(K²) genuine k,k' pairs. Multiplying this bound by (5) and by H/C0 proves (1). The sum over dyadic J is dominated by the largest J≲A, up to a logarithm absorbed into X^epsilon, proving (2). The ratio of (2) to the required AKH rho^(-1/3) is
\[
 \frac{\sqrt{K/B}\,\rho^{-1/6}}{C_0}\,
       \mathfrak m^{1/2}(1+\mathfrak m\rho).
\]
When \(\mathfrak m\rho\le1\), this is
 \(O(\sqrt{K/B}\rho^{-2/3}/C_0)\ll1\).
When \(\mathfrak m\rho\ge1\), it is at most a constant if
 \(\mathfrak m^3\le (B/K)\rho^{-5/3} C_0^2\).
This proves (3), with all the actual weights and centered selection retained.

No assertion is made on other t intervals or arbitrary masks on j,ell or k. In particular this is a partial low-frequency signed estimate, not a global bound on the x variance.



Independent mathematical cross-checks by two reviewers verified the exact bilinear expansion, bounded variation, occupied mode count and signed t-stationary integration. This archival version includes only the reviewed first three sections.
