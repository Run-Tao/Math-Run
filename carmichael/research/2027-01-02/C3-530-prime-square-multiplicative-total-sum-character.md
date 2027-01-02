# Prime-square total-sum ordinary multiplicative character chart

Jan 2. This is an exact positive enlargement of the physical graph, and two natural complete energy estimates. There is no physical high-digit transfer or new global exponent.

## 1. Chart and exact character weights

Let (p>3) be prime, (a,b,c) positive, (p=a+b+c), (L=a+b), (R=a^2+ab+b^2), (P=ab+bc+ca=pL-R). Let (h=ak-m) and (N=p(ka^2+1)-ka^3). The true identity is (hP=N) (indeed (kabc=mP+p)). Assume (a,b,h,k<p), (R) a unit modulo (p). At the cap (X=Z^{99}) the ranges (A=Z^{13}, B=Z^{15}, H=Z^{16}, K=Z^5, p\asymp Z^{17}) satisfy these assumptions; the exceptional physical (p\mid R) is impossible because then (p\mid k), using gcd(P,abc)=1 and (kabc=mP+p).

Set (c_a=a^{-3}\bmod p), and define residues modulo (p^2)
\[
\kappa_{a,k}=k-pc_a,\qquad \eta_{a,b}=a^{-3}R+p a^{-4}b^2.
\]
Inverses with no indicated modulus in this definition are modulo (p^2); in a term multiplied by (p), reduction modulo (p) suffices. All displayed quantities (h,\eta,\kappa,P,N) are units modulo (p). Direct division gives
\[
\frac{hP}{N}\equiv \frac{hR}{ka^3}
\left(1+p\left(\frac1a+\frac1{ka^3}-\frac L R\right)\right)
=\frac{hR}{ka^3}\left(1+p\left(\frac{b^2}{aR}+\frac1{ka^3}\right)\right)
\equiv \frac{h\eta_{a,b}}{\kappa_{a,k}}\pmod{p^2}.
\]
Thus an exact positive relaxation of the true identity is (h\eta=\kappa\pmod{p^2}), equivalently
\[
h(aR+p b^2)\equiv k a^4-p a\pmod{p^2}.
\]
For this relaxation no primality or coprimality of (a,b,h,k) need be imposed beyond the stated unit assumptions; dropping extra physical masks in a positive count is permitted. It is not permitted to drop them after isolating a signed term unless the new positive count is explicitly being used instead.

For any unit (x\bmod p^2) define the Fermat quotient (q_p(x)=(x^{p-1}-1)/p\pmod p). It is well-defined and additive under multiplication by the binomial expansion. It is surjective, since (q_p(1+p z)=-z). The characters χ_ν(x)=e_p(ν q_p(x)) represent all characters of the principal unit subgroup; every ordinary multiplicative character modulo (p^2) is uniquely χ_νψ with ψ inflated from modulo (p), by character restriction and counting. It is primitive exactly when ν is nonzero. Its correction in the original chart has phase
\[
e_p(-\nu[b^2/(aR)+1/(ka^3)]),
\]
which the two shifted residues absorb exactly. With nonnegative bounded separable weights W_A,W_B,W_H,W_K supported in their physical dyads, write Φ=p(p-1). For the positive relaxation, the total count decomposes into the low term
\[
\frac1p\sum_{a,b,h,k}W_AW_BW_HW_K\,1_{hR\equiv ka^3\ (p)}
\]
and the genuinely signed primitive-character correlation
\[
\mathcal H_p^\times=\frac1\Phi\sum_{\chi\ {\rm primitive}\ (p^2)}
\sum_a W_A(a) B_a(\chi)T_a(\chi),
\quad B_a(\chi)=\sum_{b:R\not\equiv0(p)} W_B(b)\chi(\eta_{a,b}),
\quad T_a(\chi)=\sum_{h,k}W_H(h)W_K(k)\chi(h/\kappa_{a,k}).
\]
For nonseparable weights the original four-variable exact character sum remains valid but the products need not factor. Orthogonality of inflated characters gives exactly the displayed low term. No independent scalar-character phases may be assumed for the high term.

## 2. Exact shifted-k fourth moment and fixed-a b second moment

