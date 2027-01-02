# Fixed-second polynomial projection: exact prime-square local trace and partial u1 anchor

January 2, 2027. Local structural continuation of Geometry's fixed-full-anchor-Dc-polynomial-projection (positive first-lift enlargement). No incomplete signed estimate or global target. The following prime-square trace is an exact complete local model, with fixed prime labels and the indicated overlap-free branch only.

## 1. Local complete polynomial at one prime square

Take coprime prime labels \(a_1,a_2\sim A\), distinct, let \(p\) be one, \(\lambda=L/p\), \(d=a_2-a_1,H=a_1+a_2\), all indicated d,H,\lambda are p-units. In the fixed genuine full second projection keep \(s'\) coprime L for this local decomposition, \(t'\) a unit L, and nonzero harmonic n with |n|≲Z^{11+o(1)}<p at the cap, hence n a unit. The physical first variables satisfy \(bct+d\equiv0\pmod L\) and \(X=(b+c)t\), \(\delta=(bct+d)/L\). Modulo p, \(\delta\equiv\bar\lambda(bct+d)/p\) on the actual mask. The local L portion of the projected polynomial phase, including the local factor of the fixed \(Ls'\) term (possible because gcd(L,s')=1 here), is therefore exactly of the form
\[
 e_p\!\left[A_0 X\frac{bct+d}{p}+B_0X^2+C_0t+D_0X\right],
 \quad bct\equiv-d\pmod p,\quad X=(b+c)t,                    \tag{1}
\]
where the fixed \(A_0\) is a p-unit (a product of n,t',H and unit inverse coefficients), and B_0,C_0,D_0 arbitrary fixed modulo p. The other label and s' parts must remain coupled in any actual signed estimate; this is just the p² complete local tensor. At the other label prime the same form applies. No claim for common s',L or all composite labels here.

Define the normalized p² DFT of (1), including its mask, on the three residue variables b,c,t by
\[
 \widehat F(k_b,k_c,k_t)=p^{-6}
 \sum_{b,c,t\ (\bmod p^2)}1_{bct\equiv-d\ (p)}
 e_p(A_0 X(bct+d)/p+B_0X^2+C_0t+D_0X)
 e_{p^2}(-k_b b-k_c c-k_t t).
\]
Write b=b0+p B, c=c0+p C, t=t0+p T, with base unit coordinates satisfying b0 c0 t0=-d mod p. The high-lift expansion of (bct+d)/p modulo p is its base value plus c0t0 B+b0t0 C+b0c0 T. The X and lower terms use only the base residues. Orthogonality in B,C,T thus gives a sum with prefactor p^{-3}, supported only on base triples satisfying
\[
 k_b=A_0 X c_0 t_0,\quad
 k_c=A_0 X b_0 t_0,\quad
 k_t=A_0 X b_0 c_0 \pmod p.                                 \tag{2}
\]
This derivation includes the high-digit Fourier signs exactly.

If X≠0, all three frequencies are units. Multiply their respective equations by b0,c0,t0:
\[
 K_0=k_b b_0=k_c c_0=k_t t_0=-A_0 d X.
\]
Thus b0=K_0/k_b,c0=K_0/k_c,t0=K_0/k_t. Since \(X=t_0(b_0+c_0)\), necessarily \(k_b+k_c\) is a unit and
\[
 K_0=-k_b k_c k_t/[A_0 d(k_b+k_c)]\pmod p.
\]
The product constraint yields the exact support relation
\[
 (k_b k_c k_t)^2=A_0^3 d^4(k_b+k_c)^3\pmod p.                \tag{3}
\]
Conversely for unit k's with k_b+k_c unit satisfying (3), these formulas give the unique base triple with nonzero X and (2). Hence each compatible actual high-lift Fourier frequency has EXACT magnitude p^{-3}. There are (p−1)(p−2) nonzero-X base triples and their frequency base image is bijective by the recovery; each has p³ high-digit lifts of the three k_i. This is a flat support theorem, not a pointwise estimate of the incomplete original sum.

If X=0 then all k_i≡0 modp, and t0 unit forces c0=−b0, t0=d/b0². Write k_i=p l_i. All X-terms in the phase vanish, so the exact DFT reduces to
\[
 p^{-3}\sum_{b_0\in\mathbb F_p^\times}
       e_p\big(-(l_b-l_c)b_0+(C_0-l_t)d b_0^{-2}\big).
\]
For odd p this is O(p^{-5/2}) unless both displayed coefficients vanish; the nonconstant linear case is even smaller, and a nonzero inverse-square pole of order two is not Artin–Schreier. In the simultaneous zero case it is exactly (p−1)/p³. The singular component is real and must be retained. No other cases have support.

At cap, one-prime p² absolute completion over all b,c,t has dual lengths \(p^2/B=Z^{11}\), \(p^2/C=Z^9\), \(p^2/T=Z^{14}\). For each n, the nondegenerate support (3) permits at most two k_t classes mod p for fixed unit k_b,k_c, so the supported dual population is at most Z^{21+o(1)}. The restoration \(B C T\cdot p^{-3}\) is Z^5; thus this direct absolute bound is Z^{26+o(1)} before treating the other modulus, worse than the original Z18 raw population. This local result is not a claimed contraction.

## 2. Simpler direct partial full-u1 anchor

Independently of the fixed second anchor, for ANY actual full first label a1=a (not necessarily prime), the true weak equation \(q u_1=s(a m_1+1)+a\) and full \(a\mid q m_1+s\) give exactly
\[
 q^2 u_1\equiv q(s+a)-a s^2\pmod{a^2},\qquad
 u_1\equiv(s+a)\bar q_{a^2}-a s^2\bar q_{a^2}^2\pmod{a^2}.
\]
For actual coprime physical factors q=bc this residue is
\[
 \bar b_{a^2}+\bar c_{a^2}
           -a(\bar b_a^2+\bar c_a^2+\bar b_a\bar c_a)
               \pmod{a^2}.
\]
Select its integer u1 in the actual scale U_0=AM/B. On the raw first a-pair physical difference tuples this is a positive necessary anchor, not an exact converse. At cap the modulus a²~Z26, U_0~Z16, harmonic length Z10, raw population M~Z18 per a pair, hence zero mode Z8 directly at the pointwise row target (or aggregate A² Z8=Z34). The other actual congruences must be retained or bounded; no nonzero mean proved.

At selected prime a=p and nonzero n below p, a complete p² Fourier transform in b,c of this partial anchor has unit mask b c t≡−d modp, base phase e_{p²}(n(\bar b+\bar c)) times a p-modulus correction. Expansion of inverse lifted residues \(b^{-1}=b_0^{-1}-p B b_0^{-2}\) gives the exact high lift conditions \(k_b=-n b_0^{-2}, k_c=-n c_0^{-2}\pmod p\). Hence both k's units, product condition \(k_b k_c=n^2 t^2/d^2\pmod p\), and at most four base pairs (in fact at most two with fixed unit product), so normalized coefficients bounded O(p^{-2}). One-prime dual lengths Z11,Z9 and modular hyperbola support count \(\ll X^\epsilon(1+Z^{11+9}/p)=Z^{7+o(1)}\) by product congruence and divisor factorization. Restoration \(BC p^{-2}=Z^6\) gives absolute cost Z13 for fixed t, still above raw Z6 per t; the other label mask and genuine weights cannot be dropped without cost. No generic signed saving follows.

Independent mathematical AI cross-check passed the stated scope.

Independent mathematical AI review passed the stated projection and local formulae; no actual high signed bound or external peer review is claimed.
