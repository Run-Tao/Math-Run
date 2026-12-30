# C3-64 — An arbitrary-offset obstruction and exact reciprocal fibre bound

**Status:** independently reconstructed and cross-checked by AI mathematical reviewers. The first section constructs a counterexample to an abstract
model of the carry problem. Its base lifts are deliberately altered; it
says nothing negative about the genuine reciprocal map or the Carmichael
count. The second section gives an unconditional bound for a single
fibre of the genuine reciprocal map. Neither result proves a saving on
the generic cross-cell energy.

## 1. Normalization and the relevant energy

For an odd integer \(a\) write \(e_m(z)=\exp(2\pi i z/m)\) and
\[
 \psi_a(b)=b^{-1}-\frac a2b^{-2}\pmod{a^3},\qquad
 \phi_0(h)=h+\frac a2h^2,\qquad
 \phi_a(h,k)=\phi_0(h)-a^2kh.
\]
All inverses here are of units; fractions with denominator \(2\) are
interpreted modulo the stated odd modulus. The true congruence
\[
 \psi_a(b)+\psi_a(c)\equiv\phi_a(h,k)\pmod{a^3}
\]
is a necessary consequence of the normalization, not sufficient for a
Carmichael tuple. To see this, put \(U=b^{-1}+c^{-1}\) and
\(W=(bc)^{-1}\) modulo \(a^3\). Dividing the exact identity
\(h(bc+a(b+c))=(1+a^2k)(b+c)+a\) by the unit \(bc\) gives
\[
 h(1+aU)=(1+a^2k)U+aW.
\]
Expanding the reciprocal of \(1+aU\) yields
\[
 h\equiv U+a(W-U^2)+a^2(U^3-UW+kU)\pmod{a^3}.
\]
For odd \(a\), substitution into \(\phi_a\) cancels the
\(a^2\)-coefficient and gives \(U+a(W-U^2/2)\), which is
\(\psi_a(b)+\psi_a(c)\). For even \(a\), the same calculation with
integer \(a/2\) produces the extra term
\((a^3/2)(W-U^2)^2\equiv a^3/2\pmod{a^3}\), because \(U\) is even
and \(W\) is odd. In that case
\(\phi_a(h,k)-\psi_a(b)-\psi_a(c)\equiv a^3/2\pmod{a^3}\).

For ordinary nonnegative weights \(w_B,w_C,w_H,w_K\), define
\[
 U_B(\nu)=\sum_{b\ {\rm unit}}w_B(b)e_{a^3}(\nu\psi_a(b)),\qquad
 V(\nu)=\sum_{h,k}w_H(h)w_K(k)e_{a^3}(\nu\phi_a(h,k)),
\]
with \(U_C\) analogous. Orthogonality
\[
 \frac1m\sum_{\nu\bmod m}e_m(\nu z)=\mathbf1_{z\equiv0\bmod m}
\]
gives the exact weighted congruence count
\[
 \frac1{a^3}\sum_{\nu\bmod a^3}U_B(\nu)U_C(\nu)\overline{V(\nu)}.
\]
In particular, there is a single normalization factor \(a^{-3}\).

Fix a cell \(b=b_0+a i,c=c_0+a j\), with unit residues and
\(h=h_0+a v,\ h_0=b_0^{-1}+c_0^{-1}\pmod a\). A middle triple is one
satisfying
\[
 \phi_0(h)-\psi_a(b)-\psi_a(c)\equiv0\pmod{a^2}.
\]
Its raw carry is
\[
 D=\frac{\phi_0(h)-\psi_a(b)-\psi_a(c)}{a^2}\pmod a.
\]
For \(h_0\) a unit, let \(\kappa=D/h_0\pmod a\); the full congruence
requires \(k\equiv\kappa\pmod a\). Write \(w_{h_0}(D)\) for the total
number of middle triples in the relevant box giving this carry, summed
over all low cells with that \(h_0\). The grouped energy is
\[
 E=\sum_{h_0,D}w_{h_0}(D)^2
  =\frac1a\sum_{h_0,r\bmod a}
       \left|\sum_Dw_{h_0}(D)e_a(rD)\right|^2.
\]
For unit \(h_0\) and an interval of \(K<a\) allowed \(k\)'s, there are
at most \(K+1\) possible raw carries per \(h_0\), and the corresponding
count is at most
\[
 (a(K+1)E)^{1/2}.
\]
In the critical prime box \(a=p\asymp T^4\), \(X=T^{35}\),
\[
 B,C\asymp p^{5/4},\qquad H\asymp p^{3/2},\qquad
 K\asymp p^{3/4},\qquad V:=H/p\asymp p^{1/2}.
\]
Thus \(E\ll p^{9/4-\epsilon}\) on the unit-\(h_0\) domain would give a
strict local power saving \(O(p^{2-\epsilon/2})\). The same implication
holds if the energy itself is restricted to carries compatible with
the prescribed \(k\)-interval.