Require every k in the dyad to satisfy k>0, maximum k denoted Kmax, (K_{\max}^2<p), (2K_{\max}<p). These hold for sufficiently large cap boxes. Fix a unit a. Product collision κ(k1)κ(k2)=κ(k3)κ(k4) mod p² implies first (k1 k2=k3 k4) as integers. The next digit, since (c_a\ne0\bmod p), implies (k1+k2=k3+k4) modulo p, hence exactly by the ranges. Equal sum and product imply equal unordered multisets. Consequently with (J_a(\chi)=\sum_kW_K(k)\chi(\kappa_{a,k})),
\[
\sum_{\chi\bmod p^2}|J_a(\chi)|^4
=\Phi\left(2(\sum_kW_K(k)^2)^2-\sum_kW_K(k)^4\right).
\]
The same RHS is an upper bound for a primitive subset. This is an exact pair diagonal, not merely a divisor bound.

For fixed a, η(a,b) is injective modulo p if (a+b_1+b_2<p) throughout the dyad: equality of R mod p factors as ((b_1-b_2)(a+b_1+b_2)=0\pmod p) and the second factor is strictly between 0 and p. Thus
\[
\sum_{\chi\bmod p^2}|B_a(\chi)|^2=\Phi\sum_{b:R\not\equiv0(p)}W_B(b)^2.
\]

## 3. Uniform averaged second moment of the actual shifted ratio h/kappa

In addition require h>0, hmax<p, hmax Kmax<p². The ratio collision is
\[
h_1 k_2-h_2 k_1=p j,\qquad j\equiv c_a(h_1-h_2)\pmod p.
\]
The integer j has |j|<p. If h1=h2 modulo p, then they are equal and the first equality modulo p forces k1=k2. Conversely, j=0 forces h1=h2 since c_a is a unit. Every off-diagonal collision therefore has nonzero j modulo p and nonzero h1−h2 modulo p, and determines a³=(h1−h2)/j modulo p. At most three actual a<p fit. There are O(H K²) low collisions by fixing k1,k2,h1; the forced residue of h2 has at most one representative in its positive interval below p. With bounded dyadic weights and a in a range of length O(A),
\[
\sum_a\sum_{\chi\bmod p^2}|T_a(\chi)|^2\ll \Phi(AHK+HK^2).
\]
This upper bound also holds with the primitive subset. Thus Cauchy alone with the b second moment yields
\[
|\mathcal H_p^\times|\ll \sqrt{AB(AHK+HK^2)}.
\]
At the cap A≫K this is (A\sqrt{BHK}=Z^{31}) per p, far above the desired average (Z^{16}) per p. It is a structural complete-energy result, not a sufficient signed transfer.

## 4. Persistent ratio-fourth sector (optional auxiliary)

This section uses the above cap inequalities plus (O(K_{\max}^3)<p), all dyadic scales polynomial in X. It gives only the persistent part of the complete fourth moment.

Let (U=h_1h_2,V=h_3h_4), (D=U k_3k_4-V k_1k_2=pj), (E=U(k_3+k_4)-V(k_1+k_2)). Four-ratio equality modulo p² is equivalent to (p\mid D, j=c_a E\pmod p). The persistent low tuple satisfies j=E=0 modulo p. By the low product equality and unit conditions, (E=0\pmod p) implies (1/k_1+1/k_2=1/k_3+1/k_4\pmod p); after multiplying denominators, size O(Kmax³)<p makes it an exact rational equality. Write this reciprocal sum (v/w) reduced and positive. Then for i=1,2 each pair sum is (v L_i), product (w L_i), where (L_i=\gcd(k_{2i-1}+k_{2i},k_{2i-1}k_{2i})\ll K). In particular (w\le K_{\max}^2<p). The p² product condition is (L_2 U-L_1 V= p^2 z).

If (L_1=L_2), the k-multisets are equal. Since L1 and w units the product condition forces U=V exactly (hmax<p implies both products <p²). Divisor recovery gives (O_\epsilon(X^\epsilon H^2K^2)) quadruple tuples.

For unequal L1,L2 both L_i lie in one common comparable dyad (L\asymp L_i), since pair sums are comparable and share v. Let (d_i=k_{2i-1}-k_{2i}). Their discriminants give
\[
L_2d_1^2-L_1d_2^2=v^2 L_1L_2(L_1-L_2)\ne0.
\]
For each fixed v,L1,L2 the number of polynomial-height integer pairs d1,d2 is (O_\epsilon(X^\epsilon)). To see this uniformly, multiply by L2 to get a nonzero norm form (x^2-L_1L_2 y^2=J). If L1L2 is a square, factor (x−sqrt(L1L2)y)(x+sqrt(L1L2)y)=J and count divisors. Otherwise reduce to squarefree D, let sqrt(L1L2)=f sqrt(D), and view x+fy sqrt(D) as an algebraic integer in the real quadratic field. Its principal ideal divides (J), with at most τ(|J|)^2 choices by prime decomposition. In each ideal all generators differ by a unit, whose real embedding absolute value has multiplicative spacing at least (1+sqrt(5))/2 except signs, from the integral trace and norm ±1; both embeddings of the candidate generators have polynomial bounds and because the norm is nonzero also polynomial lower bounds. Hence each ideal gives O(log X) generators. Recovery of d_i and the two pairs is unique up to constant signs. As v~K/L, L1,L2~L, there are O_ε(X^ε K L) such k quadruples.

