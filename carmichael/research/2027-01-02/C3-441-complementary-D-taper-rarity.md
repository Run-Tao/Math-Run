# Complementary D-projective taper and all-center leading-linear rarity

2 Jan 2027. The complementary D-jet in Gemini R4 ST12b is valid. We combine it with independently audited C3-435 subdiscriminants/high-multiplicity exclusion to obtain a new actual rare-pair count independent of centers, on the dual selected partial-multiplicity regime. No new global exponent or endpoint claim.

Notation: a,b coprime, L=a+b,v=ab,D=v²,E=L²−v,Q=L(c0+x)+v. QR=Dk+E, P*=(-Q0/L,-E/D) in x,k coordinates. Dyadic exponents α,β,γ,μ,K=μ−α>0; D0=2α+2β. Center c0~X^γ, width X^u. G(x,k) primitive integral bounded degree, multiplicity r at P*. Write j=deg_k G and choose nonzero A_h(x)=[k^{j−h}]G for 0≤h≤j, h<r. Put ρ=r−h, s=deg A_h. H_actual is scaled coefficient log-height in x,k radii X^u,X^K.

## 1. Exact dual taper

Let y=1/k, F_D(x,y)=y^j G(x,1/y). At P*'=(x*,y*)=(-Q0/L,-D/E), F_D has multiplicity r (coordinate change locally invertible and y_*≠0). At any prime p|D, L,E units; x* and y* local integral. The h-th Hasse y-derivative has multiplicity ≥ρ. Evaluate y=0=y*+D/E and x=x*+D T, giving
 A_h(x*+D T)/D^ρ ∈ Z_(p)[T].
If s<ρ, inversion as in C3-435 gives D^{ρ−s}|content(A_h), hence
 H_actual≥(j−h)K+s u+(ρ−s)D0−o(1).
For s≥ρ and s≥2 let δ=s−ρ. Assume H_actual≤(j−h)K+s u+e, e≥0. Thus ||A_h(X^u x)||≪X^{s u+e}. Apply C3-435 §§2–3 with modulus L replaced by D and variable scale K by u. For every l=2,...,s,
 D^{(l−δ)_+(l−δ−1)_+}|Δ_l(A_h),    |Δ_l(A_h)|≪X^{l(l−1)u+2(l−1)e}.
Consequently choose integer q with δ+2≤q≤s, M=ceil(s/(q−1)), λ_D=D0−u>0. If
 q λ_D>2δ D0+2e,    M λ_D>δ D0+e                         (strict margins),
then vanishing of high subdiscriminants and the nonlinear factor disc/content argument force a primitive rational linear factor of multiplicity m≥M. These deductions are exactly the audited C3-435 proof and require no condition on full x-degree or j beyond the selected coefficient/taper.

## 2. Dual residue condition across all centers

Write the factor in centered coordinates r1 x+s1 with r1>0, primitive, and in absolute coordinates r1 c+t1 with t1=s1−r1 c0. Write A_h=c_g(r1 x+s1)^m G_1, G_1 primitive degree s−m; set U=log_X max(r1,|s1|X^(−u)), g0=log_X|c_g|. Mahler multiplicativity gives g0+m U≤e+o(1). At p|D, by primitivity of the linear form, its content after x→x*+DT is min(v_p(D),v_p(r1 x*+s1)): if p|r1 the constant is a unit, otherwise the T coefficient has exactly v_p(D). Since x*=-c0−v/L and L is a unit,
 v_p(r1 x*+s1)=v_p(L t1−v r1).
The complementary factor content is at most (s−m)v_p(D). The taper therefore gives the exact divisibility
 D^{m−δ} | c_g (L t1−v r1)^m.                           (A)
Assume M>δ and M≥2δ. Put κ=m−δ≥1.

If t1=0, primitivity forces r1=1. Then (A) yields
 v^{m−2δ}|c_g
and this is impossible if M>2δ and e<(M−2δ)(α+β), with strict margin. Alternatively t1=0 implies s1=r1 c0 and U≥γ−u−o(1); it is impossible if e/M<γ−u. Require either one of these sufficient conditions to remove t1=0. No unconditional exclusion is asserted absent them.

Now t1≠0. Set G0=gcd(v,|t1|) and M0=v/G0. For p|v write b=v_p(v)>0,w=v_p(t1). If w<b, L is a unit and v r1 has valuation ≥b>w, so v_p(Lt1−vr1)=w exactly. Thus (A), v_p(D)=2b, and m≥2δ imply
 2κ(b−w) ≤ v_p(c_g)+(m−2κ)w = v_p(c_g)+(2δ−m)w ≤ v_p(c_g).
