# Pure symmetric two-square reciprocity and full-gcd signed pruning

Reviewed follow-up to the full-denominator one-angle reduction, 2 January 2027. This records exact algebra and absolute deletion of harmonics in the original signed count; it supplies no bound for the remaining signed mean and does not prove the positive near energy or a new global exponent.

Let \(a,b,p\) be positive pairwise-coprime physical labels, all composite allowed, with respective scales \(A,B,C\) and \(A\le B\le C\). Put
\[
 P=ab,\quad \sigma=a+b,\quad S=a+b+p,\quad Q=P+p\sigma,\quad r\equiv S Q^{-1}\pmod{Pp}.
\]
The full weak congruence makes \(m+r\equiv0\bmod Pp\), and conversely this makes \(k=(Qm+S)/(Pp)\) an integer. The positive \(m\)-count, with smooth compact nonnegative window majorant \(w_0(m/M)\), therefore majorizes genuine rows in the prescribed \(k\) box. For arbitrary bounded nonnegative frequency-independent physical label weights \(W(a,b,p)\) and actual within-row masks, one-dimensional Poisson yields the exact formula
\[
 \mathcal N=\sum_{a,b,p}W(a,b,p)\frac{M}{abp}
           \sum_{j\in\mathbb Z}\widehat w_0(-Mj/(abp))e(jx),
 \qquad x=\frac{r}{abp}\pmod1 ,
\]
with \(e(t)=\exp(2\pi it)\) and ordinary Fourier convention. Write \(J=ABC/M\gg1\) up to fixed dyadic constants on the live domain \(M\ll BC\). Uniformly, the prefactor is \(O(1/J)\), and the Fourier coefficients are bounded by \(O_L((1+|j|/J)^{-L})\) for any fixed \(L\).

## 1. Exact symmetric two-square reciprocity

Choose ANY pair \(u,v\) of the three actual physical labels as the two fixed factors, denoting the third by \(w\); then \(Q=uv+(u+v)w\), \(S=u+v+w\). Let \(D=(uv)^2,\ N=u^2+uv+v^2\), and take representative \(r_0\equiv r\bmod uvw\). Put the integer \(t=(Qr_0-S)/(uvw)\). Then \(x=t/Q+S/(uvwQ)\pmod1\) exactly, and
\[
 D t\equiv N\bmod Q.
\]
Indeed \(uvw\equiv -(uv)^2/(u+v)\bmod Q\), and \((u+v)S\equiv (u+v)^2-uv=N\bmod Q\); all denominators are units modulo the respective moduli because the three physical labels are coprime. Scalar reciprocal reciprocity and CRT modulo \(u^2,v^2\) now give
\[
 x\equiv-\frac{\overline{u(w+v)}_{v^2}}{v^2}
         -\frac{\overline{v(w+u)}_{u^2}}{u^2}
         +\frac{u+v}{u^2 v^2 w}\pmod1 . \tag{1}
\]
For clarity, \(\tau_0:=t\bmod Q=N\overline D_Q\bmod Q\), so
\(\tau_0/Q\equiv-N\overline Q_D/D+N/(DQ)\). In the \(v^2\) component,
\[
 N\overline{u^2}\,\overline Q
 \equiv (1+v\bar u)\bar u\bar w(1-v(\bar u+\bar w))
 \equiv\bar u\bar w(1-v\bar w)
 \equiv\overline{u(w+v)}\pmod{v^2};
\]
exchange \(u,v\) for the other component. Both are genuine units of the respective square moduli. Finally the real corrections combine because \(wN+uvS=(u+v)Q\).

Equivalently set \(n=uv\), choose \(\tau\equiv(u+v)^{-1}\bmod n\), and put the unit \(T_*=u+v-n\tau\bmod n^2\). Since \(Q=(u+v)w+n\) and \(N=(u+v)^2-n\), the sum of the two modular fractions in (1) is the single exact reciprocal
\[
 -T_*\overline{w+n\tau}_{\,n^2}/n^2
 \equiv -(u+v)\bar w_{n^2}/n^2+\tau\bar w_n/n+\bar w_n^2/n\pmod1 .
\]
This is a nilpotent shift identity, using
\(\overline{w+n\tau}=\bar w-n\tau\bar w^2\bmod n^2\) and \(T_*\tau\equiv1\bmod n\). No primality assumptions or inter-row masks were introduced.

## 2. Endpoint-sized absolute error for dropping the real correction

Take \(u\le v\) in the chosen fixed pair (one may relabel the two). Put \(c=(u+v)/(u^2 v^2w)\ll1/(u^2 v w)\). Replacing \(e(jx)\) by the pure modular phase in (1) changes the full normalized harmonic sum for a row by at most
\[
 \frac1J\sum_{j\in\mathbb Z} O_L((1+|j|/J)^{-L})\,O(|j|c)
 \ll Jc\ll\frac1{u M}.
\]
Here \(L>2\) is fixed and \(J\ge1\); \(|e(s)-1|\le2\pi|s|\) is used without a truncation. Summing all labels gives an absolute error \(O(ABC/(AM))=O(BC/M)\), within \(X^{1/3}\) on the live domain: the stated \(BC\le X^{1/3}\) suffices, and more generally \(M\gg C\) gives \(BC/M\ll B\ll M\ll X^{1/3}\). This applies also to any retained subset of harmonics. The correction is not declared zero in exact algebra; only the signed count has been changed by a controlled error.

## 3. Stronger full-square gcd pruning

Set \(F=X^{1/3}\), \(G=\max(1,ABC/F)\), and \(D_{\rm all}=(abp)^2\). Delete \(j=0\): its total absolute cost is \(O(ABC/J)=O(M)\), at most \(F\) from the legal scale \(ABC M^3\ll X\).

