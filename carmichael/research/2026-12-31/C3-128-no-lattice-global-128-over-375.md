# C3-128: No-affine-lattice global transfer to \(1/3+1/125\)

**Unconditional upper-bound proof candidate, 31 December 2026, independently AI-audited.**
\[
 \boxed{C_3(X)\ll_\varepsilon X^{128/375+\varepsilon}
       =X^{1/3+1/125+\varepsilon}.}
\]
This strengthens C3-124 using the directly proved quartic/degree-five height and weighted curve bounds of C3-125/127. It does not use the earlier affine-lattice or dense-cell subdivision argument. It depends on the previously internally reviewed divisor, determinant-moment and switched-modulus square-sieve estimates; external human review of the proof chain remains pending.

## 1. Analytic input, fixed-coordinate uniqueness and prism weights

Use C3-124 §1 with \(z=128/375\): for \(\mathrm{Vol}=\alpha+\beta+\gamma+3\mu\le1\), order/nonnegativity, require \(B_1,B_2\ge z\) and either \(U\ge z\) or \(V\ge z\); split each into the raw \(F\ge z,E\ge F\) or optimized \(R\ge z,F\ge E\) region. The probe conditions of C3-25 are checked again, with exact base margins
\[
 (\min\alpha,\ \max(\beta-\mu),\ \max(F-E-3\alpha))=
 (73/750,-3/125,-101/375),
\]
\[
 (283/2625,-3/125,-477/1750)
\]
on the \(U,V\) regions respectively. These are the prior divisor/moment/sieve inputs only.

The complete equation \(hQ=(1+a^2k)s+a\) fixes \(h\bmod a^2s\), because \(Q\) is a unit modulo both \(a\) and \(s\), without requiring \((a,s)=1\). The certificate checks \(\mu-\alpha-\beta-\gamma<0\) throughout the final regions, so fixing \(Q\) fixes \(h,k\). This is the full-modulus improvement of C3-127, replacing the older narrower \(h=o(a^2)\) requirement.

As in C3-124, choose \(0<u<\gamma\) and \(K=\mu-\alpha>0,W=K+\max(0,u+2\alpha-2\gamma),H_F=\beta+\gamma+W\). Use \(X^u\) horizontal cells, the integer shear and primitive bidegree-\((1,1)\) rational graph. Its complementary-minor and Mahler calculation is as in C3-121/124:
\[
 \mathcal E=\tfrac12\theta(\theta+1)u+
 \tfrac{1+3\theta}{6}(K+W)-\tfrac\theta2 H_F,\quad
 r=\lambda\max(0,\mathcal E).
\]
Take \(\theta=4/5,\lambda=357793/500000\) in every region; \(\lambda\) strictly exceeds the exact reciprocal bivariate rank coefficient. After fixed positive tiny determinant/refinement margins, nonpersistent exponent is at most \(2r\), and persistent factors number \(X^{r+\text{slack}}\). There are \(X^{\alpha+\beta+\gamma-u+\varepsilon}\) base intervals.

## 2. Refined persistent-curve envelope

For absolute irreducible persistent factor \(G(x,y)\), with degree \(d\), \(y\)-degree \(j\), pass through the rational opposite basepoint or use the usual fixed divisor argument. All earlier primitive height and smooth-prime class arguments remain. The constant-denominator \(j=1\) bound for degrees at most four no longer needs the width cap: the projected root progression has step at least \(X^{(\alpha+\beta)/2}\), giving exponent \(\max(0,u-(\alpha+\beta)/2)\). For \(d\ge6\) the general weighted/Pila exponent is at most \(\max(u,K)/6\).

For degree five with \(j\le3\), use the weighted normal monomials (including \(j=0,1\) if needed). Its exponent is at most \(\max(K/5,uK/(2u+3K))\le\max(K/5,u/12+K/8)\). For \(j\ge4\) the leading coefficient degree \(\le1\) and the basepoint height argument yield the uniform upper bound
\[
 \max(0,(5u+K-\beta-\gamma)/25,
              (4u+K-2\alpha-\beta+\gamma)/25).
\]
For \(d=4,j=2\), the new C3-125 direct congruence height bound with present \(p_{22}\) gives (2) therein, and the absent-\(p_{22}\) improved height of C3-127 gives its two affine forms.

Thus the persistent exponent \(p\) is the maximum of the following affine or max-affine terms:
\[
\begin{gathered}
0,\ \max(u,K)/6,\ u-(\alpha+\beta)/2,\ K/5,\ u/12+K/8,\\
(5u+K-\beta-\gamma)/25,\quad(4u+K-2\alpha-\beta+\gamma)/25,\\
(4u+2K-\beta-\gamma)/16,\quad(3u+2K-2\alpha-\beta+\gamma)/16,\\
(u+K)/8-(\beta+2\alpha-2\gamma)/16,\quad(u+K)/8-(\gamma-u)/16,
\end{gathered}
\]
and the old ordinary height terms for \(2\le d\le4,\ 2\le j\le d,(d,j)\ne(4,2)\),
\[
 \frac{d(u+K)-\min(\beta+\gamma+jK,\ 
 2\alpha+2\beta-(\beta+\gamma-u)(d-j)+jK)}{d^2}.
\]
The proof of each of these terms appears in C3-121, C3-124, C3-125 or C3-127. This is convex in the joint parameter vector and \(u\), as is \(r\) by its positive \(W\)-coefficient. Consequently the total exponent
\[
 S=\alpha+\beta+\gamma-u+r+\max(r,p)
\]
is jointly convex, to be verified only at finitely many selected parameter–width vertices.

## 3. Exact universal certificate

Use the standalone, executed [C3NoLattice125Certificate.py](C3NoLattice125Certificate.py). All vertex enumerations and width choices are exact rational arithmetic. For each exact vertex choose \(u\) from a \(10^{-6}\) grid in \((0,\gamma-10^{-5}]\); the chosen point, not its optimality, is what the certificate verifies. Interpolate by the same convex weights as the parameter vertices. The strict linear width conditions, \(\gamma>\alpha\), \(K>0\) and \(h=o(a^2s)\) persist on each region. Fixed positive margins allow a uniform finite degree and refinement budget, absorbed inside the certified gap.

The four branch vertex counts are \(5,9,5,9\). The certificate finds the common global peak
\[
 \max S=\frac{268736487734257}{787500000000000}
 \approx 0.3412526828
 < \frac{128}{375}.
\]
Its exact margin is \(63512265743/787500000000000\), about \(8.06505\times10^{-5}\), strictly exceeding the allocated \(10^{-5}\) sub-budget. A worst vertex is \((104/875,1/7,1/7,521/2625)\) with \(u=52293/500000\). Root actually ran the rational script, all assertions passed, and independent agents computed the same values or independent affine optimization certificates.

The dyadic summation now produces \(X^{128/375+\varepsilon}\) from the existing analytic divisor/moment/square-sieve foundations and the new generic sheared-prism argument, without reusing the affine-lattice result. This is a global candidate over all actual boxes. No full Lean formalization or human peer review is claimed, and the \(1/3\) endpoint remains open.
