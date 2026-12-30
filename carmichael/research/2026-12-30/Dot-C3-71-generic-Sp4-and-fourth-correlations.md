# C3-71 — Independently reviewed proof of generic \(\mathrm{Sp}_4\) monodromy and fourth correlations

**Review status:** Independently reconstructed and checked mathematical proof by AI reviewers, with the cited local Fourier-transform source rechecked following the R2 audit. This does not improve the hard \(K=\sqrt p\) exponent. It removes the previously conditional geometric-monodromy step for generic prime-modulus fourth moments.

## 1. Sheaf and local monodromy

Let \(p>5\), \(p\nmid NR(N+R)(N-8R)\), and
\[
f(y)=Ry+Ny/(1-y^2).
\]
The cubic map \(f:\mathbf P^1_y\to\mathbf P^1_z\) has three simple poles. The derivative has numerator \(Ry^4+(N-2R)y^2+(N+R)\); the conditions give four distinct, simple, nonzero critical points. Their values are distinct (two distinct double points cannot lie in a degree-three fiber), occur in opposite pairs and are nonzero. Geometric monodromy of the cubic cover is \(S_3\): the cover is connected and tame, and a simple branch contributes a transposition to the transitive subgroup of \(S_3\).

Let \(\mathcal F=f_*\overline{\mathbf Q}_\ell/\overline{\mathbf Q}_\ell\) on the finite target line. At each branch point it is the middle extension of the standard two-dimensional \(S_3\) representation, with invariant dimension one. It is geometrically irreducible and unramified at infinity. Its compact Euler characteristic on \(\mathbf A^1\) is \(2(1-4)+4=-2\), and \(H_c^0=H_c^2=0\), so \(H_c^1\) has dimension two.

The geometric Fourier transform \(\mathcal E=\mathrm{NFT}_\psi(\mathcal F)\) is geometrically irreducible, lisse of rank four on \(\mathbf G_m\). It is the sheaf whose trace, up to the sign and normalization of Fourier transform, is
\(\sum_{y\notin\{1,-1,\infty\}}\psi(u f(y))\).
The local statement at \(u=0\) follows directly from Laumon's exact sequence and the unramified local-transform calculation as given in Katz, *Travaux de Laumon*, Theorem 10 and Lemma 11, printed p.117 (https://web.math.princeton.edu/~nmk/old/travlaumon.pdf). Since \(\mathcal F(\infty)\) is unramified and \(H_c^2=0\), the nearby inertia representation is an extension of the two-dimensional trivial-inertia \(H_c^1\) by the two-dimensional trivial-inertia \(\mathcal F(\infty)(-1)\). Hence it is tame unipotent. Since the Fourier transform is a middle extension, its stalk at zero identifies with inertia invariants and has dimension \(\dim H_c^1=2\).

For clarity the wild local decomposition at \(u=\infty\) can be read from stationary phase applied first to the extension by zero of the input local system off the four branch values. Each tame two-dimensional local representation there is \(1\oplus\chi_2\), giving a two-dimensional tame transform times the wild rank-one additive character \(\mathcal L_{\psi(d u)}\) for that branch value \(d\). The input middle extension restores one invariant stalk at each branch. Applying Fourier transform to the exact constructible-sheaf sequence removes one copy of \(\mathcal L_{\psi(d u)}\) from each such local contribution. Thus the wild characters of \(\mathcal E\) at infinity are precisely the four separate characters with parameters the four critical values. In particular the conductor is uniformly bounded.

The original \(k\)-sheaf (compact cohomology of \(x\mapsto Nx/(1+kx^2)+Rx\)) pulls back to \(\mathcal E\) under \(k=-u^{-2}\), by changing \(x=uy\). The two-fold tame cover suffices to establish lissity and bound the conductor on the \(k\)-line. The compact cohomology sheaf on \(k\ne0\) is pure of the required weight: the local rank-one exponential sheaf at each of its simple poles has no inertia invariants, so compact and ordinary first cohomology agree and the Fourier purity theorem applies.

## 2. Alternating pairing and the unipotent Jordan type

