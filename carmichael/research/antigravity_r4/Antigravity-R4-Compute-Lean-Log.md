# Antigravity Round 4 — Compute, Probes & Lean 4.19.0 Log

- **Agent:** `c3-r4-compute-lean`
- **Date:** 2026-12-31
- **Tools:** `python -B` (`numpy`, `scipy`, `sympy`, `numba`), Lean `4.19.0` (`lean`), empirical dataset `carmichael/empirical\c3_1e14.csv`.
- **Output directory:** `carmichael/research\antigravity_r4\` (R1/R2/R3, Dot, and Codex originals untouched).
- **Global scope disclaimer:** No improvement to the global unconditional `C_3(X) <<_eps X^{12/35 + eps}` exponent is claimed. All probes are `FINITE-CHECK` / exact symbolic algebra; Lean 4.19.0 formalizes exact integer/polynomial/divisibility/matrix identities and exact rational/piecewise-linear exponent inequalities only (no analytic/AG estimates such as Poisson summation, Fejér/Vaaler kernels, Minkowski, Weil/Bombieri–Weil, Brill–Gordan/Mahler, or Bézout).

---

## 1. Python Probes Summary (all exit `0`)

| Script | Runtime | Key Verified Results |
|---|---:|---|
| `probe_track_a_r4.py` | `6.49s` | Resonant band `\|rs-ka^2\|<=2a^{5/4}`, `gcd(r,a)=1` (`a in {23,37,43,67,35,55}`): pure sqrt cancellation across `b` (`log_a RMS\|S\| = 0.472..0.520` primes, `0.393..0.435` semiprimes) and across `s` (fixed-`m` `ratio/L2=0.960..1.092`, fixed-`r` `0.969..1.017`, fixed-`(r,k)` `0.987..1.021`, swap-order `sum_s` first `(r,b)` `0.952..1.015`, `(r,b1,b2)` disp `1.000..1.037`). Short-`j` dual `\|m\|<=ceil(a^{7/4})`: `RMS\|T(s;m)\|` matches `sqrt(#b)` to 3 digits (`0.471..0.519` p, `0.394..0.436` pq); `Fejer/a^2` `log_a=1.868..1.983` (p); `E_{2,short}` & `E_{2,short}^{actual}` off-diag `0` on all 6 moduli. |
| `probe_track_b_r4.py` | `14.41s` | Coupled `(r_U,r_V)`-lift (`804` `c3_1e14.csv` + `1` `T=2.3` + `5` `T=2.5`; `0` strictly in `[0.26,1]^2`, `prod in [1,1.26]`): ISO `avg idx/p=4.000`, `H+2p=16.440/16.127/16.467` (note: script's `f3/[bch/(r^2 c0)]` double-divided by `r^2` since `c0` includes `r^2`); coupled `(A)` `idx/p=1.909/2.000/1.779`, `L+2p=16.192/15.943/16.532`, `f3/[bch/c0]=0.790/0.952/0.570`, extra content `0/810`. 2-vector / `O=Z[omega]` (`c3_1e14.csv`, `a>=10: n=219`; `a>=100: n=5`, `4` in `(a^{1/3},a^{1/2})`): `log_a(l1)` med `0.406`, `l1*l2/a` in `[1.000,1.133]`, `gcd(y1,z1)>1`: `20/219 (9.13%)`, `log_T(q1)` med `6.220`, mid `q1*q2/Delta` med `2.3915`, `\|wa\|/sqrt(N_bc)` in `[0.848,1.147]`. |
| `probe_b1_hensel.py` | `1.87s` | Exact mod-`a^2` Hensel factorization (`sympy` exact + `5824/5824` numerical incl. even/squareful `a=4,8,9,12,18,25,27,36,49`). `c3_1e14.csv` (`a>=2`): `1180/1180` pass `f===h(a^2)`, `b y1'+c z1'===0(a1)`, `gcd(y1',a1)=gcd(z1',a1)=1`. Exact `W`: max `\|W\|/[g0(a log^2 a + aL/V0)]=0.1571`, max `GP/bnd=0.3598`. Large `a' in [500,5000]`: `K_max/B=0.052..0.194`, `K2_max/B=0.052..0.203` (primes, semiprimes, `31^2,41^2,47^2,2^12,60^2`). |
| `probe_a1_sawtooth_free.py` | `26.39s` | Sawtooth-free `U_{sf}(ell)`, `T(s;ell)`, `E_2^{cross}` (`a in {37,53,71,101,131,151,35,55,77}`): `Q`-reciprocity err `<=2.2e-16`; `U_sf RMS` matches `sqrt(n_pts)` to 3 digits (`a=151: 305.4/305.8`, `log_a=1.140` vs tgt `<2.000`, zero small-`ell` spikes); `T(s;ell) RMS` matches `sqrt(#b)` (`a=151: 14.899/14.904`, `0.538` vs tgt `<0.750`); `a\|ell` slice `0.218..0.278` (p); `E2_cross` at `a=151`: `478009 (2.606; r=0:383587, cop:93910/2.282, a\|r:511/1.243)` vs tgt `<3.750`. |
| `probe_b2_crt_prism.py` | `12.98s` | `k`-free CRT identities on `c3_1e14.csv` (`3284` tuples; `rU>1: 1069, rV>1: 1103, G>1: 594`, `0` failures). `S_{mix}(ell)` (`a=29,47,71`, `45x45` box): `RMS/rand=1.035..1.097`, cross-`(rU,rV)` `ratio/L2=0.992..1.013`. `(1,1,3)`-prism (`293` tuples): `c0>gcd(U,V,Q): 0/293`; inflated `f3/(bch/c0)` med `648.1` is unreduced basis artifact, not Mahler excess. |
| `probe_track_a_r4_checks.py` | `0.92s` | (i) Trapezoid `T(a_t,1)` exact Bareiss det (`r=101, M=103`): exact hits `v_r=sum_j`, `v_M=sum_min(i//2,j)` on `T(2,1) (3,1)`, `T(3,1) (4,2)`, `T(4,1) (5,3)`, each dropping by `1` in NO-M / NO-r negative controls. (ii) `E_{same-a}^{actual}` `max BW \|sum\|/sqrt(ag)=0.577..2.785`; `max S_3GP/bnd=0.585..2.332`. (iii) `d\|s_perp` (`kappa=-1`) 2D Poisson–Hensel–DFT (`a=5,7,9,10,12,15`): `Max \|W_dir - W_pois\| = 7.174e-15`, `Max \|W_dir\|/(B sqrt(ag)) = 0.2684`. |

---

## 2. Lean 4.19.0 Formal Certificate (`AntigravityR4_Certs.lean`)

- **File:** `carmichael/research\antigravity_r4\AntigravityR4_Certs.lean`
- **Build log:** `carmichael/research\antigravity_r4\AntigravityR4_Certs_build.txt` (`EXIT=0`, `46s`, `0` warnings, `0` errors)
- **Theorems certified (`24` total):**
  - **Track B (`15`):** `mod_a2_decoupling_id`, `hensel_shift_mod_a2_div` (explicit exact 32-term quotient), `kfree_U_identity`, `kfree_V_identity`, `gcd_a_G_six_mb`, `gcd_a_G_dvd_3`, `thm2_fiber_lift_id`, `thm3_det_M_eq_D`, `thm3_W_char_poly`, `thm3_cyclic_pairings` *(Lean caught an index swap `r*z2*y1 - p*z1*y2` → `r*z1*y2 - p*z2*y1` in drafting `u_c^T M u_b`, fixed cleanly)*, `thm1_budget_all_alpha_rat`, `thm1_open_nbhd_rat`, `cor1a_pigeonhole_margins`, `thm2_all_cases_all_eta`, `barrier3_prism_bound`.
  - **Track A (`9`):** `tri_chart_reciprocity_id1`, `tri_chart_reciprocity_id2`, `d4_quartic_vanishing_expansion`, `d4_cy4_expansion`, `thmA4_hensel_mk_div`, `thmA1_resonant_and_sawtooth_margins`, `thmA3_beats_r3_and_walls`, `thmA4_exponent_margins`, `thmA5_s_roughness_margins`.
- **Axiom check:** Every theorem uses standard axioms only (`propext`, `Quot.sound`, `Classical.choice`, or no axioms). Zero `sorryAx`, zero `ofReduceBool`, zero `trustCompiler`.
- *(Removed temporary scratch draft `AntigravityR4_TrackB.lean` after consolidating into canonical `AntigravityR4_Certs.lean`.)*
