# C3-324: Variable-offset carrier sparsity at the \(\boldsymbol{H/B}\) scale

January 1, 2027. A restricted absolute bound in the smooth homogeneous radial representation of C3-311. Unlike a fixed list of offsets, the allowed offset grows as a power of the box scale. No distribution of generic larger offsets is assumed.

Use the reviewed adjacent boxes, \(D=1+a^2k\), \(s=b+c,E=bc+as,t=hE-Ds\), \(h\asymp H=BK\rho^2\), \(U\asymp B^2/R\), \(B\ll R\lesssim L=B\rho^{-1/3}\), \(0\le\delta\le.1\). The normalized carrier weights obey arbitrary fixed power decay in \((1+|t|/U)\), with amplitude \(O(R/L)\), in the smooth radial representation. Here \(H/B\asymp K\rho^2\ll U\) on the named scales. Fix any nonzero integer \(e\) of bounded height independent of \(X\), and a fixed constant \(C>0\).

**Proposition.** The modes for which there exists an integer offset \(c\) with
\[
 0<|c|\le C H/B,\qquad h\mid eD-c
\]
have an endpoint-compatible absolute contribution to the smooth radial sum. The count for fixed \(a,k\) in any dyadic near window \(|t|\le U_0\), \(U_0\ge U\), is
\[
 \ll_{\epsilon,e,C} X^\epsilon U_0(1+U_0/H).
\]
This includes the signed least residue of \(D\) modulo \(h\) whenever its magnitude is at most a fixed multiple of \(H/B\) and it is nonzero. The zero offset \(eD\equiv0\pmod h\) is already covered by the earlier common-divisor argument: \(h\mid eD\) implies \((h,D)\ge h/|e|\), so the C3-311 combined gcd criterion holds (with the prior exact zero carrier treated separately).

**Proof.** For a fixed \(a,k\) enumerate the integers \(0<|c|\le C H/B\). Since \(e\ne0\) is fixed and \(D\gg H/B\), the integer \(eD-c\) is nonzero and of polynomial height. Hence there are divisor-many possible positive \(h\asymp H\) dividing it.

For an actual carrier put \(w=(E,s)\), \(s=w S,E=w Q,t=w T\), where \((Q,S)=1\), as in C3-311. In particular \(S\ll B/w\) and \(|T|\le U_0/w\). Put \(d_h=(h,w)\), which is one of divisor-many divisors of \(h\), and \(r_h=h/d_h\). We do not enumerate all possible \(w\). The congruence \(h\mid eD-c\) and \(t=hE-Ds\) give
\[
 h\mid e t+c s,\qquad r_h\mid eT+cS.
\]
Thus for an integer \(j\) we have \(eT+cS=r_h j\). From \(w\ge d_h\),
\[
 |j|\ll_{e,C}\frac{U_0+|c|B}{w r_h}
 \le \frac{U_0+|c|B}{h}
 \ll 1+U_0/H.
\]
There are \(O_{e,C}(1+U_0/H)\) possible \(j\), including zero. Once \(a,k,c,h,d_h,j\) are fixed,
\[
 |r_h j-cS|=|eT|\ll_e U_0/d_h .
\]
Since \(c\ne0\), this restricts the integer \(S\) to an interval with
\(O_e(1+U_0/(d_h|c|))\) possible values. The integer \(T=(r_hj-cS)/e\) is then determined if integral.

For each \(S,T\), the exact C3-311 reconstruction from
\(hQ=DS+T\) and \(Q-aS=d_1 b_0c_0\) gives divisor-many possible positive actual labels, including the recovered \(w\), without an additional enumeration of \(w\). All quantities have polynomial height. Thus summing over the fixed divisor choices and \(j\), and enlarging by dropping the \(d_h\) denominator inside the count, yields
\[
 \begin{aligned}
 \#\text{modes}
 &\ll_\epsilon X^\epsilon(1+U_0/H)
    \sum_{1\le |c|\ll H/B}(1+U_0/|c|)\\
 &\ll_\epsilon X^\epsilon(1+U_0/H)(H/B+U_0\log(2H))\\
 &\ll_\epsilon X^\epsilon U_0(1+U_0/H).
 \end{aligned}
\]
The bounded offsets of either sign, and the possible exact line \(eT+cS=0\), are included in this estimate; no additive-one loss has been dropped from a nonempty integer interval.

Finally apply the dyadic near bounds with \(U_0=2^jU\), multiply by the reviewed radial upper weights \(O_J((R/L)(1+|t|/U)^{-J})\), and sum with \(J>3\). The innermost window is included. Since \(U\ll H\) on the named scales, the resulting bound is
\[
 O_\epsilon(X^\epsilon (R/L)U)
\]
per \(a,k\). Sum \(O(M)\) choices of \(a,k\) and use \((R/L)U\asymp B\rho^{1/3}\). This is the asserted endpoint-compatible restricted sector.

This extends the admissible offset set for a full divisor \(h\mid eD-c\), using a harmonic sum over variable nonzero offsets rather than claiming arbitrary many fixed shifts with uniform constants. It gives no cover of carriers whose least such residue is larger, or of the generic signed mean. All weights and scope are those of the smooth homogeneous radial representation; no arbitrary nonsmooth mask or old-dual/new-dual identification is used.

Independent mathematical cross-check: independent review and coordinating review verified the normalized congruence, reconstruction without listing w, harmonic offset sum and endpoint normalization. No claim for generic larger offsets.

