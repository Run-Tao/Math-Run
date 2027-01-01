# Fixed-(a,s) crossed-modulus form of the exact first residue

1 January 2027. Algebraic phase reformulation and a restricted low-derivative deletion only. No short-window discrepancy or generic cancellation claim.

Let positive pairwise coprime a,b,c be normalized denominator labels, q=bc,s=b+c,P=a q. The first residue m0 modulo P of the full integer equation satisfies, for any integer h,
    h m0/P ≡ −h s overline{q²}/a−h(a+c)overline{a²c²}/b−h(a+b)overline{a²b²}/c.
The two b,c terms combine modulo q: on multiplying the b-term numerator by c for CRT, it becomes −h[(a+c)overline{a²c}]=−h(overline{a c}+overline{a²}) mod b; s≡c mod b, and similarly s≡b mod c. Thus
    h m0/P ≡ −h s overline{q²}/a−h(overline{a s}+overline{a²})/q.
Here gcd(q,a s)=1 from the masks. Reciprocity gives exactly
    h m0/P ≡ −h s inv_a(q²)/a
       +h inv_{a²}(q)/a²+h inv_{a s}(q)/(a s)
       −h/(a²q)−h/(a s q).                   (1)
The chart fixes a,s while b varies, c=s−b,q=b(s−b). Both a² and a s are smaller than q², but are still linked growing moduli.

If gcd(a,s)=1, split the a s term by CRT:
    h inv_{a s}(q)/(a s) ≡ h inv_a(s q)/a+h inv_s(a q)/s.
Since q≡−b² mod s, the second part is −h inv_s(a) inv_s(b²)/s. The remaining a and a² terms combine via
    inv_{a²}(q+a s)=inv_{a²}(q)−a s inv_{a²}(q²),
and a inv_a(s q) = a inv_a(s) inv_{a²}(q+a s) modulo a². Also q+a s≡(a+b)(a+c) mod a². Therefore
    h m0/P ≡ h(1+a inv_a(s)) inv_{a²}((a+b)(a+c))/a²
       −h inv_s(a) inv_s(b²)/s
       −h/(a²q)−h/(a s q).                  (2)
All inverses in this chart are units; the gcd(a,s)=1 hypothesis is required only for (2), not (1).

Write b=b0+a t, c=s−b. For any unit residue b0 and s−b0 modulo a, the product of shifted denominators equals its t=0 value plus a t(s−2b0) modulo a²; first-order inverse expansion makes the mod-a² phase change by exactly
    −h t(s−2b0) inv_a[b0²(s−b0)²]/a.
Thus the a² term has a high-digit linear frequency in t, with t interval of length O(1+B/A) while b0 ranges modulo a. The s term remains an inverse-square phase along b0+a t modulo s. Joint completion modulus a²s may be much larger than B, so this alone gives no cancellation.

A low derivative sector can nevertheless be deleted absolutely. For each h≥1, choose the signed representative l of h(c−b) inv_a(b²c²) modulo a; restrict |l|≤L. The actual labels satisfy
    a | l b² c² − h(c−b).
This integer is nonzero in the adjacent hard boxes for all l in the retained range: if l≠0 then the first term is ≫B⁴ whereas |h(c−b)|≪H B≪B⁴, and if l=0 then h>0 and c≠b. Thus each fixed h,l,b,c gives divisor-many a. The count is ≪ε X^ε B²(1+L), including l=0. At X=T²¹, A=T^(3−δ),B=T³,M=T^(4+δ/3), H=A B²/M=T^(5−4δ/3), choose L=T. Then the sector has O(X^ε T^7) absolute count per h, and hence stays at the endpoint budget under a height-one Fejér majorant with O(H) frequencies of coefficients O(1/H). Negative h is symmetric. This is a deterministic phase-sector deletion, not a statement that every small m0 label belongs to this sector. Generic |l|≫T, or the interaction of the two moduli in (2), is unproved.
## Independent audit
The arithmetic and coordinating lanes checked CRT and reciprocity signs, the scope of the additional coprimality premise, high-digit shift, low-derivative divisor count including zero, and adjacent Fejér scale. PASS. No generic discrepancy bound is claimed.

## Combined inverse for all overlaps of a and s (new algebraic appendix)

Let d=gcd(a,s), C=(a+s)/d, L=a²s/d=lcm(a²,as), and Q=q+as, distinguishing Q here from dyadic scale notation. All q and Q are units modulo L since q is coprime to a,s and Q=q+as. Combining the three reciprocal phases in (1) using a common modulus L gives the numerator
    h[C overline q−(a s²/d) overline{q²}].
Indeed L/a²=s/d, L/(as)=a/d, and (L/a)s=a s²/d. Since (as)² is divisible by L and C a s−a s²/d=L, this equals h C overline{q+as} modulo L by the first-order inverse expansion. Thus without any gcd(a,s)=1 assumption,
    h m0/P ≡ h C overline Q/L−h(a+s)/(a²s q) (mod 1).
The numerator C is coprime to (a/d)(s/d); hence gcd(C,L)=gcd(C,d²), and the modulus can be further reduced by this common gcd if desired.

For a genuine positive hard-box first residue m=m0, write h_high=ak−m. The original full-k identities are h_high q=a m s+a+s and h_high Q=(1+a²k)s+a. As d divides a,s and q is a unit modulo d, d divides h_high. Put r=h_high/d. Then
    r q=(as/d)m+C,     r Q = C+L k.
In the comparable hard boxes h_high≈AM/B and r≈AM/(Bd), whereas L≈A²B/d. Since r/L≈M/(AB²)≪1, this positive r is the canonical least residue of C overline Q modulo L. Conversely, requiring this small positive residue with the true Q=b(s−b)+as gives the exact high digit k=(rQ−C)/L, but m determined by r q−C must still satisfy its original integrality/unit conditions when using a relaxed count. For an upper bound retaining only rQ=C+Lk and actual b,c is harmless. For the true first-residue phase, the ordinary rational correction is exact and tiny as before.

Large gcd(a,s)=d may be deleted by a simpler, standard divisor count: for each d≥D, a,s are multiples of d, hence O(AB/d²) pairs (if the ranges contain any); choose k in O(K) ways and Q|(1+a²k)s+a with divisor-many possibilities, then q=Q−as and actual factor labels from sum and product. Therefore total ≪X^ε ABK/D≈X^ε MB/D. Taking D≥ρ^(−1/3), ρ=A/B, costs the target MBρ^(1/3). This is a restricted deletion; smaller overlaps remain in the combined chart and must not be ignored. No uniform average over the quadratic Q values is asserted.

Independent review PASS for the combined inverse (including arbitrary overlaps), exact positive residue, relaxed-count direction, and large-gcd deletion. No full discrepancy estimate.
