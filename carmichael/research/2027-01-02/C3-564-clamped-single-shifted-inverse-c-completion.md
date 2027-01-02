# Clamped signed carrier: complete reciprocal c transform and exact shifted-inverse one-frequency quotient

January 2, 2027. Start from the independently audited clamped largest-square chart and its determinant-frequency §§1–6, with genuine smooth a,b,c,m,k,h windows, U0=AM/B=o(C), AK≍M, q=bc, P=bc². This is a simplified exact signed reduction (with negligible smooth Poisson tails), NOT an improved cap count. It identifies precisely the remaining translated modular inverse occupancy and why the short *untranslated* inverse-spacing lemma does not immediately apply.

## 1. Exact reciprocity with fixed a,b,c and harmonic congruence

Use the determinant D=bν−a j, H=D+aν, L=ab, H_ab=a+b and ordinary inverse symbols modulo their respective indicated moduli. The starting phase is
\[
 e_{bc}(-D\bar a(\bar a+\bar s))\,
 e_{c^2}(\nu[\bar a+\overline{b+c}]).
\]
The exact lattice condition D≡bν mod a remains. Split the first term by CRT,
\[
 e_b(-D[\bar a^2\bar c+\bar a\bar c^2])\,
 e_c(-D H_{ab}\overline{L^2}).
\]
Reciprocate the c term to e_{L²}(D H_ab \bar c)e(−D H_ab/(c L²)). Also use \overline{b+c}=\bar b−c\bar b² modulo c² and reciprocate both c² inverse terms and the c inverse-square term. The real factor is exactly e(R) with
\[
 R=\frac{\nu}{a c^2}+\frac{\nu}{b c^2}
   -\frac{\nu}{b^2c}-\frac{D H_{ab}}{cL^2}.
 \tag{1}
\]
After splitting e_{L²} into a²,b² pieces, the a² coefficient of \bar c is D H_ab \bar b² and the coefficient of \bar c² is −aν. Because D≡bν mod a, the exact nilpotent identity yields
\[
 D H_{ab}\bar b^2\bar c-a\nu\bar c^2
 \equiv D\bar b(1+a\bar b)\overline{c+a}
 \equiv H\bar b\,\overline{c+a}\pmod{a^2}.
\]
For the second equality use a D\bar b²≡aν\bar b mod a². The b² piece has cancellation of the b D\bar a²\bar c term against the original b-local term:
\[
 D H_{ab}\bar a^2\bar c-bD\bar a^2\bar c
  -bD\bar a\bar c^2+\nu\bar c-b\nu\bar c^2
 \equiv H\bar a\,\overline{c+b}\pmod{b^2}.
\]
Thus the final modular phase is exactly
\[
 \boxed{e_{a^2}(H\bar b\,\overline{c+a})\;
 e_{b^2}(H\bar a\,\overline{c+b})}, \tag{2}
\]
with the actual real factor (1), all ν,D lifts and signs retained. No prime or cross-unit assumption beyond genuine pairwise coprimality a,b,c is needed.

By CRT, put
\[
 \lambda\equiv a\pmod{a^2},\quad\lambda\equiv b\pmod{b^2},\qquad
 \alpha\equiv b\pmod{a^2},\quad\alpha\equiv a\pmod{b^2}.
\]
Modulo L², λ=L\overline{a+b}_L, α=a+b−λ. In particular α is a unit L², while λ is generally a large nonzero multiple of L. Equation (2) is the exact single phase
\[
 e_{L^2}\big(H\alpha\overline{c+\lambda}\big). \tag{3}
\]
Both c+a and c+b are units in their needed local moduli since a,b,c are pairwise coprime. The remaining lattice condition becomes ν≡\bar b H mod a. Thus the lattice direction (H,ν)→(H,ν+a) leaves the modular phase invariant; in previous variables D→D−a². This does not create a new independent character.

## 2. Actual smooth summation along the invariant harmonic direction

