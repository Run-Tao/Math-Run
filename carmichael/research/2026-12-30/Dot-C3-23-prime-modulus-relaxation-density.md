# Dot-C3-23 — A square-tail deletion and dense primitive relaxed candidates on prime moduli

2026-12-30. Independently audited by two agents. These statements concern exact congruence candidates, not a lower bound for three-prime Carmichael numbers. In particular they explain why the complement of the factorable-modulus refinement cannot be discarded by a mere candidate-count argument.

## 1. A numerator square-divisor tail

For a candidate with \(hQ=ts+a\), \(t=1+ka^2,\ Q=ab+ac+bc\) (or its congruence-candidate reconstruction), suppose \(N_0=hQ\asymp HBC\) and \(t\asymp AM\). The latter holds on the relevant actual boxes since \(m/a\le k\ll M/A\). If there exists \(g\ge D\) with \(g^2\mid N_0\), set \(j=N_0/g^2\ll HBC/D^2\). For fixed \(a,k,j\) one has
\[
j g^2\equiv a\bmod t.
\]
Since \((a,t)=1\), both \(j,g\) are units modulo \(t\). The number of unit square roots modulo \(t\) is \(O_\varepsilon(X^\varepsilon)\), by the prime-power root bound including the constant factor at 2. Also \(g\ll\sqrt{HBC}\), so the number of lifts per root is \(O(1+\sqrt{HBC}/(AM))\). These data uniquely determine \(s=(g^2j-a)/t\), and there are divisor-many \(h\mid g^2j\), each fixing \(Q,m=ak-h\) and \(bc=Q-as\). Thus
\[
N_{\rm tail}\ll_\varepsilon X^\varepsilon AK
(1+HBC/D^2)(1+\sqrt{HBC}/(AM)).
\tag{1}
\]
Duplicated square divisors cause only overcounting. This also bounds the congruence candidates without requiring their discriminant to be a square. At \(A=T^4,\ B=C=T^5,\ K=T^3,\ M=T^7,\ H=T^6\), one has \(\sqrt{HBC}=T^8<AM=T^{11}\); taking \(D=T^{17/3}\) bounds this sector by \(T^{35/3+\varepsilon}\). The same conclusion holds with fixed log-power modifications of these scales. In particular \((h,Q)\ge D\) is covered by \(g=(h,Q)\); when \(h\mid Q\) and \(h\asymp T^6\) this applies regardless of whether \(h\) is prime.

## 2. Prime h: even primitive relaxed candidates have large density

Let \(T\) tend to infinity. Fix a constant \(J\ge0\) and any squarefree product \(L\le(\log T)^J\) of odd primes greater than 3 (allow \(L=1\)). Choose a fixed exponent \(E>2J+2\). Consider dyadic intervals of sizes
\[
A=c_A T^4(\log T)^E,\quad
B\asymp C=c_C T^5(\log T)^E,\quad
K=c_K T^3(\log T)^{-E},\quad H=T^6
\]
where \(c_A,c_C>0\) and \(c_K>0\) are fixed, with \(c_K\) sufficiently small compared to \(c_C/c_A^2\), for instance \(c_K=c_C/(100 c_A^2)\). Constants implicit in \(\asymp\) for \(B\) may be chosen to contain the real roots below. The scale is \(M=AK\asymp T^7,\ X\asymp T^{35}(\log T)^{3E}\), up to fixed constants. Choose \(a,k,s\) in the respective dyadic intervals, \(h=p\) prime in \([T^6,2T^6]\), and impose
\[
(1+ka^2)s\equiv-a\bmod p,\quad
a\equiv0\bmod L,\quad s\equiv9(2p)^{-1}\bmod L.
\tag{2}
\]
The additional probe restrictions are vacuous at \(L=1\).

