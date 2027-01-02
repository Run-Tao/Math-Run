# Single full-anchor coloured rectangle exclusion

January 2, 2027. New actual support rigidity; no global pair bound.

Fix positive a~A, and regard the true full rows
  k a b c = m(bc+a(b+c))+a+b+c
on pairwise coprime a,b,c, b~B,c~C, A<=B<=C, k~K>=1, m>0 integer. Use the same factor graph matrix coordinates b,c as the two-anchor C4 theorem, but initially fix ONE actual k label as well.

Put u=1/b, v=1/c, D=1+a(u+v), N=k a-u-v-a u v. The exact real interpolation of the full row is
  m=g_k(u,v)=N/D.
At each actual corner N=mD>0. N decreases separately in u,v, so if all four corners of a fixed-k rectangle are actual, N>0 on the entire closed rectangle between their reciprocal coordinates. Direct differentiation gives
  (g_k)_{uv}=-a/D + a(2+a(u+v))/D² +2a²N/D³
             =(aD+2a²N)/D³ >0.
Since D~1, its magnitude on that rectangle is O(K A³) (including a>=1,K>=1).
Thus, for four distinct-coordinate corners with one fixed k, their signed mixed difference of m is nonzero, by the double integral of this strictly positive derivative; its absolute value is O(K A³/(B C)).

On actual integer corners the full equation modulo a yields
  m≡-bbar-cbar (mod a),
so the same signed mixed difference is an integer multiple of a. If
  K A²/(B C) << 1
by a fixed power margin (or a sufficiently small absolute constant), its absolute value is strictly less than a, contradiction.
Consequently the actual one-full-anchor factor graph at every fixed (a,k) is C4-free under this scale condition, even before fixing a pair of a labels. At the cap X=Z^99,A=Z13,B=Z15,C=Z17,K=Z5, the small ratio is Z^-1. The exact fourth-trace diagonal-only identity for arbitrary edge weights on this fixed (a,k) graph follows as in the reviewed pair graph theorem; no extremal counting improvement over the already divisor-many degree at fixed a,k,b or a,k,c is inferred.

## A genuinely cross-k row-colour variant

Keep a fixed, with four actual full edges in a rectangle carrying k labels constant along each b-row: k_1 at (b1,c1),(b1,c2), k_2 at (b2,c1),(b2,c2). If k_1≠k_2, assume
  A |k_1-k_2|/C << 1
with the same kind of strict margin, in addition to K A²/(BC)<<1. The corresponding mixed m difference still lies in a Z. Its size is at most
  O(K A³/(BC) + A² |k_1-k_2|/C)
by subtracting the mixed difference with common k_1 and integrating (g_k)_{kv}=-a²/D² along v; the mixed derivative magnitude used here requires no positivity of g on the artificial fourth corners, since N=O(K A).
Hence the difference is exactly zero.

If the row ordering is u1>u2 (equivalently b1<b2) and k_1<=k_2, this zero is impossible. Indeed (g_k)_{uv}>0 on the rectangle in (u,v) at each k between those needed for the monotone comparison: first compare g_{k1,v}(u1,v) to g_{k1,v}(u2,v), then compare to g_{k2,v}(u2,v) by (g_k)_{kv}<0. Positivity of N on the first segment follows from positivity at u1 and the larger v corner for k1, since N decreases in u and v; increasing k preserves positivity. Thus g_{k1,v}(u1,v)>g_{k2,v}(u2,v) for every v between the two distinct columns. Integrating in v gives a nonzero signed mixed m difference, contradiction. Interchanging row labels covers the equivalent opposite orientation.

So a nearby row-colour pair in such a rectangle, ordered by b1<b2, necessarily has k_1>k_2 (strictly decreasing with b). Symmetrically, for k constant along each c-column and A|k_1-k_2|/B<<1, the colour must strictly decrease with increasing c. This uses actual signed m congruences and smooth full equation, not a bound on arbitrary masks. At the cap the row gap threshold is C/A=Z4 (versus K=Z5), the column gap threshold B/A=Z2. Strict margins are essential. This is only a forbidden coloured pattern, not control of all cross-k rectangles or an endpoint bound.

Independent audit requested for derivative sign/positivity, mixed difference estimate and cross-k orientation.

## Actual nearby-colour column codegree

Fix physical b and distinct c1,c2. For every a supporting both actual full rows (within the scales above), let k1,k2 and m1,m2 be their true integers, and H=m1-m2. These are unique on the actual m interval of length less than q (or O(1) choices in a bounded comparable interval; use fixed choices for each incidence). From g_k(u,v), g_k derivative in k is a/D~A and the magnitude of g_v in these scales is O(K A²). Hence
  |H|≪ A |k1-k2| + K A² |c1-c2|/C².
The full mod-b and mod-a congruences give simultaneously
  H≡-c1bar+c2bar (mod b), and (mod a).
For a fixed signed J>=0 bound on |k1-k2|, H therefore has
  O(1+AJ/B+K A²|c1-c2|/(B C²))
possibilities in one b-residue (up to fixed dyadic constants). For each H, actual a divides the nonzero integer H c1 c2+c2-c1, since a is coprime to both c values. It is nonzero also at H=0 (distinct c1,c2), and if H≠0 its first term has magnitude larger than |c2-c1|. Thus divisor-many a. We conclude the common-a codegree for fixed b,c1,c2 in the |k1-k2|≤J mask is
  ≪_epsilon X^epsilon (1+AJ/B+AM/Q),
using |c1-c2|≪C. In particular it is subpower on J≲B/A and AM/Q≲1, holding at the cap with J~Z². The symmetric fixed-c two-b statement has threshold C/A~Z⁴. The same k row codegree is a special case. This is not an assumption of independence of the two anchors or a fixed-colour approximation: H integer and common residue are actual. One can split physical k into bands of width ≲B/A (or ≲C/A on the other axis) and obtain this codegree for column pairs within each band; however positive graph bounds alone do not control large common-c stars, and no target L2 estimate is claimed.


Independent internal Review passed fixed colour rectangle, cross-colour order, and nearby codegree. This is selected rigidity, not a full count.
