
# Physical nonzero two-plane conic rigidity

January 2, 2027. Structural consequence of the independently reviewed first and second cross planes. No aggregate bound on the parameters.

Fix actual distinct physical rows \(q=bc,s=b+c\), \(q'=b'c',s'=b'+c'\), positive pairwise-coprime factors within each row, \(b,b'\asymp B,\ c,c'\asymp C_0,\ B\le C_0\). On the genuine weak cross-plane chart with common coprime a labels, signed nonzero t,t′, integer first cross \(\mathscr C\) and second cross \(\mathscr D=D_c\), the exact relation is
\[
 \mathscr C s s'+q't's'-qt s=qq'\mathscr D .
\]
Consider the residual \(\mathscr D\ne0\). At cap \(B=Z^{15},C_0=Z^{17},T=Z^{12},|t|,|t'|\ll T\), keep the uniform strict margins \(T\ll B,\ C_0T\ll B^2\). Then
\[
 \mathscr C=\frac{q q'}{ss'}\mathscr D+O(BT).
\]
Here \(q/s=b(1-b/s)\), likewise prime, and \(bb'-qq'/(ss')\asymp B^3/C_0>0\). Consequently \(\mathscr C\) has the sign of \(\mathscr D\), \(|\mathscr C|\asymp B^2|\mathscr D|\), and
\[
 F=\mathscr C-bb'\mathscr D
  =-(bb'-qq'/(ss'))\mathscr D+O(BT),
 \qquad |F|\asymp (B^3/C_0)|\mathscr D|,
\]
with sign opposite to \(\mathscr D\). All inequalities are uniform even at the smallest integer \(|\mathscr D|=1\) because \(C_0 T/B^2=o(1)\) (one Z power at cap). In particular no assumption of large cross coefficients is used.

For fixed \((b,b',t,t',\mathscr C,\mathscr D)\) the physical equation expands as the binary quadratic
\[
 A x^2+F xy+G y^2+J x+K y+U=0,\qquad x=c,\ y=c',
\]
where
\[
 A=-bt,\ G=b't',\quad
 J=\mathscr C b'-b^2t,\quad K=\mathscr C b+b'^2t',\quad
 U=\mathscr C bb'.
\]
Its homogeneous doubled matrix
\[
 Q_3=\begin{pmatrix}2A&F&J\\ F&2G&K\\ J&K&2U\end{pmatrix}
\]
has determinant, by exact expansion,
\[
 -2bb'(-\mathscr C\mathscr D+tt')
          (bb'F+b^3t-b'^3t').
\]
The first bracket is nonzero since \(\mathscr C\mathscr D\gg B^2|\mathscr D|^2\gg T^2\); the second is nonzero since \(|bb'F|\gg B^5/C_0\gg B^3T\). The binary discriminant
\(\Delta=F^2-4AG=F^2+4bb'tt'\) is strictly positive, even for opposite signed harmonics, since \(F^2\gg B^6/C_0^2\gg B^2T^2\). These are all strict cap margins.

Complete squares over the integers, taking \(L_1=2FJ-4AK,\ L_0=J^2-4AU,\ X_0=2Ax+Fy+J,\ Y_0=2\Delta y+L_1\). The equation becomes \(X_0^2=\Delta y^2+L_1y+L_0\), hence
\[
 Y_0^2-4\Delta X_0^2=L_1^2-4\Delta L_0=-8A\det Q_3\ne0.
\]
The affine transformation to \(X_0,Y_0\) is injective because \(A\ne0,\Delta>0\). At polynomial heights this equation has \(O_\epsilon(X^\epsilon)\) integer solutions uniformly. For square \(\Delta\) factor a difference of squares and use the divisor count. Otherwise reduce \(\Delta\) to squarefree D, place \(Y_0+2fX_0\sqrt D\) (where \(\Delta=f^2 D\)) in the integers of the real quadratic field. Its principal ideal divides the fixed nonzero norm integer, with divisor-many ideals uniformly by prime decomposition. Generators in any one ideal differ by a unit; nontrivial real quadratic units have multiplicative absolute-value spacing at least the golden ratio by integral trace and norm, while polynomial bounds on both embeddings and a nonzero norm give polynomial lower bounds as well. Thus O(log X) generators per ideal.

Consequently each fixed huge tuple \((b,b',t,t',\mathscr C,\mathscr D)\) permits divisor-many physical \(c,c'\). This is a uniform rigidity in the residual nonzero second plane; it does not require prime physical factors, and both determinant factors are checked at the smallest nonzero content and either sign. There is no bound here on the number of occupied parameter tuples in the actual full covariance, so no new global/factorial exponent follows. Independent mathematical AI cross-check passed, including the determinant sign and the strict scales.

No external peer review is claimed.
