# C6. Positive compensation beats the sharp unweighted Gowers threshold

Independent route C • 2026-12-29 • **Unconditional**, using the established finite-complexity theorem on linear forms in primes. A true-signal obstruction, not a proof for a prescribed Goldbach center. No priority claim.

C4 proved that deleting all true representations of a genuinely rich center has an unavoidable visible mean cost of order \(1/\log X\) for bounded local singular factor, and that pure deletion also costs only that order in every fixed Gowers norm. Does accuracy \(o(1/\log X)\) suffice if the means are matched? **No:** a positive, explicit small-prime compensation gives the following example, without arbitrary sign changes or new primes.

## Statement

Write \(L=\log X,\ I=[X/3,2X/3],\ J=[X,11X/10]\), take \(4X\le Q\le5X\) integral, and use normalized averages and Gowers norms in \(G=\mathbb Z/Q\mathbb Z\). Put \(w(n)=1_{n\in I,\ n\ {\rm prime}}\log n\) at integer representatives \(0\le n<Q\). Let \(\vartheta(q)=1_{q\ {\rm prime}}\log q\). For \(z\ge2\), put \(W_z=\prod_{p\le z}p,\ k_z=W_z/\varphi(W_z)\), and \(K_z(q)=k_z1_{(q,W_z)=1}\).

There exists a single arbitrarily slowly increasing choice \(z=z(X)\to\infty\) (chosen by diagonalization below) so that, for **all but \(o(X)\)** integer centers \(f\in J\), there exists a positive scalar \(a_f=1+o(1/L)\) with the following properties. Define, on the support of \(w\),
\[
 v_f(n)=a_f w(n)\,
     \frac{1-1_{\{f-n\ {\rm prime}\}}}{1-K_z(f-n)/\log(f-n)} ,
 \qquad v_f(n)=0\ \text{off that support}.
\]
The denominators are strictly positive; survivors have weight within a factor \(1+o(1)\) of the original weight and there are no newly created prime positions. Then
\[
 \mathbb E_G v_f=\mathbb E_G w,\qquad
 \mathbb E_{n\in G}v_f(n)v_f(f-n)=0,\qquad
 \|w-v_f\|_{U^d(G)}=o_d(1/L)\quad\text{for every fixed }d\ge1. \tag{1}
\]
The same typical set and slow \(z\) serve all fixed orders in the asymptotic (no effective growing-order claim). The center correlation vanishes exactly, not just asymptotically. All but \(o(X)\) even centers are therefore included too; no claim that this includes an arbitrarily assigned one.

Moreover, a set of \(\gg X\) **even** centers in \(J\) satisfies (1) and
\[
 \mathbb E w(n)w(f-n)\ge c>0,\qquad
 \mathbb E|w-v_f|\asymp 1/L .\tag{2}
\]
Thus a macroscopic actual correlation drops to zero and the perturbation is still visible in total absolute mass; yet it is of strictly smaller order in *every fixed Gowers norm*. No contradiction with C4: the new weight is nonnegative but not a pure 0/1 deletion of the original weights.

## 1. A signed cube cancellation with genuine primes at the base vertices

For fixed \(d,z\), \(K=2^d\), we claim
\[
 \limsup_{X\to\infty}\ 
 \mathbb E_{f\in J\cap\mathbb Z}
 \left\|w(n)\big(\vartheta(f-n)-K_z(f-n)\big)\right\|_{U^d(G)}^K
 \ \ll_d\ 1/z. \tag{3}
\]
Here and below values involving \(f-n\) are used only when \(n\in I\), so \(f-n\asymp X>0\). The normalization in \(f\) uses the number of integers in \(J\), not \(Q\). We may average over all integers, then restrict to even ones using nonnegativity.

