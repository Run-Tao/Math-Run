# Two precise barriers to purely middle/canonical-residue approaches

**Status.** Independently cross-checked countermodels/lower bounds for stated relaxed problems, not counterexamples to Carmichael estimates. They explain why the actual inverse-square condition in the full-s CRT chart cannot simply be discarded.

## 1. Artificial canonical H can have large all-distinct fourth energy

Let \(p\) be prime, \(C=p^{5/4}\), \(L=C/p\). For each \(s\asymp C\), \(p\nmid s\), take \(b\) in a fixed fractional interval strictly below \(s/2\), so \(b,c=s-b\) are comparable in size, \((b,s)=1\) and \(p\nmid bc\). Elementary Möbius interval counting gives \(\gg_\varepsilon s^{1-\varepsilon}\) admissible \(b\): the interval count of units is its relative length times \(\varphi(s)\), with error \(O(\tau(s))\), and removing multiples of \(p\) costs \(O(s/p+1)\).
Keep the genuine unit rational residue
\[
f(b)=[(s+p)/(bc+ps)]_{p^2}.
\]
Define artificial
\[
\widetilde H_s(b)=[f(b)]_s,\qquad
\widetilde z_s(b)=(f(b)-\widetilde H_s(b))\bar s\bmod p^2
=\lfloor f(b)/s\rfloor .
\]
This preserves exactly the \(p^2\)-relation and canonical \(H\) range, but generally violates the true condition \(Hb^2\equiv-p\bmod s\). There are \(J=\lceil p^2/s\rceil\asymp p^{3/4}\) possible bins.

For a same-bin, same-low distinct pair, \(f(b')-f(b)=pe\) with \(|e|\ll L\), and \(b'-b=pd\), \(0<|d|\ll L\). Taylor expansion modulo \(p^2\) gives \(e\equiv A_s(b_0)d\bmod p\), where \(A_s=-s(s-2b_0)/(b_0^2(s-b_0)^2)\). For each \(d,e\) this rational equation has at most four admissible low roots, with \(O(L)\) pairs of high coordinates for each root. Thus the number of repeated strict-low pairs across all bins is \(O(L^3)\) for a fixed \(s\). A mirror-low pair \(b'\equiv s-b\bmod p\) is counted after reflection within a symmetrically enlarged comparable box, preserving \(f\); exact mirrors do not occur in the strict lower-half original interval. This has the same bound.

Let \(D_j\) be the number of occupied distinct exchange-low classes in bin \(j\). Then
\[
\sum_j D_j\gg_\varepsilon p^{5/4-\varepsilon},
\]
since the loss from repeats is \(O(L^3)\). Convexity gives \(\sum_j D_j^2\gg_\varepsilon p^{7/4-\varepsilon}\), \(\sum_j D_j^4\gg_\varepsilon p^{11/4-\varepsilon}\) after relabeling \(\varepsilon\). Ordered all-four-distinct counts in each bin are at least \((D_j)_4\ge c D_j^4-O(1)\); subtracting \(O(J)\) is negligible.
Summing over \(\asymp p^{5/4}\) unit sums shows that this artificial map has
\[
\widetilde E_2\gg_\varepsilon p^{3-\varepsilon},
\qquad
\widetilde E_{4,\mathrm{good}}\gg_\varepsilon p^{4-\varepsilon}.
\]
The latter exceeds the target \(p^{7/2}\) scale even after demanding distinct exchange-low classes. This demonstrates the limitation of using only the genuine middle rational map and canonical range of \(H\). This example uses all the bins, not the original short \(j\)-window.

## 2. Middle-only relaxation can saturate the critical count even with short j

Retain \(p\nmid bcs\), but **not** full \((b,c)=1\). For nonzero low \(x,y\bmod p\), \(x+y\ne0\), let \(h_0=[x^{-1}+y^{-1}]_p\). Write \(b=x+pi,c=y+pj,h=h_0+pv\). The genuine middle equation \(hQ\equiv s+p\bmod{p^2}\) becomes
\[
v\equiv C_{x,y}-x^{-2}i-y^{-2}j\pmod p
\]
with the actual low-dependent affine offset. Its homogeneous lattice has index \(p\). Normalize widths \(L=p^{1/4},L,V=p^{1/2}\) in the three high coordinates; the scaled lattice has determinant \(p/(L^2V)=1\).

Fix a sufficiently small positive constant \(\varepsilon_0\). For large \(p\) the number of nonzero integer difference vectors of normalized sup norm \(<\varepsilon_0\) is \(O(\varepsilon_0^3p)+o(p)\). For each such vector with \((i,j)\ne(0,0)\bmod p\), its homogeneous equation on \((-x^{-2},-y^{-2})\) admits at most \(p\) choices of coefficient pairs, each with at most four lifts \(x,y\); if \(i=j=0\), then nonzero \(v\) in the short range cannot satisfy the equation. The union of bad low pairs is at most \(O(\varepsilon_0^3p^2)+o(p^2)\). Thus a positive fraction of the admissible low cells has first minimum at least \(\varepsilon_0\).

Minkowski's second theorem and scaled determinant 1 give a bounded third minimum \(O(\varepsilon_0^{-2})\). Three independent lattice vectors of bounded normalized lengths span a sublattice of bounded covering radius via their fundamental parallelepiped. Accordingly every affine coset has a point in any prescribed sufficiently wide, fixed-constant translated normalized rectangle, regardless of the actual offset. Choose positive disjoint intervals for \(i,j\) of sufficiently large fixed multiples of \(L\), and a positive interval for \(v\) of a sufficiently large fixed multiple of \(V\). These give \(b,c\asymp p^{5/4}\), \(b<c\), \(h\asymp p^{3/2}\), with \(p\nmid bcs\). Every good low cell contributes at least one tuple, giving \(\Omega(p^2)\) solutions to this weakened middle congruence.

Here \(h<p^2\) for all sufficiently large \(p\), so it is the genuine canonical \(f(b)\). Setting \(\widetilde H=f\bmod s\) as above gives \(\widetilde z=\lfloor h/s\rfloor\asymp p^{1/4}\), now in the actual short-scale \(j\)-range. Thus even retaining the genuine rational middle relation and short \(j\) does not imply a strict uniform saving for the unit-only relaxation. This lower bound is for suitably wide fixed-constant comparable boxes and does not claim full \((b,c)=1\) or the true inverse-square condition.

Both examples justify keeping the real inverse-square congruence in any genuine separated-class moment or actual counting argument. They are not impossibility results for methods using that arithmetic condition.
