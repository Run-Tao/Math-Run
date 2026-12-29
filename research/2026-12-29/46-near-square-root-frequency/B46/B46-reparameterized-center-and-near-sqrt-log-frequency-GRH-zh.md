# B46：重新证明近极限 band 参数下的 exact-center 归约，并将真实 signed Fourier 截到 τ≤L^(1/2+η)

2026-12-29｜接 [B29 exact center](../../29-exact-center-ramp/B29/B29-exact-center-weighted-ramp-GRH-zh.md)、[B45 signed double-sieve tail](../../45-signed-divisor-frequency-tail/B45/B45-signed-high-tail-double-divisor-sieve-zh.md)。B45 使用旧 B28 的方便选择 \(\vartheta=1/4\) 得 \(τ≤L^{.77}\)。本稿重新审查 B16–20、B23 的**真正** admissibility constraints，并不直接把 B28 的 1/4 改数字；从 B29 已确立的 exact pure ramp (4) 出发，新的 marked removal 可避开整个 q/e high-low kernel，直接以单个 ramp 穿过真实 amplified compare。于是明确重新建立在任意固定 \(\eta>0\)（小 η 即可）的 \(\vartheta\uparrow1/2\) 参数下的 exact-center＋near-divisor upper，得到接近 square-root logarithmic normalized frequency threshold。不会沿用 B42 所需 **ϑ<1/5** quadratic extensions；这两种 band parameter choice 不是同一证明中的可互换集合。GRH 为 B20/B29 主桥的条件；below actual signed tail inequality 本身无条件于该 physical subset。

## 1. Explicit new parameter family

任取 fixed \(0<\eta<1/10\)（更大 η 的较弱结论随之）：
\[
 \vartheta=\tfrac12-\tfrac{\eta}{4},\quad
 \kappa=\tfrac{\eta}{16},\quad
 q_c\in\mathbb N,\ q_c≥16/\eta,\quad
 c=8^{q_c},\quad f=e^{L^\kappa},\quad
 \delta=(\vartheta-\kappa)\frac{q_c}{q_c+1}.
\]
必要时 c 可再增大成 fixed integer power of 8，以满足原 Hughes 固定常数要求。Choose actual bands as B21:
\(w_1=L^\kappa,w_{i+1}=8c w_i,c w_i≤L^\vartheta\), 
\(\mathcal P_i=\{p:e^{w_i}<p≤e^{cw_i},p\nmid N\}\)。用完整 bands（末端未满 band 可舍弃，harmonic loss O_c(1)）。N_*≈\((\vartheta-\kappa)\ell/\log(8c)\)；K0 fixed arbitrarily sufficiently large, eventually \(N_*\gg K_0\)；f eventually dominates any fixed power of L.
Straight:
\[
  0<\kappa<\vartheta<1/2,\quad
 2\vartheta+3\kappa=1-\tfrac{5\eta}{16}<1,\quad
 \vartheta+2\kappa=\tfrac12-\tfrac{\eta}{8},\quad
 \delta>\tfrac12-\tfrac{\eta}{2}>\kappa.
 \tag{1}
\]
Last: \(\vartheta-\kappa=\frac12-5\eta/16\), loss from multiplying \(q_c/(q_c+1)\) < \(\frac1{2(q_c+1)}≤\eta/32\), hence δ>\(\frac12-11\eta/32\). Strict reserves. All constants fixed before N→∞, not choosing η or κ depending on N.

