# C3-51 — Extending the separable a³ chart to even composite a

**Status (2026-12-30):** independent AI reviewers cross-checked the even-modulus extension and an additional exceptional zero-like Fourier mode. Exact finite test below is only a check of the congruence identity. No generic frequency estimate or new global counting exponent is proved.

This extends the odd-\(a\) result of [C3-47](Dot-C3-47-separable-adic-axis-pruning.md). Use its notation, intervals and normalization. For even \(a\ge2\), \(b,c\) are units, so are odd. Define \(\psi_a(u)=\bar u-(a/2)\bar u^2\) and \(\phi_a(h,k)=h+(a/2)h^2-a^2kh\), now using the integer \(a/2\) modulo \(a^3\).

## Precise congruence

Write \(x=\bar b,y=\bar c,w=x+y,u_0=xy-w^2,v=w^3-xyw+kw\).
The same congruence \(h(1+aw)=tw+axy\) yields \(h\equiv w+au_0+a^2v\bmod a^3\). In expanding \((a/2)h^2\), the extra term \(a^3u_0^2/2\) no longer vanishes modulo \(a^3\): \(w\) is even, \(u_0\) odd. All other terms cancel as in C3-47, giving
\[
\phi_a(h,k)\equiv\psi_a(b)+\psi_a(c)+a^3/2 \pmod{a^3}.
\]
The Fourier formula for the shifted congruence has the constant factor \((-1)^\nu\) at frequency \(\nu\), which is 1 on both lower-conductor axes divisible by the even integer \(a\).

## Axis 1: a divides ν but a² does not

The argument in C3-47 remains valid. In the orthogonality step \(\psi_a(b)\equiv\bar b-a/2\bmod a\) on units, hence is injective. Its expansion for \(b=b_0+ai\) is \(\psi_a(b)\equiv\psi_a(b_0)-a\bar b_0^2 i\bmod a^2\). Unit-square root multiplicities for any modulus are bounded by \(2^{\omega(a)+1}\) (including the 2-adic factor).

As before write \(\nu=a(n_0+a\ell)\), \(g=(n_0,a)\), \(0<n_0<a\); the \(k\)-phase vanishes. The complete \(h_0\)-sum contains \(e_{2a}(n_0 h_0^2)\) and an arbitrary linear twist, with the \(\ell\)-dependent parity absorbed into that twist. It is periodic modulo \(a\) before the arbitrary real twist, since \(a\) is even. The complete sum
\[
S_m=\sum_{h_0\bmod a} e_{2a}(n_0 h_0^2+2m h_0)
\]
satisfies \(|S_m|^2\le a g\): squaring and shifting \(h_0\) gives an inner linear sum modulo \(a\) vanishing unless \(a\mid n_0 d\), which has \(g\) residue shifts \(d\). Fourier completion of the real twist and partial blocks costs at most a logarithm. Thus all the C3-47 first-axis estimates extend unchanged, namely total normalized error at fixed \(a\)
\[
\ll_\varepsilon X^\varepsilon K\sqrt{a IJ}\left(1+\frac{I+J}{\sqrt a}\right).
\]

## Axis 2: additional exceptional frequency is essential

At \(\nu=a^2j\) modulo \(a^3\), the unit transform in \(b\) is a constant phase times the inverse transform \(e_a(j\bar b)\), so its Ramanujan and incomplete Kloosterman estimates are unchanged. However
\(\phi_a(h,k)\equiv (1+a/2)h\bmod a\), since \(h^2\equiv h\bmod2\). Write \(u=1+a/2\). If \(a\equiv0\bmod4\), this is a unit coefficient with unchanged kernel estimate. If \(a\equiv2\bmod4\), \((u,a)=2\); the nonzero frequency \(j=a/2\) is mapped to zero. It is an extra zero-like term of absolute size \(O(BCHK/a^3)\), which must not be included in the smaller error estimate.

For all remaining nonzero mapped frequencies, \(j\mapsto uj\bmod a\) has at most two lifts and \((j,a)\le(uj,a)\). Thus the weighted geometric-sum averages in C3-47 hold up to constant factors, and the smaller second-axis normalized bound remains
\[
\ll_\varepsilon X^\varepsilon (K/a)(IJ+I+J+1).
\]
Consequently both parities of \(a\) are now treated. At the critical scale \(A=T^4,B=C=T^5,H=T^6,K=T^3\), the aggregate zero mode plus even exceptional mode costs \(T^{11+\varepsilon}\), first axis \(T^{10+\varepsilon}\), other second-axis modes \(T^{5+\varepsilon}\), all strictly beneath \(T^{12}\). The untreated generic sector is \(a\nmid\nu\), with no further bound asserted.

## Independent finite computation of the identity

The following standard-library Python reproduces the finite check; no asymptotic inference is made. For these finite tests only the divisibility and unit filters are used, not primality or the dyadic box assumptions.

~~~python
from math import gcd

checked = even = failures = 0
for a in range(2,20):
    modulus = a**3
    half = a//2 if a%2 == 0 else a*pow(2,-1,modulus)
    for b in range(a+1,40):
        for c in range(b+1,50):
            if gcd(a,b*c) != 1:
                continue
            x,y = pow(b,-1,modulus),pow(c,-1,modulus)
            s = b+c
            Q = b*c+a*s
            for k in range(1,20):
                L = (1+a*a*k)*s+a
                if L%Q:
                    continue
                h=L//Q
                actual=(h+half*h*h-a*a*k*h
                        -(x-half*x*x+y-half*y*y))%modulus
                expected=modulus//2 if a%2==0 else 0
                checked+=1
                even+=int(a%2==0)
                failures+=int(actual!=expected)
assert (checked,even,failures)==(78,26,0)
~~~

The coordinating agent independently reran the equivalent exact BigInt enumeration: 78 tuples (26 even, 52 odd), zero failures. This tests the identity, not the analytic Fourier bounds or the full counting theorem.
