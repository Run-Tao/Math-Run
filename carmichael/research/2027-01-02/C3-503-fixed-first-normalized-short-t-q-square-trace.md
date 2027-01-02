# Fixed genuine first anchor: normalized short-t projection with first-m-independent phase at q²

2027-01-02. Independently audited exact reformulation. Actual low-gcd pair problem C3-448; no endpoint proof. A simpler signed sufficient mean than the fixed-first adjacent-moduli ζ chart, eliminating κ entirely. All mutual gcds retained in the necessary short-t projection. Genuine first anchor weights retained throughout; no assumption that an arbitrary smooth/independent first sample can replace them.

## 1. Exact normalized short-t graph and positive necessary projection

Fix a genuine first full vertex \(a=a_1,m_1,k_1\) in a physical row \(q=bc,s=b+c\). Set \(B_1=a m_1+1\) (label n1, not the box B). Actual second a2 and gaps t,κ obey
\[
t(q+a_2s)+(a_2-a)
=a a_2^2\kappa+a_2(a_2-a)m_1.
\]
This follows by eliminating m2−m1 from the two exact difference equations, or directly from the full pair conic chart. Put \(a=r\alpha,a_2=r\beta,(\alpha,\beta)=1,t=r\tau,\kappa=k_2-k_1\). Divide by r and rearrange:
\[
 (q+r\beta s)\tau=(r^2\alpha\kappa+r m_1)\beta^2
                         -B_1\beta+\alpha.             (1)
\]
Actual \(|\tau|\ll T/r\), \(\beta\asymp A/r\), \(\beta\ne\alpha\), gcd(β,q)=1. Thus modulo β² a necessary exact congruence is
\[
\tau\equiv \tau_0=(\alpha-B_1\beta)\overline{q+r\beta s}_{\beta^2}\pmod{\beta^2}.      (2)
\]
Dropping the extra κ/divisibility/positive second lift constraints gives a positive upper bound for the actual pair count; not an equivalence in general. Static far-a gap masks from C3-487 may be kept after deletion of actual near-a pairs, as may the original gcd/label masks. A joint κ-dependent deletion cannot be inferred for the enlargement with κ absent; if not reconstructing κ explicitly just omit that restriction (upper bound). Actual first labels remain genuine.

Since q is a unit mod β, expand inverse mod β²:
\[
 \tau_0/\beta^2\equiv
 \alpha\bar q_{\beta^2}/\beta^2-B_1\bar q_\beta/\beta
                     -a s\overline{q^2}_\beta/\beta \pmod1 .
\]
This is a direct inverse of q+rβs, dropping terms divisible by β²; αr=a. Reciprocity of each term, with exactly unit pairs \((q,\beta)=1\), yields
\[
 \tau_0/\beta^2\equiv
 \frac{(q B_1+a s)\bar\beta_{q^2}-q\alpha\,\overline{\beta^2}_q}{q^2}
 + {\cal R}_r(\beta),\qquad
 {\cal R}_r=\frac{\alpha}{q\beta^2}-\frac{B_1}{q\beta}
                                     -\frac{a s}{q^2\beta}.           (3)
\]
Here q times the residue mod q is an unambiguous class mod q². Crucial true first equation \(q h_1=s B_1+a\) with h1 integer gives
\[
 qB_1+a s\equiv a(s^2-q)\bar s_{q^2}\pmod{q^2}.
\]
Since gcd(s,q)=1, no modular division issue. Thus the entire arithmetic phase is
\[
 \boxed{\Phi_r(\beta)=a(s^2-q)\bar s_{q^2}\bar\beta_{q^2}
                         -q\alpha\,\overline{\beta^2}_q \pmod{q^2}.}   (4)
\]
It depends on actual first label a, gcd class r and true q,s, **not on the actual m1,k1**. The latter occur in the real correction and actual selection weight only. The leading reduction mod q is \(a s\bar\beta_q\), a unit inverse carrier. All finite digits and prime powers retained.

## 2. Exact smooth signed transfer and target