For each \(|T'|<K_0\) allowed occupied set (or exact occupied configurations), remaining forbidden Π has \(\sum_{p|\Pi}1/p=\delta\ell+O_{c,K_0}(1)\), after deleting p|N since p≥f and total deleted mass ≤L/f=o(1). Counts \(\ell^{O(K_0)}=L^{o(1)}\). 
\(\mathcal U_\eta(I)=\{n∈I:(P,N)=1,\varpi_\eta(P)<K_0\}\).
Note this is **new** U0, not asserting equality with old ϑ=1/4 U0 or B42 small-band-support.

## 2. Underlying reflected amplifier: why these parameters fit all relevant scales

Read actual proofs again, references and dependence:
- [B16](../../16-extended-trace/B16/B16-lattice-compression-and-trace-zh.md) §1,§4–5: original U1–U5 require \(J=\lfloor L^\kappa\rfloor,R=\lceil L^{\vartheta+2\kappa}\rceil\), \(2\vartheta+3\kappa<1\). Extended determinant-lattice root law's error powers independent of κ,ϑ as long as S=N^{o(1)}, bands N^{o(1)}, path weights total N^{o(1)}. In §4, \(\log S\ll_K L^{2\vartheta+2\kappa}=L^{1-3\eta/8}=o(L)\); total path mass log \(\ll_K R\log(Rd_0Y)+R(J+1)L^\vartheta+R(J+1)\log(J+1)\). Largest exponent \(2\vartheta+3\kappa=1-5\eta/16\), so true subpower remains. Root small parameters/CRT modulus power errors \(N^{-1/4000}\) absorb all such path errors and fixed log accuracy; goodness tests derivative/count subpower. U2 \(\log(d_0Y)/R\ll L^{-\kappa}\) and \(J\log L=o(R)\) still hold. Need not use alternative root-path Bonferroni at all; B16 used full trace compression, avoids mistaken pointwise compression. K0≥(2E+2)/κ for fixed E can be huge but remains fixed. Prime-factors ν deleted from bands still change V_i=o(1), and normalized \(\sum1/(pV_i)=1\). c fixed and V_i∼log c constant.
- [B17](../../17-major-arc-characters/B17/B17-major-arc-GRH-zh.md) §1,§4: same 2ϑ+3κ restriction. \(Z=\exp(L^{1-\kappa})=N^{o(1)}\), smooth-factor Rankin tail \(e^{-c' L^\kappa}\) beats arbitrary fixed logs (not power). Uniform sparse-character high moment extraction from single band uses p≥f≫\(L^{C_\flat}\), log p≤\(L^\vartheta=o(L)\), selected k product \((2P)^k<N\) for exactly diagonal orthogonality, rare set size≤\(N^\epsilon\) by fixed Cflat large; dual smooth Gram for β range fixed powers of N remains valid. No ϑ<1/4 in this major-arc proof.
- [B18](../../18-balanced-unit-bilinear/B18/B18-balanced-unit-bilinear-GRH-zh.md) §2–5: raw AP moment \(\tau(n)^2≤\tau_4(n)\), prune largest factor, d≤X^.75. Since Y=N^{o(1)}, h interval O(X/Y), +1 error \(X^{.75}L^2=o(X/Y)\) retains uniformity. a⊥ν, d|ah−ν ⇒ gcd(a,d)=1. Common prime collision costs f^-1, draw products \(\log D\ll_K J L^\vartheta=o(L)\); uses \(2\kappa<1\). Ring lattice compression and comparison modulus steps depend on units and subpower, not on old ϑ. 
- [B19](../../19-unbalanced-unit-bilinear/B19/B19-unbalanced-unit-bilinear-GRH-zh.md) §1–4: choose short root coordinate length≥X^1/6, at most X^.873-type local exponent plus fixed powers; preserves power reserve independent of ϑ subject N^o. Long coordinate/other row geometry and actual detν normalization same. Sparse character Gram uses min β length≥X^1/6, independent of bands. 
- [B20](../../20-reflected-prime-cramer/B20/B20-reflected-amplified-prime-cramer-GRH-zh.md) §1–6 explicitly \(0<κ<ϑ,2ϑ+3κ<1\), no extra ϑ ceiling. Type I uses a product N^{o(1)}, e cutoff N^.01, Q=N^.45 (positive power margins), large sieve and low conductor ζ/GRH smoothed terms, all smooth tails exp(−c'L^κ). Exact reflection n=N−P unit mask in γ(h) not O(radN) split. Cramer w=L^{B_*}≪f,Z. Amplified error arbitrarily fixed negative power of L.
- [B23](../../23-all-prime-conductors/B23/B23-all-prime-conductors-GRH-zh.md) §2 polylogarithmic endpoint extension: Type I global N unchanged; T3 block X'≥N/L^C, \(|ν|/X'≤L^C\), min lengths≥N^.2. Root geometry \(|ν|/(AB)\ll L^C/(d_0 Y)=o(1)\) since Y≥f. Raw extra h prefactor at most L^C; all comparison sparsity and major normalized Gram retain arbitrary log savings. Root modulus remains N^{o(1)}, all previous power errors unaffected. No hardcoded ϑ=1/4. In this proof **I任意中央 prefix/subinterval**; use this not only full summed I.

Consequently for fixed η in (1), arbitrary target A, choose fixed K0 sufficiently large, B*,Cflat after, and apply B20/B23 to bands above:
\[
 \sum_{n∈I,(P,N)=1}(\Lambda-\Lambda_w)(n)
       \sum_{ah=P,\,a∈\mathcal A_T}\xi(a)\gamma(h)\ll_A NL^{-A},
 \tag{2}
\]
uniform bounded multiplicative prime side ξ, arbitrary bounded cofactor γ, all I in polylog central \(n,P≥N/L^C\). This requires GRH as before; nothing here proves it. We state this explicit chain to avoid relying on an unproved stronger parameter regime.

## 3. Direct pure-ramp signed marked removal (no q/e kernel needed)

Take original \(\alpha_i=\sqrt N/L^{D_i}\) with distinct sufficiently large fixed D1,D2. B6/B7/B9 exact identity in [B29](../../29-exact-center-ramp/B29/B29-exact-center-weighted-ramp-GRH-zh.md) (4),(5),(6), independently of any band choice:
\[
 G_{\alpha}(P)=\sum_{d|P}\mu(d)(\log(P/(\alpha d)))_+,\quad
 E_\alpha(I)=-\!\sum_{n∈I,(P,N)=1}\Lambda(n)\mu(P)[G_\alpha(P)-S(N)]
                      +O_A(NL^{-A}),
 \tag{3}
\]
and \(E_{\alpha_1}(I)-E_{\alpha_2}(I)=O_A(NL^{-A})\) via same real \(G_\Lambda(I)\) invariant. Strict cut for step in B7, ramp threshold value0, and B9 T_N replaced uniformly in central. No modification of original B6 proof needed (purely BV and algebra; independent ϑ). For brevity prove marked removal for \(G_\alpha\), and separately constant weight1. Only unit physical P needed.

### 3.1 marked prime−Cramér via (2)

As B21 Lemma14 combinatorics, occupied≥K0 indicator written sum \(\sum_{|T|=K_0}\sum_{a h=P}\rho_T(h)\) where a one prime per T, exact when no squared band prime; all a sum ≤1 for arbitrary P. For squarefree P, \((a,h)=1,\mu(P)=\mu(a)\mu(h)\); non-squarefree P with bad band square errors negligible even expansion (count N/f+N^{o(1)}, \(\sum \tau(P)^2\ll NL³\), Λ/Λ_w≤O(L), |Gα|≤Lτ(P)). This absolute argument also avoids treating μ factors as exact at bad squares.

Split d=d_a d_h with d_a|a,d_h|h; fixed d_a subset of K0 primes, ≤2^K0 choices. Let v=\(\log(P/(\alpha d))\). All candidate v bounded C1 L (even if ramp threshold not met). Use \(W_L(v)=\psi(v/L)v_+\) continuous compact extension, \(\widehat W_1(s)\ll(1+|s|)^{-2}\) because derivative BV. Then \(W_L(v)=\int_{|u|≤N^5}\widehat W_L(u)e^{iuv}du+O(N^{-5})\), Fourier L1 O(L) (B26 §2.2 exact same ramp and scaling). No half-integer distance to P/α needed. Each u gives factor on a:
\(\mu(a)\mu(d_a)(a/d_a)^{iu}\), genuinely multiplicative in selected primes, modulus1. h factor:
\[
 \rho_T(h)\mu(h)(h/\alpha)^{iu}
                \sum_{d_h|h}\mu(d_h)d_h^{-iu},
\]
with unit mask (h,N)=1, modulus≤τ(h) uniformly u. Cap at L^D, divide by L^D; cap tail absolute ≤τ(P)^2/L^D; sum with Λ/Λ_w≤L and ∑τ²≪NL³, total ≤NL^{4-D}. Multiply L1 O(L), fixed 2^K0, configs polyℓ; D large first then (2) error chosen stronger. Error from bad square or Fourier tail still negligible with τ(P)L and true positive moments, by Cauchy. Consequently
\[
 \sum_{\mathcal U_\eta^c(I),(P,N)=1}
 (\Lambda-\Lambda_w)(n)\mu(P)G_\alpha(P)\ll_A NL^{-A}.
\]
Likewise marked constant 1 directly ξ=μ(a),γ=μ(h)ρ_T(h). B26's q⊥d_a collision/e≤E_H/primitive high J arguments would also carry (E_H=e^{O(\ell²/logℓ)}≪f etc), but here **not needed** because (3) already exact physical pure ramp.

### 3.2 signed Cramér full and U0 via direct GRH sum

Use B26's model argument directly on Gα, easier. For unit P, e0|n in Cramér expansion can be restricted to primes p≤w,p∤N; truncate e0≤N^.01. Let extra \(u|P,\ u\perp N,\mu²(u)=1,\ u=N^{o(1)}\) (eventual Bonferroni index). For fixed squarefree \(d|P,\ d≤N/\alpha=N^{1/2+o(1)}\), set \(l=[d,u]\le N^{1/2+o(1)}\), write P=l j. If (e0,l)>1, no solutions as l⊥N; else j≡\(Nl^{-1}\pmod{e0}\). On μ(P) nonzero, \((j,lN)=1\), \(\mu(P)\mu(d)=\mu(l)\mu(d)\mu(j)\), bounded constant sign. (Relaxing all other congruence to upper OK.) Orthogonality:
\[
 \frac1{\phi(e0)}\sum_{\chi\bmod e0}\bar\chi(Nl^{-1})
     \sum_{j∈J_l}\mu(j)\chi(j)\chi_{0,lN}(j).
\]
Conductor≤e0 l N=N^{1.51+o(1)}. GRH B17 reciprocal L bound for σ=3/4 with polynomial height, half-integer Perron, gives uniform prefix/interval ≤\((N/l)^{3/4}N^{.01}\). Ramplog as function j monotone bounded total variation+sup O(L), Abel absorbs L. Since l≥d,
\(\sum_{d≤N/\alpha}(N/d)^{3/4}\ll N^{7/8+o(1)}\).
e0 count≤N^.01, c_w≪ℓ; one u total O(N^.895+o(1)). Constant weight use only d=1 and same argument. No e model/phase assumption.

For **full signed model** u=1. For **exact U0**, expand exact occupied-set indicator with |T′|<K0 and complements (B26 §3.2), not positive union bound. At most polyℓ union-avoidance indicators. Each absence \(1_{(P,\Pi)=1}\) approximated by signed Bonferroni truncation at even m=O_A(ℓ), error bounded positive sum of u|P of degree m+1. With |Gα|≤Lτ(P), Λ_w≪ℓ and \(\sum_{u|P≤N}\tau(P)\ll2^{m+1}(N/u)L\), aggregate omitted tail ≪\(NL^{O(1)}(2H_\Pi)^{m+1}/(m+1)!\) arbitrarily log small, H_Π=O(ℓ). All truncated u and their count ≤\(\exp(O(m L^\vartheta))=N^{o(1)}\), so u model estimates above still power save. Large e0 tail **before u expansion** with \(|B_m(P)|≤τ(P)\); if e0>N^.01 and w-smooth then n has huge w-smooth part, Rankin (using Z-smooth) N exp(−cL^κ) times polylogs. Hölder fixed τ(n),τ(P) moments pays absolute \(\Lambda_w\) divisor expansion and ramp weight and Bonferroni bound, arbitrary log saving. Cannot multiply a per-u logarithmic tail by N^o u count. 
Thus full and U0 signed Cramér sums are \(O_A(NL^{-A})\), hence marked model too. Combining §3.1 with (3) removes actual marked Gα and constant terms. For U0 constant term S, simply \(\sum_{P∈\mathcal U_\eta}\Lambda(N-P)\ll N L^{-\delta+o}\) by B28-style one conditional h sieve with d=1 (count true n prime and P avoids Π, two distinct roots for band primes⊥N, use product \(L^{-1-\delta}\), multiply L; proper powers negligible). Therefore, for all central I and both α_i with common bands & same K0,w chosen,
\[
 \boxed{E_{\alpha_i}(I)=-\sum_{P∈\mathcal U_\eta(I)}\Lambda(N-P)\mu(P)G_{\alpha_i}(P)
   +O(NS L^{-\gamma})}\tag{4}
\]
some fixed γ>0 (choose γ<δ). This independently supplies the precise marked step in B29 for new bands, no old .25 assumption.

## 4. Re-proved center shift in larger bands; actual tail with new δ

B28 elementary sieve §2 proof uses length J positive polynomial in N, primes≤J^.00125, at most2 forbidden roots; every band prime exp(L^ϑ) = N^o now **still** lies below that, for any fixed ϑ<1. Thus B45 §2 applies verbatim to \(\mathcal U_\eta\) with new δ: for all D≤L/4,
\[
 \sum_{\mathcal U_\eta(I)}\Lambda(N-P)\#\{d|P:|\log d-\tfrac12\log P|≤D\}
 \ll NS(D+\ell+1)L^{-2\delta+o(1)}.
 \tag{5}
\]
Precisely, d,h lengths≥N^.25/polylog, d,h avoid same Π; prime n/h CRT forbidden roots as B45 distinct; inverse φ(d) factor ℓ, d harmonic shell cost L^-δ. Proper prime powers N^.5+o. Old B28 near/two-medium upper needs δ>κ (true (1)); near step here only δ>0. No use of B42 quadratic model scale.

Write \(t_P=\frac12\log P,\ \Delta_i(P)=D_i\ell+\frac12\log(P/N)\), \(\Delta_1-\Delta_2=(D_1-D_2)\ell\); central |Δ_i|, variation O(ℓ). Pointwise 
\(G_{\alpha_i}(P)=D_1(P)+\Delta_i(P)S_{\rm mid}(P)+\epsilon_i(P)\), with \(D_1(P)=\sum\mu(d)(t_P-\log d)_+\), \(S_{\rm mid}=\sum_{d≤\sqrt P,d|P}\mu(d)\), \(|\epsilon_i|\le O(\ell)\#\{Z(P,d)≤O(\ell)\}\). This is *not* pointwise exact center. In actual sums (5) gives \(\sum Λ|\epsilon_i|\ll NS L^{-2\delta+o}\). Using (4) for distinct α and B29 exact interval invariance of E, get all central I prefix step bound
\[
   \sum_{\mathcal U_\eta(I)}\Lambda\mu(P)S_{\rm mid}(P)
       \ll NS L^{-\gamma'}/\ell .
\]
Take γ′>0 smaller than γ,δ. Abel over any I with Δ_i varying O(ℓ) then absorbs its weighted product \(O(NS L^{-\gamma'})\). Reinsert in (4), endpoints outer by τ(P)L Cauchy over N/L^C (C large fixed) as B26:
\[
 \boxed{E_\alpha(N)=-\sum_{\mathcal U_\eta}\Lambda(N-P)\mu(P)D_1(P)+o(NS).}\tag{6}
\]
This is the new parameter exact-center reduction, GRH condition retained, actual weighted whole Uη not each P. Non-squarefree µ zero, P=1 negligible; prime powers P in GΛ mass negligible. No inference that every additional sector's step individually small.

B45 full signed high Fourier tail proof re-done with (5), far count \(\sum_{\mathcal U_\eta,\mu²}\Lambda d(P)\ll NSL^{1-2\delta+o}\) from corrected Henriot B43 with g(p)=2 and Λ unit. Its proof used only these estimates, not special 1/4. For \(T=L^{1/2+\eta}\), \(\Delta=L/T=L^{1/2-\eta}\gg\ell\), per divisor \(\min(1/T,2/(T²|x_d|))\) (oscillatory integration) and dyadic logdistance as B45:
\[
 \boxed{\sum_{P∈\mathcal A}\Lambda(N-P)
       \left|L\int_T^\infty\Re W_\tau^\sharp(P)\frac{d\tau}{\tau²}\right|
  \ll NS\,L^{2-2\delta+o}/T²
  \ll NS L^{-\eta}}\tag{7}
\]
for any fixed physical unit squarefree composite subset \(\mathcal A\subseteq\mathcal U_\eta\), since δ>1/2−11η/32 and exponent \(2-2\delta-2(1/2+\eta)<-21\eta/16<-\eta\). Note δ exact and strict so L^o absorb. (7) unconditional on actual subset; no claim for absolute integrand or arbitrary τ-mask. 

Finally combine exact B43 Fourier identity on squarefree k≥2 with (6),(7):
\[
 \boxed{E_\alpha(N)=\frac12 G_\Lambda(N)
   +\frac L\pi \Re\int_0^{L^{1/2+\eta}}
       \sum_{\substack{P∈\mathcal U_\eta\\\mu²(P)=1,\omega(P)≥2}}
        \Lambda(N-P) W_\tau^\sharp(P)\frac{d\tau}{\tau²}
   +o(NS).}\tag{8}
\]
Here prime P \(D_1=\log P/2\) favorable; odd composite real W=0; even composite μ=1, signed term retained (not summing only positive ramps). Prime P all have zero selected bands in central (P≫exp(L^ϑ)), irrespective new parameters.
B44 unconditional compact/IR/order wedge upper applies to this smaller frequency interval: normalized τ≤L^{1/2+η}≤L^.6, use minimum log p threshold \(L/τ≥L^.4\) in PNT, mean4/π and [.5,2.3] wedge safe as before. F3 full physical factor ratio gap independent bands, combine with (7) on same subset exactly as B45 (§5); no claim each compact vs growing component separately small. Do **not** bring in B42 rough/unmarked covariance proved for ϑ<1/5. 

Thus for every fixed η>0, new original physical band choice permits near square-root of log normalized cutoff \(t≤L^{-1/2+\eta}\), strict NS-scale tail saving. Limit η→0 cannot be taken depending on N from this proof, because K0,c, constants depend on η. Remaining low frequency signed real prime correlation still unknown. This is a new re-proved modular reduction, not Goldbach.

## 5. finite exact arithmetic

[verify-B46.mjs](verify-B46.mjs), [verification.json](verification.json): actual V8 300 exact integer cross-multiplication checks of admissibility and δ/threshold margin for η grid .001,.002,...,.1; symbolic inequalities above cover all fixed 0<η<.1. No Lean run in this branch, no analytic inference from finite grid.
