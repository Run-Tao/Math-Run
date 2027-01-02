# C3-414 — Prime/prime high-band covariance: exact local curves and the incomplete-length barrier

January 2, 2027. This examines the genuine prime conductor subfamily of the Wave54 HB signed high-n problem, not a further cut based on factorability. It gives a complete twisted n-shift correlation theorem, including all twists, and explains a precise obstacle to using that theorem alone at the required incomplete length. No closure of the high-band sum is asserted.

## 1. Exact n correlation as a rational curve

Let p>=5 be prime. There are two local models:
  F_1(x)=1/x² on x!=0;
  F_2(x)=1/[ (x-c)²-c² ] on x!=0,2c, where c!=0 mod p.
For F_2, this is exactly -1/[x(s-x)] with s=2c in the HB character, up to harmless nonzero CRT multipliers. Either F may also be multiplied by a fixed nonzero field element; equivalently the parameters d,v below rescale.

Set W_F(n,k)=p^(-1/2) sum_{x in D} e_p(nF(x)+kx), and for d,k,l,v mod p put
 C_F(d;k,l;v)=sum_{n mod p} W_F(n,k) conj(W_F(n+d,l)) e_p(v n)
 = sum_{x,y in D:F(y)-F(x)=v} e_p(-d F(y)+kx-ly).        (1)
This is exact orthogonality in n; no independence of shift or additive modes is used. In particular, if d!=0 mod p, for BOTH models and every k,l,v,
          |C_F(d;k,l;v)| << sqrt(p).                     (2)
If v!=0, the same holds for d=0 whenever at least one of k,l is nonzero. These are complete n covariance estimates, not bounds on the incomplete n average.

## 2. Proof of the finite-field covariance

For v=0, the first model has y=x or y=-x. These branches are disjoint because x!=0 and p odd. Therefore
 C_F1(d;k,l;0)=K_1(-d,k-l)+K_1(-d,k+l),
 K_1(D,h)=sum_{x!=0} e_p(D/x²+h x).
The second model has y=x or y=2c-x, intersecting only at x=y=c, so
 C_F2(d;k,l;0)=K_2(-d,k-l)+e_p(-2c l) K_2(-d,k+l)
                        -e_p(-d F_2(c)+(k-l)c),
 K_2(D,h)=sum_{x!=0,2c} e_p(D F_2(x)+h x).
If d!=0, the fixed-order poles (order 2 in F1, order 1 in F2) cannot be removed by the linear h x term. Their orders are not divisible by p. The standard Weil bound for additive rational-function sums gives O(sqrt(p)) in both cases, uniformly in h. At d=v=0, the displayed branch formula identifies all the usual linear-frequency diagonals; no blanket square-root bound in that exceptional case is claimed.

For F_1 and v!=0 put r=1/x, t=1/y. Then t²-r²=v. The conic is parametrized by w=t-r!=0, with r=(v/w-w)/2, t=(v/w+w)/2. Exclude r t=0 as required by D. Its phase in (1) becomes
 -d t² + k/r - l/t.
For d!=0 it has a genuine double pole at w=0 (also at infinity), since the last two terms vanish there. If d=0 and k or l is nonzero, one of the corresponding inverse terms has a genuine simple pole: their finite pole sets w²=v and w²=-v are disjoint over the algebraic closure because v!=0 and p odd. Thus this rational phase is not a constant plus an Artin-Schreier difference (a rational function R^p-R has all pole orders divisible by p). The fixed-degree additive Weil bound yields O(sqrt(p)); exclusion of finitely many additional removable points changes this only by O(1).

For F_2 write X=x-c, Y=y-c. Its v!=0 curve is
         Y² = [(1+v c²) X² - v c⁴] / [v X²+1-v c²].       (3)
The two numerator/denominator quadratics have no common root, because substituting X²=c²-1/v into the numerator gives -1/v. This rational function is not a square in the algebraic closure's rational function field: if v c² differs from ±1, both quadratics have simple distinct roots; if v c²=1, the denominator has a double zero at0 but the numerator has simple roots; if v c²=-1, the numerator is the nonzero constant c² and the denominator has simple roots. Thus the curve is absolutely irreducible. Its smooth projective normalization is a double cover of the X-line, branched at at most four points (odd-order zeros/poles), hence genus at most one by the elementary quadratic cover genus formula. The removed affine poles and any singular-to-normalization discrepancies involve only O(1) points since the degree is bounded.
The phase in (1) is
      -d/(Y²-c²)+k X-l Y+(k-l)c.