For fixed genuine first vertex and r|a, use smooth nonnegative fixed majorants Wτ on |\tau|≲T/r, Wβ on \(\beta\asymp A/r\) (static physical gap masks either retained explicitly or upper-majorized), and carry all unit and mutual gcd masks in β. Sum only occupied classes T/r≳1 (otherwise no actual nonzero τ). Poisson in τ modulo β² gives exact positive enlargement
\[
 \sum_{\substack{\beta\asymp A/r\\(\beta,\alpha q)=1,\ \beta\ne\alpha}}
 W_\beta\frac{T/r}{\beta^2}\sum_{n\in\mathbb Z}
 \widehat W_\tau\!\left(\frac{n(T/r)}{\beta^2}\right)
 e_{q^2}(n\Phi_r(\beta))\,e(n{\cal R}_r(\beta)).           (5)
\]
Fourier convention \(\widehat W(y)=\int W(x)e(-xy)dx\). Keep additional static masks as needed. The natural n scale and overall multiplier are
\[
 N_r=\frac{(A/r)^2}{T/r}\asymp Q/(rM),\qquad
 (T/r)/\beta^2\asymp N_r^{-1}.
\]
Since M<Q, N_r may be bounded/small in some r classes; write effective frequency cutoff max(1,N_r) times X^η and pay rapid decay. In the hard cap r≤G=Z5 gives N_r≥Z9, a power-large dyad. Uniform normalized derivative budget in (β/(A/r),n/Nr) on compact dyads follows from (3) and
\[
 N_r\,\alpha/(q\beta^2)\ll1/(AM),\quad
 N_r B_1/(q\beta)\ll1,\quad N_r a s/(q^2\beta)\ll1/(BM).
\]
Thus exact real corrections are smooth of bounded seminorms at the relevant signed scale; no phase frozen incorrectly. High n outside cutoff can be dropped with arbitrary rapid decay and polynomial total labels.

Zero mode per genuine first/r is O(T/A), independent of r. Summing actual first mass ≤X^ε BM and r|a divisor-many yields \(X^\epsilon BM\,T/A\asymp X^\epsilon AM^2/C\le X^\epsilon X^{2/3}/Q\) on the live dyads because \(ABM^2\ll X^{2/3}\) (from A Q M³≲X and AB≤C²). Thus **zero mode already within the direct target, uniformly**. The needed signed estimate can be stated exactly: sum the nonzero-n part of (5), with the actual genuine first-vertex support and all r, and bound its real value above by \(O_\epsilon(X^\epsilon X^{2/3}/Q)\). This suffices for the direct pair target, without any κ average or first-anchor independence assumption. Alternatively stronger sufficient per genuine first/r estimate of unnormalized n,β sum is \(O_\epsilon(X^\epsilon N_r R_0)\), \(R_0=X^{2/3}/(B M Q)\), uniform or averaged over genuine first vertices with the exact weights.

At maximal-G box X=Z99, A=Z13,M=Z18,B=Z15,C=Z17,Q=Z32,T=Z12, R0=Z1. For r=1, n scale N=Z14, β length Z13, raw inner label mass Z27; the stronger sufficient signed unnormalized bound is Z15 (ideal square-root Z13.5). This is materially shorter frequency width than previous joint ζ/κ carrier, but no ideal random model is asserted. For r~R, raw N_r(A/r)=Z27/R² and sufficient N_r R0=Z15/R. This is a precise new projection and quantitative signed target, not a solved mean.

## 3. Exact static q-only second mask and matching in the arch regime

