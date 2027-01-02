# Single physical factor projection of actual full k gaps

Jan 2. Exact positive enlargement of actual full pair rows with a fixed coprime ordered a pair. This gives a simpler sufficient moving modulus counting target, not a proof of the nonzero term.

## 1. Full gap relation and one-factor positive relaxations

Fix positive distinct coprime \(a_1,a_2\asymp A\), \(L=a_1a_2\), \(d=a_2-a_1\ne0\), \(H_a=a_1+a_2\). The physical pair rows share positive \(b\asymp B,c\asymp C\) with \(q=bc,s=b+c\), \(\gcd(b,c)=1\) and \(\gcd(q,L)=1\). Thus \(q\) is coprime to s, b and c are mutually coprime, and either factor is a unit L. No coprimality of d with b or c is assumed. If actual rows have \(m_i\asymp M,k_i\asymp K,h_i=a_i k_i-m_i,n_i=a_i m_i+1\), their full relations give
\[
q h_i=s n_i+a_i,\quad
q m_i+s=a_i (q k_i-s m_i-1)
\]
and in particular \(q m_i+s\equiv0\pmod{a_i}\) and \(m_i\equiv-\bar a_i-\bar s\pmod q\) (the latter follows from \(q\mid s(a_i m_i+1)+a_i\)). The signed nonzero pair difference t and \(\delta=m_2-m_1\) satisfy
\[
q t+d=L\delta,\qquad s t=a_1h_2-a_2h_1=L u+d m_1-a_1\delta,\quad u=k_2-k_1.
\tag{1}
\]
Indeed the first relation follows from the pair determinant \(t=(a_1h_2-a_2h_1)/s\), using the two qh equations; actual integer t exists because \(q\) is coprime to s. The second follows by expanding h_i. In particular \(t\) is a unit modulo L since \(d\) is. In the actual cap \(0<|t|\ll T=A^2 M/(BC)\), \(|\delta|\ll M\), \(|u|\ll K\), and \(T\ll L,\ Q=BC\gg L\). The same hypotheses with strict power margins suffice for the calculations below.

Reduce the second equation in (1) modulo q. As L is a unit q, \(\delta\equiv d/L\pmod q\). As \(m_1\equiv-\bar a_1-\bar s\pmod q\), the result is
\[
L u \equiv t s+d\bar s+d H_a\bar L\pmod q.
\tag{2}
\]
The identity \(1/a_1+1/a_2=H_a/L\) is modulo q, valid because the denominators are units. No division by d, t or u modulo q is used. Thus one may positively discard the congruence modulo c and retain only
\[
t b c\equiv-d\pmod L,\qquad
t c^2+(d H_a\bar L-Lu)c+d\equiv0\pmod b.
\tag{3b}
\]
Alternatively retain only the larger c factor:
\[
t b c\equiv-d\pmod L,\qquad
t b^2+(d H_a\bar L-Lu)b+d\equiv0\pmod c.
\tag{3c}
\]
These are exact necessary conditions on actual full pairs since b,c, s are the indicated units; the polynomial form follows by reducing s to the other factor and multiplying by its invertible residue. Neither congruence is claimed sufficient for full pair existence. No gcd(d,b), gcd(t,c), gcd(u,q) etc is needed. Keep all physical b,c supports, factorizations, and coprimality in the enlargement. If \(K=o(B)\), each given raw physical (b,c,t) satisfying the first congruence has at most one admissible integer u in the retained short interval, because L is a unit modulo each factor. It is essential that the two u congruences are alternative weaker positive enlargements, not assumed independent.

## 2. Exact positive Poisson and zero ledger

