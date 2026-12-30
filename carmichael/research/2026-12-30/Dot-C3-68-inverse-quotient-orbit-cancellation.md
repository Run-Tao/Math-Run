# C3-68 — Inverse quotient cocycles and short multiplicative-orbit cancellation

**Status:** independently reconstructed and cross-audited by AI mathematical reviewers. The identities and exponential-sum estimates below concern the
genuine inverse quotient modulo a prime. They do not establish the
generic cross-cell carry-energy bound. The orbit statements average
transported frequencies and weights; they are not pointwise bounds for
each frequency in an orbit.

## 1. Exact inverse quotient law

Let \(p\) be prime, and let \(x,b\in\{1,\ldots,p-1\}\) be the canonical
representatives with \(xb\equiv1\pmod p\). Put
\[
 q_x=\frac{xb-1}{p}\in\{0,\ldots,p-1\},\qquad e_p(z)=e(z/p).
\]
In particular \(q_{b}=q_x\). For an integer \(1\le t<p\) define
\[
 j_t=\left\lfloor\frac{t x}{p}\right\rfloor,\qquad
 0\le k_t<t,\quad b+p k_t\equiv0\pmod t.
\]
Then the canonical inverse pair for \(tx\pmod p\) is
\[
 x_t=tx-pj_t,\qquad b_t=(b+p k_t)/t.
\]
Multiplication gives the exact integer identity
\[
 q_{x_t}=q_x+k_t x-j_t b_t.
\]
Modulo \(p\) this is
\[
 q_{tx}=q_x+k_t x-(j_t/t)x^{-1}\pmod p.                 \tag{1}
\]

For later completion arguments fix \(t,s\le R<p\). The pair
\((j_t,j_s)\) is constant on \(O(t+s)\) intervals of canonical
\(x\)'s. The compatible pair \((k_t,k_s)\) is determined by \(b\)
modulo \(l=\operatorname{lcm}(t,s)\), since
\(b\equiv-p k_t\pmod t\) and \(b\equiv-p k_s\pmod s\).
Thus the two pairs of carries give \(O(R^3)\) rectangles, each
consisting of an interval in \(x\) and an arithmetic progression
in \(b\) of step \(l\). The restriction \(xb\equiv1\pmod p\)
is retained throughout.

An interval mask and a progression mask with step coprime to \(p\)
both have Fourier \(L^1\)-norm \(O(\log p)\) under normalized
finite Fourier coefficients. Completing the two masks and applying
the Weil bound to
\(\sum_{x\ne0}e_p(Cx+D/x)\) gives, on such a rectangle \(I\times J\),
\[
 \sum_{\substack{x\in I,b\in J\\xb\equiv1\pmod p}}
       e_p(Cx+Db)
 =\frac{p-1}{p^2}\widehat{1_I}(-C)\widehat{1_J}(-D)
      +O(\sqrt p\log^2p),                              \tag{2}
\]
where the hatted coefficients in (2) are unnormalized.
In particular, if \(J\) has step \(l\),
\[
 |\widehat{1_I}(C)|\ll\min(|I|,p/(1+\|C\|_p)),\qquad
 |\widehat{1_J}(D)|\ll\min(|J|,p/(1+\|lD\|_p)),
\]
where \(\|z\|_p\) denotes the least absolute residue.

## 2. Scalar frequencies: explicit good set and an actual resonance

Define
\[
 S_A=\sum_{x=1}^{p-1}e_p(Aq_x),\qquad A\in\mathbb F_p.
\]
Since each \(t<p\) permutes the nonzero residues, (1) implies
\[
 S_A=R^{-1}\sum_x e_p(Aq_x)
        \sum_{t\le R}e_p(A[k_t x-(j_t/t)x^{-1}]).
\]
Cauchy--Schwarz therefore bounds \(|S_A|^2\) by \(p/R^2\) times
the sum over \(t,s\le R\) of the corresponding difference phases.

Call \(A\ne0\) good if
\[
 \min_{1\le |d|\le R^2}\|Ad\|_p\ge p^{1-\sigma}.
\]
On each rectangle of Section 1 the difference coefficients are
\(C=A(k_t-k_s)\) and \(lD=-A(lj_t/t-lj_s/s)\). The integer
multipliers of \(A\) have absolute value at most \(R^2\).
Unless both vanish, (2) bounds the main term by \(O(p^\sigma)\)
and the error by \(O(\sqrt p\log^2 p)\).

