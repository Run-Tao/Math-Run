# C3-119: A rigorous lower obstruction for the first-modulus relaxation

**Status:** independently AI-reviewed negative result for a relaxed model, 31 December 2026. It establishes neither actual Carmichael examples nor a lower bound for the full retained model.

The first CRT chart alone, even with pairwise coprimality and repeated-residue deletion, permits critical-scale candidate counts of order \(A^3\) up to logarithmic factors. Thus a uniform positive-power saving cannot follow from that relaxation alone.

## Construction

For a large prime \(p=a\), take \(C=p^{5/4}\) and \(H=p^{3/2}(\log p)^4\). Let \(I=[C,2C),\ J=[3C,4C)\), with integer endpoints rounded and multiples of \(p\) removed. The polylogarithmic increase of \(H\) keeps all exponents within every fixed open logarithmic neighborhood of the critical box. In this note only the congruence
\[
 hQ\equiv s+p\pmod{p^2},\qquad Q=bc+p(b+c),\quad s=b+c
\]
is imposed; no second-\(s\) congruence or integral \(k\) is assumed.

For a unit \(n\), write \(X_n=[n^{-1}-pn^{-2}]_{p^2}=x_n+p v_n\) with \(0\le x_n,v_n<p\). The map \(n\mapsto X_n\) is injective on the indicated physical intervals because inversion permutes the units modulo \(p^2\) and \(r\mapsto r-pr^2\) is also a permutation (its difference at two residues is their difference times an invertible factor). The first congruence is equivalently
\[
 h\equiv X_b+X_c-px_bx_c\pmod{p^2}.
\]

Delete from \(J\) every \(c\) having a distinct \(c'\) with \(x_c=x_{c'}\) and cyclic \(v\)-distance at most \(2H/p\); do the symmetric deletion on \(I\) if desired. For a deleted \(c\), \(c'-c=pu\) with \(0<|u|\ll C/p\), and the digit change satisfies \(v_{c'}-v_c\equiv-u x_c^2\bmod p\). A representative \(v\) of this difference has \(|v|\ll H/p\) and cannot be zero because \(0<|u|<p\). For each \(u,v\) the congruence gives at most two classes of \(c\bmod p\), each with \(O(C/p)\) lifts. Thus only \(O(C^2H/p^3)=O(p(\log p)^4)=o(C)\) vertices are deleted on either side. This removal also makes same-residue neighbors unable to produce coincident short carry intervals.

Over \(\mathbb F_p^2\), take the point set \(\mathcal P=\{(x_b,v_b)\}\) with retained \(b\in I\). Take the nonvertical lines
\[
 Y=x_cX-v_c+w',\qquad c\in J_{\rm ret},\quad
 w'\in[H/p+2,2H/p-2]\cap\mathbb Z.
\]
These lines form a genuine set \(\mathcal L\), not a multiset, by the deletion and the short interval \(O(H/p)<p\). We have \(|\mathcal P|=(1+o(1))C\), \(|\mathcal L|=(1+o(1))CH/p\). The elementary point-line incidence bound is
\[
 \left|I(\mathcal P,\mathcal L)-|\mathcal P||\mathcal L|/p\right|
 \le\sqrt{p|\mathcal P||\mathcal L|}.
\]
To see this directly, sum \((|\mathcal P\cap\ell|-|\mathcal P|/p)^2\) over all \(p^2\) nonvertical lines: point pairs with distinct first coordinate occur jointly on exactly one line and those with identical first coordinate on none, so the sum is at most \(p|\mathcal P|\); apply Cauchy to the selected lines. Consequently the count of incidences is \((1+o(1))C^2H/p^2\), since the spectral error is \(O(C\sqrt H)=O(p^2(\log p)^2)=o(p^2(\log p)^4)\).

Every incidence gives \(v_b+v_c-x_bx_c=w'\bmod p\). The canonical lift of the congruence for \(h\) is \([x_b+x_c]_p+p(w'+\lfloor(x_b+x_c)/p\rfloor)\), lying in \([H,2H]\) by the endpoint margins. There is at most one incidence per pair \((b,c)\) since the \(w'\) interval has length \(<p\).

Remove the tuples with \((b,c)>1\). Union over integers \(2\le d\le 4C\) dividing both restricts to point and line subsets of sizes \(\le C/d+1\) and \(\le W(C/d+1)\) respectively, \(W\asymp H/p\). Their summed incidence upper bound is
\[
 \frac{W}{p}\left(C^2\sum_{d\ge2}d^{-2}+O(C\log C)\right)
   +O(\sqrt{pW}\,C\log C).
\]
Here \(\sum_{d\ge2}d^{-2}=\zeta(2)-1<0.65\); the error \(O(p^2(\log p)^3)\) is \(o(C^2H/p^2)\). Thus a positive proportion of incidences remain. Removing \(p\mid b+c\) costs only \(O(C^2/p+C)\), negligible. The resulting pairs satisfy all pairwise coprimality and \((p,s)=1\).

We have constructed \(\gg p^2(\log p)^4\) candidates per prime \(p\). Summing over primes \(p\asymp A\) gives \(\gg A^3(\log A)^3\) relaxed candidates, with the critical exponents and even the indicated same-residue deletions on both sides.

## Scope and why this matters

The second-modulus condition and integrality of the complete Korselt parameter \(k\) are missing; this is a proof that first-chart counting alone cannot establish a uniform positive-power gain in an open critical neighborhood. It does **not** prove the lower bound after imposing additional arbitrary prior deletions, e.g. \(R(s)=s/\operatorname{rad}s\le A^\rho\) for arbitrarily small fixed \(\rho\). In particular it is not an impossibility result for every augmented first-chart technique, not an exact fixed-constant box asymptotic, and not a lower bound for \(C_3(X)\). The arithmetic and incidence details have been independently checked.
