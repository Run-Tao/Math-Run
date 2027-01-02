# C-local short-gap projection as an exact centered square with both axes controlled

January 2, 2027. New exact factorization and two proved axis bounds for the single-physical-factor short-k projection. The double nonzero harmonic remains open. All claims concern a positive necessary enlargement of actual full rows; no independence or additional full-period distribution is asserted.

## 1. Exact joint residue and shifted inverse

Let actual positive coprime b,c in B,C dyads, q=bc, s=b+c. Fix distinct a1,a2~A, units q; no mutual a gcd restriction is needed for the following algebra. L=a1 a2, d=a2−a1, H=a1+a2. With M≪q, K≪c and Q≫A², actual full pairs supply signed integer δ=m2−m1, u=k2−k1, t=(Lδ−d)/q≠0. Their actual full equations imply
 q t+d=Lδ, st=L u+d m1−a1 δ,
and by weak m1 congruence
 L u≡t b+d bbar_c+d H Lbar_c (mod c).
This is exactly the necessary c-local projection of the reviewed single-factor gap lemma, with |δ|≲M, |u|≲K, |t|≲T=A²M/Q. Multiply by ACTUAL factor c before canceling L (unit c²) and use cbt=Lδ−d. This gives
 δ−c u≡d Lbar_(c²)−c d overline(bL)_c−c d H overline(L²)_c (mod c²)
       ≡φ(a1)−φ(a2) (mod c²),
 φ(a)=abar_(c²)−c(overline(ab)_c+overline(a²)_c)
     =(1−c bbar_c) overline(a+c)_(c²).
Meanwhile raw q-difference congruence gives δ≡abar1−abar2 mod b, and the reduced mod-c version is already implied by this c² congruence. Conversely these two congruences imply q|Lδ−d and the c-local u residue above: form actual integer t from q, then reverse the identity mod c² and divide the actual factor c. For distinct a labels, t cannot be zero since |d|<L. Its size is O(T). No gcd(d,c), gcd(t,c) or gcd(a1,a2) was assumed, and only physical a,b,c units are needed.

Let P=b c²; choose integer λ≡0 mod b, 1 mod c². Put V=cλ, U≡1 mod b, U≡1−c bbar mod c², so U is a unit P and V²≡0 mod P. The complete projection is the one product congruence
 δ−V u≡Ψ(a1)−Ψ(a2) (mod P),                    (1)
 Ψ(a)≡abar_b mod b, Ψ(a)≡φ(a) mod c²,
 Ψ(a)=U overline(a+V)_P.
CRT here uses gcd(b,c)=1, nothing about a labels mutually. Conversely (1) with the short δ,u intervals is EXACTLY the c-local necessary projection (not converse to the full row). At fixed physical factors and distinct labels, the raw lift δ is unique in the short M interval modulo q, and u unique in the short K interval modulo c. Retain physical units and dyads. If focusing coprime a labels, it is permissible to enlarge to all distinct a-label pairs BEFORE the following positive expansion; no arbitrary off-diagonal gcd mask may be dropped after a signed factorization.

## 2. Exact finite Poisson product, diagonal subtraction and two frequency coordinates

Take fixed compact smooth nonnegative w,v at least one on the genuine normalized δ,u windows. They may also have nonnegative real Fourier transforms: take convolutions of a nonnegative compact smooth bump with its reflection, with support sufficiently broad and multiply by a fixed constant so the convolution majorizes the genuine bounded interval. Denote w_M(δ)=w(δ/M), v_K(u)=v(u/K), with widths <q,c respectively for sufficiently large X. At fixed b,c include a fixed nonnegative bounded a cutoff W_A(a) (equal 1 on required dyad), unit q. We use the same cutoff on both labels, so the positive count over a1≠a2 is an upper bound on any genuine subset. At fixed b,c let
 S_P(n)=Σ_{a~A, (a,q)=1} W_A(a) e_P(n Ψ(a)),
 D_A=Σ_a W_A(a)^2,
 D_M(n)=Σ_δ w_M(δ)e_P(nδ),
 V_K(ν)=Σ_u v_K(u)e_c(−ν u).
