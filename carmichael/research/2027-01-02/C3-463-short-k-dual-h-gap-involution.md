# Symmetric short-k anchor n-completion is a true h-gap reparameterization

January 2, 2027. Selected two different prime labels R=a1,E=a2, L=RE, coprime-s branch gcd(s,L)=1, a1,a2,b,c individually positive, q=bc,s=b+c, gcd(q,Ls)=1. This is a structural diagnostic of the exact conic short-DeltaK anchor, not a new independent saving. In particular the short reciprocal dual digit is exactly an old physical label.

## 1. Exact modular numerator

Let u=E−R, v=E+R, t=(L(m2−m1)−u)/q, d=(qt+u)/L. The necessary pair congruence qt≡−u mod L makes t a unit modulo L; actual |t|≪T=A²M/Q. The short-k anchor from the independently reviewed conic identity is
\[
\Phi/q\equiv -ts\bar q_L/L-\bar q_{R^2}/R^2+\bar q_{E^2}/E^2
-\bar q_{Rs}/(Rs)+\bar q_{Es}/(Es)+\mathcal R \pmod 1,
\]
where
\[
\mathcal R=(ts/L+1/R^2-1/E^2+1/(Rs)-1/(Es))/q.
\]
Set N=L²s and B_* = Ls²t+uvs+Lu. Because all the modular denominators divide N and q is a unit modulo N, the modular part combines into one exact numerator:
\[
\Phi/q\equiv H/N+\mathcal R,\qquad
H\equiv-B_*\bar q_N\pmod N,\qquad N\mathcal R=B_*/q.
\]
Indeed R²−E²=−uv and R²E−RE²=−Lu. This exact formula keeps the shared s phase, including its nonunit numerator.

Reduce modulo L. Since B_*≡uvs and q t≡−u with u a unit modulo L, H≡s v t mod L. Therefore write
\[
H=s v t+L j\pmod N,\qquad
 q j\equiv-(s²t+s v d+u)\pmod{Ls}.
\]
In particular modulo s this is j b²≡u mod s, because q≡−b² mod s. It is not a second independent condition; it is a consequence of the same exact reciprocal numerator.

## 2. Genuine n-completion with unit-n projection

The short-k window is (K/q) Σ_n \hat w(nK/q) e(n Φ/q), K=M/A. On selected prime labels the high universal raw gcd clipping requires n unit modulo L; the additional low clipped unit modes have an already proved admissible absolute cost, so they could be restored if one chooses to estimate the full unit-n projection. This is permitted only as a bounded additive error, not as a new arbitrary mask.

Fix all physical labels b,c,R,E,t. The modular n character is e_N(nH). The normalized Fourier transform of 1_(n,L)=1 e_N(nH) at a frequency h mod N equals
\[
C(h)=N^{-1}\sum_{n\bmod N,(n,L)=1} e_N(n(H-h)).
\]
It is zero unless h≡H mod s and h≡H mod both R and E. At R², it has factor 1−1/R if h≡H mod R², −1/R if h≡H mod R but not R², and zero otherwise. At E² it has the same three cases with E. These values follow from complete geometric sums and subtracting the multiples of each prime. Thus the main full-residue component is exact; there are also genuine off-high-digit Ramanujan correction classes of smaller magnitude, which may not be discarded without estimating their contribution. This distinction matters in any attempted signed transfer.

Expanding this finite Fourier transform, and summing the smooth n weight on Z exactly by Poisson, the h component becomes C(h) times Σ_ell w((q/K)(h/N+mathcal R−ell)). Choose the representative of h shifted by ell N; it then satisfies |h+N mathcal R|≪N K/q. Since |mathcal R|q/K≪1 on the normalized dyads, |h|≪N K/q≈A T s.

Every surviving h obeys h≡H≡s v t mod L. Hence write h=s v t+L j exactly, with integer j (up to an irrelevant modulo Ls representative if not fixed by the archimedean window). Its size is
\[
 |j|\ll T s/A\asymp AM/B.
\]
The same partial mod-s condition is exact for all correction classes: qj≡−u mod s. Only the main h≡H mod N class gives the full qj congruence modulo Ls.