For the degenerate rectangles, write \(g=(t,s)\).
Equality \(j_t/t=j_s/s\) restricts \(x\) to a union of at most \(g\)
intervals of total length \(O(pg/\max(t,s))\).
Equality \(k_t=k_s\) allows at most \(\min(t,s)\) compatible
progressions modulo \(l\), of total size
\(O(pg/\max(t,s))\) as long as \(R^2<p\).
By (2), their total main term is
\(O(p(g/\max(t,s))^2)\), and the same rectangle error suffices.
Writing \(t=gu,s=gv\) with \((u,v)=1\), the number of primitive
pairs with \(\max(u,v)=m\) is \(O(m)\), whence
\[
 \sum_{t,s\le R}\left(\frac{(t,s)}{\max(t,s)}\right)^2
 \ll R.
\]
Combining the diagonal, degenerate, and nondegenerate parts gives
\[
 |S_A|^2\ll
 \frac{p^2}{R}
  +pR^3\bigl(\sqrt p+p^\sigma\bigr)\log^2 p .
\]
Choose \(R=\lfloor p^{1/8}\rfloor,\ \sigma=2/5\).
The two leading exponents are \(15/8\), and the other is \(71/40<15/8\).
Thus
\[
 |S_A|\ll_\epsilon p^{15/16+\epsilon}
\]
for every good \(A\). There are at most
\(O(R^2p^{1-\sigma})=O(p^{17/20})\) bad frequencies, since
multiplication by each nonzero \(d\) permutes \(\mathbb F_p\).

**Comparison with the elementary second moment.** For a fixed
integer \(q\), the equality \(xb=1+pq\) has at most
\(\tau(1+pq)\) ordered pairs of positive divisors. Consequently
\[
 \sum_{A\bmod p}|S_A|^2
 =p\sum_q\#\{x:q_x=q\}^2\ll_\epsilon p^{2+\epsilon}.
\]
Markov's inequality alone gives the \(p^{15/16+\epsilon}\) bound
outside a smaller, unspecified exceptional set of size
\(O_\epsilon(p^{1/8+\epsilon})\). The value of the preceding result
is the **explicit pointwise good-set condition**, not an improvement
of that almost-all estimate.

Uniform power cancellation for every nonzero scalar \(A\) is false
for the genuine map. Indeed \(q_x/p=(x/p)(b/p)-p^{-2}\), and the
canonical modular inverse graph is equidistributed in the unit
square, by (2) with \(C=D=0\) on rectangles. For fixed integer \(A\),
Riemann summation gives
\[
 \frac{S_A}{p}\longrightarrow
   \int_0^1\!\int_0^1 e(Auv)\,du\,dv .
\]
At \(A=1\) the imaginary part is
\[
 \int_0^1\frac{1-\cos(2\pi u)}{2\pi u}\,du>0.
\]
Thus \(|S_1|\gg p\). More quantitatively, the normalized box
discrepancy is \(O(p^{-1/2}\log^2p)\), and two-dimensional
integration by parts for \(e(Auv)\) bounds the normalized integral
error by \(O((1+A)^2p^{-1/2}\log^2p)\). For positive integers \(A\),
the imaginary part of the integral is
\[
 \frac1{2\pi A}\int_0^{2\pi A}\frac{1-\cos t}{t}\,dt
       \gg\frac{\log(2A)}{A}.
\]
Hence for \(1\le A\le p^{1/6-\epsilon}\),
\(|S_A|\gg_\epsilon p\log(2A)/A\) when \(p\) is sufficiently large.
This identifies a genuine low-frequency resonance, distinct from
the artificial carry-offset countermodel.

## 3. Uniform transported vector orbit

Let \(G\in\mathbb F_p[x]\) be a nonconstant polynomial of fixed degree
\(d\ge1\), with \(d+1<p\). Let \(F:\mathbb F_p^*\to\mathbb F_p\)
be any function and \(W:\mathbb F_p^*\to\mathbb C\) any weight with
\(|W|\le1\). Set
\[
 S(G,F,W)=\sum_{x\ne0} W(x)e_p(G(x)q_x+F(x)).
\]
For \(1\le t\le R\) put
\(G_t(z)=G(z/t)\), and likewise \(F_t,W_t\).

**Orbit lemma.** With \(R=\lfloor p^{1/8}\rfloor\),
\[
 \frac1R\sum_{t\le R}|S(G_t,F_t,W_t)|
       \ll_{d,\epsilon}p^{15/16+\epsilon}.              \tag{3}
\]
The estimate remains valid for a bounded-order Laurent polynomial
\(G\) having positive highest exponent \(d\ge1\), provided all pole
orders that arise are less than \(p\).

