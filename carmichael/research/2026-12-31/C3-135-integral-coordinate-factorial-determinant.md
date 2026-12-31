# C3-135: Integral-coordinate factorial determinant for the recentered graph

**New independently AI-cross-audited determinant estimate, 31 December 2026.** This replaces the ordinary global small-prime and local Taylor estimates in C3-121's graph determinant. It is unconditional and local to the graph reduction, not alone a global \(C_3(X)\) upper bound.

## 1. Integral chart

Fix the coprime integers \(a,b\), and write \(s=b+c=s_c+x\), \(Q=(a+b)s-b^2=A_0x+Q_c\), \(\alpha_N=a^2b^2,\ \beta_N=a^2+ab+b^2\), and \(y=k\). On actual tuples,
\[
 hQ=(1+a^2y)s+a,\qquad
 R=A_0h-a^2y-1=\frac{\alpha_N y+\beta_N}{Q}\in\mathbb Z .
\]
Thus \(QR=\alpha_N y+\beta_N\). In the positive box the scales are \(x\ll X^u,\ y\asymp X^K,\ Q\asymp X^{\beta+\gamma}\), so \(|R|\ll X^J,\ J=2\alpha+\beta-\gamma+K\). The \(R\)-coordinates determine \(y\) rationally and uniquely given \(x\); actual tuples then fix \(h\).

For integral \(d=\lfloor\theta D\rfloor,\ D\ge1\), take the independent rational graph functions \(x^iR^m,\ 0\le m\le D,\ 0\le i\le d+m\). There are \(n=(D+1)(d+1)+D(D+1)/2\). They are linearly independent as rational functions: \(x,R\) are birational coordinates on the rational graph because \(y=(QR-\beta_N)/\alpha_N\). A linear relation among these functions is not identically zero as a polynomial in \(x,y\) after clearing \(Q^D\).

Let \(\Delta\) be the determinant of evaluations of these monomials at any \(n\) actual graph points. If \(\Delta\ne0\), we next give a larger universal divisor of it.

## 2. A new factorial divisor in integer coordinates

For each fixed \(m\) replace the consecutive powers \(x^i\) by falling factorials \((x)_i=x(x-1)\cdots(x-i+1)\). This is an integral unit-triangular column operation. For each fixed \(i\), the allowed \(m\)-range is contiguous, from \(m_0=\max(0,i-d)\) to \(D\). Replace \(R^m\) by \(R^{m_0}(R)_{m-m_0}\); also integral unit-triangular. Consequently **every** evaluation matrix entry in that column is divisible by \(i!(m-m_0)!\), for all integer \(x,R\), including nonunits, zero, and negative integers. Therefore
\[
 F_D=\prod_{m=0}^D\prod_{i=0}^{d+m}i!\,(m-\max(0,i-d))!
 \quad\mid\quad\Delta.
\]
The exponent sums are
\[
 B_x=\sum_m\binom{d+m+1}{2},\qquad
 B_R=\sum_i\binom{D-\max(0,i-d)+1}{2}.
\]
Stirling's formula (with bounded error for small indices) gives
\[
 \log F_D=(B_x+B_R)\log D+O_\theta(D^3),\qquad
 B_x+B_R=c_fD^3+O_\theta(D^2),
 \quad c_f=\theta^2/2+\theta+1/3.
\]
In contrast, the ordinary graph Taylor coefficient was \((2\sqrt2/3)(\theta+1/2)^{3/2}\). At \(\theta=4/5\), the new coefficient is \(109/75=1.45333\ldots\), a strict improvement in this determinant budget.

The same divisibility works **simultaneously** with residue-class constraints. If all rows lie in \(x\equiv x_0\bmod M_x,\ R\equiv R_0\bmod M_R\), then use the monic products \(\prod_{k<i}(x-x_0-kM_x)\), and \(R^{m_0}\prod_{k<m-m_0}(R-R_0-kM_R)\), instead of ordinary falling factorials. Each corresponding evaluation is divisible by \(M_x^ii!M_R^{m-m_0}(m-m_0)!\). Hence
\[
 F_D M_x^{B_x}M_R^{B_R}\mid\Delta.
\]
This does not double-count the factorial valuation at the refinement primes.

## 3. Large arithmetic divisor

