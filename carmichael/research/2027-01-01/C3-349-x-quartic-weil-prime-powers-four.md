# Bounded-prime-power extension of the quartic narrow-arc estimate

January 1, 2027. This extends the reviewed squarefree quartic-Weil good-arc estimate to denominators whose prime-power exponents are at most four. It uses an average over the short \(a\)-completion dual variable rather than claiming a uniform square-root estimate at singular prime powers. All arc widths and other scope restrictions of the preceding theorem remain.

## 1. The local complete sum

Retain the notation and exact modular calculation of the quartic-Weil narrow rational arcs note. We now allow \(q\lesssim H\), \(q\gtrsim H/C_0\), \((q,6)=1\), with every prime-power exponent \(\nu_p\le4\), not necessarily squarefree. The coprimalities \((p,q)=1\) for the rational numerator and \((dkk',q)=1\) for the outer variables are unchanged. At each prime power \(\mathfrak p^\nu\|q\), the complete h,h' sum remains exact (unique residue h since the coefficient p d is a unit). What remains is a complete additive sum
\[
 S_{\mathfrak p^\nu}(u)=
 \sum_{a\bmod\mathfrak p^\nu}e_{\mathfrak p^\nu}(F_0(a)+u a),
\]
up to a CRT unit multiplying the polynomial. Here \(F_0\) is degree four with \(\mathfrak p\)-unit leading coefficient. The other two dual variables are fixed and may be arbitrary. We write \(F_u=F_0+u a\), and use \(\mathfrak p\ge5\) throughout.

For \(\nu=1\), the usual degree-four Weil estimate gives \(|S|\le3\mathfrak p^{1/2}\).

For \(\nu=2\), write \(a=a_0+\mathfrak p b\) with \(a_0,b\bmod\mathfrak p\). Taylor expansion gives
\[
 F_u(a)\equiv F_u(a_0)+\mathfrak p F_u'(a_0)b\pmod{\mathfrak p^2}.
\]
The b-sum vanishes except at roots of \(F_u'\bmod\mathfrak p\), and then has magnitude \(\mathfrak p\). The derivative has degree three and unit leading coefficient, so
\[
 |S_{\mathfrak p^2}(u)|\le3\mathfrak p.
\]
No nonsingularity of these roots is needed for this exponent.

For \(\nu=3\), choose \(a_0\bmod\mathfrak p\), \(b=b_0+\mathfrak p b_1\bmod\mathfrak p^2\). Taylor expansion modulo \(\mathfrak p^3\) is
\[
 F_u(a_0+\mathfrak p b)=
 F_u(a_0)+\mathfrak p F_u'(a_0)b
             +\tfrac12\mathfrak p^2 F_u''(a_0)b^2.
\]
The b1 sum forces \(F_u'(a_0)\equiv0\pmod{\mathfrak p}\), then contributes \(\mathfrak p\) times the quadratic additive sum in b0, with linear coefficient \(F_u'(a_0)/\mathfrak p\) and quadratic coefficient \(F_0''(a_0)/2\) modulo \(\mathfrak p\). At a nonsingular root the Gauss sum has magnitude \(\sqrt{\mathfrak p}\). At a singular root it vanishes unless \(F_u'(a_0)\equiv0\pmod{\mathfrak p^2}\), in which case its magnitude is \(\mathfrak p\). There are at most two singular candidate residues a0, because \(F_0''\) is a quadratic polynomial with unit leading coefficient (\(\mathfrak p\ge5\)). For each of these fixed representatives a0, the latter exceptional condition specifies the single residue \(u\equiv-F_0'(a_0)\pmod{\mathfrak p^2}\). Consequently
\[
 |S_{\mathfrak p^3}(u)|\ll \mathfrak p^{3/2}
      \bigl(1+\mathfrak p^{1/2}{\bf1}_{u\in\mathcal B_{\mathfrak p}}\bigr),
 \qquad |\mathcal B_{\mathfrak p}|\le2
\]
where the indicated bad classes are modulo \(\mathfrak p^2\).

For \(\nu=4\), split \(a=a_0+\mathfrak p^2 b\) with both variables modulo \(\mathfrak p^2\). Exact summation in b leaves \(\mathfrak p^2\) times an oscillatory sum over \(F_u'(a_0)\equiv0\pmod{\mathfrak p^2}\). A simple root modulo \(\mathfrak p\) has one lift; a singular root has either no lift or \(\mathfrak p\) lifts, with the latter occurring only on one residue \(u\equiv-F_0'(a_0)\pmod{\mathfrak p^2}\) for its fixed representative. Again there are at most two such candidate residues, so
\[
 |S_{\mathfrak p^4}(u)|\ll \mathfrak p^2
      \bigl(1+\mathfrak p{\bf1}_{u\in\mathcal B_{\mathfrak p}}\bigr),
 \qquad |\mathcal B_{\mathfrak p}|\le2.
\]
These conclusions are unchanged by the local CRT unit multipliers, since they merely permute the u residues.

## 2. Average over the genuine completion frequency

Combining local bounds gives
\[
 |S_q(u)|\ll_\epsilon X^\epsilon q^{1/2}
   \prod_{\mathfrak p\mid q_3q_4}
    \bigl(1+w_{\mathfrak p}{\bf1}_{u\bmod\mathfrak p^2\in\mathcal B_{\mathfrak p}}\bigr),
\]
where q3,q4 denote the radicals of the exponent-three and exponent-four parts, respectively, and
\(w_{\mathfrak p}=\mathfrak p^{1/2}\) or \(\mathfrak p\) respectively. Fixed local constants and divisor factors are absorbed by \(X^\epsilon\).

For any interval of u-length \(L\ge1\), expand the product. For each squarefree divisor d of \(q_3q_4\), the intersection of its bad conditions consists of at most \(2^{\omega(d)}\) residues modulo \(d^2\). Thus the count in this interval is \(O(2^{\omega(d)}(1+L/d^2))\). With \(w(d)=\prod_{\mathfrak p\mid d}w_{\mathfrak p}\), we have \(w(d)/d^2\le1\) and \(w(d)\le q^{1/4}\) for every such d. Summing divisor-many d yields the uniform estimate
\[
 \boxed{\displaystyle
 \sum_{u\in I}|S_q(u)|\ll_\epsilon X^\epsilon q^{1/2}(L+q^{1/4}).}
 \tag{1}
\]
The exceptional classes may depend arbitrarily on the other two fixed completion frequencies and the outer labels; the estimate is uniform in them.

The length of the a-completion frequency is \(L_a=q/A\). On the selected rational arcs \(q\gtrsim H/C_0\),
\[
 \frac{q^{1/4}}{L_a}=\frac{A}{q^{3/4}}
       \ll \frac{A C_0^{3/4}}{H^{3/4}}
       \ll T^{-\delta/4}\lesssim1
\]
using \(H=A^2K/B\), \(C_0\lesssim\rho^{-1/3}\), and the named adjacent scales. Also \(q/A\gg1\). Thus (1) costs only the square-root scale *on average over the actual u-completion length*. It is not a uniform pointwise Weil claim at singular prime powers.

## 3. Same narrow-arc contribution bound

Smooth completion as in the preceding quartic-Weil note gives common prefactor \(A H^2/q^3\) multiplying the sum over u,v,w. Exact completion of h,h' contributes q, and the normalized smooth Fourier transform satisfies rapid product decay in \(Au/q,Hv/q,Hw/q\). Apply (1) on successively enlarged u-intervals of scale \(q/A\) with the rapid decay weights. Summing v,w costs only \(O((1+q/H)^2)\) as before. The complete sum therefore still obeys
\[
 O_\epsilon(X^\epsilon H^2 q^{-1/2}),
\]
by exactly the preceding normalization.

All subsequent integration and denominator-dyad estimates of the narrow-arc theorem remain unchanged. With the width \(\eta_0/(BH^2)\) and \(\eta_0\le\rho^{2/3}\), the selected signed discrete sector is bounded by \(O_\epsilon(X^\epsilon \eta_0 A K^2 H^{3/2}/B)\), which is endpoint-compatible. At balance the width factor may be one.

This extends the set of admissible denominators while keeping the same outer unit masks and smooth residual widths. It makes no assertion about denominators having prime-power exponent at least five, nonunit leading coefficient, the primes 2 or 3, wider arcs, or generic minor arcs. It does not prove the full centered x variance.

Two independent internal mathematical cross-checks passed. Average over the actual completion frequency is necessary; no arbitrary prime-power or nonunit-leading extension is asserted.
