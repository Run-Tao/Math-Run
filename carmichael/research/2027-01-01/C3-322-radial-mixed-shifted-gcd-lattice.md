# C3-322: Mixed shifted common divisors and a fixed-family lattice deletion for signed radial carriers

January 1, 2027. New restricted absolute estimates in the smooth C3-311 triple-transformed representation. The signed oscillatory estimate on generic small-gcd modes is not proved here.

## 1. Exact reconstruction

Use the scales and notation of C3-311, with \(D=1+a^2k\), \(s=b+c\), \(E=bc+as\), \(t=hE-Ds\), \(h\asymp H=BK\rho^2\), \(P=RK\rho^2\), \(U=HB/P\asymp B^2/R\). In a central dyadic near window \(|t|\le U_0\), \(U_0\ge U\), let \(w=(E,s)\). Write
\[
 s=w s_1,\quad E=w Q,\quad t=wT,\quad hQ=D s_1+T,
 \quad s_1\asymp B/w.
\]
The C3-311 divisor reconstruction is valid without coprimality assumptions on the original labels. Given \(a,k,s_1,T\), the positive integer \(D s_1+T=hQ\) determines divisor-many possible \((h,Q)\). Write \(b=d b_0,c=d c_0\), \((b_0,c_0)=1\), \(g=(d,b_0+c_0)\), \(d_1=d/g\). Then
\[
 w=dg,\quad Q-a s_1=d_1b_0c_0>0,\qquad b_0+c_0=g s_1.
\]
Divisor factorization of \(Q-a s_1\) produces the remaining labels and forces \(g=(b_0+c_0)/s_1\), checking integral recovery and all original restrictions. Thus each pair \((s_1,T)\) contributes \(O_\epsilon(X^\epsilon)\) possible modes. Polynomial-height bounds are uniform throughout.

## 2. Mixed two-offset deletion

Fix bounded integers \(e>0,c\ne0\), and put
\[
 g_0=(h,D),\qquad g_1=(h,eD-c),\qquad
 r_i=g_i/(g_i,w).
\]
As the shifts are fixed, \(D\) and \(eD-c\) are positive, nonzero integers of polynomial height for sufficiently large parameters. We may enumerate divisor-many \(g_0,g_1\), then divisor-many \(r_0\mid g_0,r_1\mid g_1\), all for fixed \(a,k\). The actual mode implies
\[
 r_0\mid T,\qquad r_1\mid eT+c s_1.                 \tag{1}
\]
Indeed \(g_0\mid t\) and \(g_1\mid et+cs\) by the original equation and the definitions. Divide out the part shared with \(w\).

Discard first \(T=0\) or \(eT+c s_1=0\). The former is the C3-311 zero-carrier auxiliary equation \(hE=Ds\); the latter is the same type of equation \(ehE=(eD-c)s\). The zero-carrier lemma applies to any fixed positive integer numerator \(D\) or \(eD-c\) and gives \(O_\epsilon(X^\epsilon\sqrt B)\) modes per fixed \(a,k\), since replacing \(h\) by \(eh\) only restricts the allowed integers. This is already endpoint-compatible.

Now in a dyad \(w\asymp W\), the two nonzero integers in (1) belong to intervals of magnitudes \(O(U_0/W)\) and \(O_{e,c}((B+U_0)/W)\), respectively. There are
\[
 O_{e,c}\left(\frac{U_0(B+U_0)}{W^2r_0r_1}\right)
\]
pairs of nonzero multiples, **without additive 1 terms**. They determine \(T\) and \(s_1\) uniquely, since \(c\ne0\). Use exact reconstruction in §1, and sum over divisor choices and dyads. In particular the whole sector
\[
 w^2r_0r_1\gtrsim B
\]
has at most \(O_\epsilon(X^\epsilon U_0(1+U_0/B))\) modes. Since \(U\lesssim B\), summation after the radial weights \(O_J((R/L)(1+|t|/U)^{-J})\) gives the endpoint-compatible contribution \(O_\epsilon(X^\epsilon(R/L)U)\) per \(a,k\); polynomial-height remote tails may also be bounded trivially for large fixed \(J\).

