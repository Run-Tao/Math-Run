# Dot-C3-24 — A discriminant collision criterion without auxiliary prime probes

2026-12-30. A proved reduction, independently cross-checked and algebraically reviewed. The proposed collision estimate is unproved. It gives an alternative to signed character sums, not a new global exponent.

## 1. Project the full congruence candidate set onto one integer

For the candidates of C3-17, define
\[
q=(ts+a)/h-as\in\mathbb Z,\qquad
\Delta=s^2-4q,\qquad
G=h^2\Delta,
\]
where \(h\mid ts+a,\ t=1+ka^2,\ s\asymp C\). Let \(w(D)\) count all candidates with \(\Delta=D>0\), including their multiplicities. On the relevant boxes \(|\Delta|\ll C^2\); for positive \(\Delta\) this also follows from
\[
Q_*(s)=s^2+4as-D=4(q+as)=4(ts+a)/h>0.
\]
No primality or square condition is imposed in \(w\).

Fix \(a,k,D\). The positive integer \(Q_*(s)\) divides \(4(ts+a)\). Eliminating \(s\) gives
\[
Q_*(s)\mid 16[a^2(1-4t)-Dt^2].
\]
Indeed \(4ts\equiv-4a\bmod Q_*(s)\); substitute this into \(16t^2Q_*(s)\). The constant on the right is nonzero for positive \(D\) and \(t\ge1\). There are therefore \(O_\varepsilon(X^\varepsilon)\) possible values of \(Q_*(s)\), each allowing at most two \(s\), and then \(h\) is fixed. This proves
\[
w(D)\ll_\varepsilon X^\varepsilon AK=X^\varepsilon M.
\tag{1}
\]
As in C3-17, \(\sum_D w(D)\ll_\varepsilon X^\varepsilon MC\) because each fixed \(a,k,s\) admits divisor-many \(h\).

Every actual solution contributes to a positive square value \(D=(c-b)^2\), and there are \(O(C)\) possible such values. For each candidate the ordered pair \(b<c\) is determined if it exists. By Cauchy–Schwarz,
\[
N\le\sum_{j>0}w(j^2)\ll
\left(C\sum_D w(D)^2\right)^{1/2}.
\tag{2}
\]

## 2. Conditional transfer of a collision saving

For \(0\le\nu\le1\), suppose the following uniform combinatorial estimate holds on the live dyadic boxes:
\[
\boxed{\sum_D w(D)^2\ll_\varepsilon X^\varepsilon M^2 C/A^\nu.}
\tag{3}
\]
By (2) this supplies the new dyadic exponent \(F-(\nu/2)\alpha\) in the notation of C3-18. The same exact two dual identities in that note give
\[
C_3(X)\ll_\varepsilon X^{\tau(\nu/2)+\varepsilon},
\quad
\tau(\eta)=\max\left\{\frac{16}{46+5\eta},\frac{9+3\eta}{26+11\eta}\right\}.
\]
No prime-probe estimate is used here. In particular \(\nu=1\) would yield the conjectured upper-bound exponent \(1/3\), and \(\nu>36/145\) would strictly improve the current \(58/169\) candidate. This is another exact conditional transfer, not a proof of (3).

## 3. The diagonal contribution of equal a is already controlled

