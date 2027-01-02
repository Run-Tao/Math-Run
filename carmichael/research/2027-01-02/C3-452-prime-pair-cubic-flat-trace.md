# Direct full pair anchor: simultaneous two-local flat trace with cubic difference support

January 2, 2027. Independent selected local spectral reduction for the DIRECT distinct pair target X^(2/3)/Q, not a signed estimate of that target. It concerns two distinct prime neighbor labels R=a1 and E=a2 on the coprime-s branch (s,R E)=1. Both local square-modulus phases are treated simultaneously: the anchor label gains a genuine lift from reciprocating the q-primary phase, and the other label from the exact first-to-second difference quotient. No arbitrary bounded shared factor may be inserted into the resulting local Fourier transform. General prime powers/nonunit valuations require a separate local proof.

## 1. Exact modular local factor

Set L=R E, q=bc, s=b+c, gcd(b,c)=1 and (q,L)=1. Fix nonzero actual difference t with |t|≪T=A²M/Q and q t≡R−E mod L. Because the labels are distinct primes and units at q, t is a unit mod L and the residue q0 mod L is unique and unit. Write
    d=(q t−R+E)/L,
    δ0(q)≡0 mod R, δ0(q)≡d mod E.
For the exact single joint qL anchor r_*, the already reviewed CRT and reciprocity yield
    r_*/(qL) ≡ qbar_(R L)/(R L) + qbar_(s L)/(s L)
                 −s qbar_L²/L −δ0(q) qbar_L/L
                 −1/(R L q)−1/(s L q)       mod 1.
Both smooth real corrections retained. On (s,L)=1 the modular shared part e_s(n qbar_s Lbar_s) is precisely e_s(−n overline(L b²)_s); keep this separate but coupled. All remaining modular local pieces at R and E define a periodic factor F(b,c) modulo D=L², including masks bc≡q0 mod L and (b+c,L)=1. Only this local factor is transformed below.

Take the actual high direct-pair modes e_L>2A, which on distinct prime labels implies gcd(n,L)=1. Let e_m(t)=exp(2πi t/m). At R the local factor is
    F_R(b,c)=1_{bc≡q0 (R), s unit (R)}
       e_{R²}(n Ebar_(R²) qbar_(R²))
       e_R(n Ebar_R [sbar_R qbar_R − s qbar_R²]).
The term −δ0 qbar vanishes mod R. At E the local factor is
    F_E(b,c)=1_{bc≡q0 (E), s unit (E)}
       e_E(n Rbar_E [Rbar_E qbar_E+sbar_E qbar_E
                       −s qbar_E²−d qbar_E]).
The quotient d modulo E is defined from bc mod E²: divide (bc t−R+E) by E (integral on mask), then multiply by Rbar_E. Thus F=F_R F_E is exact with genuine difference congruence, both unit masks and the full local phases. It is not the complete joint phase, which still has the shared factor and real corrections.

## 2. Both local lifts and flatness

For p=R or E parameterize b=b0+p x,c=c0+p y mod p², with b0,c0 units mod p and b0 c0≡q0 mod p. The q lift changes by p(c0 x+b0 y) mod p². At R the inverse qbar_R² changes by −p q0bar_R²(c0 x+b0 y), so the lift character is
    e_R(−A_R(c0 x+b0 y)),  A_R=n Ebar_R q0bar_R².
At E the quotient d changes by t Rbar_E(c0 x+b0 y) mod E, so its lift character is
    e_E(−A_E(c0 x+b0 y)),  A_E=n t Rbar_E² q0bar_E.
All other factors above are constant on the lift and both A_p are units. Hence in the normalized local two-variable Fourier transform mod p², summing x,y gives zero unless
    k_p≡−A_p c0 mod p,    l_p≡−A_p b0 mod p.
The base pair is determined uniquely by the two frequencies. It lies on the mask exactly when
    k_p l_p ≡ A_p² q0 mod p,    k_p,l_p,k_p+l_p units mod p.
On this support the lift gives the single base phase times p²/p⁴=1/p² in magnitude. There is no unproved complete cancellation, nor any asymptotic. The formula works also for a small prime but the s-unit support may then be empty (e.g. p=2 and both b,c odd); at growing prime labels no issue.

## 3. Simultaneous global CRT support is cubic in the actual difference

The normalized transform Fhat_D(k,l) is the product of the two local transforms at
   (k_R,l_R)=(k E²bar_(R²),l E²bar_(R²)),
   (k_E,l_E)=(k R²bar_(E²),l R²bar_(E²)).
Consequently the R support in terms of the GLOBAL frequencies is
   k l ≡ E⁴ A_R² q0 = n² E² q0bar³ ≡ −n² t³ Ebar_R (mod R),
because q0 t≡−E mod R.
The E support is
   k l ≡ R⁴ A_E² q0 = n² t² q0bar ≡ n² t³ Rbar_E (mod E),
because q0 t≡R mod E.
Combining gives the especially simple uniform relation
    (R−E) k l ≡ n² t³ mod L,   gcd(k l (k+l),L)=1.        (*)
Equivalently kl q0≡n² t² mod L. On this exact support Fhat has magnitude 1/L², zero off it. For each unit k mod D, l occupies one progression mod L, with the additional k+l unit test depending on k mod L. Thus the coefficient L1 is at most L, and is ≍L for large R,E: for each prime p the forbidden k+l=0 has at most two k residues, among p−1 units, and each surviving pair mod L lifts L² ways. This demonstrates the flat local norm scale of the two-label product.

At fixed global k,l,n with all units mod L, the actual t in (*) is determined up to at most 9 classes mod L (at most three roots of a nonzero cubic over each prime). Since |t|≪A²M/Q≪L in the power-separated boxes, there are at most O(1) possible actual t values. Even at M/Q bounded this remains O(1+T/L)=O(1) on comparable prime labels. This is an exact support sparsity in the difference label after the dual transform, rather than treating n,t and the frequencies as independent.

## 4. Scope

The pointwise flat transform holds for the LOCAL modular periodic factor F, not a smooth full-box sum. The shared s inverse-square phase, physical gcd(b,c) mask, true interval and difference data, and small real corrections remain. In particular e_s(−n overline(L b²)_s) depends on the actual moving s=b+c, so one cannot use the 2D transform as if that were an arbitrary bounded weight or a fixed smooth seminorm. The raw high-direct pair condition guarantees unit n on both prime a labels, but does not supply signed summation of (*) over n,k,l and true factor pairs, nor cover composite a_i without the general local prime-power treatment. Absolute completion alone still loses large factors; the cubic support suggests a genuine signed difference/frequency correlation to study. No estimate of S2 or the endpoint is asserted.


Independent internal mathematical examination completed, stated restricted scope FULL PASS. No coupled high signed estimate or full endpoint proof; external human review pending.
