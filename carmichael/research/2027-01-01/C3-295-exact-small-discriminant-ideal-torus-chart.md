# Exact small-discriminant ideal, Farey, and formal-torus charts

Let \(a,b,c\) be positive pairwise-coprime normalized labels, and \(k,m>0\) satisfy the full equation \(kabc=m(ab+bc+ca)+a+b+c\). Define
\[
D=1+ka^2,\quad h=ak-m>0,\quad u=D-ah=am+1,\quad E=bc+a(b+c).
\]
Thus \(hE=D(b+c)+a\), and \(hbc=u(b+c)+a\). This note records exact equivalent reformulations; it proves no new aggregate count or global C3 exponent.

## 1. A positive form of small discriminant and a primitive ideal

Set \(x=h(a+b)-D=hb-u\), \(y=h(a+c)-D=hc-u\). Then
\[
xE=Db^2+ab+a^2,\quad yE=Dc^2+ac+a^2,\quad xy=u^2-u+D>0.
\]
Both x and y are positive. In particular
\[
 Q(r,s)=xr^2+(2u-1)rs+ys^2,\qquad
 \operatorname{disc}Q=1-4D=-4ka^2-3
\]
is a positive definite integral binary quadratic form. Exactly
\[
 Q(r,s)=h[b r^2+c s^2+a(r-s)^2]-D(r-s)^2-rs.
\]
A value q on a nonzero integer vector therefore implies \(h\mid q+D(r-s)^2+rs\). Standard reduction alone is too big for the desired generic count: det \(Q=D-1/4\), minimal q may be of order \(\sqrt D\); at comparable b,c and u of order D the generic vector search can require coordinates of order \(D^{1/4}\). Enumerating both q and vectors can cost D, above the B-scale per (a,k) budget.

Let \(\theta^2-\theta+D=0\) in the imaginary quadratic field, and write \(\overline\theta=1-\theta\). There is an exact product identity
\[
                   (\theta b+a)(\theta c+a)=E(\theta-u).
\]
Indeed the left side equals \(E\theta+a^2-Dbc\), and \(Dbc-a^2=uE\) by the core. The integer span
\[
                 I=\mathbb Z(a+b\theta)+\mathbb Z(a+c-c\theta)
\]
has index E in the quadratic order \(\mathbb Z[\theta]\), since its coefficient determinant is \(-E\), and is closed under multiplication by \(\theta\): the matrix in this ordered basis is
\[
                 \begin{pmatrix}1-u&y\\-x&u\end{pmatrix}.
\]
Thus I is a primitive integral ideal of norm/index E. No properness or invertibility is asserted for the possibly nonmaximal order; conductor primes must be handled separately if needed.

## 2. Canonical Farey chart of the HNF root

Because \((b,c)=1\), let \(p,q\) be integers with \(0\le p<b,\ 1\le q\le c,\ bq-cp=1\) and set \(j=p+q\). Then \(1\le j<b+c\), and \(bj\equiv1\bmod(b+c)\). The ideal in Section 1 has Hermite basis \((E,0),(\eta,1)\) in the coefficient plane (constant, theta), where
\[
\eta=pc+a j,\quad 0\le\eta<E,\quad
b\eta=a+pE,\quad (b+c)\eta=jE-c.
\]
In particular \(a-b\eta\equiv0\bmod E\). The ideal condition is equivalently \(\eta^2+\eta+D\equiv0\bmod E\), using \(\theta=-\eta\) in the quotient ring. (A quotient of this index and primitive basis is precisely \(\mathbb Z/E\) on constants.)

Then
\[
\frac{\eta}{E}=\frac p b+\frac{a}{bE}
=\frac j{b+c}-\frac c{(b+c)E}.
\]
The fraction is very close to the lower Farey endpoint \(p/b\) of the determinant-one gap from \(p/b\) to \(q/c\). Its relative position is \(ac/E\), of order \(a/B\) when b,c are comparable and a is smaller. For fixed b,c, the root representative is affine in a. Evaluating its congruence polynomial at \(a=-bc/(b+c)\) gives only the previously known divisor \(k b^2 c^2+(b+c)^2-bc\); the Farey chart is not by itself an average distribution result.

## 3. Exact torus law and all-order p-adic separation

Use the rational coordinate \(t=1/b,\ v=1/c,\ z=h/u\). The core is equivalent to
\[
 z=F(t,v)=\frac{t+v+(a/D)tv}{1-(a^2/D)tv}.
\]
The difference is
\[
 z-F(t,v)=\frac{D[hE-D(b+c)-a]}{u(Db c-a^2)}
\]
where the formula is defined as a rational expression (or p-adically at any p dividing a). Thus all displayed denominator factors are p-adic units at primes p dividing a, regardless of conductor issues. If a real denominator in this rational chart vanishes, it cannot occur at an actual positive solution with u>0; in the large hard boxes it is positive.

