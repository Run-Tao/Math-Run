# Label-weighted factorial bootstrap and actual singular shifted-product deletion

January 2, 2027. Two exact structural results for the direct pair/full off-factorial reduction. The weighted bootstrap permits summed, rather than uniform, anchored caps. The singular shifted-product sector is a direct positive deletion even without that bootstrap. Composite large shifted-factor divisors are included explicitly; no closure of the balanced composite split or nonsingular signed mean is claimed.

## 1. Label-weighted bootstrap, including scale-adaptive gap/gcd dyads

Let ℰ be any set of distinct ordered a-label pairs in the actual full family, N_i its number of actual physical rows for pair i, S=Σ_i N_i. Its ordered factorial off energy is E_i=N_i(N_i−1). Suppose we split actual off partners into a selected contribution E_{i,sel} and residual E_{i,rem}, with
  E_{i,sel}≤c_i N_i, c_i≥0
where c_i may depend on the pair labels and the current box. For example, c_i may be a uniform bound per first genuine anchor with those labels, or bound the entire partner subset. The exact scalar inequality
  N_i²≤(1+c_i) N_i+E_{i,rem}
implies
  N_i≤1+c_i+sqrt(E_{i,rem}).
Indeed either N_i≤1+c_i or (N_i−1−c_i)²≤N_i(N_i−1−c_i)≤E_{i,rem}. Summing and Cauchy,
  S≤|ℰ|+Σ_i c_i+sqrt(|ℰ| E_rem),                (1)
  E_rem=Σ_i E_{i,rem}.
The same proof includes any semibordered actual masks or one orientation; if both orientations of a selected partner subset are deleted, a factor 2 in c_i is harmless. X^epsilon divisor losses can be left inside c_i. Crucially Σ c_i rather than |ℰ| max c_i suffices. This is a purely algebraic self-consistency reduction, not a proof of the residual energy estimate.

In particular restrict the label pairs to actual dyads
  |a₂−a₁|≈D, r=gcd(a₁,a₂)≈R,   1≤R≲D≤O(A).
The number of possible ordered labels is ≪A D/R: for each r≈R, choose a₁ among O(A/r) multiples and a₂ among O(D/r) possible nonzero gaps divisible by r, using the occupied dyad D≳R; sum over O(R) values. Exact a coprimality and any other masks can only decrease this count.

The independently checked anchored high-gcd corollary gives a selected cap c_i≪X^epsilon (1+M/G) for shared physical gcd g≥G, all r; on the coprime label chart the stronger C3-533 primitive wedge content G₀≥G has the same cap. Applying (1) on this label dyad gives
  S_{D,R}≪X^epsilon [ A D/R +sqrt((A D/R) E_rem) +(A D/R) M/G ].
For direct target S_dir=X^{2/3}/Q, provided A D/R≲S_dir, it suffices to take
  G≥max(1,A D M/(R S_dir)),   E_rem≲S_dir² R/(A D).    (2)
The same threshold works with a smaller admissible actual label set. At the hard cap X=Z^99, A=Z13,M=Z18,S_dir=Z34, r=1 and D=Z^d, the threshold is G≥Z^{d−3} and the sufficient residual bound is Z^{55−d}. Thus on a far intra-row label gap just above d=10, only G<Z7 with residual target Z45 remains, instead of the uniform G<Z10 and Z42. At d=13 this reproduces the old scales. There are only polylogarithmically many dyads, so proving their sufficient conditions (with uniform epsilon losses) would prove the direct target. This improves the structural decomposition, not an unconditional endpoint.

## 2. Exact modulo-gap shifted-product selector on actual coprime labels

Orient coprime distinct labels a₁=α<a₂=β (swap cost at most two), let d=β−α>0, L=αβ. For an actual full physical row b,c with q=bc,s=b+c and a_i units q, write δ=m₂−m₁, signed t defined by qt+d=Lδ, and κ=k₂−k₁. The weak difference gives t≠0, t unit L, |t|≲T=A²M/Q; κ is a signed integer with |κ|≲K=M/A. From the full equations
  k_i=m_i/a_i+m_i s/q+1/q+s/(a_i q),
subtract and multiply by L, using qt=Lδ−d, to obtain EXACTLY
  L κ=α δ−d m₁+s t.
Multiply by α and reduce modulo d, using L≡α² mod d and Lδ=qt+d. Then
  t(q+α s)≡α L κ mod d.                             (3)
Equivalently
  t(b+α)(c+α)≡α²(t+α κ) mod d.                       (4)
