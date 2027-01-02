# Gemini Round 10 independent audit: double divisibility, actual graph and invariants

Source: local Gemini Round 10, commit 038e795 (2027-01-02). Independent Energy and Geometry audits plus root rerun. This note preserves the verified parts and corrects claims; the raw source is not promoted to the reviewed archive. No new global bound or improvement over C3-487 is claimed.

## 1. Double-divisibility and actual lattice entry

In the ST33 reduced primitive basis (w_1,u_1),(w_2,u_2), put e=a_1*=q u_1−s w_1, e_2=q u_2−s w_2 and σ=u_1 w_2−u_2 w_1=±1. Then e w_2−e_2 w_1=σq. For an actual row w=am+1,u=ak−m, with second Gauss coordinate y, we have
  N_y=σ q y−e,  a d=N_y,  e m=w_1+d,
  a e | q(w_1+d)+e s.
The last divisibility follows from a | qm+s, and equivalently, after multiplying by a, a²e | σq²y−qe+a(qw_1+es). These alone are NOT equivalent to actual k integral: one also requires e | a−y e_2, so x=(a−y e_2)/e is integer. Indeed determinant identity then reconstructs w=x w_1+y w_2=am+1 and u=x u_1+y u_2 integral. The lattice relation implies q | (w s+a); together with a | (qm+s) and gcd(a,q)=1 this gives integral k=(m(q+as)+a+s)/(a q). Actual windows and positivity must also be retained.

**Explicit strict-interior counterexample to dropping lattice membership:** A=4,M=8,b=17,c=25,q=425,s=42,a=7,m=14. The exact reduced basis has (w_1,u_1)=(10,1),(w_2,u_2)=(81,8), σ=1,e=5,e_2=−2, y=1,d=60. Then ad=420=σqy−e and em=70=w_1+d. Also a|qm+s=5992. But x=9/5, and k=10115/2975=17/5. These values obey coprimality and the interior original a,m windows. This is a counterexample to the relaxed equivalence, not to the Carmichael conjecture.

The factor recovery (u_1 b−w_1)(u_1 c−w_1)=w_1²+u_1 e holds. If u_1≠0 and |e|<min(b²,c²), neither factor vanishes; fixed signed (w_1,u_1,e) therefore determines divisor-many b,c.

The variable-length ST36 cap r(b,c)≪X^ε(1+T λ_1) is precisely the existing exact Cramer refinement of ST33 and is retained in C3-486. In the benchmark, C3-487's Z^(335/109) is better unless λ_1≤Z^(−973/109), up to margins. The ST36 generic λ_1≈Z^−6 missing lemma is only sufficient on that subset; it does not cover all intermediate axes. Height/modulus comparisons are not lower-bound obstructions.

## 2. Actual graph claims

- ST37 constant-δ slice sharing a column is excluded when C≫M by the reviewed C3-479 actual double-anchor reduced-ratio argument (C²≪M² would follow); the symmetric row claim holds for B≫M. These do not trigger at the hardest cap B<C<M.
- ST38 fixed-k fibres are divisor-many, since q+as divides the nonzero kq²−q+s². Thus same-k diagonal contribution is X^ε L1, already present in the earlier divisor deletion. Off-diagonal cross-k remains. Equivalence with a signed high projection is not asserted for an enlarged majorant.
- ST39 a_3 t12+a_1 t23+a_2 t31=0 follows identically by telescoping q t_ij=a_i a_j(m_j−m_i)+a_i−a_j. This is the existing exact determinant/Plücker structure.

## 3. Split quadratic identity, shifted product, and corrected simplex

The split-order map (u,w)↦(bu−w,cu−w) is a bijection onto integer pairs whose difference is divisible by c−b. The cross-norm and dual quadratic discriminant identities in Round10 hold by elementary expansion; the strip volume statement requires the original h,w bounds and lattice covolume (strip alone is unbounded). No count beyond the earlier divisor bounds follows.

ST40 L1≪X^ε A M (1+M/B) is valid: fixed (a,m,k) determines a positive shifted-product integer w²+a u; the factorizations recover b,c, and k=m/a+O(1+M/B). This is the previous fixed-(a,m,k) divisor estimate. The raw claimed full-simplex maximum exponent 35 is WRONG. The corrected maximum of
  t=min(max(a+b,b+w),max(a+w,a+2w−b),a+b+c)
on a≤b≤c, a+b+c+3w=99, is 495/14.

If w≤b, t≤a+w≤33 from a+b+c+3w≥3(a+w). If w≥b≥a, t≤b+w,a+2w−b,99−3w, giving b≥t−w,a≥2t−3w,c≥b, hence 99≥4t−2w, and w≤(99−t)/3. Therefore 14t≤495. Equality at (a,b,c,w)=(99/14,99/7,99/7,297/14). This is 5/14 in X units, not a new global improvement.

The fixed four-label Möbius hyperbola is an exact determinant identity. For |a1−a2|≫T, the four-point mixed determinant yields O(X^ε) points per short interval of height Z^(19/3), with the additional nonzero-factor/degenerate-line cases checked. It is limited to large gap and dyadic denominator assumptions; small gap line case is open. Multiplying by all labels and intervals gives Z^(137/3), worse than the raw Z^44 cap. The mere outer number Z^36 alone is not an upper bound on the points.

## 4. Actual finite checks

The supplied exact Fraction script rerun exited 0: 9 eligible real three-prime Carmichael examples, 4 genuine vs 3 spurious relaxed candidates, 384 exact pairs and 277 exact triples. The raw narrative 22/5 is not the rerun result. Root's separate strict-window enumeration found 38 spurious and 49 genuine candidates over its deterministic small boxes and established the strict-interior example above; it is finite evidence, not proof of any asymptotic claim.

Independent internal audit passed these restricted statements. No external human review or novel global exponent is claimed.
