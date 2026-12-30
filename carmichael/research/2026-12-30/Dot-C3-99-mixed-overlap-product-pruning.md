# C3-99 — Mixed proper primal–dual norm divisors: overlapping products

**Status.** Unconditional restricted-sector theorem, independently reconstructed and cross-audited by AI mathematical reviewers. Unlike the mixed LCM criterion in C3-96, these arguments exploit overlaps of proper primal and dual gcds. This is not a count of the generic small-divisor sector.

Use the normalization and exact identities of [C3-95](Dot-C3-95-unified-joint-norm-divisor-lattices.md):
\[
s=b+c,\ Q=bc+as,\ t=1+a^2k,\ p_0=t-ah,\ h=ak-m,\quad
U_b=hb-p_0,\ U_c=hc-p_0,\ P=U_bU_c=p_0^2+ah.
\]
In particular \(sU_b=hb^2+a,\ sU_c=hc^2+a\), \((P,ah)=(P,p_0)=1\), and \(g=(U_b,U_c)\mid c-b\), \((g,s)\le2\). All tuples considered are actual, positive, pairwise-coprime normalized tuples.

A proper primal form is a fixed primitive form \(L=ub+vc\) with \(u+v\ne0,\ u-v\ne0\); axis forms \(b,c\) are allowed. A dual form is \(M=\lambda a+\mu h\) with fixed primitive coefficients \(\lambda\mu\ne0\). The excluded primal sum and gap forms require different estimates.

## 1. Common mixed gcd: lower threshold

Suppose \(r\mid(P,|L|,|M|)\), \(r\asymp R\). Since \((P,ah)=1\) and \(M\) is primitive, \(\lambda,\mu\) are units modulo \(r\).
Split \(r=r_Ur_V\) with \(r_U\mid U_b,r_V\mid U_c\). The edge equations and \(M\equiv0\bmod r\) give
\[
\lambda b^2\equiv\mu\bmod r_U,\qquad
\lambda c^2\equiv\mu\bmod r_V.
\]
The split overlap divides \((g,r)\mid |u+v|\), since \(r\mid L\), \(g\mid c-b\), and \((b,g)=1\). At every prime with both \(u,v\) units, the root with larger split exponent determines both coordinate residues modulo that prime power by the primal relation. If a prime divides \(u\), then \(v\) is a unit and \(L\equiv0\) forces \(c\) divisible by that prime. The dual unit-square-root condition on \(c\) forbids it in \(r_V\), so the entire exponent is in \(r_U\); its \(b\)-root determines \(c\) via \(v^{-1}\). The case of a prime dividing \(v\) is symmetric. This includes axis forms and the prime 2.
Consequently divisor-many paired classes modulo \(\operatorname{lcm}(r_U,r_V)\gg_{\mathcal L}r\) cover the \(b,c\) candidates. Here and below the subscript \(\mathcal L\) permits constants depending only on the fixed coefficients.

Also \((r,s)\mid |u-v|\) by \(L=(u-v)b+vs\) and \((b,s)=1\). At fixed \(b,c\), the baseline \(a+b^2h\equiv0\bmod s\) and dual condition \(M\equiv0\bmod r\) define a homogeneous lattice of index at least \(\operatorname{lcm}(s,r)\gg_{\mathcal L}sr\). Apply the actual affine-line lemma of C3-95 (which also applies to homogeneous cosets). The number per \(b,c\) is \(O_\varepsilon(X^\varepsilon(1+AH/(CR)))\).

Summing over \(O(R)\) witnesses, divisor-many splits and root classes, and using \(B\asymp C\), \(R\ll C\) at the critical wing, gives
\[
\boxed{N_{\mathrm{common}}(R)\ll_{\mathcal L,\varepsilon}X^\varepsilon
 R(1+B/R)(1+C/R)(1+AH/(CR))
 \ll_{\mathcal L,\varepsilon}X^\varepsilon(BC/R+ABH/R^2).}
\]
At \(A=T^4,B=C=T^5,H=T^6\), the right side is \(T^{10+\varepsilon}/R+T^{15+\varepsilon}/R^2\) after relabeling \(\varepsilon\); it saves a fixed power for \(R\ge T^{3/2+\delta}\) for every fixed \(\delta>0\). This is a smaller threshold than the separate norm-divisor criteria.

## 2. Proper primal and dual families: full product

Take a fixed finite family of pairwise nonproportional proper primal forms \(L_i\) and a fixed finite family of pairwise nonproportional dual forms \(M_j\).
Within each type, pairwise gcd overlaps of witnesses divide fixed nonzero coefficient determinants, by primitive \(b,c\) or unit \(a,h\) modulo \(P\). Assign maximum prime powers to one form **within each family** separately. The resulting primal witnesses and dual witnesses are pairwise coprime within their own family, and we put \(r_P,r_D\) for their respective products. These products are comparable, up to fixed constants, to the original witness products. Cross-family overlap is allowed. Put \(z=(r_P,r_D)\), \(W=r_Pr_D/z\), \(q_0=(r_D,s)\).

In this notation the following estimate counts all actual tuples with those dyadic witness products \(R_P,R_D,Z\), where \(Z\) is the scale of \(z\) and \(W\asymp R_PR_D/Z\):
\[
\boxed{N\ll_{\mathcal L,\varepsilon}X^\varepsilon
  \left(CW+BC/Z+AH+\frac{ABH}{R_PR_D}\right).}
\tag{1}
\]

### First lattice: overlap gives additional coordinate classes

