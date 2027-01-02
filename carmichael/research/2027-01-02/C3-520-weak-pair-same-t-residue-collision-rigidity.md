# Genuine weak-pair same-t residue collision rigidity

January 2, 2027. Positive restricted covariance following the reviewed exact large-P finite residue transport. Both actual weak m-lifts remain integers in their original positive windows, with true physical q=bc,s=b+c and gcd(b,c)=1. No uniform bound on cross-t or cross-s residue collisions.

Use \(a_1,a_2\) coprime positive labels, q-units, \(L=a_1a_2,d=a_2-a_1\ne0\), weak integer \(u_i=(s(a_i m_i+1)+a_i)/q\), \(\delta=m_2-m_1\), \(qt+d=L\delta\). The weak rational actual gap \(j_*=(u_2+m_2)/a_2-(u_1+m_1)/a_1\) and integer
\[
 J=L j_*=s t+a_1\delta-d m_1
\]
define finite residue \(h=\bar q_L J\bmod L\). This is exactly the residue from the independently reviewed large-P-anchor note, and its zero class selects true integrality. All assertions below concern equality of that actual residue, not independent local packets.

## 1. Collision rigidity at fixed actual s,t,h

Fix a pair of labels and actual sum s, signed t, residue h. For two weak physical rows in this class write primed variables for the second row. Since d is a unit L and \(qt+d=L\delta\), the actual t is also a unit L. Thus
\[
 q'-q=L j,\quad \delta'-\delta=t j,\quad
 J'-J=a_1 t j-d(m_1'-m_1)\equiv0\pmod L.