In particular, for \(e=c=1\), \(g_0,g_1\) are coprime, so the criterion is
\[
 w^2\frac{(h,D)(h,D-1)}{(w,(h,D)(h,D-1))}\gtrsim B.    \tag{2}
\]
If \(w=1\), it is the product of the two genuine shifted gcds. It does not require either to be individually large. This is distinct from the prior criterion involving \((T,D s_1)\): the second divisor here comes from \(T+s_1\), not from \(T\). The criteria may overlap; no disjointness or full cover is asserted.

## 3. An arbitrary fixed family of distinct bounded offsets

Fix distinct integers \(c_1,\dots,c_J\), \(J\ge2\), with heights independent of X. Set
\[
 g_i=(h,D-c_i),\quad r_i=g_i/(g_i,w),\quad
 \mathcal L=\{(T,S)\in\mathbf Z^2:r_i\mid T+c_i S\text{ for all }i\}.
\]
For large scales all \(D-c_i>0\), so divisor-many choices of the \(g_i,r_i\) may be enumerated for fixed \(a,k\). Every actual pair \((T,s_1)\) belongs to this integer lattice. Since \((r_i,r_j)\mid |c_i-c_j|\), one has
\[
 [\mathbf Z^2:\mathcal L]\ge \operatorname{lcm}_i r_i
 \gg_{\{c_i\}} \prod_{i=1}^J r_i.                  \tag{3}
\]
The first inequality follows because the order of \((1,0)\) in the quotient is exactly \(\operatorname{lcm}_i r_i\). The second follows prime by prime from the bounded pairwise gcds (or multiplying the pairwise gcds bounds the quotient of product by lcm).

Let \(r_{(2)}\) denote the second-largest \(r_i\). In a dyad \(w\asymp W\), rescale the lattice by \((T,S)\mapsto (WT/U_0,WS/B)\). The relevant region lies in a fixed bounded rectangle; its lattice has determinant at least a constant times
\[
 \Lambda=W^2 \Big(\prod_i r_i\Big)/(U_0 B).
\]
Its shortest nonzero vector length \(\lambda_1\) satisfies
\[
 \lambda_1\gg_{\{c_i\}} W r_{(2)}/(B+U_0).          \tag{4}
\]
For if the scaled vector were shorter than a sufficiently small constant times that value, then for the two indices with largest moduli both \(|T+c_i S|<r_i\); these divisibility constraints force two linear equalities with distinct coefficients, hence \(T=S=0\), a contradiction.

