# C3-70 — Two inverse-quotient phases on a common multiplicative orbit

**Scope (independently reconstructed and cross-audited by AI mathematical reviewers).** This is a prime-modulus exponential-sum theorem for the genuine
canonical inverse quotient with *transported* coefficient functions and
weights. The bad-ratio estimate in Section 3 concerns only the already
proved middle-cell mass. Neither supplies the generic grouped high-carry
energy estimate.

## 1. Definitions and good ratios

Let \(p\) be prime, write \(e_p(z)=\exp(2\pi i z/p)\), and for
\(x\in\mathbb F_p^\times\) let \(x,b=\bar x\) on the right-hand side below
denote the canonical representatives in \(\{1,\ldots,p-1\}\). Define
\[
q_x=(x b-1)/p.
\]
Fix \(\lambda\in\mathbb F_p^\times\), and similarly write \(y=\lambda x\),
\(c=\bar y=\lambda^{-1}b\) with canonical representatives when needed.
Fix \(0<\epsilon_0<1/2\) and \(H_0=p^{1/2-\epsilon_0}\).
Call \(\lambda\) good when the lattice
\[
\Lambda_\lambda=\{(u,v)\in\mathbb Z^2:u\equiv\lambda v\pmod p\}
\]
has no nonzero vector with \(\max(|u|,|v|)\le H_0\). Its determinant is
\(p\). A bad ratio admits such a vector with \(uv\ne0\): indeed zero
in either coordinate forces the other to be a multiple of \(p\).
Each vector determines at most one ratio. Hence the number of bad ratios
is \(O(H_0^2)=O(p^{1-2\epsilon_0})\).

Let \(G,H\in\mathbb F_p[X,X^{-1}]\) have bounded Laurent degrees. Write
\(d\) for the larger of their highest exponents and suppose \(d\ge1\).
Their coefficients \(g_d,h_d\) of \(X^d\) are not both zero.
Assume the fixed pole orders in the proof below are less than \(p\)
(in particular \(d+1<p\)). Let \(F:\mathbb F_p^\times\to\mathbb F_p\)
be arbitrary, as may be the complex weight \(W\) subject to \(|W|\le1\).
Set
\[
S_\lambda(G,H,F,W)
=\sum_{x\ne0}W(x)e_p\bigl(G(x)q_x+H(x)q_{\lambda x}+F(x)\bigr).
\]
For positive integers \(t<p\), put
\(G_t(z)=G(z/t),H_t(z)=H(z/t),F_t(z)=F(z/t),W_t(z)=W(z/t)\).

## 2. The transported orbit estimate

**Theorem.** Suppose \(\lambda\) is good, \(2R<p\), and \(R^2\le H_0\).
Then
\[
\left(\frac1R\sum_{1\le t\le R}
|S_\lambda(G_t,H_t,F_t,W_t)|\right)^2
\ll_D \left(\sum_{x\ne0}|W(x)|^2\right)
\left(\frac{p\log(2R)}R+R^6\sqrt p\log^4(2p)\right),             \tag{1}
\]
where \(D\) is a bound for the Laurent pole orders. In particular, if
\(0<\epsilon_0\le5/14\), \(R=\lfloor p^{1/14}\rfloor\), and \(p\) is
sufficiently large, then
\[
\frac1R\sum_{t\le R}|S_\lambda(G_t,H_t,F_t,W_t)|
\ll_{D,\varepsilon}p^{27/28+\varepsilon}.                      \tag{2}
\]
More generally for \(R=\lfloor p^\eta\rfloor\), \(0<\eta<1/12\) and
\(2\eta\le1/2-\epsilon_0\), (1) gives a positive power saving over \(p\).
The norm of \(W\) in (1) may yield an additional absolute improvement.

**Proof.** For the canonical inverse pair \(x,b\), let
\[
 J_t(x)=\lfloor tx/p\rfloor,\qquad
 0\le K_t(b)<t,\quad b+pK_t(b)\equiv0\pmod t.
\]
Then the canonical pair for \(tx\pmod p\) is
\(tx-pJ_t(x),(b+pK_t(b))/t\). Multiplying its entries gives
\[
 q_{tx}=q_x+K_t(b)x-(J_t(x)/t)x^{-1}\pmod p.                     \tag{3}
\]
For \(y=\lambda x\) the same identity gives
\[
 q_{ty}=q_y+K_t(c)\lambda x-
              (J_t(y)/t)\lambda^{-1}x^{-1}\pmod p.            \tag{4}
\]

Changing variables \(z=tx\) in each transported sum, (3)--(4) exhibit a
common factor
\( W(x)e_p(G(x)q_x+H(x)q_{\lambda x}+F(x))\).
Choose unit complex coefficients to align the \(t\)-summands before
applying Cauchy--Schwarz in \(x\). The square of the mean in (1) is
bounded by \(\sum |W|^2/R^2\) times the sum over \(t,s\le R\) of absolute
correlations
\[
\left|\sum_{x\ne0} e_p\left(
 G(x)(A x-Bx^{-1})+
 H(x)(\lambda A' x-\lambda^{-1}B'x^{-1})
\right)\right|,                                               \tag{5}
\]
where
\[
\begin{split}
 A&=K_t(b)-K_s(b), & B&=J_t(x)/t-J_s(x)/s,\\
 A'&=K_t(c)-K_s(c),& B'&=J_t(y)/t-J_s(y)/s.
\end{split}
\]
These coefficients vary with the canonical residues.

