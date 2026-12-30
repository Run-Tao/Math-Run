# C3-93 — Large common divisors of the first norm and the sum

**Status.** Unconditional restricted-sector estimate, independently reconstructed and audited by AI reviewers. This estimate works even when the common first-edge gcd is small; no global exponent saving is asserted.

Use the actual normalization of C3-87 and C3-91:
\[
s=b+c,\quad h=ak-m,\quad t=1+a^2k,\quad
p_0=t-ah=am+1,\quad hbc=p_0s+a.
\]
The positive first-edge factors \(U_b=hb-p_0,\ U_c=hc-p_0\) have product
\[
P(a)=U_bU_c=p_0^2+ah.
\]
Put \(g=(U_b,U_c)\) and \(r=(P(a),s)\). Actual pairwise coprimality implies \(\gcd(h,p_0)=1\): a common divisor divides \(a=hbc-p_0s\) and \(p_0=am+1\). Thus \(g\mid c-b\), and \(\gcd(c-b,s)\le2\), as \((b,c)=1\).

## 1. Joint CRT modulus

For each prime power \(p^e\parallel r\), allocate \(e_b=\min(e,v_p(U_b))\) and \(e_c=e-e_b\le v_p(U_c)\). This gives a split
\[
r=r_br_c,\qquad r_b\mid U_b,\ s,\qquad r_c\mid U_c,\ s .
\]
The common divisor \((r_b,r_c)\) divides both \(g\) and \(s\), hence divides \((c-b,s)\le2\); this includes the full possible factor at the prime 2.

The exact identities \(sU_b=hb^2+a\), \(sU_c=hc^2+a\) imply
\[
a+b^2h\equiv0\pmod{sr_b},\qquad
a+c^2h\equiv0\pmod{sr_c}.
\]
The coefficients \(b^2,c^2\) agree modulo the gcd of these two moduli, since
\(c^2-b^2=s(c-b)\) and \((r_b,r_c)\mid c-b\).
The generalized CRT therefore constructs a single integer coefficient \(B_*\) with
\(B_*\equiv b^2\bmod sr_b\) and \(B_*\equiv c^2\bmod sr_c\). Both congruences are equivalent to
\[
a+B_*h\equiv0\pmod{L},\qquad
L=s\operatorname{lcm}(r_b,r_c)\ge sr/2.
\]

## 2. Primitive count and average over the sum divisor

Fix \(b,c\) and a split of a witness \(r\mid s\). From \(hbc\equiv s\bmod a\) and \((a,bc)=1\), we know \(d=(a,h)=(a,s)\mid s\mid L\).
Writing \(a=da',h=dh'\) gives
\[
a'+B_*h'\equiv0\pmod{L/d},\qquad (a',h')=1 .
\]
This lattice has index \(L/d\). Its scaled determinant in a centered rectangle of side lengths \(O(A/d),O(H/d)\) is comparable to \(Ld/(AH)\).
The primitive lattice-vector argument in [C3-87](Dot-C3-87-large-common-edge-primitive-lattice.md) bounds its population by \(O(1+AH/(dL))\). In particular the rank-one case has at most two ambient primitive vectors, not an unrestricted count along a short line.
Summing over \(d\mid s\) gives
\[
O_\varepsilon(X^\varepsilon(1+AH/(sr)))
\]
possibilities for \((a,h)\), and each actual point determines \(k=(hQ-s-a)/(a^2s)\) and \(m=ak-h\). There are divisor-many possible splits of any witness \(r\).

For \(r\asymp R\), \(r\mid b+c\) implies \(R\ll C\), where \(b\asymp B,c\asymp C,B\ll C\). Counting \(r,b\), followed by the residue class of \(c\bmod r\), gives \(O(RB(C/R+1))=O(BC)\) triples. Hence the total number with the actual norm–sum gcd \(r\asymp R\) is
\[
\boxed{N_r(R)\ll_\varepsilon X^\varepsilon\left(BC+\frac{ABH}{R}\right).}
\]
It is a witness upper bound, so retaining spurious outputs from the congruence or allowing different allocations cannot invalidate it. No primality, squarefreeness, or lower bound for \(g\) is needed.

At \(X=T^{35},A=T^4,B=C=T^5,H=T^6\), this becomes
\(T^{10+\varepsilon}+T^{15+\varepsilon}/R\) after relabeling \(\varepsilon\).
Thus every dyadic range \(R\ge T^{3+\delta}\), for fixed \(\delta>0\), has a strict power saving relative to \(T^{12}\), with uniform margins in sufficiently small neighborhoods; at \(R\asymp T^5\) it costs only \(T^{10+\varepsilon}\).
The generic small norm–sum gcd sector remains untreated.

## 3. Complementary exact gap identity

Let \(v=c-b\). Since \(U_b=gu,\ U_c=gw,\ (u,w)=1\),
\[
\gcd(P(a),(U_c-U_b)^2)
=g^2\gcd(uw,(w-u)^2)=g^2.
\]
But \(U_c-U_b=hv\), and \((P(a),h)=(p_0^2,h)=1\). Consequently
\[
\boxed{\gcd(P(a),v^2)=g^2.}
\]
In particular \(\gcd(P(a),v)\) lies between \(g\) and \(g^2\) in the divisibility sense. Combining [C3-91](Dot-C3-91-uniform-large-common-first-edge-removal.md) with this identity restricts generic surviving actual tuples to \(g<T^{1+\delta}\) and \(\gcd(P(a),v^2)<T^{2+2\delta}\). This is a constraint on the gap, different from the norm–sum pruning above; it does not prove a generic collision-energy saving.