## Strengthening: varying offsets with partial shifted divisor
The same reasoning does not require \(h\) itself to divide \(eD-c\). Fix bounded nonzero \(e\), and retain the sector
\[
 g=(h,eD-c),\qquad 0<|c|\lesssim g/B.
\]
This permits a varying offset scaled by a partial common divisor of \(h\). Work in a dyad \(g\asymp G\); a nonempty range with a nonzero integer \(c\) implies \(G\gtrsim B\). Moreover \(G\ll H\). For each \(0<|c|\ll G/B\), enumerate divisor-many \(g\mid eD-c\) and divisor-many \(d_0=(g,w)\), and put \(r_0=g/d_0\). All divisor inputs are nonzero and of polynomial height since \(D\gg H/B\). As before, \(g\mid e t+c s\), and normalization yields \(r_0\mid eT+cS\). For the integer \(j=(eT+cS)/r_0\), the inequalities \(w\ge d_0\) and \(w r_0\ge g\) give
\[
 |j|\ll (U_0+|c|B)/g\ll 1+U_0/G .
\]
For fixed choices of \(a,k,c,g,d_0,j\), the condition
\[
 |r_0 j-cS|=|eT|\ll_e U_0/d_0
\]
restricts \(S\) to \(O_e(1+U_0/(d_0|c|))\) integers. Then \(T\) is determined if integral. The exact divisor reconstruction from \(S,T\) determines both \(h,Q\) and the original labels up to divisor-many choices, so **no enumeration of the multiples \(h\) of \(g\)** is necessary.

The same harmonic sum over the varying offsets gives
\[
 \ll_\epsilon X^\epsilon(1+U_0/G)\left(G/B+U_0\log(2H)\right)
 \ll_\epsilon X^\epsilon U_0(1+U_0/G)
\]
modes per fixed \(a,k\) and dyad. Here \(G/B\ll H/B\ll U\le U_0\); also \(G\gtrsim B\gtrsim U\). Summing dyads and the radial-decay windows proves the same endpoint-compatible restricted result. The zero offset, when \(g\gtrsim B\), remains within the previous common-divisor deletion. The earlier full shifted-divisor sector is included by taking \(g=h\). This does not claim control if the offset is large relative to \(g/B\) or if all shifted gcds are small.


Independent mathematical cross-check: separate review and coordinating review verified the partial shifted divisor extension, including the recovery of h with no extra multiplier count.

## Sparse growing families of multipliers
One can also remove the fixed-size assumption on the multiplier \(e\) in the preceding partial-divisor version, provided it belongs to a sparse family determined before examining individual carriers. More precisely, for each fixed \(a,k\) let \(\mathscr E_{a,k}\) be a set of positive polynomial-height integers which has cardinality \(O_\epsilon(X^\epsilon)\) for every \(\epsilon>0\) (for example the divisors of a fixed nonzero polynomial-height integer depending only on \(a,k\)). Retain only
\[
 e\in\mathscr E_{a,k},\quad g=(h,eD-c),\qquad
 0<|c|\lesssim g/B,\qquad eU\lesssim g .
\]
The implied constants in the last two inequalities are fixed. These conditions guarantee \(eD-c\ne0\), and all divisor arguments remain polynomial-height.

Use the same dyadic \(g\asymp G\), divisor \(d_0=(g,w)\), and \(r_0=g/d_0\), and \(r_0j=eT+cS\) as in the preceding strengthening. Now
\[
 |j|\ll(eU_0+|c|B)/g\ll1+U_0/U .
\]
For fixed \(j\), in addition to the real interval
\[
 |r_0j-cS|\le e U_0/d_0
\]
the integer variable \(S\) satisfies the congruence \(cS\equiv r_0j\pmod e\). If solvable, this specifies exactly one residue class modulo \(e/(e,c)\). The number in the indicated interval is therefore
\[
 O\!\left(1+\frac{U_0(e,c)}{d_0|c|}\right),
\]
rather than the larger bound with a factor \(e\). Then \(T\) is forced if integral, and the same reconstruction applies. For any nonzero \(e\),
\[
 \sum_{1\le |c|\ll G/B}\frac{(e,c)}{|c|}
 \ll \tau(e)\log(2G)
\]
by expanding the gcd into a sum over its positive divisors and grouping \(c\) into nonzero multiples. Therefore summing the offsets and divisor choices gives at most
\[
 O_\epsilon\!\left(X^\epsilon (1+U_0/U)(G/B+U_0)\right)
 \ll_\epsilon X^\epsilon U_0(1+U_0/U)
\]
modes for each \(e\) in the chosen family and each \(g\)-dyad. The sparse \(e\) family, dyadic \(g\)-ranges and radial-decay summation preserve \(O_\epsilon(X^\epsilon (R/L)U)\) per fixed \(a,k\). The zero offset, if needed, is already covered when \((h,D)\gtrsim B\); no blanket zero-offset assertion for arbitrary growing \(e\) is made here.

This is a sparse-multiplier rather than a freely growing interval estimate. In particular it gives no right to sum all \(e\le g/U\) at a uniform divisor loss, and it does not show that generic carriers possess a suitable multiplier in any prescribed sparse family.


Independent mathematical cross-check: independent review and coordinating review verified the congruence count and sparse family normalization; no freely growing multiplier family is claimed.
