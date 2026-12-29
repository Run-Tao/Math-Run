# Independent review of external Round 09: a positive cap certificate and a cubic counterexample

Referee F. Reviewed head ecf4f34eebc2b3d833066d86c4f58dc8eb01ada9, main paper MultiRank-Angular-Trades-and-C21-Breakthrough-zh.md §§1–3, especially proposition 2(3), proposition 3 preamble and (2), and its scaling and density paragraphs. This is a review of synthetic angular measures, not of a claim establishing prime representations. New independent pure BigInt script [verify-external-pr4-t1-t3.mjs](verify-external-pr4-t1-t3.mjs) pinned at ab150d5b2453ac7bf42140c8d0b263575ad992ef. Only our own checker was executed, not the submitted package.

**Disposition:** theorem 1 for its specified nonnegative packet family survives. The stated unrestricted high products in theorem 2(3) and theorem 3(2) fail. The zero-prime model, total-union test family, and even a stronger density cap at D=.526 survive.

## A. Exact 3-packet ceiling

Write L=1-D. Ordered triple mass M3(D) with max ≤ L is (1/3) times the integral from 1−2L to L of log(L/(1−x−L))/[x(1−x)]. This follows by labeling the three coordinates and dividing by 6. It decreases continuously and strictly (positive area is lost between any two distinct interior L). Its doubled endpoint values are π²/6 and 0. The unique level D* with 2M3(D*)=1 is the exact cutoff for 0≤h3≤1 in this chamber: a constant density achieves any delete amount up to 2M3, including equality. For D below but arbitrarily close to 1/2 one may use the smaller near-critical chamber to retain any fixed density caps known there. No converse for arbitrary angular model families follows.

Independent lower/upper directed rectangles (4000 cells, scaled integers, log via atanh with explicit geometric remainder):

| D | lower 2M3 | upper 2M3 |
|---|---:|---:|
|.5243|1.0012445152501224|1.0023366650840410|
|.5245|.9975960432154795|.9986818213939482|
|.526|.9706588115616291|.9716984275954742|

## B. What fails: pairwise sums do not control a cubic

In the fifth-order chamber B5, let P2=δX−∑δYij+3∑δYi−6δU as in the submission. At X=(1/5,…,1/5), s=.21, we find ∫R_s³ dP2=.16³−10(.19³)+15(.20³)−6(.21³)=−60/10⁶. This is a valid chamber point; every pair of thresholds sums to .42<.526. Small perturbations preserve strict sign.

To exclude cancellation *in the submitted combined measure*, use s=D/2. The largest pair of original coordinates sums to at most L, so the third largest is ≤L/2. Every pair has sum at least 1−3L/2 > D/2, and at least four coordinates are ≤L/2. The aggregated coordinates in the packet are ≥D. Put w_i=(s−x_i)_+. Then the ramp on X is s−∑w_i and on each collapsed state s−∑_{i kept}w_i. Its cubic alternation equals −6∑_{i<j<k}w_i w_j w_k; constant, one-label and two-label terms vanish exactly. The result is always ≤−24(D−1/2)³. The 3-packet has at most one x_i<s (any pair sums to ≥D), so its cubic difference is zero. Therefore the *combined* cubic changes, with magnitude ≥4(D−1/2)³(1−2M3) >1.98×10⁻⁶ at D=.526. By continuity the defect remains for slightly smaller s, satisfying strict 2s<D. For generic r packets, true cancellation of tests with selected union <D follows from the coefficient identity of prop. 2. Product tests with **total** threshold ≤D (or any two ramps with sum ≤D) have this property termwise; products with only pairwise threshold bounds need not. No genuine beyond-half cubic arithmetic law has been assumed or refuted. The triple packet alone indeed has the stronger short trajectory property, which does not transfer to P2. The compact-support conclusion in prop. 3 applies to the perturbation, not to the full ν, which retains all untouched higher baseline layers.

## C. What survives: independent exact D=.526 construction with density <3.611