If desired, impose the actual static common inverse-gap lift from the genuine first m1, as in Gram note §7.2: \(d\equiv \bar r(x-y)\mod q,\ |d|\lesssim M/r\), where x=bar a1,y=bar a2 modulo q. Include original positive m2 interval with \(m_2=m_1+r d\), and actual gcd masks. Then actual q-only m2 congruence is valid; \(h_2=((a_2m_2+1)s+a_2)/q\) is integer, and \(k_2^*=(h_2+m_2)/a_2\) rational. The first exact difference \(\tau_*=(a a_2 d-(\beta-\alpha))/q\) is an integer of size O(T/r), with qτ_*≡α mod β. Every projected τ satisfying (2) also has qτ≡α mod β. In the cap arch regime \(T/A=AM/Q\ll1\) by a power, the two short congruent integers must coincide (mod β, a unit invert q; |τ−τ_*|<β). In particular for r=1, plugging into exact (1) with κ* instead of κ shows (2) iff \(a\kappa^*\in\mathbb Z\); because k2* denominator divides a2 and gcd(a,a2)=1, this is exactly κ* integer. Thus in that strict arch regime and r=1 the t-projection WITH the genuine static q-only m2 interval is an exact actual full-second condition (retaining actual t≠0, positivity, k/box constraints if needed). Unlike the conic §7.3 match, this particular r1 identity does not need small gcd(a,s). For r>1 the congruence only forces \(r^2\alpha\kappa^*\) integer, which can leave fractional r content. No all-r converse is asserted.

Under the static q-only support the actual second-label candidates per genuine first are bounded by the independently proved positive one-full slope estimate ≪X^ε sqrt T (as in Arithmetic). Thus cap r1 raw n·β-support is at most Z20, not Z27, while the actual required signed unnormalized bound remains Z15. This is a useful reduction **only for the exact sparse weights**, not a guarantee of a square-root bound for arbitrary sparse coefficients. There is also an exact obstruction to treating n as independent: for any q-only m2 residue with \(m_2\equiv-\bar a_2-\bar s\bmod q\), at r=1,
\[
 \Phi_1(a_2)\equiv a(s+q m_2)\overline{a_2}_{q^2}\pmod{q^2}.
\]
This follows from (4) because −q(\bar s\overline{a_2}+\overline{a_2^2})≡q m_2\overline{a_2} mod q². Reciprocating gives a \(\beta\)-denominator phase \(-a(s+q m_2)\overline{q^2}_\beta/\beta\) plus the real correction \(a(s+q m_2)/(q^2\beta)\), together with (3). The latter terms are slowly varying on n~N, but the former is zero for genuine full second labels and nonzero for the other q-only labels (a coprime β). Since N>A by a power at cap, complete n groups cancel nonfull residues but not the actual full ones. This is exactly the full-integer constraint; no independent n cancellation on surviving true points may be inferred. A true signed average must exploit simultaneous q,s,a and static second sample arithmetic.

## 4. Uniform complete q² trace bound (local input only)

For completeness the primitive local phase in (4) obeys a simple all-prime complete estimate. For q square or nonsquare, any integers n,l,
\[
 \left|\sum_{\beta\bmod q^2}^{*}e_{q^2}(n\Phi_r(\beta)+l\beta)\right|
 \ll_\epsilon X^\epsilon q\sqrt{\gcd(n,q^2)}.             (6)
\]
At p^e||q, work mod p^(2e) with the appropriate CRT unit scaling on coefficients. If n unit, write β=x+p^e u with x unit mod p^e. Inner u sum vanishes unless the derivative is zero mod p^e, i.e. \(l x^2\equiv n a(s^2-q)\bar s\bmod p^e\), because second inverse-square term has coefficient divisible by p^e. The leading residue is a s, a unit. Thus l must be unit and at most four stationary residue classes x at every prime (incl p=2); total ≤4p^e. In general remove p-content \(p^\nu,\nu=\min(v_p(n),2e)\): high lifts force p^\nu|l, then factor it and work at exponent 2e−ν (if zero, trivial complete count p^(2e) already within stated bound). At even remaining exponent 2j use same linear lift with j≤e; at odd 2j+1 use stationary condition mod p^j and the one further Gauss digit. Formal quadratic coefficient mod p comes from unit reciprocal term since q divisible p, is a unit \(n_0 a s x^{-3}\) for odd p, and p=2 bounded-factor trivial handles the last Gauss sum. At exponent one rational Kloosterman Weil applies (p=2 trivial). Bound is O(p^{e+\nu/2}) in all cases. CRT gives (6). This establishes uniform local complete trace with finite digits, NOT an incomplete bilinear bound at the scale (5).

