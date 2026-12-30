# C3-79 — Structured group-energy ratios: dual lattice deletion

**Scope (independently reconstructed and cross-audited by AI mathematical reviewers).** A rigorous exceptional-sector estimate for the genuine prime
third-digit grouped energy, not its generic cross-cell bound.
Let $p$ be an odd prime at the critical box. Write $x,y$ for canonical
inverse residues, $h_0=x+y\pmod p\ne0$. For two low cells with the
same $h_0$, assume all four inverse residues are nonzero and write
\[
y=\lambda x,~~x'=t x,~~y'=(1+\lambda-t)x\quad\pmod p.
\]
Thus the four ratio coordinates are $(1,\lambda,t,1+\lambda-t)$, with
$\lambda,t,1+\lambda-t$ nonzero. The denominator-residue lattice for
these four coordinates is
\[
\Lambda_{\lambda,t}=\{z\in\mathbf Z^4:
 z_2\equiv z_1/\lambda,~z_3\equiv z_1/t,~
 z_4\equiv z_1/(1+\lambda-t)\pmod p\},\quad \det\Lambda=p^3.
\]
Its dual has the exact description
\[
p\Lambda^*=\{w\in\mathbf Z^4:
 w_1+w_2/\lambda+w_3/t+w_4/(1+\lambda-t)=0\pmod p\}.
\]
Indeed $p\mathbf Z^4\subset\Lambda$, and the additional generator
modulo $p$ is exactly the ratio-coordinate column above.

Fix $0<\gamma<1/4$. Call the ratio pair bad if there is a nonzero
$w$ in this dual numerator lattice with $\|w\|_\infty\le p^\gamma$.
For each such $w$, at least one coefficient is nonzero modulo $p$;
the relation multiplied by $\lambda t(1+\lambda-t)$ is a nonzero
polynomial of total degree at most three. Nonvanishing follows by
specializing successively $\lambda=0$, $t=0$ and
$1+\lambda-t=0$ in the polynomial identity, forcing
$w_2=w_3=w_4=0$ and then $w_1=0$. This argument is over $\mathbf F_p$
and the three linear factors are distinct. A nonzero bivariate
polynomial of degree at most three has $O(p)$ zeros (slice by one
variable; at most three exceptional slices and at most three roots in
every other slice). There are $O(p^{4\gamma})$ coefficient vectors.
Thus
\[
\#\{\text{bad }(\lambda,t)\}\ll p^{1+4\gamma}.
\]
This union bound applies in the actual two-parameter family, unlike
a bound for all unrelated four-ratio triples.

On the complement the shortest dual vector is $\gg p^{\gamma-1}$.
By a direct transference argument, the largest successive minimum of
$\Lambda$ satisfies $\lambda_4\ll p^{1-\gamma}$.
Take independent vectors $v_1,v_2,v_3\in\Lambda$ with lengths
$O(\lambda_1),O(\lambda_2),O(\lambda_3)$; the linear functional
$u\mapsto\det(v_1,v_2,v_3,u)/\det\Lambda$ is a nonzero dual vector
(integer on $\Lambda$), of norm
$\ll\lambda_1\lambda_2\lambda_3/\det\Lambda\ll1/\lambda_4$
by Minkowski II. This proves the asserted upper bound on $\lambda_4$.
Consequently, for any integer $l\ll p^\gamma$, a shifted lattice
cube of side $p/l$ has $O(p/l^4)$ points: the side dominates the
successive minima up to constants, and lattice counting gives the
volume divided by determinant bound. In particular the AP carry-mask
intersection condition in the four-quotient cube/CRT estimate holds
on every good pair after choosing its fixed short multiplier length
$R=p^\eta$ with $R^m\ll p^\gamma$ for all finitely many cube orders $m$.

Let $n(x,y)$ be the number of genuine middle-compatible high triples in
the low cell. Use the previously proved cubic-tail bound
$\sum n^3\ll p^{2+\varepsilon}$ (equivalently the dyadic third-moment
tail), and discard cells with $n>p^\theta$ for fixed $\theta>0$.
Their actual mass is at most middle mass
$\ll p^{-2\theta}\sum n^3\ll p^{2-2\theta+\varepsilon}$.
Now the total contribution of bad ratios to the retained grouped
energy
\[
E=\sum_{h_0,D}w_{h_0}(D)^2
\]
is at most their low-cell pair count times the maximum number of
high-triple pairs. Each pair $(\lambda,t)$ gives at most $p$ choices
of $x$, hence
\[
E_{\mathrm{bad}}\ll p^{2+4\gamma+2\theta}.
\]
With $\gamma=\theta=1/100$, for example, this is $O(p^{2.06})$,
strictly below $p^{9/4}$. The diagonal and all previously pruned
sectors can be counted separately. The same dual-good proof works in
the related same-$\lambda$ multiplicative family $(1,\lambda,t,\lambda t)$
because the functions $1,1/\lambda,1/t,1/(\lambda t)$ are linearly
independent after multiplying by $\lambda t$.

**Remaining problem.** On the dual-good retained ratio pairs one may
use the uniform four-quotient hybrid pointwise estimates with
transported interval/AP masks. Those estimates are not yet enough
after summing all high triples and frequencies. What remains is the
generic grouped energy $E_{\mathrm{good}}\ll p^{9/4-\epsilon}$, or a
more targeted bound for actual short-$k$ energies. This note does not
claim that estimate.

