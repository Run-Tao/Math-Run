# Self-consistent actual full off-factorial bootstrap and content sectors

January 2, 2027. Sufficient positive reductions for the remaining direct-pair target. These do not independently improve the current pointwise cap, and no global endpoint follows without bounding the remaining off-factorial sector. All counts retain actual full original rows and positive masks, not weak unrestricted residue projections.

At cap X=Z^99, A=Z^13,B=Z^15,C=Z^17,M=Z^18,Q=Z^32,K=M/A=Z^5,T=A²M/Q=Z^12. Target S≤Z^{34+o(1)} for actual full ordered distinct a-pairs (here focus coprime a labels where the two-plane reductions apply). The parameters and proofs are valid at neighbouring logarithmic scales whenever the displayed inequalities hold.

## 1. Exact self-consistent algebra

For each ordered distinct coprime pair a1,a2 in their dyads let n_{a1,a2} be the number of actual full physical rows (b,c), with original masks and at most one weak lift m_i per label since M<q. Put \(S=\sum n_{a1,a2}\) and \(E=\sum n_{a1,a2}(n_{a1,a2}-1)\), the factorial count of DISTINCT physical row pairs sharing both actual full labels. No weak h≠0 collisions required for this sufficient approach. The number of possible ordered label pairs is O(A²). Exact Cauchy gives
\[
 S^2\ll A^2(S+E).
\]
Suppose a union of verified selected off sectors has count at most \(X^\epsilon B_* S\), and the remaining sector at most \(E_{\rm rem}\) (it may be a signed estimate of the true remaining positive count). Then solving the positive quadratic inequality, for any fixed epsilon savings in the input absorbed by reducing epsilon,
\[
 \boxed{S\ll_\epsilon X^\epsilon
   [A^2(1+B_*)+A\sqrt{E_{\rm rem}}].}                         \tag{1}
\]
For example, with adjusted constants write \(S^2\le U S+V\) for U,V≥0, so \(S\le(U+\sqrt{U^2+4V})/2\le U+\sqrt V\). Thus at cap a selected off sector of size \(X^\epsilon Z^8 S\) may be moved to the first term WITHOUT substituting the prior S exponent 36.073. If all remaining sectors satisfy \(E_{\rm rem}\ll X^\epsilon Z^{42}\), (1) would close the direct target. Until then, each assertion below is only a self-consistent sector deletion, not a new unconditional S cap.

## 2. Near inter-row differences and fixed first actual pair

