# C3-80 — Centered fixed-low-sum chart and generalized inverse quotient

**Scope (independently reconstructed and cross-audited by AI mathematical reviewers).** The exact chart and Dirichlet fibre bounds below concern
the prime-\(a\) relaxed congruence modulo \(a^3\). The signed theorem
has explicitly fixed phase parameters. Summing these estimates over all
high indices, or converting them to the full grouped high-carry energy,
is not justified by the bounds alone.

## 1. Exact centered chart

Set \(a=p\) prime, \(h=h_0+p v\) with \(h_0\ne0\bmod p\), and
\(t=1+p^2 k\). The exact integer equation implies
\[
F=hbc+(p h-t)(b+c)-p\equiv0\pmod{p^3}.
\]
Write \(d=[h_0^{-1}]_p\in[1,p-1]\) and
\(\mu=[d^2]_p\in[1,p-1]\), with brackets denoting canonical
nonzero representatives. Center the two full short variables as
\[
b=B+d+p i',\qquad c=C+d+p j',
\quad B=[b-d]_p,\quad C=[c-d]_p.
\]
The reduction \(F\equiv0\bmod p\) gives \(BC\equiv d^2\bmod p\);
thus \(B,C\) are units, and we may set the exact generalized quotient
\[
Q_B=(BC-\mu)/p.
\]
The two high indices \(i',j'\) differ from their uncentered
representations only by single canonical carry adjustments.

Set
\[
L=(h d+p h-t)/p,\qquad
C_*=h\mu+h d^2+2d(p h-t)-p.
\]
Both \(L\) and \(C_*/p\) are integers, by the definition of \(d,\mu\).
Direct multiplication gives the exact reduced equation
\[
F/p\equiv hQ_B+L(B+C)+C_*/p
      +h(i'C+j'B)+pL(i'+j')+p h i'j'\pmod{p^2}.                \tag{1}
\]
Consequently for fixed \(h_0,v,k,i',j'\), the reduced phase is linear
in the generalized inverse quotient \(Q_B\) and in the two canonical
residues \(B,C\). It does not need a Möbius transformation of
the original inverse cells or an artificial high-lift offset.

Writing \(\gamma=L/h\bmod p^2\), put
\(\alpha=\gamma+i'\), \(\beta=\gamma+j'\). As \(h\) is a unit,
(1) is equivalent to the shifted hyperbola
\[
(B+p\alpha)(C+p\beta)\equiv
D:=\mu-C_*/h+p^2\gamma^2\pmod{p^3}.                              \tag{2}
\]
The right side is a unit, congruent to \(\mu\bmod p\), and is
independent of \(i',j'\). The shifts differ by only \(j'-i'\).

## 2. Fixed-label Dirichlet fibre

Let \(D_0=1+|i'-j'|\) (at the critical wing \(D_0\ll p^{1/4}\)).
For sufficiently large \(p\), choose
\(T=\lfloor p/(2\sqrt{D_0})\rfloor\), and use elementary one-dimensional
Dirichlet approximation to find \(1\le u\le T<p\), and
\(U\equiv u\alpha\pmod{p^2}\) with \(|U|\ll p^2/T\).
Put \(V=U+u(j'-i')\equiv u\beta\pmod{p^2}\).
Then \(|U|,|V|\ll p\sqrt{D_0}\).

Expand (2) and multiply by \(u\) **before** factoring:
\[
 uBC+pUC+pVB=T_0+p^3 j
\]
for a fixed integer representative \(T_0\bmod p^3\).
As \(B,C\in[1,p-1]\), the number of possible integer carries \(j\)
is \(O(1+\sqrt{D_0})\), by dividing the range on the left by \(p^3\).
For each such carry,
\[
 (uB+pU)(uC+pV)=uT_0+p^2UV+u p^3j .
\]
The factors are both nonzero modulo \(p\) since \(1\le u<p\) and
\(B,C\) are units. Hence the right-hand side cannot be zero.
Integer divisor bounds now give the uniform restricted estimate
\[
\#\{B,C\text{ satisfying (2)}\}\ll_\varepsilon
                 p^\varepsilon\sqrt{1+|i'-j'|}.                \tag{3}
\]
The factorized integer is of polynomial size in \(p\), and each
ordered factor pair determines at most one \(B,C\).
The choice \(u<p\) includes the case \(D_0=1\) by using \(p/2\),
so no nonunit multiplier exception is needed at that boundary.

