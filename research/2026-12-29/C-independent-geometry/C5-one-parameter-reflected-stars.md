# C5. One scalar parameter for simultaneous reflected prime constellations

Independent route C • 2026-12-29. An unconditional deduction from a published finite-complexity theorem, with a separately identified preprint improvement. This is not a proof at parameter zero or a claim of literature priority.

## Theorem (uniform mean-square local-to-global law)

Fix \(s\ge1\) and distinct **nonzero** integers \(c_1,\ldots,c_s\) of bounded size. Allow arbitrary even integers \(F_i\in[X,11X/10]\), including repetitions, as \(X\to\infty\) through integers. Put \(I=(3X/8,7X/16]\), \(V=|I|=X/16\) (real length), \(M_i(j)=F_i+c_i j\), and \(\vartheta(n)=1_{n\ {\rm prime}}\log n\), zero at nonpositive \(n\). For each \(j\) set
\[
 A(j)=V^{-1}\sum_{n\in I\cap\mathbb Z}\vartheta(n)\prod_{i=1}^{s}\vartheta(M_i(j)-n).
\]
Thus a contributing \(n\) is **the same true prime for all centers** \(M_i(j)\). Let \(m=s+1\). For each prime \(p\) put
\[
 \nu_p(j)=|\{0,M_1(j),\ldots,M_s(j)\}\bmod p|,\qquad
 b_p(j)=(1-1/p)^{-m}(1-\nu_p(j)/p).
\]
At nondegenerate \(j\) (all the integer roots \(0,M_1(j),\ldots,M_s(j)\) are distinct), put \(\mathfrak S(j)=\prod_p b_p(j)\); at the finitely many degenerate indices define it to be zero by convention. Write \(\mathbb E_H=H^{-1}\sum_{1\le j\le H}\) with integer \(H\). For fixed \(\epsilon>0\), uniformly in the prescribed intercepts, in the nonempty range
\[
 X^{5/8+\epsilon}\le H\le X^{1-\epsilon},\qquad
 \mathbb E_H\,|A(j)-\mathfrak S(j)|^2=o(1). \tag{1}
\]
Here the input is the **published** Matomäki–Shao–Tao–Teräväinen, [*Higher uniformity of arithmetic functions in short intervals I*, Thm 1.7](https://www.cambridge.org/core/journals/forum-of-mathematics-pi/article/higher-uniformity-of-arithmetic-functions-in-short-intervals-i-all-intervals/6DF08E2A3EFABB2DD0DA6CDA38649B18).

**Separate input:** The same deduction gives (1) for \(X^{3/5+\epsilon}\le H\le X^{1-\epsilon}\) using the stated Thm 1.8 of Matomäki–Pandey–Pliego–Teräväinen–Wang, [arXiv:2610.09567v1](https://arxiv.org/html/2610.09567v1), an October 2026 preprint. The new exponent belongs to that input; it is not proved in this note. No \(1/3\)-exponent is asserted: the published almost-all-interval result for arithmetic progressions in the primes is not being substituted without a proof for these moving reflected intercepts.

**Positive consequence.** Call \(j\) admissible if \(\nu_p(j)<p\) for every prime \(p\le m\); no larger prime can obstruct. Uniformly at nondegenerate admissible \(j\), \(\mathfrak S(j)\ge c_s>0\). Thus all but \(o(H)\) of the admissible \(j\)'s have \(\gg_s X/\log^{s+1}X\) common primes. For inadmissible \(j\) the central prime count is zero for large \(X\). If there is some admissible residue of \(j\bmod B_0\) with \(B_0=\prod_{p\le m}p\), there are \(\gg_s H\) admissible \(j\)'s. For arbitrary even targets one can **choose** distinct positive even slopes bounded in terms of \(s\) so that \(j=1\bmod B_0\) works: take distinct positive lifts \(c_i\equiv-F_i\bmod \operatorname{lcm}(2,B_0)\). This is an optional design, not an assumption for (1).

Compared with C3's \(s\) independent small displacements under GRH, this uses only *one* displacement parameter \(j\) and no RH; its window is much larger. It is not an improvement in all parameters.

## 1. Precise finite-complexity input and the box reduction

The cited short-box theorem counts a bounded collection of affine forms of \(\Lambda\) over any convex subbody of \((X,X+H]^d\). Pairwise linearly independent gradients, bounded coefficients and intercepts \(O(X)\) suffice; the error is \(o(H^d)\) uniformly over these choices for fixed bounds. The main term is the positive real volume times the product over primes of normalized local nonvanishing densities.

For \(\mathbb E_H A\) use variables \(n,j\); for \(\mathbb E_H A^2\) use \(n,n',j\). A first row has gradients \((1,0),(-1,c_i)\). For two rows in three variables use \((1,0,0),(0,1,0),(-1,0,c_i),(0,-1,c_i)\). Distinct nonzero \(c_i\) ensure no two of these gradients are proportional over \(\mathbb Q\). This remains so after replacing \(j\) by \(u+B t\) for a fixed positive modulus \(B\). All counts may equivalently use \(\Lambda\): at fixed \(j\), each one-coordinate proper prime-power exception affects \(O_s(\sqrt X\log X)\) choices of \(n\), since all forms have slope \(\pm1\) in \(n\) and size \(O(X)\). Its normalized log-weight error is \(O_s(X^{-1/2}\log^{s+2}X)\); even after taking squares this is negligible since \(A\ll_s\log^m X\).

Split each long \(n\)-interval into \(O(X/H)\) intervals of side at most \(H\), using short last rectangles as convex subsets too. Translate all variables by **integers** into \((X,X+H]\); the affine intercepts stay \(O_{s,c,B}(X)\), and the true arguments stay positive and comparable to \(X\) on the specified domain. Congruence splitting \(j=u+B t\) for a fixed modulus makes the free \(t\)-interval of length \(H/B\); it is still a convex subbox of a size-\(H\) box. Harmless endpoints cost \(o(1)\) in the normalized moments. Translations preserve local densities. Summing the uniform errors over at most \(O((X/H)^k)\) boxes when \(k=1,2\) long variables are present and dividing by \(V^k H\) gives \(o_{s,c,B,\epsilon}(1)\). This check is essential: the original rectangles are not all side \(H\).

## 2. Moment identities and the truncated predictor

Write a bar for averaging a function of \(j\) modulo a single prime. Put \(Z=\prod_{p\le z}p\) and \(B_z(j)=\prod_{p\le z}b_p(j)\), with \(z\) fixed during the limit in \(X\). Direct finite-field conditioning gives
\[
 \begin{aligned}
 \mathbb E_H A(j)^2 & = \prod_p\overline{b_p^2}+o(1),\\
 \mathbb E_H A(j)B_z(j)&=
 \prod_{p\le z}\overline{b_p^2}\ \prod_{p>z}\overline{b_p}+o_z(1),\\
 \mathbb E_H B_z(j)^2&=\prod_{p\le z}\overline{b_p^2}+O_z(1/H).
 \end{aligned} \tag{2}
\]
For the first line, choose \(j\bmod p\), then the two independent base coordinates \(n,n'\bmod p\) give the square of the same conditional local factor. For the second, split \(j=u\bmod Z\): local factors in the first-moment problem are \(b_p(u)\) at \(p\le z\), and \(\overline{b_p}\) elsewhere since \(Z\) is then a unit. Multiplying by \(B_z(u)\) and averaging over \(u\) gives the claimed expression by CRT. The final identity is the mean of a fixed-period function; all errors uniform in the moving \(F_i\).

Once \(p\) exceeds a constant depending only on the slopes and \(s\), the coefficients \(c_i,c_i-c_k\) are units modulo \(p\). At most \(s+\binom s2\) residues \(j\) can cause any root collision, irrespective of the intercepts. Elsewhere \(b_p(j)=1+O_s(p^{-2})\); in the exceptional residues \(b_p(j)=1+O_s(1/p)\). It follows that \(\overline{b_p},\overline{b_p^2}=1+O_s(p^{-2})\) at all such primes. Small prime factors are bounded in terms of \(s,c\); if some average factor vanishes, the identities (2) still apply. Expanding the square in (2) shows
\[
 \limsup_{X\to\infty}\ \sup_{F,H}\ \mathbb E_H |A(j)-B_z(j)|^2
 \ll_{s,c} 1/z .\tag{3}
\]
This is a *second-moment* conclusion, not an inference that a first-moment lower bound holds at most indices.

## 3. True infinite local series and its tails

The possible degeneracies \(M_i(j)=M_k(j)\) occupy \(O_s(1)\) integer \(j\)'s (and \(M_i(j)>0\) for large \(X\)). Their contribution can be discarded as \(O_s((\log X)^{2m}/H)\) for \(A\), and \(O_z(1/H)\) for \(B_z\). Elsewhere take the list \({\cal D}=(M_i(j);M_i(j)-M_k(j),\ i<k)\) of nonzero, bounded-size-in-\(X\) root differences. Each is a nonconstant affine function of \(j\) with a fixed bounded coefficient. Away from their prime divisors the local factor equals \(1+O_s(p^{-2})\); hence the defining product converges, possibly to zero from a finite local obstruction.

Both \(B_z(j)\) and \(\mathfrak S(j)\) are bounded by \(O_s(1)\prod_{D\in{\cal D}}\kappa(|D|)\), with \(\kappa(n)=n/\varphi(n)\). This follows from \(1-\nu/p\le(1-1/p)^\nu\) and charging the deficit \(m-\nu\) to colliding root pairs (as in C4). This majorant has **uniformly bounded moments of every fixed order in \(j\)** away from degeneracies. Indeed for one linear difference, primes dividing its fixed slope may be omitted at bounded cost. For \(p>H\) the log contribution is \(O_{s,c}((\log X)/H)\); at \(p\le H\) expand the \(b\)-th power using weights \(v_p=(1-1/p)^{-b}-1=O_b(1/p)\) and use \(\#\{j\le H:d\mid D(j)\}\le H/d+1\) for squarefree divisors coprime to the slope. The mean is bounded by \(O_{b,c}(1+(\log(2H))^b/H)\). Hölder handles all differences together.

At \(p>z\) large the logarithmic deviation of the tail from 1 is bounded in absolute value by
\[
 C_s/z+C_s T(j),\qquad T(j)=\sum_{D\in{\cal D}}\ \sum_{\substack{p>z\\p\mid D}}\frac1p .
\]
Take \(z\) above all exceptional slope primes and \(m\). Counting at \(z<p\le H\) as above, and bounding the remaining contribution by \(O_s((\log X)/H)\), gives \(\mathbb E_H[1_{\rm nondeg}T]\ll_{s,c}1/z+O_{s,c}((\log X)/H)\). If a small prime obstruction makes \(B_z=0\), the full series also vanishes, so no logarithm of zero is needed. On \(T\le z^{-1/3}\) the tail multiplies by \(1+O_{s,c}(z^{-1/3})\); on the complement Markov and the uniform fourth-moment majorant give vanishing squared contribution as \(z\to\infty\), by Cauchy–Schwarz. Therefore
\[
 \lim_{z\to\infty}\limsup_{X\to\infty}\sup_{F,H}\ \mathbb E_H|B_z(j)-\mathfrak S(j)|^2=0.
\]
Together with (3) this proves (1). For admissible nondegenerate \(j\), the lower bound on \(\mathfrak S(j)\) follows by multiplying the finitely many positive small factors and \((1-m/p)(1-1/p)^{-m}\) for large primes; the latter Euler product converges to a positive constant. Each actual star term has log weight \(O_s(\log^m X)\), giving the claimed true-prime counts.

## Where the argument stops

Taking a slope \(c_i=0\) makes one pair of gradients proportional and places the **specified center** \(F_i\) directly in the pattern. A conclusion asserting true stars for each large \(F_i\) in this case would imply strong Goldbach for all sufficiently large even integers; the cited theorem does not allow this. Taking two equal slopes with distinct intercepts forces two reflected primes at a prescribed difference; choosing difference 2 and infinitely many large bases would force infinitely many twins. At \(j=0\) itself there is no averaging coordinate left and (1) cannot eliminate an individual exception. This explains a specific boundary, not a general impossibility proof.

Related but not identical: [Matomäki–Radziwiłł–Shao–Tao–Teräväinen, *Higher uniformity ... II*, Thm 1.5](https://link.springer.com/article/10.1007/s00222-026-01408-6), for prime progressions with one averaging variable. Run **node verify-C5.mjs** for exact small cases of rank checks, local conditional first/doubled moments, CRT products and obstructions. No analytic or Lean verification claimed by these finite checks.

