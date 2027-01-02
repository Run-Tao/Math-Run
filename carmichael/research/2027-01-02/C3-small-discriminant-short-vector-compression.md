# Divisor compression of short vectors in the small-discriminant form

Internally independently cross-checked restricted arithmetic result. No global estimate or global priority claim. The quadratic order and form are already C3-295 §§1–2. The rational-line resultant method is also prior in C3-157 for a different common triangle form (discriminant -3m²-4k); here it is applied to the short vector of the small-discriminant form (discriminant -4a²k-3), with no requirement of invertibility, fundamentality, or coprimality to the conductor. C3-306 treats small inverse-class norms of invertible ideals and their exact multiplier orders, with an MR²-type enumeration. The following result is only on a specified reduced-minimum sector.

## Exact chart and norm widths

Take actual pairwise coprime positive ordered integers a<b<c, m,k positive, solving
kabc=m(ab+ac+bc)+a+b+c
with product constraint and positive dyadic scales A<=B<=C, M. Set
D=1+a²k, E=ab+ac+bc, h=ak-m>0, u=am+1=D-ah, t=b+c.
Direct expansion gives hE=Dt+a and hbc=ut+a. The original equation implies k asymptotic in scale to M/A, so D asymptotic in scale to AM on the boxes under consideration (all scale comparisons have absolute constants, with harmless small bounded cells). Also E asymptotic to BC. Let theta²-theta+D=0 with positive imaginary part, theta-bar its conjugate. Define x=(Db²+ab+a²)/E=h(a+b)-D, y=(Dc²+ac+a²)/E=h(a+c)-D. They are positive integers (e.g. x=(ub+a)/c, y=(uc+a)/b, positive; integral midpoint expressions are immediate). The positive-definite integral form
F(r,s)=x r²+(2u-1)rs+y s²
has the exact norm description
F(r,s)=Norm(Z)/E,     Z=r(a+b theta)-s(a+c theta-bar).
For the cross term, (a+b theta)(a+c theta)=E(theta-u), and 2Re(theta-u)=1-2u; the minus sign in Z is essential.

Given 0<F(r,s)<=R, for integers (r,s) not both zero, put l=br+cs, d=r-s. Then
2 Re Z=(2a+b)r-(2a+c)s, Im Z=sqrt(D-1/4)*l.
The 2-by-2 linear system with rows (2a+b,-2a-c) and (b,c) has determinant 2E. Since |Re Z|<=sqrt(E R), |l|<<sqrt(E R/D), Cauchy or direct inversion gives
|r|<<sqrt(CR/B), |s|<<sqrt(BR/C), |l|<<sqrt(BC R/D).
These estimates are uniform for arbitrary ordered A<=B<=C. The exact identity
F(r,s)+rs=(h l²+a d²)/t
follows from b r²+c s²=(l²+bc d²)/t and hE=Dt+a, or direct expansion of C3-295.

## Counting by a short rational relation

Fix a,k,r,s,l. If d!=0, then b=(l-t s)/d and c=(t r-l)/d. Consequently
d² E=-rs t²+[l(r+s)+a d²]t-l².
Since E|Dt+a, clearing denominators by D² and substituting Dt=-a modulo E gives E | W, where
W=D² l²+a D l(r+s)+a²(D d²+rs)
 =(D l+a(r+s)/2)²+a²(D-1/4)d².
This is an integer of polynomial height, strictly positive for d!=0. If d=0 then r=s!=0, l=t r has the same sign, and W=(D l+a r)²>0; alternatively E divides Dt+a directly as t=l/r is fixed. No division by a nonunit modulo E is used. For each fixed label set, divisor counting therefore gives X^epsilon possibilities for E. If d!=0, the displayed polynomial identity has at most 2 values t since it is nonconstant in any occupied cell: with rs=0 its linear coefficient l(r+s)+a d² is positive (l is then the nonzero coordinate times its positive counterpart b or c). When d=0, t=l/r is fixed. Recover b,c uniquely from t and E via their sum and product (and fixed ordering), or from the formulas in the d!=0 case; h=(Dt+a)/E and m=ak-h. Invalid/noninteger/nonpositive reconstructions can be discarded without enlarging the count.

This gives the unconditional small-form-minimum bound
N(Fmin<=R) <<_epsilon X^epsilon M (1+sqrt(CR/B))(1+sqrt(BR/C))(1+sqrt(BC R/D_sc)),
where D_sc=AM is the dyadic scale of D. Indeed choose one integral witness of Fmin<=R for each such actual tuple, enumerate all the bounded (r,s,l) over the O(M) possible (a,k), and use the divisor completion.

In a box with R=o(D_sc B/C) and R=o(BC), the three labels are all nonzero on the occupied sector. If s=0, F=xr² >= c0 D B/C; if r=0, F=ys² >= c0 D C/B, with a fixed absolute c0>0. If l=0, coprime b,c force (r,s)=(cn,-bn) with nonzero integer n, and Z=n[c(a+b theta)+b(a+c theta-bar)]=n E. Thus F=E n²>=BC up to absolute dyadic constants. On these strict scales, the additive ones may be absorbed (empty if one width is below 1), yielding
N(Fmin<=R) <<_epsilon X^epsilon M R^{3/2} sqrt(BC/D_sc).
This is the arithmetic point count, not a relaxation to arbitrary ideals.