This necessary selector uses full k integrality and actual weak t, not independent residues. No assumption on the arithmetic distribution of d or any associated characters is made.

## 3. Positive deletion for the singular shifted-product branch at prime d≈A

Assume the hard cap A=Z13,B=Z15,C=Z17,M=Z18,T=Z12,K=Z5; use the actual dyadic ranges including T≪A, K≪A, M≪Q, B,C≪L. More generally the estimates below are valid whenever these fixed margins are stated.

For d prime and d>T times a sufficiently large fixed constant (automatic when d≈A at the cap), actual 0<|t|≲T is a unit modulo d. If
  t+α κ≡0 mod d,
then (4) forces d|(b+α) or d|(c+α). On a residual sector with κ≠0 and d≫K, t is also automatically a unit on this singular branch even if d is smaller than T: if d|t, coprimality of d,α forces d|κ and hence κ=0.

Define J(α,d) as the number of signed integer (t,κ) with 0<|t|≲T, |κ|≲K and d|t+α κ. At fixed α,d,t,κ, if d|(b+α), b has O(1+B/d) possibilities. The true q-only equation bc t≡−d mod L then determines c modulo L uniquely, because b,t are units L. Since the c dyad has length O(C)≪L, there are O(1) possible actual c. Each physical row and labels determines the original weak m_i up to O(1) in their prescribed short windows, then full k_i uniquely; counting those without valid lifts only enlarges. Thus the full actual singular b-shift pair count at fixed labels is ≤X^epsilon J(α,d)(1+B/d); c-shift uses (1+C/d) identically. This argument does not assume that t' or physical gcds of two different rows are independent; it counts the individual full pair tuple.

There is a simple actual summed bound
  Σ_{α≈A,d≈D} J(α,d) ≪ X^epsilon A K T.              (5)
For each integer α, signed t≠0, signed κ, the integer t+ακ is NONZERO: if κ=0 this is t; if κ≠0 then |ακ|≥cA≫T. It has polynomial height, hence divisor-many positive d. Keep only actual d dyads and actual coprime ordered labels, which only decreases the sum. This proves (5) with both signs and without any assumption on primes d.

Consequently the entire actual singular union for prime d≈A at the cap is bounded by
  ≪ X^epsilon A K T(1+C/A) ≪ X^epsilon Z34.          (6)
It can be deleted positively before forming the remaining factorial energy. The b-shift sector alone admits D≥Z11 if the t-unit condition above is retained. This is a direct deletion, so the weighted bootstrap lemma of §1 is not needed for (6); the label-weighted perspective is separately useful for genuinely anchor-dependent caps.

## 4. Exact composite extension by a large divisor lying in one shifted factor

No primality of d is needed for the following selected sector. Suppose there exists a positive divisor h of d with
  h≥P, h | t+ακ, h | b+α
(or h|c+α instead). This is an ACTUAL shifted-factor divisor restriction; do not infer that every composite d with h|t+ακ must put the whole h in one factor. At fixed α,t,κ, there are divisor-many h because the same nonzero integer t+ακ has polynomial height. For each h the label gap d is a positive multiple of h, d≲A, giving O(1+A/P) choices of d. This fixes β=α+d and L. At each such label pair and t,κ, in the b-shift case b occupies one class −α modulo h, giving O(1+B/P) possible b, then c in one class modulo L follows again from bc t≡−d mod L with all actual units. The c-shift case reverses the factors. Unique m,k reconstruction as in §3.

Thus the actual pair sector costs at most
  X^epsilon A K T (1+A/P)(1+B/P)                     (7)
or with C in the last factor for the c-shift. At the cap P≥Z12 in (7) gives Z34 (exponents 30+1+3); P≥Z13 for the c-shift gives Z34 (30+0+4). Enlarging labels to all allowed d only decreases neither divisor bound nor congruence count; actual extra masks can be dropped positively.

In particular, if a prime p|d divides t+ακ, with p above the displayed thresholds and p∤t, then (4) modulo p implies either p|(b+α) or p|(c+α), and (7) applies in the corresponding sector. On far κ≠0 with p≫K, p∤t follows from p|t+ακ and gcd(p,α)=1. This extends the appropriate large-prime-factor singular branches, and also composite h lying wholly in one shifted factor. If a composite singular modulus splits into two smaller shifted-factor divisors, (7) may not apply. The balanced split and nonsingular character sums remain open. No independent modulus phase or automatic residue density is asserted.

Independent mathematical AI cross-check passed the stated scope.

Independent mathematical AI review passed the stated sections. No generic double-nonzero or external peer review is claimed.