Let \(w_a(D)\) count the candidates with a specified \(a\). The fixed-\((a,k,D)\) divisor estimate gives \(\sup_D w_a(D)\ll_\varepsilon X^\varepsilon K\); the raw candidate bound with \(a\) fixed gives \(\sum_D w_a(D)\ll_\varepsilon X^\varepsilon KC\). Thus
\[
\sum_a\sum_D w_a(D)^2\ll_\varepsilon X^\varepsilon AK^2 C
=X^\varepsilon M^2 C/A.
\tag{4}
\]
In fact each ordered pair \(a,a'\) has \(\sum_D w_a(D)w_{a'}(D)\ll_\varepsilon X^\varepsilon K^2C\); hence pairs \(|a-a'|\le R\) cost \(O_\varepsilon(X^\varepsilon (R+1)M^2C/A)\). The equal-\(a\) contribution alone already meets the full endpoint collision budget. It is the remaining cross-\(a\) intersections that must be controlled.

The trivial estimates (1) and \(\sum w\ll MCX^\varepsilon\) give only \(\sum w^2\ll M^2 C X^\varepsilon\). These two abstract constraints by themselves cannot yield any factor \(A^{-\nu}\): a nonnegative weight distribution concentrated at \(C\) distinct square values with weight \(M\) at each saturates both. Actual arithmetic structure, not solely this aggregate information, is essential.

## 4. Optional exact primitive restriction

The full equation implies \(hq\equiv a\bmod s\), so
\[
(s,\Delta)=(s,4q)\mid4(s,q)\mid4(s,a).
\]
An actual pairwise-coprime \(b,c\) has \((s,q)=1\), so its discriminant satisfies \((s,\Delta)\mid4\). We can impose this restriction on the counting weights without dropping any actual tuples. More generally the sector \((s,\Delta)>4R\) entails \((s,a)>R\); the divisor bound for \(h\) followed by counting multiples of a common divisor of \(a,s\) gives \(O_\varepsilon(X^\varepsilon MC/R)\) such candidates. Its contribution to cross-collisions with all candidates is at most \(O_\varepsilon(X^\varepsilon M^2C/R)\) by (1).

These observations are proved, but the needed distinct-\(a\) collision saving (3) remains open. The reduction and primitive pruning are independent of a conjectured correlation or model of prime randomness.


## 5. A different collision criterion on prime h: the high-digit carry

In the original \(T^{35}\) hard box, restrict \(h=p\asymp H=T^6\) to primes; here \(a,k,s\) have sizes \(T^4,T^3,T^5<p\), and \(C=T^5\). For every such \(p\) let \(n_p(r)\) count the complete congruence candidates with \(\Delta\equiv r\bmod p\), and define \(E_p=\sum_{r\bmod p}n_p(r)^2\). Any actual difference \(d=c-b\) is positive and \(O(C)<p/2\); the admissible \(d^2\bmod p\) are distinct and number \(O(C)\). (One may harmlessly use the whole positive interval \(d\le O(C)\).) Thus Cauchy first in residues and then over the primes gives
\[
N_{\rm true,\ prime}\ll \sum_{p\asymp H}\sqrt{C E_p}
\ll\sqrt{CH\sum_{p\asymp H}E_p}.
\]
In particular the new sufficient estimate
\[
\sum_{p\asymp H}E_p\ll_\varepsilon T^{37/3+\varepsilon}
\]
would bound this prime-modulus sector at \(T^{35/3+\varepsilon}\), since \(CH=T^{11}\). This is an exact criterion only for that sector. It is unproved.

The collision is a high-digit carry problem: the integer
\[
\mathcal R=4(ts+a)-p(s^2+4as)=-p\Delta
\]
implies that two candidates for the same prime have equal \(\Delta\bmod p\) precisely when their \(\mathcal R\)'s agree modulo \(p^2\). For fixed unit \(a\) and \(k_0\bmod p\) with \(t_0=1+k_0a^2\) a unit, the low-digit congruence fixes \(s_0\equiv-a/t_0\bmod p\). Replacing \(k_0\) by \(k_0+pj\) at fixed \(s_0\) gives
\[
\Delta_j\equiv\Delta_0-4a^2s_0j\bmod p.
\]
The coefficient is a unit, so this is a bijection in the high digit \(j\bmod p\). If all high digits were averaged, exactly the number of admissible distinct \(d^2\) residues would pass. But the actual short \(k\)-interval is below \(p\) and fixes the high digit to zero. Such a lifting calculation does not prove the equidistribution needed for the true short interval.

One exact deletion is the possible double root in \(a\bmod p\) of the low-digit equation. Its derivative is \(2ksa+1\), which on a candidate equals \((1-ka^2)/(1+ka^2)\bmod p\). A vanishing derivative requires \(p\mid ka^2-1\). This is a nonzero polynomially bounded integer in the hard box, so each fixed \(a,k\) has only \(O(1)\) such prime divisors, and \(s\) in the short interval is uniquely determined. The exceptional branch costs \(O(AK)\). Thus all remaining coordinate derivatives in the low-digit congruence may be assumed nonzero, but this does not control the joint carry energy.

This prime-sector criterion, the lifting identity and the ramified-root deletion were independently audited. No high-digit mean bound is currently claimed.


## 6. All same-s collisions are removable at the endpoint

This additional diagonal bound is independently audited and requires no primitive-gcd restriction. Fix \(a,s,D\), so \(q=(s^2-D)/4\) and \(Q=q+as>0\) are fixed (nonintegral \(q\) contributes no candidate). The full congruence-candidate equation gives
\[
hQ\equiv s+a\bmod a^2s.
\]
If solvable, its modulus after division by the gcd is
\(a^2s/(Q,a^2s)\), and \((Q,a^2s)\mid(s+a,a^2s)\).
Writing \(g=(a,s)\), \(a=ga_0,s=gs_0\), the last gcd is at most \(g^3\), since \(a_0+s_0\) is coprime to \(a_0^2s_0\).
Thus the number of \(h\asymp H\) for this fixed triple is
\(O(1+Hg^3/(A^2C))\); each \(h\) determines \(k\) uniquely if it exists. For fixed \(s\),
\[
\sum_{a\asymp A}(a,s)^3
\le\sum_{\substack{d\mid s\\d\le 2A}}d^3\,O(A/d)
\ll_\varepsilon X^\varepsilon A^3.
\]
The maximum multiplicity \(w_s(D)\) at fixed \(s,D\) consequently obeys
\[
w_s(D)\ll_\varepsilon X^\varepsilon A(1+H/C).
\]
Therefore the equal-\(s\) contribution to \(\sum_D w(D)^2\) is bounded by
\[
E_{\rm same\ s}=\sum_s\sum_D w_s(D)^2
\ll_\varepsilon X^\varepsilon MC A(1+H/C).
\]

To see its effect on (2), let the live threshold be any \(z\ge1/3\). Use the old bounds \(B_1,B_2\ge z\), \(V_0\le1\), and ordered exponents. Also
\(\mu-\gamma=2B_1+B_2-V_0\ge0\).
If \(H\ge C\), the exponent of \(\sqrt{C E_{\rm same\ s}}\) is \(\mu+\alpha+(\gamma-\beta)/2\), whose double is
\(V_0-[B_1+(\beta-\alpha)]\le1-z\).
If \(H\le C\), its exponent is \((\alpha+\mu+2\gamma)/2\), whose double is
\(V_0-[B_1+(\mu-\gamma)]\le1-z\).
Thus in both cases it is at most \((1-z)/2\le z\). In particular equal-\(s\) collisions alone satisfy the endpoint counting budget. Combining with (4), the genuine difficult cross-energy can be restricted to pairs with both different \(a\) and different \(s\). No estimate of that remaining cross-energy is claimed.


**Stronger, simpler same-s bound (separately independently audited).** Fix \(s,D,k\), so \(q=(s^2-D)/4\) is an integer (otherwise there is no candidate). Multiplying \(hQ=(1+ka^2)s+a\) by \(s\) and reducing modulo \(Q=q+as>0\) gives
\[
Q\mid kq^2+s^2-q.
\]
This right-hand side is strictly positive for all integer \(q\) (including negative \(q\)), because \(k\ge1\) and \(kq^2-q\ge0\). Each positive divisor \(Q\) fixes \(a=(Q-q)/s\) uniquely, and then \(h\) uniquely. The divisor bound gives \(O_\varepsilon(X^\varepsilon)\) candidates for every fixed triple \(s,D,k\). Summing over \(k\) yields the uniform improvement \(w_s(D)\ll_\varepsilon X^\varepsilon K\), hence
\[
\boxed{E_{\rm same\ s}\ll_\varepsilon X^\varepsilon M^2C/A.}
\]
This meets the same full \(\nu=1\) energy budget as equal-\(a\) collisions, without needing the previous case distinction or primitive assumptions. In particular, pairs with \(|s-s'|\le R\) now contribute at most \(O_\varepsilon(X^\varepsilon(R+1)M^2C/A)\) by the same bounded-fiber argument. The genuinely distinct-\(a\), distinct-\(s\) energy remains unbounded at the desired scale.


## 7. Equal h and equal k are also harmless throughout the live boxes

For fixed \(a,h,D>0\), the identity \(h(s^2+4as-D)=4(ts+a)\) implies \(s\mid hD+4a>0\). Thus there are divisor-many \(s\), each giving at most one \(t,k\). Consequently \(w_h(D)\ll_\varepsilon X^\varepsilon A\). The previously proved fixed-\((a,k,D)\) estimate likewise gives \(w_k(D)\ll_\varepsilon X^\varepsilon A\). Both equal-coordinate collision sums are therefore \(O_\varepsilon(X^\varepsilon AMC)\), and the respective near-coordinate sums for differences at most \(R\) are \(O_\varepsilon(X^\varepsilon(R+1)AMC)\).

As shown in Section 6, on the live boxes at a threshold \(z\ge1/3\),
\[
\alpha+\mu+2\gamma=V_0-[B_1+(\mu-\gamma)]\le1-z\le2z.
\]
Thus the contributions of both equal-\(h\) and equal-\(k\) collisions to (2) are within the endpoint counting budget. In the \(T^{35}\) hard box even differences \(\ll T^{7/3}\) in either coordinate have this property. These are further exact removals: it is enough to address the contributions with all four coordinates \(a,k,h,s\) different. This does not bound the remaining, genuinely cross-parameter part of the energy.
