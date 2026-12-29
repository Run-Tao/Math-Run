# A41: Individual-conductor Gram collapse, actual rough-parity covariances, and projection scale

**Status.** This is a new arithmetic consequence of A40's all-even exact phase ensemble, combined with the actual B48 reflected rough-parity theorem and D9's true angular-energy bound. At the A40 target scale the full phase-averaged Gram matrix is independent of the inducing character, not merely its family average. Its matching geometry is explicit and uniformly nondegenerate. The actual B48 positive rough cofactor masses give two strictly positive prime/rough-composite cross-Gram entries for every individual character. Nevertheless the projection of the prime vector onto these two parity channels has squared size \(\asymp \mathfrak S(N)^2/\log z=o(1)\), not a fixed positive Goldbach-scale gap. The projection onto the entire nonprime-coordinate space admits an exact, distinct weighted target residual. No Goldbach lower bound is asserted.

## 1. Exact single-character Gram and norm equivalence

Use A40's fixed \(h,g_0,A,\rho,\phi_*,0<\alpha<1/2\), \(N\)-dependent phase ensemble \(\mu_N\), real parity factors \(F_{\gamma,e}\), and fixed averaged diagonal
\[
 D(x)=2A(x)^2(1+\phi_*(2x)).
\]
Here \(A>0\) on \([0,1]\), \(0\le\phi_*\le1\), and A40's forward target weight on \(x+y=1\) is
\[
 W(x,y)=8\alpha A(x)A(y)\phi_*(x-y).
\]
It is positive whenever \(0<x,y<1\) and \(x+y=1\). Put \(U_N=\{n:1\le n<N,\ (n,N)=1\}\), assume even \(N>2\). For any complex coefficients \(a:U_N\to\mathbb C\), inducing primitive character \(\chi\) of any conductor \(r|N\), including the principal for this purely arithmetic assertion, and parity \(e\), define a linear map into \(L^2(\mu_N)\):
\[
 V_\chi(a)(\gamma)=\frac2{\sqrt N}\sum_{n\in U_N} a(n)\chi(n)F_{\gamma,e}(n/N).
\]
The principal is allowed here as a finite arithmetic polynomial, not an inverse FE of \(\zeta\).

A40's harmonic selector has two exact moment identities on this integer lattice:
\[
 \Re\mathbb E F_\gamma(x)\overline{F_\gamma(y)}=1_{n=m}D(x),
 \qquad
 \Re\mathbb E F_\gamma(x)F_\gamma(y)=1_{n+m=N}W(x,y)/4 ,
 \quad x=n/N,\ y=m/N .
\]
Since \(F_{\gamma,0}=\Re F_\gamma,F_{\gamma,1}=-\Im F_\gamma\),
\[
 \mathbb E F_{\gamma,e}(x)F_{\gamma,e}(y)
 =\tfrac12\{1_{n=m}D(x)+(-1)^e1_{n+m=N}W(x,y)/4\}.
\]
On the target line \(m=N-n\), all indices are units and \(\chi(n)\overline{\chi(m)}=\chi(-1)=(-1)^e\). On the diagonal the character factor is one. Consequently the entire Hermitian Gram is
\[
 \boxed{\quad
 \langle V_\chi(a),V_\chi(b)\rangle
 =\sum_{n\in U_N}d_n a(n)\overline{b(n)}
    +\sum_{n\in U_N}w_n a(n)\overline{b(N-n)},\quad
 d_n=\frac{2D(n/N)}N,\quad
 w_n=\frac{W(n/N,1-n/N)}{2N}.
 \quad}\tag{41.1}
\]
It is **identical for every individual character**, regardless of conductor or parity. This is exact for arbitrary finite unit sequences, not a character-average asymptotic or a zero-correlation assumption. One may extend to absolutely summable rapidly decaying coefficients on all positive units by the same moment computation; we only need the finite interval here.