For each prime \(p\mid\alpha_N\), the coprimalities imply \(Q,A_0\in\mathbb Z_p^\times\) on all actual points, so row multiplication by \(Q^D\) and the affine substitution \(x=(Q-Q_c)/A_0\) are p-adic unit operations. The columns become
\[
 Q^{D-m+i}(\beta_N+\alpha_N y)^m.
\]
Group by \(\ell=D-m+i\); the \(m\)'s in a group are consecutive. If they start at \(m_0'\), replacing these powers by \((\beta_N+\alpha_N y)^{m_0'}(\alpha_N y)^{m-m_0'}\) uses integral unit-triangular operations. Thus
\[
 \alpha_N^{B_A}\mid\Delta,\qquad
 B_A=\sum_\ell\binom{\#\{(i,m):D-m+i=\ell\}}{2}
 =dD(D+1)/2+D(D+1)(D+2)/6 .
\]
This proof needs no smoothness, no Hodge-lattice argument, and no assumptions about \(R\bmod p\). The determinant identity from the normal graph monomials is also exact: setting \(w=h-\ell_0y,\ L=a^2s-\ell_0Q\), translate \(y,w\) by the rational opposite basepoint. The homogeneous degree-\(m\) block uses \(x^iQ^m\) and \(L^jQ^{m-j}\); its determinant is \(A_0^{md}\alpha_N^{m(m+1)/2}\) up to sign by the symmetric power of the two linear forms. The resulting normal-basis determinant equals \(A_0^{dD(D+1)/2}\alpha_N^{-B_A}\Delta\). In the primitive relation-minor representation the factor \(A_0^{dD(D+1)/2}\) cancels.

Combine the arithmetic and factorial divisibilities by removing from \(F_D\) only primes dividing \(\alpha_N\), and choose residue moduli coprime to \(\alpha_N\). The omitted logarithm is at most
\[
 (B_x+B_R)\sum_{p\mid\alpha_N}\frac{\log p}{p-1}
 =O(D^3\log\log X),
\]
since \(\alpha_N\) has polynomial height (split at \((\log X)^2\)). This is lower order than \(D^3\log X\). No assumptions about density of primes or Carmichael numbers occur beyond the actual graph congruences.

## 4. Archimedean budget and refinement

Hadamard with scaled columns gives
\[
 \log|\Delta/\alpha_N^{B_A}|
 \le E_{\rm int}D^3\log X+O_\theta(D^2\log X+n\log n),
\]
where
\[
 E_{\rm int}=\frac{\theta^2+\theta+1/3}{2}u+
 (\theta/2+1/3)J-(\theta/2+1/6)(2\alpha+2\beta).
\]
This is also the previous graph-prism arch expression with its shear exponent replaced by the unclamped \(K+u+2\alpha-2\gamma\) **in the surface arch estimate only**. Persistent plane curves still must use their actual \(W=K+\max(0,u+2\alpha-2\gamma)\).

With common full residue modulus \(M_x=M_R=M\) coprime to \(\alpha_N\), section 2 gives
\[
 \log|\Delta/\alpha_N^{B_A}|
 \ge c_fD^3(\log D+\log M)
 -O_\theta(D^3\log\log X+D^2\log M+D^3).
\]
Thus for fixed small strict slack \(\xi>0\), sufficiently large fixed \(D_0\), and \(D\ge D_0\), full rank is impossible once
\[
 \log D+\log M \ge (r+\xi)\log X,\qquad
 r=\max(0,E_{\rm int})/c_f .
\]
Here the modulus choices can be made directly in the **integral** chart \((x,R)\), avoiding only the fixed primes dividing \(\alpha_N\). Rank deficiency yields a nonzero polynomial in \(x,R\) with degree \(O_\theta(D)\); substitute \(R=(\alpha_N y+\beta_N)/Q\) and clear \(Q^D\). The resulting polynomial in \(x,y\) is not identically zero and has degree \(O_\theta(D)\). Therefore C3-121's parent-child factor tracing and Bezout counts apply in the same way, with the lowered degree threshold and fixed small slacks. In particular the prior box exponent
\[
 \alpha+\beta+\gamma-u+r+\max(r,P)
\]
still applies for any independently proved uniform persistent-curve exponent \(P\). This is a convex rational budget, allowing exact vertex checks; it is not an assumed recurrence in the global exponent.

The [finite integer verification](C3IntegralGraphFinite.py) checks the determinant identity, the arithmetic prime divisor, and both global factorial and common-class step-factorial divisibility on explicit integer graph tuples. These are finite algebraic checks, not formalization of the asymptotic determinant argument.

## 5. General trapezoid family

The proof works without the original graph prism. For fixed rational \(q\ge0,\theta>0\), use columns
\[
 0\le m\le D,\qquad 0\le i\le \lfloor\theta D\rfloor+\lfloor qm\rfloor .
\]
At fixed \(i\) the admissible \(m\)-range is still contiguous. The same falling factorial argument gives exponent sums with leading coefficients
\[
 c_x=(\theta^2+\theta q+q^2/3)/2,\quad
 c_R=\theta/2+q/6,\quad
 c_f=c_x+c_R.
\]
For the arithmetic primes, set \(\ell=D-m+i\). The admissible \(m\)-range for each \(\ell\) is contiguous, so the divisor exponent \(B_A=\sum_\ell\binom{\#m(\ell)}2\) is exact. Writing \(t=m/D\) and \(z=\ell/D\), the range is \(1-t\le z\le1+\theta+(q-1)t,\ 0\le t\le1\). Integration of the squared vertical slice lengths gives \(B_A=c_AD^3+O(D^2)\), where
\[
 c_A=
 \begin{cases}
 \theta/2+q/6,&q\ge1,\\
 \theta/2+q/3-1/6,&0\le q<1,\ \theta+q\ge1,\\
 [l_1^3+(1-l_1)(l_1^2+l_1l_2+l_2^2)+\theta l_2^2]/6,&0\le q<1,\ \theta+q<1,
 \end{cases}
\]
with \(l_1=\theta+q,l_2=\theta/(1-q)\) in the last case. Indeed in the first case slice lengths grow linearly from 0 to 1 on \([0,1]\), remain 1 for length \(\theta\), then descend to 0 for length \(q-1\); in the second case the plateau length is \(\theta+q-1\) and descent length \(1-q\). In the last case the lengths are linear across successive endpoints \(0,l_1,1,1+\theta\), with values \(0,l_1,l_2,0\). The floors introduce only \(O(D^2)\) in the binomial sum.

Now the arch budget is
\[
 E_{\theta,q}=c_xu+(\theta/2+q/3)J-c_A(2\alpha+2\beta),\quad
 r_{\theta,q}=\max(0,E_{\theta,q})/c_f.
\]
The argument of sections 2–4 still applies, with total degree \(O_{\theta,q}(D)\), and q=1 recovers the earlier formula. This gives a family of valid graph determinants, *not* a claim that any choice of \(q\) improves the global exponent. Any claimed improvement must be accompanied by a finite exact global transfer and independently checked persistent-curve bounds.
