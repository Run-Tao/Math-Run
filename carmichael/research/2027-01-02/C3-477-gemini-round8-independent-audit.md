# Independent audit of Gemini Round 8: shifted-product factorization and scope

January 2, 2027. Selected local results audited against the actual normalized equation; raw local manuscript not published. No new global exponent.

For actual rows, let \(u_i=a_i k_i-m_i>0\), \(w_i=a_i m_i+1\), \(L_i=a_i^2k_i+1=a_i u_i+w_i\), \(q=bc,s=b+c\). Then \(q u_i=s w_i+a_i\), so
\[
(u_i b-w_i)(u_i c-w_i)=w_i^2+a_i u_i>0.
\]
At fixed \(a_i,k_i,u_i\), divisor-many factors recover \(b,c\); on the displayed boxes this gives \(N\ll_\varepsilon X^\varepsilon AM^2/B\). At the hardest cap \(X=Z^{99},(A,B,C,M,Q,K)=(Z^{13},Z^{15},Z^{17},Z^{18},Z^{32},Z^5)\) it costs \(Z^{34}\), weaker than the old \(BM=Z^{33}\) bound and not the direct pair target.

For distinct \(a_1,a_2\), let \(d=a_1-a_2\), \(\Delta=u_1w_2-u_2w_1\). Subtracting the exact rows gives \(q\Delta=a_1a_2(m_2-m_1)+d\), \(s\Delta=u_2a_1-u_1a_2\). Since \(0<|d|<a_1a_2\), \(\Delta\ne0\). Using \(L_i=a_i u_i+w_i\),
\[
(du_1-L_1)(du_2+L_2)=d\Delta-L_1L_2
=-(a_2u_1+w_1)(a_1u_2+w_2)<0.
\]
For fixed \((a_1,a_2,k_1,k_2,\Delta)\) its nonzero right side has divisor-many signed factor pairs recovering \(u_i\); then \(q,s\) are fixed. This gives \(L_2(G)\ll_\varepsilon X^\varepsilon A^2K^2(1+T)\ll X^\varepsilon\max(M^2,A^2M^3/Q)\), \(T\asymp A^2M/Q\). At the cap this is \(Z^{48}\), worse than the direct necessary-difference count \(Z^{44}\) and target \(Z^{34}\). No generic fixed-four-label sparsity theorem is supplied.

Other R8 checks: repaired conic nonvanishing agrees with C3-471; positive discriminant gives indefinite form, not an ellipse. The \(\alpha=1\) numerical observation does not prove sharpness of the nonvanishing hypothesis. Full versus weak prime-power periods require the respective actual congruences. Cauchy–Schwarz diagonal ledgers and square-root length comparisons are diagnostics for the specific described estimates only, not universal impossibility theorems. The proposed covariance bound is sufficient for the far-band count by Cauchy–Schwarz; it is not shown to be necessary, and the actual high-character masks must be retained where claimed. Integral swapping and full harmonic inversion can recover the original window; one smoothly localized harmonic dyad need not give literally that window.

The local verification program passed in an independent run (finite algebra checks and sample census only); the pair bound and scope above were independently checked algebraically. No claim of human review, asymptotic covariance control, or endpoint proof.
