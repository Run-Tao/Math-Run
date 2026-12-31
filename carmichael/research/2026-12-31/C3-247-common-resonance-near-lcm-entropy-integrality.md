# C3-247 — Common-resonance full-integrality codegree bound at and near the lcm-entropy equality pattern

Research note, 31 December 2026. See also [C3-245](C3-245-m-only-low-lcm-aggregate-and-rank-one.md) for the stronger low-lcm aggregate deletion. This is a positive sectional bound for **three prescribed distinct smaller factors with a common resonance and all three extra k-integrality conditions**. It exploits the minimal lcm geometry of four low-gcd labels. It is not a solution of the ordinary m-only low-gcd aggregate triple target (LT3), nor of the generic actual-k count.

## 1. Setup and notation

Let \(a_1,a_2,a_3,b,c,s\) be positive integers, \(s=b+c\), \(q=bc\), all \(a_i,b,c\asymp B\), with \(a_i<b<c\), each triple \(a_i,b,c\) pairwise coprime, and \(a_i\) distinct. Put \(M\asymp B^{4/3}\) and use the m-only chart
\[
h_i q=(a_i m_i+1)s+a_i,\qquad m_i\asymp M.
\]
The remaining integrality is \(a_i\mid m_i+h_i\), equivalently \(k_i=(m_i+h_i)/a_i\in\mathbf Z\).

We consider here the specific **common resonance**
\[
h_i=t(a_i+s)\quad(1\le i\le3)
\]
for the same positive integer \(t\). Define \(D=qt-1\). The equations force
\[
m_i=D/s+D/a_i,\qquad D\asymp B^{7/3},\qquad t\asymp B^{1/3}.
\tag{1}
\]
We do **not** assume that the two summands in (1) are separately integral. The relevant divisibility follows prime by prime. For a prime \(p\), let \(\alpha_i=v_p(a_i)\), \(\sigma=v_p(s)\), and \(r=\max(\alpha_1,\alpha_2,\alpha_3,\sigma)\). If these four valuations are not all equal, there is an \(i\) with \(\alpha_i\ne\sigma\) and \(\max(\alpha_i,\sigma)=r\): choose a maximal \(a_i\) when \(\sigma<r\), or a smaller \(a_i\) when \(\sigma=r\). The equality \(m_i=D(a_i+s)/(a_i s)\) and \(v_p(a_i+s)=\min(\alpha_i,\sigma)\) then give \(p^r\mid D\). Hence every prime having a size-three support level (as in section 3) divides \(D\) to at least its full lcm exponent. Only primes with all four valuations equal can evade this argument. In particular \(t\) is a unit modulo the size-three core, since \(qt=D+1\).

All comparison constants and the number of labels are fixed. We use the ordinary divisor bound \(O_\varepsilon(B^\varepsilon)\) for polynomial-height integers.

## 2. Exact lcm equality pattern

Suppose \(g,u,v,w\asymp B^{1/3}\) are pairwise coprime and
\[
a_1=g u v,\quad a_2=g u w,\quad a_3=g v w,\quad s=u v w.
\tag{3}
\]
Each prime power in \(L=g u v w\) is supported on three of the four labels, so by section 1 we may write \(D=L n\). Formula (1) gives
\[
m_1=n(g+w),\quad h_1=t u v(g+w),\quad
k_1=\frac{(g+w)(n+t u v)}{g u v},
\]
and the analogous two formulas with omitted factor \(v\) or \(u\).

If all \(k_i\) are integers, reducing modulo \(g\), using the coprimality of \(g\) with the other core factors, yields
\[
n+tuv\equiv n+tuw\equiv n+tvw\equiv0\pmod g.
\]
Since \(t,u,v,w\) are units modulo \(g\), subtraction gives
\[
u\equiv v\equiv w\pmod g.
\tag{4}
\]
The distinctness of the \(a_i\)'s requires the \(u,v,w\) to be distinct.