There is a complementary large-L bound. For one pair write k1=gx,k2=gy, gcd(x,y)=1, x,y~K/g. Then (L_1=g\delta) with δ=gcd(x+y,g) dividing g and δ≲K/g. For fixed g,δ the positive pairs with δ|(x+y) have O((K/g)²/δ) choices (interval boundary is absorbed since δ≲K/g). Sum gδ≳L and g=δ t. This gives
\[
\ll K^2\sum_{\delta^2t\gg L}\delta^{-3}t^{-2}\ll K^2\log(2L)/L.
\]
Given this first pair, the other reciprocal pair satisfies ((v k_3-w)(v k_4-w)=w^2\ne0), hence divisor-many choices. The dyad L therefore has (O_\epsilon(X^\epsilon\min(KL,K^2/L))) unequal pairs of k pairs. Given the k tuple, |z|≲H²L/p², and fixing h1,h2,z determines the required product h3h4, giving divisor-many choices. Summing dyadic L≲K costs
\[
\ll_\epsilon X^\epsilon H^2\sum_L \min(KL,K^2/L)(1+H^2 L/p^2)
\ll_\epsilon X^\epsilon H^2K^2.
\]
The last bound uses H²<p² and splits at L=sqrt(K).

The exact primitive-character centering for the ratio fourth, after summing over a with indicator interval, is
\[
\sum_a\sum_{\chi\ {\rm primitive}} |T_a(\chi)|^4
=\Phi\left(A_0(1-1/p)\mathcal E_{\rm pers}+\sum_{\text{nonpersistent low tuples}}w_\mathbf h w_\mathbf k [r_A(E/j)-A_0/p]\right).
\]
Here A0 is the exact number of a, r_A(z) counts a³=z modulo p, and if exactly one of j,E is zero modulo p set r_A=0. Justification is the complete primitive orthogonality kernel Φ(1_{p² equality}−p^{-1}1_{p equality}), evaluated at the ratio product. For the persistent tuple every a is allowed. Weighted A versions replace counts by masses.

The persistent term has the natural size (O_\epsilon(X^\epsilon A_0H^2K^2\Phi)). The centered, nonpersistent sum is genuinely signed and remains unknown: the raw low product congruence can have up to O(H³K⁴) tuples, and a divisor bound on its separate persistent subfamily is not a transfer. This fourth is for shifted ratios only; it does not resolve the mixed (B_aT_a) high signed term.


## 5. Centered cross-a primitive ratio covariance on the actual short windows

This is a genuinely signed estimate after independently summing the same physical a window on both sides. It still omits the essential b-dependent character weight, so it is not the physical high-digit transfer.

Let \(\mathcal T(\chi)=\sum_a W_A(a)T_a(\chi)\), with the previous assumptions and \(H\gg K\), dyadic k comparable to K, h comparable to H. We show
\[
\sum_{\chi\ {\rm primitive}\ (p^2)}|\mathcal T(\chi)|^2
\ll_\epsilon X^\epsilon\Phi\left(AHK+H^2K^2/\sqrt p\right).
\tag{5.1}
\]
At the cap the second term is \(Z^{33.5}\), below the diagonal \(AHK=Z^{34}\).

By primitive-character orthogonality, divide the left by \(\Phi\). Summing over h1,h2,k1,k2 with their actual separable weights, low collisions require
\[
h_1k_2-h_2k_1=pj,\quad |j|<p.
\]
For each low tuple the primitive kernel summed over a1,a2 is exactly
\[
\sum_{a_1,a_2} W_A(a_1)W_A(a_2)
\left[1_{h_1/a_2^3-h_2/a_1^3=j\ (p)}-\frac1p\right].
\tag{5.2}
\]
This follows by expanding shifted factors modulo p² with their respective c_{a_i}. On j=0, the integer equality \(h_1k_2=h_2k_1\) holds. Divisor recovery bounds this low tuple family by \(O_\epsilon(X^\epsilon HK)\) (integer products h1k2 of polynomial height). Each a1 admits at most three a2 in the positive interval below p, so both the actual positive part and the centering part of (5.2) are \(O(A)\); the latter uses A<p. The full persistent contribution in absolute value is \(O_\epsilon(X^\epsilon AHK)\).

