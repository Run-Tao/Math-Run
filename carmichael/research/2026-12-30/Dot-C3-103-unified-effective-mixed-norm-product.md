# Unified effective product of norm–linear and common-edge divisors

## Scope

This is an unconditional **restricted-sector** estimate in the C3 critical wing, not a new global bound. It combines norm-linear conditions and common-edge conditions, permitting large overlaps between primal and dual witnesses, and between the two common-edge witnesses. The only overlap still measured by a least common multiple rather than a product is the overlap of the first-edge gcd with the dual norm group.

Use the actual normalized integers
\[
h=ak-m,\ s=b+c,\ q_0=bc,\ Q=q_0+as,\ t=1+a^2k,\ p_0=am+1,
\]
\[
hQ=ts+a,\quad U=hb-p_0,\quad V=hc-p_0,\quad
P=UV=p_0^2+ah,\quad sU=hb^2+a,\quad sV=hc^2+a.
\]
The vertices \(a,b,c\) are pairwise coprime, \(U,V>0\), and \(\gcd(P,ahp_0)=1\). Put
\[
g=\gcd(U,V),\qquad G=\gcd(2mb+1,2mc+1).
\]
Then \(g\mid c-b\), \(\gcd(g,bc)=1,\ \gcd(g,s)\le2\). Also \(G\) is odd, divides \(c-b\), is coprime to \(b,c,s\), and \(hb\equiv 2\bmod G\). For the latter use \(hbc=p_0s+a\), \(c=b\bmod G\), \(2mb=-1\bmod G\). Thus \(hb^2=2p_0b+a=2b\bmod G\); \(b\) is a unit.

The critical wing is \(X=T^{35}\), \(A\asymp T^4,\ B,C\asymp T^5,\ H\asymp T^6,\ K\asymp T^3\). All form coefficients and family sizes are fixed independently of \(X\). Let
\[
L_i(b,c)=u_i b+v_i c,\qquad M_j(a,h)=\lambda_j a+\mu_j h
\]
be fixed primitive integer forms, pairwise nonproportional inside each family. Require \(u_i+v_i\ne0\) (exclude the gap, but permit coordinate and sum forms) and \(\lambda_j\mu_j\ne0\). Denote
\[
R_{P,\mathrm{full}}=\prod_i\gcd(P,L_i),\qquad R_{D,\mathrm{full}}=\prod_j\gcd(P,M_j).
\]
An empty product is one.

## Theorem

For any fixed \(\delta>0\), there is a fixed \(\epsilon_*>0\) such that the actual tuples in the wing satisfying
\[
\boxed{R_{P,\mathrm{full}}\; G\;
          \operatorname{lcm}\bigl(g,R_{D,\mathrm{full}}\bigr)
        \ \ge T^{3+\delta}}
\]
are \(O_\varepsilon(T^{12-\epsilon_*+\varepsilon})\). The strict estimate persists in a sufficiently small neighborhood of the wing with fixed margins.

In particular this is a product theorem for proper or sum primal forms, dual forms, and \(G\), even when their witnesses overlap. It is an LCM theorem, not a product theorem, for overlap between \(g\) and the dual norm group.

### 1. Witness choices

For any two distinct nonproportional forms within a family, the common norm divisor divides the absolute coefficient determinant: the underlying coordinates are coprime modulo the divisor (for the dual group use \(\gcd(P,ah)=1\)). Also a divisor shared between a primal form and either \(g\) or \(G\) divides \(|u_i+v_i|\), since these gcds divide \(c-b\) and \(b\) is a unit modulo them. Thus in choosing witnesses one may assign every prime power within each family to one attaining the maximum, losing only fixed coefficient-dependent constants in the product. Similarly remove overlaps between the primal group and gap witnesses by retaining the larger prime exponent and discarding the smaller exponent(s): each discarded factor is bounded by an associated fixed overlap gcd. This retains arbitrary overlap between the two gap witnesses themselves and arbitrary overlap between the gap/primal witnesses and the dual group. It reduces the effective quantity in the theorem by at most a fixed coefficient-dependent constant.

Use assigned witnesses
\[
r_i\mid (P,L_i),\quad d_j\mid(P,M_j),\quad r_g\mid g,\quad r_G\mid G,
\]
with the \(r_i\) pairwise coprime, the \(d_j\) pairwise coprime, and \(r_P=\prod_i r_i\) coprime to \(r_gr_G\). Put \(r_D=\prod_jd_j\), and
\[
\ell=\operatorname{lcm}(r_g,r_G),\quad
W_1=\operatorname{lcm}(r_P\ell,r_D),\quad
W_2=\operatorname{lcm}(r_Pr_g,r_D),\quad q=\gcd(r_D,s).
\]
Among shared prime powers of \(r_P,r_D\), let \(z_{\rm proper}\) be their part assigned to a primal form with \(u_i-v_i\ne0\), and \(z_{\rm sum}\) the remainder. Since a primitive form with \(u_i=v_i\) is \(\pm s\),
\[
\gcd(r_P,r_D)=z_{\rm proper}z_{\rm sum},\qquad z_{\rm sum}\mid q.
\]