Next reduce the first two integrality conditions modulo \(u\):
\[
u\mid(g+w)n,\qquad u\mid(g+v)n.
\]
Thus \(u/U_0\mid n\), where \(U_0=\gcd(u,g+w,g+v)\). This \(U_0\) divides \(v-w\), is coprime to \(g\), and by (4) therefore divides the nonzero integer \((v-w)/g=O(1)\). So \(U_0=O(1)\). Cyclically, \(v/V_0\mid n,w/W_0\mid n\) with \(V_0,W_0=O(1)\). The three moduli are pairwise coprime; consequently \(n\) is a multiple of \(uvw/(U_0V_0W_0)\asymp B\).

On the other hand (1) and \(L\asymp B^{4/3}\) give \(n=O(B)\). Thus for fixed core factors there are only \(O(1)\) possible positive \(n\). For each, \(qt=Ln+1\) has only \(B^{o(1)}\) divisor choices of \(q,t\), and then there are only divisor-many ordered factors \(b,c\) of \(q\). Fixed prescribed \(a_i\)'s determine the core factors if (3) holds:
\[
g=\gcd(a_1,a_2,a_3),\quad
u=\gcd(a_1,a_2)/g,\quad v=\gcd(a_1,a_3)/g,\quad w=\gcd(a_2,a_3)/g.
\]
Therefore this exact common-resonance full-integrality sector has uniform \(O_\varepsilon(B^\varepsilon)\) triple codegree.

## 3. Entropy stability of the near-equality case

Assume all six pairwise gcds among \(x_1=a_1,x_2=a_2,x_3=a_3,x_4=s\) are at most \(C B^{2/3}\). These are the two low-gcd thresholds at balance, up to fixed comparison constants. The near-equality condition is
\[
L=\operatorname{lcm}(x_1,x_2,x_3,x_4)\le C B^{4/3+\delta},\qquad 0\le\delta\le1/100.
\tag{5}
\]

For each prime \(p\) and positive valuation level \(\ell\), its support is \(S=\{i:v_p(x_i)\ge\ell\}\). For each nonempty subset \(S\) let \(d_S\) be the product of \(p\) once for each level having that support. Then
\[
x_i=\prod_{S\ni i}d_S,\quad
\gcd(x_i,x_j)=\prod_{S\supset\{i,j\}}d_S,\quad
L=\prod_S d_S.
\]
Supports associated with a single prime form a nested chain, so distinct supports of equal cardinality cannot share a prime.

Write \(l_S=\log d_S\) and \(r_S=|S|\). The size and gcd bounds give
\[
\sum_S r_S l_S=4\log B+O(1),\qquad
\sum_S \binom{r_S}{2}l_S\le4\log B+O(1).
\]
Consequently
\[
0\le\sum_S(r_S-3)^2 l_S
=2\sum_S\binom{r_S}{2}l_S-5\sum_S r_S l_S+9\log L
\le 9\delta\log B+O(1).
\]
The same identity without the upper bound on \(L\) proves \(L\gg B^{4/3}\). Define the exceptional product
\[
E=\prod_{|S|\ne3} d_S,\qquad E\ll B^{9\delta}.
\tag{6}
\]
Let the four size-three support factors be named \(g,u,v,w\), with \(g\) omitted from \(s\), \(u\) omitted from \(a_3\), \(v\) omitted from \(a_2\), \(w\) omitted from \(a_1\). They are pairwise coprime by the nested-support property, even though exceptional factors can share their primes. Then there are integers \(e_i\mid E\) such that
\[
a_1=e_1 g u v,\quad a_2=e_2 g u w,\quad
a_3=e_3 g v w,\quad s=e_4 u v w,\quad L=E g u v w.
\tag{7}
\]
The core product is \(L/E\), and each of its four factors is \(L e_i/(E x_i)\) with the appropriate omitted label \(i\). Therefore
\[
B^{1/3-9\delta}\ll g,u,v,w\ll B^{1/3+\delta},\qquad
uvw=s/e_4\gg B^{1-9\delta}.
\tag{8}
\]
We keep all possible overlaps of exceptional prime factors; no unjustified coprime substitution is made.

