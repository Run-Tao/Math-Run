# Exact noncollinear primitive normal content and affine-area fibre geometry

January 2, 2027. Independently internally cross-audited working result. This concerns actual full-integer triple neighbours in one (b,c) fibre of Codex-26 (2). It gives a height/divisibility theorem and a genuine small affine-area pair-to-triple reduction, not the full factorial-triple endpoint.

## 1. Actual identities and primitive normal

Take positive pairwise coprime a_i,b,c with distinct a_i, b<c, q=bc, s=b+c, and positive integers m_i,k_i obeying
  k_i a_i q = m_i(q+a_i s)+a_i+s.
Set h_i=a_i k_i−m_i>0 and n_i=a_i m_i+1. Then
  a_i=q h_i−s n_i,     n_i+a_i h_i=a_i² k_i+1.
In particular gcd(a_i,n_i)=1 and gcd(h_i,n_i)=1: any common divisor of h_i,n_i divides a_i. Let v_i=(h_i,n_i), t_ij=det(v_i,v_j), oriented, and g=gcd(|t_12|,|t_13|,|t_23|)>0. Each t_ij is nonzero, since proportional integral primitive rows of positive coordinates would be equal and then a_i=a_j. Set the signed primitive normal
  r=(r_1,r_2,r_3)=(t_23,−t_13,t_12)/g,
  E=r_1+r_2+r_3.
Then r·h=r·n=r·a=0 and
  e:=det(v_2−v_1,v_3−v_1)=t_12+t_23−t_13=gE.
Noncollinearity means E≠0. The r_i are nonzero and pairwise coprime exactly. Indeed for any i a unimodular integral column change sends primitive v_i to (1,0); the gcd of its two minors is the gcd of the other rows' second coordinates and divides the third minor. Thus gcd(t_ij,t_ik)=g for every i, proving pairwise coprimality after dividing by g. No relaxed difference-only data are claimed to have this stronger actual mask.

## 2. Exact content/height theorem

Let
  D=gcd_{i<j} |r_i r_j(a_j−a_i)| >0,     K_r=Σ_i r_i k_i.
Then
  D² | E³                                                    (1)
as integer divisibility (absolute values equivalently). This holds for all primes, all a_i mutual gcds, and all g, using the actual full n_i relation.

Proof. Take integers z_i with Σ z_i r_i=1 and a_*=Σ z_i r_i a_i. For every i,
  r_i(a_i−a_*)=Σ_j z_j r_i r_j(a_i−a_j)≡0 mod D.
Since r·a=0 this implies E a_*≡0 mod D. Also, summing n_i+a_i h_i=a_i² k_i+1 against r_i and using r·n=0 gives
  Σ r_i a_i h_i = Σ r_i a_i² k_i + E.
Here Σ r_i a_i h_i≡a_* Σr_i h_i=0 mod D, and Σr_i a_i² k_i≡a_*² Σr_i k_i mod D. Thus
  D | E a_*,      D | (E+a_*² K_r).                            (2)

For a prime p^v||D, set e_p=v_p(E) (finite since E≠0). If e_p≥v, then 2v≤3e_p immediately. If e_p<v, the second congruence (2) implies a_* and K_r are nonzero and
  e_p=2β+κ,    β=v_p(a_*), κ=v_p(K_r)≥0
because summands congruent modulo p^v with first valuation below v have equal valuation. The first congruence gives v≤e_p+β, hence 2v≤3e_p−κ≤3e_p. This proves (1), including p=2 and all possible r valuations. The pairwise-coprime r assertion is not needed for (1), only primitive gcd(r_i)=1. If D has p with e_p=0, then v=0; the theorem controls powers, not just radical support.

A useful exact matrix form: let U be any 3×2 integral basis matrix for the saturated lattice r^⊥∩Z³, oriented so its signed 2×2 minors equal r. (Such an orientation follows from primitivity of r.) Write a=U A, h=U H, n=U N with two-coordinate integer vectors. The actual determinant det(H,N)=g in that orientation. Define M_r=Σ r_i U_i^T U_i (row vectors U_i). Then
  det M_r=Σ_{i<j}r_i r_j det(U_i,U_j)²=r_1 r_2 r_3 E≠0
by Cauchy−Binet. The full equation is
  A^T M_r H=Σ r_i a_i² k_i+E.
Moreover gcd((M_r A)_1,(M_r A)_2)=D: since U^T w with w=(r_i a_i) is evaluation of w on the saturated lattice r^⊥, its content equals the content of r∧w (complete primitive r to a unimodular coordinate system, or use cross product of the columns of U equal r). Thus the nonzero primitive direction of the possible h-vector affine line, for fixed r,a,k, has components ±r_j r_k(a_k−a_j)/D, i≠j≠k. Its sup norm is
  max_{j<k}|r_j r_k(a_k−a_j)|/D
  ≥ max_{j<k}|r_j r_k(a_k−a_j)|/|E|^(3/2).
Consequently in any h-box of side H, that line has at most 1+O(H D/max|r_j r_k(a_k−a_j)|) integer points. This is exact geometric height from the actual full-integer equations; it is not a uniform density bound for varying k or r.