A rank-two lattice of determinant \(\Lambda'\ge c\Lambda\) and shortest length \(\lambda_1\) has at most \(O(1+1/\lambda_1+1/\Lambda')\) points in a fixed bounded rectangle. To see this, use its shortest primitive vector and a complementary basis vector; the parallel lattice lines are spaced by \(\Lambda'/\lambda_1\) and the points along each line by \(\lambda_1\). If a nonzero lattice point occurs in the rectangle, then \(\lambda_1=O(1)\), and multiplying the two elementary spacing bounds gives the claim. If no nonzero point occurs, the only possible origin is not a positive \(s_1\) mode.

By (3),(4) the number of actual reconstructed modes in the dyad and fixed divisor list is at most
\[
 O_\epsilon\left(X^\epsilon
 \left[1+\frac{B+U_0}{W r_{(2)}}+
        \frac{U_0B}{W^2\prod_i r_i}\right]\right).   \tag{5}
\]
Thus an endpoint-compatible deletion holds on the whole family satisfying the two simultaneous conditions
\[
 w^2\prod_i r_i\gtrsim B,\qquad
 w r_{(2)}\gtrsim B/U\asymp R/B.                    \tag{6}
\]
Indeed each bracketed term is \(O(U_0)\) for \(U_0\ge U\), and divisor lists, dyadic scales and radial decay sum as above. This estimate includes modes on the exact lines \(T+c_i S=0\); no exclusion is needed for the lattice argument. The two-offset direct count in §2 gives a useful different estimate without the second condition in (6) for a family including the zero offset.

For fixed three or more offsets, (6) can use several moderate, nearly coprime shifted moduli even when no product of two of them meets the threshold (2). It remains a restricted condition; the existence of sufficiently many such congruences on all generic actual cells has not been established. No growing number of shifts is summed with a uniform \(X^\epsilon\) claim.

## Scope

Restore \((R/L)U\asymp B^2/L=B\rho^{1/3}\), then sum \(O(M)\) pairs \(a,k\). All these are absolute restricted radial sectors of the smooth C3-311 representation, whose transform errors are already controlled and not repeated. There is no new global signed estimate, no arbitrary sharp masks in the original radical variables, and no new global C3 exponent.


## 4. Stronger largest-modulus condition via deleting the resonant line

The second-largest modulus in (6) can be replaced by the largest modulus \(r_{\max}=\max_i r_i\). This uses the special arithmetic count of exact zero-carrier lines rather than requiring every nonzero lattice vector to be long.

For each fixed offset \(c_i\), delete all modes on \(T+c_i s_1=0\), equivalently \(hE=(D-c_i)s\). These are zero-carrier equations with fixed positive numerators \(D-c_i\); the C3-311 arithmetic lemma gives \(O_\epsilon(X^\epsilon\sqrt B)\) each, endpoint-compatible even with no further restrictions. There are only a fixed number of selected lines.

Retain the same rescaled lattice and all its points outside those lines. Put \(v=r_{\max}W/(B+U_0)\). If \(\lambda_1\ge c_*v\) for a sufficiently small fixed constant \(c_*>0\), the elementary lattice bound used above now gives
\[
 O\left(1+(B+U_0)/(W r_{\max})+U_0 B/(W^2\prod_i r_i)\right).
\]
If instead \(\lambda_1<c_*v\), choose an index attaining \(r_{\max}\). Its linear form at a shortest primitive lattice vector has magnitude strictly smaller than \(r_{\max}\); divisibility therefore makes it zero. The lattice line through the origin in that shortest direction is one of the deleted exact lines. In a fixed bounded rectangle the number of **nonzero parallel lattice lines** is \(O(\lambda_1/\det\mathcal L_{\mathrm{scaled}})\), with no additive 1: their perpendicular displacements are nonzero integer multiples of \(\det\mathcal L_{\mathrm{scaled}}/\lambda_1\). Each such line has \(O(1+1/\lambda_1)\) points. If a relevant nonzero point exists, \(\lambda_1=O(1)\). Hence the surviving points in this case number
\[
 O(1/\det\mathcal L_{\mathrm{scaled}})=O(U_0 B/(W^2\prod_i r_i)).
\]
This demonstrates why removing the actual rational zero-carrier lines matters: there is no shortest-line boundary loss afterwards.

Consequently the endpoint-compatible sector is at least
\[
 w^2\prod_i r_i\gtrsim B,\qquad
 w r_{\max}\gtrsim B/U\asymp R/B.                   \tag{7}
\]
For a fixed family of size \(J\ge2\), the first condition implies \(w r_{\max}\gtrsim B^{1/J} w^{1-2/J}\gtrsim B^{1/J}\). Thus if the box scales satisfy \(B^{1/J}\gtrsim R/B\), the **product condition alone** suffices. This is a fixed-family statement, with constants depending on that family. On the named adjacent range it applies, for example, to any fixed \(J\le90\), since \(B=T^3\) and \(R/B\lesssim T^{\delta/3}\), \(\delta\le.1\). The structural scale condition, not this example numerical bound, is what is needed in other boxes. No growing set of offsets is freely enumerated.

This strengthened argument still gives only a restricted arithmetic deletion in the smooth radial representation and does not assert that the generic modes carry such offset divisors.

Independent mathematical cross-check: two separate reviewers and the coordinating reviewer verified reconstruction, divisor lattice index, anisotropic minima, exact resonant-line deletion and fixed-family scale. No claim of a generic cover.