One can also group all high indices at fixed \(p,h,k\) by setting
\(W=b-d,\ Z=c-d\) and using
\[
(W+p\gamma)(Z+p\gamma)\equiv D\pmod{p^3}.
\]
At the wing \(W,Z\asymp p^{5/4}\), choose \(T\asymp p^{7/8}\).
The same one-dimensional approximation with both shifts equal
yields \(O(p^{3/8})\) carries and at most
\(O_\varepsilon(p^{3/8+\varepsilon})\) solutions \(W,Z\).
Indeed the two range contributions divided by \(p^3\) are
\(T p^{5/2}/p^3=T p^{-1/2}\) and
\((p^2/T)p\,p^{5/4}/p^3=p^{5/4}/T\), both \(p^{3/8}\).
This groups the labels and avoids summing (3) separately.
Neither bound alone is sufficient at the global critical scales.

## 3. Generalized quotient phase at modulus \(p^2\)

Here we prove a separate signed estimate with **fixed**
\(\mu\in\mathbb F_p^\times\) (represented in \([1,p-1]\)) and
\(\alpha,\beta\in\mathbb Z/p^2\mathbb Z\).
For each canonical \(B\ne0\), let \(C=[\mu/B]_p\) and
\(Q_B=(BC-\mu)/p\) exactly. Set
\[
S_A(\alpha,\beta)=\sum_{B\ne0}
 e_{p^2}\bigl(A(Q_B+\alpha B+\beta C)\bigr),
\qquad A\in(\mathbb Z/p^2\mathbb Z)^\times .
\]
We do not claim uniform power cancellation for every \(A\).

For \(1\le t<p\), put
\[
J_t(B)=\lfloor t B/p\rfloor,\quad
0\le K_t(C)<t,\quad C+pK_t(C)\equiv0\bmod t.
\]
The canonical pair obtained by multiplying \(B\) by \(t\) is
\(B_t=tB-pJ_t,\ C_t=(C+pK_t)/t\). Exact multiplication gives
\[
Q_{B_t}=Q_B+K_t B-J_t C_t.
\]
Consequently
\[
Q_{B_t}+\alpha B_t+\beta C_t
=Q_B+(K_t+\alpha t)B+(\beta-J_t)C/t
     +p[-\alpha J_t+(\beta-J_t)K_t/t]\pmod {p^2}.                \tag{4}
\]

Average the permuted sum over \(1\le t\le R<p\), then use
Cauchy--Schwarz in \(B\) to remove the common \(e_{p^2}(A Q_B)\).
For each pair \(t,s\), put \(l=\mathrm{lcm}(t,s)\).
Partition \(B\) by the two floor functions and \(C\bmod l\);
there are \(O(R^3)\) masks. The \(B,C\) difference coefficients
before multiplication by \(A\) on each mask are
\[
 \Gamma_B=K_t-K_s+\alpha(t-s),\qquad
 \Gamma_C=(\beta-J_t)/t-(\beta-J_s)/s
                       \pmod {p^2}.
\]
All remaining terms in (4) are constant on that mask.

Fix \(0<\sigma<1\). Call a unit \(A\bmod p^2\) good if
\[
 \|A\Gamma\|_{p^2}\ge p^{1+\sigma}
\]
for every nonzero \(\Gamma\) among the possible values of
\(\Gamma_B\) and \(l\Gamma_C\) for \(t,s\le R\).
There are \(O(R^4)\) such values (the crude bound on all four
floor/carry indices for each pair suffices, and \(\Gamma_B\)
depends only on the carry difference).
For any nonzero such \(\Gamma\), the number of bad units is
\(O(p^{1+\sigma})\). If \(\Gamma\) is a unit, multiplication
permutes the units. If \(p\mid\Gamma\), \(\Gamma\ne0\bmod p^2\),
its nonzero values are multiples of \(p\) and each has \(p\)
unit preimages. Thus the total exceptional frequency count is
\[
 O(R^4p^{1+\sigma}).                                               \tag{5}
\]

