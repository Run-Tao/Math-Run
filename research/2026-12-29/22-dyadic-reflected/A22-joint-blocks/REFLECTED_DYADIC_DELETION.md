# A22: Joint dyadic cancellation and long-block deletion in the actual reflected arithmetic sum

**Post-GRH status.** A21 gave a finite polynomial-scale arithmetic representation of the actual compact-weight reflected ratios and removed the true equality and small-lcm regions. This note proves an additional arithmetic localization: use both the twisted Möbius sum and the numerator character sum under GRH, supplemented by Pólya–Vinogradov for the numerator. This yields a uniform dyadic bound, including asymmetric blocks, with power-small deletion of sufficiently long blocks. The remaining critical blocks are not proved to have small total. Our full-family subpower estimate on the imaginary shift axis is also obtainable by crude estimates after a fixed-line analytic contour shift; the new useful conclusion here is the **individual arithmetic block** deletion. No actual ratio asymptotic, inverse-parity weighted estimate, Goldbach theorem, or Lean verification is claimed.

## 1. Fixed-distance \(L\) and reciprocal estimates, proved with the same log branch

Assume Dirichlet GRH including RH. Fix $0<\delta<1/4$, $\theta=1/2+\delta$. For every fixed $\eta>0$ and every nonprincipal character $\chi\bmod N$, primitive or imprimitive, we first show
$$
 |L(\theta+it,\chi)|+|L(\theta+it,\chi)^{-1}|
 \ll_{\delta,\eta} (2N(2+|t|))^\eta.
\tag{22.1}$$
A short self-contained log-smoothing derivation avoids assuming an unproved Dirichlet polynomial truncation near the critical line.

The half-plane $\Re s>1/2$ contains no zeros or poles of nonprincipal $L(s,\chi)$ under GRH; the imprimitive Euler factors are nonzero when $\Re s>0$. Hence there is a single holomorphic log branch there, chosen to agree with the absolutely convergent log Euler product on $\Re s>1$. On $\Re s\ge1/2+\delta/2$,
$$|\log L(s,\chi)|\ll_\delta \log(2N(2+|\Im s|)).\tag{22.2}$$
For $\Re s\in[1/2+\delta/2,2]$, subtract the completed logarithmic derivative at $2+i\Im s$: the zeros within unit height are $O(\log(2N(2+|\Im s|)))$ and their horizontal distance is at least $\delta/2$; the distant terms are bounded by their unit-bin counts against inverse squared distance. The gamma term is bounded by Stirling, uniformly also at bounded heights. For imprimitive $\chi$, each omitted Euler factor has logarithmic derivative bounded by a constant times $\log p\,p^{-\Re s}/(1-p^{-\Re s})$, so their contribution is $O(\log N)$. Integrating the resulting $L'/L$ bound horizontally from $2+i\Im s$, where the Euler log is bounded, establishes (22.2) for the chosen branch; for $\Re s\ge2$ absolute convergence suffices.

At $s=\theta+it$ use the Mellin identity
$$
\sum_{n\ge2}\frac{\Lambda(n)\chi(n)}{\log n}\,n^{-s}e^{-n/Z}
  =\frac1{2\pi i}\int_{(2)}
       \Gamma(v)Z^v\log L(s+v,\chi)\,dv .
$$
It follows by the absolutely convergent log Euler expansion there. Shift to $\Re v=-\delta/2$, crossing only the simple gamma pole at zero, whose residue is $\log L(s,\chi)$. The branch is holomorphic across the strip and (22.2) plus gamma decay justify the contour. Writing $Q=2N(2+|t|)$, the resulting error is $O_\delta(Z^{-\delta/2}\log Q)$ uniformly, including high $|t|$: the bound $\log(2N(2+|t+y|))\le \log Q+\log(2+|y|)$ is sufficient for the absolutely integrable gamma kernel. The smoothed sum itself has modulus $O_\delta(Z^{1-\theta})$ by $\Lambda(n)/\log n\le1$. Take $Z=\log Q$, obtaining
$$ |\log L(s,\chi)|
 \ll_\delta (\log Q)^{1-\theta}+(\log Q)^{1-\delta/2}
 =o_\delta(\log Q).$$
Exponentiating both signs of the real part proves (22.1) for any fixed $\eta>0$. This is at a **fixed** positive distance from the critical line; it does not assert uniformity with $\delta$ shrinking as $1/\log N$.

## 2. Smooth twisted Möbius sums, including all needed derivatives

