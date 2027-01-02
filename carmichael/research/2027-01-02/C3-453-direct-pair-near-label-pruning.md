# Direct pair endpoint: actual sparse-fibre label gaps and a joint physical separation selector

January 2, 2027. Independently internally reviewed working result. This is a simple additional exact deletion under the independently reviewed direct pair transfer C3-448. It is not cancellation of the surviving signed pair sum.

Use the actual full equation, all dyadic and individual/mutual gcd masks of the direct pair target L₂(G), q=bc,s=b+c,T=5A²M/Q, K=M/A, h=ak−m. As in Codex24/26 the actual full single-neighbor count is N₁≪X^ε BM. The direct target is X^(2/3)/Q.

## 1. Uniform sparse-fibre label lemma

If an integer-valued label λ on actual neighbors has at most X^ε preimages at any fixed value in a fixed actual (b,c) fibre, then the aggregate ordered distinct pair count with |λ1−λ2|≤R is ≪X^ε(1+R) BM. Indeed for each first actual vertex there are O(1+R) possible integer second labels and divisor-many preimages for each; sum over the actual N₁, not the relaxed difference data. The statement holds simultaneously for a fixed finite set of such labels by a union bound and permits all original masks.

The labels a,m,k,h genuinely have this property:
- a determines at most one m and k, by the exact mod-q residue with M<Q.
- for fixed m, a(kq−m s−1)=mq+s. The RHS is a nonzero positive integer of polynomial height, so divisor-many a, then k fixed.
- for fixed k, (a s+q)(kq−m s−1)=q(kq−1)+s², a nonzero positive right side of polynomial height; divisor-many a,m.
- for fixed h, a(sm+1)=h q−s, again a nonzero positive integer on actual solutions; divisor-many a,m and k fixed from h=ak−m.

On the entire surviving Codex26 domain,
  2y+z+w=V₀+y−x−2w <= 2/3
because B₂=x−y+2w>=1/3. Therefore BM Q≲X^(2/3) and N₁ itself is already at the direct pair target. In particular any diagonal/repeated-label concern is harmless for this target.

Define R₀=X^(2/3)/(B M Q), up to fixed dyadic constants (R₀≳1 on these boxes), and put R=max(1,R₀). All actual pairs for which at least one of |a2−a1|, |m2−m1|, |k2−k1|, |h2−h1| is at most R can be removed at O(X^ε X^(2/3)/Q) cost. More generally any fixed multiple of R is allowed. This is a single structural sparse-fibre deletion, not a claim that the four label gaps are independent. If R>=constant K then all pairs are already counted by the fixed-k lemma; this recovers the corresponding full BMK pair-cap sector.

## 2. A genuine necessary separation mask independent of the anchor lift

For remaining actual far-k pairs, the other k_i can be expressed exactly in terms of actual (q,s,a1,a2,m1,d) where d=m2−m1:
  k2−k1 = d(1/a2+s/q) + (m1+s/q)(1/a2−1/a1).
For any m1∈[M,2M] and d fixed in the necessary difference data, this yields
  |k2−k1| ≲ |d|/A + M |a2−a1|/A²,
using A<=B<=C and q=bc,s=b+c. Consequently if both
  |a2−a1|≤c A²R/M,       |d|≤c A R
with a sufficiently small absolute c, then every possible actual m1 in its interval has |k2−k1|≤R. The far-k pairs must therefore lie in the union of the two complementary inequalities. This is a physical selector on difference labels fixed BEFORE the q-only or joint qL Fourier window is expanded; no Fourier-index-dependent or arbitrary m-lift mask is needed. It may be enlarged to include other pairs, as usual for a positive majorant.

Since d=(qt−a1+a2)/(a1a2), the second large-gap alternative also implies |t|≳A³ R/Q whenever A R exceeds a fixed constant, after harmless dyadic constants. At cap X=Z^99, A=Z^13,B=Z^15,C=Z^17,M=Z^18,Q=Z^32,K=Z^5, the allowable R scale is Z, so the necessary alternative is |a2−a1| at least order Z^9 OR |t| at least order Z^8. These scales describe the exact structural gap implication, not an all-sector signed estimate.

Also the actual inequalities |a2−a1|>R and |d|>R can be imposed directly on enlarged difference data, while the full h/k-gap restrictions generally depend on the unknown lift m1. Only the stated necessary lift-independent union or any other independently justified enlargement may be used before the Fourier expansion. There is no assertion that arbitrary gap masks keep a smooth full-anchor weight.

The remaining far-pair signed sum, with these selectors and the previously reviewed high-conductor restrictions, still needs a genuine arithmetic contraction.


Independent mathematical audit completed, §§1–2 FULL PASS. This deletes only the actual specified near-pair sectors; no bound for the generic far signed pair sum or endpoint claim.
