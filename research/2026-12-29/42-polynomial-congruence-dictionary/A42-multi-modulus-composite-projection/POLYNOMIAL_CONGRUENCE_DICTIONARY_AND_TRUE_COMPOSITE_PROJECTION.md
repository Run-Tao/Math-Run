# A42: A whole polynomial-dimensional congruence dictionary of true rough-composite channels

**Status.** We strengthen A41's two-channel arithmetic projection theorem to a single growing space containing **all** additive harmonics of many prime moduli simultaneously, not merely separate modulus-by-modulus bounds. In the A40 individual-character phase Hilbert space, the full true rough-composite dictionary has Gram eigenvalues uniformly comparable to \(\log z\), while its entire prime covariance vector has squared size comparable to \(\mathfrak S(N)^2\). Thus its total projection energy is \(\asymp \mathfrak S(N)^2/\log z=o(1)\), even with dimension of order \(N^{2\theta}/\log N\), where \(\theta\) can approach \(1/3\). The proof uses absolute Bonferroni square-tail control, elementary large-sieve bounds, and actual GRH twisted PNT. It does not assume independent residue channels. It is a genuine quantitative uniform arithmetic statement and identifies a scale limitation of this large dictionary, not a strict Goldbach sign.

## 1. Dictionary and statement

Use A41's target phase map \(V_\chi\) and matching Gram (41.1) on the unit interval lattice \(U_N=\{1\le n<N:(n,N)=1\}\). Fix a nonempty interval \(J=[c,d]\subset(0,1/2)\), rough cutoff \(z=\exp(L^\sigma)\), \(L=\log N\), fixed \(0<\sigma<1\), and exponents
\[
 0<a<b<\delta<\theta,\qquad 2b+3\theta<1 .
 \tag{42.1}
\]
The exponent range for this unsigned argument is not the B48 signed parity range: any fixed \(\sigma<1\) works. Let \(M(m)=\#\{\ell\mid m:\ell\ {\rm prime},N^a\le\ell\le N^b,\ell\nmid N\}\), so \(M(m)\le K=\lfloor1/a\rfloor\). Let \(R_z(m)=1\) if all prime divisors of \(m\) exceed \(z\), otherwise 0. Every nonzero supported \(m/N\in J\) with a marker is composite for sufficiently large \(N\) (each marker is at most \(N^b=o(N)\)). There is **no squarefree mask** here; it is not needed to guarantee composite support, and we do not use B48 signed parity.

Put \(Q=N^\theta\). Define the set of distinct rational frequencies
\[
 \Omega_N=\{0\}\ \cup\
   \{k/q: q\text{ prime},\ N^\delta\le q\le Q,\ q\nmid N,\quad1\le k<q\}.
\]
Every nonzero \(k/q\) is in lowest terms. For coefficients \(c_\omega\in\mathbb C\), define
\[
 F(m)=\sum_{\omega\in\Omega_N} c_\omega e(\omega m),
 \qquad B_F(m)=(\log z)1_{m/N\in J} R_z(m)M(m)F(m)\quad(m\in U_N),
 \quad e(x)=e^{2\pi ix}.
\]
Let \(\mathcal H_N= \{ V_\chi(B_F):F\text{ as above}\}\).
Write \(P(n)=(\log n)1_{n\ {\rm prime}}\) on \(U_N\). We prove
\[
 \boxed{\begin{aligned}
  \|V_\chi(B_F)\|^2&\asymp \log z\sum_{\omega\in\Omega_N}|c_\omega|^2
                  &&\text{uniformly in }F,\\
 \left\|\Pi_{\mathcal H_N} V_\chi(P)\right\|^2
      &\asymp\frac{\mathfrak S(N)^2}{\log z}=o(1)
                  &&\text{under GRH}.
 \end{aligned}}\tag{42.2}
\]
Constants may depend on the fixed exponents, interval and A40 profile but not \(N\), \(\chi\), or the number of frequencies. This includes all arithmetic inducing characters, by A41's exact identity (41.1), with no FE assertion for the arbitrary \(B_F\) coefficients. The dimension equals \(|\Omega_N|\) by the first inequality, and PNT gives \(|\Omega_N|\asymp Q^2/\log Q\); the removal of the \(O(L)\) prime divisors of \(N\) costs at most \(O(QL)\) frequencies. In particular \(\theta\) can be arbitrarily close to \(1/3\) by choosing sufficiently small fixed \(b,\delta\).

## 2. Elementary full-dictionary frame estimate

We record a self-contained form of the large sieve sufficient here. Frequencies in \(\Omega_N\) are circularly separated by at least \(Q^{-2}\). For any integer \(u\) coprime to every prime denominator \(q\) in the dictionary, multiplication by \(u\bmod1\) preserves distinctness and the same separation. For an arbitrary consecutive integer interval of length \(H\), expanding the square gives
\[
 \sum_{m\in I}|F(um)|^2
 =H\sum|c_\omega|^2+
 O\!\left(Q^2(1+\log Q)\sum|c_\omega|^2\right).\tag{42.3}
\]
Indeed each nonzero geometric-sum entry has absolute value \(\ll\|\omega u-\omega'u\|^{-1}\). Circular separation gives row sums \(O(Q^2(1+\log Q))\) by counting the successive nearest separated frequencies to either side of a point. The cross-quadratic form is bounded by the maximal row sum using \(2|c_ic_j|\le|c_i|^2+|c_j|^2\). This proves both signs of (42.3), also for intervals shorter than the error (where the lower bound may be vacuous). Allowing an interval in physical coordinates of nonintegral length changes \(H\) by at most 2 and does not change the bound. Duality of the finite complex matrix \(e(\omega m)\) gives, for any \(u_m\) supported in \([1,N]\),
\[
 \sum_{\omega\in\Omega_N}\left|\sum_m u_m e(-\omega m)\right|^2
 \ll (N+Q^2(1+\log Q))\sum_m|u_m|^2 .\tag{42.4}
\]
We will use (42.4) for a **single common** arithmetic remainder sequence, never multiply a per-frequency logarithmic error by the polynomial number of frequencies.

## 3. Uniform weighted norm on the entire rough-composite space

Because every \(B_F\) is supported below \(N/2\), its matching part in (41.1) is exactly zero. Thus, with \(D\) fixed positive on \(J\),
\[
  \|V_\chi(B_F)\|^2=
         \frac{2(\log z)^2}{N}
        \sum_{\substack{m/N\in J\\(m,N)=1}}
            D(m/N)R_z(m)M(m)^2|F(m)|^2 .\tag{42.5}
\]
Here \(M\le M^2\le K M\) (including at \(M=0\)), so it suffices to estimate the analogous sum with \(M\) and without \(D\), using the fixed positive minimum and maximum of \(D\) on \(J\).

First omit the unit restriction, and use adjacent even and odd Bonferroni truncations of the exact rough product (all primes at most \(z\)); degree \(k=\lceil C_A\log L\rceil\), adjusted by one for the required sign. Uniformly,
\[
 \sum_{\substack{v|\Pi_z\\\omega(v)>k}}\frac{1}{v}
 \le \sum_{j>k}\frac{H_z^j}{j!}\ll_A L^{-A},\qquad
 H_z=\sum_{p\le z}1/p=O(\log L).
\]
Every retained divisor and the number of retained divisors are \(\exp(O(k\log z))=N^{o(1)}\), since \(\sigma<1\) is fixed. These upper/lower truncations can be multiplied by the genuinely nonnegative \(M(m)|F(m)|^2\) and summed. Expanding the marker and retained-divisor factors, \(\ell>z\) gives \((\ell,v)=1\). Furthermore \(\ell,v\) are coprime to every dictionary denominator: \(\ell\le N^b<N^\delta\), and primes of \(v\) are at most \(z<N^\delta\). Apply (42.3) on each progression \(\ell v\mid m\), \(m/N\in J\). Each gives
\[
 \left(|J|N/(\ell v)+O(Q^2(1+\log Q))\right)\sum|c_\omega|^2 .
\]
Summing over all marker primes and the retained divisor lists, the error is \(O(Q^2 N^{b+o(1)})\sum|c|^2=o(N/\log z)\sum|c|^2\), by (42.1). Both main terms equal
\[
 |J|N\left(\sum_{\ell}\ell^{-1}\right)
          \left(\prod_{p\le z}(1-p^{-1})+O_A(L^{-A})\right)\sum|c|^2.
\]
The first parenthesis tends to \(\log(b/a)>0\), since excluded \(\ell|N\) contribute \(O(L/N^a)\). Mertens gives the second \((e^{-\gamma_E}+o(1))/\log z\) for large \(A\). This evaluates the entire rough \(M|F|^2\) norm uniformly, not just its individual entries.

To restore the unit condition, roughness has already excluded every prime \(p|N\) not exceeding \(z\). For remaining \(r|N\), \(r>z\) prime, dominate the removed nonnegative mass by the sum over progressions \(\ell r\mid m\), expanding \(M\) and dropping roughness. The primes \(\ell,r\) differ because \(\ell\nmid N\); also \(r\) is coprime to every dictionary denominator since those denominators do not divide \(N\). Formula (42.3) therefore applies again. The omitted mass is at most
\[
 \left(
 O\!\left(N\sum_\ell\ell^{-1}\sum_{r|N,r>z}r^{-1}\right)
      +O(Q^2 N^bL^2)
 \right)\sum|c|^2
 =o(N/\log z)\sum|c|^2,
\]
since \(\sum_{r|N,r>z}r^{-1}\le L/z\) and \(2\theta+b<1\). We do not remove nonsquarefree \(m\) (which could require a different norm argument); every marker-supported \(m\) is already composite.

Thus the actual unit \(M|F|^2\) quadratic form equals
\[
 (e^{-\gamma_E}|J|\log(b/a)+o(1))\,\frac{N}{\log z}\sum|c|^2 ,
\]
uniformly in the whole polynomial-dimensional space. Sandwiching (42.5) by \(M,M^2\) and the bounds for \(D\) gives the first part of (42.2). In particular the dictionary is well-conditioned even across *different* moduli, rather than assuming independent residue channels.

## 4. Actual prime cross vector: a global square remainder reduction

Let \(w(v)=W(1-v,v)\), fixed smooth positive on \(J\). Since the marker sequence is composite, there is no ordinary prime/composite diagonal. From (41.1), for \(F(m)=e(\omega m)\) the prime cross coefficient is exactly
\[
 C_\omega=\langle V_\chi(P),V_\chi(B_{e(\omega\cdot)})\rangle
 =\frac{\log z}{2N}\!\!
    \sum_{\substack{m/N\in J,(m,N)=1\\N-m\ {\rm prime}}}
        \log(N-m) R_z(m)M(m)w(m/N)e(-\omega m). \tag{42.6}
\]
The result is independent of \(\chi\). We may replace true primes by \(\Lambda(n)\), \(n=N-m\), and omit unit restriction while replacing \(R_z\) by \(R'_z=1_{(m,\Pi'_z)=1}\) with \(\Pi'_z\) the product of primes \(p\le z,p\nmid N\). On unit indices \(m\), the two rough indicators coincide. The additional nonunit \(n\) with \(\Lambda(n)\ne0\) are powers of primes dividing \(N\), \(O(L^2)\) possibilities. Proper prime powers cost \(O(\sqrt N L)\) possibilities. We make this replacement **before** expanding any rough truncation so the indicators are bounded by 1. The resulting common sequence error has squared \(\ell^2\) mass \(O(\sqrt N L^C)\) before normalization, since \(M,w\) are bounded. By (42.4) and the factor \((\log z)/(2N)\), its total squared error on all frequencies is \(O(N^{-1/2}L^C)=o(1)\).

Approximate \(R'_z(m)\) by its even Bonferroni polynomial \(A_k(m)=\sum_{v|m,v|\Pi'_z,\omega(v)\le k}\mu(v)\) with \(k=O_A(\log L)\) sufficiently large. The pointwise error is bounded by
\[
 E_{k+1}(m)=\sum_{\substack{v|m,v|\Pi'_z\\\omega(v)=k+1}}1 .
\]
A global square bound (stronger than only the first-moment omission estimate) is
\[
 \sum_{m\le N} E_j(m)^2\ll_A N L^{-A}\quad
       (j=k+1).
 \tag{42.7}
\]
To verify it, expand pairs \(v_1,v_2\), each with exactly \(j\) distinct primes. The number of multiples of \([v_1,v_2]\) is at most \(N/[v_1,v_2]\), with no rounding loss; this holds even when the lcm exceeds \(N\). Their union has \(h\in[j,2j]\) distinct primes, and each union admits at most \(3^h\) assignments (first only, second only, both). Hence
\[
 \sum_{m\le N} E_j(m)^2
 \le N\sum_{h=j}^{2j}\frac{(3H_z)^h}{h!}\ll_A N L^{-A}
\]
by choosing a sufficiently large constant in \(j\) relative to \(H_z=O(\log L)\). Multiplying by the bounded marker/weight and by \(\Lambda^2\le L^2\), and applying (42.4), the total squared Fourier error after the actual normalization in (42.6) is \(O_A(L^{-A'})\) for arbitrary fixed \(A'\). This handles the polynomially many harmonics **jointly**; a per-frequency logarithmic omission error summed over the dictionary would be invalid.

The remaining finite expansion in (42.6) uses \(\Lambda(n)\), unrestricted \(n>0\) in the reflected interval, marker \(\ell\), and rough divisor \(v\), with \(d_0=\ell v\), \(d_0\perp N\), \(d_0\le N^{b+o(1)}\). There are \(N^{b+o(1)}\) such pairs; \((\ell,v)=1\). For every nonzero frequency \(k_0/q\in\Omega_N\) one also has \(q\perp d_0\); all moduli \(qd_0\le N^{\theta+b+o(1)}\) are polynomially bounded. The remaining prime constraints are \(n\equiv N\bmod d_0\) and the ordinary interval/reflected smooth weight, with the additive phase \(e(-k_0N/q)e(k_0 n/q)\).

## 5. Main and total GRH error of the full cross vector

The standard GRH twisted prime number theorem uniformly for primitive and inducing imprimitive Dirichlet characters of polynomial moduli gives
\[
 \sum_{n\le x}\Lambda(n)\chi(n)
       =1_{\chi=\chi_0}x + O(\sqrt x\,\log^2(2xq d_0)).
\]
It applies also to differences of two prefixes and our fixed bounded-variation interval weight \(w((N-n)/N)\), giving error \(O(\sqrt N L^C)\). The finite Euler omissions in imprimitive characters are \(O(L^C)\) here. This is a one-prime theorem under GRH, not a prime-pair hypothesis.

For frequency zero use the unit progression \(n\equiv N\bmod d_0\), with reduced class \(N\), and get principal main \(N I_w/\phi(d_0)\), where \(I_w=\int_J w(v)dv>0\), and uniform error \(O(\sqrt N L^C)\). For \(\omega=k_0/q\ne0\), on \(q\)-units expand \(e(k_0 n/q)\) in the characters modulo \(q\). Its principal Fourier coefficient is \(-1/(q-1)\) (because \(q\) is prime, \(1\le k_0<q\)); the sum of absolute Fourier coefficients is at most \(\sqrt{q-1}\), by Parseval followed by Cauchy. Orthogonality for the reduced progression modulo \(d_0\) has coefficient absolute sum one. Since \((q,d_0)=1\), only the product of the two principal characters has a principal PNT contribution. Thus the main for this term, including its exterior phase, is
\[
 -\frac{e(-k_0N/q)}{q-1}\,\frac{N I_w}{\phi(d_0)} .
\]
All other terms give \(O(\sqrt{q N}L^C)\). The case \(q|n,\Lambda(n)\ne0\) consists only of powers of \(q\), which contribute \(O(L^2)\) per \(d_0\) term, safely paid by this bound; no additive character expansion on nonunits is used.

Define the actual common principal coefficient of the finite expansion by
\[
 M_N=\frac{\log z}{2} I_w
       \left(\sum_{\ell\in[N^a,N^b],\ell\nmid N}\frac1{\ell-1}\right)
       \left(\sum_{\substack{v|\Pi'_z\\\omega(v)\le k}}
                            \frac{\mu(v)}{\phi(v)}\right).
\]
The second parenthesis equals
\(\prod_{p\le z,p\nmid N}(1-(p-1)^{-1})+O_A(L^{-A})\):
since \(2|N\), its factors are positive, and the tail is controlled by the same reciprocal factorial argument using \(\sum_{p\le z,p>2}1/(p-1)=O(\log L)\). The product satisfies
\[
 \prod_{p\le z,p\nmid N}\left(1-\frac1{p-1}\right)
       =(e^{-\gamma_E}+o(1))\frac{\mathfrak S(N)}{\log z}.
\]
To check this uniform local constant, for \(p>2\),
\((1-1/(p-1))=(1-1/p)(1-1/(p-1)^2)\). The ratio after restoring all primes in the Mertens product therefore tends uniformly to
\(2\prod_{p>2}(1-(p-1)^{-2})\prod_{p|N,p>2}(p-1)/(p-2)=\mathfrak S(N)\): the omitted tail \(p>z,p|N\) is controlled by \(O(L/z)\), the convergent \(p^{-2}\) tail by \(O(1/z)\). Consequently
\[
 M_N=\left(\frac{e^{-\gamma_E}}2 I_w\log(b/a)+o(1)\right)\mathfrak S(N)
             \asymp\mathfrak S(N). \tag{42.8}
\]
This is the unsigned rough marker main; there is no parity half-factor of A41/B48.

Summing the uniform GRH errors over the \(N^{b+o(1)}\) finite marker-divisor terms and applying the normalization \((\log z)/(2N)\) gives \(O(N^{-1/2+b+o(1)})\) at the zero frequency, and \(O(N^{-1/2+b+o(1)}\sqrt q)\) at \(k_0/q\). The squared sum of the latter across the entire dictionary is
\[
 \ll N^{-1+2b+o(1)}\sum_{\substack{q\le Q\\q\ {\rm prime}}}(q-1)q
 \ll N^{-1+2b+3\theta+o(1)}=o(1)
\]
by (42.1). Combine this with the global common square remainder of §4. We have obtained the **entire cross vector in \(\ell^2\) at additive precision**, not individual estimates with a hidden accumulated error:
\[
 \boxed{\begin{aligned}
 C_0&=M_N+\mathcal E_0,\\
 C_{k_0/q}&=-M_N\frac{e(-k_0N/q)}{q-1}+\mathcal E_{k_0/q},\\
 \sum_{\omega\in\Omega_N}|\mathcal E_\omega|^2&=o(1).
 \end{aligned}}\tag{42.9}
\]
The small deterministic nonzero-frequency main is the exact prime congruence defect: the reflected prime \(n=N-m\) cannot be divisible by \(q\) except negligible prime powers.

Its total squared size is controlled since
\[
  |M_N|^2\left(1+\sum_{\substack{q\in[N^\delta,Q]\\q\,\mathrm{prime},\,q\nmid N}}\frac1{q-1}\right)
      \asymp\mathfrak S(N)^2 .
\]
Indeed the number of nonzero harmonics for \(q\) is \(q-1\), and the reciprocal prime harmonic sum on a fixed polynomial slice is bounded (Mertens). In particular the large number of residue channels does not cause independent copies of the constant main to add up; the constant zero-frequency mode is counted only once. Since \(\mathfrak S(N)\gg1\), the error norm \(o(1)\) in (42.9) yields \(\sum_\omega |C_\omega|^2\asymp\mathfrak S(N)^2\).

## 6. Projection on the entire joint dictionary and the remaining obstacle

Let \(G_N\) denote the finite Hermitian Gram matrix of the vectors \(V_\chi(B_{e(\omega\cdot)})\) (not the Goldbach representation count). Equation (42.5) and §3 prove \(c_*\log z\,I\le G_N\le C_*\log z\,I\) as quadratic forms with fixed positive constants. The orthogonal projection energy of the prime vector on their span is the corresponding positive quadratic form of \(G_N^{-1}\) on the cross vector (41.1; conjugate orientation is immaterial for its norm bounds). Therefore (42.9) and the inverse eigenvalue bounds give exactly the second assertion of (42.2):
\[
 \left\|\Pi_{\mathcal H_N}V_\chi(P)\right\|^2
 \asymp \frac{\mathfrak S(N)^2}{\log z}
 \ll \frac{(\log\log N)^2}{L^\sigma}\to0 .
\]
This is one polynomial-dimensional projection estimate for actual primes, simultaneous across all the moduli, and follows without unproved multicorrelation or independence. The fixed-marker composite space, even spectrally resolving these many modular channels, does not by itself give an additive constant-order prime-target energy. In A41's exact weighted residual (41.11), a strict lower requires a real upper control of the entire nonprime-coordinate projection, not just those Fourier-resolved marker channels. Our statement does **not** bound a dictionary with arbitrary large denominators (near \(N\)), marker count growing freely with \(N\), signed parity at polynomial roughness, or arbitrary test functions designed by using the reflected actual prime indicator itself. The threshold \(2b+3\theta<1\) is a rigorous sufficient range of this proof, not an optimality claim.

The arithmetic positive component in (42.8) is real rough-composite mixed covariance. It cannot be confused with prime/prime covariance, even though the whole dictionary is rich. No proof of Goldbach is asserted.

## Finite verification

The companion exact script verifies the overlap-combinatorics bound indexed by union size, the distinct reduced-frequency and multiplier properties, the additive principal coefficient in cyclotomic symbolic form, and the finite Gram inverse/projection scaling inequalities. This is a finite algebra check, not a verification of the analytic GRH prime number theorem or a Goldbach lower bound.

Actual V8 execution: `PASS exact A42 checks: 990450`.