### 2. First lattice: the vertices \(b,c\)

Split \(r_D=E_UE_V\) along the two edges \(U,V\). At each prime dividing \(r_D\), the assigned dual form has both coefficients units modulo that prime power, by \(\gcd(P,ah)=1\). The edge identities give unit-square congruences \(\lambda_j b^2=\mu_j\bmod E_U\) and \(\lambda_j c^2=\mu_j\bmod E_V\) at its respective split prime powers. Each prime power has at most two unit roots for odd primes and four for two. The total root choices cost \(X^\varepsilon\).

The relation \(b+c=0\bmod q\) extends these root classes to moduli \(M_b=\operatorname{lcm}(E_U,q)\) and \(M_c=\operatorname{lcm}(E_V,q)\). For a prime where the \(q\)-exponent exceeds both original split exponents, the extra choices are at most the prime power with exponent equal to that excess over their maximum (bounded by the smaller split exponent). This extra cost is at most two in total because \(\gcd(E_U,E_V)\mid g\) and \(\gcd(g,s)\le2\). The same fact gives \(M_bM_c\ge r_Dq/2\).

At a shared proper prime use its primal form to propagate an edge root to the other coordinate. Here are exact exponent details. Write \(e_P=v_p(r_P)\), \(e_D=v_p(r_D)=e_1+e_2\), \(h_0=\min(e_P,e_D)\), \(e=\min(e_1,e_2)\), \(f=v_p(q)\). Since the split overlap divides \(g\) and the assigned primal factor divides \(L_i\), \(\min(e,h_0)\le v_p(u_i+v_i)\). When both primal coefficients are units, the larger root determines the other residue up to exponent \(\min(e_P,\max(e_1,e_2))\ge h_0-\min(e,h_0)\). If one coefficient is nonunit, the primal congruence forces the corresponding other coordinate to be nonunit, whose unit-square congruence cannot then have that prime in its modulus. All dual exponent lies on the opposite edge, and that root determines the other coordinate to the full shared exponent. Consequently the sum of the refined coordinate exponents is at least \(e_D+h_0-2\min(e,h_0)\), while the original \(q\)-extension already gives at least \(e_D+f-v_p(2)\). At a proper prime, \(\min(h_0,f)\le v_p(u_i-v_i)\), from \(L_i=(u_i-v_i)b+v_i s\) and \(\gcd(b,s)=1\). Taking the larger of these two lower bounds therefore yields refined paired moduli
\[
N_b,N_c\mid r_D,\qquad N_b,N_c\ge q,\qquad N_bN_c\gg r_Dqz_{\rm proper}.
\]
Loss constants depend only on the fixed forms. Refinement intersects already determined classes, so it does not require arbitrary additional lifts. At sum primes use the original \(q\)-extension without propagation.

Now impose all primal congruences \(L_i=0\bmod r_i\) and the gap \(c-b=0\bmod\ell\). On coordinate increments \(N_bx,N_cy\), each additional primitive form has index at least its witness divided by that witness's gcd with \(r_D\): its coefficients are primitive and \(N_b,N_c\mid r_D\). The moduli \(r_i,\ell\) are pairwise coprime, so CRT multiplies these additional indices. This is an extra index \(\ge r_P\ell/\gcd(r_P\ell,r_D)\). The total affine lattice in \(b,c\) has index \(\gg W_1qz_{\rm proper}\). A difference vector has coordinates divisible by \(N_b,N_c\). Scaled two-dimensional lattice counting therefore gives
\[
\ll_\varepsilon X^\varepsilon\left(1+B/N_b+C/N_c+
                 \frac{BC}{W_1qz_{\rm proper}}\right)
\tag{1}
\]
points in the box. Indeed the reciprocal first successive minimum is at most a constant times \(B/N_b+C/N_c\), and the two-minimum term is bounded by the inverse scaled determinant. This count includes the short-vector term and does not misuse a primitive bound on affine rank-one sets.

### 3. Second lattice: the vertices \(a,h\)

For each primal witness split it along \(U,V\); the internal split overlap divides the fixed \(|u_i+v_i|\). Their collected least common multiple \(d_P\) divides \(r_P\) and satisfies \(d_P\gg r_P\). Combine these primal edge divisors with the *entire* dual split and with \(r_g\), which divides both edges. The two edge identities combine by CRT to
\[
a\equiv B_*h\pmod{L_E},\qquad
L_E=s\operatorname{lcm}(d_P,r_g,E_U,E_V).
\]
Compatibility comes from the coefficient difference \(b^2-c^2\) being a multiple of \(s\) times the common edge divisor; the latter divides \(g\mid c-b\).