## 4. Near-equality integrality and bounded codegree

Section 1 shows that \(L_c=g u v w\mid D\). Write \(D=L_c n\). Then
\[
m_1+h_1=(e_1g+e_4w)\left(\frac{n}{e_1e_4}+tuv\right).
\]
The fraction inside this displayed factorization need not individually be integral, so multiply the genuine integrality condition \(a_1\mid m_1+h_1\) by \(e_1 e_4\). It implies
\[
g u v\mid (e_1g+e_4w)(n+t e_1e_4 uv).
\tag{9}
\]
Cyclically,
\[
g u w\mid (e_2g+e_4v)(n+t e_2e_4 uw),\quad
g v w\mid (e_3g+e_4u)(n+t e_3e_4 vw).
\]
All quantities are integers.

Since \(w,v,u\) are units modulo \(g\), each coefficient \(e_i g+e_4\) times the omitted core factor has gcd with \(g\) equal to \(\gcd(g,e_4)\). Thus all three right-hand bracket factors are divisible by \(g/\gcd(g,e_4)\). Subtract them and use that \(t,u,v,w\) are units modulo \(g\). It follows that
\[
g_0:=g/\gcd(g,e_4^2)\ \mid\
e_1v-e_2w,\quad e_1u-e_3w,\quad e_2u-e_3v.
\tag{10}
\]
Here taking the gcd with \(e_4\) a second time gives \(g_0\) exactly, prime power by prime power. By (6) and (8),
\[
g_0\gg B^{1/3-27\delta},\qquad
|e_i(\text{core factor})-e_j(\text{core factor})|
\ll B^{1/3+10\delta}.
\]
Each difference in (10) is nonzero for sufficiently large \(B\): for example \(e_1v=e_2w\) with \((v,w)=1\) would imply \(v\mid e_2\), impossible since \(v\gg B^{1/3-9\delta}\) and \(e_2\ll B^{9\delta}\), for \(\delta\le1/100\). Hence each divided difference in (10) is a nonzero integer of magnitude \(O(B^{37\delta})\).

Reducing the first and second equations (9) modulo \(u\) gives
\[
u\mid (e_1g+e_4w)n,\qquad
u\mid (e_2g+e_4v)n.
\]
Let \(U_0=\gcd(u,e_1g+e_4w,e_2g+e_4v)\). Then \(u\mid U_0 n\). The number \(U_0\) divides \(e_4(e_2w-e_1v)\); since it is coprime to \(g_0\) (as \(u\) is coprime to \(g\)), it divides the nonzero integer \(e_4(e_2w-e_1v)/g_0\). This proves
\[
U_0\ll B^{46\delta},\qquad
u/\gcd(u,U_0)\mid n.
\]
The exact same computation gives \(v/\gcd(v,V_0)\mid n\), \(w/\gcd(w,W_0)\mid n\), where
\[
V_0=\gcd(v,e_1g+e_4w,e_3g+e_4u),\quad
W_0=\gcd(w,e_2g+e_4v,e_3g+e_4u).
\]
Both \(V_0,W_0\ll B^{46\delta}\). The three \(u,v,w\)-moduli are pairwise coprime. Their product, which divides \(n\), is at least
\[
\frac{uvw}{O(B^{138\delta})}\gg B^{1-147\delta}.
\tag{11}
\]
No factor shared with the exceptional product has been ignored: each loss is bounded numerically by \(U_0\), etc.

