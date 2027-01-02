# Exact dependence of fixed short tuple, t-difference and inverse-center arc

January 2, 2027. This is a limited-method diagnosis for the repaired Gemini R12 route. It does not estimate the actual weak or full covariance. Retain coprime distinct labels a1,a2, d=a2−a1, L=a1a2, q=bc,s=b+c and q′=b′c′,s′=b′+c′ with each physical pair coprime and each label a unit q q′. Use the same signed t convention qt+d=Lδ with δ=m2−m1. All label, sign and size masks remain genuine. Let T=A²M/Q and D=sqrt(Q/M), so sqrt(T)/A=1/D.

## 1. Exact integer numerator and difference graph

For any actual q-only weak row, the equation q u_i=s(a_i m_i+1)+a_i with integer u_i implies

\[
 R_i=\frac{a_i m_i+1+a_i\bar s_q}{q}\in\mathbf Z,\qquad
 qR_i\equiv1\pmod {a_i}.
\]

The bar is a fixed canonical inverse. Then

\[
 a_1R_2-a_2R_1=t,\qquad R_1\equiv-t\bar a_2\pmod {a_1},\quad
 R_2\equiv t\bar a_1\pmod {a_2}.
 \tag{1}
\]

Indeed the determinant is (Lδ−d)/q. The exact formula for C_i, C_* and k_i from the reviewed short cross-plane has

\[
 P_0k_i=a_i(C_i-C_*)-(u-v)
        =P_0(R_i-R_i'),\qquad k_i=R_i-R_i'.
 \tag{2}
\]

Here q=gu,q′=gv,P0=guv, C_i=v m_i−u m_i′ and C_*=u\bar s′_{q′}−v\bar s_q. This is valid across arbitrary common gcd q,q′. In particular the short-tuple rational center −k1/a1 is exactly (R1′−R1)/a1 modulo one. It is determined by the signed t-difference D_t=t−t′ ALONE, with the fixed a labels:

\[
 -k_1/a_1 \equiv D_t\,\bar a_2/a_1 \pmod 1. \tag{3}
\]

Thus the short-coordinate tuple supplies no independent choice of center once D_t is fixed.

There are only O(1) distinct bounded short tuples per fixed (a1,a2,D_t), with constants depending on the fixed dyadic enlargements. For the primitive Dirichlet pair (v0,r) with 1≤v0≤D and gcd(v0,r)=1, the short coordinates u_i^0=v0 k_i+r a_i satisfy |u_i^0|≪sqrt(T). Choose fixed representative k_i modulo simultaneous shifts k_i→k_i+j a_i; shifting r by −jv0 leaves the short tuple unchanged. Then |v0 θ−r|≪1/D for the fixed rational θ=−k1/a1. The unimodular lattice of (v0/D,D(v0 θ−r)) has a fixed bounded rectangle and primitive vectors only. That rectangle contains O(1) primitive vectors: if there are two independent lattice vectors there, any shortest lattice vector has length bounded below (its nonzero determinant with at least one of those vectors is an integer of absolute value ≥1), so disjoint small disks give O(1) packing. If there are not two independent vectors, primitive vectors on one lattice line number at most two. Thus there are O(1) admissible primitive approximants and corresponding short tuples; no small-denominator unit assertion is used.

## 2. Fixed AP and fixed arc already recover the weak lifts

Fix a genuine weak first row and its t. At fixed D_t set t′=t−D_t, nonzero and O(T). Suppose an actual physical second pair q′,s′ with gcd(q′,L)=1 satisfies only q′t′≡−d mod L and the fixed rational arc

\[
 \left\|\bar s′_{q′}/q′-\bar s_q/q-(R_1'-R_1)/a_1\right\|
 \ll M/Q. \tag{4}
\]

In (4), R_i′ means any integer solution of a1 R2′−a2 R1′=t′, not a presumed genuine lift. Such solutions exist by coprimality and differ by the simultaneous shift R_i′→R_i′+j a_i. The raw q′ AP automatically makes q′R_i′≡1 mod a_i by reducing the determinant modulo a_i. Thus (3) makes (4) exactly the fixed short-tuple center condition, with an existing first weak row.

Choose j so that the real difference inside (4) is O(M/Q). Define the integers

\[
 m_i'=\frac{q'R_i'-1-a_i\bar s'_{q'}}{a_i}. \tag{5}
\]

Their integrality is automatic from the q′ congruence. Equation (4), using R1/a1=\bar s_q/q +m1/q+1/(a1 q), implies |m1′|≪M with constants depending on the width and the first-window constant. The exact determinant gives m2′−m1′=(q′t′+d)/L, also O(M). Both satisfy the genuine weak congruences because (5) gives a_i m_i′+1≡−a_i\bar s′_{q′} mod q′. Hence integer u_i′=(s′(a_i m_i′+1)+a_i)/q′ exist. These enlarged signed windows need not preserve the original positive endpoints; do not claim original dyadic positivity as a converse. Under strict half-open original width M<q′, each genuine m_i′ lift is unique. Conversely the original weak windows imply (4) directly.

One can preserve the exact positive endpoints by replacing the scalar norm-arc by the two corresponding translated m_i′/M windows from (5). Their product equals the original weak-row support with weights, since any simultaneous j changes each m_i′ by q′ and at most one j survives a fixed O(M) window for large X. That assertion is an exact support equivalence, not a bound.

## 3. Consequence and limitation

For fixed a pair, let W_t be the actual number of physical weak rows with both m-label windows and t. The fixed difference count with full original weak windows is simply the finite autocorrelation sum_t W_t W_{t-D_t}, optionally deleting identical physical rows. A selected fixed short tuple merely additionally selects its particular Dirichlet approximant; there are O(1) approximants as in §1. Dropping that approximant condition is a positive enlargement. The fixed arc and raw residue condition are not independent density tests once the first weak row and t-difference are fixed. In particular multiplying its width M/Q by the number in the q′ progression cannot be justified by the change of variables itself. A genuinely proved joint bound for this arithmetic population could still be useful; this argument does not disprove such bounds.

For h=0 actual full rows, the extra conditions a_i|(u_i+m_i) on BOTH labels are essential and are not implied by (4) or (5). All same-h or full masks must remain or be enlarged positively in an explicitly stated step. This diagnosis does not provide the target factorial off bound, and cannot be read as a counterexample to the true full problem. The remaining task is arithmetic averaging on the full/weak population, not assigning a second independent probability to its equivalent center description.

Independent mathematical AI cross-check passed the stated scope.

Independent mathematical AI review passed the stated sections. No generic signed mean, global endpoint or external peer review is claimed.
