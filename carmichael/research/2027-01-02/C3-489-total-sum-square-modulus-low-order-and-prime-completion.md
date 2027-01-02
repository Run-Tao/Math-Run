# Total-sum square-modulus target: rigorous all-gcd low-order bound and exact prime projective completion

2 Jan 2027. Derived from the universal Eisenstein lattice small-index dual; directly from normalized equations, no CM distribution input. The low-order sector is unconditional at the cap. The complementary high-order sector remains a signed sum, not a count theorem.

## 1. Exact chart and positive majorant

Let a,b,c positive pairwise coprime, S=a+b+c, J=abc, P=ab+ac+bc, h=ka−m. Then Jk=mP+S gives
 h P = (ka²+1)S−k a³ =: N,  P=S(a+b)−(a²+ab+b²).
Thus every actual row satisfies F=h P−N≡0 mod S². At the cap X=Z^99, a~A=Z^13,b~B=Z^15,c~C=Z^17,k~K=Z^5,h~H=Z^16 and S~C. Assume C≫B and 1≤K≪B,C and H≤C throughout the estimates below. Count this congruence positively on the stated dyadic box, retaining c=S−a−b>0, pairwise coprimality, and g=(P,S)|k (which follows automatically for actual rows). Other full constraints may be dropped. The heuristic zero-frequency scale on unit branch is C A B K H/C²=Z^32, but heuristic density is not the bound.

The divisor g obeys gcd(g,J)=1: p|g and p|a (or b,c) would imply P≡bc (or ac,ab) mod p a unit. Thus g|k from Jk=mP+S. Also g|R=a²+ab+b². For p^e|g, t=b a^-1 mod p^e is a root of t²+t+1. For p≠3 such roots (if any) are primitive 3rd roots in F_p, so p≡1 mod3, at most 2, and Hensel-simple because common zero of f and f′ forces p=3. For p=3 a unit root has t=1+3u and f=3(1+3u+3u²), valuation exactly 1, hence e≤1. By CRT b lies in ≤2^ω(g) residue classes mod g for each fixed a coprime to g. Since g≤const·K and K≪B,C, the number of S,a,b,k in a fixed g cohort is at most
 ≪_ε X^ε C A B K/g³.
Here S and k are multiples g, number O(C/g),O(K/g); a O(A); b O_ε(X^ε B/g). No independence of further masks is used. Likewise d=(P,S²)≤g², since min(v_p(P),2v_p(S))≤2 min(v_p(P),v_p(S)).

## 2. Unconditional all-gcd low-order additive characters

Use the complete additive delta modulo S², e_q(z)=exp(2πiz/q). For fixed S, frequencies ν mod S² are partitioned by their exact additive character order L=S²/gcd(ν,S²), L|S², including L=1 (ν=0). The order-L block, for a fixed tuple, is c_L(F)/S², with c_L the Ramanujan sum. The exact identity
 c_L(F)=Σ_{d|L, d|F} d μ(L/d)
follows by expanding the coprimality condition in the reduced residue sum. No positivity of an individual frequency is assumed.

For fixed S,a,b,k and any d|S², the equation P h≡N mod d is either unsolvable or one residue class mod d/gcd(P,d). In an h interval of length O(H), its number of solutions is at most O(1+H gcd(P,d)/d)≤O(1+H g²/d). This also bounds a sum with any nonnegative h-weight ≤1 supported there. Consequently the ABSOLUTE contribution of the sum over h for exact order L is
 ≤(1/S²) Σ_{d|L} d·O(1+H g²/d)
 ≪ τ(L)(L+H g²)/S².
This is for the entire exact-order sum, not absolute values of individual ν. All outer masks retained above are independent of h; alternatively simply enlarge the positive residue counts after Ramanujan expansion.

Sum over ALL L|S² with L≤S. The number of orders and divisor factors are ≪_ε X^ε (S polynomial height), so each fixed S,a,b,k contributes in absolute value at most
 ≪_ε X^ε (S+H g²)/S².