Let \(\mathscr R\) denote the raw physical (b,c,t) in the above dyads with signed \(0<|t|\ll T\), first congruence \(tbc\equiv-d\pmod L\), and \(\gcd(q,L)=\gcd(b,c)=1\). For fixed a pair, \(\#\mathscr R\ll_\epsilon X^\epsilon T(1+Q/L)\ll_\epsilon X^\epsilon M\) in the cap; choose each t unit L, then q in one residue class modulo L, then divisor-many physical factorizations b,c. This upper does not assume a full first lift.

For each raw row let \(f_b=(t c+d\bar c+dH_a\bar L)\bar L\bmod b\), and similarly \(f_c=(t b+d\bar b+dH_a\bar L)\bar L\bmod c\). Equation (3b) or (3c) asks \(u\equiv f_b\) respectively \(f_c\). Choose nonnegative smooth compact bump \(w(u/K)\) at least 1 throughout the true signed u interval, including zero. With normalized Fourier transform \(\widehat w(\xi)=\int w(x)e(-\xi x)\,dx\), the positive count
\[
\mathcal P_j=\sum_{R\in\mathscr R}
\sum_{u\equiv f_j \ (j)} w(u/K)
=\sum_{R\in\mathscr R}\frac K j\sum_{\nu\in\mathbb Z}\widehat w(\nu K/j)e_j(\nu f_j),
\quad j=b\ \hbox{or}\ c,
\tag{4}
\]
is a bound for the number of genuine full rows at this fixed a pair (each has its actual u). The first equality is literal positive counting; original extra masks are dropped only on this positive side. No signed mask is removed on the Fourier side.

The absolute zero term in (4) is \(\ll_\epsilon X^\epsilon M K/B\) or \(X^\epsilon M K/C\). At the cap \(X=Z^{99},A=Z^{13},B=Z^{15},C=Z^{17},M=Z^{18},K=Z^5,T=Z^{12},L\asymp Z^{26}\), the b projection zero term is Z^8 and c projection zero is Z^6. Any one actual pair row count \(O_\epsilon(X^\epsilon Z^8)\) uniform in the fixed a pair is sufficient for the cap self-dependent factorial target \(E\ll X^\epsilon Z^8 S\); this is also sufficient directly for total pair count \(\ll X^\epsilon A^2 Z^8=Z^{34+o(1)}\) since there are \(O(A^2)\) a pairs. This is a cap target. In other boxes compare the literal bound MK/j and the exact inherited row target \(F_0\) from that box's pair-to-C3 transfer, rather than extrapolating these numerical exponents. For the same direct pair count target Tpair, the row target is Tpair/A². No uniform neighboring-box theorem is asserted.

## 3. Exact phase simplification without a fixed-L inverse

For the c projection (b projection symmetric), write the additive frequency in (4) as \(n\bar L\bmod c\). This unit coefficient depends on each row, and one must retain the original smooth harmonic weight when making this relabeling. The unabsorbed numerator from (2) is
\[
e_c\!\left(n[t b+d\bar b+dH_a\bar L-Lu]\right).
\]
Reciprocity on \(\bar b\) and \(\bar L\), using only gcd(b,c)=gcd(L,c)=1, gives
\[
 e_c\!\left(n[t b+d\bar b+dH_a\bar L-Lu]\right)
 =e_c\!\left(n[t b+H_a\delta-Lu]\right)e_b(-n d\bar c)
  e(nd/(bc)).
\tag{5}
\]
To verify, \(e_c(n d\bar b)=e_b(-n d\bar c)e(nd/(bc))\). Also \(e_c(n dH_a\bar L)=e_L(-n dH_a\bar c)e(n dH_a/(Lc))\). The raw congruence \(tbc+d=L\delta\) implies \(d\bar c\equiv-t b\pmod L\); no inverse of d modulo c or b is needed. Thus the L phase equals \(e_L(n H_a t b)=e_c(n H_a\delta)e(-n H_a d/(Lc))\), by the integer identity for δ. The real corrections cancel except the one displayed in (5). This equality retains u as a genuine short variable in the additive detector. In (4), the natural ν harmonic has length j/K; the relabeled n is \(\nu\bar L\bmod j\), which need NOT have that short range. Conversely assigning short n and dropping the actual ν harmonic mask is not justified. Formula (5) is therefore an exact phase identity, not by itself a short signed sum gain. If a completion genuinely provides short n, the remaining real correction is tiny at cap; this must not be assumed for the original Fourier variable.

The exact raw row count and zero mode provide a simpler sufficient one-factor projection. Its nonzero weighted mean (especially because the moving modulus b or c is an actual factor and ν has the coupled unit relabeling above) remains OPEN. No free density of the small u interval or independent residue distribution is inferred.


## 4. Alternative exact reciprocity at the NATURAL short harmonic

The natural harmonic in (4), call it \(\nu\), must not be replaced by a short lift of \(\nu\bar L\). There is instead the following exact form that keeps the original \(\widehat w(\nu K/c)\) and all short harmonic ranges. Starting from \(f_c=\bar L(t b+d\bar b+d H_a\bar L)\pmod c\), apply reciprocity separately:
\[
\begin{split}
e_c(\nu t b\bar L)&=e_L(-\nu t b\bar c)\, e(\nu t b/(Lc)),\\
e_c(\nu d\overline{Lb})&=e_{Lb}(-\nu d\bar c)\,e(\nu d/(Lbc)),\\
e_c(\nu d H_a\overline{L^2})&=e_{L^2}(-\nu d H_a\bar c)\,e(\nu d H_a/(L^2c)).
\end{split}
\]
All moduli are coprime to c by the raw assumptions. Split the middle local phase using gcd(L,b)=1: its L factor is \(e_L(-\nu d\overline{bc})=e_L(\nu t)\) from \(tbc\equiv-d\pmod L\), and its b factor is \(e_b(-\nu d\overline{Lc})\). The first L factor becomes \(e_L(\nu d\bar c^2)\) by the same raw congruence. Finally \(d H_a=a_2^2-a_1^2\), so the product modulus \(L^2=a_1^2a_2^2\) phase separates exactly as \(e_{a_1^2}(-\nu\bar c)e_{a_2^2}(\nu\bar c)\). Thus the complete natural phase is
\[
e_c(\nu f_c)=
e_b(-\nu d\overline{Lc})\,
e_{a_1^2}(-\nu\bar c)\,
e_{a_2^2}(\nu\bar c)\,
e_L(\nu[t+d\bar c^2])\,
e\!\left(\nu\left[\frac{t b}{Lc}+\frac{d}{Lbc}+\frac{d H_a}{L^2 c}\right]\right).
\tag{6}
\]
The b variant interchanges b and c throughout. At the natural c-projection harmonic length \(N_c=C/K=Z^{12}\) the real correction is \(O(Z^{-4+\epsilon})\), for fixed small truncation margin \(\epsilon\); signs or harmonic cutoff do not justify dropping it without an error budget. Formula (6) keeps \(\nu\) itself and the exact smooth harmonic weight, unlike (5). It retains the fixed a-square moduli and quadratic inverse in L; there is no omitted independent local average. The raw t,b,c masks remain coupled.

For the c projection the nonzero signed sum needed at cap has prefactor \(K/C=Z^{-12}\), so a bound \(O_\epsilon(Z^{20+\epsilon})\) for the corresponding weighted sum over \(\nu\ne0\) and raw rows would give the row target Z^8. The raw number of row-frequency tuples is \(O_\epsilon(Z^{30+\epsilon})\), so a genuinely signed power saving is required. A bound for (5) restricted to short \(n\) alone would not establish this natural sum. This correction to the harmonic relabeling is essential.

Independent mathematical AI review passed the stated projection and local formulae; no actual high signed bound or external peer review is claimed.
