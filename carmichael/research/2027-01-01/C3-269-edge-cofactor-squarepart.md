# C3-269 — Stronger medium-square-divisor deletion for the actual edge cofactors

January 1, 2027. Restricted aggregate theorem, not an improved global C3(X) exponent. Coordinating check passed; independent review passed. All label heights are polynomial in X and constants depend on fixed dyadic aspect bounds.

Let a~A, b,c~B comparable, m~M, k~K with AK≈M, ρ=A/B≤1, and assume the exact symmetric equation
    k a b c = m(ab+ac+bc)+a+b+c.
For any two different labels x,y with third z, put
    p_xy=kxy−m(x+y)−1=(mxy+x+y)/z>0,
    Q=xy+xz+yz>0,
    F(x)=(m²+k)x²+m x+1.
We already know p_xy divides F(x). The new anchor identity is
    Q p_xy = kx²y²+x²+xy+y² = G_{x,k}(y).
Proof: multiply p_xy by Q and substitute mQ=kxyz−(x+y+z), cancelling terms containing z. For fixed positive x,y,k, the positive Q is a divisor of the positive polynomial-height integer G. Every choice Q recovers z=(Q−xy)/(x+y), then m=(kxyz−x−y−z)/Q, so there are only X^ε actual completions.

## Averaged root compression in the short opposite label

Use any dyadic pair x~L, y~Y, k~K, and restrict to samples for which r² divides p_xy for some integer R≤r≤U of polynomial height. Necessarily gcd(x,r)=1 (p_xy|F(x), F(x)≡1 mod x) and r² divides G_{x,k}(y). At each p^e exactly dividing r:
- For p=2 or p dividing 1+kx², the derivative of G with respect to y is 2(1+kx²)y+x, a p-unit. Hence at most two residue classes modulo p lift uniquely to p^(2e).
- Otherwise p is odd and the quadratic leading coefficient is a unit. Completing the square gives discriminant −x²(4kx²+3). Since x is a p-unit, if v_p(4kx²+3)≥2e one class modulo p^e suffices. If the valuation is 2j<2e there are at most two classes modulo p^(2e−j); odd valuation below 2e yields no roots.

Thus for fixed x,k,r the allowed y occupy at most 2^ω(r) residue classes modulo r²/ℓ, with ℓ odd, ℓ|r and ℓ²|4kx²+3. The number of y~Y is ≪X^ε(1+Y ℓ/r²). This is the same discriminant compression as in the separately reviewed symmetric F(t) bound; it now counts a label Y rather than the much longer m interval.

For odd l, define N_l=#{(x,k): x~L,k~K,gcd(x,l)=1,l²|4kx²+3}. Fix k. At p≠3 dividing l, k must be a p-unit and there are at most two simple unit roots for x modulo p^(2v_p(l)). At p=3 dividing l, the unit condition on x and divisibility modulo 9 force v_3(k)=1; divide by 3, leaving at most two simple roots modulo 3^(2v_3(l)−1), with constant factor 3 upon lifting to full modulus. Thus
    N_l ≪ X^ε K(1+L/l²).
Summing the compression term over r,x,k gives
    Y Σ_{R≤r≤U} r^(−2) Σ_{odd l|r} l N_l
       ≪ X^ε [YK+Y L K/R],
using σ(r)/r² summed to U ≪1+log U and ∑_{r≥R}τ(r)/r²≪X^ε/R. The +1 part of the root count gives LKU. Since each fixed x,y,k admits divisor-many actual completions, the unconditional aggregate is
    # {actual samples with some R≤r≤U, r²|p_xy}
       ≪ X^ε [L K U + L Y K/R + Y K].
No primality assumption on r, squarefree coefficient, or independence enters.

## End-point choices and actual residual squarepart structure

The desired hard-box cost is M Bρ^(1/3)=A K Bρ^(1/3).

For either small-large edge p_ab or p_ac choose x~A, y~B:
    R=max(1,ρ^(-1/3)),
    U=Bρ^(1/3).
The two main terms meet exactly the endpoint budget, and BK is harmless if Aρ^(1/3)≥1 (true in the considered hard boxes). For the large-large edge p_bc choose L=Y=B:
    R=max(1,ρ^(-4/3)),
    U=Aρ^(1/3)=Bρ^(4/3).
The two main terms again meet the target, and BK is harmless under the same size condition. The claimed cuts are vacuous if R>U. These R thresholds are considerably smaller than the previous F-label squarepart cutoffs.

If an edge factor p_xy survives the appropriate medium-square-divisor cut and U≥R², its square part t (largest t with t²|p_xy) is t=t0·prod_{p>U} p^{e_p} with t0<R. Indeed all primes ≤U occurring in the square part must be <R, and multiplying these with repetition from 1 cannot cross R without producing a divisor <R²≤U. In the historical T35 box, p_ab,p_ac≈AM=T^11 and U=T^(14/3), so sqrt(p_ab)≈T^(11/2)<U² by a power margin. For p_bc≈M B²/A=T^13 and U=T^(11/3), sqrt(p_bc)≈T^(13/2)<U², too. In adjacent ray A=T^(3−δ), B=T³, M=T^(4+δ/3) with 0≤δ≤1/10, the same strict inequalities hold. Thus each edge square part is either t<R, or t=t0 p with t0<R and one prime p>U (occurring once in the square part). The inequalities must be rechecked in other boxes.

A giant prime p with p²|p_xy cannot also have p²|p_xz: their gcd divides |y−z|≪B, proved in the independently reviewed joint-overlap note, whereas p>U and U²≫B on these boxes. In the adjacent δ≤1/10 range the separately established small sf(F(t)) cuts moreover rule out two *different* incident giant-square edges: for F(a), if both adjacent edge squareparts contain their large primes, sf(F(a))≲J²ρ^(−4/3)≲Bρ^(1/3) (J=AM/B²); for F(b), F(c) even using the smaller U=Aρ^(1/3) for both gives sf≲K²ρ^(−10/3)≲Bρ^(4/3) by K²≤Bρ^(14/3), which holds for δ≤3/22. Hence in the adjacent ray the giant-square edges form a matching; with three labels, at most one giant-square edge survives. In the historical ray the small-a incident pair is excluded but the analogous large label comparison need not hold, so no all-three matching claim there.

## Remaining gap

The generic cofactor pattern with tiny squareparts has very large squarefree kernels; no estimate here controls its total number. In the one-giant-square sector p²|p_ab, p>U, the quotient is ≲AM/U²≈Jρ^(−2/3). If x,y units mod p, the congruence
    k≡−(x^(−2)+x^(−1)y^(−1)+y^(−2)) mod p²
is another expression of G=0, with small k and actual Q divisor completion. Summing p merely by interval length costs too much. No such inverse-square average or global exponent proof is asserted. The norm and congruence arguments are purely upper-bound counting with given labels; they do not compute unknown factors or attack arbitrary composite moduli.

**Independent review:** Review14 independently checked the root compression and exact averaged edge bounds; energy independently checked the full proof including the dyadic residual squarepart classification, adjacent matching and historical limitations. Coordinating review passed. No human peer review or global exponent change.