The roots \(r_+=-a/\theta,\ r_-=-a/\overline\theta\) of \(r^2+(a/D)r+a^2/D=0\) give the identity
\[
 1-rF(t,v)=\frac{(1-rt)(1-rv)}{1-(a^2/D)tv}.
\]
Consequently the ratio \((1-r_+t)/(1-r_-t)\) is multiplicative under F. Over any local field containing the two roots at p dividing a, both \(\theta,\overline\theta\) are units (their product is D and both are integral). If \(p^e\parallel a\), then both r have valuation e, including ramified quadratic extensions. Their p-adic logarithms converge for all integral t. Divide the logarithm of their ratio by \(-(r_+-r_-)\) to obtain
\[
 \Lambda(t)=\sum_{n\ge1}\frac{r_+^n-r_-^n}{n(r_+-r_-)}t^n,\quad
 \Lambda'(t)=\frac{D}{D+a t+a^2t^2}.
\]
The coefficients belong to \(\mathbb Q_p\) by symmetry, their valuations are at least \((n-1)e-v_p(n)\) and tend to infinity. The formal identity or the convergent p-adic logarithms show \(\Lambda(F(t,v))=\Lambda(t)+\Lambda(v)\) to arbitrary precision. For odd p, and also for \(p=2,e\ge2\), every coefficient other than the first has positive valuation, so \(\Lambda\) is an isometric bijection modulo every p-power: subtract the two series at any integral arguments and factor their difference, leaving a unit multiplier. When \(p=2,e=1\), only the degree-two coefficient may be a unit rather than an even integer. On each fixed parity class the difference is still a unit times the input difference, because \(t+s\) in the quadratic difference is even. We will require parity in the converse below.

For primes p≥7 dividing a, a simpler fifth-digit expansion (modulo \(p^{5e}\)) is
\[
 \Lambda(t)=t-at^2/2+a^3(kt^2/2+t^4/4)-a^4(kt^3/3+t^5/5).
\]
Its special value at \(z=h/(1-ah+ka^2)\) expands to
\[
 \Lambda(z)=h+ah^2/2-ka^2h-a^3(kh^2/2+h^4/4)
          +a^4(k^2h+2kh^3/3-h^5/5)
\]
at the same precision. At lower precision these include the previously known modulo-\(a^3\) separability; the group law explains the existence of separable higher precision rather than assuming an independent new congruence.

## 4. A universal exact fourth-digit equation on the adjacent hard boxes

Define the rational polynomial (with coefficients depending on a,D)
\[
 L_5(T)=T-\frac{aT^2}{2D}+\frac{a^2(1-D)T^3}{3D^2}
       +\frac{a^3(2D-1)T^4}{4D^3}
       +\frac{a^4(D^2-3D+1)T^5}{5D^4}.
\]
This is the first five terms of the power series. At every \(p^e\parallel a\) all coefficients are p-adically integral, and for \(n\ge6\) the general valuation bound is at least \(4e\) because \(n-5\ge v_p(n)\). Hence the universal truncation \(L_5=\Lambda\bmod p^{4e}\) is valid also at 2,3,5. Interpret rational coefficients with their exact local valuations; do not divide by a nonunit in the residue field.

For integral candidates b,c coprime to a, and integral h,k with D as above, impose h even when a is even. Then
\[
 L_5(1/b)+L_5(1/c)\equiv L_5(h/u)\pmod{p^{4e}}
 \quad\text{for all }p^e\parallel a
\]
if and only if \(hE-D(b+c)-a\equiv0\bmod a^4\). Indeed an additive logarithm difference detects the input difference isometrically for odd p; at the even prime, both \(F(1/b,1/c)\) and \(h/u\) are even under the parity condition, so the restricted isometry suffices. The parity condition itself is necessary for the original congruence at any even a. The rational difference formula in Section 3 supplies the final transfer with unit denominators.

In the adjacent hard dyadic boxes \(A=T^{3-\delta}\), \(B=C=T^3\), \(M=T^{4+\delta/3}\), \(K=M/A\) up to constants, \(h\ll AM/B\), the absolute numerator is \(O(AMB)=O(T^{10-2\delta/3})\). If \(\delta<3/5\), this is \(o(a^4)\) uniformly on the box. Therefore this separated fourth-digit congruence, together with the usual size and parity conditions, is equivalent to the **full exact core**, unlike the earlier third-digit relaxed congruence. Greater precision works by the same coefficient bound, including older scales where the fourth digit may tie up to constants. This is a structural equivalence only. The signed generic Fourier correlation of the separated sets is not proved by adding digits, and cannot be discarded by treating canonical inverse low residues as though they were unrestricted field variables.

The small-discriminant form, ideal, HNF/Farey chart and odd-prime all-order logarithm were independently verified by the arithmetic reviewer and coordinator. No maximal-order or uniform root-distribution theorem is assumed.

**Direct finite arithmetic implementation.** In the universal L_5 polynomial each rational coefficient, after reduction to lowest terms, in fact has denominator coprime to a: D is a unit, and the numerator power \(a^{n-1}\) cancels any denominator prime factor in \(2,3,4,5\) that divides a. Thus the fourth-digit criterion can also be evaluated directly using modular inverses modulo \(a^4\) of these reduced denominators. The derivation via logarithms is p-adic, not a claimed real power-series expansion.

Independent exact-integer regression (not a substitute for proof): \(2\le a\le300,1\le k\le7\), b and c selected as units modulo a, choose the unique h modulo \(a^4\) solving the core and repeat after shifts \(0,1,2,a,a^2,a^3,a^4,2a^4\). Across 16,744 cases (6,279 true and 10,465 false, including 4,200 with \(v_2(a)=1\)), the parity-qualified L_5 congruence matched the exact core residue in every case.

Independent review PASS (arithmetic and review14 and coordinator) for the ideal/Farey setup and the all-prime fourth-digit equivalence, including parity and the hard-box size criterion. Earlier C3-47/51 separation is prior context; no signed mean or global exponent improvement is claimed.
