# Full large-squarepart deletion for the actual Q-chart
Independently reviewed research theorem, 2 January 2027. This is an unconditional restricted-sector result for the full normalized Korselt equation, not a proof over the entire domain or new global exponent. The medium-square congruence compression is adapted from the previously reviewed C3-269 (edge cofactors) and C3-264 (symmetric norm). The top-square divisor bound uses the actual Q≡ab mod(a+b) and combines with that compression specifically for Q. No claim of external novelty.

## 1. Setting and theorem
Use positive pairwise coprime a,b,c, a≤b≤c and dyadic bounds A≤B≤C, m~M, k~K≈M/A. We retain the full normalized equation k a b c=m(ab+ac+bc)+a+b+c and actual graph variables
  Q=ab+ac+bc, L=a+b, v=ab, D=v², E=L²−v,
  QR=Dk+E,
with R=(vm+L)/c>0 integral. The usual polynomial-height and fixed comparison constants apply. Thus gcd(Q,LD)=1; Q is odd because among a,b,c at most one is even (all odd gives sum of three odd terms, and one even gives two even plus one odd).
Write S_Q=∏_{p|Q} p^{floor(v_p(Q)/2)}, the largest integer with S_Q²|Q. Let η>0 fixed, set R0=X^η and U0=B X^−η (up to fixed dyadic comparison constants). Assume the power margins K≥X^η, B≥X^{2η}, and C/B≤K X^{−3η}. Then
  #{actual rows with S_Q≥X^η} ≪_ε ABK X^{−η+ε}.
On the remaining rows Q/rad(Q)≤S_Q²<X^{2η} and the product of all full powers of repeated primes is ≤S_Q³<X^{3η}. In particular every prime p≥X^η dividing a remaining Q occurs to exponent one.

Proof splits at U0. The power inequalities can be weakened or exact bounds below used if a dyad does not meet them.

## 2. Medium square divisors: complete discriminant compression
Suppose s²|Q, R0≤s≤U0. Since s is odd and coprime to a, necessarily
  s² | Dk+E=(1+a²k)b²+a b+a².
Given (a,b,k), the possible Q divide positive integer Dk+E, and each Q uniquely determines c=(Q−v)/L and m from the exact equation. Thus each such triple has X^ε actual completions by the divisor bound.

Fix a,k,s and write f(b)=(1+a²k)b²+a b+a², A0=1+a²k, D0=4a²k+3. For p^e||s, p odd and p∤a:
* If p|A0, f modulo p is linear with derivative a a unit. At most one simple residue class lifts uniquely modulo p^{2e}. Use l_p=1.
* If p∤A0, completing square yields (2A0 b+a)²≡−a² D0 mod p^{2e}. If v_p(D0)≥2e, the root left side is divisible by p^e, giving one class modulo p^e; use l_p=p^e.
* If v_p(D0)<2e is odd, no roots. Otherwise v_p(D0)=2j with j<e; divide the square root by p^j, lift unit roots, giving at most two classes modulo p^{2e−j}; use l_p=p^j.

CRT thus gives at most 2^ω(s)=X^ε root classes modulo s²/l where l=∏l_p divides s and l²|D0. If no roots, omit that parameter triple. Consequently fixed (a,k,s) gives O(X^ε(1+B l/s²)) b.

For fixed a,s with (a,s)=1, sum l over k in the K interval:
 Σ_k l ≤Σ_{d|s} d #{k: d²|4a²k+3}
       ≪ Σ_{d|s} d(1+K/d²)
       ≪ X^ε(s+K).
The congruence for k is one residue because d odd and a a unit. Thus summing b counts over a,k,s and paying divisor completions gives
  N_medium ≪ X^ε A [K U0+B ∑_{R0≤s≤U0}(s+K)/s²]
           ≪ X^ε (AK U0+AB K/R0+AB).
Harmonic logarithms and dyadic range constants are absorbed by X^ε. The specific R0,U0 make all terms ≤ABK X^−η+ε under K≥X^η. This counts every actual row with at least one square root divisor in that interval, no squarefree or prime-pool hypothesis.

## 3. Very large square divisors: small cofactor and Q mod L
For each fixed a,b, assume s²|Q, s≥G. Write Q=q s², 1≤q≪BC/G². Since Q≡v (mod L) and gcd(v,L)=1, q and s are units mod L and
  s²≡v q^{-1} (mod L).
For each q, this unit square equation has X^ε roots modulo full L: ≤2 per odd prime power, ≤4 at a power of 2, CRT. In its size interval 1≤s≪sqrt(BC/q) there are O(X^ε(1+sqrt(BC/q)/L)) candidates. Each Q yields c and actual short k (one because its residue modulo Q is fixed) or simply use fixed Q with short K<Q. In the usual hard dyads K<Q; if needed explicitly assume K<Q here. The count per (a,b) is
  ≪X^ε [BC/G² + sqrt(BC)/L ∑_{q≲BC/G²} q^{-1/2}]
  ≪X^ε (BC/G²+BC/(L G))
  ≪X^ε (BC/G²+C/G).
