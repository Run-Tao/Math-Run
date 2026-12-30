# Dot-C3-10 — Why the affine-cell filter alone cannot yield 10/29

17: research continuation, 2026-12-30. Independent arithmetic subagent and root audit. This is a lower bound for a necessary **relaxed** congruence filter, not a lower bound on actual Carmichael numbers or actual full Korselt tuples.

At the balanced 9/26 box set T=X^{1/26}. Parameters run at scales a∼T³, b,c,h∼T⁴, m∼T⁵, k∼T² (since m/a∼T²). The full Korselt affine-lattice proof C3-08 necessarily uses \(s\mid hb^2+a\) as well as
\[
h(q+as)\equiv s+a\pmod{a^2},\quad q=bc,\quad s=b+c.
\tag{1}
\]
We prove that (1) alone, even with coprime b,c, has too many points at this scale.

**Proposition (relaxed obstruction).** Choose disjoint fixed comparable length intervals for b,c (so b<c) and h, each of length \(\asymp B=T^4\), with variables comparable to B. For odd primes p=a∼T³, the number satisfying (1), gcd(b,c)=1, gcd(p,bc)=1, even gcd(p,s)=1, is \(\asymp T^6\) per p, uniformly. Summing over such p yields \(\gg T^9/\log T\) relaxed triples. Since target \(X^{10/29}=T^{260/29}=T^{9-1/29}\), this disproves any route that merely counts all tuples obeying (1) at this boundary. It does not contradict the full 9/26 theorem or 10/29 conjectural bound.

## 1. Linearize the congruence exactly

For odd p, all halves represent the appropriate residues modulo p². Put x=(b+p)^{-1}, y=(c+p)^{-1} mod p². Then (1) is equivalent to \(h=x+y-pxy\pmod{p^2}\). The map \(L(z)=z+(p/2)z^2\) is bijective (its inverse modulo p² is z−(p/2)z²), and \(L(x+y-pxy)=L(x)+L(y)\). Further \(L((b+p)^{-1})=(b+p/2)^{-1}\). Thus define
\[
f(b)=(b+p/2)^{-1},\qquad g(h)=h+(p/2)h^2\pmod{p^2}.
\]
Exactly \(f(b)+f(c)=g(h)\). No change of variables on the original interval is presumed.

## 2. Fourier count retaining coprimality

Expand via additive orthogonality modulo p² and the Möbius sum \(\sum_{d\mid(b,c)}\mu(d)\), omitting p|d (p∤bc). Set \(L_d=1+B/d\); let \(S_{b,d}(k)\) be the sum of e_{p²}(k f(b)) over b in its interval with d|b, p∤b, and similarly for c. \(S_h(k)\) sums e_{p²}(k g(h)) over h in its interval. The zero term is exactly H/p² times the count of admissible coprime pairs, \(\asymp HB^2/p^2\asymp T^6\) by elementary coprime-pair counting. The Fourier errors after summing over d will be O(T^{5.5+o(1)}).

For k=k0+lp, 1≤k0<p, orthogonality over l kills pairs of b with distinct residues modulo p (f reduction is invertible). If b=dj, write j=r+pv; expansion in a p-lift gives
\[
f(d(r+pv))= f(dr)-p\,d^{-1}r^{-2}v\pmod{p^2}.
\]
When L_d<p there is O(1) multiplicity per residue. Otherwise the absolute inner geometric sum per r is bounded by min(O(L_d/p), O(||k0 d^{-1}r^{-2}/p||^{-1})). The map r→d^{-1}r^{-2} on nonzero residues is at most two-to-one. Summing squares gives O(L_d) (since L_d≤O(B)≪p²); scope of partial periods is handled by the starting residue phase. Thus uniformly k0,
\[
\sum_{l\bmod p}|S_{b,d}(k_0+lp)|^2\ll pL_d,
\]
and similarly for c. Cauchy bounds \(\sum_l |S_bS_c|\ll pL_d\).

For h=z+pv, \(g(h)\equiv g(z)+pv\pmod{p^2}\). The z sum in each full/incomplete block of p consecutive h is a quadratic Gauss sum modulo p with a fractional linear twist e_{p²}(k0 z); completion or elementary partial summation gives O(√p log p) uniformly in l and endpoints (since k0≠0, the quadratic coefficient k0/2 is nonzero). Consecutive full blocks have ratio e_p(k0), giving
\[
\sup_l |S_h(k_0+lp)|\ll \sqrt p\log p [1+\min(H/p+1,\|k_0/p\|^{-1})].
\]
Summing over k0, the total is O(p√p log²p). Therefore the nonmultiples-of-p contribution to the Fourier count is O(√p L_d log²p), for each d. When k=lp≠0, g(h)=h mod p, so |S_h|≪||l/p||^{-1} and |S_bS_c|≪L_d², giving O(L_d² log p/p).

Sum d≤O(B) in absolute value, using ∑L_d≪B log B and ∑L_d²≪B². Error
\[
O(\sqrt p B\log^3 T+B^2\log T/p)=O(T^{11/2+o(1)})=o(T^6).
\]
The main term is positive. Finally if p|s, the number of such b,c is O(B²/p+B)=O(T^5); h is unique in its interval because H<p² and L is bijective (equivalently the original congruence determines h), so these can be removed. This proves proposition. Summing over \(\gg T^3/\log T\) primes in a fixed dyadic interval by the prime number theorem completes the obstruction.

## 3. Meaning for the recurrence

At the e_k balanced scale let Y=X^{1/[2(20+3k)]}; A=Y^{k+4}, B=C=H=Y^{k+6}, M=Y^{k+8}, K=M/A=Y⁴. Normalized affine widths U,V,W are all Y² and P/A=Y^{2-k}. Thus k=2 is the genuine transition; counting sparse translates more accurately may help k>2, but cannot lower the original boundary at k=2. This proposition supplies actual relaxed solutions, not just a bad linear programming witness. Any repeatable proof of the user's e_k recursion must use further arithmetic such as s-divisibility (or another truly independent constraint) at this transition.

Status: rigorous relaxed lower bound, not a lower bound for C3; 10/29 remains open.