One additional rank observation: for fixed U,A,k_i, any candidate H must lie on the above nontrivial affine line; N is then determined by two rows of n_i=a_i²k_i−a_i h_i+1. Along the line N depends affinely on H. The determinant det(H,N)=g gives a genuine quadratic, never identically zero: in row coordinates h_i,h_j for an independent pair, the line direction has both coordinates nonzero (distinct a_i and nonzero r_i); corresponding n-coordinate derivatives are −a_i dh_i, −a_j dh_j, so coefficient of parameter squared in det((h_i,n_i),(h_j,n_j)) is (a_i−a_j) dh_i dh_j≠0. At most two real H locations. Again no claim of a global count.

## 3. Uniform pair-to-third affine-area divisor theorem

For one fixed actual (q,s) and fixed distinct actual rows v_1,v_2, let d=gcd(|h_2−h_1|,|n_2−n_1|)>0 and Δa=a_2−a_1≠0. Assume q>|Δa| as on the named boxes. The oriented area e fixes an affine line for v_3 with primitive integer direction w=(v_2−v_1)/d=(w_h,w_n). All integer points on a nonempty such line differ by integer multiples of w. Necessarily d|e. Let w_a=q w_h−s w_n=Δa/d≠0. For an actual point, n_3−1=a_3 m_3, and
  a_3 | w_a(n_3−1)−w_n a_3
      = q det(w,v_3)−w_a
      = [q(e−t_12)−Δa]/d.
The right side is constant along that affine line and is a nonzero integer: otherwise q(e−t_12)=Δa, impossible since 0<|Δa|<q. All heights are polynomial in X, so the divisor bound allows O_ε(X^ε) a_3 choices; a_3 varies injectively along the line because w_a≠0. Thus every e, including e=0, has divisor-many actual third rows, already with first m-integrality (no need to drop positivity or relaxed factor mask).

At fixed pair, g must divide |t_12|. In the noncollinear sector |E|≤E_0, the possible e=gE also satisfy d|gE, hence for fixed g there are O(floor(E_0 gcd(d,g)/d)) values (both signs). This gives the sharper small primitive-area per-pair upper
  O_ε(X^ε Σ_{g divides |t_12|} floor(E_0 gcd(d,g)/d)).
In particular O_ε(X^ε E_0). Summing over actual ordered distinct pairs gives L_3(|E|≤E_0)≤X^ε E_0 S_{2,fact}, and one can retain the pair-specific content weight. For each pair also the known K cap applies. The restriction D²|E³ gives the lower necessary |E|≥D^(2/3) for high D, not an upper count. These exact mechanisms do not yet control generic |E|~T/g low-content triples; no new global exponent or endpoint is asserted.

Independent mathematical cross-audit completed, §§1–3 PASS within stated scope.

An especially concise signed integer proof of (1) is as follows: from (2), D|E² since E²=E(E+a_*²K_r)−(E a_*)a_*K_r. Then D²|E³ since E³=E²(E+a_*²K_r)−(E a_*)²K_r and both right-hand terms are multiples of D². The valuation argument above gives the optional sharper exponent involving κ. This two-step identity is Lean-friendly and does not require valuations.

External human peer review pending. No global endpoint claim.


## 4. Further matrix content and actual short-k gap congruence (independently reviewed)

For pairwise-coprime r_i, one has cont(M_r)=gcd(|E|,|r_1 r_2 r_3|). Work locally over Z_(p), choose unit r_1 by relabeling, and take the saturated basis with columns (−r_2/r_1,1,0) and (−r_3/r_1,0,1). Any other saturated basis changes M_r by a local unimodular congruence and preserves its coefficient content. The entries of M_r in this basis are r_2(r_1+r_2)/r_1, r_2 r_3/r_1 (off diagonal), and r_3(r_1+r_3)/r_1. If all r_i are p-units the middle entry is unit. Otherwise only one r_i is nonunit; relabel as r_2. The first and off-diagonal entries have valuation α=v_p(r_2), and the last has valuation v_p(r_1+r_3)=v_p(E−r_2). Their minimum is min(α,v_p(E)), proving the formula (including p=2).

For c_i=gcd(|E|,|r_i|), the other r_j,r_k are units mod c_i, and r_j+r_k≡0 mod c_i. The relation r·a=0 thus gives a_j≡a_k mod c_i. Since c_i|cont M_r and c_i|E, the full relation A^T M_r H=Σ r_i a_i² k_i+E implies c_i|a_j²(k_j−k_k). Equivalently c_i/gcd(c_i,a_j²) divides the actual short-k gap. If k_j≠k_k this quotient is O(K); equal k is not discarded. This is an additional structural divisibility, not a global count.


Lean 4.19.0 kernel check of the algebraic implication: [C3NoncollinearContentAlgebra.lean](C3NoncollinearContentAlgebra.lean), exit 0, standard axioms propext and Quot.sound; the derivation from actual graph labels and counting arguments are not formalized.