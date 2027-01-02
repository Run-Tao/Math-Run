# Direct pair raw spacing, rank-one occupied strips, and removal of rich vertices

January 2, 2027. Exact geometric reductions toward C3-448's direct pair target X^(2/3)/Q; not a proof of the remaining generic occupied-strip bound. Candidate independent review.

Use actual scales A, B, C, M, Q=BC, K=M/A, H=AM/B, T=A²M/Q, ignoring fixed harmless comparability constants. A raw row has a~A,k~K,h~H, n=a²k−a h+1~AM with n>1, and gcd(h,n)=1; the extra n-scale mask is automatic at the cap A/B power-small and retains all actual positive m~M rows in every box. Actual rows satisfy m=a k−h, n=a m+1, and for actual b,c one has a=q h−s n, q=bc,s=b+c. Every fixed actual primitive row determines only divisor-many b,c, because
 (h b−n)(h c−n)=n²+a h≠0.
Every fixed (b,c,a) has at most one actual m,k when M<Q, with fixed dyadic constants allowing O(1) at boundaries.

## 1. Raw real fraction spacing

Define x=n/h=(a² k+1)/h−a~B. There are O(AKH)=O(MH) raw labels. Distinct exact x have divisor-many label representations: primitive (h,n) determines its reduced fraction exactly, and a|n−1; each a determines k. Actual distinct same-fibre rows have
 t=h_1 n_2−h_2 n_1=(a_1a_2(m_2−m_1)+a_1−a_2)/q≠0,
 |t|≲T. Thus their raw fractions are within δ≍T/H²=B/(CM). Bounding the positive raw near-pair count (or just the actual subset) at X^ε X^(2/3)/Q would prove the missing direct pair bound. At maximal-G X=Z^99,A=Z13,B=Z15,C=Z17,M=Z18,Q=Z32,K=Z5,H=Z16,T=Z12, δ=Z^-20, raw list size MH=Z34 equals target. An unstructured mean-density estimate would be (MH)^2 δ/B=Z33, but this is a heuristic, not an actual bound.

For fixed primitive v1=(h1,n1) and fixed second a, the exact raw strip is
 h1 a² k−(a h1+n1)h=t−h1,      |t|≲T.
Here gcd(h1,a h1+n1)=1. The (k,t) difference lattice has determinant a h1+n1~AM. In an enlarged K×T difference rectangle its normalized area KT/(AM)=M/Q. If M/Q is power-small (in particular at the cap), any two nonparallel difference vectors within the rectangle have determinant at least AM, contradicting the rectangle area. Thus each nonempty strip has affine rank at most one; a sparse strip can contain just one raw candidate. This fact does not bound the number of nonempty strips over a.

Actual multiplicity in fixed first-row, second-a strip is divisor-many already because the first row has divisor-many physical fibres by the factorization above; for each fibre the second a is unique. No independent actual density is assumed.

## 2. Exact rich-strip removal at the cap

Assume H≪A² by a fixed margin and T≲H (at the cap true by fixed powers). Two distinct raw rows with the same a whose fractions are both within O(δ) of a first fraction have determinant of size O(T). Their determinant, up to a sign, is
 a²(k_1 h_2−k_2 h_1)+(h_2−h_1).
Since |h_2−h_1|≲H and T≲H≪A², the integer k_1 h_2−k_2 h_1 must be zero. Thus they have identical k/h. Write their common primitive ratio as h=j d, k=j e with gcd(d,e)=1. Distinct raw rows have different j, and near spacing forces |j_1−j_2|d≲T, hence d≲T for any rich strip. Since h/k~H/K, this gives
 e≲KT/H,   j≳H/T=C/A.
The total raw label mass in the union of these rich candidates is O(A K T) up to logs/constants. Indeed on e~E≤KT/H, choices of d are O((H/K)E), j O(K/E), and e O(E); sum dyads. Equivalently sum over large gcd j=gcd(h,k)≥J≍C/A and count h,k multiples: O(AHK/J) on the range J≲K; if J>K none. Rounding terms are harmless there because H≥K and intervals nonempty.

For actual rows m=a k−h, hence j=gcd(m,k)=gcd(h,k) and j|a+s by the full original equation. Every such raw row has divisor-many physical fibres. Consequently the number of actual rich vertices is
 N_rich≪X^ε A K T=X^ε A² M²/Q.
At the cap this is Z30, below the global vertex target Z33. Crucially remove these actual vertices BEFORE the light-fibre direct pair transfer C3-448, rather than multiply them by a worst fibre K and try to meet the pair target. All heavy estimates remain applicable after deleting vertices, because their positive high-gcd subset counts only decrease. The remaining actual rows cannot be the repeated candidate in a raw same-a rich strip under the stated cap conditions. This simplifies to occupied rank-one strips with a single candidate but does not control number of occupied strips. The inherited actual gcd(h,am) mask, when applicable, can also remove j≥C/A at the cap; it is not needed for the above vertex count.

On other boxes this deletion pays only if A²M²/Q≲X^(1/3), or an existing vertex mask already removes the large gcd. The crude BM bound is another possible deletion. No all-box assertion from this one calculation.



Independent review FULL PASS in the stated cap/scale and near-gap regimes; the raw row list is restricted to n~AM and x~B as required by actual rows. No generic all-box pair count or 1/3 proof.