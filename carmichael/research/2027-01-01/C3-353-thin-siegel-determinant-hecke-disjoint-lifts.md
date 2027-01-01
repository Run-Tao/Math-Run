# Exact determinant-level Hecke factorization with disjoint thin-test lifts

January 1, 2027. A special-observable geometry of the affine joining, following the exact Haar mean. For coprime labels and determinant prime to the level it yields an exact Hecke-type factorization and an improved L² norm of its input. It does not bound restriction of the Hecke output to the actual short horocycle.

## 1. Normalization and disjoint base lifts

Use the notation of C3-344, first with \((a,a')=1\), \(Q=aa'\), \(q=Q^2=a^2a'^2\), \(r=a/a'\), \(L=n(\ell)D_r\), \(S=|\ell|\). All thin tests are smoothly truncated in the vertical coordinate at \(\gamma X^\zeta=o(S)\), as in the reviewed Haar theorem. Fix a positive determinant level \(m\) with \((m,q)=1\) in the occupied range \(m/Q\asymp S\). Negative determinant levels are treated by a fixed orientation sign on the second basis vector.

The actual ordered vector pair uses the columns of
\(D M\operatorname{diag}(1,r)\), \(D=\operatorname{diag}(1,a^{-2})\), and integer matrices M with \(\det M=m\) and bottom entries c,d satisfying
\(c\equiv-1\bmod a^2,\ d\equiv-1\bmod a'^2\).
Set \(D_0=aD\in SL_2(\mathbb R)\) and
\(c_1=\sqrt m/a,\ c_2=\sqrt m/a'\), each \(\asymp\sqrt S\).
Then this pair matrix is \(D_0(M/\sqrt m)\operatorname{diag}(c_1,c_2)\).
Define the determinant-level test on the group
\[
 \Phi_m(g)=f(c_1 g e_1)\,f'(c_2 L g e_2).
\]
The Haar column change from C3-344 (with \(|f|^2,|f'|^2\)) gives
\[
 \int_{SL_2(\mathbb R)} |\Phi_m(g)|^2\,dg
       \ll \gamma^2/S^2.                              \tag{1}
\]
Indeed the fixed pair determinant is \(c_1c_2=m/Q\asymp S\); the density integral is \(\ll\gamma^2/S\) by solving for one horizontal coordinate, and the unfolding Jacobian contributes a further \(S^{-1}\).

There is an elementary **disjoint lift property** stronger than a generic Sobolev-norm assertion. For any fixed g, at most one \(\sigma\in SL_2(\mathbb Z)\) has \(\Phi_m(g\sigma)\ne0\). To see this, two such first columns \(g\sigma_1 e_1,g\sigma_2 e_1\) both have length \(O(S^{-1/2})\), since their c1-scaled vectors are in the thin positive horizontal support. Their determinant is integral and has magnitude \(O(S^{-1})<1\) for large X. Thus they are parallel. Their preimages are primitive integral vectors, so they agree up to sign; the positive horizontal support excludes the negative sign. It follows that \(\sigma_2=\sigma_1\begin{pmatrix}1&k\\0&1\end{pmatrix}\) for an integer k. The second columns after applying \(c_2 L\) then differ by \(k c_2 Lg\sigma_1 e_1\), whose vertical component has magnitude \(\asymp |k|S\): writing \(c_1g\sigma_1e_1=(u,v)\) on the first support, that component is
\((c_2/c_1)k(\ell u/r+r v)\), with \(u\asymp1,\ |v|=o(S)\).
Both second vectors cannot be in the truncated thin vertical support unless k=0. This proves disjointness. The argument is independent of signs of the complex-valued tests and persists for their slowly varying x-dependent weights, pointwise in that parameter.

## 2. Exact principal-cover Hecke factorization

Let \(\Gamma=SL_2(\mathbb Z)\), \(\Gamma(q)=\{\gamma\in\Gamma:\gamma\equiv I\bmod q\}\), and set
\[
 F_m(g)=\sum_{\gamma\in\Gamma(q)}\Phi_m(g\gamma).
\]
It is a right-\(\Gamma(q)\)-invariant function. By the disjoint lift property and normalized Haar on \(G/\Gamma(q)\),
\[
 \|F_m\|_2^2
    =\frac1{\zeta(2)[\Gamma:\Gamma(q)]}
                  \int_G|\Phi_m|^2
    \ll \frac{\gamma^2}{S^2 q^3}.
\]
Here \([\Gamma:\Gamma(q)]=q^3\prod_{p\mid q}(1-p^{-2})\asymp q^3\).

Let \(\mathcal R_m\) be the set of matrices R modulo q with \(\det R\equiv m\bmod q\) and the allowed bottom-entry congruences above. There are exactly \(q^2\) such matrices: modulo \(a^2\) the first bottom entry is the unit -1, the other is arbitrary, and for each bottom row one top entry can be chosen freely with the other determined by the determinant; modulo \(a'^2\) interchange the roles. CRT gives the count.

Put \(\delta_m=\operatorname{diag}(1,m)\), and for each allowed R choose \(\eta_R\in\Gamma\) with \(\eta_R\equiv\delta_m^{-1}R\bmod q\), possible because m is a unit modulo q and reduction of \(\Gamma\) is surjective. The integer determinant-m matrices with residue R are exactly those with residue \(\delta_m\) right multiplied by \(\eta_R\). Let \(\mathcal M_m^\delta\) be the former fixed-residue family with residue \(\delta_m\), and define
\[
 T_m^\delta F(g)
     =\sum_{M_i\in\mathcal M_m^\delta/\Gamma(q)}
                  F(g M_i/\sqrt m).
\]
This is a well-defined operator on the principal cover, because left multiplication by \(\Gamma(q)\) permutes the displayed right cosets. Each ordinary right-\(\Gamma\) orbit of determinant-m integer matrices contains exactly one right-\(\Gamma(q)\) coset satisfying the residue condition: choose one representative \(M_0\), invert it modulo q, and solve \(\gamma\equiv M_0^{-1}\delta_m\bmod q\); all lifts differ by the principal subgroup. The ordinary right orbits correspond to index-m column lattices, so the degree is exactly \(\sigma(m)\).

Using normality of \(\Gamma(q)\) in \(\Gamma\), the full actual pair test at this determinant level is identically
\[
 P_m(g)=T_m^\delta\left(\sum_{R\in\mathcal R_m}
                              F_m(\,\cdot\,\eta_R)\right)(gD_0).
                                                               \tag{2}
\]
Indeed group each matrix of residue R as \(M_i\gamma\eta_R\) with \(\gamma\in\Gamma(q)\), commute \(\gamma\) past \(\eta_R\) by conjugation inside the normal subgroup, and sum the resulting Poincaré lift. No congruence masks were averaged away.

Different \(\eta_R\) are distinct modulo \(\Gamma(q)\), and all their Poincaré translates have mutually disjoint support by §1. Consequently the input in (2) has the exact norm relation
\[
 \left\|\sum_{R\in\mathcal R_m}F_m(\,\cdot\,\eta_R)\right\|_2^2
       =q^2\|F_m\|_2^2
       \ll \frac{\gamma^2}{S^2 q}.                    \tag{3}
\]
The square-root factor q is better than the triangle inequality's q². This is a concrete thin-test gain on the actual congruence cover; arbitrary cover functions do not have this disjointness.

## 3. Remaining restriction problem

Formula (2) is an exact Hecke-type correspondence at determinant m prime to q. A spectral \(L^2\) estimate for such fixed-residue correspondences and an effective restriction to the actual thin-test horocycle segment are separate issues. Neither is asserted by (3). Even if a standard unramified Hecke spectral norm were available, converting a Haar-normalized \(L^2\) bound on this enormous cover to the short actual path would require a test-specific argument (the known generic tube obstruction applies). The large left shear L can also make isotropic derivatives expensive; disjoint supports alone do not control arbitrary path evaluations.

At balance \(A=B=T^3,K=T,H=T^4\), the far depth is \(S\asymp T^5\), \(Q\asymp T^6\), \(q\asymp T^{12}\), \(m\asymp SQ\asymp T^{11}\). The nominal dual length \(q/m\asymp T\) might be useful if one can correctly Mellin-separate the determinant weights in an automorphic spectral formula, but spectral parameters, archimedean norms, and congruence residue data must all be retained. This is only an indication of a possible next mechanism, not an appeal to generic mixing.

No statement about determinant levels not prime to q, the whole path-versus-Haar transfer, or the centered x variance follows from this lemma. In particular no global exponent is inferred.

Independent internal mathematical cross-check passed the exact normalization, disjointness, admissible residue count, Hecke factorization, and norm identity. Actual short-path restriction remains open.
