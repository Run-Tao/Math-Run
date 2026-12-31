# C3-255 — Joint full-k shifted modular hyperbola

Structural identity only; no aggregate moment bound is claimed.

Let q=bc, s=b+c, with b,c positive, coprime, and distinct. Consider distinct positive a_i with gcd(a_i,q)=1 satisfying the m-only condition q | (a_i m_i+1)s+a_i. Suppose additionally that a_1,...,a_r,s are mutually coprime. This is a restricted case, not asserted to cover every retained tuple.

Put P=prod_i a_i, L=sP, c_i=L/a_i+L/s. Since gcd(q,L)=1, choose an integer t with qt=1+Ln. Then
m_i=n c_i−q z_i,   h_i=t(a_i+s)−a_i s z_i
for some integer z_i. The first identity is equivalent to the m-only congruence. The second follows by multiplying by q, and gives exactly q h_i=(a_i m_i+1)s+a_i. Positivity and required ranges are imposed separately.

The extra exact Korselt digit is k_i=(m_i+h_i)/a_i integral. Since L/s is divisible by a_i, this is equivalent to
n(L/a_i)+t s−q z_i=0 mod a_i,
or, after multiplying by a_i,
qt−1+a_i st−a_i q z_i=0 mod a_i².

Choose U,V modulo P by CRT:
U=s(L/a_i)^−1 mod a_i,
V=z_i(L/a_i)^−1 mod a_i.
The inverses exist by mutual coprimality. The quantity U depends only on the fixed labels a_i,s; V is linear in the z_i under CRT (an arbitrary fixed integer linear lifting can be used). Combining the preceding congruences and qt=1 mod s yields the exact equivalence
qt−1+L(Ut−Vq)=0 mod LP.
Indeed mod a_i² one has LU=a_i s and LV=a_i z_i; mod s both L terms vanish. The moduli s,a_i² are pairwise coprime and multiply to LP.

Since L²=s LP, the last congruence factors:
(q+LU)(t−LV)=1 mod LP.
Conversely, together with the m-only chart, this shifted inverse congruence gives every k_i integral. Changing CRT lifting U,V by multiples of P has no effect. Changing t by L j changes n by q j and z_i by c_i j; the resulting V changes by j mod a_i because c_i=L/a_i mod a_i. Therefore t−LV is unchanged modulo LP, and the factored equation is invariant. The actual sample remains q=b(s−b) with integer b, gcd(b,s)=1; omitting this condition is only a relaxation.

At balanced exponent A=B, s~B, r=3, P~B³, L~B⁴, and LP~B⁷. This is a larger common modulus than the m-only inverse chart. At fixed z vector and fixed labels, t=t_0+x in its allowed short interval, the polynomial
F=(b(s−b)+LU)(t_0+x−LV)−1
is congruent to zero modulo LP, with monic up to sign leading monomial x b². However, fixing labels a_i,s or z one at a time does not prove a saving in their aggregate. A new joint count is required. No such claim is made.

## Overlapping labels: a large necessary common modulus

The mutual coprimality assumption can be removed for a necessary congruence with a still-large modulus. Keep gcd(q,L)=1, now with P_0=lcm(a_1,...,a_r) and L=lcm(P_0,s). The same m_i,h_i chart holds, and the exact high digit for each label is
c_i n+s t−q z_i=0 mod a_i.
For each prime p^e exactly dividing P_0, choose one index i attaining e=v_p(a_i), using a fixed deterministic tie rule. Let d_p=min(e,v_p(c_i)). As v_p(L)=max(e,v_p(s)), if e differs from v_p(s), exactly one of L/a_i and L/s is a p-unit and the other is divisible by p. Hence d_p>0 is possible only when v_p(s)=e. In particular p^d_p divides s, and the actual high-digit congruence then also implies p^d_p divides z_i (because q is a p-unit).

Ignore primes with d_p=e after retaining this necessary divisibility. For each other prime define CRT residues modulo p^(e-d_p):
U=(s/p^d_p)(c_i/p^d_p)^−1,
V=(z_i/p^d_p)(c_i/p^d_p)^−1.
The inverses exist by definition of d_p. Define G=prod p^d_p and P=P_0/G. These residue equations are precisely the selected p-primary high-digit conditions after division by p^d_p. CRT combines them as n+U t−V q=0 mod P. Since n=(qt−1)/L and P divides L, this again gives
(q+LU)(t−LV)=1 mod LP.

The selected conditions are necessary for all actual tuples; this is not sufficient for the remaining unselected p-primary conditions of other labels. In the mutually coprime case it reduces to the exact equivalence above. U is fixed by the a_i,s labels and the deterministic tie rule; V is an integer linear function of the divided z_i coordinates on their necessary sublattice. Changing t to t+L j and z_i to z_i+c_i j changes V to V+j mod P, so the factored relation remains invariant.

Crucially, G divides gcd(P_0,s). Thus P=P_0/G>=P_0/gcd(P_0,s)=L/s, and LP>=L²/s. At balanced B-scale, every residual high triple L>B^(8/3) has LP>B^(13/3), even with overlapping labels. This is a large exact necessary shifted-inverse modulus for the genuinely high-lcm residual. No aggregate moment bound is implied.

**Internal review:** both the mutually coprime exact equivalence and the overlapping-label necessary enlarged modulus passed independent arithmetic audit and coordinating review. No human peer review. No aggregate saving, endpoint proof, or equivalence of the selected overlapping conditions with all high digits is claimed.
