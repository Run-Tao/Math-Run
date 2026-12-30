# Dot-C3-15 — Swarm round 4: exact structures, obstructions, and the next uniform target

2026-12-30. User explicitly wants a real repeatable mathematical mechanism toward 1/3, not matching a preselected sequence. Following independent research and cross-referee exchange. None of the below produces a new global exponent beyond C3-14 (58/169).

## 1. A concrete joint character-sum target

At the troublesome scale X=T^35, (A,B,C,M,H,K)=(T⁴,T⁵,T⁵,T⁷,T⁶,T³), the raw affine candidate expectation per fixed h,k equals AC/H=T³, the same as the Weil completion error √H=T³. Even a fantasy probe-free separate-modulus error is KH^{3/2}=T¹², greater than X^{1/3}=T^{35/3}. The raw candidate count is bounded by \(X^\varepsilon(MC+KH^{3/2})\) using C3-14. Use a common probe pool of primes P, dropping probes dividing 2h for each h (the number dropped is polynomial-size divisor bound). Keep signs and add over h,k before taking off-diagonal absolute values. Choosing \(P\gtrsim\max((MC+KH^{3/2})/X^{1/3},\log^3 X)\) controls the diagonal. A precise noncircular next sufficient estimate is
\[
P^{-2}\sum_{\ell\ne r}
\left|\sum_{\substack{a,s,h,k\ {\rm congruence\ candidates}\\(\ell r,2h)=1}}
\chi_{\ell r}\big(G(a,s)\big)\right|
\ll_\varepsilon X^{1/3+\varepsilon}.
\]
At this scale P=T^(1/3); current absolute-per-h non-diagonal estimate T¹²P²=T^(38/3) misses by a factor T. The expected zero-mode contribution T¹²/P²=T^(34/3) is smaller than the target; no contradiction with the proposed signed average. Finite tests suggesting aggregate sign cancellation are diagnostics, not a theorem. This task is distinct from optimizing any rational fraction: a uniform improved average or induction must yield a provable improvement of this bound.

## 2. Joint near-collisions and exact pruning

For \(d_i=1+k a_i^2,\ f_k(a)=-a/(1+k a^2)\pmod h\), consider distinct or equal a_i with unit denominators and centered difference \(f_k(a_1)-f_k(a_2)\equiv v\bmod h,\ |v|\le V\). Then
\[
h\mid v d_1d_2-(a_2-a_1)(1-k a_1a_2).
\]
For positive integers a_i,k, the underlying rational values -a_i/d_i belong to [-1/2,0), so the polynomial difference is zero only when v=0 and a_1=a_2; the other rational equality would require k a1 a2=1. Count h by divisor bound. Therefore the joint near-collision count over h,k,a1,a2,v is \(\ll_\varepsilon X^\varepsilon[HKA+KA^2(2V+1)]\). This does not prove discrepancy at the relevant arc: a set of A evenly spaced points in one quarter of a circle has excellent pair-spacing upper bounds yet a nonzero first Fourier coefficient of size ≫A. Positive Fejér estimates alone retain a large zero-mode.

Independently, full tuples satisfying any of gcd(a,h), gcd(k,h), gcd(a,k)≥D, or lcm(gcd(a,h),gcd(k,h))≥D, have count \(\ll_\varepsilon X^\varepsilon AK(C/D+1)\) for 1≤D≤min(A,K,C). For fixed a,k, h divides ts+a (t=1+a²k); gcd(a,h)|s and gcd(k,h)|a+s. Fixed large common divisors restrict s to one compatible CRT residue class, and h has O(X^ε) divisor choices; sum over divisors of ak. For gcd(a,k)≥D count (a,k) by Σ_{d≥D}AK/d². At hard box D=T^(1/3) controls this sector at endpoint T^(35/3). The remaining problem is the low-gcd sector.

Another route discards near equality b,c or a finite set of rational slope strips; see the original strip count C3-01. For fixed a,k,d=c−b, s=b+c, Q_2=s²+4as−d²>0. Then \(h Q_2=4(ts+a)\), so Q_2 divides the nonzero integer \(16(t²d²+4a²t−a²)\), each divisor determining at most one positive s. Thus d≤D contributes \(O_\varepsilon(X^\varepsilon AKD)\). At D=T^(14/3) this also reaches T^(35/3) in the hard box. These are local rigorous deletions, not a global proof.

## 3. Complete joint prime-modulus Fourier lemma and its optimality