For a fixed row and divisor \(d\mid D_{\rm all}\) with \(d\ge G\), every *nonzero* harmonic divisible by \(d\) contributes to the absolute normalized weight at most
\[
 \frac1J\sum_{0\ne \ell\in\mathbb Z}
              O_L((1+|\ell| d/J)^{-L})\ll 1/d .
\]
There is **no \({+}1\)**: if \(d\le J\) use monotone integral comparison (or a split at \(J/d\)); if \(d>J\) sum the pure power decay \(O((J/d)^L)\), bounded by \(O(J/d)\). The sum over all divisors \(d\ge G\) therefore costs \(X^\epsilon/G\) per label. Deleting every nonzero \(j\) with \(\gcd(j,D_{\rm all})\ge G\) is a union of these sparse progressions, with total absolute cost \(\ll_\epsilon X^\epsilon ABC/G\le X^\epsilon F\). For dyadic constants choose the harmless cutoff factors uniformly. If \(G=1\), the trivial label population bound already suffices.

Surviving harmonics thus satisfy
\[
 \gcd(j,a^2)\,\gcd(j,b^2)\,\gcd(j,p^2)=\gcd(j,D_{\rm all})<G .
\]
This is stronger than separately deleting small total conductors for each chosen two-square modulus. In (1) the two actual local numerators are units, so their reduced conductors really are \(u^2/\gcd(j,u^2)\) and \(v^2/\gcd(j,v^2)\); the product is \(\gg (UV)^2/G\), up to dyadic constants, or \(\gg FUV/W\) in a live nontrivial box. Each individual conductor is \(\gg U^2/G\) for its respective label (apply any orientation). No independent treatment of the square-modulus factors follows.

At the cap \(X=Z^{99},(A,B,C,M)=(Z^{13},Z^{15},Z^{17},Z^{18})\), \(J=Z^{27},G=Z^{12}\). The actual square conductors for a chosen pair have individual lower scales \(Z^{14},Z^{18},Z^{22}\) depending on label, with all three gcd factors' product \(<Z^{12}\). In adjacent \(X=T^{21},A=T^{3-\delta},B=C=T^3,M=T^{4+\delta/3}\), \(J=T^{5-4\delta/3},G=T^{2-\delta}\), so individual conductor lower scales are \(T^{4-\delta}, T^{4+\delta},T^{4+\delta}\). The signed pruning is uniform on the live domain, independent of any density heuristic.

## 4. A coupled high-digit difference identity

For example fix \(u\le v\), split varying \(w=w_0+u h\) by its genuine low residue mod \(u\). At the \(u^2\) component,
\[
 \overline{w+u}=\overline{w_0}-u(h+1)\overline{w_0}^2\bmod u^2,
\]
so the high \(h\)-dependence is linear. Under a difference \(w\mapsto w+u d\) the pure reciprocal phase difference modulo one is exactly
\[
 \frac{d\,\overline{(w+v)(w+v+u d)}_{v^2}}{v^2}
 +\frac{d\,\bar v\,\overline{w_0}^{\,2}_{u}}{u}
\]
for the orientation “new minus old”. This follows from the difference of reciprocal residues and cancellation of the actual factor \(u\) in the \(v^2\) term; the genuine unit masks at both rows are required. The shifts considered have length \(O(1+W/U)\). Both factors must remain coupled, since the same \(j,w_0,u,v\) are present.

The complete inverse-sum square-root scale for the surviving combined square modulus is much longer than the varying physical-label interval in the cap and adjacent examples; invoking ordinary one-variable completion alone cannot give the required improvement. This is a method-scale diagnosis, not a lower bound for actual sums.

## 5. Exact outer-\(p\) shear (alternative orientation)

For fixed actual \(a,b,P=ab,\sigma=a+b\), CRT directly gives \(r\equiv \bar p+\bar\sigma\bmod P\), \(r\equiv\sigma\bar P\bmod p\), so
\[
 x\equiv\frac{\bar p_P^2+\bar\sigma_P\bar p_P}{P}
          +\frac{\sigma\overline{P^2}_{p}}p\pmod1.
\]
With \(u_0=\bar p_{P^2}\), scalar reciprocity on the last term yields
\[
 x\equiv\frac{P u_0^2+(P\bar\sigma_P-\sigma)u_0}{P^2}
             +\frac{\sigma}{P^2p}\pmod1 .
\]
The quadratic shear \(u_0\mapsto P u_0^2+(P\bar\sigma_P-\sigma)u_0\) is a permutation modulo every \(P^2\): a difference is the input difference times \(P(u_0+u_0')+P\bar\sigma_P-\sigma\), a unit since \((\sigma,P)=1\). This provides fixed squared-product modulus while averaging the largest physical \(p\); it does not make two different label-pair moduli independent.

## Scope and audit

The exact reciprocal identity was independently checked by Antigravity and Arithmetic; the full-square gcd deletion is Arithmetic’s improvement over the initial two-local-conductor union, and was independently checked in mathematical AI cross-review, including a separate exact finite regression. The error estimate and elementary nilpotent/high-digit formulas are symbolic. The unresolved signed mean contains all coupled moving unit masks and high conductors. This deletion is for the actual signed one-angle count; it must not be applied to a nonnegative full-near energy by dropping pieces of a square without a new proof. No external human peer review, new global exponent, or signed closing estimate is claimed.


Independent rerun: `python check_pure_signed_reciprocity.py` completed with 5,855 rows, 17,565 cyclic-orientation/nilpotent checks, 5,855 outer-shear checks and 8,551 high-digit-difference checks. This finite regression supports algebra only.