For \(u\ne0\), write \(U=\mathbf P^1-\{1,-1,\infty\}\) and \(L=\mathcal L_{\psi(uf)}\). The additive rank-one sheaf has no local invariants at any of the three simple poles. Thus \(H_c^1(U,L)\to H^1(U,L)\) is an isomorphism (local cohomology vanishes there). Poincaré duality gives a perfect pairing with \(H^1(U,L^\vee)\). The involution \(\iota:y\mapsto-y\) satisfies \(\iota^*L=L^\vee\), with the identification compatible with its square being the identity. Composing gives the bilinear pairing
\[
B(v,w)=\langle v,\iota^*w\rangle.
\]
Its alternation follows from the odd cohomological degree and the invariance of integration under \(\iota\). The pairing is nondegenerate and defined in the geometric family (Tate twist geometrically trivial). Consequently the geometric monodromy group \(G\) embeds in \(\mathrm{Sp}_4\), and this argument also works directly on the \(k\)-family with \(x\mapsto-x\).

The tame unipotent operator at \(u=0\) has exactly two invariant vectors. The exact extension in §1 in fact implies its deviation from the identity squares to zero, so its Jordan partition is exactly \((2,2)\). It is nontrivial and of infinite order in characteristic zero.

## 3. Lie irreducibility and identification of the group

First \(G\) acts irreducibly on the four-dimensional representation by geometric irreducibility of the Fourier sheaf.

There is no nontrivial imprimitivity system. If \(G\) permuted transitively a direct sum of \(m\) proper blocks, \(m\) would divide four and \(2\le m\le4\). The image of wild inertia in \(S_m\) is trivial since \(p>5\). The tame inertia at zero is unipotent and also has trivial image in the finite block-permutation group. The resulting finite connected quotient cover of \(\mathbf G_m\) is at most tamely ramified at infinity and unramified at zero. It must be trivial: a finite cover of \(\mathbf A^1\) tamely ramified only at infinity has degree one by Riemann--Hurwitz. (Equivalently, tame covers of \(\mathbf G_m\) are Kummer covers, and the inertia at zero generates them.) This contradicts transitive permutation of more than one block.

We detail the multiplicity issue rather than identifying imprimitivity with Lie irreducibility. Since \(G\) is algebraic and irreducible, its unipotent radical is trivial: its fixed vectors are a nonzero \(G\)-stable subspace. The restriction to \(G^\circ\) is therefore semisimple. Its isotypic components form a block system permuted by \(G\), so by the preceding argument there is just one isotypic type,
\(V=W\otimes M\), where \(W\) is irreducible for \(G^\circ\) and \(M\) is the multiplicity space. The connected center acts scalarly, hence trivially because the whole group is in \(\mathrm{Sp}_4\); \(G^\circ\) is semisimple. Also \(G^\circ\) is nontrivial, as the nontrivial unipotent at zero lies in it. Therefore \(\dim W\ge2\), with possibilities two or four.

If \(\dim W=2\), the image of \(G^\circ\) on \(W\) is \(\mathrm{SL}_2\). The standard representation \(W\) has an alternating invariant form \(B_W\); by Schur's lemma our alternating form on \(V\) is \(B_W\otimes B_M\) with \(B_M\) nondegenerate symmetric on the two-dimensional multiplicity space \(M\). All automorphisms of \(\mathrm{SL}_2\) are inner; consequently every \(g\in G\) acts as \(a_g\otimes b_g\) with \(a_g\in\mathrm{SL}_2\) and \(b_g\in\mathrm O(M,B_M)\). Over the algebraic closure, the two-dimensional orthogonal group preserves the unordered pair of the two isotropic lines. Their tensor products with \(W\) therefore constitute a forbidden two-block system (or give reducibility if both are fixed separately). This excludes the multiplicity-two case.

Hence the connected group is irreducible of degree four in \(\mathrm{Sp}_4\). Its rank is at most two. The standard classification of semisimple representations in dimension four leaves only \(\mathrm{Sp}_4\) itself or \(\mathrm{SL}_2\) acting by its third symmetric power: the product \(\mathrm{SL}_2\times\mathrm{SL}_2\) acting by the tensor product of two standard representations has a symmetric, not alternating, invariant pairing; the other simple rank-two types \(A_2,G_2\) have no faithful four-dimensional irreducible representation. The third symmetric power of a nontrivial unipotent of \(\mathrm{SL}_2\) has one Jordan block of size four, inconsistent with the partition \((2,2)\). Therefore
\[
G=G^\circ=\mathrm{Sp}_4.
\]
On descending along \(k=-u^{-2}\) the geometric group contains this \(\mathrm{Sp}_4\) and lies in \(\mathrm{Sp}_4\) by the direct alternating pairing, hence equals it as well.