If w≥b then the residual valuation of v/G0 is zero. Hence
 M0^{2κ}|c_g,    G0| |t1|.
The key point is that v=ab itself is now the modulus counted by a divisor of t1 and a residual bounded by the scalar content; no pre-fixed a is needed.

## 3. Exceptional pair count

Although the coefficient norm is centered, t1=s1−r1 c0 obeys |t1|≪X^{U+γ} across ALL centers c0~X^γ (since u<γ). For fixed (r1,t1), g0 dyad, and m (bounded degrees), choose divisor-many G0|t1 and at most X^{g0/[2(m−δ)]} values of M0. Then v=G0 M0 has divisor-many possible pairs a,b. Count r1,t1 by X^{2U+γ+ε}; dyad logs satisfy g0+mU≤e+o(1). Thus the exceptional PAIRS exponent is at most
 γ+e max(2/m,1/[2(m−δ)]) ≤ γ+2e/M,
since m≥M≥2δ. Count ALL genuine tuples on each pair by k~X^K and divisor-many Q|Dk+E>0. Final rare all-label count:
 X^{γ+K+2e/M+ε}.                                       (B)
This uses no curve or center counting multiplier, and no assumption t1 or c0 is fixed. Compare original L-side C3-435 exponent α+2K+2e/M for δ=0; the dual base γ+K is smaller whenever μ=α+K>γ.

## 4. Uniform sufficient regimes

For target z, suppose λ_D=D0−u>0 and W_D=z−γ−K>0. In full selected dual taper multiplicity δ=0, q=ceil(sqrt(s)), M≥sqrt(s), and
 e=(sqrt(s)/4) min(λ_D,W_D,α+β)
satisfy all strict subdisc/nonlinear/rareness inequalities: e<M(α+β) excludes t1=0, M≥2, (B) exponent ≤γ+K+W_D/2<z. For selected partial δ>0 with δ D0≤sqrt(s) λ_D/8, choose instead e=(sqrt(s)/8) min(λ_D,W_D,α+β). Then q≥δ+2, M>2δ since δ≤sqrt(s)/8, both force conditions hold, e<(M−2δ)(α+β), and (B) exponent ≤γ+K+W_D/4<z. In both regimes, outside the exceptional pairs H_actual>(j−h)K+s u+e. This is a degree-growing height mechanism on the dual side, not an optimization of global exponent fractions.

Limitations: a nonzero A_h with s≥2 and stated taper conditions; if δ is large one cannot force sufficiently high repeated multiplicity; in the critical (i,j,r)=(2r,r,r) with A_j degree 2r, δ=r and m≥2δ would require a pure power, not generally forced. When t1=0 is not excluded the pure c power family can obey the D-jet without rarity (c^{2r} at ρ=r), exactly why a naive blanket dual rare-pair claim would be wrong. No automatic elimination of disc(A)=0 or all persistent curves. Independent surface/nonpersistent obstruction remains.

## 5. Gemini R4 Track1 audit summary

ST12a Newton polygon discriminant formula PASS: lower convex hull under convex coefficient valuation bound and Abel summation prove exact all-prime formula; s<ρ also follows direct coefficient content. Sharp examples need clear k* denominators by p-units and choose enough distinct residues at p (p>r alone insufficient if extra roots exceed p−1). They show local coefficient-lattice sharpness, not existence of actual irreducible curves. ST12b L-jet and D-jet PASS, with multiplicity referring to 2-variable Hasse derivative before evaluation. ST13 corrected resultant content bound PASS for nonzero discriminant; p-adic counterexample P(k)=k²−22k+746 at a=3,b=22 gives content valuation 4 exactly. Linear rare count PASS and subsumed by C3-435. Claimed nonlinear intermediate gap for (d,m,r,s)=(2,2,4,4) at balance actually closed by independently audited general full-multiplicity deficit theorem e<2(β−K)=4/21, exactly the ordinary discriminant threshold for r=4. ST13b H_L and H_D apply only respectively to nonzero leading discriminants, so cannot be used on all curves without separate repeated-root counts; dual H_D is redundant at stated balanced full-width critical family. P_unif(p), min 2/(357r) correct under limiting u=γ. The claim that P≤0 requires e≥r(β−K) is false: the exact inequality is
 e/r ≥ ((p−1)^2/7+2/21)/(2p−1),
minimized at p=(1+sqrt(11/3))/2≈1.4574, threshold ≈.06533<2/21. E.g. e=.07r,p=10/7 already P<0. Not an endpoint proof and not a count on both discriminant-zero cases. Raw Gemini file remains unuploaded.


Independent internal mathematical review completed, within stated hypotheses and limitations. This does not establish the global 1/3 endpoint; external human review pending.
