# Dot-C3-26 — An explicit regular candidate family and an actual-relaxation amplifier obstruction

2026-12-30. The construction and finite-dyadic-band moment argument below passed independent internal review. They strengthen the framework-specific obstruction of C3-22. They are **not** a lower bound on actual Carmichael numbers, and do not exclude a new signed or collision-energy method.

## 1. An explicit regular family at the critical scale

Use \(X=T^{169}\), \(A=T^{18}, K=T^{15}, H=T^{26}, C=T^{27}, B=T^{25}, M=T^{33}\), up to fixed dyadic comparability constants. Take odd \(l\asymp T^{15/2}\), set \(k=l^2\), and choose positive odd \(g\asymp T^{1/2},w\asymp T\) coprime to \(l\). Impose
\[
al\equiv-1\bmod g,\qquad al\equiv3\bmod4,\qquad (a,lw)=1,
\]
with \(a\asymp A\). Put
\[
h=g(al-1)/2,\quad t=1+a^2l^2,\quad s=(wh-a)/2.
\]
Then \(h\) is an odd integer of size \(H\), and \(t\equiv2\bmod h\), since \(g\mid al+1\). Thus \(h\mid ts+a\), with \((t,h)=1\). Further \(m=ak-h\) is positive even of size \(M\). The congruence candidates have the reconstructed \(q=(ts+a)/h-as\asymp BC>0\) and \(\Delta=s^2-4q>0\), with positive real roots of sizes \(B,C\); this follows from \(t/h\asymp B\), \(s\asymp C\), and \(a=o(B)\), \(B=o(C)\). Constants can be chosen in narrow ranges inside the dyadic boxes. In addition \((a,h)=(k,h)=(a,k)=(a,s)=(h,s)=1\) from the displayed conditions. The relations modulo \(a\) and \(s\) then give \((a,q)=(s,q)=1\), and also \((a,q+as)=(s,q+as)=1\).

Set \(d=g/2,j=w/2\) for the following rational polynomial identity:
\[
\Delta(a)=j^2d^2(la-1)^2+3ajd(la-1)-7a^2/4
-4j(1+a^2l^2)+2a(al+1)/d.
\tag{1}
\]
Indeed substitute \(s=jh-a/2\) and \((ta/2-a)/h=a(al+1)/(2d)\) into \(s^2-4q\). This is quadratic in \(a\). Its leading coefficient as a polynomial in \(l\) is
\[
(j^2d^2-4j)l^2+(3jd+2/d)l-7/4.
\]
The discriminant in \(a\), viewed as a polynomial in \(l\), has quadratic coefficient \(32j^2(jd^2-2)\); if this vanishes modulo a prime \(p\ge11\) not dividing \(g,w\), the linear coefficient is \(48j^2d\ne0\). Consequently at most five residues of \(l\bmod p\) must be excluded to make \(l\) a unit and the quadratic (1) nondegenerate with nonzero leading coefficient and discriminant.

In particular for any fixed \(\epsilon,\delta>0\), any squarefree probe product \(L\le T^{17.5-\epsilon}\) with primes \(\ge T^\delta\), and any prescribed signs at those primes, one can choose \(g,w\) and an admissible \(l\) avoiding all of their finitely many bad residues (the number of primes is bounded in terms of \(\delta\)). At each prime, the nondegenerate quadratic has both Legendre signs on at least \((p-3)/2\) residues of \(a\). Omitting \(a\equiv l^{-1}\) for which \(p\mid h\) removes at most one residue, so both signs remain possible for \(G=h^2\Delta\). By CRT, the corresponding progression for \(a\) has modulus at most \(4gL\ll T^{18-\epsilon}\). In the chosen positive \(a\)-interval, Möbius inversion enforces \((a,lw)=1\): its density is \(T^{-o(1)}\), with absolute error \(T^{o(1)}\). The CRT modulus is coprime to \(lw\). Hence a candidate exists for every such prescribed pattern. This is a statement about the **relaxed** positive-discriminant family only; the real roots need not be integers.

## 2. One regular family good for many probes