**Analytic input.** Use [Tao–Teräväinen, *Quantitative bounds for Gowers uniformity of the Möbius and von Mangoldt functions*, Thm 1.6](https://arxiv.org/abs/2107.02158) or the qualitative finite-complexity linear-forms theorem it states. For fixed dimension/number/coefficient bound, bounded gradients pairwise linearly independent over \(\mathbb Q\), intercepts \(O(X)\) and a convex region in a box of side \(O(X)\), normalized prime-weighted counts have the volume times the local product plus \(o(1)\). Only the qualitative limit with \(d,z\) fixed is used; no unproved Hardy–Littlewood statement for parallel forms is invoked.

Expand the cube average and split it into the finitely many patterns of wrap labels \(e_\omega=\lfloor(x+\omega\cdot h)/Q\rfloor\), where \(x,h_1,\ldots,h_d\in[0,Q)\) and \(\omega\in\{0,1\}^d\). Inside each cell the forms \(n_\omega=x+\omega\cdot h-e_\omega Q\) describe its representatives. Impose all \(n_\omega\in I\) and \(f\in J\); these are convex linear inequalities. Both \(n_\omega\) and \(f-n_\omega\) are then positive and \(\asymp X\), regardless of which signed factors are expanded. All subsets in the expansion have the *same* Archimedean volume on that cell.

The full list of \(2K\) gradients in \((x,h_1,\ldots,h_d,f)\) is
\[
 (1,\omega,0),\qquad (-1,-\omega,1).
\]
Every distinct pair has a \(2\times2\) minor equal to \(1\) or \(-1\): within a family use a coordinate where distinct cube corners differ, and for a mixed pair use the \(x,f\) coordinates. This is why allowing \(f\) to vary changes the problem decisively. At a fixed external \(f\) the two forms at the same corner have parallel linear parts and the cited theorem cannot be used. Degenerate *values* of the variables do not change the gradient test.

For \(E\subset\{0,1\}^d\), keep \(\vartheta(f-n_\omega)\) at vertices in \(E\) and \(K_z(f-n_\omega)\) elsewhere, always retaining all base-vertex true prime weights \(w(n_\omega)\). Replace \(\vartheta\) by \(\Lambda\) for the finite-complexity input: a proper prime power in any one form restricts at least one coordinate with unit coefficient to \(O(\sqrt X\log X)\) possibilities after fixing the others; normalized cost \(O_{d,z}(X^{-1/2}\log^{O_d(1)}X)\). Modulo \(W_z\), all model factors are exactly constant on residue cells. Partition all variables by those classes and apply the theorem to the surviving affine prime forms. For each fixed \(z\) there are finitely many cells, scaling the bounded gradients by \(W_z\) is permissible, and the local condition on prime forms at \(p\le z\) is exactly the normalized indicator of nonvanishing. If such a form vanishes modulo a divisor of \(W_z\) it gives no true prime in the macro range. By CRT, after summing residue cells the resulting normalized density factors are:
* for \(p\le z\), the local density for **all \(2K\) forms**, independent of \(E\). Each model factor contributes exactly \((1-1/p)^{-1}1_{p\nmid f-n_\omega}\) just as the actual prime form does at this prime;
* for \(p>z\), the local density involving the \(K\) base forms and the \(|E|\) selected reflected forms.

All of these local densities, for any subset, are \(1+O_d(p^{-2})\) uniformly for sufficiently large \(p\): each affine hyperplane has density \(1/p\), any two have intersection exactly \(1/p^2\) by the unimodular minor, and two-term inclusion–exclusion bounds the union up to \(O_d(p^{-2})\). Small primes give bounded factors depending only on \(d\). Thus the common small-prime product is \(O_d(1)\), and each tail product at \(p>z\) is \(1+O_d(1/z)\). Upon summing signed terms \((-1)^{K-|E|}\), the leading term cancels exactly, since the volume and the local product through \(z\) were common. Each cell's volume is \(O_d(X^{d+2})\), the normalizing factor is \(\asymp X^{d+2}\), and there are \(O_d(1)\) cells. This proves (3). The identical expansion without any subtractions, with all \(2K\) entries actual, shows
\[
 \mathbb E_{f\in J}\|w(n)\vartheta(f-n)\|_{U^d}^K\ll_d1
\]
for large \(X\). The base-only cube similarly gives \(\|w\|_{U^d}\ll_d1\).

## 2. Transfer to a positive change with exact deletion

Temporarily take \(a_f=1\), calling the output \(v_f^{(0)}\). For fixed \(z\) and sufficiently large \(X\), \(\log(f-n)>2k_z\) throughout the support. The exact identity
\[
 L(w-v_f^{(0)})(n)=w(n)[\vartheta(f-n)-K_z(f-n)]\,
            \frac{L}{\log(f-n)-K_z(f-n)} \tag{4}
\]
follows by putting \(q=f-n\) and using \(\log q\cdot1_{q\ {\rm prime}}=\vartheta(q)\). The final multiplier is \(1+O_z(1/L)\), uniformly. This pointwise estimate alone would not control an unbounded prime cube, so the following check matters. By the cube formula, \(\|g\|_{U^d}\le\||g|\|_{U^d}\), with monotonicity for nonnegative functions. The \(U^d\) norm of the error in replacing the multiplier by 1 is at most
\[
 \frac{C_z}{L}\left(\|w\vartheta(f-\cdot)\|_{U^d}+ k_z\|w\|_{U^d}\right)
\]
by the Gowers triangle inequality. The preceding bounded moment and Minkowski in \(f\) make this error \(o_{d,z}(1)\) in the \(K\)-th mean. Hence
\[
 \limsup_X\,\mathbb E_{f\in J}\left[L\|w-v_f^{(0)}\|_{U^d}\right]^{2^d}
 \ll_d 1/z. \tag{5}
\]

For completeness, choose a diagonal sequence: for each \(m\) select a fixed \(z_m\) large enough that the right side of (5) at \(d=m\) is at most \(m^{-(2^m+4)}\). Choose \(X_m\) so large that the actual expectation for \(X\ge X_m\) is bounded by twice this quantity, and \(k_{z_m}/\log X\le1/m\). Increase these thresholds as necessary. Set \(z(X)=z_m\) on \([X_m,X_{m+1})\). Markov gives a bad-center proportion at most \(2/m^4\) for threshold \(L\|w-v_f^{(0)}\|_{U^m}>1/m\). Gowers monotonicity then gives the simultaneous assertion for every fixed \(d\) on the complementary typical set. The bounds are uniform if the chosen \(Q\in[4X,5X]\) varies; its role in wrap patterns is through bounded-size affine intercepts.

For typical \(f\), \(|\mathbb E(v_f^{(0)}-w)|\le\|v_f^{(0)}-w\|_{U^1}=o(1/L)\), while \(\mathbb E w\gg1\) by the prime number theorem. Take \(a_f=\mathbb E w/\mathbb E v_f^{(0)}=1+o(1/L)>0\). Since \(\|v_f^{(0)}\|_{U^d}\le\|w\|_{U^d}+o(1/L)\ll_d1\), the extra scaling costs \(o_d(1/L)\). The support kills every \(f\)-pair, even if its reflected endpoint fell outside \(I\); cyclic wrapping introduces no new pairs. This proves (1).

## 3. Positive original correlation and visible absolute variation

[C4, Theorem B](C4-sharp-Gowers-deletion.md) unconditionally gives a pool of \(\gg X\) even centers with \(\mathbb E w(n)w(f-n)\ge c\) and \(f/\varphi(f)\le C\). Removing \(o(X)\) exceptional centers leaves \(\gg X\). The original weight removed outright, \(T_f=\mathbb E w(n)1_{f-n\ {\rm prime}}\), is then \(\asymp1/L\): the lower bound follows by dividing the actual correlation by an upper bound on \(\log(f-n)\), and the upper bound follows from the two-form Selberg sieve and bounded \(f/\varphi(f)\). Before scalar normalization the compensation is nonnegative on survivors and there is no other negative change. Since \(\mathbb E(v_f^{(0)}-w)=o(1/L)\), the added mass is \(T_f+o(1/L)\), so \(\mathbb E|v_f^{(0)}-w|=2T_f+o(1/L)\). The final scalar changes absolute mass by \(o(1/L)\). This proves (2).

## Limits and verification

The explicit compensation is center-specific, positive, and tied to a roughness test. It is not the original von Mangoldt function, not a pure prime deletion, and is not claimed to match arbitrary absolute-error AP tests. The use of a varying center in the cube calculation is essential. A local signed input specific to a single prescribed reflection could still rule it out; estimates at a smaller scale or uniform in growing complexity are not excluded.

Run **node verify-C6.mjs**. The receipt records exact finite local cancellation and determinant checks, the compensation identity with rational model weights, exact restoration of mass and support zeros. It does not validate the external analytic theorem or certify the proof in Lean.