The dual linear conditions also combine, this time into \(a\equiv C_*h\bmod r_D\), because their \(\lambda_j\) are units and the assigned dual witnesses are pairwise coprime. In any nonempty actual sector \(h\) is a unit modulo \(r_D\). Hence the two coefficient residues themselves agree modulo \(\gcd(L_E,r_D)\), and their CRT combination is a single homogeneous relation \(a\equiv D_*h\bmod L\), with
\[
 L=\operatorname{lcm}(L_E,r_D)\gg sW_2.
\]
For the index estimate, at a prime where the primal-plus-gap exponent is at least the dual exponent, \(d_P,r_g\) supply that exponent up to the fixed primal split loss. Otherwise the dual split lcm supplies \(e_D-\min(e_1,e_2)\) and the dual congruence supplies \(e_D\). The only loss after incorporating \(s\) is at most \(\min(v_p(s),\min(e_1,e_2))\), bounded in product by two. This proves the displayed lower bound including prime powers.

Now add \(h b\equiv2\bmod r_G\), with \(b\) a unit. Since there is a single relation \(a\equiv D_* h\bmod L\), this adds an exact factor \(r_G\) to the affine index, even if \(r_G\) shares factors with \(L\). The parameterization is \(h=h_*+r_Gj\), \(a=D_*h+Li\). Thus the index is \(Lr_G\gg CW_2r_G\).

For fixed \(b,c\), count actual points in the affine coset by \(X^\varepsilon(1+AH/(CW_2r_G))\). The actual rank-one justification is as follows. If actual differences span rank two, scaled lattice counting applies. Otherwise take primitive integer direction \((r,w)\) and constant \(J=rh-wa\). For \(r\ne0\), \(a\mid hq_0-s\) implies \(a\mid q_0J-rs\ne0\), since \(\gcd(q_0,s)=1\) and \(0<|r|\ll A\ll q_0\); this gives divisor-many \(a,h\). For \(r=0\), fixed \(a\) gives a unique residue for \(h\bmod a^2s\) by the original congruence and \(\gcd(Q,a^2s)=1\), so \(H\ll a^2s\) gives \(O(1)\) values.

### 4. Dyadic estimate and high-product pruning

Dyadically localize the displayed witness parameters, including \(W_1,W_2,r_G,q,z_{\rm proper}\). The number of possible witness tuples is at most \(O(W_1X^\varepsilon)\): choose their common lcm \(W_1\) and the individual divisors of it, with fixed family sizes. The splits, allocation choices, and \(q\mid r_D\) contribute only divisor losses. Use (1), the second lattice estimate, \(N_b,N_c\ge q\), \(q\ll C\), and \(W_1\le W_2r_G\). The resulting bound is
\[
\ll_\varepsilon X^\varepsilon\left(CW_1+BC+AH+
     \frac{ABH}{W_2r_Gqz_{\rm proper}}\right).
\tag{2}
\]
Because \(r_P\) is coprime to \(r_g\),
\[
W_2qz_{\rm proper}
=\frac{r_P\operatorname{lcm}(r_g,r_D)}{z_{\rm proper}z_{\rm sum}}
      qz_{\rm proper}
\ge r_P\operatorname{lcm}(r_g,r_D).
\]
Thus the last denominator in (2) is at least the effective quantity \(r_Pr_G\operatorname{lcm}(r_g,r_D)\).

To ensure a useful cap on \(W_1\), first remove sectors where any individual component of the theorem's effective quantity exceeds \(T^{3+\delta_0}\) for a small fixed \(\delta_0>0\), using the already established individual primal, dual and gap-gcd restricted estimates. They are power sparse. For the remaining high effective quantity, select a subset of its components until their effective quantity first exceeds \(T^{3+\delta'}\), where \(0<\delta'<\delta\) and \(\delta'+\delta_0<1\). The quantity is monotone under adding components, and increases by at most the value of the newly added component, even inside the lcm. Hence its overshoot is at most \(T^{6+\delta'+\delta_0}\). The bounded-overlap assignment in section 1 loses only fixed constants, so the assigned quantity remains \(\gg T^{3+\delta'}\), and \(W_1\) is at most that quantity and therefore \(O(T^{6+\delta'+\delta_0})\). The terms of (2) are now bounded, apart from \(X^\varepsilon\), by \(T^{11+\delta'+\delta_0}\), \(T^{10}\), \(T^{10}\), and \(T^{12-\delta'}\). All have strict power savings. Summing the logarithmically many dyadic ranges proves the theorem.

No claim has been made about the surviving generic region or the global exponent. In particular, this theorem does not replace the least common multiple between the first-edge gcd and dual norm group by a product.
