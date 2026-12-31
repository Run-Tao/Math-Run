# Uniform obstruction for the present integral-factorial lower-set determinant family

Independently AI-cross-audited mathematical note, 31 December 2026. This is a rigorous limitation of one explicitly described proof architecture, not a limitation of all determinant methods or a lower bound for the actual number of Carmichael numbers.

## 1. Permitted shapes and exponent model

After fixing a,b and a horizontal interval of width T^v, take integer chart coordinates x and R, where Q=(a+b)c+ab and QR=alpha_N y+beta_N, alpha_N=a²b², y=k. Consider monomial lower-set regions of the form

    0 ≤ t=m/D ≤ 1,   0 ≤ i/D ≤ f(t),

where f is a nonnegative bounded measurable profile with the stated Riemann-sum asymptotics (in particular every fixed piecewise continuous trapezoid/profile used so far). It is not assumed monotone. Exclude measure-zero regions, and consider profiles for which the relevant factorial and diagonal-section exponent formulas apply. We will grant the best possible *slice-based* diagonal divisibility even if a slice is not contiguous; extra arithmetic divisibility unrelated to that slice argument is outside this obstruction.

Write

    c_x = (1/2) integral_0^1 f(t)^2 dt,
    M_1 = integral_0^1 t f(t) dt.

The universal factorial coefficient for the x coordinate is c_x. For the R coordinate, its contribution c_R is at most M_1: in a contiguous m-range starting at m0(i), the sum of relative degrees m−m0(i) is at most the sum of m. For noncontiguous ranges grant even the optimistic contiguous-section coefficient, which is still at most M_1. Write C=c_x+c_R>0, so c_x ≤ C ≤ c_x+M_1.

At primes dividing alpha_N, the known exact chart determinant divisibility is obtained by multiplying rows by Q^D, shifting x to Q at each fixed m (Q,a+b units there), and writing columns as Q^ell (alpha_N y+beta_N)^m, ell=D−m+i. In the scaled variables ell−1=i/D−t, define

    L(ell) = measure { t in [0,1] : -t ≤ ell ≤ f(t)−t }.

Grant the largest diagonal-slice coefficient supplied by shifting contiguous powers of (alpha_N y+beta_N):

    c_A ≤ (1/2) integral_R L(ell)^2 d ell.

For a contiguous range this is exactly the leading coefficient of the sum of 0,1,...,length−1 per slice. Using this upper bound makes the determinant method artificially *stronger*, so an obstruction with it is also an obstruction to its known weaker implementations.

In the balanced endpoint box X=T^21, a,b,c~T^3, m~T^4, k~T^1, R~T^7, alpha_N~T^12, the normalized archimedean determinant coefficient (in units D³ log T) is

    E_0(v) = v c_x + 7 M_1 − 12 c_A,   0≤v≤3.

The current factorial proof yields degree threshold r≥max(0,E_0(v)/C) in T exponents (strict margins only increase r). Its nonpersistent bound pays 2r; even pretending every persistent curve costs exponent zero, the full box bound is at best T^(9−v+2r). We will also allow the known one-coordinate initial refinement: its class cost/log-valuation ratio cannot beat 1/max(c_x,c_R), so after optimizing all such initial classes, the best idealized cost with zero persistent curve exponent is E_0(v)_+/max(c_x,c_R) (this is no larger than 2r). We prove a uniform obstruction even for this more generous cost.

## 2. A general integral inequality

For constants A>0, B, L>0, let

    F = A integral f² + B integral t f − L c_A.

Suppose A<L/2, F0=(A+B−L/2)/3≥0, s=(L−2A−B)/2≥0. We show

    F ≥ (F0 − s²/(4A)) lambda³,

where lambda=measure{t:f(t)>t}. Here and below all integrals without limits are on [0,1] unless over level variables.

Write f(t)=t+g(t)−h(t), g,h≥0 with disjoint supports, h≤t. Define G(v)=measure{g>v}, H(v)=measure{h>v}. On ell≥0 the diagonal length is G(ell); on ell=−v with 0≤v≤1, it equals 1−v−H(v) because h>v implies t>v. Consequently the granted c_A equals

    (1/2) integral_0^infty G(v)^2 dv
     + (1/2) integral_0^1 (1−v−H(v))² dv.

Taking this upper value gives a lower bound for F. At f=t, its value is F0. Since g,h have disjoint supports, the positive-g increment to F is

    (2A+B) integral t g + A integral g² − (L/2) integral G².