\]
The last congruence is exactly the h equality because \(q'\equiv q\bmod L\). Modulo a1 it forces \(m_1'-m_1=a_1 v\) with integer v. Dividing the congruence by a1 gives
\[
 d v\equiv t j\pmod{a_2}.                                    \tag{1}
\]
Subtract the two genuine weak equations \(q u_1=s(a_1m_1+1)+a_1\), with the same s:
\[
 q(u_1'-u_1)+L j u_1'=s a_1^2 v.
\]
Since q is a unit a1, \(u_1'-u_1=a_1 w\) with integer w. Dividing by a1, reducing modulo a2, and multiplying by t (using \(qt\equiv-d\equiv a_1\bmod a_2\)), we obtain
\[
 w\equiv s t v\pmod{a_2}.                                   \tag{2}
\]
At cap the difference lengths satisfy
\[
 |j|\lesssim J_0=Q/L=Z^6,\quad |v|\lesssim K=M/A=Z^5,
 \quad |w|\lesssim W_0=(AM/B)/A=M/B=Z^3.
\]

Assume the strict size conditions \(K J_0\ll a_2,\ K W_0\ll a_2\) with sufficiently small fixed constants (power margins at cap), and each individual j,v,w size <a2. Take any fixed base row in the class. By (1),(2), the determinants \(v j'-v'j\) and \(v w'-v'w\) of any two actual difference vectors from the base are divisible by a2, with sizes at most \(O(KJ_0)\), \(O(KW_0)\); hence both zero. If v=0 then (1),(2), t unit and the size bounds force j=w=0. All nonzero vectors are therefore on one rational line in (j,v,w). Thus all corresponding triples (q,m_1,u_1) lie on one affine line in ordinary three-dimensional space.

If \(a_2/\gcd(s,a_2)\) exceeds the bound for |v| by a fixed margin, every nonzero vector has w≠0 by (2). It also has j≠0 by (1) since d is a unit a2 and |v|<a2. (Alternatively q,s uniquely identify an ordered physical row.) Hence the restriction of the exact weak equation \(q u_1-s(a_1m_1+1)-a_1=0\) to the affine line is a nonzero polynomial of degree two, with leading coefficient equal to the product of the nonzero q- and u_1-directions. There are at most two points on this line. The fixed q,s identify at most one ordered physical factorization, and the weak m_i windows M<q identify their lifts uniquely.

Consequently **there are at most two actual weak rows for each fixed \((a_1,a_2,s,t,h)\)** under these conditions. The unit-s branch is a special case; the already used individual gcd(a_i,s)≤X^{1/39} also ensures the required a2/gcd≫K at cap. This fixes the possible w=0 degenerate case; without that hypothesis no two-point claim is made.

## 2. Stronger grouped energy over varying s in one residue modulo a1

Drop fixed s but fix its residue modulo a1, along with the same t,h and fixed a pair. Write \(s'-s=a_1\lambda\), with \(|\lambda|\lesssim C/A\). The h congruence now reads
\[
 t(s'-s)+a_1 t j-d(m_1'-m_1)\equiv0\pmod L.
\]
As above modulo a1 forces \(m_1'-m_1=a_1 v\), \(|v|\lesssim K\). Division gives
\[
 d v\equiv t(j+\lambda)\pmod{a_2}.                           \tag{3}
\]
Set \(p=j+\lambda\); its size is \(|p|\lesssim J_1=Q/L+C/A\), of order Z^6 at cap. The exact change of physical shifted product \(D_2=q+a_2 s\) is \(D_2'-D_2=L p\). For each fixed base row, any difference pair (v,p) is an integer solution to (3) in this short rectangle. If v=0 then p=0 by t unit and |p|<a2. Thus count its nonzero solutions with v≠0.

In particular if (3) has no nonzero solution in the rectangle, every row in the group has the same m1 and D2. Even for a nonzero solution (v,p), fixed base row and these difference coordinates determine D2 and m1. Physical b,c are then divisor-many because
\[
 D_2+a_2^2=(a_2+b)(a_2+c).
\]
All original weak m lifts remain fixed by q,s. Let \(\nu(t)\) denote the number of short nonzero solutions (v,p) of (3); each group at fixed \((t,h,s\bmod a_1)\) has size \(\ll X^{o(1)}(1+\nu(t))\). Under \(KJ_1\ll a_2\) these short solutions also have rank at most one, because the determinant of two is a multiple of a2 smaller than a2; this last geometric fact is optional for the count.

For each fixed nonzero p in the rectangle let g=gcd(p,a2). Since d is a unit a2, (3) requires g|v. There are at most \(O(K/g)\) nonzero signed v in their bound, with no +1 loss. For each such pair the number of signed t in |t|≲T satisfying (3) is \(O(1+T g/a_2)\). The case p=0 has no nonzero v under the size hypotheses. Thus
\[
 \sum_{|t|\lesssim T}\nu(t)
   \ll K J_1 (1+T/a_2),                                     \tag{4}
\]
where we used \(g\ge1\) and the trivial count of p values; no assumption of prime a2. At cap KJ_1=Z^11, T/a2=Z^-1, T=Z^12, so the exceptional t with at least one nonzero short solution are at most Z^{11+o(1)}.

For each t, all genuine weak tuples over (b,c) are \(\ll X^{o(1)}(1+Q/L)\): qt=-d mod L is one q residue, q is in its Q-interval, each q has divisor-many physical factorizations, and the true weak lifts are unique since M<q. Let \(N_{t,h,\sigma}\) be the actual weak group cardinality with \(s\equiv\sigma\bmod a_1\). Combining this last bound with the maximum group size and (4) proves the grouped energy
\[
 \boxed{\sum_{t,h,\sigma}N_{t,h,\sigma}^2
  \ll X^{o(1)}(1+Q/L)
       [T+KJ_1(1+T/a_2)] .}                                \tag{5}
\]
At cap this is \(Z^{18+o(1)}\) per fixed a pair, diagonal-size for the unrestricted weak-tuple upper bound. Summing a pairs costs \(Z^{44+o(1)}\). This is genuine same-t, same-s-residue covariance control, retaining actual physical shapes and both weak lifts. It does **not** establish the full same-h energy \(\sum_h(\sum_{t,\sigma} N_{t,h,\sigma})^2\); cross-t and cross-residue terms are unbounded by (5) except through losing Cauchy factors, which may exceed the target. The fixed s two-point claim in §1 is stronger in that narrower cell.

Independent mathematical AI cross-check: both the fixed-cell two-point rigidity and the grouped energy bound passed, within the stated hypotheses. This is not external peer review. The unrestricted cross-group collision energy remains open.