## 4. Distinct parameters and direct-product monodromy

Consider generic parameter pairs \((N_1,R_1),(N_2,R_2)\) not equal up to simultaneous sign. Suppose their \(u\)-sheaves were geometrically isomorphic up to a rank-one twist \(\chi\). Their geometric determinants are trivial, so \(\chi^4=1\). This is a finite prime-to-\(p\) character, and the eigenvalues of tame inertia at zero on both sheaves are all one. Hence \(\chi\) is unramified at zero. A finite prime-to-\(p\) cover of the affine line tamely ramified only at infinity is trivial by Riemann--Hurwitz; thus \(\chi\) is geometrically trivial.

The isomorphism on \(\mathbf G_m\) extends to the middle extensions on \(\mathbf A^1\). Fourier inversion gives an isomorphism of their reduced cubic pushforward sheaves. The standard \(S_3\)-representation is faithful, so this isomorphism identifies the kernels of the two geometric representations over the common target open, and thus identifies the \(S_3\) Galois closures of the cubic function-field extensions. All order-two subgroups of \(S_3\) are conjugate; consequently the degree-three covers themselves are geometrically isomorphic.

We show that such a cubic cover isomorphism is possible only for simultaneous-sign pairs. An isomorphism is a Möbius transformation \(g\) between their source projective lines, permuting the three poles \(\{1,-1,\infty\}\), with \(f_2=f_1\circ g\). Both maps are odd under \(\iota:y\mapsto-y\), so
\[
f_1\circ g\iota g^{-1}=f_1\circ\iota .
\]
Therefore \(g\iota g^{-1}\iota^{-1}\) is a deck automorphism of the first degree-three cover. Its deck group is trivial: in the \(S_3\) Galois closure, the normalizer of an order-two subgroup is that subgroup itself. Hence \(g\) commutes with \(\iota\). On the three poles, \(\iota\) is a transposition, whose centralizer in \(S_3\) consists only of itself and the identity. A Möbius map is determined by three points, so \(g=1\) or \(g=\iota\). Thus the two parameter pairs are equal or simultaneous negatives, contrary to the assumption. This nonisomorphism up to twist does **not** require their critical-value sets to be distinct; it also covers the exceptional equal critical-value polynomials discussed in the R2 audit.

For pairwise nonisomorphic-up-to-twist sheaves, each with geometric group \(\mathrm{Sp}_4\), the geometric group of their direct sum is the product of the individual groups. Indeed each projection of the identity component is surjective onto the connected simple group, and the subdirect product Lie algebra of simple factors is a product over diagonal-equivalence classes. A diagonal pair would yield a projective equivalence of the two representations (the adjoint type \(C_2\) has no outer automorphism in characteristic zero), hence a rank-one twist: the full two-factor group normalizes the connected diagonal. This has been excluded. This is the Goursat--Kolchin--Ribet step.

For a fourth tensor product with parameter pairs not paired up to simultaneous sign, some pair occurs exactly once. In particular, fixing \(N\ne0\) and considering four \(R_j\), this is precisely the ordinary nonpaired condition. The standard representation of its independent \(\mathrm{Sp}_4\) factor has no invariant vectors, so the tensor product has no geometric invariants. The same holds on the \(k\)-line because restriction to the \(u\)-pullback already has none. The normalized sheaves are pure, with bounded conductor; a tensor of four still has bounded conductor. The compactly supported second cohomology vanishes, and Deligne's square-root bound gives
\[
\sum_{k\in\mathbf F_p^\times}\prod_{j=1}^4K_p(k;N,R_j)=O(\sqrt p).
\]
This removes the conditional fourth-correlation hypothesis for generic nonpaired parameters in R2 Prop.1.3. The dual interval multiplicities still need checking when converting the estimate into an incomplete-moment bound. The nongeneric parameters \(R=0,-N,N/8\) should still be removed before using this theorem. The literal \(k=0\) residue should never be included, since it can contribute a size-\(\sqrt p\) trace at \(N+R=0\).

**Limit of the result:** Even with the square-root four-fold correlation, the original Hölder completion at the critical scales gives \((\sqrt p/K)^{1/4}=1\). Thus it establishes the dense-side gain unconditionally in the verified generic ranges, but cannot by itself cross the \(12/35\) frontier.