For j nonzero, the bound on |j| implies j nonzero in the field. In reciprocal coordinates X=1/a1, Y=1/a2, the equation in (5.2) is the nonsingular Fermat-type plane cubic
\[
h_1Y^3-h_2X^3=j
\]
over \(\mathbb F_p\). Its projective homogenization has all three coefficients nonzero; p>3 ensures no projective singular point. A smooth plane cubic is geometrically irreducible by Bezout (distinct positive-degree components would meet), of genus 1. Removing the finitely many infinity points and the points with X or Y zero leaves \(p+O(\sqrt p)\) unit points. All implicit constants are absolute. For any nonzero additive frequency pair (u,v) modulo p, the phase \(u/X+v/Y\) on this curve has a simple pole: at a point with X=0 if u is nonzero, or with Y=0 if v is nonzero. Indeed those affine intersections are simple since the companion coordinate is nonzero, as follows directly from the partial derivative and j being a unit. The poles of the two terms are disjoint. In particular the rational function is not of Artin–Schreier type (a nonconstant function of the form F^p−F+constant has each pole order a multiple of p). The standard Weil additive character-sum bound on a curve (genus 1, simple poles, bounded number, with finitely many points removed) gives \(O(\sqrt p)\), uniformly in the nonzero frequency pair. For zero frequencies the Hasse–Weil point estimate just noted gives the same centered bound.

For the actual interval weights on a1,a2, use their normalized additive Fourier coefficients modulo p. For indicator intervals the sum of their absolute values is \(O(\log p)\) by the geometric progression; smooth bounded weights of uniformly bounded total variation have the same bound by summation by parts. Excluding residue zero is already automatic because the supports are positive and below p. The Fourier expansion of the expected density term \(\frac1p\sum_{a_1,a_2}W_A(a_1)W_A(a_2)\) is just its zero mode (one may sum over the whole affine plane, not the punctured torus, since the weights vanish on 0). Thus (5.2) is \(O(\sqrt p \log^2p)\) uniformly for nonzero j. No equidistribution of short a intervals is assumed; this is an explicit complete-curve bound with full Fourier losses.

There is a sharper elementary count of the nonzero-j low tuples than fixing h1 and using a free k pair. Set \(g=\gcd(k_1,k_2)\). Since k_i<p, necessarily \(g\mid j\). The range \(|j|\ll HK/p\) admits \(O(HK/(pg))\) nonzero multiples (no +1, since only nonzero j). For each such j the integer solutions to the linear equation in h1,h2 have step vector \((k_1/g,k_2/g)\). Their count in the actual dyads is \(O(1+Hg/K)\ll Hg/K\), using H≫K. Thus per fixed k pair there are \(O(H^2/p)\) nonzero-j low tuples, and in aggregate \(O(H^2K^2/p)\). Combined with the centered Fermat-curve estimate this proves (5.1). All h,k weights are bounded and only used positively in the absolute sum over these low tuple sectors; the a weights remain inside the centered complete sum.

This controls the actual a-window cross-covariance of the shifted ratios, not just a pointwise complete transform. It does not control \(\sum_a W_A B_a(\chi)T_a(\chi)\), since \(B_a(\chi)\) depends on both a and chi and is not a bounded-variation weight in the a completion. Replacing it by an independent scalar is not valid.

Primary additive curve-sum reference for §5: Perel'muter, *Estimation of a sum along an algebraic curve* (1969), Theorem 1, pp. 373–380, https://www.mathnet.ru/eng/mzm6857 (primary full Russian PDF linked); use constant multiplicative function 1 with any nonprincipal multiplicative character. The additive term has a simple pole even geometrically, so the theorem's non-Artin–Schreier condition holds. This is the same primary theorem previously verified in the prime total-sum fourth-moment note.


Independent mathematical AI cross-check passed Sections 1–5 including weighted bounded-variation or smooth a-window centering, the nonsingular cubic additive completion and low tuple counts. The chi-dependent B_a row weight is not covered. No mixed weighted transfer or external peer review is claimed.