To evaluate a nondegenerate mask, note the ordinary completed
inverse-graph estimate for real linear coefficients. An
interval or progression mask multiplied by a real linear phase
has normalized finite Fourier \(L^1\)-norm \(O(\log(2p))\):
its Fourier coefficients are shifted geometric progression
sums, and their harmonic sum gives this bound.
Completing both masks on \(BC\equiv\mu\) and applying the
Kloosterman Weil bound gives the main term
\[
\frac{p-1}{p^2}
  \left(\sum_{B\ {\rm in\ interval}} e_{p^2}(A\Gamma_B B)\right)
  \left(\sum_{C\ {\rm in\ progression}}e_{p^2}(A\Gamma_C C)\right)
\]
and error \(O(\sqrt p\log^2(2p))\). This remains valid at
arbitrary real frequency offsets. The progression has step \(l\),
so its geometric phase increment has integer numerator
\(A l\Gamma_C\bmod p^2\). For a good \(A\), if at least one
difference coefficient is nonzero mod \(p^2\), one of the
two geometric sums has bound \(O(p^{1-\sigma})\);
the other is at most \(p\) in magnitude. The main term is
therefore \(O(p^{1-\sigma})\).

If both difference coefficients vanish, then \(\Gamma_B=0\)
fixes the integer \(K_t-K_s\) uniquely modulo \(p^2\) in its
range of length \(<2R\). For fixed \(t,s\), at most
\(\min(t,s)\) compatible CRT classes modulo \(l\) are possible
for \(C\). Provided \(R^2<p\), the total degenerate population
is \(O(p(t,s)/\max(t,s))\); the inverse numerator is uniquely
determined. The sum of this bound over \(t,s\le R\) is
\(O(pR\log(2R))\).

Cauchy--Schwarz now yields the explicit bound
\[
 |S_A(\alpha,\beta)|^2\ll
 \frac{p^2\log(2R)}{R}
 +pR^3\left(\sqrt p\log^2(2p)+p^{1-\sigma}\right)                 \tag{6}
\]
on every good frequency. For example take
\(R=\lfloor p^{1/50}\rfloor,\ \sigma=1/10\).
The leading exponent on the right is \(2-1/50\)
(up to logarithms); the two nondegenerate exponents are
\(3/2+3/50\) and \(2-1/10+3/50\).
Thus
\[
|S_A(\alpha,\beta)|\ll_\varepsilon p^{1-1/100+\varepsilon}
\]
outside a set of \(O(p^{1+1/10+4/50})=O(p^{1.18})\)
specified exceptional unit frequencies. In particular the average
absolute value over **any** subset of unit frequencies of size
at least \(p^{5/4}\) saves a fixed power of \(p\), since on the
exceptional set the trivial bound is \(p\).

The exact chart (1) has this signed form with \(A=\nu h\bmod p^2\)
when \(h_0,v,k,i',j'\) and all induced coefficients are held fixed.
However its physical \(k,v\)-window Fourier coefficients can vary
with \(B+C\); no averaging theorem for those variable weights
follows from (5)--(6). In particular nothing here establishes the
generic grouped energy or lowers the global exponent.


## 4. A restricted actual grouped close-label sector

Fix one actual tuple in a retained prime-\(a\) box. Among second tuples with the same \(h_0,k\), restrict the three centered lift differences in \(i',j',v\) to intervals of lengths \(O(1+L_i),O(1+L_j),O(1+L_v)\). For each specified triple of second labels, (3) bounds second \((B,C)\) by
\(O_\varepsilon(p^{1/8+\varepsilon})\) at the critical scale. The actual first mass is \(O_\varepsilon(p^{2+\varepsilon})\), by the earlier low-cell bound and uniqueness of \(k\) for unit \(h_0\). Hence the ordered-pair contribution to the actual grouped energy is
\[
 \ll_\varepsilon p^{17/8+\varepsilon}
 (1+L_i)(1+L_j)(1+L_v).
\]
It is strictly below \(p^{9/4}\) when the product of the three difference lengths is at most \(p^{1/8-\xi}\), \(\xi>0\) fixed. More generally, if the second label obeys \(1+|i'-j'|\le D_0\), the corresponding bound is \(O_\varepsilon(p^{2+\varepsilon}\sqrt{D_0}(1+L_i)(1+L_j)(1+L_v))\). This saves only for the stated close-label sector, not for generic pairs with widely separated high labels.