### 1.1. Arbitrary-separable-offset countermodel

The hypothesis that the two one-variable base lifts may be treated as
arbitrary offset functions is incompatible with such a uniform energy
bound, even with the genuine local derivative coefficients.

Let \(p\) be an odd prime, and take a common dyadic interval
\([B,2B)\) for \(b,c\), with \(B\asymp p^{5/4}\). Choose an integer
\(i_0\) such that \(p i_0+[0,p)\subset [B,2B)\). Such an integer exists
for all sufficiently large \(p\), because \(B/p\to\infty\).
For each unit \(b_0\pmod p\) choose the least positive representatives
\[
 x=b_0^{-1}\pmod p,\qquad X_0=b_0^{-1}\pmod{p^3}.
\]
Choose constants \(A_0,B_0\pmod p\), to be specified below, and define
the artificial base lift by
\[
 \widetilde\psi(b_0)
 =x+p A_0+p^2B_0+p i_0X_0^2-p^2X_0^3(i_0^2+i_0)
 \pmod {p^3}.
\]
Extend it in the high digit by precisely the local polynomial of the
genuine map:
\[
 \widetilde\psi(b_0+p i)
 =\widetilde\psi(b_0)-p iX_0^2+p^2X_0^3(i^2+i)
 \pmod {p^3}.
\]
On the common slice \(i=i_0\) this gives
\(\widetilde\psi(b_0+p i_0)=x+p A_0+p^2B_0\).
Thus the low digit, separability, and local high-digit derivative
coefficients are retained, but the base high digits are deliberately
changed.

For each nonzero \(h_0\pmod p\), the \(p-2\) ordered unit pairs with
\(x+y\equiv h_0\pmod p\) split according to the integer carry
\(c_0\in\{0,1\}\) in \(x+y=h_0+p c_0\). Select the larger part.
After optionally removing the diagonal and requiring \(b<c\), at
least \((p-4)/4\) pairs remain. On their common slice,
\[
 \widetilde\psi(b)+\widetilde\psi(c)
 =h_0+p(c_0+2A_0)+2p^2B_0\pmod {p^3}.
\]
Choose a common integer interval \(J_V\) of length \(\asymp V\) such
that \(h_0+p v\) belongs to the prescribed \(h\)-interval for every
\(v\in J_V\) and every \(0\le h_0<p\). This is obtained by removing
at most a constant number of endpoints from the interval of high
digits. Its length is less than \(p\). The middle congruence for the
selected pairs is precisely
\[
 v\equiv c_0+2A_0-\frac{h_0^2}{2}\pmod p.
\]
As \(A_0\) varies uniformly modulo \(p\), each right-hand side varies
uniformly. By averaging there is one \(A_0\) for which
\(\gg V\) distinct nonzero \(h_0\)'s have \(v\in J_V\).
For each such \(h_0\), this \(v\) is unique. The raw carry is
\[
 D=\frac{v+h_0^2/2-c_0-2A_0}{p}+h_0v-2B_0\pmod p.
\]
The numerator is divisible by \(p\) in the localization in which
\(2\) is invertible, and the formula is independent of the particular
pair \(x,y\) in the selected carry class. Hence this artificial model
satisfies
\[
 E\gg Vp^2\asymp p^{5/2}.
\]

Moreover, fix any prescribed interval of \(\asymp K\) values of \(k\)
with \(K\asymp p^{3/4}<p\). Keeping the chosen \(A_0\), vary \(B_0\)
uniformly modulo \(p\). For each selected nonzero \(h_0\), the
normalized carry \(\kappa=D/h_0\) is uniform, because the increment
\(-2/h_0\) is a unit. Averaging therefore selects one \(B_0\) for which
\(\gg VK/p\) of these \(h_0\)'s have \(\kappa\) in the allowed interval.
The energy restricted to compatible carries is then
\[
 E_{\rm compatible}\gg (VK/p)p^2
      =pVK\asymp p^{9/4}.
\]
Consequently even restricting the energy to allowed \(k\)'s does not
yield a uniform strict saving in this arbitrary-offset model.

This is a countermodel only to arguments which discard genuine
reciprocal base-lift arithmetic. It is not an example for
\(\psi_a\), not a counterexample to the actual energy conjecture,
and not a family of Carmichael tuples. In particular, additional
conditions such as coprimality of \(b,c\) have not been imposed.

## 2. A single exact fibre of the genuine reciprocal map

