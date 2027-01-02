# Exact reduced-Farey four-frequency diagonal for the product-y combs

January 1, 2027. This counts the exact zero total frequency in the product-root comb fourth moment, including four distinct reduced rational frequencies, without assuming uniform coefficients or an independence model. It also bounds the mixed zero-frequency term for separated factor ranges. It is not an estimate for nonzero near-frequency differences on the actual short interval.

Let \(T\ge1\) be the Fourier dyad in the product-y notation, with \(j\asymp TK,\ b\asymp K\) positive integers on fixed compact comparability ranges. All parameters have polynomial height in the enclosing \(X\). For an arbitrary family of complex coefficients \(|c_{j,b}|\ll X^\epsilon/K\), put
\[
 D(x)=\sum_{j,b}c_{j,b}\,e(xb/j).
\]
For a fixed coefficient family this is periodic with any common integer multiple of the present \(j\)'s. We prove
\[
 \frac1{\mathcal P}\int_0^{\mathcal P}|D(x)|^4\,dx
 \ll_\epsilon X^\epsilon T^2,\qquad
 \frac1{\mathcal P}\int_0^{\mathcal P}|D_1(x)D_2(x)|^2\,dx
 \ll_\epsilon X^\epsilon T^2. \tag{1}
\]
The latter holds for any two combs in these ranges, in particular the genuine separated bands of the product-y mixed moment. The period may be enormous, and no claim is made for an interval shorter than a complete common period.

## 1. Reduced dyad counting

Group \(b/j=u/q\) in lowest positive terms. A dyad \(u\asymp U\), \(q\asymp J=TU\) has \(1\le U\lesssim K\). Each reduced fraction occurs from at most \(O(K/U)\) choices of the common multiplier, hence its aggregate coefficient has absolute value \(O(X^\epsilon/U)\). There are only logarithmically many dyads. We show that for any chosen such dyad the number of ordered reduced quadruples satisfying
\[
 \frac{u_1}{q_1}+\frac{u_2}{q_2}
 =\frac{u_3}{q_3}+\frac{u_4}{q_4}
\]
is \(O_\epsilon(X^\epsilon J^2U^2)\). The ranges may overlap and no distinctness assumption is imposed.

For an ordered pair on one side, write \(q_1=g a,\ q_2=g b,\ (a,b)=1\) and set
\[
 N_*=u_1b+u_2a,\qquad e=(N_*,g).
\]
The coprimality of each reduced input gives \((N_*,ab)=1\), hence also \((e,ab)=1\). If the sum in lowest terms is \(N/Q\), the exact equations are
\[
 N_*=eN,\quad Q=(g/e)ab.
\]
Dyad \(a,b\asymp L\) (their scales are comparable since \(q_1,q_2\asymp J\)), \(g\asymp J/L\), and \(e\asymp E\). In particular \(1\lesssim L\lesssim J\), \(1\lesssim E\lesssim J/L\).

Fix a reduced sum \(N/Q\). All \(a,b,w=g/e\) are positive factors of \(Q=wab\), and thus have \(O_\epsilon(X^\epsilon)\) possibilities; \(Q\) remains of polynomial height. For each fixed such triple at most \(O(E)\) choices of \(e\) are possible in its dyad. Once these are fixed, the primitive linear equation \(u_1b+u_2a=eN\) has at most \(O(1+U/L)\) solutions in the numerator intervals: one may fix the residue \(u_1\bmod a\) and then \(u_2\) is determined. Consequently the multiplicity \(R_{L,E}(N/Q)\) in this class satisfies
\[
 \sup_{N/Q} R_{L,E}(N/Q)\ll_\epsilon X^\epsilon E(1+U/L).
\]
The total population of pairs in this class is at most
\[
 \ll_\epsilon X^\epsilon (J/L)L^2 U(1+U/E).
\]
Indeed choose \(g\), \(a,b\), then a divisor \(e\mid g\) in the indicated dyad (subpower choices). For every \(u_1\) in its interval, \(u_2\) has one residue modulo \(e\), since \((e,a)=1\); hence \(O(1+U/E)\) choices. Dropping any remaining primitive masks here only enlarges the count.

Multiply these two estimates:
\[
 \sum_{N/Q}R_{L,E}(N/Q)^2
 \ll_\epsilon X^\epsilon J L U(E+U)(1+U/L)
 \ll_\epsilon X^\epsilon J^2 U^2.
\]
For the final inequality the \(E\)-term uses \(E\lesssim J/L\), \(L\gtrsim1\), \(U\gtrsim1\); the \(U\)-term uses \(L+U\lesssim J\) since \(J=TU,\ T\ge1\). Summing \(R_{L,E}\) over its logarithmically many dyads and applying Cauchy proves the asserted quadruple count. The same proof permits fixed wider comparability constants.

## 2. Actual coefficients and mixed diagonal

For each reduced dyad, complete-period orthogonality gives the fourth power of its normalized \(L^4\) norm by summing the exact equalities just counted, with the four coefficients. Taking absolute values and using their \(O(X^\epsilon/U)\) bound yields
\[
 \frac1{\mathcal P}\int_0^\mathcal P |D_U(x)|^4 dx
 \ll_\epsilon X^\epsilon J^2U^2/U^4
 \ll_\epsilon X^\epsilon T^2.
\]
Minkowski's inequality in normalized \(L^4\) over the same common period sums the reduced dyads. The mixed assertion follows by Cauchy in the integral. These bounds hold with nonconstant complex coefficients throughout.

More directly, if \(c_{j,b}=c_{j,b}(x)\) are the actual slowly varying smooth stationary coefficients at physical \(x\asymp T^2Y\) with the same uniform size, the \emph{exact} equal-frequency part of the expansion of \(|D_1(x)D_2(x)|^2\) is \(O_\epsilon(X^\epsilon T^2)\) at every frozen \(x\). This follows from the same complete-period argument, applying it to the frozen coefficient family and even to its absolute values. Therefore integrating that exact diagonal over the physical interval costs at most \(O_\epsilon(X^\epsilon(T^2Y)T^2)\), which is exactly the diagonal budget of the product-y mixed variance. No approximation of the coefficients by independent weights is made, and the result includes all exact repeated or four-distinct rational frequencies.

## 3. Limitation

The actual normalized root-comb mixed fourth moment requires the same bound for the whole physical interval. The nonzero near-frequency differences are not controlled by complete-period orthogonality. In particular the common period \(\mathcal P\) may exceed the physical interval by exponentially large factors. This lemma cannot by itself handle the near-diagonal strip of finite-interval frequencies, even after enforcing separated root bands. Its point is that exact resonant frequencies of the product-y comb carry only the diagonal-scale mass; any remaining obstruction must involve genuinely nonzero total frequency.

Independent mathematical cross-check passed the actual gcd and cancellation divisors, pair multiplicity and energy, coefficient weights, dyadic summation and complete-period limitation.