If d!=0, at X=c (or -c) the denominator on the right of (3) equals1, and Y=±c is nonzero. The projection to X is unramified there. The derivative of the right-hand side with respect to X at X=c is 2c!=0, because the Möbius map Z -> c²+(Z-c²)/(1+v(Z-c²)) has derivative1 at Z=c². Hence Y²-c² has a simple zero and the phase has a genuine simple pole. If d=0 but k!=0, over X=infinity the function Y is finite (its square tends to (1+v c²)/v), whereas X has a pole of order 1 or2; no cancellation by lY is possible. If d=k=0 and l!=0, at a finite root of v X²+1-v c² the function Y has a pole, whose order is 1 or2 by the degree-two cover; the numerator is nonzero there. Thus in each claimed case the phase has a pole of order prime to p. The additive Weil bound on this nonsingular curve of genus <=1 and bounded number/orders of poles gives O(sqrt(p)), uniformly in all parameters. This is the usual curve version of the same Weil estimate; it does not require uniformity of prime-distribution data. Equations (1)–(2) follow.

## 3. Mixed prime conductors and the actual two-phase completion

Restrict to true a prime ~A, s=b+c prime ~B, (a,n)=1, A=X^(16/160), B=A^(3/2) up to constants, and n<=H~A. Then a and s are distinct and coprime. By exact reciprocity, ignoring no character, the row phase is
 e_a(-n inv[b(s-b);a]) e_s(n inv[b²;s])
             e( n(1/a+1/s)/(b(s-b)) ).
The final factor has total variation O(1) in b on its actual compact comparable support, and is a tiny normalized perturbation in n. It can either be retained as a weight in the following Fourier expansion or handled separately by Abel/integration by parts. The pairwise unit masks are already included in the domains of the F_i.

For each fixed a,s the normalized local transforms W_2 on a and W_1 on s are those above. Their inverse discrete Fourier expansions in b are exact. For example, after separating any smooth interval/correction weight w(b,n),
 sum_b w(b,n)e_a(-n inv[b(s-b);a]) e_s(n inv[b²;s])
 = (a s)^(-1/2) sum_{k mod a,h mod s}
       W_{F2}(n,k) W_{F1}(n,h) sum_b w(b,n)e(-b(k/a+h/s)).
Here F2 uses c=s/2 mod a, which is nonzero. For a sharp compact b interval, the final sum without the tiny arch correction has size O(min(B,||k/a+h/s||^-1)); smooth weights with scale B instead concentrate on ||k/a+h/s|| ≲1/B with arbitrary smooth tails. In particular the main linked modes satisfy h ≈ -ks/a modulo s, and cannot be treated as two independently summable harmonic weights. At n unit modulo a and 0<n<s, each W is O(1) by the additive Weil bound. This gives the familiar unsigned local completion scale sqrt(a B) for a fixed n, not the desired signed n-average.

For ANY four fixed additive labels k,l mod a and h,j mod s, form the genuine cross-n product sequence W_{F2,a}(n,k) W_{F1,s}(n,h), periodic modulo a s. Compare it with the analogous second pair in n+d. For 1<=|d|<min(a,s), complete its difference correlation over n mod as with ANY additive twist. CRT and (1) factor the sum into two local twisted covariances (twist coefficients are multiplied by units), so its absolute size is O(sqrt(as)), by (2). In particular all nontrivial short shifts enjoy a full square-root complete-period bound, not just the unshifted correlation. The statement is a complete arithmetic result for the actual prime local factors; no factorability of a or s is invoked.

## 4. Precise limitation of scalar n differencing + absolute completion

Completing an incomplete n interval of length O(H) with bounded-variation weight by the above uniform twist bound costs at most O(sqrt(as) log(as)) per fixed shift and fixed additive labels. At HB this is A^(5/4+epsilon), whereas H~A. Thus the bound is worse than the elementary O(H) from the O(1) normalized local factors on the original unit range. Even granting all the complete twist estimates, the elementary van der Corput step
   |sum_{n in I} F(n)|² << H²/L + (H/L) sum_{1<=d<=L}
                    |sum_{n in overlap} F(n+d) conj(F(n))|
with L<=H short shifts cannot give a power saving from these particular upper bounds: their minimum with O(H) is still O(H). Nonunit n can be treated separately (at most constant many in each n-range at prime a); they are not used as a purported lower-bound counterexample. The q-van der Corput option of using progressions stepped by one prime factor cannot peel a useful shorter period here, because the smaller prime a is already of order H and the larger s is much bigger. This is a quantitative limitation of these specific completion/differencing estimates, NOT a lower bound for the true signed sum or a no-go for all high-moment or bilinear methods. To advance the remaining signed high-band target, one must in particular retain cancellation over the actual linked (k,h) harmonics, the varying a,s, or use a genuinely incomplete cross-n result sharper than uniform completion. No arbitrary independent n/s model was substituted.

External theorem used: standard Weil bound for a nontrivial additive character summed over points of a smooth projective curve over a prime field, with bounded genus and pole divisor, where nontriviality is certified by a pole order prime to p. All changes of variables, exceptional parameters, and relevant genus/poles are given above; no numerical tests constitute the proof. Independent internal review requested.

## 5. Actual shared integer harmonic and joint two-dimensional covariance

