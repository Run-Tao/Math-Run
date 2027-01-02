# C3-326: Small reduced slope denominators in the radial carrier

January 1, 2027. A restricted absolute estimate, uniform over a genuinely growing rational denominator range in the smooth C3-311 chart. No bound for generic reduced slope is claimed.

Use the adjacent scales and notation of C3-311:
\(D=1+a^2k\), \(s=b+c\asymp B\), \(E=bc+as\asymp B^2\), \(t=hE-Ds\), \(h\asymp H\), \(w=(E,s)\), \(s=wS,E=wQ,t=wT\), \((Q,S)=1\). The smooth radial weight on a mode is bounded by \(O_J((R/L)(1+|t|/U)^{-J})\), with \(U\asymp B^2/R\) and \(L=B\rho^{-1/3}\).

Consider the rational slope \(-t/s=p/e\) in lowest terms:
\[
 e=s/(s,t)>0,\qquad p=-t/(s,t),\qquad (e,p)=1 .
\]
The case \(t=0\) is the known exact zero-carrier estimate with numerator D; hence assume \(p\ne0\). In a window \(|t|\le U_0\), \(U_0\ge U\), this gives
\[
 0<|p|\ll e U_0/B.                                  \tag{1}
\]

**Theorem.** For fixed \(a,k\), the modes with \(e\le E_0\) in this window number
\[
 \ll_\epsilon X^\epsilon U_0 E_0^{3/2}/\sqrt B       \tag{2}
\]
(excluding the separately handled zero carrier). In particular all \(e\lesssim B^{1/3}\), or equivalently all \((s,t)\gtrsim B^{2/3}\) up to dyadic constants, constitute an endpoint-compatible sector. The result does not require primality or pairwise coprimality of the labels b,c.

Proof. For a fixed reduced slope p/e write
\[
 S=e n,\qquad T=-p n,\qquad n=(S,T)>0 .
\]
The exact equation \(hQ=DS+T=n(eD-p)\) and the coprimality \((Q,S)=1\) together give \(n\mid h\). Thus put \(h=n h_0\) and obtain
\[
 h_0 Q=eD-p .
\]
For any occupied fixed slope the right side is a positive nonzero integer of polynomial height. Its divisor factorization supplies \(O_\epsilon(X^\epsilon)\) possibilities for \(h_0,Q\). Reject nonpositive or unoccupied cases.

Fix such a Q. There are two exact reconstructions:

* Enumerate \(w\asymp B^2/Q\), then \(E=wQ\). The factorization \((a+b)(a+c)=E+a^2\) determines divisor-many possible b,c. Their sum s determines S=s/w, n=S/e, and hence h=n h_0 and t=-wpn. Check integrality and all original relations. This costs \(O_\epsilon(X^\epsilon B^2/Q)\).
* Alternatively \(S\asymp B/w\asymp Q/B\), so enumerate \(n\asymp Q/(Be)\). Now S=e n is fixed. In the exact C3-311 reconstruction, write \(b=d b_0,c=d c_0\), \((b_0,c_0)=1\), \(g=(d,b_0+c_0)\), \(d_1=d/g\). Then \(Q-aS=d_1 b_0c_0>0\), whose divisor factorizations determine b0,c0,d1, followed by \(g=(b_0+c_0)/S\), \(d=g d_1\), b,c,w. This costs \(O_\epsilon(X^\epsilon Q/(Be))\).

On occupied ranges both interval sizes absorb the usual additive 1: a positive integer w or n is within fixed comparable multiples of the indicated scale. The minimum of the two costs is bounded by their geometric mean \(O_\epsilon(X^\epsilon\sqrt{B/e})\). Summing the initial divisor choices gives this bound for each fixed p/e.

By (1), for fixed e there are \(O(e U_0/B)\) possible **nonzero** integer numerators, without an additive 1 even when the range is small. Summing the bound for each reduced slope and relaxing to all numerators gives
\[
 \ll_\epsilon X^\epsilon \sum_{e\le E_0}
      \frac{eU_0}{B}\sqrt{\frac B e}
 \ll_\epsilon X^\epsilon \frac{U_0 E_0^{3/2}}{\sqrt B},
\]
as claimed. All enumerations have polynomial heights when E0 is polynomial (indeed actual e≤s), so divisor bounds remain uniform despite the growing denominator range.

### Sharper adaptive dyadic criterion

For a dyad \(w\asymp W\), the two reconstructions give per reduced slope \(O_\epsilon(X^\epsilon\min(W,B/(We)))\). Consequently for \(e\le E_0\) in this dyad the count is
\[
 \ll_\epsilon X^\epsilon U_0
      \min(WE_0^2/B,E_0/W).                         \tag{3}
\]
Thus either \(W E_0^2\lesssim B\) or \(E_0\lesssim W\) suffices for an endpoint-compatible dyadic sector. The first can be much stronger than the uniform \(B^{1/3}\) cutoff for small w; in particular at \(w=1\) it permits all \(e\lesssim\sqrt B\). The second is also explained by the C3-311 combined gcd criterion because \((T,DS)\ge n\asymp B/(we)\). The minimum of the larger of these two denominator thresholds over w occurs at w of scale \(B^{1/3}\), agreeing with (2). These dyadic conditions are naturally imposed on e,w in the new radial index sample, not on the earlier radical Fourier indices.

### Transfer

Apply (2) or (3) with \(U_0=2^j U\), multiply by the radial decay, and sum. The zero carrier costs \(O_\epsilon(X^\epsilon\sqrt B)\) modes from C3-311, which is smaller than U in the adjacent boxes. All central remote modes can be bounded trivially against sufficiently high fixed-order decay. Thus the stated restricted sectors contribute \(O_\epsilon(X^\epsilon(R/L)U)=O_\epsilon(X^\epsilon B\rho^{1/3})\) per a,k, or \(O_\epsilon(X^\epsilon MB\rho^{1/3})\) in aggregate. Transform errors are already controlled in C3-311 and are not counted a second time. This estimate is absolute only in the new smooth radial representation.

The generic prime h case illustrates the remaining gap: if h is prime and larger than S∼B/w, then n|h forces n=1, so the slope denominator e=S is typically large. No generic signed discrepancy or global exponent change is inferred.

Independent mathematical cross-check: independent arithmetic and coordinating review verified both exact reconstructions, growing reduced slope denominators, adaptive dyadic count and endpoint normalization. No generic or global estimate is claimed.