Split the dual witnesses between \(U_b,U_c\) as in [C3-96](Dot-C3-96-dual-and-mixed-lcm-pruning.md). Since they are disjoint within their family, the product of the two aggregate edge moduli is \(r_D\).
The quadratic-root and sum-extension argument forces (divisor-many) paired coordinate classes modulo
\(M_b,M_c\mid r_D\), with \(M_b,M_c\ge q_0\) and \(M_bM_c\ge r_D q_0/2\).
The overlap at the prime 2 costs at most a fixed factor because \((g,s)\le2\).

At a shared prime, let \(e_P,e_D\) be the exponents in \(r_P,r_D\), \(h_*=\min(e_P,e_D)\) the exponent in \(z\), and let \(e_1,e_2\) be the exponents of the dual split (\(e_D=e_1+e_2\)). The prime corresponds to one primal form \(u b+v c\).
Set \(e=\min(e_1,e_2)\), \(e_*=\min(e,h_*)\le v_p(u+v)\), since the split overlap belongs to \(g\) and the primal witness.
When both coefficients are units, the root with exponent \(E=e_D-e\) propagates to the other coordinate via the primal relation up to \(d=\min(e_P,E)\ge h_*-e_*\). The sum of the two coordinate exponents is therefore at least \(e_D+\max(0,d-e)\ge e_D+h_*-2e_*\). If one coefficient is not a unit, the entire dual exponent is on the other root edge, as in Section 1, and propagation supplies the full \(h_*\) gain.
The existing \(q_0\)-extension has sum of exponents at least \(e_D+v_p(q_0)-v_p(2)\). Also
\(\min(h_*,v_p(q_0))=v_p((z,s))\le v_p(u-v)\).
Taking the maximum of these two lower bounds gives coordinate moduli \(N_b,N_c\) extending \(M_b,M_c\), each dividing \(r_D\), with
\[
N_bN_c\gg_{\mathcal L} r_D q_0 z.
\]
All losses are fixed constants: the local exponent losses above sum into prime exponents of \(2\prod_i|u_i+v_i|^2|u_i-v_i|\). Incompatibility only deletes a candidate.

Now impose the primal congruences individually on these coordinate classes. A primal congruence \(u_i b+v_i c\equiv0\bmod r_i\) has index
\(r_i/(r_i,u_i N_b,v_i N_c)\) on the coordinate difference lattice, at least \(r_i/(r_i,r_D)\), by primitivity and \(N_b,N_c\mid r_D\). The indices are pairwise coprime within the primal family, so their intersection has index at least \(r_P/z\). Thus the first affine lattice has total index \(\gg_{\mathcal L}r_P r_D q_0\).
If its points have two independent differences in the scaled box, Minkowski gives the ordinary area bound; if they are collinear, their coordinate step is a multiple of \(N_b,N_c\) in each coordinate, so the longer rank-one contribution is at most \(1+B/N_b+C/N_c\).
The first count is therefore
\[
O_{\mathcal L,\varepsilon}\!\left(X^\varepsilon
     (1+B/N_b+C/N_c+BC/(R_P R_D q_0))\right).
\]

### Second lattice and witness sum

Split the primal witnesses between \(U_b,U_c\) and impose their edge congruences. As in C3-95, compatibility follows from the actual gap divisor \(g\mid c-b\); their combined modulus is \(L_P=s\,d_P\) with \(d_P\mid r_P,\ d_P\gg_{\mathcal L}r_P\) (internal split overlap divides the fixed \(|u_i+v_i|\)).
The dual linear congruences have combined index \(r_D\), as their assigned moduli are coprime. The intersection index is at least
\[
\operatorname{lcm}(L_P,r_D)\gg_{\mathcal L}
       \frac{s r_P r_D}{q_0 z}\asymp_{\mathcal L}\frac{CW}{q_0}.
\]
Here \((L_P,r_D)\mid q_0 z\) by \(d_P\mid r_P\). Apply the actual affine lemma, giving the second count \(O_{\mathcal L,\varepsilon}(X^\varepsilon(1+AH q_0/(CW)))\).

For fixed dyadic scales the number of group-product pairs with gcd of scale \(Z\) is \(O(R_PR_D/Z)=O(W)\): sum over \(z\asymp Z\), counting positive multiples of \(z\) in each of the two ranges. Allocations of a fixed group-product into a fixed number of assigned witnesses and their splits are divisor-many. Multiply the first and second bounds and the witness factor \(W\), using \(N_b,N_c\ge q_0\), \(B\ll C\), \(q_0\ll C\), to obtain (1).

## 3. Strict sector and limits

At the critical wing first remove the tuples whose primal-family or dual-family full product independently reaches \(T^{3+\delta_0}\), for fixed \(0<\delta_0<1/2\), by C3-95 and C3-96. The remaining group products obey \(R_P R_D\ll T^{6+2\delta_0}\), up to a fixed constant, and \(CW\ll T^{11+2\delta_0}\), strictly smaller than \(T^{12}\).
If the original product of all the proper primal and dual gcds is at least \(T^{3+\delta}\), the within-family assignments preserve this size up to fixed constants. Hence \(ABH/(R_PR_D)\ll_{\mathcal L}T^{12-\delta}\); the other two terms in (1) are at most \(T^{10}\). This gives strict deletion of the high **full product** for these fixed proper families. Unlike mixed LCM pruning, no disjointness is required across the two types.

This overlapping-product theorem excludes the primal sum and gap forms and does not claim the same product with \(g\) or the auxiliary \(G\). Such components may still be used in the reviewed LCM theorem C3-96. All new savings remain restricted; generic small joint norm divisors and the cross-cell energy problem are unresolved.
