# Dual mismatch divisor-trace chart for the actual prime high weighted term

Jan 2. Exact follow-on to the reviewed rational t-chart actual weighted h completion. It reorganizes remaining signed term as a divisor trace on a short mismatch interval; no joint upper bound beyond the previous \(Kp^{3/2+o(1)}\) is claimed.

## 1. Actual Fourier expression

Use the previous note notation \(t=(2b+a)/a\pmod p\), \(Q=t^2+3\), \(x=-(3t^2-2t+3)\), \(y=4t\), \(\lambda=Q/(4k)\), \(\mu=\lambda(t-1)/2\), \(C=x\lambda+y\mu=-Q^2/(4k)\pmod{p^2}\). Assume p>3, all a,b,h,k actual positive <p, a+b<p, Q unit. The low support is \(a=\lambda h,b=\mu h\pmod p\) taking least representatives. The branch \(t=1\) has b=0 and t=−1 has a+b=p, so their original weighted contributions vanish; discard them. Use nonnegative bounded separated actual interval weights. The exact high residual and completion were audited in the preceding note.

Define plus-sign original Fourier coefficient
\[
\mathcal W_j(r)=p^{-1}\sum_{z=0}^{p-1}W_j(z)e_{p^2}(r z)
\]
for j=A,B,H. For each low t,ν nonzero and k, the three real-twisted weight expansions in h give frequencies
\[
r_a=-\nu x-pu,\quad r_b=-\nu y-pv,\quad r_h=\nu C-pw\pmod{p^2}.
\]
Here u,v,w range modulo p independently. Each r therefore ranges over the p lifts of its indicated low residue. The exact completed h trace is
\[
\mathrm{Tr}_p(D,L)=\sum_{h\ne0\bmod p}e_p(D/h^2+Lh),
\quad D=-16\nu k/Q,\quad
L=w+u\lambda+v\mu.
\]
Since \(C=x\lambda+y\mu\) modulo p², its linear coefficient satisfies the equivalent exact formula
\[
L=-\frac{r_h+\lambda r_a+\mu r_b}{p}\pmod p.
\tag{1}
\]
The numerator is divisible by p, using lifts of \(\lambda,\mu\) modulo p², and is well-defined up to multiples of p². The full high discrepancy is
\[
\mathcal H_p=\frac1p\sum_{\substack{t\bmod p\\Q\ne0,t\ne\pm1}}\sum_{\nu\ne0\bmod p}\sum_k
W_K(k)e_p(-\nu(t-1)^2)
\sum_{\substack{r_a\equiv-\nu x,\ r_b\equiv-\nu y,\\r_h\equiv\nu C\ (p)}}\mathcal W_A(r_a)\mathcal W_B(r_b)\mathcal W_H(r_h)\mathrm{Tr}_p(D,L),
\tag{2}
\]
with r frequencies modulo p² and k actual positive integer. This expression follows by finite Fourier inversion with the normalized coefficients above; in particular the only outer normalization is 1/p.

For smooth compactly supported dyadic weights with uniformly normalized derivatives, summation by parts permits restricting signed representatives \(|r_j|\ll X^\epsilon p^2/J\), with any required polynomially small error by enough derivatives (and vanishing outside their actual intervals). No such compact restriction is claimed for general BV weights; (2) without truncation remains exact.

## 2. Hensel-lift dual mismatch and original short frequency product

For each pair r_a,r_b in (2) and a fixed admissible low branch (ν,t), solve the two lifts
\[
r_a=\nu^*(3(t^*)^2-2t^*+3),\quad r_b=-4\nu^*t^*\pmod{p^2}
\]
with \((\nu^*,t^*)\equiv(\nu,t)\pmod p\). The Jacobian determinant in ν,t is \(12\nu(t^2-1)\), a unit by exclusions. Expanding each lift by adding p times a field variable gives an invertible linear system for the two high digits, hence a unique lift. The number of admissible low branches is at most two: for t nonzero eliminate ν via r_b; the resulting polynomial in t is degree at most two and nonconstant, with coefficients \(3r_b,4r_a-2r_b,3r_b\); if r_b=0 the only t is 0 and ν is uniquely \(r_a/3\). All low frequencies are not simultaneously zero since x,y never vanish together.

Use \(Q^*=(t^*)^2+3\), and \(\lambda^*,\mu^*,C^*\) evaluated at the lifted t and actual k. Formula (1) is unchanged by this t lift: changing by pz changes its numerator modulo p² by \(pz(\lambda' r_a+\mu' r_b)\), which is 0 modulo p² because \(r_a=-\nu x,r_b=-\nu y\) modulo p and \(x\lambda'+y\mu'=0\) identically. Changing ν lift does not alter its low value or (1). The low D and scalar outer phase in (2) are also unchanged.