For fixed a,b,c keep precisely the genuine weight from the preceding clamped chart,
\[
 \widehat B_a(K(D/q-a\nu/c^2),\ U0(\nu/(ac)+\nu/c^2-D/(aq))).
\]
Substitute D=H−aν. Define the comparable actual scales H0=q/K and N0=ac/U0. The two Fourier arguments are
\[
 \frac{K}{q}H-Ka(1/q+1/c^2)\nu,\quad
 -\frac{U0}{a q}H+U0(1/(ac)+1/c^2+1/q)\nu.
 \tag{4}
\]
The determinant of the linear map (H,ν)→these arguments is exactly K U0/(a b c²)=1/(H0 N0). In normalized coordinates (H/H0,ν/N0) the coefficients and inverse matrix are uniformly bounded, using AK≍M and U0=AM/B and fixed factor scales. For example the first mixed coefficient is Ka²/(bU0)(1+b/c)≍1, the second mixed coefficient is −U0/(aK)=O(A/B), and the determinant is one. Thus including e(R) gives a uniformly Schwartz function in the two normalized variables. Its real phase (1) is retained; all normalized derivatives have bounded constants, since at cap each term has size ≪Z^-31 on bounded normalized supports (the term ν/(b² c) is even smaller).

At fixed H, sum over the exact progression ν≡\bar b H mod a. Ordinary Poisson on that progression gives zero dual term
\[
 (N0/a)\,W_{a,b,c}(H/H0),
\]
where W is the integral in the second normalized variable of the two-dimensional Schwartz weight including (1). Its derivatives and decay are uniform in H/H0. Every nonzero dual term is rapidly small after summation over the polynomial label and harmonic populations because N0/a=c/U0≫1 by a fixed power. This uses smooth actual h,m,k windows and their full Fourier tails, not a sharp residue selection. The previously restricted centered n,ν representatives can be extended to this whole lattice using the rapid Schwartz tails, since every bounded normalized box lies well within the centered representative region at cap. In particular do not insert arbitrary additional D,ν masks before claiming this Poisson reduction.

Multiplying the original normalization K U0/P by N0/a gives exactly K/q=1/H0. Hence the whole clamped projected count, up to negligible errors and bounded outer physical factor weights, is the one-frequency sum
\[
 \sum_{a,b,c}\frac1{H0}\sum_{H\in\mathbb Z}
 W_{a,b,c}(H/H0)e_{L^2}(H\alpha\overline{c+\lambda}).
 \tag{5}
\]
All pairwise gcd masks remain. At cap H0=Z27, L²=Z56 and c-length C=Z17. Ordinary Poisson in H and uniform Schwartz Fourier decay give the absolute upper by
\[
 \sum_{a,b,c}\sum_{r\in\mathbf Z}
 (1+H0\,|\alpha\overline{c+\lambda}/L^2-r|)^{-J}
 \tag{6}
\]
for any fixed large J, up to constants and negligible errors. This is a genuine simplified sufficient occupancy target with only one translated inverse center, but not a spacing bound.

## 3. Exact congruence transport identifies the obstruction and ties the divisor cap

For any assigned small real arc near zero in (6), choose the signed representative y of α\overline{c+\lambda} mod L² with |y|≲R L²/H0 (R a dyadic tail enlargement). Since λ is a multiple of L and α=a+b−λ, the congruence is exactly
\[
 yc=a+b+L j,\quad
 j\equiv-\overline{a+b}_L(y+1)\pmod L.
\]
Here j is an integer, not a chosen free lift. Therefore define the integer v by y+1+(a+b)j=L v. Substitute y into the first equation to obtain
\[
 \boxed{j[L+(a+b)c]=L v c-(a+b+c).} \tag{7}
\]
This is the original full equation with j=m,v=k (possibly enlarged signed windows). Conversely (7) gives y=L v−1−(a+b)j satisfying the two congruences and hence the exact translated inverse residue. For actual full windows y has size ≪L²/H0; indeed from yc=a+b+L m one has y≈L M/C≈Z29=L²/H0 at cap. From |y|≪R L²/H0 one gets |j|≪R M and |v|≪R K by the literal formulas and comparability. At original positive windows these signs and endpoints must be enforced; (6) is only an upper majorant with enlarged windows.

Consequently at fixed a,b and any bounded tail enlargement R, the number of c in (6)'s short bin is ≪X^ε(1+R K) by the standard fixed (a,b,v) divisor recovery. Indeed D_c=L+(a+b)c divides the integer
\[
 L^2v+(a+b)^2-L
\]
by multiplying (7) by a+b and taking the residue modulo D_c. That integer is nonzero for every integer v: the middle constant (a+b)^2−L=a²+ab+b² is positive and strictly smaller than L² in our growing-label boxes, so a vanishing sum would require v=0 and positive constant=0; small bounded labels are handled separately or excluded by these box assumptions. Each D_c yields unique c. This exactly recovers the A B K=Z33 cap at the benchmark, not a strict improvement.

