# Projection entropy is insufficient for the endpoint join

Independently AI-cross-audited abstract counting model, not real Carmichael tuples. The purpose is solely to identify what cannot follow from capacities and functional-dependence/divisor-projection bounds, even after adding the fixed low-cell and fixed rational-gap label bounds.

Over F5, let A,B,K independent with dimensions 7,8,4, respectively. Write K=(K1,k4), with K1 length 3. Let T be the block diagonal 8×8 matrix with four blocks [[0,3],[1,0]]. Define embeddings J A=(A,0), N K=(K,0,0,0,0), L=(A,k4). Set
  C=T B+J A+N K,
  m0=B+2N K,  m=(m0,K1),
  h=m0+L,
  S=B+C,  b0=first seven coordinates of B.
All operations are vector-space operations over F5.

The underlying entropy is 19 units. The exact ranks of the individual variables a,b,c,k,m,h,S,b0 are 7,8,8,4,11,8,8,7. The following stacked projections each have rank 19 and hence determine the tuple:
  (a,b,k), (a,c,k), (b,c,k), (a,b,c),
  (a,b,m), (a,c,m), (b,c,m),
  (a,k,m), (a,k,h), (a,b,h), (a,c,h),
  (m,h), (a,S,b0).
These model the elementary divisor projections, uniqueness when m is short modulo abc, and the fixed low-cell occupancy bound. The projections (a,k,b0) and (a,m) each have rank 18; thus the conditional dimension of h or k given (a,m) is at most one, modeling a short progression bound.

For the rational-gap labels, for every primitive integer pair (q,ell), their reductions modulo 5 are not both zero. The map q T−ell I is invertible, since each block determinant is ell²−3q², nonzero unless both scalars vanish (3 is a nonsquare in F5). Consequently (a,k,q C−ell B) has rank 19 for every primitive slope label. Thus given a,k and a gap label the tuple is unique; any subset of D abstract gap labels has at most M D completions in the notation below. This is an abstract label-cardinality statement, not a claim about actual numerical gap intervals.

The companion Python file C3ProjectionEntropyObstruction.py checks each listed rank by exact modular Gaussian elimination and all 24 nonzero scalar pairs (q,ell). Its actual execution passed.

Tensor-repeat each coordinate n times over F5 with identical maps applied componentwise. Set X=5^(56n), and the capacity scales A=5^(7n), B=C=5^(8n), M=5^(11n), K=5^(4n), H=5^(10n). Then ABCM³=X, K=M/A, H=AM/B. The h variable has cardinality 5^(8n)≤H. All projection bounds above remain valid and the total abstract support has size 5^(19n)=X^(19/56)>X^(1/3).

Most importantly, (a,k,b0) has 5^(18n) cells of size exactly 5^n, all b distinct. Its third factorial moment equals
  5^(18n) · 5^n(5^n−1)(5^n−2) ≍ 5^(21n),
while the desired endpoint sufficient moment MBC/A equals 5^(20n). Thus a proof of that moment cannot use only the listed projection/capacity/occupied-cell/gap-label statements.

This model discards numerical ordering, actual integer products and congruences, the carry arithmetic, and primality entirely. It neither supplies actual C3 solutions nor contradicts the actual arithmetic S3 estimate or the endpoint conjecture. Its only logical implication is insufficiency of these abstract projection facts. A proof must use additional concrete arithmetic.