# Largest squared factor: exact positive joint near-pair spacing sufficient for direct count

Jan 2. A concrete positive spacing reduction of the already reviewed single-row square-factor projection. No estimate of its off-diagonal joint spacing is claimed.

Use largest squared physical factor \(p=c\asymp C\), remaining label \(a\asymp A\), companion \(b\asymp B\), all positive and pairwise coprime in each actual row. Put \(q=bp,s=b+p\), \(P=bp^2\). The reviewed necessary projection and finite Poisson expansion give the direct single-row positive count, with short actual harmonics \(n=b\nu+p j\) and phase
\[
 e(j\Theta(a,b)+\nu\Omega(a,b)),
\quad
\Theta(a,b)=\frac{\bar a_q+\bar s_q}{bp}\pmod1,\quad
\Omega(a,b)=
\frac{\bar a_{p^2}+\bar b_{p^2}-p(\bar a_p^2+\bar b_p^2+\overline{ab}_p)}{p^2}\pmod1 .
\]
The subscript on each inverse indicates its modulus. All actual unit masks are retained, and no extra cross-pair coprimality is assumed in what follows. Let \(J=Bp/M,\ N=p/K\); assume \(M\ll bp,\ K\ll p,\ M/(pK)\ll1\) as in the cap. More general boxes use literal harmonic lengths \(bp/M+b/K,\ p/K\). The original normalized principal weights are
\[
\frac{MK}{bp^2}\widehat w(-M j/(bp)-M\nu/p^2)\widehat v(K\nu/p)
\]
with compact smooth m,k interval majorants and actual bounded label weights. Aliases and short-frequency tails are polynomially negligible by the existing finite Poisson proof. Factor out \(MK/(Bp^2)=1/(JN)\) at fixed p, keeping the factor B/b inside the actual weights.

Define
\[
S_p(j,\nu)=\sum_{\substack{a\asymp A,b\asymp B\\(a,b)=(a,p)=(b,p)=1}}
W_A(a)W_B(b)\frac{B}{b}\widehat w(-M j/(bp)-M\nu/p^2)\widehat v(K\nu/p)
 e(j\Theta(a,b)+\nu\Omega(a,b)).
\]
This keeps the varying harmonic selectors, not an independent b-constant weight. The per-p count equals \((JN)^{-1}\sum_{j,\nu\in\mathbb Z}S_p(j,\nu)\) up to negligible tails and with the actual p cutoff. The extension to Z² follows from the natural short reps as in the reviewed projection; use fixed Schwartz tails, or fixed smooth padded cutoffs with arbitrary small X-loss.

## Actual Cauchy and positive spacing

Use a positive decaying majorant \(w_0(j/J,\nu/N)=(1+(j/J)^2+(\nu/N)^2)^{-D_1}\), with fixed integer \(D_1>2\). Its mass over Z² is \(O(JN)\) for J,N≥1. By Cauchy
\[
|\sum_{j,\nu}S_p(j,\nu)|^2
\ll JN\sum_{j,\nu}|S_p(j,\nu)|^2/w_0(j/J,\nu/N).
\]
On expanding the square, for each pair of physical labels the product of the two actual Fourier weights divided by w0 is a jointly Schwartz function of j/J,ν/N, with uniformly bounded fixed seminorms. This follows from b/B in a compact positive dyad and the joint argument \(-M j/(bp)-M\nu/p^2=-(B/b)(j/J)-(M/(pK))(\nu/N)\). The triangular linear map has bounded coefficients and inverse, and the transforms are fixed Schwartz functions. No separation in b or ν is required. Two-dimensional Poisson (or successive Fourier integrations by parts) bounds the kernel uniformly by
\[
O_D(JN(1+J\|\Delta\Theta\|)^{-D}(1+N\|\Delta\Omega\|)^{-D})
\]
for any fixed large D, including all period aliases. The absolute fixed label weights may be bounded by a constant. Thus define the genuine positive weighted near-pair count
\[
E_p(D)=\sum_{\substack{(a,b),(a',b')\text{ actual physical dyads}\\
\text{each row pairwise coprime}}}
(1+J\|\Theta(a,b)-\Theta(a',b')\|)^{-D}
(1+N\|\Omega(a,b)-\Omega(a',b')\|)^{-D}.
\]
The diagonal pairs are included, with weight 1, and we have proved
\[
|\sum_{j,\nu}S_p(j,\nu)|\ll_D JN \sqrt{E_p(D)}.
\]
After restoring the true normalized prefactor \(1/(JN)\), the positive direct projected count is at most a constant times \(\sum_{p\sim C}\sqrt{E_p(D)}\) plus negligible errors. Hence the following actual positive estimate would suffice:
\[
\sum_{p\sim C}E_p(D)\ll_\epsilon X^\epsilon F^2/C,
\]
where F is the desired dyadic single-row count (e.g. \(X^{1/3}\)), by Cauchy over p. A uniform \(E_p(D)\ll F^2/C^2\) would also suffice. A hard-window formulation can sum dyadically enlarged joint rectangles with polynomial growth controlled by the fixed Schwartz tails. The weighted near-pair assertion itself is the sufficient target, not a claim of expected density.

At cap \(A=Z^{13},B=Z^{15},C=Z^{17},M=Z^{18},K=Z^5\), \(J=Z^{14},N=Z^{12},JN=Z^{26}\). Target single count \(F=Z^{33}\) requires \(\sum_p E_p(D)\ll Z^{49+o(1)}\), equivalently average \(E_p(D)\ll Z^{32+o(1)}\). The diagonal AB=Z28 per p is harmless. An independent-uniform heuristic would give off count (AB)^2/(JN)=Z30 per p, two powers below the allowed bound; this is not proved or used. Largest square is important for the normalization: choosing smallest square gives shorter joint harmonics and a weaker positive near-pair route.

## Exact low-digit structure, not a spacing estimate

For two actual rows put centered integer numerators
\[
t\equiv p b_1 b_2(\Theta_1-\Theta_2)\pmod{p b_1 b_2},\qquad
D_0\equiv p^2(\Omega_1-\Omega_2)\pmod{p^2}.
\]
These are integer residues, allowing overlap gcd(b1,b2); the product denominator is an exact common denominator, not asserted minimal. More explicitly t is \(b_2(\bar a_1+\bar s_1)-b_1(\bar a_2+\bar s_2)\) with inverse sums represented modulo \(p b_i\). On the central near rectangle \(|t|\ll M B,\ |D_0|\ll pK\). Let \(x_i=\bar a_i\pmod p,y_i=\bar b_i\pmod p\). The exact two low-digit equations are
\[
t\equiv b_2(x_1+y_1)-b_1(x_2+y_2)\pmod p,\quad
D_0\equiv (x_1+y_1)-(x_2+y_2)\pmod p.
\]
For prime p and distinct b labels below p (cap, sufficiently large), the coefficient determinant \(b_1-b_2\) is a unit, so specifying these two low residues determines x1,x2, hence a1,a2 uniquely in their intervals below p. For composite p the linear determinant gcd can be retained, not assumed a unit. Equal b is a separate case. This low map does NOT control the high digits of t, D_0, hence by itself gives no useful near-pair bound at Z32. The main remaining task is an actual joint short-rectangle count, preserving the moving b denominators and both high-digit carries, or a signed estimate stronger than this positive Cauchy reduction.

Independent mathematical AI review passed the sufficient actual weighted largest-square near-pair reduction; the target joint energy is NOT proved. The heuristic expected density is not an input. No external human peer review or endpoint claim.