A second independent grouping is useful when fewer hypotheses are appropriate. The C3-295 exact form identity is
F(r,s)+rs+Dd²=h[b r²+c s²+a d²].
For B comparable to C, fix d=r-s (O(sqrt R) values) and w=F(r,s)+rs (O(R) values, R>=1). The RHS is positive, so h divides a nonzero integer fixed by (a,k,d,w). Recover h by divisor choices and then m; the normalized identity
(h b-u)(h c-u)=u²+a h>0
with u=am+1 recovers b,c by a second divisor bound. Thus N(Fmin<=R)<< M R^{3/2} X^epsilon for comparable B,C, without the l and nonzero-coordinate margins (in the strict hard boxes the stronger relation count applies).

## Endpoint-compatible scale, and remaining obstruction

A local count M(ABC)^{1/3} suffices since ABCM³<=X. The stronger bound meets that scale whenever R <= D_sc^(1/3) (A²/(BC))^(1/9), together with the two separate nonzero margins. In the adjacent family X=T^21, A=T^(3-delta), B=C=T^3, M=T^(4+delta/3), D_sc=T^(7-2delta/3), this means R<=T^(7/3-4delta/9). For fixed small delta>0, the margins R=o(D_sc B/C) and R=o(BC) hold strictly. The preceding coarse grouping reaches only R<=T^(2-2delta/9). The generic geometry-of-numbers minimum can still be of order sqrt(D_sc) rather than the smaller R above, so this partial theorem leaves the generic high-minimum sector open. Earlier C3-137's proof-family obstruction still holds. No paper-submission claim, Lean verification, or new global exponent follows.

A further parameterization-independent reformulation is that for any fixed bounds V_1,V_2,L0, the set admitting any relation b r+c s=l with |r|<=V_1,|s|<=V_2,|l|<=L0, (r,s) != (0,0), is O_epsilon(X^epsilon M (1+V_1)(1+V_2)(1+L0)) by the same completion, without needing the low-form-minimum premise. This is essentially a rational-line restricted-cover bound of the earlier flavor. For a generic b/c rational, a Dirichlet relation with |r|,|s|<=V and |l|<<B/V costs order B V labels, not less than B; thus simply applying Dirichlet does not prove the imbalance saving.

Prior sources:
- Math-Run C3-295-exact-small-discriminant-ideal-torus-chart.md, 54000ad0f91ede51b1c5a68de6a9a0da243259cb.
- C3-306-small-discriminant-inverse-class-divisor.md at same ref.
- C3-157-triangle-reduced-minimum-gap-count.md, 7944c68f421e2f72cce698b8b11d8d4e66c6ce9a.


## Transfer to the simultaneous-form first minimum (additional restricted sector)

The older C3-299/C3-301 simultaneous chart lives on the exact lattice
Lambda_t={(d,l) in Z²: l=b d mod t}, t=b+c.
Its positive integral form value is w=(a d²+h l²)/t. Every lattice vector has the integral lift r=(l+c d)/t, s=(l-b d)/t, whence d=r-s, l=br+cs and w=F(r,s)+rs. Therefore the same divisor completion works for any such vector of small w, not only small F.

For actual 0<w<=R, using t asymptotic to C and h asymptotic to D_sc/B, obtain
|d|<<sqrt(CR/A), |l|<<sqrt(BC R/D_sc),
|r|<<sqrt(CR/A), |s|<<sqrt(B²R/(AC)).
For the second pair, directly use r=(l+c d)/t,s=(l-b d)/t and D_sc asymptotic to AM; in particular h>=constant*A/B², so the l/t terms are harmless. If l=0, then t divides d by gcd(b,t)=1, and w>=a t. If r=0,s!=0 then l=c s and w>=h c²/t; if s=0,r!=0 then l=b r and w>=h b²/t. Thus when R=o(AC) and R=o(D_sc B/C), all three (r,s,l) are nonzero on the occupied sector, permitting absorption of additive ones. The same fixed label count proves
N(w_min<=R) <<_epsilon X^epsilon M (B/A) R^{3/2} sqrt(BC/D_sc).
This meets endpoint box M(ABC)^(1/3) for R<=D_sc^(1/3) A^(8/9) B^(-7/9) C^(-1/9) together with the strict nonzero margins. On adjacent B=C, it is R<=D_sc^(1/3) rho^(8/9)=T^(7/3-10delta/9), rho=A/B, whereas C3-301's previous cutoff is B^(2/3)rho^(5/9)=T^(2-5delta/9). For the small adjacent delta this is a strictly larger sector. This improvement of C3-301 is by a different enumeration, retaining all actual integrality. Generic large simultaneous minimum is still not counted at the required scale. The earlier small-discriminant form and simultaneous form minima are distinct invariants; this argument directly treats the latter and does not assume one is the other.