The cap intervals n,β are much shorter than q and q²; ordinary complete estimates only yield costs much larger than target. Genuine high signed mean (5) remains open, and any claimed proof must retain actual first weights and sparse static second sample if using it.

Independent internal review passed Sections 1–6, including all-r algebra, reciprocal signs, all-prime local trace and exact genuine first weights. No global endpoint claimed.


## 5. True physical CRT factors; Farey obstruction for the all-fictitious-first-label moment

The q² phase uses q=bc exactly: modulo b², \(s^2-q=b^2+bc+c^2\equiv cs\); similarly modulo c² it is bs. Thus CRT gives
\[
 e_{q^2}(n\Phi_r)=e_{b^2}\bigl(n[a\,\overline{\beta c}_{b^2}
                              -b\alpha\,\overline{\beta^2c}_b]\bigr)\,
                 e_{c^2}\bigl(n[a\,\overline{\beta b}_{c^2}
                              -c\alpha\,\overline{\beta^2b}_c]\bigr).
\]
All b,c,β units retained. This explicit true inverse hierarchy is simpler than an arbitrary q² rational trace but no incomplete estimate inferred.

At r=1 one might drop the real correction into the positive common envelope \(\|aF_\beta/q^2\|\lesssim 1/N\), where \(F_\beta=(s^2-q)\bar s\,\bar\beta-q\bar\beta^2\) mod q². An ambitious sufficient high-moment estimate over ALL fictitious first a and physical q rows, if the p-th moment were ≤X^ε A Q·(A/N) (Z44 at cap), would bound actual first weighted degree by Hölder with genuine N1≤BM=Z33 and exponent \(33+(44-33)/p\), reaching target 34 for p≥11. But this sparsity premise has no proof and contains the actual core:
For any β unit q let mβ be its q-only residue. Exact \(F_\beta\equiv(s+q m_\beta)\bar\beta_{q^2}\). The centered short residue \(|F_\beta|_{{q^2}}\ll q M/A\) is precisely a genuine full β in an enlarged \(|m|\ll M\) interval: multiplying by β gives \(s+q m=\beta F_\beta\) as integer with the appropriate q-only lift because both sides are below q² and congruent; then β divides qm+s and the q-only congruence also holds, giving k integer, positivity if original interval retained. Every full β conversely has \(F_\beta=(qm+s)/\beta\). Thus every full β contributes to the common envelope for all fictitious a~A (with coprimality masks accounted separately), so high moments of that envelope contain true high-fiber moments and are not independent random sparsity.

More precisely since N≫A on cap, for each fixed θ=Fβ/q² a condition \(|a\theta-p|\ll1/N\) with a~A implies θ near p/a at distance O(1/(AN)), below the separation 1/O(A²) of distinct reduced rationals. Hence all successful a belong to one reduced rational center p0/d and are multiples of d. The d=1 center is the actual full-neighbour cluster just described. This is a useful structural distinction between noncentral rational centers and the actual central obstacle, not proof the high moment is false on actual data.

## 6. Exact expansion of genuine first anchor with its real m correction

We can avoid arbitrary first-support weights by expanding the genuine full first smooth window itself. This is an exact weighted signed outer-average formulation, not a claim of cancellation. Define \(F_a=(s^2-q)\bar s\,\bar a-q\bar a^2\) mod q². For any integer lift \(R_a=F_a+j q²\),
\[
 m_1=(aR_a-s)/q
\]
is an integer, because \(aF_a\equiv s\pmod q\); the exact identity \(F_a\equiv (s+q m_{a,q})\bar a\pmod{q^2}\) also implies \(m_1\equiv-\bar a-\bar s\pmod q\). And \(a\mid qm_1+s\) by construction, so the full integer k equation follows from the two congruences. Conversely each genuine full first lift arises. Use smooth nonnegative \(w(m_1/M)\) on the original positive dyad, periodized in central R_a, retaining original physical a,b,c masks and any true k/box restrictions that one chooses not to enlarge. The fixed compact smooth first m enlargement is legitimate positive upper bound on actual first samples, but an arbitrary oscillating first mask is not amenable to this simple Poisson.