The exact positive projected count over distinct labels is
 Σ_{a1≠a2} W_A(a1)W_A(a2) Σ_{δ,u} w_M(δ)v_K(u) 1_{(1)}
 = P^{-1} Σ_{n mod P} D_M(n) V_K(n bbar_c)
                       (|S_P(n)|²−D_A).                    (2)
The ν argument follows V/P=λ/(bc)=bbar_c/c modulo 1, since λ=b·bbar_(c²).
Signs follow by e_P(n[δ−V u−Ψ1+Ψ2]); the a-square is exact.
The weights D_M,V_K are nonnegative real by ordinary Poisson:
 D_M(n)=M Σ_l what(M(l−n/P)), V_K(ν)=K Σ_l vhat(K(l+ν/c)).
Identical labels contribute the EXACT subtraction D_A on every n. In the original count the diagonal has δ≡0 mod q ⇒ δ=0, u≡0 mod c ⇒ u=0, so the removed mass is w(0)v(0)D_A. It cannot be bounded together with the target: total physical diagonal scale AQ=Z45 exceeds Z34. Nonnegative coefficients in (2) do NOT imply each centered summand has a sign.

Take centered reps n modulo P, ν≡n bbar_c mod c. Then the integer j=(n−bν)/c is well defined, with n=bν+cj. Smooth decay and polynomial population permit truncation |n|≲X^η P/M, |ν|≲X^η c/K, hence |j|≲X^η q/M (since bν≪P/M at cap). Choose η arbitrarily small and enough Schwartz derivatives for polynomially negligible error, including all aliases in D_M,V_K. On these short coordinates the exact phase is
 S(j,ν)=Σ_a W_A(a) e_q(j abar_q) e_(c²)(ν φ(a)).             (3)
Indeed the c² factor of Ψ uses CRT coefficient bbar_(c²) so n bbar≡ν+c j bbar; reducing φ modulo c gives abar. The b factor n cbar²≡j cbar. Together these j terms are e_q(j abar_q). The natural δ Fourier argument is
 M n/P=M j/q+Mν/c², and V_K uses Kν/c.
Thus (2) is a genuine shared two-frequency centered square with explicit joint selectors. At the cap (A,B,C,Q,M,K,T)=(Z13,Z15,Z17,Z32,Z18,Z5,Z12), j length N_j=q/M=Z14, ν length N_ν=c/K=Z12, P=Z49, joint harmonic boxes contain Z26 modes. Normalization MK/P=Z^−26. The double zero term summed over physical b,c is ≪X^ε Q A² MK/P=Z32, below direct total pair target Z34.

The Mν/c² perturbation is O(Z^−4 X^η), not a replacement by an independent harmonic. If desirable it can be Taylor-expanded rigorously: principal weights are what(M j/q+Mν/c²) vhat(Kν/c). Taylor degree 6 in Mν/c² gives finitely many separated weights, with weighted normalized error ≪X^ε Q A² (M/(cK))^7=Z30+o(1) on the benchmark. For a direct proof, on the short ν range and arbitrary j, the integral remainder has rapid decay in Mj/q and Kν/c after increasing the derivative order, since M/(cK)≪1. Summing absolute values with prefactor MK/P uses normalized harmonic mass O(1) per b,c. Tail errors can be made negligible by choosing η small and high decay order. The finite Taylor weights need not be nonnegative, even though the exact product coefficients are.

## 3. Uniform actual ν=0 axis (all mutual a gcds)

At ν=0, n=c j spans a complete j modulo q (in the original exact finite expansion). V_K(0)=O(K). Orthogonality in j exactly recovers the weak difference count δ≡abar1−abar2 mod q, multiplied by V_K(0)/c=O(K/C), with identical labels already subtracted. Nonzero signed t as defined above is unique for raw δ,q.

For a fixed distinct pair a1,a2 (possibly with mutual gcd r), let L0=lcm(a1,a2)=L/r, v0=d/r, τ=t/r integer since q unit r. Equation qτ+v0=L0δ has τ≠0. Set g=(v0,L0)=(τ,L0). Thus τ is a nonzero multiple of g, |τ|≲T/r. There are O(T/(rg)) possible nonzero τ (if smaller than 1 the branch is empty), and q lies in one class mod L0/g after dividing actual g and inverting the unit τ/g. As Q≫L0/g there are O(Qg/L0) such q. Factorization gives divisor-many b,c; δ fixed. Raw weak difference count at this fixed label pair is therefore ≪X^ε (T/(rg))(Qg/L0) ≪X^ε M. Summing all O(A²) label pairs and multiplying K/C proves actual ν=0 axis ≤X^ε A² M K/C=Z32. The argument is all-composite and all label gcds, no weak individual m lifts needed.

