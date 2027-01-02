# Scoped independent audit of PR 16: lattice height and odd two-jet transfer

January 2, 2027. Reviewed snapshot of [PR #16](https://github.com/Run-Tao/Math-Run/pull/16), head `914e14fee30915f6fc8fda9dddc78cf577e356aa`, branch `codex/c3-two-jet-short-window-20270102`. This audit concerns Codex Notes 30 and 34 and their global-transfer arithmetic. Their proposed theorem inherits the analytic inputs of previously reviewed PR14/Notes 27–29. It is not a new independent proof of those inputs, a human peer review, or an audit of all claims in Notes 31–33.

## Leading-column two-vector height (Note 30)

Let v=ab, L=a+b, D=v², E=L²−v, Q=L(c₀+x)+v and y*=−E/D. A bounded-degree primitive persistent factor G of partial degrees (i,j), multiplicity r, has leading x-column T(y). At primes dividing L, its Taylor coefficients of order h<r at y* arise from polynomials divisible by Q^(r−h); the division is integral locally because the constant of Q and the denominator D are units there. The leading x coefficient therefore satisfies T^[h](y*)∈L^(r−h)Z_(p). For Λ={v w≡s mod L}, y*≡1/v mod L, so homogeneous expansion gives L^r|T^hom(w,s) even for nonunit s.

Scale the second lattice coordinate by X^k, k=min(K,β), ρ=(β+k)/2. Covolume is LX^k; a shortest vector of norm ≍X^(ρ−Δ) extends to a lattice basis whose second adjusted vector has norm O(X^(ρ+Δ)). One of j+1 linear combinations with first coefficient 1 has nonzero homogeneous value by degree. Thus the indicated height H≥iu+rβ−j(β−k)/2−jΔ follows. For nonzero w,s, L|a²w+s, a nonzero integer under ρ−k<2α. Recover divisor-many L for each a,w,s and count their two short coordinate ranges; gives pair saving 2Δ. Zero-coordinate branches are impossible or limited to top constant dyad. The individual curve-height loss is paid inside the actual pair-class sum, since j(2p−1)/(l+jp)²≤1/j≤2, not assumed as a uniform bound on each curve.

The additional f<j, r≥2 estimate is valid: if Q² divides P_j use fixed-degree scaled norm multiplication; otherwise P_j=Q T1 and the nonzero leading coefficient of the first c derivative at x* is divisible by D^(r−1) after clearing actual L denominators. The degree/evaluation split recovers Note 30 equation (3).

## Odd-degree value–derivative height (Note 34)

For f=j, deg P=n=2r−1≥3 and P(−v/L)≠0, let ζ=L^n P(−v/L)/v^(n+1)≠0 and ξ=L^(n−1)P′(−v/L)/v^(n−1). They are integers by root multiplicity r and r−1, primitive rational linear factor over Z[1/L], and coprimality (L,v)=1. Expanding modulo L² yields vζ≡−p_n+L p_(n−1)/v and ξ≡n p_n−(n−1)L p_(n−1)/v. Hence
  ξ+(n−1)vζ−p_n≡0 (mod L²).

Writing H(P)=nu+η at the centered radius gives |p_n|≪X^η, |vζ|≪X^(η+n(γ−α)), |ξ|≪X^(η+(n−1)(γ−α)). If η<2β−n(γ−α) by a fixed margin, all terms are o(L²), so the congruence is equality. But γ≥β implies ξ,p_n are o(v) while |ζ|≥1, contradiction. This proves H(P)≥nu+2β−n(γ−α)−o(1) in the claimed odd-degree branch, not for n=1 or degree drop. The older value bound covers degree≤i−1, giving the stated minimum height. The cost remains convex in each fixed choice, so the uniform vertex checks are legitimate subject to the inherited reduction.

## Reproduction and scope

The three fetched Python scripts check_lattice_clipping.py, check_lattice_transfer.py and check_two_jet_transfer.py ran independently with assertions enabled and exit 0. The clipping check reproduced 7,800 homogeneous-vector samples and all 16,646 types on the 14-vertex superset; the main checks reproduced the four runs (strict and limiting, with/without C3-411) with no uncovered type. Their logs have the same limiting corner and positive finite margins as the author's receipts.

A separately adapted exact clipping computation applied Note 34's new degree-drop/odd-jet bounds and fixed mixed height to the Note 30 independent simplex-clipping implementation (not the main checker). It independently passed both 277/822 with positive width padding and 4000870140/11872675367 with zero padding over the 14 clipped vertices and 16,646 types, with only (7,4,4,4) equality in the limiting curve check. These are finite certificate reproductions, not a fresh proof of the inherited analytic estimates. The PR records successful Lean 4.19.0 runs, but this audit environment had no Lean executable; no fresh kernel verification claimed.

Updated internally checked candidate:
  277/822 = 1/3 + 1/274 ≈ 0.336983,
with indicated fixed-cost limiting candidate 4000870140/11872675367. Both allow X^ε and inherit PR14 analytical inputs. The conjectural 1/3 endpoint stays open. Preserve the original PR branch; no main merge. Independent mathematical review of the new local height algebra and finite transfer passed; this is no external human peer-review certification.

The next arithmetic obstacle is the possible nonzero multiple of L² in the two-jet congruence with (i,j,r)=(7,4,4), and the separate nonpersistent surface cost. On the indicated fixed budget the opposing width slopes exclude a further improvement by width tuning alone, not by other methods.