When inserting the second short-t n-mode in (5), substitute \(B_1=a m_1+1=a^2R_a/q-a s/q+1\). The exact real correction becomes
\[
 {\cal R}_r=-\frac{a^2R_a}{q^2\beta}+
                       \frac{\alpha-\beta}{q\beta^2}.
\]
Thus Poisson in R_a with linear multiplier \(e(-n a^2R_a/(q^2\beta))\) and genuine smooth first window gives the prefactor \(M/(a q)\), the exact shifted Fourier argument
\[
 \widehat w\Big(\big(\nu+n a^2/\beta\big)M/(a q)\Big),
\]
the modular phase \(e_{q^2}(\nu F_a+n\Phi_r(\beta))\), and real remaining factor
\[
 e\left(-(\nu+n a^2/\beta)s/(a q^2)+n(\alpha-\beta)/(q\beta^2)\right).
\]
Combine with the second prefactor (T/r)/β² and \(\widehat W_\tau(n(T/r)/\beta^2)\). The ν shift \(n a^2/\beta\) is at exactly the natural first scale \(A Q/M\) (independent of r), so no artificially independent Fourier labels. This identity includes the actual first smooth window; the extra first k constraints may be retained by enlarging positively before expansion as noted. It is not a free transfer for arbitrary sharp first masks.

At r=1 cap, ν scale Z27, n scale Z14, scalar Z^-41, raw q,a,β,ν,n label mass Z99; ideal sqrt not enough as a proof, actual desired signed bound Z34. The complete a phase has rational inverse-square plus linear term n a Fβ. Local stationary derivative mod q with additive dual l obeys \((l+nF_\beta)a^2\equiv \nu s\bmod q\), an exact p-adic rank condition; generic completion over a still too expensive at its short length.

A caution against claiming new independent n oscillation: for r=1 introduce integer \(m=\nu\beta+n a^2\), exactly the shift numerator in the amplitude, with \(m\equiv n a^2\bmod\beta\). Direct algebra in units mod q² gives
\[
 \nu F_a+n a F_\beta = m\bar\beta\, F_a+q n(\beta-a)\overline{\beta^2}\pmod{q^2}.
\]
Thus the n phase reduces to the physical modulus q, and m scale is N1·A ~Z40 on cap. But n runs in one progression mod β at fixed m, and each n-step β changes its phase by \(e_q((\beta-a)\bar\beta)=e_q(a(\bar a-\bar\beta))\). On the actual common inverse-gap sample \(|\bar a-\bar\beta|_q\lesssim M\), the step count N/β~Z1 yields only O(1) normalized phase variation (since AM/q=Z^-1). Hence completing this n-line cannot supply independent power cancellation; it returns a physical inverse-gap window. A genuine cross-m/a/β/q signed estimate remains needed. No claimed proof.


## 7. A different exact local completion before q² reciprocity

The normalized short-t congruence (2) has \((q+r\beta s)\equiv(b+r\beta)(c+r\beta)\pmod{\beta^2}\). Thus its n-mode, before using the q² phase, is exactly
\[
 e_{\beta^2}\!\left(n(\alpha-B_1\beta)\,
                 \overline{b+r\beta}_{\beta^2}
                 \overline{c+r\beta}_{\beta^2}\right),
\]
where \(C_0=\alpha-B_1\beta\) is a unit modulo β (because gcd(α,β)=1). Here the first vertex \(a,m_1\) is fixed; \(C_0\) may depend on it, but is constant when considering a complete b,c sum at fixed a,m1,β,n. The shifted b,c units are precisely the original β-unit conditions.