A tempting shorter bound O(1+C/sqrt(H0))=Z3.5 per a,b would give a power saving at cap, but previously proved short-inverse spacing had the inverse input itself bounded by its interval scale. In (3) the actual input is c+λ, a large translated residue modulo L² with λ=L·\overline{a+b}_L. The numerator α=a+b−λ is also coupled to that shift. The elementary product/divisor proof for input size O(C) cannot be applied to this translated input. No assertion is made that a suitably sharper theorem for this particular translated family is false; it is exactly the still-needed new arithmetic average. This reduction alone is not a route around the original divisor problem, as the exact transport (7) demonstrates.

Independent mathematical AI cross-check passed the stated scope.


## 4. Exact one-multiplier envelope diagnostic (including interval subdivisions)

The particular translation has a useful small multiplier, but it precisely ties the known cap. Since λ=L\overline{a+b}_L, multiplication by h=a+b yields
\[
 h(c+\lambda)\equiv (a+b)c+L=D_c,\quad
 h\alpha\equiv (a+b)^2-L\pmod{L^2}.
\]
Thus the inverse congruence is exactly D_c y≡(a+b)^2−L mod L². The transformed input has size ≍B C, and the y-window size Y≍L²/H0, so the product/divisor enumeration over multiples of L² has budget O(1+B C Y/L²)=O(1+K). This is just the divisor transport already given.

A restricted optimality statement explains why changing a single multiplier cannot improve that product-box budget uniformly on the full c dyad. Assume growing sorted boxes with A≤B≤C and C=o(A²), as at cap. Let m0=L² and choose any nonzero integer multiplier h modulo m0, represented with |h|≤m0/2. Write hλ≡L r mod m0, with centered r mod L. Then h≡(a+b)r mod L. If 0<|h|<a+b, the integer h−(a+b)r is a NONZERO multiple of L (zero would force h=0 or |h|≥a+b), so |r|≥(L−|h|)/(a+b)≫A. Because |h c|≪B C=o(L A) for c in a fixed C dyad, the distance of h(c+λ) to the nearest multiple of m0 is ≫L A, including the centered endpoints |r|=L/2. Such a multiplier cannot produce a centered input of smaller size than B C anywhere on that dyad.

If |h|≥a+b and its centered transformed residues all lie in [−R,R] on an interval of N consecutive integer c values, either R≥m0/4 or consecutive differences are exactly h (not h±m0, whose absolute value is ≥m0/2). In the latter case R≥|h|(N−1)/2≫B(N−1). In particular on the full c dyad every single nonzero multiplier has centered input height R≫B C (for the former case this follows from B C≪m0). This minimal scale is achieved by h=a+b.

Here is the exact extent of the diagnostic. Consider a method that partitions the full C dyad of integers into intervals, assigns a fixed multiplier h_I to each, replaces the transformed residues x_I=h_I(c+λ) mod m0 and y by a box |x_I|≤R_I, |y|≤Y, and bounds solutions of x_I y≡h_I α mod m0 by enumerating all quotient integers from that box and taking a divisor bound for each nonzero product. Its numerical budget per interval is O(X^ε(1+R_I Y/m0)); h_I α is nonzero mod m0 since α is a unit and h_I is nonzero mod m0. Such a box budget, summed over intervals, cannot have a polynomial scale smaller than K at cap. Indeed if any interval uses |h_I|<a+b or R_I≥m0/4, the preceding bounds give R_I Y/m0≫K (exponents at least 14 or 29, versus 5). Otherwise R_I≫B(N_I−1) for every interval, and
\[
 \sum_I (1+R_I Y/m0)
 \gg \#I+(B Y/m0)(\sum_I N_I-\#I)
 \gg B C\,Y/m0\asymp K
\]
since B Y/m0≍B/H0=o(1) at cap and the N_I sum to ≍C. No wrapping difficulty is hidden in this argument.

This is a lower bound on a PARTICULAR upper-envelope enumeration budget, **not a lower bound on the number of actual inverse solutions, and not a bound against all methods**. It does not exclude arithmetic improvements using a sparse physical support instead of consecutive c intervals, a multiplier varying within the support, correlated product residues, nonrectangular geometry, or averaging across a,b. It says exactly why the untranslated inverse-spacing argument or a naive interval subdivision with one multiplier per cell cannot simply be inserted into this translated carrier. The remaining fixed-factor average is still open.

Independent review requested for the restricted envelope-budget diagnostic.

Independent mathematical AI cross-check passed the stated identities and limited architecture scope; no actual global bound or external peer review is claimed.