We now return to the genuine \(\psi_a\), with \(a\) odd. Let \(m=a^3\)
in this section; this symbol denotes a modulus, not the normalizing
integer of the Carmichael problem. Suppose \(b,c\) are positive units
modulo \(a\), both of size \(O(N)\), with \(1\le N<m\).
For a fixed \(\lambda\pmod m\) whose reduction modulo \(a\) is a unit,
let
\[
 R(\lambda)=\#\{(b,c):\ \psi_a(b)+\psi_a(c)\equiv\lambda\pmod m\}.
\]
For indicator weights the exact phase normalization is
\[
 R(\lambda)=\frac1m\sum_{\nu\bmod m}
   U_B(\nu)U_C(\nu)e_m(-\nu\lambda).
\]

**Fibre lemma.** Uniformly in these data, at polynomially bounded
heights,
\[
 R(\lambda)\ll_\epsilon X^\epsilon
          \left(1+\frac{N^{3/2}}{\sqrt m}\right).
\]

**Proof.** Set \(U=b^{-1}+c^{-1}\), \(W=(bc)^{-1}\) modulo \(m\).
The equation is
\[
 U-\frac a2 U^2+aW\equiv\lambda\pmod m.
\]
The inverse of the truncated polynomial \(z-a z^2/2\) modulo \(a^3\)
is \(z+a z^2/2+a^2 z^3/2\), as is verified by substitution. Thus,
writing
\[
 L=\lambda+\frac a2\lambda^2+\frac{a^2}{2}\lambda^3,\qquad
 C_*=a+a^2\lambda,
\]
we have \(U\equiv L-a(1+a\lambda)W\pmod m\). Multiplication by \(bc\)
gives the bilinear congruence
\[
 Lbc\equiv b+c+C_*\pmod m.
\]
Here \(L\equiv\lambda\pmod a\), hence \(L\) is a unit modulo \(m\).

Take integer representatives of \(\lambda,L,C_*\). By Dirichlet's
pigeonhole argument, there are integers \(u,v\) with
\[
 1\le u\le \lfloor\sqrt{mN}\rfloor<m,\qquad
 v\equiv Lu\pmod m,\qquad
 0<|v|\ll\sqrt{m/N}.
\]
The nonvanishing follows since \(L\) is a unit and \(0<u<m\).
For every solution there is an integer \(j\) such that
\[
 vbc-u(b+c+C_*)=m j.
\]
As \(b,c\) vary over intervals of height \(O(N)\), the possible \(j\)'s
lie in an interval of length
\[
 O\left(\frac{|v|N^2+uN}{m}\right)
       =O\left(\frac{N^{3/2}}{\sqrt m}\right).
\]
The term involving \(C_*\) shifts this interval but does not change
its length; there is no assumption that \(C_*\) is a small
representative. Hence there are at most
\(O(1+N^{3/2}/\sqrt m)\) integers \(j\).

For each such integer \(j\), factor
\[
 (vb-u)(vc-u)=u^2+vuC_*+vmj.
\]
The right-hand side is nonzero. For example, \(vb=u\) combined with
the congruence above would imply \(m\mid u(b+C_*)\). But \(C_*\) is
divisible by \(a\) and \(b\) is a unit, so \(b+C_*\) is a unit modulo
\(m\), contrary to \(0<u<m\). The case \(vc=u\) is identical.
The nonzero integer on the right has polynomial size in \(X\).
Its signed divisors give \(O_\epsilon(X^\epsilon)\) choices of
\((b,c)\), because \(v\ne0\). Summing over \(j\) proves the lemma.

In the critical prime box, \(m=p^3\) and \(N\asymp p^{5/4}\). The bound
becomes
\[
 R(\lambda)\ll_\epsilon p^{3/8+\epsilon}.
\]
This is a genuine estimate for the actual reciprocal map. It applies
to a single unit-\(\lambda\) fibre and does not apply to the artificial
base lifts of Section 1.

### 2.1. Special arithmetic progression of targets

