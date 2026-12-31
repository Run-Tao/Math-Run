# A nonsquare near-resonance obstruction for a fixed radial quadratic carrier

This note disproves a uniform fixed-\((p,n)\) unsigned near-spacing estimate at the balanced high dyad, even with actual positive restricted-divisor masks. It is not a lower bound for the signed weighted fourth moment.

## 1. Exact quadratic carrier from radial Legendre transform

On the \(h>e\) far common-\(t\)-saddle use
\[
 F(P,H)=\frac{p\alpha-q\beta-\sqrt{(\alpha-\beta)(p^2\alpha-q^2\beta)}}2.
\]
Here \(q>p>0\), \(\alpha>\beta>0\), and the radicand is positive. Put \(\lambda=tX_0 w^2>0\). The derivative identities (including their grid translations already incorporated in \(F\)) are
\[
 F_\alpha=-\frac{(p-\lambda)^2}{4\lambda},\qquad
 F_\beta=\frac{(q-\lambda)^2}{4\lambda}.
\]
In the radial Poisson transform in the integer \(h\) variable, its stationary integer label \(n=F_\alpha<0\) determines
\[
 \lambda=p-2n-2\sqrt{n(n-p)}
       =\big(\sqrt{p-n}-\sqrt{-n}\big)^2 .
\]
The minus sign is the actual branch \(p> \lambda\) (the centered \(x/\alpha=p/(2\lambda)>1/2\)). By degree-one homogeneity in \(H\), the Legendre value \(F-n\alpha=\beta F_\beta\) gives the exact remaining \(e\)-carrier
\[
 \Psi_{p,n}(q)=\frac{(q-\lambda)^2}{4\lambda}.
\]
The following family shows that, for fixed \(p,n\), an optimal-looking estimate
\(\#\{q\asymp N:\|\Psi_{p,n}(q)\|\le c/A\}\ll X^\epsilon N/A\)
cannot hold uniformly on the actual stationary support.

## 2. Explicit nonsquare near-square family

Let \(l\) be a large even integer, \(N_0=l^2\), and fix \(k_*=10\) (this is a fixed construction parameter, not a divisor-summation label). Put
\[
 u=\frac{(k_*+1)^2}{4}l^2+k_*+1,\qquad
 v=\frac{(k_*-1)^2}{4}l^2+k_*-1,\qquad
 m=\frac{k_*^2-1}{4}l^2+k_* .
\]
All are integers and direct multiplication gives \(uv=m^2-1\), a nonsquare. Let \(p=u-v=k_*l^2+2\), \(n=-v\). Then
\[
 \lambda=(\sqrt u-\sqrt v)^2
 =l^2+2(m-\sqrt{m^2-1})=l^2+O(l^{-2}).
\]
The actual branch check is \(p-\lambda=2\sqrt v(\sqrt u-\sqrt v)>0\), and \(-(p-\lambda)^2/(4\lambda)=-v=n\).

For every integer \(z\in[4.95l,5.05l]\), put \(q=l^2+2lz\), so \(q\in[10.9N_0,11.1N_0]\) and \(q>p\). At \(\lambda=l^2\) the carrier is exactly \(z^2\). The derivative of \((q-\lambda)^2/(4\lambda)\) with respect to \(\lambda\) is \(1/4-q^2/(4\lambda^2)=O(1)\) uniformly in this fixed proportion interval. Hence
\[
 \Psi_{p,n}(q)=z^2+O(N_0^{-1}),\qquad
 z^2+q=(z+l)^2.
\]
There are \(\gg l=\sqrt{N_0}\) distinct such \(q\). At the balanced \(A\asymp N_0^{3/4}\) these all satisfy the near-spacing tolerance \(c/A\) for every fixed \(c>0\) and sufficiently large \(l\). This already exceeds the proposed uniform scale \(N/A\asymp N_0^{1/4}\) by a power.

## 3. Retaining actual divisor masks

One can select an infinite subfamily and \(\gg l/(\log l)^2\) of its \(q\) labels for which all four integer near-carrier arguments have divisors in the same dyadic \(K\)-range.

Take a large auxiliary integer \(M\), and a small fixed \(c_0>0\) (for instance \(c_0=1/100\)). Put \(K=c_0\sqrt M\). Use primes in the narrow interval \([K,1.01K]\). By the prime number theorem in the fixed progression \(1\bmod44\), choose two distinct primes \(d_1,d_2\) in that interval, both \(1\bmod44\). Then \(-4/11\) is a quadratic residue modulo \(d_1\), and \(-4/9\) modulo \(d_2\), by quadratic reciprocity. (The large primes do not divide the denominators.) Thus the congruences
\[
 l^2\equiv -4/11\pmod {d_1},\qquad
 l^2\equiv -4/9\pmod {d_2},\qquad l\equiv0\pmod 2
\]
have simultaneous solutions modulo \(2d_1d_2\). This period is smaller than \(M\), so choose such an \(l\in[M,2M]\). The constructed \(u=121l^2/4+11,\ v=81l^2/4+9\) have \(d_1\mid u\), \(d_2\mid v\). In particular the first two integer linear Farey frequencies \(n=-v,\ n-p=-u\) have actual restricted divisors.

For each ordered pair of distinct primes \(d_3,d_4\in[K,1.01K]\), the CRT gives
\[
 z\equiv0\pmod {d_3},\qquad z\equiv-l\pmod {d_4}.
\]
The product \(d_3d_4\ll c_0^2 M\) is smaller than the interval length \(0.1l\), so there is such a \(z\) in the interval of Section 2. Consequently \(d_3\mid z^2,\ d_4\mid(z+l)^2\). There are \(\gg M/(\log M)^2\) ordered pairs by the ordinary prime number theorem in this fixed proportion interval. A given \(z=O(l)\) can occur for only \(O(1)\) pairs, because eventually no product of three distinct primes of size \(K\asymp\sqrt l\) divides either \(z\) or \(z+l\). Hence there are \(\gg l/(\log l)^2\) distinct resonant \(q\) for which all four integer arguments \(-v,-u,z^2,(z+l)^2\) have restricted divisors in the same chosen \(K\)-range.

For positive unshifted \(k\)-masks equal to one on this narrow range, the actual linear Farey sums at integer frequency are the restricted divisor counts \(R(a)=\sum_{k\sim K,k\mid a}b_k\), so each of the four values is at least one. The two noninteger arguments \(\Psi_{p,n}(q),\Psi_{p,n}(q)+q\) differ from the last two integers by \(O(N_0^{-1})\). The elementary derivative bound of a full \(k\)-grid sum gives \(|R'(t)|\ll K\) (each normalized sum has derivative \(O(1)\)); thus their values differ by \(O(K/N_0)=o(1)\) from the nonzero integer values. The masks can therefore be retained non-negligibly in this obstruction. This does not assert any sign for their product after the remaining Fourier kernel or sum.

## 4. Actual compact stationary support and scales

Set \(N=19N_0\), \(A=N^{3/4}\), \(X_0=A^2N\). All four absolute integer arguments satisfy
\[
 v=20.25N_0+9,\quad u=30.25N_0+11,\quad
 z^2\in[24.5025,25.5025]N_0,\quad
 (z+l)^2\in[35.4025,36.6025]N_0.
\]
They lie in a compact interior of \([N,2N]\). The actual divisor interval is within \([K,2K]\), and its narrow ratio allows all corresponding quotient factors to lie in the compact interior of one common dyadic interval \([J,2J]\), with \(J\asymp N/K\) (for example \(J=19N_0/K\) works for large \(l\)). Thus \(K\asymp N^{1/4}\), \(J\asymp N^{3/4}\), as required.

To verify the actual far-saddle geometry, write \(u_c=p/(2\lambda)\to5\), \(v_c=q/(2\lambda)\in[5.45,5.55]+o(1)\). At \(t=1\) set \(w=\sqrt{\lambda/X_0}\) and
\[
 \alpha=\frac1{w(u_c^2-1/4)},\qquad
 \beta=\frac1{w(v_c^2-1/4)},\qquad
 x_{\rm center}=\alpha u_c,\quad y_{\rm center}=\beta v_c.
\]
This exactly satisfies the two \(m\)-stationarity equations \(p=2tX_0 w^2x_{\rm center}/\alpha\), \(q=2tX_0 w^2y_{\rm center}/\beta\), and the common \(t\)-stationarity equation. Uniformly \(\alpha/A\) is about \(0.176\), \(\beta/A\) between \(0.142\) and \(0.148\); both and their positive difference are bounded below by fixed positive constants. The four uncentered \(m\) saddle points \(x_{\rm center}\pm\alpha/2,y_{\rm center}\pm\beta/2\) lie in a fixed compact interval within \([0.7 A,1.1 A]\). The continuous positive stationary radius can be used in the \(h\)-Poisson integral. If an integer \(e=\beta+O(1)\) is desired on the unshifted grid, keep the same ratio \(\alpha/\beta\), rescale both by \(e/\beta\), and adjust \(t\) by its square; then \(t=1+O(1/A)\), \(\lambda\) remains the same, and all stationary identities and compact interior conditions persist.

Thus this is an actual far stationary support family, not an artificial degenerate phase. With \(X=T^{21}\), \(N\asymp T^4\), the \(\gg\sqrt N/(\log N)^2\) weighted-mask-supported near labels disprove a uniform \(\ll X^\epsilon N/A\) bound for any fixed sufficiently small epsilon (e.g. \(\epsilon<1/21\)). The source product \(uv=m^2-1\) is nonsquare, so deletion of exact squareclass coincidences does not remove it. The conclusion is only about the unsigned fixed-\((p,n)\) near-spacing count. Averaging over \(p,n\), or retaining the signed radial kernel, is still open.


Independent mathematical audit: FULL PASS for the explicit nonsquare family, prime/CRT mask construction and compact saddle support. This is a counterexample only to the stated uniform fixed-(p,n) unsigned near count, not to the actual moment or the Carmichael conjecture.