**Uniform local bilinear trace.** For any integers n,l,m and modulus β,
\[
 \left|\sum_{x,y\bmod\beta^2}^{*}
       e_{\beta^2}(n C_0\,\bar x\bar y+l x+m y)\right|
 \ll_\epsilon X^\epsilon \beta^2\gcd(n,\beta^2).         \tag{7}
\]
Proof: CRT, then p^e||β, modulus p^(2e), use proper unit CRT scaling of coefficients. If n is unit, write x=x0+p^e u,y=y0+p^e v, with x0,y0 units modulo p^e. Linear lift lifts sum vanish unless
\[
 l x_0^2 y_0=m x_0 y_0^2=n C_0\pmod{p^e}.
\]
Both l,m units, so \(l x_0=m y_0\); substituting into first gives \(l^2 m^{-1}x_0^3=n C_0\). Unit cube roots number bounded by 3 at every prime including p=3 (kernel of cube map on p-adic finite unit group, p=2 permutation). Thus ≤3 stationary roots and total ≤3p^(2e). Remove n's p-content \(p^\nu\), \(\nu=\min(v_p(n),2e)\): using high lifts in x,y the sum vanishes unless p^ν divides l and m; if both divisible factor them, reduce modulus exponent k=2e−ν and multiply by p^(2ν). If k=0 trivial p^(4e) fits claimed bound. For even k use same argument. For odd k=2j+1≥3 the stationary equations mod p^j give boundedly many residue classes; lifting one extra digit leaves a two-variable quadratic Gauss sum. Its Hessian determinant is \(3(n_0 C_0)^2/(x^4 y^4)\) modulo p, with n0 unit after removal. For p≠2,3 this is nonzero, so the 2D Gauss sum has modulus p. At p=2 or 3 its trivial p² bound is a fixed-factor loss. Thus resulting scale O(p^k). At k=1 and l,m units, the complete exponential is a rank-three hyper-Kloosterman sum at parameter n0 C0 l m (nonzero), bounded by 3p by the standard Deligne hyper-Kloosterman estimate; if either l or m zero, directly sum the other inverse variable to get O(p) (p=2 also trivial). Restoring content gives local \(O(p^{2e+\nu})\). CRT proves (7), all composite β and n valuations.

For fixed a,m1,β,n with smooth physical dyadic b,c intervals and no extra arithmetic q/s or first-vertex-dependent masks, two-dimensional ordinary Fourier completion has only bounded log cost, and (7) bounds signed sum by \(X^\epsilon\beta^2\gcd(n,\beta^2)\). At cap for n unit β² this saves factor \(Q/\beta^2=Z^6\) over raw BC. If imposing only coprimality (b,c)=1, M\"obius expand and keep d|b,c with (d,β)=1 (otherwise no β units), then completing b=d x,c=d y works by invertible linear change mod β². Truncate at L and majorize discarded terms absolutely by \(\sum_{d>L}(B/d)(C/d)\ll Q/L\) (positive multiples, no added endpoints). The bound becomes \(X^\epsilon(L\beta^2\gcd(n,\beta^2)+Q/L)\); for units choose L~√Q/β to get \(X^\epsilon\beta\sqrt Q\), cap Z29, still only for the specified otherwise unmasked b,c sums.

The **actual genuine first support is not such a smooth product mask**, even fixed m1,a; it imposes full q/s/h consistency. No direct global high signed average of (5) follows from (7), despite this useful exact bilinear local geometry. The true first expansion in §6 or another legitimate sparse arithmetic coupling is needed. In particular do not multiply (7) by the actual first count as though it applied to a selected subset.

There is a simple safe low first-digit projection on the actual signed (5) without needing (7): restrict reduced d=β/gcd(n,β)≤D. For nonzero n on each divisor d|β the coefficients are sampled at n multiples β/d, and their absolute mass is \(\ll_\epsilon X^\epsilon d/\beta\) (rapid decay gives the same for β/d larger than N_r when zero n excluded); summing d by divisors and β~A/r gives \(X^\epsilon D\) per genuine first/r. Thus \(D\le R_0=X^{2/3}/(B M Q)\) meets the direct target, with R0≥1 from the surviving B2 cap \(M^2 A/B\ge X^{1/3}\) and A Q M³≲X. Modes n multiples β have only period β residual phase and no first m1 dependence; they are among this deletion. Zero handled separately in §2. In q² reciprocity, by contrast, leading Φ_r unit mod q ensures raw n conductor \(\gcd(n,q²)\) no larger than |n|≲N_r, so at cap both physical factors b²,c² are required (full raw modulus q²/gcd(n,q²)≫max(b²,c²)). No assertion that phase numerator is unit at arbitrary remaining local factors.