Now sum the cohort count in §1 and use S~C:
 |low-order contribution| ≪_ε X^ε A B K [Σ_{g≪K} g^-3 +(H/C)Σ_{g≪K} g^-1]
 ≪_ε X^ε A B K.
At the cap ABK=Z^33=X^(1/3), and H/C=Z^-1. This includes all gcds, all frequencies ν with S|ν (the first digit) and even any additional orders L≤S that divide S² but not S. In particular for S prime p, these are precisely ν multiples p, including zero. The result bounds a signed sector of the positive modular majorant: the remaining signed contribution with order L>S must still be upper bounded, so no count follows from this sector alone. For smooth weights the same proof works if uniformly bounded and supported in such dyadic h interval; no Fourier decay is needed here.

## 3. Prime S=p: exact primitive-frequency complete transform

Restrict to prime p>3 and unit P (automatic gcd(a,p)=1 since 0<a<p); enlarge positively by dropping unrelated masks such as pairwise coprimality and allowing all a,b,k,h independently with compact interval weights W_A,W_B,W_K,W_H, supported inside (0,p). At cap all these scales are <p. (c=p−a−b>0 is automatic at skew scale.) In this section inverses inside e_{p²} are modulo p², those inside e_p modulo p. Use exact variable t=b/a mod p², Q(t)=1+t+t², with Q unit. Since P=−a² Q+p a(1+t), its inverse expansion gives
 f := N/P ≡ k a/Q −p[k t²/Q²+ 1/(a² Q)] mod p².
The modular count is δ(h≡f). Expand with e_{p²}(ν(f−h)). Expand a,b weights by finite Fourier:
 W_A(a)=Σ_{u mod p²} Ẇ_A(u)e_{p²}(u a), Ẇ_A(u)=p^-2 Σ_a W_A(a)e_{p²}(−u a),
 and similarly b. The complete transform for fixed primitive ν and k unit is
 C(u,v;ν,k)=Σ_{a unit,t:Q unit mod p²} e_{p²}(a L(t)) e_p(−ν[k t²/Q²+a^-2/Q]),
 L(t)=u+v t+ν k/Q.
On splitting a=a0+p A1,t=t0+p T1 (low digits a0≠0,Q(t0)≠0), the two lift sums vanish unless
 L(t0)≡0, L′(t0)≡0 mod p,
 in which case they give p². This follows from first-order Taylor mod p², and the e_p factor is unchanged by the lifts. Equivalently t0 is a multiple root of (u+v t)Q+νk, degree ≤3, not the zero polynomial (ν k unit). It has at most one distinct multiple root in F_p. For each such t0 choose any lift (L/p mod p is lift-independent because L′≡0). Then
 C=p² e_p(−νk t0²/Q²) Σ_{a0≠0} e_p((L(t0)/p)a0−ν/(Q a0²)).
The Laurent phase in a0 has exponents {1,−2}, negative-pole coefficient nonzero. The standard characteristic-p nondegenerate one-dimensional torus bound gives ≤3√p for p>3, also when linear coefficient vanishes. For example Fu, "Twisted exponential sums", arXiv:math/0607164v2, Corollary 0.2, applies to hull of support plus origin, nondegenerate because each non-origin endpoint face is a nonconstant monomial with exponent unit mod p. The same bound applies to any additive linear twist of a nonzero inverse-square phase. Hence |C|≤3p^(5/2).

Stationary support in (u mod p,v mod p) for fixed ν,k lies on at most p pairs, parametrized by t with v=νk Q′/Q², u=−νk/Q−v t. For interval weights (or uniformly bounded variation weights of interval support), the normalized Fourier mass in each residue mod p is O(log p/p): use |Ẇ_A(u)|≪min(A/p²,1/(1+|u|)) for a least absolute rep, and sum u≡r mod p; A<p. Similarly B. Consequently the incomplete a,b sum at fixed primitive ν,k is O_ε(p^(3/2+ε)). This is a genuine local saving for AB~p^(28/17), but taking absolute values in other variables would yield a high-order bound ≫ endpoint scale (upper bound p^(3/2+ε)K per p after h Fourier mass, i.e. Z^47.5 summed over p~Z^17). No inference to aggregate cancellation.