For a fixed $f\in C_c^\infty((0,\infty))$, write
$$M_{\chi,f}(R)=\sum_{k\ge1}\mu(k)\chi(k) f(k/R).$$
Mellin inversion on 2 gives an integral with $1/L(s,\chi)$; move to $\theta$ under GRH without poles using (22.1). The Mellin transform decays rapidly, giving for every fixed nonnegative integer $j$,
$$ |(R\partial_R)^j M_{\chi,f}(R)|
 \ll_{f,j,\delta,\eta} R^\theta N^\eta,\qquad R\ge1.\tag{22.3}$$
To justify derivatives, each $R\partial_R$ replaces the test by $-x f'(x)$, another fixed compact smooth weight, so the same proof applies. We will also use $f_\alpha(x)=f(x)x^{i\alpha}$ with $\alpha\in\mathbb R$. All constants in (22.3) for these tests grow at most as a fixed polynomial in $1+|\alpha|$: on the moved line the Mellin transform is shifted vertically by $\alpha$, and the differentiated weight only adds polynomial factors. This will justify an exact Fourier superposition of arbitrary two-variable compact tests.

## 3. Dyadic numerator blocks: a second Mellin shift and Pólya–Vinogradov

Retain the notation of A21, in particular $X\le N$, $|w|\le\rho=1/100$, $Y=N^{1+\epsilon_1}$ and a fixed sufficiently high smoothing power $M$ for any prescribed power-error regularization. Write $u=\Re w$ here. Fix a nonnegative smooth dyadic partition of unity: choose $\vartheta(x)=1$ on $[0,1]$, $\vartheta(x)=0$ on $[2,\infty)$, nonincreasing smooth, and $U(x)=\vartheta(x)-\vartheta(2x)$ on $(0,\infty)$. Then $U$ is supported in $[1/2,2]$, and $\sum_{j\ge0}U(d/2^j)=1$ for each integer $d\ge1$ by telescoping. Put $D=2^j$ and define for a one-variable test $f$
$$
S_{\chi,f}(D,w)
 =\sum_{d\ge1}U(d/D)\chi(d)d^{-1-w}\psi_{Y,M}(d)
                  M_{\bar\chi,f}(Xd).
\tag{22.4}$$
The crossed numerator index $d$ is deliberately coupled to the $\bar\chi$ Möbius sum at scale $Xd$ (rather than estimated independently of the numerator). The smoothing factor is exactly the one in A21.

On the support of $U$, put
$$H_{\chi,D}(x)=U(x)x^{-1-w}\psi_{Y,M}(Dx)M_{\bar\chi,f}(XDx).$$
For every fixed $j$, (22.3) gives
$$
\|H_{\chi,D}^{(j)}\|_\infty
 \ll_{f,j,\delta,\eta,M}
    (XD)^\theta N^\eta \exp[-c_M(D/Y)^M].\tag{22.5}
$$
Here $c_M>0$ is fixed and may be small. Derivatives of the smoothing factor produce fixed polynomials in $(Dx/Y)^M$ times the exponential, absorbed by reducing the exponent constant. On $[1/2,2]$, derivatives of $x^{-1-w}$ are uniformly bounded for $|w|\le\rho$, and (22.3) gives all required derivatives of the crossed sum. For $f=f_\alpha$ the bound gains only a fixed polynomial in $1+|\alpha|$ as before.

### 3.1 First numerator bound by a new smooth Mellin shift

As $S_{\chi,f}=D^{-1-w}\sum_d\chi(d)H_{\chi,D}(d/D)$, we can Mellin invert this latter sum against $L(s,\chi)$ and move its line to $\theta$ using (22.1). For each fixed $\chi$ the test is smooth compact; the uniform derivative bound (22.5) yields uniform rapid vertical decay of its Mellin transform, with the indicated size. Thus
$$|S_{\chi,f}(D,w)|
 \ll X^\theta N^\eta D^{2\theta-1-u}e^{-c_M(D/Y)^M}.
\tag{22.6}$$
We absorbed the finitely many $N^\eta$ factors into a single arbitrary $N^\eta$ by choosing smaller initial exponents in (22.1)–(22.5). This genuinely uses cancellation in both the Möbius and numerator character sums. The crude count of $d$ would have given $D^{\theta-u}$ rather than $D^{2\theta-1-u}$.

### 3.2 Complementary numerator bound by character partial sums

