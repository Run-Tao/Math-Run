# Small squarefree kernel of the diagonal product

A complementary restricted sector of the near-Korselt signed mixed B-process. Unlike the small cubic resolvent kernel, this concerns \(\operatorname{sf}(P_h)\) alone; it imposes no field-discriminant or irreducibility hypothesis.

## 1. Setup

Use \(P=abc,\ Q=ab+bc+ca,\ S=a+b+c,\ e=kP-mQ-S\), and positive integers \(h_a=ka-m,h_b=kb-m,h_c=kc-m\). We assume the hard adjacent boxes
\[
 A=T^{3-\delta},\quad B\asymp C=T^3,\quad K=T^{1+4\delta/3},\quad J=T^{3+\delta/2},\quad M\asymp KA
\]
and the stationary truncated residual range \(|e|\le E_*\ll B^2T^{1/2}\ll mB\). As proved in the companion resolvent note,
\[
 H=h_a+h_b+h_c\asymp KB,\quad
 h_a\asymp KA^2/B,\ h_b,h_c\asymp KB,\quad
 P_h=h_ah_bh_c\asymp {\cal P}=K^3A^2B .
\]
Write \(R=KB\). We count distinct \(h_i\); repeated-coordinate tuples have separate audited estimates.

For any fixed \(k,h_i\), the congruence \(m\equiv-h_a\pmod k\) and
\[
 k^2 e=P_h-(m^2+k)H-2m^3-3mk
\]
give \(O(1)\) choices of \(m\) in the near shell, because the derivative of \(e\) has magnitude \(\gg mB/k\) throughout the hard \(m\)-interval. Therefore, once \(k,h_i\) are fixed, reconstruction of \(a,b,c,m\) has constant multiplicity.

The following bound is uniform in the truncated residual shell:
\[
 \boxed{
 M_{\operatorname{sf}(P_h)\le D_0}(E_*)
 \ll_\varepsilon
 \frac{X^\varepsilon {\cal P}^{1/2}D_0^{1/2}}
      {K\min(K,R^{1/5})}
 }\tag{1}
\]
where \(M\) is the \(1/k\)-weighted count of near-Korselt tuples. We prove this without a coprimality assumption.

## 2. Squarefree support decomposition

Let \(t=\gcd(k,m)\), \(k'=k/t\), \(m'=m/t\), \(h_i'=h_i/t\). Then \(h_i'\equiv-m'\pmod{k'}\) and all \(h_i'\) are units modulo \(k'\). Write \(t_0=\operatorname{sf}(t)\), the squarefree *kernel* (the product of primes occurring to an odd exponent, not the radical). Let \(d=\operatorname{sf}(P_h)\le D_0\). The squarefree kernel \(d'\) of \(h_a'h_b'h_c'\) satisfies
\[
 d'=\operatorname{sf}(dt_0)=w d_1,\quad
 w\mid t_0,\quad (d_1,t_0)=1,\qquad
 d=d_1(t_0/w).
\]
In particular \(d_1\le D_0 w/t_0\).

