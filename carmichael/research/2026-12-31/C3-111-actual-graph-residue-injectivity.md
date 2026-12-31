# C3-111: Actual graph residue injectivity

**Status:** independently AI-reviewed local counting lemma, 2026-12-31. Not a new global exponent; no external human review. This note is separate from PRs #7–9, which remain unmerged.

## Statement

At the critical wing X=T^35, retain primitive actual solutions of the complete Korselt equations with a≈T^4, b,c≈T^5, h≈T^6, k≈T^3 and (a,bc)=1. Fix a. Form the bipartite graph on physical b and c values, joining b,c whenever an actual solution exists. There is a set of O_epsilon(T^(7+epsilon)) actual tuples per a whose removal makes the projection of each b-neighbourhood to c mod a injective, and symmetrically makes each c-neighbourhood injective modulo a. Thus the total deleted tuples cost O_epsilon(T^(11+epsilon)). This result applies to composite a as well as prime a, without removing squareparts.

## Proof

The complete equation implies

    h ≡ f(b,c) = (b+c+a)/(bc+a(b+c))  (mod a²),
    f(b,c) ≡ b^(-1)+c^(-1)-a(b^(-2)+c^(-2)+(bc)^(-1)) (mod a²).

All inverses are of units modulo a or a² as required. For a fixed (a,b,c) the interval h≈T^6 has length <a² for sufficiently large T, so it contains at most one admissible h; the complete equation then fixes k. This justifies a simple graph. The argument below does not require knowledge of the primality of the underlying three factors.

Suppose the same b has two different neighbours c1,c2 with c2=c1+a u. Then 0<|u|≪T. The displayed expansion gives

    h2-h1 ≡ -a u c1^(-2) (mod a²).

Consequently h2-h1=a v with |v|≪T², and

    v c1² ≡ -u (mod a).

Since |u|<a and u≠0, v≠0. Since c1 is a unit, g=gcd(a,v)=gcd(a,u). Divide through by g; the remaining congruence for c1² is a unit square-root equation modulo a/g. It has at most 4·2^ω(a)=T^o(1) roots, including the 2-power case. Each residue class modulo a/g gives O(1+T^5 g/a)≪Tg physical c1 values. For a fixed divisor g|a, there are O(T/g) nonzero admissible u and O(T²/g) nonzero admissible v. This use of nonzero multiples avoids an additive 1. Summing gives

    # exceptional c vertices ≪_epsilon T^(4+epsilon) ∑_{g|a} 1/g ≪_epsilon T^(4+epsilon).

Every c appearing in such a collision is counted by this argument (interchange the two neighbours if necessary). For fixed a,k,c, the standard exact divisor projection from the complete equation, VQ=t c²+ac+a², bounds actual completions by T^epsilon; the positive nonzero right-hand side has polynomial height. Thus all tuples incident to exceptional c vertices cost at most T^(4+epsilon) T^3= T^(7+epsilon) per a. Repeat with b,c interchanged. Sum over O(T^4) choices of a. The constants in the exponent estimates retain a strict saving in a sufficiently small fixed neighbourhood of the critical scale.

## Scope and reproducibility

The proof uses actual short h and the complete divisor projection, not an artificial assignment of CRT bins, not relaxed E4, and not a hypothesis of random residues. It removes cross-neighbour collisions for congruence modulo a, including arbitrary composite a. Remaining edges may still have high degree and separated four-cycles: no bound below the current full-wing T^12 follows by injectivity alone. The next target is to use this deletion with both s=b+c moduli in a genuine incidence or moment estimate. Independent mathematical checks reproduced the congruence, unit square-root bound, composite gcd splitting and divisor projection. No Lean formalization of the analytic count is claimed.