By (1) and \(L_c=L/E\gg B^{4/3-9\delta}\), \(n\ll B^{1+9\delta}\), so (11) restricts \(n\) to \(O(1+B^{156\delta})\) possible positive integers for fixed \(a_i,s\). For three prescribed \(a_i\), the core choices \(g,u,v,w\) each range over divisors of one or more of the prescribed \(a_i\)'s, thus there are only \(O_\varepsilon(B^\varepsilon)\) choices in total, after adjusting the arbitrarily small divisor-loss exponent. For each, \(e_4\ll B^{9\delta}\) determines \(s=e_4uvw\), while the exceptional product \(E=L/(guvw)\) and \(e_1,e_2,e_3\) are determined by these four labels. Thus the number of \(s\) candidates is \(O_\varepsilon(B^{9\delta+\varepsilon})\). Each \(n\) determines \(qt=L_c n+1\), with divisor-many choices of \(q,t,b,c\).

In summary, under (1), the six low-gcd conditions, (5), and all three full integrality conditions, the common-resonance codegree for each prescribed triple is
\[
\boxed{O_\varepsilon(B^{165\delta+\varepsilon}).}
\]
The explicit constant 165 is merely a convenient safe bound; no attempt to optimize it is needed here. At exact entropy equality (\(\delta=0\)) this is subpower, and it remains arbitrarily close to subpower when \(\delta\) is sufficiently small. This argument uses the genuine high-digit congruence and not any assumed equidistribution of the short \(b,t\) congruence.

## 5. Limits of the statement

The common-resonance condition, near-minimum lcm condition, and extra \(k_i\)-integrality for all three labels are hypotheses. The generic C3-242 low-gcd aggregate triple moment has nonresonant \(h_i\)'s, no such common \(t\), and in its m-only formulation does not retain the extra integrality. Thus this is a positive explanation for collapse of a natural potential near-equality resonance family under the full equation, not a proof of LT3 or a new global C3 exponent.


## 6. Optional strengthening: all rational rank-one resonances in the near-equality box

This appendix replaces the positive-integer common-\(t\) assumption by the rank-one condition which is automatic at near-minimal lcm. Keep (5), six gcd bounds and the actual full \(k_i\)-integrality on three distinct prescribed \(a_i\)'s. Use the independently reviewed common inverse representation: \(q\) is a unit modulo \(L\), \(t=\bar q\bmod L\), \(c_i=L/a_i+L/s\); exact integers \(z_i,w_i\) satisfy
\[
q w_i=L m_i+c_i,\qquad w_i=t c_i-L z_i.
\]
Here \(|w_i|\ll LM/Q\), \(c_i\ll L/B\), \(Q\asymp B^2\), \(M\asymp B^{4/3}\). Because \(L\le C B^{4/3+\delta}\) and \(\delta\le1/100<1/3\), the determinants \(c_i w_j-c_j w_i\) are multiples of \(L\) and of magnitude \(O(L^2 M/(B Q))=o(L)\); they vanish. Put \(c=\gcd(c_1,c_2,c_3)\), \(C_i=c_i/c\). The primitive vector \(C\) then gives exact positive integers \(r,N\) with
\[
w_i=C_i r,\quad m_i=C_i N,\quad qr=L N+c,\quad h_i=(a_i+s)r/c.
\tag{12}
\]
Indeed \(w\) is proportional to the integral primitive \(C\), and \(Lm_i=C_i(qr-c)\) with \(\gcd(C_i)=1\) makes \(N=(qr-c)/L\) integral. The formula for \(h_i\) follows directly by substitution into its original equation. No small integer resonance representative \(t\), divisibility \(a_i\mid D\), or \(z_i=0\) is assumed.

In the core/exceptional decomposition (7),
\[
c_1=\frac{E}{e_1e_4}(e_1g+e_4w)
\]
(and cyclically). Full integrality \(a_1\mid m_1+h_1\), after multiplying by \(c e_1 e_4\), implies
\[
g u v\mid (e_1g+e_4w)(E N+e_1e_4 uv r)
\tag{13}
\]
and its two cyclic versions. All quantities on the right of (13) are integers, and overlapping exceptional factors have not been canceled.