For the following moment statement let the odd primes available for probes lie in a bounded number of dyadic bands, each with lower end at least \(T^\delta\) for fixed \(\delta>0\). Only primes at most \(R=T^{13/2}\) are needed at the cutoff below. One can arrange \(g,w\) coprime to all such primes without changing the box constants: choose each as a product of two primes, with complementary exponents in disjoint ranges inside \((0,1/2)\) and \((0,1)\), respectively. Each of the bounded number of bands excludes \(O(1/\log T)\) of the possible exponent interval (allow constant-factor padding). Choose complementary exponents outside these bands, then use the prime number theorem in fixed narrow relative intervals to obtain the required products. For example the exponents for \(g\) can be in \([.10,.15]\) and \([.35,.40]\), for \(w\) in \([.20,.30]\) and \([.70,.80]\). They are coprime and have the desired sizes.

Among an interval of length \(\asymp T^{7.5}\), an odd \(l\) can be chosen coprime to \(gw\) and avoiding all the at most five bad residues at every relevant probe prime: the fraction excluded is
\[
O\!\left(\sum_p1/p+\#\{p\}/T^{7.5}\right)=o(1),
\]
because there are only boundedly many bands, their lower ends are positive powers of \(T\), and the total number of primes is at most \(O(T^{6.5})\). Fix these \(l,g,w\). Let \(\mathcal A\) be the permitted \(a\)'s in their fixed narrow interval, in the progression modulo \(4g\) and coprime to \(lw\). The unfiltered progression length is \(N_0\asymp T^{17.5}\), and
\[
|\mathcal A|=N_0\prod_{p\mid lw}(1-1/p)+T^{o(1)}\ge N_0T^{-o(1)}.
\]

For every probe \(p\) define the exact sign variable
\(x_p(a)=\chi_p(\Delta(a))1_{al\not\equiv1\bmod p}\).
This equals \(\chi_p(G)\), including the zero caused by a probe dividing \(h\). A nondegenerate monic-up-to-unit quadratic has complete twisted character sums \(O(\sqrt p)\) uniformly in additive frequency by Weil; deletion of the single additional residue leaves this bound intact. The local mean has absolute value at most \(2/p\), and the probability of zero is at most \(3/p\).

For any product \(F=\prod_{p\mid q}x_p^{e_p}\) with positive exponents, split its radical modulus \(q\) into \(q_o\) (odd exponents) and \(q_e\) (even exponents). Each even factor equals 1 minus the indicators of at most three zero residues. Expanding them produces at most \(4^{\omega(q_e)}\) progressions. Möbius inversion for \((a,lw)=1\) adds \(\tau(lw)\) terms. Each resulting progression step is coprime to \(q_o\), by construction; completing the remaining odd product modulo \(q_o\) gives discrepancy \(O(T^{o(1)}\sqrt{q_o})\) per progression, with the bounded-degree local Weil constants and logarithmic completion costs absorbed in \(T^{o(1)}\). Summing main terms by CRT yields the independent local expectation. Dividing by \(|\mathcal A|\) gives
\[
\left|\mathbb E_{\mathcal A} F-\mathbb E_{\mathrm{model}}F\right|
\le T^{o(1)}\sqrt q/N_0.
\tag{2}
\]
The independent model uses the exact ternary distribution of each \(x_p\), not assumed fair independent signs for the arithmetic family.

## 3. Consequence for the independent-triangle amplifier budget

Let \(f(x)=\sum_m c_m\prod_{p\mid m}x_p\) be multilinear with \(f(1)=1\); assume only that \(f\) is nonnegative on the whole relaxed candidate set of the given box, so in particular on the family in Section 1. This is weaker than full-cube positivity. Put \(B_0=\sum_{m>1}m|c_m|\), \(S=\sum_{m>1}|c_m|/m\), and consider the individual-modulus triangle estimate budget
\[
W(c_1^++S)+V B_0,\qquad W=T^{60},\quad V=T^{54}.
\tag{3}
\]
The \(S\) term charges the absolute local zero-mode term \(W/m\), and \(c_1^+=\max(c_1,0)\) is the legitimate charge when only a raw-count upper bound is available. All coefficients are real and the prime-support assumptions of Section 2 hold.

Suppose (3) were \(\le T^{58-\lambda}\) for a fixed \(0<\lambda<1\). Then \(B_0\le T^{4-\lambda}\) and \(c_1^++S\le T^{-2-\lambda}\). Truncate the moduli at \(R=T^{6.5}\) and add \(\delta_0=B_0/R\), defining \(g_f=\sum_{m\le R} c_m\prod x_p+\delta_0\). Its nonnegativity on the family and \(g_f(1)\ge1\) follow from the absolute tail bound. Denote its coefficients by \(b_m\), its weighted cost by \(B_b=\sum m|b_m|\), and \(\ell_2^2=\sum |b_m|^2\).
The first-moment formula (2) and the local mean bound show, using nonnegativity, that a possibly negative \(b_1=c_1+\delta_0\) satisfies
\[
|b_1|\le T^{-2-\lambda+o(1)}.
\]
Here the first moment error is at most \(T^{o(1)}(B_0+|b_1|)/N_0\), which can be absorbed; the model mean of the nonconstant coefficients has absolute value at most \(T^{o(1)}S\).
Thus \(B_b\ll T^{4-\lambda}+1\). Normalization and the weighted tail argument of C3-22 give \(\ell_2\gg B_b^{-1/2}\). Also \(A_1=\sum\sqrt m|b_m|\ll B_b\ell_2\), by splitting at \((B_b/\ell_2)^{2/3}\) as in C3-22.

The error in the \(j\)-th moment comparison, for \(j=1,2,3\), is at most \(T^{o(1)} A_1^j/N_0\), by (2) and \(\sqrt q\le\prod_i\sqrt{m_i}\); hence it is \(O(T^{-5.5+o(1)}\ell_2^j)\) or smaller.

For the independent model, center and normalize \(y_p=(x_p-\mu_p)/\sigma_p\). We have \(\sigma_p^2=1-O(1/p)\) and \(|y_p|\le2\). Each change-of-coefficient matrix from \((1,x_p)\) to \((1,y_p)\), and its inverse, has norm \(1+O(1/p)\); their tensor product has norm \(T^{o(1)}\) because of the bounded-dyadic-band condition. Thus the model \(L^2\) norm is between \(T^{\pm o(1)}\ell_2\). For the centered one-coordinate variables a sufficiently small fixed noise factor, e.g. \(1/10\), maps \(L^2\) to \(L^4\) contractively (expand the fourth power and use \(|\mathbb E y^3|\le2,\ \mathbb E y^4\le4\)). Tensorize by Minkowski; the polynomial degree is \(O(\log T/\log\log T)\), so the model fourth norm is at most \(T^{o(1)}\ell_2\).

The first three empirical moments therefore satisfy
\(\mathbb E_{\mathcal A}g_f^2\ge T^{-o(1)}\ell_2^2\) and
\(\mathbb E_{\mathcal A}g_f^3\le T^{o(1)}\ell_2^3\).
Empirical nonnegativity and Cauchy imply
\[
(\mathbb E_{\mathcal A}g_f^2)^2\le
(\mathbb E_{\mathcal A}g_f)(\mathbb E_{\mathcal A}g_f^3),
\]
thus
\[
\mathbb E_{\mathcal A}g_f\ge T^{-o(1)}\ell_2
\gg T^{-2+\lambda/2-o(1)}.
\]
On the other hand its first moment is at most
\[
c_1^++\delta_0+T^{o(1)}S+T^{o(1)}A_1/N_0
\le T^{-2-\lambda+o(1)},
\]
a contradiction.

This proves that even requiring nonnegativity only on the entire actual **relaxation** (rather than the full Boolean cube) cannot improve the particular per-modulus triangle-and-mean budget (3) by a power at this box, for the stated probe bands. It does not apply automatically to a legally smaller candidate set, a coefficient family depending on the other parameters, or an estimate exploiting signed cancellation rather than budget (3). Arbitrary heterogeneous or very small probe primes are not asserted in this note.