The involution \(n\mapsto n'=N-n\) has no fixed point in \(U_N\) for even \(N>2\). The Gram is therefore a direct sum of \(2\times2\) Hermitian blocks
\(\begin{pmatrix}d_n&w_n\\w_n&d_{n'}\end{pmatrix}\).
The normalized off-diagonal satisfies
\[
 \kappa_n=\frac{w_n}{\sqrt{d_nd_{n'}}}
 =\frac{\alpha\phi_*((2n-N)/N)}
 {\sqrt{(1+\phi_*(2n/N))(1+\phi_*(2n'/N))}}
 \in[0,\alpha].
\]
Both \(d\)'s are strictly positive. Block eigenvalues after diagonal normalization are \(1\pm\kappa_n\), hence
\[
 (1-\alpha)\sum d_n|a(n)|^2
 \le \|V_\chi(a)\|^2
 \le (1+\alpha)\sum d_n|a(n)|^2 .\tag{41.2}
\]
In particular the map is injective, and no conductor-specific phase covariance remaining within this exact target selector can improve these identities by averaging. This explains why restricting to low conductors or comparing high-conductor and low-conductor pieces of the *same* A40 norm cannot reveal a new signed excess. The individual norm's diagonal and target are already arithmetic matching coordinates.

For integer dilations \(s\ge2\), the same calculation gives the diagonal at \(T=N/s\) plus the line \(n+m=T\) (if \(T\) is integer), with character weight \(\chi(n)\overline{\chi(-m)}\) instead of one. If \(r|T\), this is again identically one; if not, it is the Fourier coefficient at \(\chi\) of the nonnegative weighted residue-ratio measure on \(n(-m)^{-1}\bmod N\). Thus the lower integer scale profiles do not give replicas of the target at \(N\): their off-diagonals depend on different arithmetic sum lines. Summing all characters kills those lower lines exactly. This distinction precludes inferring a strict convexity gap at scale 1 from positivity at the smaller sum targets alone. Indeed A40's complete lower-scale diagonals have affine asymptotic in \(\log T\); the PSD inequalities (41.2) allow zero target cross-mass. We do not claim an inequality about arbitrary real-scale profiles.

## 2. Two actual positive prime/composite cross entries from B48

Take \(L=\log N\), \(z=\exp(L^{s_0})\) with fixed \(0<s_0<1/2\) in the range of B48 (choose a fixed \(\epsilon>0\) so \(s_0\le1/2-\epsilon\)). Fix \(0<a<b<1/2\) and a closed interval \(J=[c,d]\subset(0,1/2)\) of positive length. Use one polynomial prime marker
\[
 M(m)=\#\{\ell\mid m:\ell\text{ prime},\ N^a\le \ell\le N^b,\ \ell\nmid N\}.
\]
It is bounded by a fixed constant \(K\le 1/a\). All markers exceed \(z\) for sufficiently large \(N\). On squarefree \(m\) with at least one marker, \(\mu(m/\ell)=-\mu(m)\) for every such \(\ell\), so the cofactor parities are disjoint sets, independent of the chosen marker.

Use true prime sequence \(P(n)=(\log n)1_{n\text{ prime}}\) on \(U_N\). Define two real nonnegative sequences
\[
 B_\pm(m)=(\log z)1_{m/N\in J}\mu^2(m)1_{m^-> z}
         M(m)1_{\mu(m)=\mp1}\quad (m\in U_N).
\]
Here \(m^->z\) means all prime divisors of \(m\) exceed \(z\); \(m^-\) is its least prime factor for \(m>1\). On the support \(m\asymp N\) and every marker \(\ell\le N^b\), \(m/\ell>1\); hence both sequences are strictly composite and have disjoint support from \(P\). Also both are supported strictly below \(N/2\).

By (41.1) there is no diagonal prime/composite cross term. For either parity,
\[
 C_\pm(N):=\langle V_\chi(P),V_\chi(B_\pm)\rangle
  =\frac{\log z}{2N}\sum_{\substack{m/N\in J,\ (m,N)=1\\
                       N-m\ \text{prime}}}
       (\log(N-m))\,\mu^2(m)1_{m^->z}M(m)1_{\mu(m)=\mp1}
                  W(1-m/N,m/N).
 \tag{41.3}
\]
Use B48 (3), with its actual uniform interval asymptotic for \(\Lambda(N-m)\) reflected rough squarefree complements with a fixed polynomial marker tuple (here length one); this is its GRH result including the B20/B23 amplified comparison, **not** only GRH AP. Its coefficient \(C_\xi(N)=\sum_{\ell\in[N^a,N^b],\ell\nmid N}(\ell-1)/(\ell^2-\ell-1)\) tends to \(\log(b/a)>0\). The uniform absolute interval error \(o(N\mathfrak S(N)/\log z)\) suffices for partial summation against the fixed \(C^1\) weight \(W(1-v,v)\) on \(J\); its total variation is bounded independently of \(N\). Replacing \(\Lambda\) by true primes costs \(O(\sqrt N L^C)\) before normalization, since there are that many proper prime powers and \(M,W\) are bounded. Restoring the displayed normalization gives
\[
 \boxed{\quad
 C_\pm(N)=\frac{e^{-\gamma_E}}4 \mathfrak S(N)\log(b/a)
              \int_J W(1-v,v)dv
               +o(\mathfrak S(N)).
 \quad}\tag{41.4}
\]
The leading coefficient is strictly positive for both parities and for **every** \(\chi\). This is a genuine true-prime/rough-composite mixed Gram estimate. It does not assert a lower bound on the prime/prime entry. The cofactor parity \(+\) and \(-\) both refer to composite \(m\), since one polynomial marker is forced and its cofactor exceeds one.

## 3. The norms of these two composite channels, with a complete arithmetic count

Both supports are below \(N/2\), so their matching term in (41.1) is zero, including within either channel. Their ordinary supports are disjoint across parity. Thus
\[
 \langle V_\chi(B_+),V_\chi(B_-)\rangle=0,\qquad
 \|V_\chi(B_\pm)\|^2=\frac{2(\log z)^2}{N}
    \sum_{\substack{m\in U_N,\ m/N\in J\\m^->z}}
       D(m/N)\mu^2(m)M(m)^2 1_{\mu(m)=\mp1}.
 \tag{41.5}
\]
We prove the required ordinary integer count, not a reflected-prime assertion:
\[
 \sum_{\substack{m\in U_N,\ m/N\in J\\m^->z}}
       \mu^2(m)M(m)1_{\mu(m)=\mp1}
 =\frac{e^{-\gamma_E}}2 |J|\log(b/a)\frac N{\log z}
      +o(N/\log z).\tag{41.6}
\]

For its unsigned count, primes dividing \(N\) and exceeding \(z\) remove at most \(K N\sum_{q|N,q>z}1/q\ll KN L/z\); roughness already removes all primes dividing \(N\) not exceeding \(z\). A rough nonsquarefree integer is divisible by \(q^2\) for some \(q>z\), which removes at most \(KN\sum_{j>z}j^{-2}\ll KN/z\). Thus the unsigned count reduces to summing over marker primes \(\ell\) the ordinary rough integers \(k=m/\ell\in NJ/\ell\); \(\ell>z\). Use even/odd Bonferroni adjacent truncations of the product avoiding primes at most \(z\), retaining at most \(M_0=\lceil C_A\log L\rceil\) distinct factors. Their reciprocal omission sums are at most
\[
  \frac{(\sum_{q\le z}1/q)^{M_0}}{M_0!}\ll_A L^{-A}
\]
by Mertens and large enough \(C_A\); the number and size of every retained divisor are \(\exp(O(M_0\log z))=N^{o(1)}\). Counting an interval progression gives length/\(v+O(1)\) for each divisor \(v\); aggregating these rounding errors over \(\ell\le N^b\) gives \(N^{b+o(1)}=o(N/\log z)\). Hence the unsigned result is
\[
 |J|N\left(\sum_{\ell\in[N^a,N^b],\ell\nmid N}\ell^{-1}\right)
 \prod_{q\le z}(1-q^{-1})+o(N/\log z)
 =e^{-\gamma_E}|J|\log(b/a)\frac N{\log z}+o(N/\log z).
\]
Here terms from excluded marker primes contribute \(O(L/N^a)\) to the reciprocal sum. No count of rough parity is assumed in this step.

For the ordinary signed count with \(\mu(m)\), use the same Bonferroni polynomial and bound its omission absolutely before summing signed terms, by \(KN\) times the reciprocal factorial tail (since actual \(M(m)\le K\), count multiples of the omitted divisors directly). Write \(m=\ell vj\) in each retained term, where \(v\) is the squarefree rough-sieve divisor. If \(v\) shares a prime with \(\ell N\), the corresponding signed unit term is either zero or excluded; otherwise \(\mu(m)=\mu(\ell v)\mu(j)\) on \((j,\ell vN)=1\), and is zero on non-squarefree overlaps. The GRH reciprocal Möbius prefix estimate used in B48 §3.2 gives
\[
  \sum_{j\le x,(j,Q)=1}\mu(j)\ll x^{3/4}N^{.01}
\]
uniformly for the required polynomial range \(Q=\ell vN\le N^{1+b+o(1)}<N^{1.51}\); the same bound for the two endpoints of each interval suffices. This is the B48 standard GRH arithmetic input, with no extra averaging over characters. Summing trivially over the \(N^{o(1)}\) retained \(v\)'s and marker integers yields
\[
 \ll N^{.01+o(1)}
        \sum_{\ell\le N^b}(N/\ell)^{3/4}
 \ll N^{.76+b/4+o(1)}=o(N/\log z).
\]
(The case \(v\) sharing a prime with \(\ell\) is also impossible since \(\ell>z\).) Thus the signed ordinary count is negligible and exact \((1\pm\mu(m))/2\) for squarefree \(m\) proves (41.6).

On fixed \(J\), \(D\) is bounded above and below by positive constants. On nonzero marker support \(M\le M^2\le K M\). By (41.5)–(41.6),
\[
   \|V_\chi(B_\pm)\|^2\asymp\log z .\tag{41.7}
\]
The constants depend on the fixed interval and marker exponents, not on \(\chi\), \(N\), or its conductor.

## 4. Quantitative actual parity-channel projection, and angular stability

Orthogonality in (41.5) and the positive cross asymptotics (41.4) give the precise scale
\[
 \boxed{\quad
 \|\Pi_{\operatorname{span}\{V_\chi(B_+),V_\chi(B_-)\}}
                       V_\chi(P)\|^2
 = \frac{|C_+|^2}{\|V_\chi(B_+)\|^2}
     +\frac{|C_-|^2}{\|V_\chi(B_-)\|^2}
 \asymp \frac{\mathfrak S(N)^2}{\log z}=o(1).
 \quad}\tag{41.8}
\]
Indeed \(\mathfrak S(N)\gg1\), and \(\mathfrak S(N)\ll\log\log N\): compare its local product with \(\prod_{p|N}(1-1/p)^{-1}\) up to an absolute convergent factor; split primes at \(\log N\), apply Mertens below, and bound \(\sum_{p|N,p>\log N}p^{-1}\ll1/\log\log N\). Since \(\log z=L^{s_0}\), the displayed ratio tends to zero.

This is a statement about **actual** B48 parity-balanced positive mass transferred into the A40 inverse phase Hilbert space. The two true positive covariance entries are of singular-series size, but their corresponding squared norm is \(\log z\); even their exact orthogonal projection therefore gives vanishing energy at additive constant precision. There is no hidden large projection gain from the two signs being equal. The conclusion is for these two specified channels (or a fixed disjoint collection of channels with analogous norm estimates), not for arbitrary \(N\)-growing marker dictionaries or all composite coordinates.

D9 also transfers to this Gram exactly. On any rough squarefree composite support below \(N/2\) as above, let \(c_H(m)\) be the actual angular ramp difference at radial thresholds \(r/2+H,r/2\) with \(r=\log m\), multiplied by any fixed-bounded cutoff, including the marker and parity restrictions. D9 §5 proves
\[
  \sum_m\Lambda(N-m)|c_H(m)|
    \ll N\mathfrak S(N)\sqrt{|H|/\log z}+O_A(NL^{-A})
\]
for \(z=\exp(L^{s_0})\), using the true all-orders energy and rough upper count. The cross Gram with \(P\) has only the target term, and \(W\) is uniformly bounded there. Consequently
\[
 |\langle V_\chi(P),V_\chi(c_H)\rangle|
 \ll \mathfrak S(N)\sqrt{|H|/\log z}+O_A(L^{-A}).\tag{41.9}
\]
In particular these actual cross measurements are stable to angular shifts \(H=o(\log z)\), with change \(o(\mathfrak S(N))\), even when parity and markers are included. This is only a cross-Gram estimate, not an unweighted norm of \(c_H\), and does not turn the D9 upper bound into a signed lower bound. The B47 short-ramp precision cannot resolve a constant Goldbach mass either: if \(t\le L^{1/2-\epsilon}\), the prime stratum's ramp is \(t\) (central primes exceed \(e^t\)); weighted by the reflected prime it has magnitude at most \(O(N\mathfrak S(N)t/L)\) by the standard two-prime upper sieve. This is \(O(N\mathfrak S(N)L^{-1/2-\epsilon})\), smaller than B47's signed error \(O(N\mathfrak S(N)L^{-\epsilon/2})\). Likewise B48's rough prime stratum has relative scale at most \(\log z/L\), below its signed relative precision. These comparisons do not contradict either theorem.

## 5. Entire nonprime-coordinate projection: exact weighted residual, and the actual missing scale

Let \(C=U_N\setminus\{p:p\text{ prime}\}\), including \(1\) when applicable (the name is *nonprime*, not composite). The coordinate vectors \(\{e_m:m\in C\}\) span the nonprime-coordinate space. Since \(N-n\) is a matching involution, each prime \(p\) can have only one nonprime-coordinate cross partner, \(m=N-p\); such partners are mutually distinct and mutually orthogonal by (41.1), and orthogonal to all other nonprime coordinates. Thus the projection of \(V_\chi(P)\) onto this **full** subspace is explicit:
\[
 \|\Pi_{V_\chi(\mathbb C^C)}V_\chi(P)\|^2
 =\sum_{\substack{p\in U_N\ {\rm prime}\\N-p\in C}}
      \frac{w_p^2}{d_{N-p}}(\log p)^2 . \tag{41.10}
\]
Put
\[
 \mathcal T_N=\sum_{p\in U_N\ {\rm prime}}
       \frac{w_p^2}{d_{N-p}}(\log p)^2
   =\frac1N\sum_{p\in U_N\ {\rm prime}}(\log p)^2
             \frac{W(p/N,1-p/N)^2}{8D(1-p/N)}.
\]
This is a known one-prime weighted diagonal mass: its smooth weight on \([0,1]\) is bounded, nonnegative, and strictly positive in the interior. Because \(D>0\) on the entire interval, the weight is smooth there; A40's weighted prime-square theorem gives \(\mathcal T_N=c_1\log N+c_2+o(1)\), \(c_1>0\), with \(c_1,c_2\) the fixed weight's integral and logarithmic moment. Unit omissions cost \(O(L^2/N)\) by \(\sum_{p|N}\log p\le L\). Subtracting (41.10),
\[
 \boxed{\quad
 \mathcal T_N-\|\Pi_{V_\chi(\mathbb C^C)}V_\chi(P)\|^2
 =\sum_{\substack{p+p'=N\\p,p'\in U_N\ {\rm prime}}}
         \frac{w_p^2}{d_{p'}}(\log p)^2 .
 \quad}\tag{41.11}
\]
Every summand is strictly positive. Thus a strict residual would prove the true external prime target (the exceptional \(N=2p\) is already trivially represented). This is an exact *different weighted* target residual, not an estimate of its sign. In particular requiring only PSD/injectivity of the phase Hilbert space does not force a strict difference: a hypothetical prime support with at most one prime coordinate per matching block saturates this identity with residual zero while satisfying (41.2). Unlike arbitrary analytic-function models, the block formula is the actual finite arithmetic Gram. It does not prove such a hypothetical support is compatible with primality; it proves that Gram positivity alone cannot exclude that support.

The contrast between (41.8) and (41.10) identifies a quantitative gap: the actual B48 positive rough-parity channels capture \(o(1)\) squared energy, whereas the full nonprime projection may have order \(\log N\). No trace-free positive-kernel argument or naive few-channel projection transfers B48 into an additive constant strict gap for (41.11). To exploit these channels one would need a much larger genuinely controlled composite subspace, with an upper estimate on its remaining projection at constant-order precision, or a stronger parity result at polynomial roughness. A sufficient latter input is parity equidistribution of squarefree reflected rough complements with \(z>N^{1/3}\) on a central interval: the odd parity then forces one prime factor and yields a true Goldbach pair. B48 explicitly stops at subpower \(z\); neither (41.8) nor D9 strengthens that to polynomial roughness. No conjectural zero correlations or assumed prime-pair independence are invoked.

## Verification and provenance

- A40: direct primitive FE and exact integer-lattice phase selector.
- B48: actual rough/conditioned cofactor parity half-main under GRH and amplified B20/B23 comparison, commit `e4e1d28af3390e37ee7e367ae58f224e3c2c7e2f`.
- B47: actual signed short-ramp bound, commit `bdfc2729df6fbd3bf8dae07686b2c4b4c2735b11`.
- D9: pointwise true all-orders angular energy, commit `6453d97be48cd9a1f569217a776fd17971a11070`.
- The companion finite arithmetic verifier checks the normalized matching Gram and coordinate projection at exact rational block entries. It does not prove any asymptotic estimate or Goldbach.

Actual V8 execution: `PASS exact A41 checks: 71589`.
