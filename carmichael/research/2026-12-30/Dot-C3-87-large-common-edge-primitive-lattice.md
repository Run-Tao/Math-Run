# C3-87 — The large common-edge divisor sector: direct primitive lattice saving

**Status.** Unconditional restricted-sector estimate, independently reconstructed and cross-audited by AI mathematical reviewers. It handles the previously outstanding top common-edge divisor sector for all moduli, not just prime divisors. It does not establish a global exponent below \(12/35\).

## 1. Exact divisibility

Use the normalized actual Korselt equation
\[
m(ab+bc+ca)+a+b+c=abck,\qquad
h=ak-m,\quad t=1+a^2k,\quad s=b+c,\quad Q=bc+as.
\]
Then \(hQ=ts+a\). The positive integers \(a<b<c\) are pairwise coprime: if a prime divides two of them, reduction of the original equation shows that it divides the third, contradicting \(\gcd(a,b,c)=1\).
Put
\[
p_0=t-ah=(hbc-a)/s,\quad U_b=hb-p_0,\quad U_c=hc-p_0,\quad g=\gcd(U_b,U_c)>0.
\]
The exact equalities
\[
sU_b=hb^2+a,\qquad sU_c=hc^2+a
\]
show in particular that \(g s\mid hb^2+a\). Moreover \(\gcd(h,p_0)=1\): a common divisor divides \(hbc-p_0s=a\), and also divides \(t=p_0+ah=1+a^2k\). Therefore \(\gcd(g,h)=1\), and \(g\mid h(c-b)\) implies \(g\mid c-b\). Write \(c=b+g\ell\) with positive integer \(\ell\).

A further useful exact identity follows by reducing \(hQ=ts+a\) modulo \(a\): \(hbc\equiv s\pmod a\); hence
\[
d=\gcd(a,h)=\gcd(a,s),\qquad d\mid s,
\]
because \((a,bc)=1\).

## 2. Primitive lattice count, no truncation of the gcd required

Take dyadic scales \(a\asymp A,b\asymp B,c\asymp C,h\asymp H,g\asymp G\), with \(B\ll C\) and all parameters of polynomial size in \(X\).
Fix \(g,b,\ell\), and therefore \(c,s\) as well. For each possible divisor \(d\mid s\), write \(a=da',h=dh'\), where \((a',h')=1\). From \(gs\mid hb^2+a\) we get
\[
a'+b^2h'\equiv0\pmod {gs/d}.
\]
This is an index-\(gs/d\) lattice in \(\mathbf Z^2\), since the coefficient of \(a'\) is one. The scaled rectangular box has sides \(O(A/d)\) and \(O(H/d)\), and the lattice determinant in scaled coordinates is of order \(dgs/(AH)\).

The number of *ambient primitive integer vectors* in this centered box is
\[
\ll 1+\frac{AH}{dgs}.
\]
Indeed, if the vectors in a fixed dilation of the centered box span at most one dimension, only the two signs of a primitive vector can lie on the line through the origin. If they span two dimensions, the second successive minimum for that box is \(O(1)\); the ordinary two-dimensional successive-minima lattice count is \(O(1/(\lambda_1\lambda_2))\), with the harmless constant absorbed, and Minkowski's second theorem gives \(O(AH/(dgs))\). The primitive requirement is needed for the rank-one case; an unrestricted lattice count there would not be valid.

Sum over \(d\mid s\), using the elementary divisor bound. For each fixed \(g,b,\ell\), the total number of actual \((a,h)\) is at most
\[
O_\varepsilon\!\left(X^\varepsilon\left(1+\frac{AH}{gs}\right)\right).
\]
This count may include spurious tuples, which is harmless for an upper bound. For every actual tuple, \(k=(hQ-s-a)/(a^2s)\) and \(m=ak-h\) are uniquely determined by \(a,b,c,h\).

## 3. Dyadic count and critical-box application

There are \(O(BG\cdot C/G)=O(BC)\) triples \((g,b,\ell)\); this bound uses \(\ell\ge1\), \(g\asymp G\), and \(c-b=O(C)\). Also \(s\asymp C\). Thus the number of actual solutions in this dyadic sector satisfies
\[
\boxed{N_{\rm edge}(G)\ll_\varepsilon X^\varepsilon
       \left(BC+\frac{ABH}{G}\right).}
\]

At the hard scale \(X=T^{35}\), \(A=T^4\), \(B=C=T^5\), \(H=T^6\), this gives
\[
N_{\rm edge}(G)\ll_\varepsilon X^\varepsilon
      (T^{10}+T^{15}/G).
\]
For every fixed \(\delta>0\), \(G\ge T^{3+\delta}\) gives a strict power saving relative to \(T^{12}\) (choose the small divisor-bound exponent accordingly); for \(G\asymp T^5\) the bound is \(T^{10+\varepsilon}\) after relabeling \(\varepsilon\). This applies to prime, composite, or rough \(g\) equally, with no short-interval square-root distribution assertion. The dyadic formula itself is uniform, so strict margins persist in a sufficiently small fixed neighborhood of the critical scales.

The key is counting actual equation tuples using the full factor \(gs\), rather than relaxing only the congruence modulo \(g^2\). The other generic low-common-divisor and signed-energy sectors remain open. This result does not supply the universal strict improvement required by C3-54.