If the range of q is empty, the count is zero. Taking G=U0=B X^−η gives O(X^ε(C/B) X^{2η}) per pair, so total O(AC X^{2η+ε})≤O(ABK X^{−η+ε}) under C/B≤K X^{−3η}. Any S_Q≥R0 itself is either in the medium interval or above U0, proving theorem. The prime-wise inequalities Q/rad Q≤S_Q² and product repeated powers≤S_Q³ follow from e−1≤2 floor(e/2), e≤3 floor(e/2) for e≥2.

## 4. Independent specialized proof using repeated primes
This is a separate check, not needed for the arbitrary s argument. If p²|Q for p~P, p odd unit a, use f(b) above. Leading nonunit or unit discriminant gives at most two b residue classes mod p²; disc valuation one gives no solutions. The exception p²|4a²k+3 has, for fixed a,k, divisor-many p because the integer is positive polynomial size; each p gives only one b class modp. With divisor completions, the generic count is O(X^ε A K P(1+B/P²)), exceptional O(X^ε A K(1+B/P)). Thus both ≤X^ε AK(P+B/P). For p in [X^η,B X^−η], sum dyadically to O(ABK X^−η+ε), and larger p go to §3. Outside these sets, every repeated p<X^η. If S_Q≥X^η, multiply its prime factors with repetition until reaching X^η, yielding square-root divisor s∈[X^η,X^{2η}) of Q. For 3η<Kexp=log_X K this lies in the old moderate s interval [X^η,K X^−η]. For fixed s, Dk+E≡0 mod s² restricts k uniquely, each k gives divisor-many Q. On s~G sum O(X^ε(G+K/G)) per pair, saving ABK X^−η. This independent proof has an extra harmless 3η<Kexp assumption, unlike §2's medium-square compression.

## 5. Numerical endpoint scale and relevance to current high-contact tangent work
On adjacent d_adj=δ=1/40, exponents α=(3−δ)/21, β=γ=1/7, μ=(4+δ/3)/21, log_X K=(1+4δ/3)/21≈.049206. ABK=BM has exponent 1/3+δ/63=1/3+1/2520. Choose η=.001. All inequalities in §1 and §4 hold with fixed margin; exception exponent = 1/3+1/2520−.001 <1/3. At 94/279-family binding B≈C and positive K exponent around .06, the same mechanism gives strict saving over corresponding ABK cap; exact dyads must satisfy §1. Thus a genuinely live endpoint obstruction, the squarepart of Q, can be removed without fixed-pool or cluster concentration assumptions. This does *not* delete its generic smooth squarefree Q complement or all other bad primes.

The earlier high shared tangent relation Q|T H(R) often allows replacing H by its primitive radical J, paying g=Q/q with q a suitable product of good prime powers. On this squarepart-reduced sector, the part of g due solely to repeated powers of Q is ≤X^{2η}; full T-bad prime components still require separate control. For p≥X^η, remaining p|Q has exponent one, so no loss from repeated roots within a primitive bounded-degree tangent polynomial mod p. This weakens simple-root/discriminant hypotheses in earlier fixed-pool line covers, but does not supply the missing general fixed prime pool.

## 6. Verification
Independent hostile proof review by Inspirer and parent PASS (including leading nonunit, odd valuation impossibility, exceptional p fixed by divisor count, thresholds including top-square comparison). Independent finite regression verify-squarepart-compression.cjs SHA256 c2f2cd53d893463d289390a3a739488bd8bc9efdf24526a66199cd22c8a9a992 checked 2,682 parameter cases and 1,424,394 exhaustive b residues, including 345 leading-nonunit,309 odd discriminant valuation,38 full valuation, and 4,385 unit-square classes mod composite L incl 2-adic. Zero discrepancies in root compression and l²|D0. Finite check is not the asymptotic proof. No global exponent claim.

## 7. Sharper top squarepart cutoff by transposed factor completion
Independent Manuscript proof and Geometry audit supersede only the numerical top bound in §3. Count distinct positive Q≤O(BC) that have any square divisor s² with s≥G:
 #Q ≤ Σ_{s≥G} floor(O(BC)/s²)=O(BC/G).
For fixed (a,Q), exact Q+a²=(a+b)(a+c)>0 gives divisor-many b,c, then Dk≡−E modQ with D unit. In the hard dyads K<Q, k unique (or O(1) with interval diameter at most fixed Q scale), m fixed. Hence top exceptional count ≪X^ε A BC/G, which at G=B X^-η is AC X^{η+ε}, improving the prior AC X^{2η}. The theorem of §1 therefore holds under the weaker sufficient aspect condition **C/B≤K X^{-2η}**, alongside B≥X^{2η}, K≥X^η and K<Q. All actual masks retained. This is an elementary transposed projection, independent of tangent pools. Both independent agents passed the full medium/top proof.


The exact regression was independently rerun by the coordinator; all 1,424,394 residues and 4,385 unit square-root cases passed. The sharpened large-s projection in §7 retains the full actual equation and supersedes the earlier sufficient aspect-ratio bound. It does not imply a density estimate for the remaining squarefree moduli.