Let $r$ be the conductor of $\chi$. For a primitive nonprincipal character modulo $r$, the Pólya–Vinogradov bound on any interval is $\ll\sqrt r\log(2r)$: by its additive Fourier expansion the nonzero Gauss sums have magnitude $\sqrt r$, and the sum of the geometric-kernel bounds over nonzero residues is $O(r\log r)$ before division by $r$. Complete periods cancel. For imprimitive $\chi$, write $\chi(n)=\chi^*(n)1_{(n,P)=1}$ with $P=\prod_{p\mid N,p\nmid r}p$. Inclusion-exclusion over $d\mid P$ reduces every interval sum to at most $\tau(P)$ primitive interval bounds (with unit factors $\chi^*(d)$); hence
$$\sup_I\left|\sum_{n\in I}\chi(n)\right|
 \ll \sqrt r\,N^{o(1)}.$$
Abel summation over $[D/2,2D]$ using (22.5) with $j=0,1$ bounds the numerator sum by its maximum partial sum times $O((XD)^\theta N^\eta e^{-c_M(D/Y)^M})$. After the $D^{-1-w}$ factor,
$$|S_{\chi,f}(D,w)|
 \ll X^\theta N^\eta D^{\theta-1-u}\sqrt r\,e^{-c_M(D/Y)^M}.\tag{22.7}$$
The ordinary trivial interval bound $O(D)$ is also available, but no better than the $D^\theta$ in (22.6) for $D\ge1$.

Combining (22.6)–(22.7),
$$\boxed{|S_{\chi,f}(D,w)|
 \ll X^\theta N^\eta D^{\theta-1-u}
         \min(D^\theta,\sqrt r)\,e^{-c_M(D/Y)^M}.}\tag{22.8}$$
Constants depend on fixed test and the fixed analytic/smoothing parameters but not on $D,X,N$ or the character. In particular this proof does not assume that the coefficients inside $M_{\bar\chi,f}(Xd)$ are independent of the numerator character.

## 4. Actual joint dyadic block estimate, valid for arbitrary compact W

For a separable weight $W(v_1,v_2)=f(v_1)g(v_2)$ in A21 (21.6), let $J_{D,E}$ be its centered contribution with extra smooth cutoffs $U(d/D)U(e/E)$. Its exact representation by crossed factors is
$$
J_{D,E}(X,w)=\frac1{X\phi}
          \sum_{\chi\ne\chi_0} S_{\chi,g}(D,w)S_{\bar\chi,f}(E,-w).
\tag{22.9}$$
This is just expansion of the two crossed numerator–Möbius sums: the $d,k$ variables come with $\chi(d)\bar\chi(k)$, and the $e,r$ variables with $\bar\chi(e)\chi(r)$. Thus the sum over nonprincipal characters implements the centered subtraction in A21 exactly, with no assumption on the size of the uncentered congruence or principal background individually.

For an arbitrary fixed $W\in C_c^\infty((0,1)^2)$, set $\mathcal W(x,y)=W(e^x,e^y)$, a compact smooth log-coordinate function. Choose fixed $f_0,g_0\in C_c^\infty((0,\infty))$ equal to 1 on the projections of the support of $W$. Fourier inversion in these coordinates gives the exact superposition
$$
W(v_1,v_2)=\frac1{(2\pi)^2}\int_{\mathbb R^2}
 \widehat{\mathcal W}(\alpha,\beta)
 [f_0(v_1)v_1^{i\alpha}][g_0(v_2)v_2^{i\beta}]
\,d\alpha d\beta .
$$
The equality holds also outside the support, since the Fourier inverse of $\mathcal W$ is zero there. The coefficient transform is rapidly decreasing, so is integrable against any fixed polynomial in $|\alpha|,|\beta|$. By §2–3 the dyadic bounds for the modulated one-variable tests have just such polynomial constants. Thus Fubini and absolute integration of the bounds extend (22.9)'s estimate to general compact $W$. At each fixed $D,E$, the underlying arithmetic sum is finite in $r,k$ by support and has finite dyadic numerator lengths, so the Fourier representation is also justified directly in (21.6).