Put \(R=k r_h\) for the signed integer representative of r_h (not reduced after multiplication), and \(R_0\equiv-\nu^*(Q^*)^2/4\pmod{p^2}\), choose any integer representative R0. The low r_h condition says \(R\equiv R_0\pmod p\). Set
\[
\Delta=(R-R_0)/p\pmod p.
\]
Then because \(\lambda^* r_a+\mu^* r_b=-\nu^* C^*\), equation (1) gives
\[
L=-\Delta/k\pmod p,\qquad D=-16\nu k/Q.
\]
The complete change of variable \(h=k z\) therefore gives
\[
\mathrm{Tr}_p(D,L)=\sum_{z\ne0\bmod p}e_p(-\Delta z-16\nu/(kQ z^2)).
\tag{3}
\]
All quantities in (3) only depend on the appropriate indicated residues. This is an exact mismatch trace, not a second independent high equation.

For each fixed r_a,r_b and branch, put (3) into (2); the remaining k,r_h sum becomes
\[
\sum_{\substack{R\equiv R_0\ (p)\\k\mid R,\ k\in I_K,\ r_h=R/k\text{ signed rep}}}
W_K(k)\mathcal W_H(R/k)\mathrm{Tr}_p(-16\nu/(kQ),-\Delta).
\tag{4}
\]
The weights and congruence are exact, including sign of R. Here R cannot be zero: r_h is a unit modulo p because C and ν are units. For smooth weights at the cap, \(|R|\ll X^\epsilon K p^2/H=Z^{23+O(\epsilon)}<p^2=Z^{34}\); hence the mismatch ranges lie in an integer interval of length \(O(X^\epsilon Kp/H)=Z^{6+O(\epsilon)}\), translated by the fixed R0 high digit. Each actual R has divisor-many k by the ordinary divisor bound. This short mismatch interval and actual divisor mask replace the free high r_h and k dimensions: no completed period or independent k is granted. The dual outer weights \(\mathcal W_A(r_a),\mathcal W_B(r_b)\) remain actual.

Taking absolute values in (4) and applying the pointwise \(O(\sqrt p)\) trace bound recovers only the previous \(K p^{3/2+o(1)}\) after all weights. There is no claimed signed bound in the short Δ interval, whose lengths per k are about p/H and whose residue k|R0+pΔ is essential.

## 3. Exact alternative linear-in-nu completion and its sparse support restriction

For fixed integer lift t0 and ν0 in F_p*, one may use natural (not necessarily least) frequency lifts
\[
r_a=-\nu_0 x(t_0)+p\alpha,\quad
r_b=-\nu_0 y(t_0)+p\beta,\quad
r_h=\nu_0 C(k,t_0)+p\gamma\pmod{p^2}.
\]
Write \(\nu^*=\nu_0+p n,\ t^*=t_0+p s\). The two Hensel equations for α,β are linear in \(n,\nu_0 s\), with matrix depending on t0 alone and invertible for t0≠±1. It follows that
\[
R_0=-\nu_0 Q(t_0)^2/4+p\,\mathcal L_{t_0}(\alpha,\beta)\pmod{p^2},
\]
where \(\mathcal L_t\) is a fixed linear form over F_p obtained by differentiating \(-\nu Q^2/4\) in the two lift directions. Consequently \(\Delta=k\gamma-\mathcal L_{t_0}(\alpha,\beta)\pmod p\), independent of ν0 for these fixed variables. The trace (3) has coefficient linear in ν0.

For fixed t,k,α,β,γ one may complete ν0 at any additive Fourier frequency m. The exact complete ν sum of (3), multiplied by \(e_p(m\nu)\), is bounded \(O(p)\): by orthogonality over ν∈F_p, the z sum is restricted by \((-16/(kQ))z^{-2}+m=0\), with at most two field solutions, and subtraction of ν=0 costs at most p. This is a complete cancellation compared to p separate square-root trace bounds.

However the actual three Fourier weights are \(\mathcal W_A(-\nu_0 x+p\alpha),\mathcal W_B(-\nu_0 y+p\beta),\mathcal W_H(\nu_0 C+p\gamma)\). Their short α,β,γ windows are translated as ν0 varies; they are not constant or independent of ν0. At the cap smooth effective high digit lengths \(p/A,p/B,p/H\) have product \(Z^{7+o(1)}<p=Z^{17}\). The complete ν estimate cannot be transferred by pretending these sparse moving windows are free. In particular no lower bound on the number of ν values for a fixed high digit triple is available. This is the exact remaining weighted correlation in this formulation. No aggregate cancellation follows from the complete ν bound alone.

Internal independent mathematical AI review passed the stated scope; no full signed transfer or external peer review is claimed.