## 4. Uniform actual j=0 axis by one-factor congruence

At j=0, n=bν, S(0,ν)=Σ_a W_A(a)e_(c²)(ν φ(a)); natural weight what(Mν/c²) vhat(Kν/c). With ε_c=M/(cK)=Z^−4, this is the Fourier transform at Kν/c of the fixed positive convolution v* w_{ε_c}, w_{ε_c}(x)=ε_c^-1 w(x/ε_c). Its support and supremum are uniformly bounded on ε_c≲1. The centered j=0 contribution thus equals, up to polynomially negligible alias/tail errors,
 (M/q) Σ_{a1≠a2} W_A(a1)W_A(a2)
             Σ_{D≡φ(a1)−φ(a2) (c²)} (v*w_{ε_c})(D/(cK)).
This follows by exact ν-Poisson with normalized K/c after extending ν to integers. Specifically for n=bν, principal D weight M what(Mν/c²); the other D aliases negligible since |ν|≤c/2 and M large; U aliases and extension past |ν|≤c/2 negligible since K large. Use fixed-order polynomial population and enough Schwartz decay. The resulting positive count only needs |D|≲cK. All a cutoff masks are retained or positively bounded.

Put d=a2−a1≠0. The exact shifted inverse identity gives
 D(a1+c)(a2+c)≡d(1−c bbar_c) (mod c²).                      (4)
Modulo c this determines D≡d overline(a1a2)_c, so there are O(K) integer D in its short (length O(cK)) interval. The numerator d−D(a1+c)(a2+c) is an actual multiple of c. Divide (4) by that factor c, obtaining
 d bbar_c≡[d−D(a1+c)(a2+c)]/c (mod c).
Writing g=(d,c), the linear congruence determines bbar in one residue class mod c/g if compatible, hence, because all actual b are c-units, determines b in one such class. The physical b interval has O(1+B g/c) possible representatives. No unit d is assumed. Thus for each fixed a1,a2,c, there are O(K(1+B(d,c)/c)) actual b,D candidates. Sum distinct a labels: for each c,
 Σ_{a1≠a2}(a2−a1,c)≪A Σ_{0<|d|≲A}(d,c)≪X^ε A²
by φ divisor expansion and nonzero multiples, no +1 at d=0. Sum c~C gives total ≤X^ε C A² K(1+B/C). Multiply the j=0 prefactor M/q≍ M/Q: total ≤X^ε A² M K/B=Z34, exactly the required cap scale. This is a genuine actual-factor averaged signed axis bound, with all composite c and label gcds. The ξ=0 overlap of the axes has nonnegative value (D_M,V_K nonnegative and |ΣW_A|²≥D_A), so union of both axes is bounded by their sum. No density product is assumed.

## 5. The precise remaining double nonzero target

After these axis bounds, the following genuinely coupled centered short-frequency mean would suffice to show the direct pair target via the positive projection:
 Σ_{physical b,c} (MK/P) Σ_{j≠0,ν≠0}
       what(M j/q+Mν/c²) vhat(Kν/c)
            (|S_{b,c}(j,ν)|²−D_A) ≪X^ε Z34,                 (5)
with actual Schwartz tails as above, or an upper bound for the exact finite version. The exact short phase is (3), Ψ is a single shifted reciprocal mod b c², and the physically distinct labels give exact diagonal subtraction. At cap one may equivalently target Z60 for the weighted raw double-nonzero sum (dyadic prefactor comparable, actual varying powers retained); no absolute-valued complete moment estimate has been proved at that strength. All-label average suffices, not a uniform per-label estimate. The individual axes do not control their covariance, nor does complete n orthogonality give a free period: j and ν are small actual fractions of the moduli. Complete over all n would return diagonal trivially because Ψ injective modulo b (a<b) but the actual weighted window is much smaller. This is not a proof of generic direct pair or global C3.

Independent mathematical AI cross-check passed the stated scope.

Independent mathematical AI review passed the stated sections. No generic double-nonzero or external peer review is claimed.
