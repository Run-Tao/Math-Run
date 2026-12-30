# C3-67 — Two-stage determinant subdivision for factorable first parameter

**Scope (independently reconstructed and cross-audited by AI mathematical reviewers).** A strict unconditional restricted-sector improvement at the critical
\(X=T^{35}\), \((A,B,C,M,H,K)=(T^4,T^5,T^5,T^7,T^6,T^3)\) box.
This uses the cell distribution, line count and composite-modulus quadric
determinant of [Antigravity-R2 Energy-Geom §§1.1–1.4](../../antigravity_r2/Antigravity-R2-Energy-Geom-Reviewed.md) (audited separately; use its corrected strict pre-deletion margins).
It does **not** improve the global \(12/35\) exponent, and does not claim an
entirely new proof of those underlying lemmas. Prime/rough \(a\) survives.

## Theorem
Fix \(0<\delta\le \Delta_0 <61031228/174665519
=0.3494177233\ldots\). The number of actual tuples in the above critical
box for which \(a\) has some divisor \(e\) with
\(T^\delta\le e\le T^{\Delta_0}\) is
\[
 N_{\rm fact-a}\ll_{\delta,\Delta_0,\varepsilon} T^{12-c+\varepsilon}
\]
for some \(c=c(\delta,\Delta_0)>0\). The strict saving persists in a
sufficiently small open neighborhood of the critical exponent box
(with the standard ordering/volume restrictions). This is a **strict**
saving, not a claimed universal formula \(c=2\delta/9\).

### 1. Preliminary deletions and localized coefficient field

The Antigravity-R2 preliminary deletion \(g=(a,s)>T^\eta\) costs
\(T^{12-\eta+\varepsilon}\): for fixed divisor \(d\mid a,s\),
there are \(O(AC/d^2)\) positive pairs, \(O(K)\) choices of \(k\),
and divisor-many \(h\mid ts+a\). Likewise delete a square divisor
\(d_s^2\mid s,\ d_s>T^\eta\), costing \(T^{12-\eta+\varepsilon}\).
Hence the product
\[
 s_*=\prod_{p\parallel s,\ p\nmid a}p\gg T^{5-4\eta}
\]
on retained points (the complete powerful support of \(s\) is at most
\(T^{3\eta}\)).

Also delete any \(a\) with a square divisor \(f^2\mid a,\ f>T^{\eta_a}\).
For each such \(f\le\sqrt{2A}\), there are \(O(A/f^2)\) values of \(a\),
and fixing \(a,k,s\) leaves divisor-many \(h\) (and hence at most one
ordered pair \(b,c\)). This costs \(O_\varepsilon(T^{12-\eta_a+\varepsilon})\).
Consequently the full powerful part
\(a_{\rm pow}=\prod_{p^j\parallel a,\,j\ge2}p^j\) is at most \(T^{3\eta_a}\).