For odd prime p, the congruence \(s(1+ka²)=-a\pmod p\) consists of the unit chart a,s≠0, where x=1/a,y=1/s and k=−x²−xy, plus the line a=s=0. Its unnormalized Fourier transform at any nonzero frequency (u,v,w) is O(p). In fact for v=0 it is
\((p1_{u=0}-1)(p1_{w=0}-1)+p\).
If v≠0,w=0, sum over y first to get −1 for each x. If v≠0,u=0,w≠0, complete the quadratic Gauss sum in x then apply the one-variable Weil bound to a phase proportional to \(v y²/4+w/y\). When uvw≠0, use the torus phase \(u/x-vx²-vxy+w/y\); its Newton polygon vertices are (-1,0),(0,-1),(2,0),(1,1), adjacent determinants ±1 or ±2, nondegenerate faces for odd p, origin interior, normalized volume 6. The Denef–Loeser complete exponential-sum theorem gives ≤6p (primary reference https://webusers.imj-prg.fr/~francois.loeser/inv91.pdf ). Independent review on 2026-12-30 verified Theorem 1.3 of Denef–Loeser directly: the origin is strictly interior, each vertex exponent is nonzero modulo odd p, and along each edge the two exponent vectors have determinant ±1 or ±2. Hence the logarithmic derivatives have no common zero on the torus over the algebraic closure. The rank is the normalized volume 6 and Frobenius weight is 2, giving the bound 6p. This checks the complete sum only, not a signed incomplete average.

Moreover total Parseval energy is p³(p²−p+1), since the surface has p²−p+1 points. Zero mode and O(p²) coordinate hyperplane frequencies together remove O(p⁴). Thus \(\sum_{uvw\ne0}|\widehat F(u,v,w)|²=p^5+O(p^4)\), and the O(p) complete scale cannot uniformly improve on these frequencies. Joint completion is promising only with additional signed/incomplete average; generic full completion and probe costs do not automatically lower the bound.

Using higher even moments of probes without signed cancellation also does not induce an improved exponent: the diagonal scales W/P^r, the generic all-distinct-prime term with the same flat-column absolute estimate scales V P^{2r}; replace U=P^r and obtain the identical optimization W/U+V U² for every fixed r. This is an obstruction to that proof strategy, not a general sieve limitation.

## 4. A genuinely geometric reformulation, and limits of an elementary descent

Divide the full equation by abc, set x=1/a,y=1/b,z=1/c:
\[
xy+xz+yz+m(x+y+z)=k.
\]
Equivalently, \(\sum_{\rm cyc}(x+m/2)(y+m/2)=k+3m²/4\): rational points on a translated quadric with very particular reciprocal-integer coordinates.

For actual Carmichael n, m is even. Define E=3(m/2)²+k. In the imaginary quadratic order choose \(\zeta=(m+i\sqrt{3m^2+4k})/2\), so ζ²=mζ−(m²+k). The coefficient of ζ in \(\prod_{u=a,b,c}(1+u\zeta)\) is precisely \(a+b+c+m(ab+bc+ca)-kabc\). Thus the full equation is exactly that the product is a negative rational integer. Taking norms gives
\[
\prod_{u=a,b,c}(1+mu+(m^2+k)u^2)=[(m^2+k)(ab+bc+ca+mabc)-1]^2.
\]
This is an independent geometric interpretation, not a count bound. In generic hard boxes k≤m/2, the only rational root of the diagonal polynomial \(v(kv²-3mv-3)\) is 0 because (3m)²<9m²+12k<(3m+1)². A simultaneous fractional-linear variable transformation returning the *whole* trilinear family to itself must fix 0, so in reciprocal coordinates it reduces to \(x=\rho x'+\sigma\), similarly y,z. Then \(m'=(m+2\sigma)/\rho,\ k'=(k-3m\sigma-3\sigma²)/\rho²\), and \(3m'^2+4k'=(3m²+4k)/\rho²\). Thus squarefree part of E is invariant when m,m' are even. If E is squarefree and the target hard regime has k'≤m'/2, then E'≥E, which forces m'≥m (check spacing of even m using \(3(m-2)^2/4+(m-2)/2<3m²/4\)). No uniform rational-Möbius descent through smaller positive m in that case. Example true tuple (a,b,c;m,k)=(3,19,40;34,14) has E=881 prime and n=103·647·1361=90,698,401. This is a specific obstruction, not an impossibility theorem for all geometric methods.

A partial field-sector bound is nonetheless available: write E=dv² with d squarefree. For d≤J, fixed d,k, the norm equation \(N(3m/2+v\sqrt{3d})=-3k\) has at most \(X^\varepsilon\) solutions of polynomial size: in the quadratic field, at most divisor-many ideals with norm 3k and O(log X) unit associates (and for d=3 use difference of squares). For fixed m,k, a is in an interval of length O(1+A²/B) around m/k because ak−m≈AM/B; for fixed a,m,k the old divisor factorization gives X^ε completions. So this sector has count \(\ll X^\varepsilon KJ(1+A^2/B)\). At T^35, d≤T^(17/3) suffices for the endpoint in this sector. General field discriminants can be much larger; no uniform endpoint follows.

## 5. No false independent second square

The quadratic discriminant Δ=s²−4q of the ordered pair b,c is generically nonsquare in base function field Q(a,h,k,s), having a simple pole at h=0. Any rational expression u(b,c) with conjugate u(c,b) satisfies \(u(b,c)-u(c,b)=(b-c)R\) for base-field rational R. Thus the discriminant from this pair's trace/norm is Δ R² and yields the same generic square class at good probes. Merely reparametrizing the same pair cannot yield another independent square filter. New genuinely arithmetic information remains necessary.

Status: all elementary statements above reviewed; the Denef–Loeser complete-sum application has also passed independent internal review against the original theorem. No recursive implication to 1/3 proved.