The linked modes in §3 can be represented by one true integer harmonic, rather than independent k,h. This is most transparent for a fixed smooth nonnegative enlargement of the positive b,c box. Such an enlargement of the stated positive geometric majorant is legitimate for an upper bound; the prior low-pass argument still holds because the new weights are bounded and supported in fixed enlarged dyadic intervals. It need not be identified with an arbitrary sharply selected signed harmonic sum. At each s put W_s(b/B)=W(b/B,(s-b)/B), compactly supported in fixed positive comparable intervals for both factors. Include the exact arch correction in w_{a,s,n}(x)=W(x,(s/B)-x)e(n(1/a+1/s)/(B² x(s/B-x))). Its fixed normalized x derivatives are bounded uniformly here and its n/H derivatives are also bounded. Period completion/Poisson in b gives exactly
  sum_b w_{a,s,n}(b/B) e_a(n F2(b)) e_s(n F1(b))
   = (B/sqrt(as)) sum_{r in Z} w_hat_{a,s,n}(r B/(as))
                 P_a(n inv(s²;a), r) Q_s(n inv(a²;s), r),         (4)
where P_p(t,r)=p^-1/2 sum_{x!=0,1} e_p(-t/[x(1-x)] +r x), Q_p(t,r)=p^-1/2 sum_{x!=0} e_p(t/x²+r x).
To check (4), use CRT on the complete b-transform with coefficient r/(as), which contributes linear coefficients r inv(s;a) and r inv(a;s) respectively. The substitutions b=s x mod a and b=a x mod s eliminate those inverses in the linear coefficients, and insert inv(s²;a) and inv(a²;s) in the corresponding n coefficients. No approximation or mixing of mods is involved. Positivity of the physical majorant is used only in choosing W; the signed n,r sum is not replaced by a positive Fourier coefficient sum. Smooth Fourier tails truncate |r|<=X^epsilon a with arbitrary power-small error (any sufficiently large fixed derivative order), and the normalizing prefactor has size B/sqrt(as) asymp sqrt(B/A). Thus the true average in (4) has two shared integer coordinates n,r both of length O(A), with simultaneous true inverse-square dependence through a,s.

There is an exact joint covariance theorem on this full finite two-dimensional plane. For either fixed-degree local curve function F used in §1 (including the fixed c=1/2 specialization of F2 and any nonzero field multiplier), define W as before. For n-shift d, harmonic shift e, and twist (v,w), one has
  sum_{n,k mod p} W(n,k) conj(W(n+d,k+e)) e_p(vn+wk)
    = p sum_{x,y in D: F(y)-F(x)=v, y-x=w} e_p(-d F(y)-e y).       (5)
This follows by expanding the normalized finite traces and applying the two independent exact orthogonality relations. If w!=0, the rational function F(x+w)-F(x) is nonconstant, because translation by a nonzero field element cannot preserve its one- or two-pole set for p>=5. Its fixed-degree equation with value v has at most four solutions, by clearing the two denominators. Thus (5) has magnitude at most 4p, uniformly in all shifts when w!=0. If w=0 and v!=0 it vanishes. If v=w=0, (5) is p times sum_{x in D} e_p(-dF(x)-e x), of size O(p^(3/2)) when (d,e)!=(0,0) and exactly p #D if d=e=0. For nonzero d the genuine original pole persists; for d=0,e!=0 use the elementary sum of a nontrivial linear character, with at most two excluded points. These estimates also hold for arbitrary nonzero coefficients multiplying n in the trace, by replacing d,v with their fixed scalar multiples; the shared k variable in (4) is already exact.

For the actual prime/prime product of traces in (4), CRT yields the product of these local joint covariance formulas over the two independent primes a,s, for all fixed joint shifts and twists. This exposes the short rectangular n,r average in a simple arithmetic form. At HB the number of labels a,s is O(A B), the n,r ranges cost A² up to subpower, and the prefactor is sqrt(B/A). An absolute bound on the normalized trace values therefore gives exponent A^(19/4)=X^(76/160) before any savings; the desired 69/160 asks for a power A^(7/16) from the actual trace product average. The prime local complete square-root bounds on all nonzero-twist joint covariances do not alone supply it: even when both primes have w!=0, the generic complete mixed bound is O(as)=A^(5/2), while the actual rectangular area is only A². Absolute two-dimensional completion of the covariance has at best this scale times logarithms/subpower weights, worse than the trivial incomplete correlation bound A² on the unit range. The anomalous zero twist is larger, not smaller. This is a limitation of using only these uniform complete absolute bounds, not a lower bound for the actual jointly signed correlation. A future proof would need to retain the covariance phases/fiber positions across dual twists, or average the genuine scaled trace products over a,s rather than assume those parameters independently random.



Independent mathematical cross-check and root review: PASS for §§1–5, including all nonzero-shift complete local covariances, exceptional curve parameters, genuine pole orders, joint covariance and the exact single common dual harmonic in the actual Poisson transform. The complete estimates by themselves are too weak for the actual incomplete rectangle; no lower bound on the real signed sum, no unproved cancellation, and no endpoint or global novelty claim. Internal AI review only.