**Proof.** Changing variables to the canonical \(tx\pmod p\) gives
\[
 S(G_t,F_t,W_t)
 =\sum_x W(x)e_p(G(x)q_x+F(x))
       e_p(G(x)[k_t x-(j_t/t)x^{-1}]).
\]
Choose coefficients of absolute value at most one to align the
summands in the average over \(t\). Cauchy--Schwarz in \(x\) removes
the common phase and common weight, because \(\sum_x|W(x)|^2\le p\).
Partition the off-diagonal \(t,s\) terms into the rectangles from
Section 1. If \(k_t\ne k_s\), the rational phase
\[
 G(x)[(k_t-k_s)x-(j_t/t-j_s/s)x^{-1}]
\]
has degree \(d+1\ge2\) at infinity with nonzero leading coefficient.
Completion of the two masks adds only a linear and an inverse
term, so the Weil bound is \(O_d(\sqrt p)\), uniformly in the
completion frequencies. This is because the pole at infinity has
positive order \(d+1<p\), preventing an Artin--Schreier
degeneracy. The total nondegenerate error per \(t,s\) is
\(O_d(R^3\sqrt p\log^2p)\).

For \(k_t=k_s\), no cancellation is required. The possible \(b\)'s
belong to the union of at most \(\min(t,s)\) compatible
progressions modulo \(\operatorname{lcm}(t,s)\). Their number is
\(O(p(t,s)/\max(t,s))\), and each \(b\) determines \(x\).
The sum of this bound over \(t,s\le R\) is \(O(pR\log R)\),
as follows from the coprime shell counting above with first
instead of second power of \((t,s)/\max(t,s)\).
Consequently
\[
 \left(\frac1R\sum_{t\le R}|S(G_t,F_t,W_t)|\right)^2
 \ll_d \frac{p^2\log R}{R}+p^{3/2}R^3\log^2p.
\]
Taking \(R=\lfloor p^{1/8}\rfloor\) proves (3).

In particular, for \(G(x)=Ax^n\), \(n\ge1\), this controls the mean
over frequencies \(At^{-n}\) for every \(A\ne0\). Unlike the scalar
good-set theorem, no excluded set of starting \(A\)'s is needed.
A useful elementary consequence of this *orbit-averaged* result,
by also averaging over \(A\), is the sublinear level-set bound
\[
 \#\{x\ne0:x^n q_x=c\}\ll_{n,\epsilon}p^{15/16+\epsilon}
\]
for each \(c\pmod p\), by finite Fourier inversion. This is not an
individual bound for \(S(Ax^n,0,1)\).

### Forward orbit

There is a symmetric version transporting by \(t\), rather than
\(1/t\). Choose \(\ell_t\in[0,t)\) so that \(x+p\ell_t\) is
divisible by \(t\), and put \(j_t=\lfloor t b/p\rfloor\).
The canonical pair for \(x/t\bmod p\) is
\[
 z=(x+p\ell_t)/t,\qquad \bar z=t b-pj_t.
\]
Then
\[
 q_{x/t}=q_x-(j_t/t)x+\ell_t x^{-1}\pmod p.
\]
For the transported functions \(G(tz),F(tz),W(tz)\), the same proof
partitions \(x\) by the \(\ell_t,\ell_s\) classes modulo the least
common multiple and \(b\) by the two floor intervals. The coefficient
of \(x^{d+1}\) is now nonzero when \(j_t/t\ne j_s/s\). The degenerate
fraction equality bounds the union of possible \(b\)'s by
\(O(p(t,s)/\max(t,s))\), as before. Thus (3) also holds for the
forward orbit. For a Laurent \(G\) with only negative nonconstant
powers, swapping \(x\) and its inverse (\(q_x=q_{x^{-1}}\)) reduces
to one of these versions.

## 4. Scope for the actual carry

For a genuine lifted \(b=b_0+p i\), with \(x=b_0^{-1}\pmod p\)
canonical, put \(r=(b x-1)/p=q_x+x i\). Then direct expansion gives
\[
 \psi_p(b)\equiv
 x-p(xr+x^2/2)+p^2(xr^2+x^2 r)\pmod {p^3}.
\]
Thus the high carry includes quadratic terms in \(q_x\).
Simultaneous scaling of the two low inverse residues, their sum
\(h_0\), and the reciprocal top frequency preserves the low \(k\)
frequency; the difference of the scaled high phases can cancel
the leading quadratic quotient terms. Applying (3) to the
resulting linear quotient terms nevertheless requires keeping the
actual middle-congruence restrictions and transporting the twists
and weights consistently. These include two inverse quotient
variables and carry-dependent cutoffs. No such transfer is asserted
here, and the generic cross-cell problem remains open.
