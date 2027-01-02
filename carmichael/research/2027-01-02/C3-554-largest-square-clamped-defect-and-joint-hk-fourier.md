# Largest square-factor projection: exact short defect, clamped full equality and coupled h,k Fourier

January 2, 2027. At the cap A=Z13,B=Z15,C=Z17,M=Z18,K=Z5, q=bc,s=b+c and U0=AM/B=Z16. Use genuine positive pairwise coprime labels a,b,c. The exact full polynomial is

\[
 F=abc k-(ab+bc+ca)m-a-b-c.
\]

All constants below are fixed dyadic comparability constants. In the cap and a strict neighborhood where U0=o(C), a single largest square-factor congruence plus a genuine short physical h window is equivalent to the full equation. No independent density assertion and no unresolved high-term bound are introduced.

## 1. Exact defect and clamped equality

The verified C3-550 projection m−V k+Ψ(a)+\bar s≡0 mod P=b c² is exactly F≡0 mod P, because q+a s is a unit P (modulo b it is ac and modulo c it is ab), and the expansion of its inverse modulo c² and weak congruence modulo b are exact. Here V/P≡\bar b/c mod 1, Ψ(a)≡\bar a mod b and Ψ(a)≡(1−c\bar b)\overline{a+c} mod c². Thus it is exactly the integer defect family

\[
 F=\ell\,b c^2,\quad \ell\in\mathbb Z,\quad |\ell|\ll M/C,
 \tag{1}
\]

where the last bound uses AK≍M, A≤B≤C and |F|≪QM. It includes signed ℓ, not merely positive. If one additionally imposes weak congruence modulo a, m q+s≡0 mod a, then a|F and gcd(a,bc²)=1, whence a|ℓ. Since M/C≪A in this box, this implies ℓ=0.

More usefully, without that extra congruence, define the genuine weak integer
\[
 u=(s(a m+1)+a)/q.
\]
It is integral because (1) implies the original weak q congruence. Under the actual m,a,b,c windows, u≪AM/B=U0, and positive for positive m. Set the independent integer variable h=ak−m, so F=q(h−u) exactly. Then (1) is precisely h−u=ℓ c. Consequently if one imposes the genuine clamped support |h|≤C_1 U0 with fixed C1 and U0=o(C), this projection forces ℓ=0, equivalently h=u and F=0. Conversely all true full rows lie in such a support. Use compact smooth nonnegative weights W(h/U0) majorizing their windows and supported within a fixed enlargement of |h|≤C1 U0. Thus on this clamped smooth support the largest-square projection counts only actual full rows (with enlarged dyadic endpoint weights), without a second residue test. The strict U0=o(C) hypothesis is essential, and no such conclusion is claimed for all dyadic boxes or other square-factor choices.

Both largest-square and second-square congruences together also imply F≡0 mod q² by coprimality, hence F=0 when Q²≫QM. This alternative is exact but has not yielded a shorter useful Fourier mean.

## 2. Exact coupled h,k weights and high strip

After writing m=ak−h, take smooth compact nonnegative weights
\[
 B_a(x,y)=v(x)W(y)w((aKx-U0 y)/M),\quad x=k/K,\quad y=h/U0.
\]
Their normalized derivatives of all fixed orders are bounded since aK/M≍1 and U0/M≲1 on these boxes. This preserves the genuine m window and a smooth physical h clamp. Finite orthogonality in n mod P now uses the phase
\[
 e_P(n[\Psi(a)+\bar s+(a-V)k-h]).
\]
After ordinary two-dimensional Poisson in k,h the exact weight at (a,b,c,n) is
\[
 K U0\sum_{r_1,r_2\in\mathbb Z}
 \widehat B_a\left(K(r_1-n(a-V)/P),\,U0(r_2+n/P)\right).
 \tag{2}
\]
The phase e_P(n[Ψ(a)+\bar s]) and all outer arithmetic masks are unchanged; Fourier convention e(−ξ x−η y).

For centered n,ν with ν≡n\bar b mod c and j=(n−bν)/c, use n(a−V)/P≡an/P−ν/c mod one. Smooth rapid decay restricts |n|≪X^ε P/U0. Since A/U0=o(1), with strict power margins the first frequency center an/P is small; the only surviving aliases after taking centered ν and centered n are r1=r2=0 in the corresponding reindexed expression. Thus the short double weight is
\[
 K U0\,\widehat B_a\left(K\left((1-a/c)\frac{\nu}{c}-\frac{a j}{bc}\right),
 U0\left(\frac{j}{bc}+\frac{\nu}{c^2}\right)\right),
 \tag{3}
\]
with rapidly decaying tails. The j,ν phase itself remains exactly C3-550 (4) or (5); only the genuine weight changes.

In particular the two selectors are
\[
 |j|\ll X^\epsilon\, Q/U0,\qquad
 \left|\nu-\frac{a c}{b(c-a)}j\right|\ll X^\epsilon\,c/K
 \tag{4}
\]
on p=C with A=o(C). For the first inequality use n=bν+cj and the short ν bound |ν|≪c(A/U0+1/K) from the first harmonic selector; b/c times that term is smaller than Q/U0. The slanted ν center cannot be discarded or replaced by an independently sparse ν set. At cap j length Z16, ν strip width Z12 centered up to Z14, and prefactor U0K/(bc²)=Z^-28. At fixed actual a,b,c the raw harmonic count Z28 exactly cancels this normalization: the full raw factor population remains Z45. Therefore clamping h alone provides NO automatic normalized double-nonzero gain.