Request hostile audit of (7) and selected completion/mask scope. No signed global claim.


## 8. Actual combined numerator and total phase conductor projections after genuine first expansion

These are new positive bounds on absolute coefficient mass of specified signed branches in the exact smooth enlargement of §6, not a high-conductor estimate. They retain all finite digits of the mixed phase and actual coprime moduli. The algebra is all-r.

Let \(F_a=(s^2-q)\bar s_{q^2}\bar a-q\bar a^2_q\) mod q². In the exact first expansion put
\[
 \mathfrak m=\nu\beta+n a^2,\qquad v=\beta-\alpha,\quad
 N_1=AQ/M,\ N_r=Q/(rM).
\]
Then exact integer correspondence \(\nu=(\mathfrak m-n a^2)/\beta\) demands \(\mathfrak m\equiv n a^2\bmod\beta\). The first shifted normalization in §6 depends on \(\mathfrak m/\beta\), and exact modular algebra for ALL r gives
\[
 \nu F_a+n\Phi_r(\beta)
 \equiv \mathfrak m\,\bar\beta_{q^2}F_a
                      +q n v\,\overline{\beta^2}_q\pmod{q^2}.         \tag{8}
\]
Indeed use \(G=(s^2-q)\bar s_{q^2}\), then leading inverse coefficient
 \(\nu/a+n a/\beta=\mathfrak m/(a\beta)\)
in modular notation, while the lower coefficient
 \(\nu/a^2+n\alpha/\beta^2=\mathfrak m/(a^2\beta)-n v/\beta^2\).
No division by r mod β is introduced; a,β units mod q. The mixed amplitude and the actual real correction in §6 stay exact, with normalizing multiplier \(M/(a q)\cdot (T/r)/\beta^2\asymp (N_1 N_r)^{-1}\). For every genuine first smooth window and second τ window, rapid decay allows \(|\mathfrak m|\ll N_1\beta X^\eta,\ |n|\ll N_r X^\eta\), with arbitrary small fixed η and arbitrary fixed tail accuracy (all labels polynomial). The n=0 contribution of the original second τ window has already been estimated positively in §2, using genuine first mass; we treat n≠0 here. Any further bounded static masks only reduce the absolute coefficient mass below.

### Short combined numerator

Fix any a,q,s,r,β. If \(|\mathfrak m|\le M_0\), exact congruence in modulus β gives at most \(O(1+M_0/\beta)\) values per fixed n. There are \(O(N_r X^\eta)\) n in a nonempty occupied window (if N_r<1 use positive nonzero counts/trivial rapid extension as in §2). Normalized mass is at most \(X^\eta N_1^{-1}(1+M_0/\beta)\). Sum over actual physical q,s rows (O(Q)), labels a multiples of r and β~A/r (at most O((A/r)^2)), then over r~R:
\[
 {\cal S}_{|\mathfrak m|\le M_0}\ll_\epsilon
      X^\epsilon(AM/R+M M_0).
\]
Indeed the per fixed r contributions are \(AM/r^2+M M_0/r\). Sum dyadic R with subpower loss. This fits direct target for
\[
 M_0\lesssim X^{2/3}/(M Q).
\]
At cap M0=Z16 (natural \(\mathfrak m\) width N1β=Z40/r). This projection is on the actual combined integer numerator after expanding genuine first and short second τ windows, not dropping arbitrary high n terms in the original t family.

### Exact low effective TOTAL phase conductor, including possible cross-cancellations

Define
 \(J_{\rm tot}=\mathfrak m\,\bar\beta F_a+q n v\overline{\beta^2}\pmod{q^2}\),
 \(D_{\rm tot}=\gcd(J_{\rm tot},q^2)\).
