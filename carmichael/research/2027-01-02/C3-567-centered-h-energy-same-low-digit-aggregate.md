# Actual same-low physical residue sector of the common centered-h collision energy
Candidate for independent audit. This is a positive genuine aggregate contribution to the same-p energy criterion (private note /agent_notes/c3/2027-01-02-common-centered-h-collision-aggregate-reduction.md) for the verified joint h CRT projection. It does not control pairs with different low physical residues.

## 1. Fixed physical tuple raw-neighbor degree
Fix p,b,c and Q=bc, with true physical pairwise units. Raw second label p'~A satisfies Q t+(p'−p)=p p' δ, |δ|≲M, |t|≲T, (p,p')=1. Consequently
 δ≡pbar_Q−p'bar_Q mod Q,
 p'(δ−pbar_Q)≡−1 mod Q.
We have a uniform actual raw-neighbor bound
 D(p,b,c)≪_ε X^ε (1+A√(M/Q)).                            (1)
Proof (Dirichlet divisor): choose integer Y representing −pbar_Q, choose D0=ceil√(Q/M) (<Q in the strict cap regime), and 1≤v≤D0, β≡vY modQ with |β|≪Q/D0 by Dirichlet. Multiply the congruence by the integer v, without inverting v:
 p'(vδ+β)=Q z−v
with |z|≪1+A(v M/Q+1/D0)≪1+A√(M/Q). The right side never zero as 0<v<Q. For each z, divisor-many actual positive p' of polynomial height, and δ determined by p',z,v,β and t then uniquely by the raw relation. This works for composite Q and p' as well. Write D_* for the right side of (1) with X^ε understood. At the benchmark X=Z^99, (A,B,C,M,Q,H)=(Z13,Z15,Z17,Z18,Z32,Z16), D_*=Z6.

## 2. Define actual collision energy and same-low sector
For fixed p, let R_p actual raw tuples λ=(p',b,c,t) after the exact direct physical unit masks and full raw q t condition, with δ determined. Their centered H1(λ) residue modulo p²p' is exactly that of joint h projection (h-window majorant positive). The required sufficient same-p common centered-h near energy is O(X^ε Z42), because summing its square root over p gives Z34. We bound the part in which b≡b' mod p AND c≡c' mod p (the primed physical labels here belong to a second raw tuple, not the second first label p'). The second-label p' and p'' need not be equal.

For identical physical b,c, at most D(p,b,c)^2 pairs regardless of residues, so summing by physical tuple and using actual raw mass #R_p≪X^ε A M gives
 E_ident≪_ε X^ε D_* A M,                                 (2)
cap Z37. No assumption on H1 across its neighboring second labels.

For distinct physical b,c with same residues mod p, split
 b=b0+p i, b'=b0+p i', c=c0+p j, c'=c0+p j',
x=overline(b0)_p, y=overline(c0)_p units, U=B/p,V=C/p≥1. High differences Δi=i−i', Δj=j−j' not both zero and |Δi|≲U, |Δj|≲V. Exact first inverse-grid lift modulo p² gives
 L_p(b,c)−L_p(b',c') ≡−p(x² Δi+y² Δj) mod p²,
because all lower terms are constant on the shared low coordinates. For near-centered h residues |H1(λ)−H1(λ')|≲H, necessarily
 |x² Δi+y² Δj|_p ≲H/p,                                  (3)
irrespective of their distinct moduli p²p',p²p''. Let W=1+H/p (cap Z3). Count shifted low residue pairs and nonzero shifts for (3) by lifting a signed integer ℓ in |ℓ|≲W:
 Δi x²+Δj y²≡ℓ mod p.
If Δj≠0, fix Δi,Δj,ℓ,x. Put g=(Δj,p); if soluble the congruence in y reduces to a unit square equation modulo p/g (unit y, coefficient Δj/g unit); at most O(X^ε g) unit y including all lifts, standard all-prime-power unit root bound (including p even if allowed). If p/g=1 this bound remains valid. Crucially,
 Σ_{0<|Δj|≲V} (Δj,p)≪_ε X^ε V
by divisor expansion and counting nonzero multiples (no +1). Thus this branch total low (x,y) and nonzero shifts is ≪X^ε p W (1+U)V. If Δj=0 and Δi≠0, use the same argument in x instead, getting ≪X^ε p W U. Since U,V≥1, total
 # admissible (x,y,Δi,Δj)≪_ε X^ε p W U V.                (4)
All low residues are exact units; dropping further masks for this positive upper bound is harmless.

For each admissible low residue+shift data, there are O(U V) anchor high digit positions (i,j) on fixed physical dyads; the other physical pair is then determined. Each has at most D_* possibilities for its actual raw second label/t by (1), so the distinct-physical, same-low energy is bounded by
 E_same-low,off ≪_ε X^ε D_*² p W (UV)^2.                  (5)
Cap U=Z2,V=Z4,W=Z3,D_*=Z6: exponent 12+13+3+12=40. This stays below the same-p sufficient threshold Z42, with identical physical pairs (2) below at Z37. For larger near-distance dyadic H shell, replace W by 1+2^i H/p, increasing (5) by at most O(2^i); summed with rapid kernel decay in the common centered-h Cauchy criterion. The proof uses actual raw degree and actual low-first-label grid, no high-digit independence or unsupported density.

Generic collisions with at least one of b,b' or c,c' DIFFERENT mod p remain. They are not bounded via (4), since their low inverse phase difference no longer collapses to this homogeneous quadratic in actual shifts. This partial aggregate is helpful but not the entire positive weighted collision theorem and not a global endpoint.

Independent mathematical AI review passed Sections 1–2: actual neighbor degree, composite high-shift quadratic counts and identical physical rows. Distinct-low generic collisions and the total actual high-center energy remain unproved. No external peer review.