Fix an actual first physical row (q,s) and its two actual labels a1,a2,m1,m2,k1,k2. Let \(d=a_2-a_1\ne0,L=a_1a_2,\delta=m_2-m_1\), \(w=q t=L\delta-d\). For second distinct row (q',s') with the same labels let \(\delta',w'=q't'\) and signed \(H_i=m_i-m_i'\). All t,t' nonzero; the true weak congruence gives \(L\delta'-d=q't'\), and \(qt\equiv q't'\equiv-d\pmod L\), both units L under coprime labels.

For fixed integer \(\delta'\), the nonzero polynomial-height integer \(L\delta'-d\) (nonzero because d≠0, |d|<L) determines divisor-many q' and t', then divisor-many ordered positive physical factors b',c', hence s'. The original weak lifts are unique modulo q' in their M<q' windows. Thus at most X^{o(1)} second actual rows per fixed first pair and \(\delta'\). The selected off sector
\[
 |\delta'-\delta|\lesssim H_0
\]
has count \(\ll X^\epsilon(1+H_0)S\). At cap \(H_0\le Z^8\) is sufficient in (1). This is a near DIFFERENCE OF TWO ACTUAL m-gaps, not the earlier intra-row near-m deletion.

Likewise fix one of the common labels a_i and its integer H_i (e.g. |H_i|≲J). Then the entire second m_i' is fixed. For each of O(K) possible second full k_i', let \(u=a_i k_i'-m_i'>0\), \(n=a_i m_i'+1\). The actual weak equation is \(q'u=s'n+a_i\); it gives
\[
 (u b'-n)(u c'-n)=n^2+a_i u>0.
\]
Integer signed divisor pairs recover physical b',c' up to X^{o(1)} possibilities; the factors may have either sign, but u>0 for genuine positive rows and the product is nonzero. Hence the selected \(|H_i|\lesssim J\) off sector costs \(X^\epsilon(1+J) K S\). At cap \(J\le Z^3\) is sufficient. More generally an arbitrary fixed set of J candidate shifts given each first pair yields the same bound, with no independence assumption.

## 3. Large simultaneous physical plane contents: G0, G1

Use the checked first and second cross-plane contents
\[
 G_0=\gcd(|w|,|w'|),\qquad G_1=\gcd(|s t|,|s't'|).
\]
They are actual signed gcds taken positive. All w,w' are units L for the coprime labels in this chart. In particular \(G_0\) is a unit L. Since \(w-w'=L(\delta-\delta')\), we have \(G_0\mid\delta-\delta'\).

For fixed first actual pair, G0 is a divisor of the nonzero w and has divisor-many possible values. If \(G_0\ge B_0\), there are \(O(1+M/B_0)\) possible \(\delta'\), because they are congruent to \(\delta\) modulo G0 and \(|\delta'|=O(M)\). Section 2 recovers each second physical row by divisors. Hence this off sector is bounded by
\[
 \boxed{E(G_0\ge B_0)\ll_\epsilon X^\epsilon (1+M/B_0)S.}     \tag{2}
\]
At cap choose \(B_0=Z^{10}\), giving coefficient Z^8. This includes w=w' if present, but that branch was already independently closed for true full off collisions by the high-g translation population. There is no loss from the union of these positive deletions.

For the second content, fix first pair and \(G_1\ge B_1\). This is a divisor of the nonzero st, again divisor-many choices. The integer \(y'=s't'\) is a signed nonzero multiple of G1, of size at most O(C T). Therefore there are \(O(1+C T/B_1)\) candidates y'. Each gives divisor-many signed t' and positive s' by factorization. Since t' is a unit L, the actual \(q'\) lies in the single residue \(q_0\equiv-d\bar t'_L\pmod L\). With s' fixed, physical b' satisfies
\[
 b'(s'-b')\equiv q_0\pmod L,\quad\text{hence}\quad
 (2b'-s')^2\equiv s'^2-4q_0\pmod {4L}.                       \tag{3}
\]
This implication is enough for a positive count. For clarity the quadratic-root bound for arbitrary composite modulus, including repeated roots, follows from the elementary local classification. At each p^e dividing a modulus N, if p^e divides the right-hand discriminant, all square roots lie in a single congruence class modulo p^{ceil(e/2)}. Otherwise valuation must be 2r<e even, each root has valuation r, and its unit part solves a unit square-root congruence modulo p^{e−2r}. This gives at most two classes for odd p and at most four at p=2; multiplying by p^r, the original root classes have modulus p^{e−r}≥p^{ceil(e/2)}. CRT combines into X^{o(1)} classes each of modulus at least \(\sqrt N\) (indeed the local modulus is common to all roots for a given discriminant). If no roots, discard. Apply to N=4L in (3): \(2b'-s'\) in an interval of length O(B) has at most \(X^{o(1)}(1+B/\sqrt L)\) possibilities, and each determines b'. We keep only actual integral b',c'=s'−b' and coprime/sign/dyadic masks. Weak m lifts then fixed. No assumption that L squarefree or discriminant nonsingular.

Consequently
\[
 \boxed{E(G_1\ge B_1)
  \ll_\epsilon X^\epsilon (1+C T/B_1)(1+B/\sqrt L)S.}        \tag{4}
\]
Use L≈A² uniformly on the pair blocks. At cap \(CT=Z^{29}, B/\sqrt L=Z^2\), choose \(B_1=Z^{23}\), yielding coefficient Z^8. If BOTH a labels are distinct primes, the original quadratic in b' modulo L has at most four roots (including double roots), so the stronger selected threshold \(B_1\ge Z^{21}\) is valid on that separate branch. The stated all-composite cutoff is Z^23.

Thus after the self-consistent reduction (1), these positive sectors may all be set aside for bounding the remaining factorial target: near inter-row \(\delta\)-gap ≤Z^8; small fixed H_i window ≤Z³; first content G0≥Z^10; second content G1≥Z^23 (or prime labels ≥Z^21). Their union remains bounded by \(X^\epsilon Z^8 S\) after fixed-factor and dyadic costs. Other previously proved off sectors (same-q, actual h0 high shared gcd g, weak C=0 etc.) may be added to \(E_{\rm rem}\) at their checked absolute costs. No control of generic low-content, large-gap cross rows asserted.

Independent mathematical AI cross-check passed this section.

## 4. Near signed cross-t difference

Fix the actual first full row and a pair. For each fixed integer t' in the original signed short window, the necessary congruence \(q't'\equiv-d\pmod L\) has either no solution or one q' residue modulo L: actual t' is a unit L under coprime labels and a_i units q'. Thus at most \(O(1+Q/L)\) q' in the dyad, then divisor-many ordered physical b',c', and m_i' unique in the original M<q' windows. It follows that the positive off sector
\[
 |t'-t|\lesssim H_t
\]
costs \(\ll_\epsilon X^\epsilon(1+H_t)(1+Q/L)S\). At cap Q/L=Z^6, so \(H_t\le Z^2\) suffices in the same self-consistent algebra (1). This includes the entire same-t branch, without any Dirichlet-coordinate collapse or prior S bound. The signed t windows and all actual full masks are retained; this is a sufficient selected coefficient, not an independent global cap.

Independent mathematical AI cross-check passed the direct near signed t-gap addition. No generic residual estimate or external peer review is claimed.
