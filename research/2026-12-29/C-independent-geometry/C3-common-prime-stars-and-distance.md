# C3. Simultaneous Goldbach near-centers with a common actual prime, and a tail bound at prescribed centers

Independent route C • 2026-12-29. Two distinct conditional results: Theorem 1 freezes **one displacement vector for many common primes**; Theorem 2 allows the displacements to vary with the prime and treats unboundedly many specified centers. No claim about zero displacement, no Hardy–Littlewood prime tuple conjecture used, and no priority claim.

## Theorem 1: fixed-size actual prime stars in sparse congruence channels (Dirichlet GRH)

Fix \(s\ge1,\ 0<\epsilon<1,\ 0<\eta<1/2\). Let \(X\) be large, \(L=\log X,\ \ell=\log\log(10X)\), and let \(X\le F_1\le\cdots\le F_s\le 11X/10\) be any even integer targets (allowed to coincide). Take \(2\le W\le X^{1-\epsilon}\) even, \(\phi=\varphi(W)\), and
\[
 A=\{a\bmod W:(a\prod_i(F_i-a),W)=1\},\quad k=|A|,\quad S=Wk/\phi^2.
\]
Require \(k>0\); this is genuinely necessary for central stars at the given residues. Set
\[
 J=\Big\lceil C_s\frac{L^2}{\eta S}\Big\rceil,\quad h=JW,\quad
 1\le j_i\le 2J,\quad M_i=F_i+W\big[3(i-1)J+j_i\big].
\]
There exist \(\lambda_s>0,\delta_{s,\epsilon}>0\) such that, for at least \((1-\eta)k\) choices of \(a\in A\), at least \(\delta_{s,\epsilon}(2J)^s\) displacement vectors \(\mathbf j\) have
\[
 \#\{p:\ p\equiv a\bmod W,\ X/3\le p\le X/2,\ 
       p,\ M_1-p,\ldots,M_s-p\text{ all prime},\
       X/2\le M_i-p\le 4X/5\ \forall i\}
 \ \ge\lambda_s\frac{X W^s}{\phi^{s+1} L^{s+1}}.\tag{1}
\]
Further, at least \(\delta_{s,\epsilon}(2J)^s/4\) vectors satisfy (1) for at least \(\delta_{s,\epsilon} k/4\) residue channels each. The centers within a vector are strictly increasing, so all reflected primes for one \(p\) are distinct. Every successful vector is a single collection of **fixed integers** \(M_1,\ldots,M_s\) shared by all contributing \(p\); this is stronger than separate near-representations of the \(F_i\). For \(W=2\), ζ-RH alone suffices, \(M_i-F_i=O_{s,\eta}(L^2)\), and there are \(\gg_s X/L^{s+1}\) common \(p\) for each successful vector.

### Proof

**Local scale.** If \(\nu_p=|\{0,F_1,\ldots,F_s\}\bmod p|\), then \(k=W\prod_{p\mid W}(1-\nu_p/p)\) and \(k>0\) iff \(\nu_p<p\) for all \(p\mid W\). Set \(m=s+1\). The ratio \((1-\nu_p/p)/(1-1/p)^m\) is at least \(1-O_s(p^{-2})\) for \(p>2m\); for the finitely many smaller primes local admissibility gives a positive lower bound depending only on \(s\). Therefore
\[
 c_s(\phi/W)^{s-1}\le S\le W/\phi,\qquad
 L^2/\ell\ll_{s,\eta} J\ll_{s,\eta}L^2\ell^{s-1}.
\]
The offset blocks are \(o(X)\) uniformly in \(W\). For sorted targets,
\(M_{i+1}-M_i\ge (J+1)W>0\), including when the unshifted targets coincide.