For fixed \(h_0,k\), take \(h=h_0+p v_0\), with \(h_0\ne0\pmod p\).
The genuine congruence uses
\[
 \lambda(v_0)=\phi_0(h_0+p v_0)-p^2 k h_0\pmod{p^3}.
\]
Expanding its associated \(L\) gives
\[
 L(v_0)=h_0+p(v_0+h_0^2)
      +p^2(2h_0v_0+h_0^3-k h_0)\pmod{p^3},
 \qquad C_*\equiv p+p^2 h_0\pmod{p^3}.
\]
Thus the coefficient \(L\) runs through the arithmetic progression
with step \(p(1+2p h_0)\), while the constant is fixed.
The range of \(v_0\) has length \(V\asymp p^{1/2}\).
The single-fibre bound alone gives
\[
 \sum_{v_0\in J_V} R(\lambda(v_0))
       \ll_\epsilon p^{7/8+\epsilon}.
\]
This does not yield the required generic grouped carry-energy
estimate. In particular multiplying the single-fibre bound by an
interval count cannot replace a genuine incidence estimate for the
whole arithmetic progression. A simultaneous multiplier retaining the
single-fibre factorization scale would need to keep the residue of
\(u p(1+2p h_0)\) modulo \(p^3\) of size \(O(p^{3/8})\);
as a multiple of \(p\), it would have to vanish. This forces
\(p^2\mid u\), and then the residue of \(L(0)u\) is either zero or has
size at least \(p^2\), since \(L(0)\) is a unit. This is incompatible
with the single-fibre coefficient scale \(p^{7/8}\) for \(0<u<p^3\).
It is an obstruction to that particular simultaneous-multiplier
argument, not a proof that all aggregate approaches fail.

### 2.2. Even moduli and small nonunit low residues

The preceding single-fibre estimate also has an even-modulus version.
Let \(a\) be even. Since \(b,c\) are units, \(U=b^{-1}+c^{-1}\) and
\(\lambda\) are even, whereas \(W=(bc)^{-1}\) is odd. Set
\[
 u_*=U/2,\qquad z=(\lambda-aW)/2
       \pmod{a^3/2}.
\]
The equation is \(u_*-a u_*^2\equiv z\). Its inverse modulo \(a^3/2\)
is \(z+a z^2+2a^2z^3\), as direct substitution shows. Multiplying
by two and expanding, the terms not divisible by \(a^3\) give
\[
 U\equiv L-a(1+a\lambda)W+a^3/2\pmod{a^3},
 \qquad
 L=\lambda+\frac a2\lambda^2+\frac{a^2}{2}\lambda^3.
\]
Indeed the extra term \((a^3/2)W^2\) is \(a^3/2\) because \(W\) is
odd; the other third-order terms involving \(\lambda\) vanish since
\(\lambda\) is even. Multiplication by the odd unit \(bc\) yields
\[
 Lbc\equiv b+c+C_*\pmod{a^3},\qquad
 C_*=a+a^2\lambda+a^3/2.
\]
As before, \(C_*\) is divisible by \(a\), so \(b+C_*\) and \(c+C_*\)
are units. The factorization proof above still applies provided the
Dirichlet residue \(v\) is nonzero. A sufficient condition is
\[
 \frac{m}{(L,m)}>\lfloor\sqrt{mN}\rfloor,\qquad m=a^3,
\]
since a zero residue would imply \(m/(L,m)\mid u\). This same
condition allows a nonunit \(L\) in the odd-modulus lemma as well.

For the actual carry congruence, the even-modulus shift is
\(\delta_a=a^3/2\): \(\lambda=\phi_0(h)-a^2kh-\delta_a\pmod{a^3}\), and
\(h_0\) is even. Thus \(L\equiv\lambda\equiv h_0\pmod a\), and
prime by prime \((L,a^3)\le(h_0,a)^3\). At the critical scale,
\(N\asymp a^{5/4}\), so any fixed cutoff
\((h_0,a)\le a^\delta\) with \(\delta<7/24\) satisfies the
sufficient nonvanishing condition for large \(a\) (up to the fixed
range constants). No squarefreeness or restriction on powers of two
is required. Consequently the same \(O_\epsilon(a^{3/8+\epsilon})\)
single-fibre bound holds on this small-gcd domain for both parities. For actual tuples the complementary large-gcd sector is already power-sparse by C3-58: since (h,a)=(s,a), fixing a,k,s and taking divisor-many h gives O(X^epsilon MC/G) for gcd at least G. This deletion does not establish an analogous bound for all relaxed congruence candidates.

For completeness, in the even case the targets with fixed \(h_0,k\)
again give an arithmetic progression for \(L\). In fact
\[
 L(v_0)=h_0+a(v_0+h_0^2)
       +a^2(2h_0v_0+h_0^3-kh_0)-\delta_a\pmod{a^3},
 \qquad C_*\equiv a+a^2h_0+\delta_a,
\]
where \(\delta_a=a^3/2\) (and \(\delta_a=0\) for odd \(a\)). The two
terms \(a^3v_0^2/2\) in the expansion cancel modulo \(a^3\), which
is why the same affine step \(a(1+2ah_0)\) survives. The aggregate
progression problem remains open for either parity.

**Conclusion.** The first result rules out a uniform arbitrary-offset
carry argument, whereas the second supplies a real reciprocal-map
constraint for individual targets. A power saving in the generic
cross-cell carry energy still requires information about the
progression of genuine reciprocal targets or another genuinely
arithmetic source of cancellation.