Since \(F_a\equiv s\bar a\bmod q\) is a unit (s,a units), the coefficient of \(\mathfrak m\) is a unit mod q². Hence for fixed n, a,β,q,s and any \(D\mid q^2\), condition \(D\mid J_{\rm tot}\) is exactly ONE affine residue class for \(\mathfrak m\bmod D\), irrespective of whether the two terms in (8) cancel at intermediate digits. Since gcd(D,β)=1, combine with \(\mathfrak m\equiv n a^2\bmod\beta\): number of central \(\mathfrak m\) is
\[
                   \ll 1+N_1 X^\eta/D . 
\]
Thus counting by divisor labels \(D\) (divisor-many at each actual q) and summing absolute normalized coefficients yields, on r~R,
\[
 {\cal S}_{D_{\rm tot}\ge L}\ll_\epsilon
      X^\epsilon(AM/R+Q A^2/(R L)).
\]
Here the first term is from the additive 1 and the second from 1/D; no assumption about local phase numerators beyond the unit slope in \(\mathfrak m\). Taking \(L\gtrsim Q^2 A^2/(R X^{2/3})\) fits the target, as AM≤X^{1/3}≤X^{2/3}/Q. At cap \(L=Z^{24}/R\); hence any entire physical b² or c² dividing J_tot is deleted, including when this is due to actual cancellation, not just divisibility of \(\mathfrak m\). This is an actual effective TOTAL conductor pruning.

### Joint product with n/v content

The same proof includes \(g=\gcd(n,q)\), \(h=\gcd(v,q)\). Work with divisor witnesses g,h|q: for fixed q,a,r, nonzero v=β−α in scale O(A/r) divisible by h has O(A/(r h)) possibilities (no added 1 for nonzero multiples); n≠0 divisible by g has O(N_r X^\eta/g) central possibilities, again no added 1. D|J_tot as above then m count O(1+N1 Xη/D). For each fixed r, sum a multiples r, all physical q,s rows and β under h mask, normalizing by N1 N_r. Mass for given q-divisor witnesses is of scale
\[
 X^{O(\eta)}\frac{Q A^2}{r^2 h g}\left(\frac1{N_1}+\frac1D\right).
\]
Formally perform divisor sum per q (polynomial height), not interpreting q,s as independent. If \(D g h\ge L\), the second term sums to \(X^\epsilon Q A^2/(r^2 L)\), first to \(X^\epsilon AM/r^2\). Hence r~R total still
\[
 \boxed{{\cal S}_{D_{\rm tot}\gcd(nv,q)\ge L}
       \ll_\epsilon X^\epsilon(AM/R+Q A^2/(R L)).}        \tag{9}
\]
Indeed prime by prime \(\gcd(nv,q)\le \gcd(n,q)\gcd(v,q)=gh\), so actual sector is contained in the just-counted product sector. At cap identical threshold Z24/R. If desired the same proof applies with d=gcd(m,q²) rather than D_tot (affine class replaced by zero class); in particular removes m divisible a whole physical b²/c². It does not identify the combined and component conductors. All modes counted are specified branches of the exact mixed Fourier expansion with genuine first smooth window; do not apply as positive deletion of arbitrary relaxed q-only near-gap model. Actual C3-487/C3-500 far t/a/m/k masks can be kept when represented in the chosen smooth dyads; if an extra dropped κ-dependent restriction is needed for a sharper model, the resulting estimate is only an upper-bound enlargement.

In remaining signed modes, the total reduced modulus \(q^2/D_{\rm tot}\) and the genuine n-phase reduced modulus \(q/\gcd(nv,q)\) have product \(> q^3/L\). At cap this is >Z72 R up to constants/subpower. This is a robust high-conductor constraint in the actual shifted mixed chart, not a bound on cancellation. A new weighted signed cross-row estimate is still needed.

Independent internal Review passed Sections 7–8, including local bilinear trace, exact combined numerator, affine total phase conductor, and divisibility mass. Physical scope remains the genuine smooth expansion; no endpoint claimed.