**A positive integral with no high-moment assumption.** Use the true-prime Dirichlet-GRH window estimate from [C1, §2](C1-prime-bicliques-GRH.md):
\[
 \sum_{(b,W)=1}\int_{u\asymp X}|\theta_b(u,h)-h/\phi|^2du\ll Xh L^2
\]
on each fixed macroscopic range, where \(\theta_b(u,h)=\sum_{u<p\le u+h,p\equiv b(W)}\log p\). Put \(I=[3X/8,7X/16]\), \(v=h/\phi\). For row \(a\), use simultaneously the left function \(\theta_a(t,h)\), \(t\in I\), and all right functions
\[
 \theta_{F_i-a}\big(F_i-t+3(i-1)h,h\big).
\]
All arguments stay in a fixed macroscopic compact interval, and each \(a\mapsto F_i-a\) injects \(A\) into the unit residues. The sum over \(a\) of the \(s+1\) squared \(L^2(I)\) errors from \(v\) is \(\ll_s X h L^2\). Except for at most \(\eta k\) rows their combined errors are \(\le |I|v^2/8\), by the choice of \(J\). In each good row the measure of \(t\) where *any* window value is \(<v/2\) is \(\le4(|I|v^2/8)/v^2=|I|/2\). Hence the integral of the product is \(\ge (|I|/2)(v/2)^{s+1}\). This step uses pointwise nonnegativity and a union bound; it does **not** try to bound a high product by individual \(L^2\) norms.

On expansion, the left prime \(p\) lies in \((t,t+h]\). Every right prime \(q_i\) lies in \((F_i-t+3(i-1)h,F_i-t+(3(i-1)+1)h]\). Thus \(p+q_i\) belongs to \((F_i+3(i-1)h,F_i+(3(i-1)+2)h]\) and is congruent to \(F_i\bmod W\), giving exactly the indicated grid. All original central range restrictions hold for \(X\) large. Each prime tuple occupies \(t\)-measure at most \(h\) by the left window alone. Write \(R_{a,\mathbf j}\) for (1)'s count with weight \((\log p)\prod_i\log(M_i-p)\) per term, and \(D=X W^s/\phi^{s+1}\). We have
\[
 \frac1{(2J)^s}\sum_{\mathbf j} R_{a,\mathbf j}\ge c_sD.\tag{2}
\]

**Uniform upper bound; no loss of a growing singular factor on average.** For a fixed vector use the \(m\)-linear sieve detailed in [C2](C2-selective-prime-deletion.md) and C1 §4, now with \(n=p=a+Wt\), \(m\) coordinates \(p,M_i-p\); all \(\asymp X\), all in reduced classes at primes dividing \(W\). The distinct roots \(0,M_1,\dots,M_s\) have product of differences
\[
 \Delta=\prod_i M_i\prod_{i<k}(M_k-M_i)>0.
\]
Sieving only primes \(>2m\) (smaller ones can be discarded at constant cost), exactly \(m\) classes are forbidden at primes not dividing \(W\Delta\); at primes dividing \(\Delta\) but not \(W\) at least one class is forbidden. At primes dividing \(W\) no class is forbidden. Applying the quadratic upper sieve on an interval of length \(O(X/W)\), and then multiplying by at most \(L^m\), yields
\[
 R_{a,\mathbf j}\ \ll_{s,\epsilon} D\,\prod_{d\in{\cal D}} H(d),\qquad
 H(d)=\prod_{\substack{p\mid d,\ p\nmid W\\p>2m}}(1-1/p)^{-s},\qquad
 {\cal D}=(M_i;\ M_k-M_i,\ i<k).
\]
Indeed the relative local losses from \(\Delta\) are at most \((1-1/p)^{-s}\), while the full local \(W\) loss is already in \(D=(X/W)(W/\phi)^{s+1}\). Repeating a prime factor across different \(d\)'s only enlarges the bound.

Let \(b=|{\cal D}|=s(s+1)/2\), \(Y=2J\). Each \(d\) is nonzero and \(O_s(X)\), and **after fixing all grid coordinates except one suitable coordinate** it equals \(B+Wj\) or \(B-Wj\) for that coordinate. For every such coefficient offset,
\[
 Y^{-1}\sum_{1\le j\le Y} H(|B\pm Wj|)^{2b}\ll_s1 .\tag{3}
\]
The products here contain no zero because the boxes are separated. For \(p>Y\), the logarithmic contribution from prime divisors is \(O_s(L/Y)=O_s(1)\). For \(2m<p\le Y,\ p\nmid W\), expand over divisors with multiplicative weights \(v_p=(1-1/p)^{-2bs}-1=2bs/p+O_s(p^{-2})\). As each divisor is coprime to \(W\), its frequency is \(\le1/d+1/Y\). Bounding by the two expanded Euler products gives \(O_s(1+(\log(2Y))^{2bs}/Y)=O_s(1)\). Hölder with \(b\) equal exponents now proves
\[
 (2J)^{-s}\sum_{\mathbf j}(R_{a,\mathbf j}/D)^2\ll_{s,\epsilon}1
\]
in every row. No independence between the discriminant factors is required.