Layer cake and the elementary fact that among subsets of [0,1] of measure b the leftmost interval minimizes integral t give integral t g ≥ (1/2) integral G². Also integral g²=integral 2v G(v) dv. The increment is therefore at least

    integral_0^infty [2A v G(v) − s G(v)²] dv.

Here 0≤G(v)≤lambda. The integrand is concave in G, so its minimum over that interval occurs at G=0 or G=lambda. Integrate the negative option on 0≤v≤s lambda/(2A): the lower bound is −s² lambda³/(4A).

The negative-h increment is

    −(2A+B) integral t h + A integral h²
    + L integral (1−v)H(v) dv − (L/2) integral H(v)² dv.

For the coefficient choices used below, 2A+B>0. Replace h by its nondecreasing rearrangement h_up having the same level lengths H and occupying the rightmost possible set at every level. This maximizes integral t h, and does not change any other term. In addition h_up(t)≤t a.e.: H(v)≤1−v since h(t)≤t, and the quantile definition gives the asserted bound. Its support has length at most 1−lambda, so lies in [lambda,1]. Exact identities are

    integral (1−v)H(v) dv = integral (h_up−h_up²/2),
    integral H(v)² dv = 2 integral (1−t)h_up(t) dt.

The second follows by writing the left side as the double integral of min(h_up(t),h_up(t')) and using monotonicity on t<t'. Thus the h increment is at least

    integral [(L−2A−B)t h_up + (A−L/2) h_up²].

Since A−L/2<0, the quadratic in h_up is concave on [0,t], with endpoint values 0 and (L/2−A−B)t²=−3F0 t². Hence its minimum is −3F0 t². Integrating only over the support, which lies in [lambda,1], gives at least −F0(1−lambda³). Combining baseline, g, and h increments proves the stated inequality. This proof uses no continuity or monotonicity assumption on f.

## 3. Uniform endpoint gap

First apply the preceding inequality with L=12, A=39/40, B=139/20. Then

    F = E_0(2) − (c_x+M_1)/20,
    F0=77/120, s=31/20, F0−s²/(4A)=1/39>0.

Therefore E_0(2) ≥ (c_x+M_1)/20 ≥ C/20, uniformly in the shape (including limits in which support or sizes degenerate).

For the endpoint at v=3 we use two inequalities. E_0(3)=E_0(2)+c_x ≥ c_x+(c_x+M_1)/20. Also c_R≤M_1, and the general bound with L=12, A=59/40, B=119/20 gives

    F = E_0(3) − M_1 − (c_x+M_1)/20,
    F0=19/40, s=31/20,
    F0−s²/(4A)=19/40−961/2360>0.

Thus E_0(3) ≥ c_R+(c_x+M_1)/20. In particular, with Z=max(c_x,c_R), E_0(3)≥Z+C/20.

For completeness the stronger symmetric inequality 2E_0(3)≥(6/5)(c_x+M_1) follows from L=24,A=12/5,B=64/5: F0=16/15, s=16/5, F0−s²/(4A)=0. This also yields the obstruction directly for the cost 2r with no initial class.

Allow the optimized anisotropic initial classes, with cost at least E_0(v)_+/Z even when persistent costs vanish. For v≤2 set d=2−v. Since E_0(2)≥Z/20 and c_x≤Z, we have E_0(v)/Z≥1/20−d. Thus

    v−E_0(v)_+/Z ≤ 2−d−max(0,1/20−d) ≤ 2−1/20.

For v∈[2,3], E_0(v)>0; the objective v−E_0(v)/Z is affine in v. At v=2 and v=3, the preceding inequalities give at most 2−1/20, hence on the full interval as well. This is a uniform positive gap, independent of all profile parameters. Even granting no persistent curve cost, the factorial method cannot deliver exponent T^7 at this box.

## 4. Adjacent genuinely live region

The exact balanced endpoint is already handled by the elementary bound BM at its target equality. To make the obstruction relevant, perturb the exponents in T units:

    alpha=3−d, beta=gamma=3, mu=4+d/3, d=1/100.

Then alpha+beta+gamma+3mu=21, satisfying the product box condition. B1=beta+mu=7+d/3, B2=alpha−beta+2mu=8−d/3, U=2alpha+2mu/3=26/3−16d/9, V=alpha+(beta+gamma+2mu)/3=23/3−7d/9, all exceed 7. The sieve branches have F=gamma+mu=7+d/3 and E=alpha/2−3beta/2+5mu/2=7+d/3, so the box is genuinely live for the target X^(1/3)=T^7. Its horizontal count has exponent 9−d. The chart R has scale J=7−2d/3, and alpha_N scale 12−2d. Consequently

    E_d(v)=E_0(v)−(2d/3)M_1+2d c_A ≥ E_0(v)−(2d/3)M_1.

The inequalities proved above imply

    E_d(2) ≥ (1/20−2d/3)(c_x+M_1),
    E_d(3) ≥ Z+(1/20−2d/3)(c_x+M_1).

With d=1/100 the coefficient is 13/300. Repeating the affine argument gives uniform saving v−E_d(v)_+/Z≤2−13/300, even with idealized zero persistent cost and optimized initial classes. The full box exponent is therefore at least

    9−1/100−(2−13/300)=7+1/30

in T units, strictly larger than the desired T^7. This is an obstruction to certifying the required bound by the stipulated family of lower-set integral factorial determinants and current factor-refinement cost; it is not a lower count of actual Carmichael solutions and does not exclude a new valuation, a different monomial family, a different divisor count or arithmetic structure, superior factor tracing, or a different analytic method.

## 5. Concrete sufficient new endpoint lemma

By the elementary divisor estimate, N(A,B,C,M) ≪_epsilon BM X^epsilon. If B²≤AC, then BM≤(ABCM³)^(1/3)≤X^(1/3). For B²>AC, it suffices to prove the uniform average divisor incidence

    sum_{a~A,b~B,(a,b)=1} #{(k,c): 1≤k≪M/A, c~C,
        ((a+b)c+ab) | a²b² k+(a²+ab+b²)}
    ≪_epsilon BM (AC/B²)^(1/3) X^epsilon.

This alone yields BM(AC/B²)^(1/3)=M(ABC)^(1/3)≤X^(1/3). It is an exact arithmetic task, not an exponent-sequence assumption. Actual tuples are a subset. Moreover Q|a²b²k+beta_N forces Q coprime ab, hence c coprime ab, and U1=(a²b²k+beta_N)/Q satisfies U1≡−(a²k+1) mod a+b, so h=(U1+a²k+1)/(a+b) is integral and m=ak−h recovers the complete integer equation, subject to box and positivity. Equivalently this is a sparse modular-hyperbola incidence Q U1≡beta_N mod a²b² with Q in progression ab mod a+b, Q~BC, R=U1~A²BK/C, and product quotient k constrained by K=M/A. The lemma is still open; it pinpoints the imbalance saving required rather than claiming it.

## Finite arithmetic verification

The [Lean certificate of rational constants](C3UniformProfileConstants.lean) contains nine finite declarations, compiled under Lean 4.19.0 (exit 0). The integral rearrangement argument and the scope of the cost model are mathematical proofs, not formalized by those finite declarations.

## 6. Equivalent third-moment sufficient target

For an ordered box, fix \(a,k,b\bmod a\) and let \(n_\xi\) count the distinct occupied \(b\)-values in that cell (with at least one genuine normalized completion). For fixed \(a,b,k\) there are only divisor-many completions by the elementary positive resultant, so the full count differs from the number of occupied \(b\)'s by an \(X^\varepsilon\) factor. There are \(O(AM)\) cells, since \(a\sim A\), there are \(O(A)\) residues \(b\bmod a\), and \(k\ll M/A\). Hölder's inequality and the elementary estimate \(n\ll1+[n(n-1)(n-2)]^{1/3}\) give
\[
 N\ll_\varepsilon X^\varepsilon\left(AM+(AM)^{2/3}S_3^{1/3}\right),
 \qquad S_3=\sum_\xi n_\xi(n_\xi-1)(n_\xi-2).
\]
Therefore the single uniform averaged third factorial moment
\[
 S_3\ll_\varepsilon X^\varepsilon MBC/A
\]
would imply \(N\ll_\varepsilon X^\varepsilon M(ABC)^{1/3}\) (using \(A^2\le BC\)). For imbalance ratios \(r=B/A,\ s=C/B\), this asks for a factor \(r/s\) of saving over the trivial \(AMr^3\) when \(r>s\), rather than a superpolynomial or per-cell subpower bound. This precise join estimate is open; the known fixed low-digit-cell occupancy bound does not control it across differing \(s=b+c\) and high-digit data.