Applying (22.8) twice, using $r\le N$ and the same conductor for $\chi,\bar\chi$, gives the **actual** joint dyadic estimate:
$$\boxed{\begin{aligned}
 |J_{D,E}(X,w)|\ll{}&
 X^{2\theta-1}N^\eta D^{\theta-1-u}E^{\theta-1+u}
       \min(D^\theta,\sqrt N)\min(E^\theta,\sqrt N)\\
 &\hspace{15mm}\times
  \exp[-c_M((D/Y)^M+(E/Y)^M)] .
\end{aligned}}\tag{22.10}$$
One can retain $\sqrt r$ instead of $\sqrt N$ inside the character average if working conductor by conductor, with the same normalization and character multiplicities.

Since $\min(D^\theta,\sqrt N)\le D^\delta\min(D^{1/2},\sqrt N)$, an especially convenient equivalent upper bound is
$$\boxed{
 |J_{D,E}(X,w)|\ll
 X^{2\delta}N^\eta (DE)^{2\delta}(E/D)^u
 \min(1,\sqrt{N/D})\min(1,\sqrt{N/E})
 e^{-c_M((D/Y)^M+(E/Y)^M)} .
}\tag{22.11}$$
This treats asymmetric blocks as well as comparable ones. It requires no auxiliary ratios or shifted Möbius cancellation assumption beyond the stipulated GRH input.

## 5. Explicit power-deletion region and residual arithmetic scale

The A21 regularization may use any fixed $\epsilon_1>0$ and high fixed $M$ to make its analytic error $O(N^{-B})$ for arbitrary prescribed fixed $B$. Dyadic numerator scales larger than $N^K$ for fixed $K>1+\epsilon_1$ have negligible contribution by the exponential factors in (22.11), even summed over the infinite partition. On all remaining blocks $1\le D,E\le N^K$ write $D=N^d,E=N^e$. Since $X\le N$, the factor $X^{2\delta}(DE)^{2\delta}N^\eta$ can be made $\le N^{\eta_0}$ for arbitrary fixed $\eta_0>0$ by choosing the fixed $\delta,\eta$ sufficiently small in terms of $K,\eta_0$. This is a choice of a fixed-distance auxiliary contour, not a shrinking contour and not a uniform bound in $\delta$.

The remaining exponent is
$$\mathcal B(d,e;u)=u(e-d)-\tfrac12\big((d-1)_++(e-1)_+\big),\qquad x_+=\max(x,0). \tag{22.12}$$
For any fixed slack $\nu>0$, every block in the region $\mathcal B(d,e;u)\le-\nu$ has collectively power-small total, uniformly in shifts $|u|\le\rho$ satisfying that region condition: use $\eta_0<\nu/4$ and sum the $O_K((\log N)^2)$ dyadic blocks. E.g. the bound is $O(N^{-\nu/2})$ for large $N$. This is a deletion of the **centered actual joint blocks**; the corresponding separate congruence and background are not presumed small. A region selected using the particular $u=\Re w$ is only a pointwise bound; if one subsequently uses Cauchy differentiation in $w$, one must choose the deleted set of blocks independently of $w$ on the entire circle/disk (as in the uniform fixed-radius consequence below), so that the remaining analytic function is not defined by a shift-dependent cutoff.

Some concrete consequences:

* If $\Re w=0$, or more generally $|\Re w|\le C/\log N$ with fixed $C$, then for any fixed $\nu_1>0$ all blocks with either $D\ge N^{1+\nu_1}$ or $E\ge N^{1+\nu_1}$ have collectively power-small total. The shift factor $(E/D)^u$ on the polynomial range is then bounded by a constant.
* For the fixed complex disk $|w|\le\rho$, $\max_{e\ge0}\mathcal B(d,e;u)\le \rho-(1/2-\rho)(d-1)$ whenever $d\ge1$, and similarly with $d,e$ reversed. Thus for any $\nu_1>\rho/(1/2-\rho)=1/49$, all blocks with $D\ge N^{1+\nu_1}$ or $E\ge N^{1+\nu_1}$ are uniformly power-small. In particular the explicit A21 numerator smoothing at $Y=N^{1.1}$ can be reduced to dyadic blocks up to $N^{1.03}$ in both variables on this fixed disk, up to a power-small error. The smooth partition only enlarges physical index lengths by fixed factors.
* More finely, if both $d,e\ge1$ the exponent is $1-\tfrac12(d+e)+u(e-d)$. If $d\le1<e$ it is $u(e-d)-(e-1)/2$. These formulas retain admissible long blocks when the shift favors them, and delete blocks even with asymmetric scales exactly when their margin is negative. The conclusion is not that arbitrary long congruences have canceled.
* The low-product/lcm deletion and exact-equality cancellation from A21 are independent. Their bounds apply also when keeping smooth dyadic selections in $d,e$: their individual pair estimates were summed absolutely with respect to $d,e$, so bounded cutoff factors do not affect the argument. In using the dyadic bound to delete actual centered blocks first, one may subsequently remove true equalities and the low-lcm part from the retained weighted selection with those A21 bounds.