Choose a qualifying divisor \(e\) canonically and partition it into
dyadic ranges \(e\asymp T^\Delta\), \(\delta\le\Delta\le\Delta_0+o(1)\).
Put \(d=a/e\), \(D=T^{4-\Delta}\). Fix \((b_0,s_0)\bmod d\)
and write \(g_d=(d,s_0)\), \(d'=d/g_d\), so
\(d'\gg T^{4-\Delta-\eta}\).
As in the original cell proof, the lifted affine lattice has determinant
\(d\), and, in integer lattice coordinates \(\ell\),
\[
 s'=s/g_d=c_0+d'L(\ell),\quad (c_0,d')=1,\qquad
 R_0(\ell)=\frac{h((a+b)s-b^2)-s-a}{d^2}\in\mathbf Z[\ell].
\]
Every cubic coefficient of \(R_0\) is divisible by \(d\), and
\(g_d e^2 k\,s'=R_0\). The affine map from \(\ell\) to \((b,s,h)\)
is invertible over \(\mathbf Q\), with integral matrix determinant
\(\pm d^4\). On \(s'=0\), \(d^2R_0=-(hb^2+a)\), a nonzero irreducible
cubic in the two physical coordinates \(b,h\).

**Improved size of the integer variable.** Write \(e=e_0 e_b\), where
\(e_b\) is the entire divisor of \(e\) supported on primes dividing \(d\).
Every such prime occurs to exponent at least two in \(a=de\);
thus \(e_b\mid a_{\rm pow}\), \(e_b\le T^{3\eta_a}\), and
\((e_0,d')=1\). Use
\[
   Y=g_d e_b^2 k,\qquad R=R_0/e_0^2,\qquad Ys'=R,
   \quad |Y|\ll T^\kappa,\quad \kappa=3+\eta+6\eta_a .
\]
The determinant arguments are unchanged with coefficients of
\(R\) in \(\mathbf Z_{(d')}=\{u/v\in\mathbf Q:(v,d')=1\}\):
every cubic coefficient lies in \(d'\mathbf Z_{(d')}\),
and the truncated geometric-series expansion of \(1/s'\) is already
performed in that ring. Actual evaluation matrices use the integer
variables \(Y,\ell\), hence their determinants are integers; divisibility
by a power of \(d'\) in the localization implies ordinary integer
divisibility. Polynomial heights remain bounded by a power of \(T\).
The line/quadric non-zerodivisor assertions over \(\mathbf Q\) are not
affected by division by the nonzero constant \(e_0^2\).
In particular no assumption that \(e,d\) are coprime is necessary.

### 2. Cell distribution and unbalanced branches

In the cell notation of Antigravity-R2, the three physical lift widths
are \(J=Z=T^{1+\Delta},\,V=T^{2+\Delta}\), \(P=JZV\), and
\(r_0=(D/P)^{1/3}=T^{-4\Delta/3}\).
The number of cells is \(O(AD^2)=O(T^{12-2\Delta})\).
Use the exact cell distribution lemma there:
\[
 \#\{\lambda_1\le r\}\ll_\varepsilon
 T^\varepsilon AD^2(r/r_0)^3,\qquad
 \sum_{\rm cells}\lambda_2^{-1}\ll_\varepsilon
 T^{12-2\Delta/3+\varepsilon},
\]
at the central point, for \(1/J\ll r\ll r_0\).
(The second term \(ADr^2\max(J,Z)V\) in the neighborhood statement
is absorbed by the first on the balanced range; its unbalanced
sum has a separate strict margin.)

Take \(\beta_*=2\Delta/9\).
The original shortest-vector line argument for cells with
\(\lambda_1\le r_0T^{-\beta_*}\) gives
\(O_\varepsilon(T^{12-2\Delta/9+\varepsilon})\);
the other terms \(AD^2\), the reciprocal-\(\lambda_2\) sum and exceptional
nonconstant-\(s\) lines \(O_\varepsilon(T^{10+\Delta+\varepsilon})\)
are all strictly smaller than \(T^{12}\).
Constant-\(s\) line CRT uses \(s_*\gg T^{5-4\eta}\gg J\).
Cells whose third successive minimum exceeds the scaled box diameter may also be removed by
\(O(1+\lambda_2^{-1})\) lines, with the same exceptional-line bound.
There is no assumption that all cells contain full-rank point sets.

For a remaining shell
\(\lambda_1\asymp r_0T^{-\beta}\), \(0\le\beta\le\beta_*\)
(up to \(O(1/\log T)\) endpoints), at most
\(O_\varepsilon(T^{12-2\Delta-3\beta+\varepsilon})\) cells occur, and each
has integer lattice coordinates in a cube of side
\(O(L_0)\), \(L_0=T^{4\Delta/3+\beta}\).
For \(\Delta_0<0.35\), all the preceding line and minor inequalities of
the original proof retain strict margins; explicitly
\(r_0^2 ZV=T^{3-2\Delta/3}\ll D=T^{4-\Delta}\),
and \(\lambda_1\)'s lower bound does not intervene in the balanced shells.

### 3. First subdivision before the three-dimensional determinant

Choose a fixed \(u>6/5\), sufficiently close to \(6/5\), with \(u<4/3\).
Set \(L_1=T^{u\Delta}\). Partition each \(L_0\)-cube into
integer-coordinate subcubes of side \(O(L_1)\) by integer translations.
Because \(L_1\le L_0\) up to absolute constants, the total number in
one shell is
\[
 T^{12-2\Delta-3\beta+\varepsilon}
        O((L_0/L_1)^3)
 \ll_\varepsilon T^{12+2\Delta-3u\Delta+\varepsilon}.
\]
Integer affine translations preserve the integral lattice, the unit
constant of \(s'\bmod d'\), localization of coefficients, the degree-3
coefficient divisibility, and nonvanishing on \(s'=0\).
The three-dimensional composite-modulus determinant can therefore
be applied separately on every occupied subcube, with **side exponent
\(u\Delta\)**, instead of the original exponent
\(4\Delta/3+\beta_*\). Its fixed certificate \(D=200\), weight \(5/2\)
has
\[
(S,J_1,V_0)=(258845870,10933840,38715994).
\]
It gives a nonzero bounded-degree auxiliary polynomial in the cube
provided
\[
 (4-\Delta-\eta)V_0 > (u\Delta)S+(3+\eta+6\eta_a)J_1. \tag{1}
\]
The affine Pila theorem (as in the original proof) bounds any
geometrically irreducible factor of degree \(\ge3\) by
\(O_\varepsilon(L_1^{4/3+\varepsilon})\).
All such factors therefore contribute
\[
 O_\varepsilon(T^{12+(2-5u/3)\Delta+\varepsilon}),
\]
a strict saving. Non-geometrically-irreducible irreducible rational
factors are handled by their bounded-degree intersections, \(O(L_1)\)
points. Planes likewise use the existing two-dimensional determinant
(\(S,J_1,V_0)=(486,33,92)\), with \((1)\) for these constants;
constant-\(s\) planes use \(54(5-4\eta)>440u\Delta\) and the existing
saturated plane basis argument (not an asserted exact planar Jacobian).
These cost \(O_\varepsilon(L_1^{1+\varepsilon})\) points per subcube
and yield \(T^{12+(2-2u)\Delta+\varepsilon}\).
The total number of factors of the auxiliary polynomial is bounded
by its fixed degree.

### 4. Quadratic grid lemma and second subdivision

**Grid lemma.** A nonzero real polynomial of degree at most two in
three variables has a zero set meeting at most \(O(n^2)\) closed cubes
of an \(n\times n\times n\) rectangular grid, uniformly in its
coefficients. (Enlarging or translating the outer cube changes only the
absolute constant.)

*Proof.* In any coordinate direction, at most two grid planes can be
contained identically in the zero set; they contribute \(O(n^2)\) cubes.
Every other grid plane cuts a real plane conic of degree at most two.
Such a plane conic meets \(O(n)\) planar grid squares: the \(O(n)\) grid
lines meet it in at most two points each, except for at most two contained
lines in either family (each such line meets \(O(n)\) squares);
every remaining square meeting the conic in its interior but not on its
boundary contains an entire connected component. A real quadric in
\(\mathbf R^m\) has uniformly boundedly many connected components:
diagonalize the symmetric quadratic part and complete squares; if a
nonzero linear term in a null direction remains, it is a single graph,
otherwise the level set of a diagonal quadratic form is empty,
connected, or a two-component hyperboloid, times a Euclidean nullspace.
This includes the degenerate and isolated cases. Thus only \(O(1)\)
interior-only planar squares can occur. The \(O(n)\) non-contained planes
in each direction contribute \(O(n^2)\) cubes with a boundary intersection
(incidences at grid edges/corners have bounded multiplicity). A cube
meeting the quadric but with no boundary intersection contains an
entire connected component of the global quadric, hence there are only
\(O(1)\) such cubes. This proves the claim. \(\square\)

Choose \(v>2-u\), sufficiently close to \(4/5\), with \(0<v<u\).
Set \(L_2=T^{v\Delta}\).
For each quadratic auxiliary factor in an \(L_1\)-cube, subdivide further
into integer-coordinate cubes of side \(O(L_2)\).
By the grid lemma only \(O((L_1/L_2)^2)\) of these can contain points on
the quadric. The original audited quadric Hilbert-function determinant
(Lemma 1.4, with degree cutoff \(D_q=100\)) applies on each such cube,
using the unit-localized polynomial \(R\) above and side exponent
\(v\Delta\). The degree of its restriction to \(s'=0\) remains unchanged
under translations. If the restriction is a nonzero constant, the
original coefficient-height/divisor argument applies without an
inequality. Otherwise its certificate is:
\[
\begin{array}{c|r|r|r}
 \deg(Q|_{s'=0})&S&J_1&V_0\\ \hline
 1&746410&27270&89225\\
 2&811070&53720&193109
\end{array}
\]
and the required strict inequality is
\[
 (4-\Delta-\eta)V_0 > (v\Delta)S+(3+\eta+6\eta_a)J_1. \tag{2}
\]
Its proof uses filtered Hilbert dimensions over \(\mathbf Q\), not the
reduction of the quadric leading coefficient modulo \(d'\); every
surviving ordinary evaluation determinant must have linearly
independent columns in \(\mathbf Q[\ell]/(Q)\).
The non-zerodivisor argument in
\(\mathbf Q[\ell]/(Q,s')\) also remains valid after rational unit scaling
of \(R_0\), since the restricted cubic \(hb^2+a\) is irreducible and
each factor of \(Q|_{s'=0}\) has degree at most two.
Thus each occupied cube gives a second independent polynomial
and \(O_\varepsilon(L_2^{1+\varepsilon})\) points.
Combining initial subcube count, grid lemma and this curve bound gives
\[
 \begin{aligned}
 T^{12+2\Delta-3u\Delta+\varepsilon}
     (L_1/L_2)^2 L_2
 &\ll_\varepsilon T^{12+(2-u-v)\Delta+\varepsilon},
 \end{aligned}
\]
which is strictly below \(T^{12}\) because \(u+v>2\).

### 5. Exact thresholds and uniformity

At limiting choices \(u=6/5,\ v=4/5,\eta=\eta_a=0\),
inequalities (1) and (2) become
\(\Delta<(4V_0-3J_1)/(V_0+wS)\), with \(w=u\) or \(v\).
The corresponding exact thresholds are
\[
\begin{array}{c|c|c}
 {\rm determinant}&{\rm fraction}& {\rm decimal}\\ \hline
 3{\rm D}, D=200&61031228/174665519&0.3494177233\\
 2{\rm D\ varying\ plane},D=10&1345/3376&0.3984004739\\
 2{\rm D\ quadric}, D_q=100,\widetilde d=1&275090/686353&0.4007995885\\
 2{\rm D\ quadric}, D_q=100,\widetilde d=2&
  {\displaystyle(4\cdot193109-3\cdot53720)\over
  \displaystyle193109+(4/5)\cdot811070}&>0.7
\end{array}
\]
For the constant-\(s\) plane,
\(54\cdot5/(440\cdot6/5)=45/88=0.51136\ldots\), also larger.
Thus for a fixed \(\Delta_0<61031228/174665519\), choose
\(u-6/5,\ v-4/5,\eta,\eta_a>0\) so small that all strict inequalities
hold uniformly for \(\delta\le\Delta\le\Delta_0+o(1)\).
All recovered contributions are bounded by
\(T^{12-c+\varepsilon}\) for some
\[
 0<c<\min\{\eta,\eta_a,2\delta/9,
            (5u/3-2)\delta,(u+v-2)\delta,(2u-2)\delta\}.
\]
Other previously displayed line/degenerate margins are larger or may be
included in the minimum. The \(O(\log^2 T)\) decompositions are absorbed
into \(T^\varepsilon\).
For neighboring exponent boxes, the cell-count, lifting widths, CRT,
minor and determinant inequalities are continuous piecewise-linear
inequalities in the size exponents, and all relevant comparisons above
are strict uniformly on the compact \(\Delta\)-interval. A sufficiently
small common neighborhood therefore retains a positive saving
below \(X^{12/35}\). No fixed numerical neighborhood radius is claimed
here without a separate exact certificate.

**Attribution and limits.** The original composite-divisor cell grouping,
shortest-vector distribution, and quadric Hilbert-function lemma are
the Antigravity Round 2 results; the two-stage subdivision and localized
removal of the coprime part of \(e^2\) are the extensions here.
These finite rational thresholds do not formalize the analytic/geometric
lemmas. The complement can still contain prime or rough \(a\) and is
not shown power-sparse. The theorem is restricted to actual tuples.