For \(g\) coprime to \(L\), divide \(a=g a'\), \(s=g s'\) on the subfamily \(g\mid(a,s)\). The congruence graph becomes
\(s'\equiv-a'/(1+kg^2a'^2)\bmod p\), and \(a',s'\) run over fixed progressions modulo \(L\). Choose fixed nonnegative smooth bumps supported strictly inside the respective positive dyadic intervals, bounded by 1 and of positive integrals. Their normalized Fourier \(L^1\) norms modulo \(p\), after division by \(g\) and restriction to a progression, are \(O(1)\) uniformly: express the progression with step \(L\) (invertible modulo \(p\)) and apply the geometric/smooth Fourier decay in the progression index. Multiplication by \(L\) permutes the frequencies. For \(g\le G=(\log T)^{2J+2}\), each interval contains a growing number of progression points. The complete rational graph sum at zero frequency is \(p-O(1)\), and at nonzero \(s'\)-frequency it is \(O(\sqrt p)\) by the Weil bound (two distinct simple geometric poles, \(kg^2\not\equiv0\bmod p\)); if only the \(a'\)-frequency is nonzero the sum is \(O(1)\) after deleting the denominator zeros. Fourier expansion therefore gives weighted count
\[
\frac{c\,AC}{g^2L^2p}+O(\sqrt p)
\]
with fixed \(c>0\), uniform in \(p,k,g,L\) under these constraints.

Impose \((a,s)=1\) by Möbius inversion. Only \(g\) coprime to \(L\) matter, since \(s\) is a unit modulo \(L\). The truncated main coefficient \(\sum_{g\le G,(g,L)=1}\mu(g)/g^2\) is uniformly bounded below for large \(T\), by its Euler product and the \(O(1/G)\) tail. Its summed error per \(p,k\) is \(O(G\sqrt p)\), which is \(o(AC/(L^2p))\) by the choice of \(E\).

For the globally omitted tail \(g>G\), fix \(a,k,s\). The positive integer \(ts+a\ll T^{16}(\log T)^{O(E)}\) has only \(O(1)\) prime divisors \(p\asymp T^6\). The number of multiples of a fixed \(g\) in the \(a,s\) dyadic boxes is \(O(AC/g^2)\) when \(g\le O(A)\), and zero otherwise. Thus the aggregated absolute Möbius tail is \(O(AKC/G)\). The prime number theorem gives main term \(\gg AKC/(L^2\log T)\), which dominates the tail. Consequently there are
\[
\gg \frac{AKC}{L^2\log T}=X^{12/35-o(1)}
\tag{3}
\]
primitive congruence candidates satisfying (2).

All these candidates have \(t/h\) comparable to \(C\) but sufficiently below \(s/4\) by the constant choices, and \(a=o(C)\). Thus
\(Q=(ts+a)/h\), \(q=Q-as\) satisfy \(q>0,\ q\asymp C^2\) and \(\Delta=s^2-4q>0\); their two real roots are positive, ordered and comparable to \(C\) (the fixed ratio constants are allowed), not necessarily integers. Also \(m=ak-h\asymp M>0\). As \(p>a,s\), from \(hq\equiv s\bmod a\), \(hq\equiv a\bmod s\), and \((a,s)=1\), the integer triple \((a,s,q)\) is pairwise coprime. Removing (1) with \(D=T^{17/3}\) costs \(O(T^{35/3+\varepsilon})\) up to log powers, lower order than (3) for sufficiently small fixed \(\varepsilon\). Consequently the density persists even with \(h\nmid Q\) and the large numerator-square-divisor sector deleted.

Finally, for every probe \(\ell\mid L\), the conditions (2) imply \(t\equiv1,\ q\equiv s/p\bmod\ell\). Therefore
\[
\Delta\equiv s(s-4/p)\equiv 9/(4p^2)\bmod\ell,
\]
a nonzero square. Thus the high density persists even after all such fixed or polylogarithmic-product probe tests.

## 3. Limitation and the remaining issue

The lower bound (3) is only for the relaxed primitive congruence graph with positive discriminant, not for integer-root tuples and certainly not for prime factors. It does not show that a positive proportion of actual discriminants are squares, or that none are squares. It excludes only strategies that attempt to discard all rough/prime moduli by sparsity of the relaxed candidates, or use a fixed/polylogarithmic-product family of elementary local quadratic tests to obtain a power saving. Polynomial-scale probes and genuine signed cancellation remain open.