This describes the residual polynomial arithmetic scale. At $X=N$, the physical $r,k$ indices remain up to $N D,N E$, and $dr,ek$ up to $NDE$; for imaginary scaled shifts this can be reduced to $N^{3+o(1)}$ in the exponent sense that for every fixed $\nu_1>0$ a cutoff $N^{3+2\nu_1+o(1)}$ suffices with a fixed power-small error. It does not imply a uniform limit with $\nu_1=\nu_1(N)\to0$. Critical blocks with $D,E\le N$ need not decay by this bound; they include genuine nonzero congruences.

### 5.1 Full integrated size and conductor-sensitive version

As a corollary, $D^{-u}\min(1,\sqrt{N/D})\le N^{\max(0,-u)}$ for $D\ge1$ and $|u|<1/2$, with the analogous bound for $E^u$. Summing (22.11) on the polynomial range and taking $\delta,\eta$ sufficiently small gives, for every fixed $\epsilon_2>0$,
$$ |J_N^\vee(X,w)|\ll_{W,\epsilon_2} N^{|\Re w|+\epsilon_2},\qquad 1\le X\le N,\ |w|\le\rho. \tag{22.13}$$
The regularization error from A21 is arbitrarily power-small and can be included. This growth estimate on the compact full-line test is also consistent with a simpler direct analytic fixed-line estimate; the important content of (22.10)–(22.12) is its arithmetic-block uniformity. In particular an imaginary or $O(1/\log N)$ real-shift germ is bounded by every fixed positive conductor power, but not shown to be $O(1)$ or to tend to the model. An $N^{\epsilon_2}$ bound for every fixed $\epsilon_2$ is not a qualitative $o(1)$ statement.

The character-specific versions of (22.8)–(22.11) allow $\sqrt r$ instead of $\sqrt N$ for conductor $r$. The same summation gives a per-character normalized contribution $O(N^{\epsilon_2}r^{|\Re w|})$ before its $1/\phi$ family averaging. Indeed replace $N$ by $r$ in the two minimum factors only, leaving the uniform $N^\eta$ and polynomial range factors in place. Thus characters of conductor $r\le N^{1-\nu_0}$ contribute in total at most
$$O\big(N^{-\nu_0+(1-\nu_0)\rho+\epsilon_2+o(1)}\big)$$
using $\#\{\chi:\operatorname{cond}\chi\le N^{1-\nu_0}\}\le\tau(N)N^{1-\nu_0}$ and $\phi=N^{1-o(1)}$. This is negligible for fixed $\nu_0>\rho/(1+\rho)$ after choosing $\epsilon_2$ small. A conductor-relative version of (22.12) likewise uses $r$ as the threshold in the minimum factors. These are estimates on the character sums. If characters are actually deleted, the remaining average should not be identified with A21's exact all-nonprincipal centered congruence projector without a separate conductor decomposition.

## 6. What remains

A20 validates a compact-weight actual direct-ratios average at critical arithmetic scale. A21 regularizes the actual reflected counterpart by joint arithmetic coefficients, removes all true equalities and a low-lcm block. A22 shows further genuine cancellation **inside arithmetic dyadic numerator blocks**, sufficient to eliminate the above extreme regions uniformly even in the complex shift disk. The retained nonzero congruence correlations have the structure described in A21 §5, with unit restrictions, two linked linear forms and a centered subtraction. Their total has no established fixed-constant asymptotic here. No actual ratio hypothesis has been imported as an assumption beyond GRH, but the present bounds for the residual blocks do not approach the needed signed $o(1)$ error.

The power-deletion region concerns the compact arithmetic test and original reflected ratio integral. It does not by itself control the inverse-parity exponential amplifier or rational noncompact tests of A16. It would be incorrect to claim a Goldbach proof simply from this block deletion.

## 7. Reproducibility

The accompanying standalone JS program checks the piecewise arithmetic exponents in exact scaled-integer form, the global bound on their exponents, and the claimed uniform extreme-length deletion on a finite grid. These checks corroborate algebra only. All analytic estimates use the written contour and summation proofs and were not compiled in Lean.