At D=.526 choose B3 and B5 exactly as in the submission. B3 triple deletions are disjoint from the triple images of B5, since the latter have largest coordinate c≥D. The unit B5→triple density at a≤b, c=1−a−b is c times the integral of 1/(y1 y2 y3) over the ordered triple sum-c slice, y1≥c−L, y3≤L−b. Fixed c gives a nested domain decreasing in b, hence the maximum is on a=b. Only D≤c≤3L/2 needs integration.

For the B5 lower bound, use mesh M=500. For the first four ordered coordinates choose cells with lower indices a<b<c<d so that a+b+c≥M(1−L). The fifth coordinate upper bound is e=M−a−b−c−d, with e−4≥d+1. These cells lie in B5 because the two largest sum to 1 minus the first three. Each contributes ≥M/[(a+1)(b+1)(c+1)(d+1)e]. Integer downward rounding cellwise, 46,099 cells, M5≥.0023941416520372.

For sup I3 take mesh 1000, c in [i,i+1]/1000, y1,y2 lower indices j,k. All admissible cells obey i−474−1≤j, 3j≤i+1, k≥j, 2k≤i+1−j, and j+k+2≥(i+1000)/2−474. Each transverse cell contributes at most (i+1)/(jk·max(k,i−j−k−2)). Taking the max of the enclosing sums gives sup I3≤.3592693401427896. Hence 2.6 sup I3<1, and 2M3+6(2.6)M5≥1.0080074213334094>1. The original scaling λ=(1−2M3)/(6M5) is between 0 and 2.6. All triple densities lie in [0,1], all fifth densities ≤3.6. This argument uses different boxes, parameterizations and checker from the submission.

**Semiprime cap.** The new rank-2 density is 1+g3+3λI4. Here g3(x)=log(L/(D−x)) on [g,L], g=2D−1, and is zero elsewhere. For a B5 contribution write T=1−x, let the four unmarked coordinates be labelled with sum T, and divide by 4! (one distinguished mark). Then I4=(T/24)∫1/(y1 y2 y3 y4)dy1dy2dy3. Each coordinate of B5 ≤b0=(4L−1)/3 (sum of other four ≤4(L−x)). In each nonempty fiber, y_i≤b=min(L−x,b0), y_i≥ell=max(g,T−3L/2,T−3b). Indeed any remaining triple sums to ≤3L/2. Every pair y_i+y_j lies in [T−L,L] by the opposite pair. The linear coordinates (y1+y2,y1+y3,y1+y4) have Jacobian absolute 2 in the sum slice; volume ≤(x−g)³/2. Ordinary lower/upper corner simplex volume also bounds it by (T−4ell)³/6 or (4b−T)³/6. Use the smallest of these volume bounds.

For x in a mesh cell use b from its left endpoint (largest admissible), T∈[T0,T1], ell=max(g,T0−3L/2,T0−3b). In the enlarged box with total≥S=max(T0,4ell), the product is at least its minimum for total=S: any vector above S can be decreased to S without leaving the box. By concavity of sum log y_i, a minimizing point of this slice is a vertex; at least three coordinates are endpoints. Enumerating those choices gives a lower product denominator, without replacing the four coordinates by their least possible value simultaneously. Independent upper-rounding mesh calculation gives density ≤2.0769647305037892 in the fifth-fiber active x range, ≤3.2099636031136533 outside it. Therefore the *original* scaled D=.526 construction respects the angular cap 4, and even the more stringent 1000/277 in every layer. The manuscript's 23.05 alone did not prove this. The same D=.526 model suffices existentially at D=.525 for true union tests. No fixed-N reconstruction or Goldbach proof follows; the model specifically fails the high cubic test.

## Reproducibility

All rounded quantities use denominator 10¹⁶ and one-sided integer operations; rational integer indices are small enough to be exact before conversion to BigInt. The logarithm kernel reduces its argument to [1,2] and applies the odd-power atanh series with explicit positive tail bounded by a geometric series. The script also checks the rescaled cubic defect and the signs of the prime deletion slack and density constraints.