# Sidon-type additive rigidity of the true integral graph fiber

Independent AI-assisted arithmetic audit: PASS. External human review pending.

**Scope.** A rigorous arithmetic property for fixed \(a,c\) in a hard dyadic box. It rules out dense additive structures, but is not a new bound for the total C3 count.

Fix coprime positive integers \(a,c\), put \(d=a+c\), \(n=a^2c^2\), \(b_2'=a^2+ac+c^2\). For actual tuples \((a,b,c,m,k)\), the integral graph coordinate
\[
Q_b=d b+ac,\qquad U=\frac{n k+b_2'}{Q_b}\in\mathbb Z
\]
satisfies \(Q_b U\equiv b_2'\pmod n\). Since \((d,n)=(b_2',n)=1\) and the actual \((b,ac)=1\), both \(Q_b,U\) are units modulo \(n\).

Let \(S\) be any set of distinct such pairs \((b,U)\) in intervals of lengths \(B_*,U_*\), respectively, with integer coordinates of polynomial height in \(X\). Assume \(B_*<n,\ U_*<n\) and \(4B_*U_*<n\). These hold with a power margin in the balanced T21 hard tube, where \(B_*\ll T^3,U_*\ll T^7,n\asymp T^{12}\) (also at sufficiently small adjacent live perturbation). They are explicit hypotheses, not claims for all boxes.

**Theorem.** For every fixed \(\varepsilon>0\), the additive pair-sum representation function satisfies
\[
r_{S+S}(s,t)=\#\{(P,P')\in S^2:P+P'=(s,t)\}\ll_\varepsilon X^\varepsilon
\]
uniformly in \(s,t\). Hence
\[
E_+(S)=\sum_{s,t}r_{S+S}(s,t)^2\ll_\varepsilon X^\varepsilon |S|^2 .
\]

**Proof.** Fix two representations of the same sum,
\[
b_1+b_2=b_3+b_4,\qquad U_1+U_2=U_3+U_4.
\]
Summing their exact modular relations, the constant \(ac(U_1+U_2-U_3-U_4)\) cancels. Thus
\[
d(b_1U_1+b_2U_2-b_3U_3-b_4U_4)\equiv0\pmod n.
\]
Since \(d\) is a unit modulo \(n\), the parenthesized integer is a multiple of \(n\). After subtracting any real interval origins from b and U (the equal sums make the difference invariant), its magnitude is at most \(4B_*U_*<n\). It vanishes. Consequently every representation of a fixed sum \((s,t)\) has the same integer \(W=b_1U_1+b_2U_2\). Then
\[
 (2b_1-s)(2U_1-t)=2W-st.
\]
If the right side is nonzero, it has polynomial height, and each signed divisor pair fixes \(b_1,U_1,b_2,U_2\). The usual divisor bound gives \(O_\varepsilon(X^\varepsilon)\) representations.

If the right side is zero, \(b_1=b_2\) or \(U_1=U_2\). Fixing b determines U modulo n because \(Q_b\) is a unit, hence uniquely in the U interval; fixing U determines b modulo n because \(U,d\) are units, hence uniquely in the b interval. Thus the pair repeats a single point, and there is at most one representation in this branch. This proves the representation bound. Since \(\sum r_{S+S}=|S|^2\), the energy bound follows. The same modular argument also preserves the sum of k (and m when actual tuples are recovered), but is not needed for the estimate.

## Consequences and limitations

Every subset \(S'\subseteq S\) has the same bound. In particular
\[
|S'+S'|\gg_\varepsilon |S'|^2 X^{-\varepsilon},
\]
so if \(|S'+S'|\le L|S'|\) then \(|S'|\ll_\varepsilon L X^\varepsilon\). In a proper rank-r integer generalized arithmetic progression \(G\) of size \(|G|\), one has \(|G+G|\le2^r|G|\); therefore
\[
 |S\cap G|\ll_\varepsilon 2^{r/2}|G|^{1/2}X^\varepsilon.
\]
A positive-power-sized subset cannot have subpower doubling or the high additive energy needed to extract a large dense low-rank progression.

This is arithmetic low-energy rigidity, not a cardinality bound of the needed strength. The generic complement is exactly a low-additive-energy set; an arbitrary such set may still have as many points as the trivial k-range bound. For any fixed r one can show an r-fold additive sum also fixes the aggregate \(\sum b_iU_i\) (provided \(2rB_*U_*<n\)); for r≥3 this does not determine all summands. Fixing r−2 of them reduces to the preceding pair-factorization but only gives \(O(|S|^{r-2}X^\varepsilon)\) representations. A new arithmetic constraint is needed to bound that generic complement.