Finally the real correction becomes
\[
h+N\mathcal R=L\left(j+\frac{s²t+s v d+u}{q}\right)
\]
using qt+u=Ld. On the main full-residue class this is an integral short-k lattice condition:
\[
\ell_k:=\frac{qj+s²t+s v d+u}{Ls}\in\mathbb Z,
\qquad (q/K)(h/N+\mathcal R)=\ell_k/K.
\]
The small modulation and the short digit scale therefore come from genuine Poisson; no arbitrary frequency reduction is made.

## 3. Identification on actual full pairs, and the structural limitation

For an actual full pair, the conic congruence is necessary and the reconstructed k gap obeys
\[
 u m_1=s t+R d-L\Delta K .
\]
If the main component's \ell_k equals its actual \Delta K (which is the unique possible small representative in the original short interval for q≫K), then
\[
qj=L s\Delta K-s²t-sv d-u
   =-s(u m_1+E d)-u
   =-s(n_2-n_1)-u.
\]
Subtract the two exact full rows a_i=q h_i-s n_i:
\[
q(h_2-h_1)=u+s(n_2-n_1).
\]
Hence **j=h_1-h_2 exactly**. Conversely this physical h gap from an actual pair determines the main dual representative and short k gap, by the same identities. The modular conic anchor remains only a necessary enlargement on relaxed labels; no claim that its arbitrary solutions provide integral m_i,k_i beyond the previously proved extra congruences. Off-high-digit Ramanujan correction classes need not reconstruct actual h values.

There is an optional explicit factor-variable representation: from j b²≡u (mod s), let \lambda=(j b²−u)/s. Then qj=s(jb−\lambda)−u and the full main congruence reduces to L|jb−\lambda+s t+v d. This is the same main conic condition, not another independent test.

This identifies the apparent shorter n-dual coordinate as a label already present in the exact pair equations. Absolute completion or support size reduction cannot be credited as independent cancellation of the old h-gap. A genuine averaged signed estimate (or a new joint arithmetic occupancy bound retaining the exact masks) is still needed.

## 4. Complementary pure-local symmetric n,t Fourier completion

If the shared s factor is instead kept outside the transform, for the two local prime-square factors in the short-k anchor the local lifts have A_R=−n q0bar² and A_E=+n q0bar². Their exact normalized 2D b,c support after CRT is
\[
kl\equiv (R-E)n²t³\pmod L,\qquad (kl(k+l),L)=1.
\]
The function is periodic in n modulo L² and t modulo L. At R an n-lift n→n+R N_1 multiplies the local b,c Fourier coefficient by e_R(N_1 t Ebar); at E n→n+E N_2 gives e_E(N_2 t Rbar), while t lifts do not appear. Therefore after completing n modulo L² (with dual h) the two local lift sums require h≡(R+E)t mod L. Since R+E is unit at both primes, t is unique modulo L at fixed h. At each prime the remaining base n equation has at most two roots; completing t modulo L adds only the explicit additive modulation on that single t. The normalized 4-coordinate transform is O(4/L⁴) on this support, exact sum of at most four unit packets of magnitude L^-4. This is an isolated modular statement, not a substitute for the shared-s transform in §§1–3.

Independent review requested.

Independent Inspirer FULL PASS §§1–4 (2027-01-02 08:35 UTC). Clarify the convention in §4: A_R and A_E denote the coefficients in the lift character e_p(−A_p δq/p), so for leading −n/q at R, A_R=−n q0bar² (the positive coefficient of δq/p in the additive exponent itself is −A_R). The analogous sign is reversed at E. The squared support is unaffected. No independent cancellation or endpoint is asserted.

Internal independent mathematical cross-audit FULL PASS within the stated scope; no generic endpoint proof or external human review.