**Density.** Cauchy applied to (2) and the second moment gives a positive density \(\delta_{s,\epsilon}\) of cells of weight \(\ge\lambda_s D\) in a good row, by choosing \(\lambda_s=c_s/2\). Each term weighs at most \(L^{s+1}\); the count is thus (1). Double-counting incidences, using \(1-\eta>1/2\), gives the stated positive density of vectors with positive density of common residue labels.

## Theorem 2: distance from the specified reflections to the next prime (ζ-RH only)

Let \({\cal I}=[3X/8,7X/16]\), \(1\le h\le X/32\), and let \(F_1,\ldots,F_r\) be *any* even integers in \([X,11X/10]\) (no fixed-\(r\) asymptotic). For a true prime \(p\in{\cal I}\), define
\[
 d_i(p)=\min\{q-(F_i-p): q\text{ prime},\ q>F_i-p\}.
\]
This is **strictly positive** even if \(F_i-p\) itself is prime. Under RH,
\[
 \#\{p\in{\cal I}:p\text{ prime},\ \max_{i\le r}d_i(p)>2h\}\ \ll\ \frac{r X\log X}{h},\tag{4}
\]
with an **absolute** implied constant. By the prime number theorem on \({\cal I}\), the fraction of bad left primes is \(O(rL^2/h)\). In particular if \(rL^2/h=o(1)\) almost every central prime is a common left summand for near-hits of every target within distance \(2h\). Taking \(h=C(r+1)L^2\le X/32\) for a large absolute \(C\) already gives a fixed positive proportion. The choices \(q_i\), hence the actual positive displacements, are allowed to depend on \(p,i\); the \(q_i\) need not be distinct here.

Proof. It suffices to show (4) for one \(F\) and use the union bound. Set \(I'=[3X/8-h,7X/16]\), and let \(B\subset I'\) be those \(t\) for which the reflected prime window \((F-t,F-t+h]\) is empty. C1 §2 at modulus 1, with \(\theta(u,h)=\sum_{u<p\le u+h}\log p\), gives \(|B|\ll XL^2/h\). If the left prime \(p\in{\cal I}\) is bad, every \(t\in[p-h,p)\) belongs to \(B\): its reflected window is contained in \((F-p,F-p+2h]\). The left window counts \(p\) throughout this set. Other primes contribute nonnegative weights. Integrating and applying Cauchy gives
\[
 h\sum_{p\ {\rm bad}}\log p\le \int_B\theta(t,h)\,dt
 \le h|B|+
 \big(|B|\int_{I'}|\theta(t,h)-h|^2dt\big)^{1/2}
 \ll XL^2 .
\]
The log weight of each central prime is \(\asymp L\); this proves (4). If \(rL^2/h\gg1\), (4) may be weaker than the trivial bound. No statement that the first strictly positive distance is zero is possible, nor does (4) count exact matches at \(F_i\).

## Interpretation and checks

C1 gives near-centers individually. Here the first theorem locks an entire displacement vector, with many left primes belonging to **all** targets simultaneously; the second instead bounds the tail for distances evaluated at the original targets, but its displacements vary. Neither conclusion replaces a prescribed shift by zero. For \(s=1\), the background for the \(\log^2 X\) scale is the classical RH theory of Goldbach numbers in short intervals; see [Languasco–Perelli](https://www.numdam.org/item/AIF_1994__44_2_307_0/) and [Goldston](https://www.cambridge.org/core/journals/glasgow-mathematical-journal/article/linniks-theorem-on-goldbach-numbers-in-short-intervals/F73ED944781B38B244B14ADD72AD7B24). No literature priority claim for the multicenter formulation.

Run **node verify-C3.mjs** for exact finite tests of ordering, shared tuples, distinctness, channel counts, integrated-window combinatorics and thickened empty-window witnesses. The JSON receipt does not test RH or prove the asymptotics. No Lean certification asserted.