## 4. Exact joint ν-lift and h transform (signed outer target)

Retain all signed weights. Start from high-order contribution p^-2 Σ_{u,v} Ẇ_A(u)Ẇ_B(v) Σ_{k,h} W_K(k)W_H(h) Σ_{ν unit} e_{p²}(−ν h) C(u,v;ν,k). On the stationary support, eliminate ν mod p. Each t in F_p satisfying Q≠0 and
 v Q+(u+v t)Q′=0 mod p
with G=(u+v t)Q mod p² and M=−G mod p nonzero has exactly the primitive ν low digit ν0=M/k. For (u,v) not both zero mod p this is a nonzero degree≤2 polynomial (p>3), so ≤2 t; the both-zero case has M=0 and is excluded. Choose any lift of t; G mod p² is independent of lift by the derivative condition.

Write ν=ν0+pℓ. The sum over ℓ of the lift phase with h detection is p if h≡k a0/Q mod p, and zero otherwise. Since h,k unit, one a0 is forced. For this a0 choose its lift a=h Q/k mod p²; then ν(k a/Q−h)≡0 mod p² exactly. The p² prefactor of C cancels p^-2, leaving the following exact high-order expression:
 H_p = p Σ_{u,v mod p²} Ẇ_A(u)Ẇ_B(v)
       Σ_{t: vQ+(u+vt)Q′=0, Q M≠0 mod p}
       Σ_{k,h} W_K(k)W_H(h)
       e_{p²}(G h/k) e_p(−M t²/Q²− M k/(h² Q³)).
No approximation, all Fourier coefficients and their signs retained. M in the final inverse-square phase is the same low digit as in the stationary conditions. Reciprocity e_{p²}(G h/k)=e_k(−G h/(p²)) e(G h/(k p²)), exact for coprime k,p, leaves arbitrary additive linear modulation in h. Completing h modulo p gives O(√p log p) per k, t,u,v by the same local Laurent bound and normalized Fourier l1. This only yields p^(3/2+ε)K after taking Fourier l1, identical in scale to §3. Thus *outer signed cancellation across u,v,t* (or another direct structural method) is still essential.

An exact diagnostic shows summing the high digits of u,v independently cannot be called additional density. Parametrize their low residues by t,M:
 u0=−M/Q−t M Q′/Q², v0=M Q′/Q² mod p, M unit.
For x=hQ/k mod p² and y=t x, summing Fourier lifts u≡u0:
 Σ_{u≡u0 mod p} Ẇ_A(u)e_{p²}(u x)
 =p^-1 Σ_{a≡x mod p} W_A(a)e_{p²}(u0(x−a)),
 and likewise b. Each sum has ≤1 a or b because the support lies in (0,p). If present write x−a=p U0,y−b=p V0. Then high-order expression is a p^-1 Σ_{M∈F_p*} e_p(M E) with
 E=(−1/Q−t Q′/Q²)U0+(Q′/Q²)V0−t²/Q²−k/(h²Q³).
Since x,y mod p determine a,b and t=b/a mod p, the first digit h≡ka/Q already holds. Taylor expansion of the leading function k a³/(a²+ab+b²) from (x,y) to (a,b), and the p-correction in §3, give exactly (f(a,b)−h)/p ≡ k E mod p. Therefore the M-sum is p−1 if the actual second-digit modular condition holds and −1 otherwise. The low-order contribution for that first-digit point is precisely 1/p. This recovers the original congruence, not an independent estimate. It pinpoints the remaining signed carry average.

At the cap K=p^(5/17), H=p^(16/17), A=p^(13/17), B=p^(15/17). The primitive-frequency formula is a possible small-modulus route distinct from moving-q energy, but no uniform signed outer mean at the required per-sum scale is proved. No assertion for composite high-order L>S is made; §2 covers all composite low orders.

Independent internal hostile audit passed Sections 1–4, including all-gcd stratification and the exact prime second-digit carry transform. The low-order bound is not a bound for high-order complement or the total positive count.
