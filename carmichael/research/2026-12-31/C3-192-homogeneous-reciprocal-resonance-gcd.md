# Homogeneous reciprocal resonance and a large pair-gcd sector in the direct near-Korselt transfer

Research note, 31 December 2026. Independently AI-audited; external human review pending. This is a direct divisor bound for arbitrary positive dual integer triples in the C3-187 near-Korselt formulation. It does not assume pairwise coprimality or primality. It handles the exact homogeneous harmonic resonance, and separately a sector with a large combined common/pair gcd. The generic nonzero residual is not controlled.

## 1. Normalization and exact resonance

Let a~A, b~B, c~C be positive integers in fixed dyadic boxes, k~K, and n'~kA. Write P=abc, Q=ab+bc+ca. We study weighted counts with weight 1/k over the integer labels. Here A is the smallest scale and B≈C in the relevant hard boxes; the exact resonance count below does not require this.

Let g=gcd(a,b,c) and (a0,b0,c0)=(a,b,c)/g, a primitive triple. Set
    x=gcd(b0,c0), y=gcd(c0,a0), z=gcd(a0,b0).
These three gcds are pairwise coprime, since a prime in any two would divide all three primitive coordinates. Thus there are positive integers u,v,w with
    a0=yz u, b0=xz v, c0=xy w.
The integers u,v,w are pairwise coprime by the defining pair gcds. Moreover gcd(u,x)=gcd(v,y)=gcd(w,z)=1 by primitivity of the original triple (for example, any prime dividing u,x would divide a0,b0,c0). No coprimality with the other factors is required.

Define R=zuv+xvw+ywu. Then
    Q=g² xyz R, P=g³(xyz)² uvw,
and gcd(R,uvw)=1: if p|u, then p does not divide x,v,w, so R≡xvw≠0 mod p. The other two cases are cyclic.

The exact homogeneous resonance kP=n'Q implies
    R | k g xyz.
Consequently, for fixed g,x,y,z,k there are X^epsilon possible R, by the divisor bound for integers of polynomial height. For fixed R and u, the exact positive factorization
    (x v+y u)(x w+z u)=x R+yz u²
gives divisor-many v,w. The two cyclic factorizations allow fixing whichever of u,v,w has the smallest upper box length. The value n'=kP/Q is then determined.

Divide g,x,y,z into dyadic ranges with fixed constants (only X^epsilon many ranges). The number of choices for these parameters in a range is O(g xyz), where the symbols now denote dyadic scales. The available positive integer choices for the smallest free coordinate are
    O(min(A/(g yz), B/(g xz), C/(g xy))).
No extra +1 is needed: if an occupied range has a free coordinate with scale less than a fixed positive constant then the box contains no positive integer; fixed factors in these upper bounds are harmless. Summing the k labels with weight 1/k costs O(1), since for every fixed k and the other labels the estimates above are uniform. Thus each dyadic block costs
    X^epsilon min(Ax, By, Cz).
The product of the three coordinate inequalities gives (xyz)² ≲ ABC/g³. Hence
    min(Ax, By, Cz) ≤ (ABC xyz)^(1/3) ≪ (ABC)^(1/2)/sqrt(g).
Summing dyadic blocks yields the unconditional weighted exact-resonance estimate
    M_0 ≪_epsilon X^epsilon sqrt(ABC).

In the balanced/anisotropic transfer B≈C≈A/λ, this is ≪X^epsilon A^(3/2)/λ, much smaller than the sufficient mixed near-count target W A³ K/(λ² N) on the relevant high-frequency hard dyads. In particular the resonance in this result is Δ0=0 (the uncorrected reciprocal carrier), not the original root-cone equality, and not an assertion about all softened residuals. Summing positive stationary contributions on this sector by their absolute magnitudes is harmless.

## 2. Nonzero residual with large combined gcd

Now take the softened residual e=kP−S−n'Q, S=a+b+c, with |e|≪W K B C/N, 1≤W≤N/K, A≲B≈C. Put
    L=kP−n'Q=S+e, L_* = B+W K B C/N.
Thus |L|≪L_*. The exact normalization above shows D=g²xyz divides L. If |L|=0 use section 1. Otherwise D≪L_*, and the integer ell=L/D has O(L_*/D) possibilities, with no +1 because ell is nonzero.

For fixed g,x,y,z,k,ell,u,v, the identity
    kg xyz u v w−n' R=ell
implies that R divides kg xyz z u² v²+ell(xv+yu), by eliminating w from R=(xv+yu)w+zuv. This sign in the resultant is immaterial for divisor counts, but the integer must be nonzero. Indeed the ratio of the absolute value of the ell term to the positive main term is
    ≪ L_*(A+B)/(k A² B²),
using u≈A/(g yz), v≈B/(g xz). Since A≲B≈C and W≤N/K gives L_*≪B², this ratio is O(B/(K A²)) on the occupied hard boxes and tends to zero by a fixed power. Hence R is determined up to divisor-many possibilities; each fixes w uniquely by its linear equation, then n' uniquely by the residual identity. The cyclic versions allow choosing the best two free coordinates (if one cyclic scale is much smaller, the same nonzero check can instead be made using the corresponding selected pair's lower bounds; for this statement the a,b pair suffices).

For the a,b pair, summing a dyadic block gives
    X^epsilon (gxyz) [AB/(g² xyz z)] [L_*/(g²xyz)]
      = X^epsilon AB L_*/(g³ xyz z),
again with the weighted k sum costing O(1). Thus, for any G≥1, restricting to g³ xyz z≥G gives after dyadic summation
    M_large(W) ≪_epsilon X^epsilon AB L_*/G
              ≪_epsilon X^epsilon [AB²+W A B² C K/N]/G.
Dividing by the sufficient target W ABC K/N yields a ratio bounded by
    X^epsilon [B N/(W C K)+B]/G
              ≪ X^epsilon (N/K+B)/G.
For every fixed η>0, the sector g³ xyz z≥X^η(N/K+B) therefore has a strict power saving relative to the sufficient target, after choosing epsilon smaller than η. Exact L=0 is separately covered by section 1. The cyclic a,c pair yields the analogous cutoff with y in place of z when useful; B≈C ensures the same nonzero check.

In particular, when D exceeds a sufficiently large constant times L_*, the nonzero residual is impossible and section 1 covers the entire sector. The generic small-gcd triples may have g=x=y=z=1, and none of these arguments gives an appropriate bound on that complement. This is a sector deletion, not a proof of the near-Korselt count or a global Carmichael exponent improvement.


Independent audit: PASS for both exact resonance and large combined gcd counting after correcting the displayed nonvanishing ratio to O(B/(K A²)); this is a fixed power saving in the stated hard ranges.