On top |n|≈P/U0, the k selector also imposes an actual real a-window centered at c^{-1}Pν/n with length ≈U0/K=Z11, narrower than A=Z13. Keep this moving a,b,c-dependent strip; it cannot be treated as an independent probability or a label-independent tensor weight.

## 3. Exact ν=0 axis improves under the clamp

When ν=0, n=cj spans the q residue classes. Ordinary finite orthogonality in j gives
\[
 m+\bar a+\bar s\equiv0\pmod q
\]
with m=ak−h, and an overall factor 1/c. For any actual weak m in the enlarged original window, the h-clamp permits at most O(1+U0/A) integer k, since |ak−m|≪U0. The reviewed elementary Dirichlet-divisor weak count at fixed b,c is ≪X^ε(1+A sqrt(M/Q)). Hence the entire ν=0 axis is
\[
 \ll_\epsilon X^\epsilon B(1+U0/A)(1+A\sqrt{M/Q}).
 \tag{5}
\]
At cap this is Z24, two powers below the prior separated-weight bound Z26. This argument is an exact positive orthogonality, preserving m,k,h weights and coprime labels.

The double zero separately is bounded by A U0 K/C=Z17 at cap. It is included in (5) if counting the whole ν=0 axis.

## 4. j=0 nonzero ν axis remains bilinear with controlled coupled weight

At j=0, n=bν, the first frequency of (3) is K(1−a/c)ν/c and the second is U0 ν/c². Thus |ν|≪X^\epsilon c/K (same short ν length as the unclamped axis); normalized derivatives in a/A of this actual smooth weight are bounded on each padded ν-shell, with arbitrary rapid decay in |ν|/(c/K). To justify bilinear use for fixed c,ν, expand the bounded smooth function of a/A (including w((aKx−U0 y)/M) inside the Fourier integral) by a fixed smooth periodic extension in that normalized variable. Its Fourier coefficients are absolutely summable O_J((1+|ν|K/c)^−J) for any desired fixed J, using sufficiently many derivatives and A/c≪1. The resulting coefficients multiply the actual a weight; no separation in n away from this axis is implied. The Fourier arguments (3) at j=0 have no b dependence, while 1/b is an ordinary bounded dyadic b weight after scaling.

Apply the exact composite-modulus bilinear operator from C3-550 to the remaining cross phase e_c(−ν\bar a\bar b), with the single-coordinate p² phases absorbed into arbitrary bounded coefficient arrays. Preserve gcd(a,b)=1 by the same Möbius expansion, and sum sqrt(gcd(ν,c)) over genuine nonzero ν with divisor multiples. The prior bound repeats with M replaced in the normalization by U0:
\[
 \ll_\epsilon X^\epsilon\frac{U0}{B}\sqrt{C A B(1+A/C)(1+B/C)}.
 \tag{6}
\]
At cap this is Z23.5, two powers below the prior Z25.5. All smooth tails and aliases are covered as above; this proof applies to the actual j=0 axis only.

## 5. Direct full divisor bound with b,h,k fixed; nonzero defect distinction

On full clamped rows, put D(a)=(a+b)h−a²k−1. The exact equation h(q+a s)=s a² k+s+a gives
\[
 (b+c) D(a)=b^2 h+a,\qquad D(a)>0. \tag{7}
\]
For fixed positive b,h,k, D(a) divides the nonzero integer
\[
 D(-b^2h)=-b^4 h^2 k-b^2 h^2+b h-1<0,
\]
by the integral polynomial remainder theorem applied to a+b²h. Each divisor D gives at most two roots a (k>0), and then (7) determines s,c and m=ak−h. Thus divisor-many actual rows per fixed b,h,k, giving the elementary bound X^ε B U0 K=Z36 at cap. This is not the Z33 target and is not asserted novel relative to other transposed divisor bounds.

For nonzero defect ℓ in (1), keep weak u rather than h and m=ak−u−ℓ c. The exact equation becomes
\[
 s[(a+b)u-a^2k-1+\ell a(s-b)]=b^2u+a. \tag{8}
\]
At fixed a,b,u,k,ℓ, this is quadratic in s; for ℓ≠0 the divisor-polynomial argument (7) does not give a fixed nonzero constant independent of s. The discriminant is the quartic in a
\[
 ((a+b)u-a^2k-1-\ell ab)^2+4\ell a(b^2u+a).
\]
No uniform count for those integral quartic points is proved. The clamped support eliminates them exactly rather than assigning an independent probability to ℓ=0. As another valid elementary identity at fixed b,m,k,ℓ, put D'=bk−m,R=bm+1. Then (D'a−R)(D'c−R)=R²+bD'+\ell bD'c², so D'c−R divides (D'+\ell b)R²+b(D')² after multiplying by D' and substituting c=(D'c−R+R)/D'. In the cap D'≍BK>0, |\ell|b≪D', so the constant is strictly positive, giving divisor-many a,c at those fixed four labels. The total B M K(1+M/C) is weaker, not an endpoint bound.

The genuine double-nonzero signed mean with the moving strip (4) remains open; neither axis saving nor the h-clamp normalization proves it. Independent review requested for the defect equivalence, alias signs, axis bounds and divisor identities.

Independent mathematical AI review passed the stated sections. No generic signed mean, global endpoint or external peer review is claimed.
