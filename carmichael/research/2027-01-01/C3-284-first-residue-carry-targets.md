# Two exact first-residue carry targets

1 January 2027. Exact conditional reductions and scale checks only. No aggregate estimate for the complementary branch or carry energy is proved here, and no new global exponent is asserted.

## 1. Simpler fixed-(a,s) representation and direct branch window

Take positive pairwise coprime a,b,c in a dyadic comparable box a~A≤O(B), b,c~B, q=bc~Q=B², s=b+c~B, d=q+a s. Put M~AK, ρ=A/B and H*=Bρ^(1/3), so the desired hard-box total is M H*. Actual labels have a unique first residue m0 modulo a q satisfying
    d m0+a+s≡0 mod a q.
The modulus d is a unit modulo a q: modulo a it is q, modulo b it is a c, and modulo c it is a b. Also d is a unit modulo a² s (gcd(d,a s)=1 from pairwise coprimality of labels and gcd(b+c,bc)=1). Define the canonical residue h0 by
    h0≡(a+s) inv_{a² s}(d) mod a² s,  0≤h0<a² s.
Indeed the full-k equation says h=ak−m and
    h d=(1+a²k)s+a,   h q=(a m+1)s+a.
For each m residue class modulo a q the latter identity shifts h by a² s upon adding a q to m, and in the first residue class h is integral and satisfies the former identity. Conversely if h≡h0 then h q−a−s is divisible by a s, since d≡q mod a s; the resulting m=(h q−a−s)/(a s) is integral and k=(h+m)/a is integral by h d−a−s divisible by a² s. Equivalently the phase
    θ=m0/(a q)≡h0/(a² s)−(a+s)/(a² s q) mod1.
This is an exact alternative to the inverse-square reciprocity chart; it does not assume gcd(a,s)=1.

Write h0=u+s n, 0≤u<s and 0≤n<a². Since q≡−b² mod s and h0 q≡a mod s,
    y=inv_s(b²),   u=−a y+s v,   v=ceil(a y/s).
Use 1≤y<s in these growing boxes. In particular 0≤u<s and 1≤v≤a+1. Put
    z=(y q+1)/s,
which is an integer because q y≡−1 mod s, and equals inv_q(s) in the canonical range (1≤z<q): z s=y q+1 and y<s. Then
    j=(u d−a)/s=v d−a z−a² y
is integral. The defining congruence of h0 gives n d+j≡1 mod a². Thus the exact carried residue satisfies
    r=n+v ≡ (1+a z) inv_{a²}(q+a s)   mod a².            (1)
Equation (1) may be used for any row b,c and a in the prescribed pairwise coprime graph, not only for an already small first residue.

A true short-window incidence has 0<m~M≪q, hence ||θ||≪M/(A Q). In the hard boxes M≪Q, so this is much smaller than 1/A. More generally any label in the signed branch ||θ||≪1/A has signed n modulo a² of size O(A), because θ=(n+u/s)/a²−(a+s)/(a² s q) and 0≤u/s<1. The shift v≤a+1 is itself O(A), so the signed representative of r in (1) is O(A). Therefore counting the labels with
    || (1+a z) inv_{a²}(q+a s) /a² || ≪1/A             (2)
at cost ≪X^ε M H* would suffice directly for the endpoint box count, even without the original sharper short-window criterion. The count is over actual b,c factor pairs of q; dropping that shape may be materially weaker. No such count is proved here. A positive two-kernel product argument with a folded m-only factor gives no advantage over a direct bound for the branch (the true window is contained in the branch), and is deliberately omitted.

## 2. Full carried-bin energy as a sufficient averaged Fourier estimate

For fixed a let C_a(n) count all actual pairwise coprime labels b,c in the dyadic box with the carried residue n just defined modulo a². Define
    E_a=Σ_{n mod a²} C_a(n)^2.
These counts concern all labels in the Fourier phase, not merely the actual short-window ones.

For two labels with carries n,n′, their phase difference is
    θ−θ′≡(n−n′+u/s−u′/s′−(a+s)/(s q)+(a+s′)/(s′q′))/a² mod1.
The variable correction to n−n′ lies in a bounded interval (indeed u/s−u′/s′∈(−1,1) and the ordinary rational correction is O(1/Q)). Let d_circ denote the least nonnegative integer distance of n−n′ to 0 on the circle modulo a². For d_circ≥3 the phase distance to an integer is bounded below by a uniform constant times d_circ/a². The cases d_circ≤2 are allowed by the trivial bound.

