# C3-243 — Exact obstruction for the standard varying-modulus basepoint-jet determinant budget

This is a no-go for a specified archimedean-versus-divisibility budget, not a lower bound for a Carmichael count, and not an impossibility theorem for other determinant constructions or extra numerator divisibility.

## Setup

At the balanced hard scale, put (a,s\asymp T^3), (q\asymp T^6), (k\asymp T), and assume ((a,q)=(s,q)=1). For one fixed relaxed ((q,s)), actual high-digit integer points satisfy
$
Q_a=q+as\mid q^2 k+s^2-q.
$
Hence, over the localization `Z[1/(qs)]`, every point ((a,k)) reduces to the same rational basepoint
$
(a_*,k_*)=(-q/s,(q-s^2)/q^2)
$
modulo its own (Q_a), since ((Q_a,qs)=1). In a short (k)-block with center (k_0\asymp T), write (x=k-k_0), (|x|\ll T^\gamma) for (0\le\gamma\le1); the basepoint has (|a_*|\asymp T^3), (|x_*|\asymp T).

Let `Omega` be any finite downward-closed set of nonnegative integer exponent pairs ((p,j)) containing the entire jet triangle `J_r = {(u,v):u+v<r}` for integer (r\ge1). Put (N=|\Omega|), (K_r=r(r+1)/2), (n=N-K_r). Form the square determinant of monomials (a^p x^j) on (n) actual points and the (K_r) binomial-normalized Taylor jet rows at the basepoint, indexed by ((u,v)\in J_r).

Translation of monomial columns by ((a_*,x_*)) has determinant 1 because of downward closure. The jet rows become coordinate vectors, and the high-degree actual-row entries are divisible by (Q_a^r) in the localization. Thus, after clearing denominators supported on primes dividing (qs), the integer determinant is divisible by `product Q_a^r`, of balanced exponent (6rn).

## Standard separate-maxima upper budget

Expanding along the jet rows, for each nonzero jet minor define its exponent sums (P=\sum p,V=\sum j), and let (P_{max},V_{max}) be their separate maxima. Let (U=\sum_{(u,v)\in J_r}u=\sum v).

The jet minor factors into (a_*^{P-U}x_*^{V-U}) times the determinant of `binom(p,u) binom(j,v)`. The common denominator can therefore be cleared by (s^{P_{max}-U}q^{2(V_{max}-U)}). With `a` scale (T^3), `x` scale (T^\gamma), and basepoint x scale (T), the ordinary column-height product has exponent (3\sum_\Omega p+\gamma\sum_\Omega j); the extra jet archimedean factor costs at most ((1-\gamma)(V_{max}-U)-3U-\gamma U), and denominator clearing costs (3(P_{max}-U)+12(V_{max}-U)). Thus the standard exponent budget after subtracting the known divisibility is
$
E=3\sum p+\gamma\sum j+3P_{max}+(13-\gamma)V_{max}-19U-6rn.
$
This formula ignores constants at fixed degree, as usual in a power-saving argument. Strict negativity of this budget would suffice for vanishing. We show it is impossible for every downward-closed monomial shape. The separate maxima are used exactly as in this standard upper bound; the argument does not assume the two maximizing minors coincide.

## Exact evaluation of each maximum

The jet-minor nonsingularity is precisely independence for the evaluation matrix of all polynomials of total degree (<r) on the selected exponent pairs ((p,j)). Binomial polynomial columns span that space. For each integer (p_0\ge1), the tail `Omega intersect {p>=p0}`, translated by ((p_0,0)), is still downward closed. The rank of evaluation of that polynomial space on this tail equals the number of its translated exponent pairs ((i,j)) with (i+j<r).

Indeed the falling-factorial Newton polynomials ((p-p_0)_i (j)_v), (i+v<r), supported outside that translated down-set vanish on every point. Those supported inside are linearly independent by evaluating on their own index pairs in a linear order extending coordinatewise order: the resulting triangular matrix has nonzero diagonal. This proves the rank formula without generic-position assumptions.

A maximum-(p)-weight basis can be chosen greedily by extending an independent set from each successive highest-(p) level. It saturates the rank of each tail. Since (p=\sum_{p_0\ge1}1_{p\ge p_0}), its weight is the sum of these tail ranks. Reversing the sum, an exponent pair ((p,j)) contributes for exactly `min(p,max(r-j,0))` integers (p_0). Therefore exactly
$
P_{max}=\sum_{(p,j)\in\Omega}\min(p,(r-j)_+),\qquad
V_{max}=\sum_{(p,j)\in\Omega}\min(j,(r-p)_+),
$
where (z_+=\max(z,0)). These equalities hold at finite degree. No asymptotic lattice-volume estimation is needed.

## Slice proof that the budget cannot be negative

The contributions of the jet triangle cancel the term (19U) exactly. Consequently
$
E=\sum_{(p,j)\in\Omega\setminus J_r}F(p,j),
quad F=3p+\gamma j+3\min(p,(r-j)_+)+(13-\gamma)\min(j,(r-p)_+)-6r.
$
By downward closure, the added points in any horizontal row form an initial interval starting at (p=\max(0,r-j)), or the row is empty.

For (0\le j\le r), write (p=r-j+x), (0\le x\le j). Then (F=7j-(10-\gamma)x). The cumulative partial sums of this decreasing sequence are concave, so are bounded below by the smaller endpoint among the empty sum and the full sum. The full sum through (p=r) is ((2+\gamma/2)j(j+1)\ge0). For an extension (p=r+t), (t\ge1), the summand is (3t-(3-\gamma)j). Its entire possible negative sum is bounded below by the negative triangular integral (-(3-\gamma)^2j^2/6) (the summand increases, so the discrete sum is no smaller than the integral). Thus the cumulative total beyond (p=r) is nonnegative, at least (j^2/2) if (j>0), because (0\le\gamma\le1). For (j=0), every added summand is directly nonnegative.

For (j>r), the row starts at (p=0). For (0\le p\le r), (F=(\gamma-10)p+\gamma j+(7-\gamma)r), again decreasing. Its full sum is `(r+1)[(4-gamma)r+2 gamma j]/2 >= 2r(r+1)`. Every initial partial sum is nonnegative by the same concavity argument. For (p=r+t), (t\ge1), the summand is (3t+\gamma j-3r). All possible negative additional terms have sum at least `-(max(3r-gamma j,0))^2/6 >= -1.5 r^2`. Thus every such row also contributes nonnegatively.

Summing over the rows proves (E\ge0) exactly for every finite downward-closed `Omega` containing the jet triangle and every (0\le\gamma\le1). In particular arbitrary cut-corner, nonrectangular or highly skewed down-sets cannot make the standard separate-denominator Taylor-jet estimate strictly negative even at the balanced boundary scale. The degenerate budget (E=0) is not a strict power margin.

The result is only an obstruction to the stated sufficient comparison based on separate denominator maxima and the (Q_a^r) row factors. A sharper determinant numerator analysis, extra local divisibility, a different basis not covered by this budget, or genuine aggregate pair arithmetic is not excluded. It proves neither (nor disproves) the relaxed high-digit second moment or the endpoint estimate.

**Review status:** independently derived finite rank and slice arguments, cross-checked by two AI research lanes and the coordinating reviewer. No human peer review. This is a restricted method obstruction; the global candidate exponent is unchanged.
