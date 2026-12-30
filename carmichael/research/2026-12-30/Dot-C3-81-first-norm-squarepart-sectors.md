# C3-81 — Squarepart sectors of the first norm P(a)

**Scope (independently reconstructed and cross-audited by AI mathematical reviewers).** Exact unconditional restricted-sector deletions in the actual normalized three-prime Carmichael tuple box (X=T^{35}), ((A,B,C,M,H,K)=(T^4,T^5,T^5,T^7,T^6,T^3)). No generic energy or global exponent improvement follows.

Use the normalization (kabc=m(ab+ac+bc)+(a+b+c)), (h=ak-m>0), (s=b+c), (t=1+a^2k), and (p_0=am+1=t-ah). Thus (hbc=p_0s+a) and (hQ=ts+a), (Q=ab+ac+bc). In the imaginary norm chart the first norm and two positive edge factors are

\[
P(a)=a^2m^2+am+1+a^2k=p_0^2+ah,
\quad U_{ab}=hb-p_0,\quad U_{ac}=hc-p_0,
\quad U_{ab}U_{ac}=P(a).
\]

Hence for fixed (a,k,h), the number of actual (b,c) is divisor-many (the edge factorization determines each), also if (m) is fixed in place of (h). The notation (\preccurlyeq) allows (X^\varepsilon) for every fixed positive epsilon. All variables have polynomial height in X.

## 1. Uniform dyadic squarepart bound

For any (G\ge1), the number of actual tuples for which (g^2\mid P(a)) for some integer (G\le g<2G) satisfies

\[
N_G\preccurlyeq AK\left(G+\frac HG\right).
\tag{1}
\]

Indeed (P(a)\equiv1\pmod a), so ((g,a)=1). For each fixed (a,k), put (D_t=4a^2k+3=4t-1), and let (f_t^2\mid D_t) be its full squarepart. Completing the square gives

\[
4P(a)=(2am+1)^2+D_t.
\]

For odd (p^e\parallel g), the map (m\mapsto2am+1) is invertible modulo (p^{2e}). If (v_p(D_t)<2e) is odd there is no root; if it equals (2j<2e), the number of square roots modulo (p^{2e}) is at most (2p^j) by unit Hensel lifting; if (v_p(D_t)\ge2e), the number is (p^e). At (p=2\mid g\) we have (a) odd and (D_t) odd. The square congruence is modulo (2^{2e+2}), with at most four odd square roots. The map from (m\bmod 2^{2e}) to (2am+1\bmod2^{2e+1}) is injective (each such class has at most two lifts one modulus higher), so the number of relevant (m)-classes is bounded by four. Consequently CRT gives at most (X^\varepsilon\gcd(g,f_t)) possible classes for (m), and equally for (h=ak-m), modulo (g^2). Each class meets the (h)-interval in at most (O(1+H/G^2)) integers.

Crucially average the root multiplicity over g, without averaging any irrational roots or assuming distribution in h:

\[
\sum_{G\le g<2G}\gcd(g,f_t)
\le\sum_{d\mid f_t}d\,\#\{g<2G:d\mid g\}
\le 2G\tau(f_t).
\]

Positive multiples have no endpoint loss. Summing over (a,k) and the divisor-many (b,c) proves (1). At the wing (G=T^\gamma) this is (T^{7+\gamma}+T^{13-\gamma}), so every medium divisor range (T^{1+\delta}\le G\le T^{5-\delta}), for fixed delta>0, is strictly power sparse. The bound applies to any square divisor, not only the full squarepart. It extends to a sufficiently small neighborhood of the wing by strict exponent margins.

## 2. Very large squarepart tail

Since (P(a)\asymp T^{22}), if (g>T^{8.5+\delta}) and (g^2\mid P(a)), then (D_0=P(a)/g^2\ll T^{5-2\delta}). For each fixed (a,k,D_0),

\[
(2am+1)^2-4D_0g^2=-D_t.
\]

The right side is a fixed nonzero integer of polynomial height. If (D_0) is a square, factor the difference of squares. Otherwise the integer (2am+1+2g\sqrt{D_0}) lies in a real quadratic maximal order and has norm (-D_t). Unique ideal factorization bounds the ideals of norm (D_t) by \(\tau(D_t)^2\). Generators of any such ideal vary by units; the two embedding sizes are polynomially bounded, and the absolute value of either embedding is bounded below by a negative power of X using nonzero norm. The absolute value >1 of a nontrivial real quadratic unit is at least the golden ratio (by integer trace, norm ±1), so there are (O(\log X)) generators uniformly in the field under these height bounds. Thus the number of (m,g) per fixed (a,k,D_0) is (X^\varepsilon). Recovering (h) and then divisor-many (b,c) gives

\[
N_{g>T^{8.5+\delta}}\preccurlyeq AK T^{5-2\delta}=T^{12-2\delta}.
\]

No comparison with the unconditional global exponent is asserted for the complement.

## 3. Common-edge gcd and remaining top sector

Let (g_{\rm edge}=\gcd(U_{ab},U_{ac})). Then (g_{\rm edge}^2\mid P(a)), and (g_{\rm edge}\mid c-b): indeed (U_{ac}-U_{ab}=h(c-b)), while ((h,p_0)=1) since a common prime would divide a by (hbc=p_0s+a) but not (p_0=am+1). Hence ((g_{\rm edge},h)=1). Also the identities (U_{ab}(1+mc)=Sab-1) and (U_{ac}(1+mb)=Sac-1), (S=m^2+k), show (g_{\rm edge}\) is coprime to (a,b,c,S).

Consequently (1) removes the range (T^{1+\delta}<g_{\rm edge}<T^{5-\delta}), as well as edge gcds having a divisor in that range. The potentially difficult top sector has (g=g_{\rm edge}\asymp T^{5-o(1)}), and \(\ell=(c-b)/g\) small. With (U_{ab}=g r) it satisfies the exact conic

\[
g^2r(r+h\ell)=P(a)=(t-ah)^2+ah,
\qquad \gcd(r,h\ell)=1.
\]

Other exact filters are

\[
g r Q=t b^2+ab+a^2,
\qquad (b+a)h=t+g r,
\qquad c=b+g\ell.
\]

For fixed (a,k,ell,b), g divides the positive integer t b^2+ab+a^2, so divisor-many g, then c,h determined. This gives only AKB times the ell-range, which is T^{12+o(1)} in the top range, not a strict saving. The dyadic bound (1) also exactly ties at G~T^5. A further arithmetic condition or stronger conic/quotient distribution remains necessary. The displayed filters are exact; no independent-density multiplication is made. Sections 1--3 were independently audited by both English/Paper and Blind agents and by root.