Fix \(t,s\), let \(g=(t,s)\) and \(l=\mathrm{lcm}(t,s)\).
The pairs of floor functions \((J_t(x),J_s(x))\) and
\((J_t(y),J_s(y))\) each give \(O(t+s)\) intervals.
The pairs \((K_t(b),K_s(b))\) and \((K_t(c),K_s(c))\) are fixed by
their respective denominator residue classes modulo \(l\).
This partitions (5) into \(O((t+s)^2l^2)=O(R^6)\) masks, each an
intersection of interval conditions on \(x,y\) and progression
conditions (step \(l\)) on \(b,c\), with all phase coefficients fixed.

On each mask with
\[
g_d A+\lambda h_d A'\ne0\pmod p,
\]
the rational phase in (5) has a pole at infinity of order \(d+1\ge2\).
The four masks have normalized finite Fourier \(L^1\)-norms
\(O(\log(2p))\). Completing the masks adds only a multiple of \(x\)
and a multiple of \(x^{-1}\), since \(y=\lambda x\) and
\(c=\lambda^{-1}x^{-1}\). The pole of order \(d+1<p\) cannot be lost
or be an Artin--Schreier pole. The rational-function Weil bound is
therefore \(O_D(\sqrt p)\) for each completed sum. The total contribution
of these masks for fixed \(t,s\) is
\(O_D(R^6\sqrt p\log^4(2p))\).

For the remaining masks, first suppose both \(g_d,h_d\ne0\).
Fixing \(b\bmod l\) determines \(A\), and
\(g_dA+\lambda h_d A'=0\) determines \(A'\bmod p\).
There is at most one integer \(A'\) in its possible range
(\(|A'|<R\)), because \(2R<p\). The equation
\(K_t(c)-K_s(c)=A'\) then allows at most \(\min(t,s)\) pairs
of carry values, each determining at most one class of \(c\bmod l\)
by the Chinese remainder theorem. For each allowed pair of
progressions, write \(b=b_*+l u,c=c_*+l v\). The condition
\(b\equiv\lambda c\pmod p\) is an **affine** translate of
\(\Lambda_\lambda\) in the coordinates \(u,v\), since \(l\) is coprime
to \(p\). Both \(u,v\) range over intervals of length \(O(p/l)\).

For clarity, in a translated square of side \(L\), a two-dimensional
lattice of determinant \(p\) and shortest-vector sup-norm at least
\(H_0\) has
\[
O(1+L/H_0+L^2/p)
\]
points. One can see this by taking differences from a point in the
square and using successive minima \(\mu_1,\mu_2\) in the fixed sup-norm:
the standard lattice-point bound
\(O((1+L/\mu_1)(1+L/\mu_2))\), \(\mu_2\ge\mu_1\ge H_0\),
and Minkowski's second theorem
\(\mu_1\mu_2\asymp p\) give the asserted estimate.
Here \(L\ll p/l\), so since \(l\le R^2\le H_0<\sqrt p\), the bound is
\(O(p/l^2)\). Summing over at most \(l\) possible \(b\)-classes and
\(\min(t,s)\) possible \(c\)-classes for each gives at most
\[
O(p\min(t,s)/l)=O\bigl(p\,g/\max(t,s)\bigr)                       \tag{6}
\]
canonical inverse-pair points in all degenerate masks. No oscillation
estimate is needed for them.

If precisely one of \(g_d,h_d\) is zero, the degeneracy instead forces
\(A=0\) or \(A'=0\). The active denominator then belongs to at most
\(\min(t,s)\) residue classes modulo \(l\), each of cardinality
\(O(p/l)\); each denominator determines \(x\). This gives (6) again.
The diagonal \(t=s\) is also covered by (6).

Finally,
\[
\sum_{t,s\le R}\frac{(t,s)}{\max(t,s)}\ll R\log(2R).
\]
Indeed, write \(t=gu,s=gv\) with \((u,v)=1\), sort primitive pairs
by \(m=\max(u,v)\), and use \(O(m)\) such pairs with
\(O(R/m)\) values of \(g\). Inserting (6) and the nondegenerate
bound in Cauchy--Schwarz proves (1). Since
\(p^2/R\) and \(p^{3/2}R^6\) both have exponent \(27/14\) at
\(R=p^{1/14}\), (2) follows.

## 3. Bad-ratio middle-cell mass

Here the result is only a positive counting statement about the
middle digit, not high-carry phases. At the critical wing take prime
\(a=p\) and the two low inverse residues \(x,y\ne0\).
Let \(n(x,y)\) count triples \((i,j,v)\) in intervals of lengths
\(I,J\asymp p^{1/4}\), \(V\asymp p^{1/2}\), satisfying the middle
congruence
\[
x^2 i+y^2 j+v\equiv C_{x,y}\pmod p.
\]
The previously established low-cell energy bound (valid for arbitrary
affine offsets \(C_{x,y}\)) gives
\(\sum_{x,y}n(x,y)^2\ll_\varepsilon p^{2+\varepsilon}\).
The number of low cells with \(y/x\) bad is
\(O(p^{2-2\epsilon_0})\). Thus
\[
\sum_{(x,y):\,y/x\text{ bad}}n(x,y)
\ll_\varepsilon p^{2-\epsilon_0+\varepsilon}
\]
by Cauchy--Schwarz. This is a valid pruning of the middle-cell mass.
It gives no assertion about the high-carry grouped energy within or
across these cells. In particular one cannot replace the genuine
short high-coordinate windows by their transported analogues,
or infer a pointwise bound on a fixed nontransported phase from (1).