Put H=constant·AQ/M (an integer bandwidth rounded harmlessly), and W=max(1,a²/H). For the normalized rectangular average over h=1,…,H, the elementary geometric-series estimate thus gives
    |H^(−1) Σ_{h≤H} e(h(θ−θ′))|
       ≪ min(1, W/(1+d_circ)).
This holds uniformly in every pair of labels, including diagonal ones. In the hard boxes W≈J=AM/Q≥1, up to fixed constants; a constant-factor change in H leaves the same proof.

Let S_h(a) be the sum of e(hθ) over the actual b,c labels, and S_h=Σ_a S_h(a). At fixed a, expand the mean square and bound each pair by this kernel. For every signed shift d modulo a²,
    Σ_n C_a(n) C_a(n+d) ≤ E_a
by Cauchy-Schwarz and translation invariance on the circle. Since Σ_d min(1,W/(1+d_circ))≪W log(2a), the normalized mean square over h is ≪X^ε W E_a. Cauchy-Schwarz first over a, then over positive h, gives
    H^(−1) Σ_{h≤H}|S_h|
       ≪ X^ε (A J Σ_a E_a)^(1/2).                    (3)
The zero Fourier mode of a standard height-one Fejér majorant at bandwidth H is O(AQ/H)=O(M). The nonzero coefficients have magnitude O(1/H) and are supported on |h|≤H (or a constant-factor variant). Negative h conjugate the corresponding positive sums. Hence the endpoint short-window estimate follows if
    Σ_a E_a ≪X^ε (M H*)²/(A J)
                ≍ X^ε M B² ρ^(−4/3).               (4)
For A=T^(3−δ), B=T³,Q=T⁶, M=T^(4+δ/3), 0≤δ≤.1 and X=T²¹, this is T^(10+5δ/3+ε). The diagonal contribution is only O(A B²)=T^(9−δ). In particular a sufficient (stronger) occupancy estimate is max_{a,n} C_a(n)≪X^ε Kρ^(−4/3), since Σ_a Σ_n C_a(n)=O(A B²). A bound only modulo a instead of a² does not supply the claimed criterion: averaging away the second digit allows a factor of order a more pair collisions.

## 3. Fixed carried-bin formulation and limitations

For fixed actual a and prescribed n mod a², d=q+as and j=(u d−a)/s satisfy
    0≤j≲d   (up to a harmless endpoint constant),
    j≡1−n d mod a²,
    s j≡−a mod d.
The last identity implies gcd(j,d)|a and gcd(d,a)=1, so j is a unit modulo d. In particular, after a,n,d and a choice j in the indicated interval have been fixed, s is determined modulo d. Since s~B≪d, at most one s in the relevant bounded interval results for hard sizes. The true pair shape must then be imposed:
    q=d−a s,    s²−4q=(b−c)².
Thus the desired carried-bin bound is an explicit positive integer congruence plus discriminant condition on d~Q. Merely using the above uniqueness gives O(Q·(1+Q/A²)) per bin, much too large. It is not legitimate to assume the modular inverse s or the discriminant square condition is randomly distributed.

The branch count (2) and the positive energy bound (4) are two different sufficient criteria, not established bounds. Neither follows merely by complete-period completion, nor by independently averaging the compact inverse square phase in only one modulus or the folded first digit. They retain the actual factor shape and ordinary rational correction precisely.

## 4. Finite diagnostic, not a theorem

As a small diagnostic only, enumerate pairwise coprime a,b,c with a∈[B/2,B), b<c∈[B,2B), additionally gcd(a,b+c)=1. Compute m0 by modular inversion of d modulo a q, and r by (1). At B=60,120,240,480, respectively, the signed branch count min(m0,a q−m0)≤q is 477,1751,7146,28514. The relaxed signed r-window min(r,a²−r)≤3a has counts 1359,5300,21549,85381 and maximum degree per fixed (b,c) row 5,7,10,9. These are full normalized *integer* labels without primality filtering. They are consistent in those modest boxes with B²-scale branch behavior but establish no uniform bound, no asymptotic and no large-degree obstruction. The exact reduction was derived independently of this illustrative computation.

Status: coordinating review confirmed the distinction between conditional direct branch reduction and full carry energy (no proven aggregate). Independent algebra/scale review requested.
Independent review: both review15 and arithmetic independently PASS all exact first-residue/carry identities, direct branch implication, circular phase-distance correction, mean-energy convolution and both scale calculations. These remain conditional criteria only, with no occupancy theorem or global bound. No external review.