Because \(q\) is a unit modulo \(g\), (12) gives \(\gcd(r,g)=\gcd(c,g)\). Also \(c\mid c_1=(E/e_1)w+(E/e_4)g\); as \(w\) is a unit modulo \(g\),
\[
\gcd(c,g)\le \gcd(g,E/e_1)\le E.
\]
Modulo \(g\), the coefficient \(e_1g+e_4w\) in (13) has gcd \(\gcd(g,e_4)\); similarly on the other two sides. Subtract the resulting bracket congruences as before, now allowing the extra factor of \(r\). One obtains
\[
g_0=\frac{g}{\gcd(g,e_4^2 r)}\mid
e_1v-e_2w,\quad e_1u-e_3w,\quad e_2u-e_3v.
\]
In particular \(g_0\ge g/E^3\gg B^{1/3-36\delta}\). All the displayed differences are nonzero by (8), \((u,v)=(u,w)=(v,w)=1\), and \(E\ll B^{9\delta}\), \(\delta\le1/100\); they have magnitude \(O(B^{1/3+10\delta})\). Their quotients by \(g_0\) are nonzero integers of magnitude \(O(B^{46\delta})\). The lower bound on \(g_0\) need not be power-large when \(\delta\) is near the upper endpoint; the quotient estimate remains the stated safe inequality.

Bound \(c\)'s size: since \(c\mid c_i\), the integer \(c'=c/\gcd(c,E)\) divides \(e_i g+e_4\) times the omitted core factor for all three \(i\). This follows on multiplying \(c_i\) by \(e_i e_4\). Taking the weighted difference of the first two such forms gives \(c'\mid e_4(e_2w-e_1v)\). Since \(\gcd(c',g_0)\le\gcd(c,g)\le E\),
\[
c'\le E\,\left|e_4(e_2w-e_1v)/g_0\right|\ll B^{64\delta},
\qquad c\ll B^{73\delta}.
\]
The equality \(c_i\asymp L/B\gg B^{1/3}\) and (12) now give \(N\ll B^{1+73\delta}\).

Modulo \(u\), the first two instances of (13) show \(u\mid U_0 E N\), with \(U_0=\gcd(u,e_1g+e_4w,e_2g+e_4v)\). The nonzero divided difference above and \((u,g_0)=1\) give \(U_0\ll B^{55\delta}\). Repeat for \(v,w\). Therefore \(N\) is divisible by the product of the three pairwise coprime moduli
\[
\frac{u}{\gcd(u,E U_0)},\quad
\frac{v}{\gcd(v,E V_0)},\quad
\frac{w}{\gcd(w,E W_0)}.
\]
Their product is \(\gg uvw/B^{192\delta}\gg B^{1-201\delta}\). Thus for fixed \(a_i,s\), there are \(O(1+B^{274\delta})\) possible positive \(N\)'s. The prescribed \(a_i\)'s allow divisor-many choices of core factors and \(O(B^{9\delta})\) choices of \(e_4\), hence \(O_\varepsilon(B^{9\delta+\varepsilon})\) possible \(s\)'s. For each \(N\), the positive nonzero \(LN+c=qr\) gives divisor-many \(q,r\) and actual factor pairs \(b,c\). This yields the explicit uniform bound
\[
\boxed{O_\varepsilon(B^{283\delta+\varepsilon})}
\]
for the near-minimal lcm full-\(k\) fixed-triple sector, with no assumption of integer common resonance. The earlier integer-resonance estimate has a smaller coefficient of \(\delta\) because it uses \(t\) a unit modulo the core. The present estimate includes all true nearby m-only projections \(z_i\) satisfying the additional integrality.

This is only an optional strengthening of the fixed-triple structure. For the actual m-only aggregate LT3 problem, the low-lcm aggregate bound and the even simpler equal-rational-\(D_i\) fiber class removal already deal with every such near-minimal configuration without extra integrality. Neither argument resolves the distinct-\(D_i\), high-pair-lcm sector.

**Internal review:** all six sections passed independent arithmetic audit and coordinating review. No human peer review. This stability theorem concerns fixed-triple codegrees near the minimal lcm and does not imply a new global exponent.
