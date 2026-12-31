# Deformed torus identity and obstruction to perturbative ideal balancing

Independently AI-audited structural note, 31 December 2026. No counting theorem is asserted.

Let a,b,c,k,m be positive integers. Define P=abc, Q=ab+bc+ca, S=a+b+c, e=kP−mQ−S, D=m²+k and Δ=3m²+4k. In the quadratic field with ω=(m+i√Δ)/2, set z_u=1+uω for u=a,b,c and d_uv=kuv−m(u+v)−1. Work with ideals of the maximal order; all elements used are algebraic integers because ω solves X²−mX+D=0.

## 1. Exact pairwise multiplicative deformation

For distinct u,v,w from a,b,c,

 z_u z_v + d_uv conjugate(z_w) = e conjugate(ω).

Indeed z_u z_v=1−Duv+(u+v+muv)ω. Also w d_uv=u+v+muv+e, by the definition of e. Thus the ω coefficient of the left side is −e, while its constant term is
 1−Duv+d_uv+m w d_uv=me.
This equals e(m−ω)=e conjugate(ω).

At e=0, this is the usual exact torus product identity, supporting opposite-orientation ideal pairing. At e≠0 the arithmetic behaves differently:

 gcd_ideal((z_u z_v),(conjugate(z_w))) divides (e).

Here the gcd of two principal ideals means their sum, or the ideal with the componentwise minimum of their prime ideal valuations; “divides” means that (e) is contained in that ideal. Any common prime ideal factor with multiplicity divides e conjugate(ω), and conjugate(z_w)=1+w conjugate(ω) is coprime as an ideal to conjugate(ω). Hence the assertion holds with full multiplicities, including nonsplit and ramified primes, without an exceptional discriminant factor.

In particular gcd_ideal((z_u),(conjugate(z_v))) divides (e) for every distinct u,v. Likewise gcd_ideal((z_u),(z_v)) divides (u−v), because z_u−z_v=(u−v)ω and z_u is coprime to ω.

Therefore for any unramified split prime p not dividing eΔ, at most one of its two conjugate orientations can occur among all three z_u: each individual z_u is also coprime to its conjugate over p, since z_u−conjugate(z_u)=u√(−Δ) and gcd(z_u,u)=1. For e=0 the product of the three z_u is real negative, so the two orientations instead have equal total valuation. This is an exact arithmetic distinction, not a continuity statement: nonzero small e removes the opposite-orientation edges at all primes outside e, rather than preserving the ideal pairing graph of the exact locus.

The principal ideal gcd bound has norm at most e² (when e≠0), since Norm((e))=e². This is not a quantitative upper bound for the number of near solutions, nor a statement that common factors at primes dividing e are impossible.

## 2. Deformed Eisenstein norm completion

Assume gcd(a,b,c)=1. The corrected cyclic Hermitian matrix V of the bridge note has V(a,b,c)^T=e(1,1,1)^T. Write its real part as G. On the quotient lattice Z³/Z(a,b,c), the rational real form

 G_def=G−(e/S)11^T

is well-defined because G_def(a,b,c)^T=0. Its determinant in a unimodular quotient basis is Δ/4+ke/S, as proved by the Schur complement in the bridge note. Its scaled polynomial coefficients S G_def are integral (middle coefficient is twice the off-diagonal entry).

The quotient images of the signed standard basis vectors can be oriented as the old triangle so that u,w have determinant a and their H-pairing is 1+e/S, where H=G_def−mJ/2 and J=[[0,1],[-1,0]]. Indeed the off-diagonal real entry between the corresponding unsigned images, whose cross product pairs to ±a, is −1−ma/2−e/S; use the negative of one image and choose the quotient orientation. The symmetric pairing is then 1+ma/2+e/S, and subtracting m a/2 gives the claimed pairing.

In any oriented quotient basis write the real binary form as [r,B,C], and put x=(u1,u2), y=(w1,w2), P0=u2 w2, Z0=u1 w2+u2 w1 and Y0=r Z0+B P0. Then Z0²−a²=4u1w1 P0. Multiplying the symmetric pairing by 4rP0 and using B²−4rC=−Δ−4ke/S gives the exact identity

 Y0²+(3m²+4k(1+e/S))P0²=r²a²+2mr aP0+4r(1+e/S)P0.

Complete the square and clear S², putting r_R=S r and Y_R=S Y0:

 (3SmP0−r_R a)²+3Y_R²
   =4r_R² a²+12(S+e)P0(r_R−k S P0).

The quantities r_R and Y_R are integers because the scaled polynomial coefficients are integral. This is an exact deformation of the old integer Eisenstein completion, with no positivity or P0≠0 requirement for the displayed identity itself.

For fixed a,k,S,e,r_R,P0 the right side is fixed, and the positive definite norm form gives divisor-many (3SmP0−r_R a,Y_R) if that integer is nonzero and positive (the zero case gives one pair; the negative case none). If P0≠0, m is consequently recovered from the first coordinate. However S and e each range on the large coordinate scale in the near-Korselt problem, and r_R ranges at scale S times the real minimum. Thus fixing these labels adds polynomial costs; this identity does not establish a uniform near-residual count or a short real-vector bound.

## Scope

The ideal statement uses exact algebraic identities for the true corrected residual. It shows why the e=0 ideal pairing proof does not extend by merely saying that e is small. It neither disproves nor proves a bound for the near residual. The norm deformation likewise records an exact rational arithmetic constraint, not a count. No probabilistic orientation model is assumed.

Independent audit: FULL PASS of the exact algebraic identities, ideal gcd statements with all multiplicities, and scaled Eisenstein norm completion. External human peer review pending. No uniform residual estimate follows.