Partition the prime supports of the squarefree parts of each \(h_i'\) by which coordinates contain the prime. There are seven nonempty support types. Let \(g\) be the factor supported on all three coordinates, \(s_i\) the factor supported just on coordinate \(i\), and \(v_i\) the factor supported on the two coordinates different from \(i\). These seven factors are pairwise coprime and squarefree. For positive integers \(r_i\) this gives
\[
 h_i'=g s_i r_i^2 v_jv_l\quad (\{i,j,l\}=\{a,b,c\}),\qquad
 g s_as_bs_c=d'.
\]
Therefore the primes of \(w\) partition among \(g,s_a,s_b,s_c\). Enumerate the divisor-many possibilities
\[
 g=c_g G,\quad s_i=c_i S_i,\quad
 c_g c_a c_b c_c=w.
\]
The fixed factors \(c_g,c_i\) depend on this partition, and the remaining positive integers obey
\[
 G S_a S_b S_c=d_1\le D_0 w/t_0.
\]
We may drop all coprimality and squarefree support restrictions on the remaining variables when counting upper bounds. We retain only the original occupied boxes, distinctness and unit conditions at any recovered modulus.

Use dyadic boxes for \(G,S_i,r_i,v_i\), with their sizes denoted by the same symbols for notational convenience within the following box estimates. The absolute product of the ten interval lengths is
\[
 G (S_aS_bS_c)(r_ar_br_c)(v_av_bv_c).
\]
On an occupied box,
\[
 {\cal P}/t^3\asymp c_g^2 w G^3(S_aS_bS_c)(r_ar_br_c)^2(v_av_bv_c)^2.
\]
Consequently the product of interval lengths is bounded by
\[
 \ll
 \frac{({\cal P}/t^3)^{1/2}\sqrt{G S_aS_bS_c}}
      {c_g \sqrt w\,G}
 \ll
 \frac{{\cal P}^{1/2}D_0^{1/2}}
      {t^{3/2}\sqrt{t_0}\,c_g G}. \tag{2}
\]
All dyadic scales are at least a fixed positive constant since the variables are positive integers. There are \(O((\log X)^{10})\) boxes.

## 3. Opposite-pair congruence forces the modulus

For each dyadic box choose a largest-length variable among the nine variables \(r_i,S_i,v_i\), and denote its length by \(L\) and its index by \(i\). Since \(\max h_i'\asymp R/t\) and \(c_g c_i\le w\),
\[
 R/t\ll wG L^5,\qquad L\gg (R/(twG))^{1/5}.
\]
Put \(u_i=s_i r_i^2=c_i S_i r_i^2\). On admissible tuples,
\[
 h_i'/h_j'=u_i v_j/(u_jv_i)
\]
as rational numbers, and all factors here are units modulo \(k'\). Thus \(u_a/v_a,u_b/v_b,u_c/v_c\) are equal modulo \(k'\).

Fix all variables except the chosen one of length \(L\). Let \(j,l\) be the two indices different from \(i\). Because the \(h_i\) are distinct, the fixed integer
\[
 D_{jl}=u_jv_l-u_lv_j
\]
is nonzero. It is independent of the chosen variable, even when that variable is \(v_i\). Congruence of the two opposite ratios forces \(k'\mid D_{jl}\). Thus there are \(O(X^\varepsilon)\) candidate moduli \(k'\). If the fixed opposite integer vanishes then no distinct tuple belongs to this choice of other variables, so that choice is discarded.

For each candidate modulus \(k'\asymp K/t\), the additional equality \(u_i/v_i\equiv u_j/v_j\) specifies a unit residue for the chosen variable if it is \(S_i\) or \(v_i\), and specifies its square as a unit residue if it is \(r_i\). This remains valid even for composite, even or nonsquarefree moduli: coefficients are units in every admissible tuple. A unit quadratic congruence modulo \(k'\) has at most \(4\cdot 2^{\omega(k')}\) roots (elementary prime-power count and CRT). Thus the number of choices in the interval of length \(L\) is
\[
 O(X^\varepsilon(1+L/k')).
\]
Since \(k=tk'\), this counts \(k\) as well. The product interval bound (2) is thereby improved by \(1/\min(L,K/t)\), absorbing constants and divisor factors in \(X^\varepsilon\).

For \(G\ge1,\ c_g\ge1\), \(w\le t_0\le t\), we have
\[
 c_gG\min\big(K/t,(R/(twG))^{1/5}\big)
 \gg \min\big(K/t,(R/t^2)^{1/5}\big).
\]
Therefore, summing dyadic boxes and partitions of \(w\), the fixed-\(t\) unweighted count of \((k,h_a,h_b,h_c)\) is at most
\[
 \ll_\varepsilon
 \frac{X^\varepsilon{\cal P}^{1/2}D_0^{1/2}}
      {t^{3/2}\sqrt{t_0}}
 \max\left(\frac tK,\frac{t^{2/5}}{R^{1/5}}\right). \tag{3}
\]
The case \(k'=1\) is included with trivial congruence and \(\min(L,k')=1\).

## 4. Unconditional sum and signed application

Sum (3) over \(t\le2K\). The first contribution is at most
\[
 \frac1K\sum_{t\le2K}\frac1{\sqrt{t}\sqrt{\operatorname{sf}(t)}}
 \ll \frac{(\log X)^2}{K},
\]
because writing \(t=t_0 f^2\) transforms the summand to \(1/(t_0 f)\). The second contribution is at most
\[
 R^{-1/5}\sum_{t\ge1}t^{-11/10}\operatorname{sf}(t)^{-1/2}
 \ll R^{-1/5}.
\]
The \(O(1)\) recovery of \(m,a,b,c\) and the \(1/k\ll1/K\) weight prove (1).

The signed stationary prefactor is \(J_0K/J\), endpoint square weights are \(b_0^2\), and shell widths enlarge by \(W/b_0\) with rapid decay in \(W\). Since (1) does not depend on the residual width within the truncated range, summing these dyadic and endpoint parameters yields the signed bound
\[
 \ll_\varepsilon
 \frac{X^\varepsilon{\cal P}^{1/2}D_0^{1/2}}
      {\min(K,R^{1/5})}.
\]
At the hard adjacent ray \(R=T^{4+4\delta/3}\), \(\min(K,R^{1/5})=R^{1/5}\), while \({\cal P}^{1/2}=T^{6+\delta}\). The signed exponent is
\[
 T^{26/5+11\delta/15}D_0^{1/2}.
\]
In particular
\[
 D_0\le T^{18/5-22\delta/15-\eta}
\]
for fixed \(\eta>0\) gives a strict saving below \(T^7\). The polynomially negligible large-shell tails are controlled exactly as in the established signed transfer.

This is a genuinely nonvacuous restriction on the squarefree kernel of the diagonal product (and not on the exhibited-order discriminant). The argument uses neither primality nor an unproved average of character sums. It does not estimate the generic large-kernel sector.


Independent mathematical audit: FULL PASS of the squarefree support decomposition, opposite-pair modulus recovery, longest-coordinate unit congruence, unconditional common-content sum, and signed transfer. External human peer review pending. The generic large diagonal-product kernel remains open.
