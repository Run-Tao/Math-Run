"""
Exact algebraic, rational-exponent (Fraction), and finite-field verification script
for Antigravity-R2-Moments-Analytic (c3-r2-moments-analytic).

Baseline: Run-Tao/Math-Run origin/main @ 462cdcc7963000fd6587454ca1b740110e61e4f3
Python: python3 -B
All exponent certificates use zero-float exact fractions.Fraction / integer arithmetic.
Finite-field / finite-box checks are strictly tagged FINITE-CHECK.
"""

from fractions import Fraction
import cmath
import math


def sep(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================================
# 1. EXACT RATIONAL EXPONENT CERTIFICATES (ZERO-FLOAT fractions.Fraction)
# ============================================================================
def check_exact_exponents() -> None:
    sep("1. EXACT RATIONAL EXPONENT CERTIFICATES (Fraction)")

    # Critical box X = T^35, exponents in T-units
    A = Fraction(4)
    B = Fraction(5)
    C = Fraction(5)
    M = Fraction(7)
    H = A + M - B  # 6
    K = M - A      # 3
    Q = B + C      # 10
    t_exp = K + 2 * A  # 11
    X = A + B + C + 3 * M  # 35
    target_N = Fraction(12)

    assert (H, K, Q, t_exp, X) == (6, 3, 10, 11, 35)
    assert K == H / 2, "Critical identity K = sqrt(H)"
    assert M + C - 3 * A == 0, "Critical identity Z = MC/A^3 = 1"

    # 1A. Chart II k-step q-van der Corput barrier (t ~ T^11, H ~ T^6, target < T^5)
    # Require (H - kappa_j) / 2^j > 1  => kappa_j < H - 2^j  (j=1..k)
    # and     (H - kappa_{k+1}/2) / 2^k > 1 => kappa_{k+1} < 2*(H - 2^k)
    print("[1A] Chart II k-step q-van der Corput max sum of kappa_j (need > 11):")
    for k in range(1, 6):
        caps = [H - Fraction(2**j) for j in range(1, k + 1)]
        cap_last = 2 * (H - Fraction(2**k))
        total_cap = sum(caps) + cap_last
        formula = 6 * k + 14 - 2**(k + 2)
        assert total_cap == formula
        if k == 1:
            assert total_cap == 12 and total_cap > t_exp
        else:
            assert total_cap <= 10 and total_cap < t_exp
        print(f"  k={k}: caps={caps} + [{cap_last}], sum={total_cap} ({'FEASIBLE (3<k1<4)' if total_cap > t_exp else 'IMPOSSIBLE (<11)'})")

    # 1B. Chart II 1-step 2r-Holder q-van der Corput
    # Diagonal: H/2 + kappa/2 < 5 => kappa < 4
    # Off-diag: H*(1 - 1/(2r)) + (11 - kappa)/(4r) < 5 => kappa > 4r - 1
    print("[1B] Chart II 1-step 2r-Holder q-vdC windows:")
    for r in range(1, 6):
        lo = Fraction(4 * r - 1)
        hi = Fraction(4)
        if r == 1:
            assert lo == 3 and hi == 4 and lo < hi
        else:
            assert lo >= hi, "Empty window for r >= 2"
        print(f"  r={r}: require {lo} < kappa < {hi} -> {'NONEMPTY (3,4)' if lo < hi else 'EMPTY'}")

    # 1C. Chart II balanced semiprime h = p1*p2 (M=N=T^3, t=T^11) symmetric (r,s)-Holder floor
    # Bound: M^{1-1/r} N^{1-1/s} (t * E_r(N;t) * E_s(M;t))^{1/(2rs)}
    # Under optimal conjectural E_r(N;t) = max(N^r, N^{2r}/t):
    print("[1C] Chart II balanced semiprime h=p1*p2 symmetric (r,s)-Holder (need < 5):")
    best_int = None
    for r in range(1, 8):
        for s in range(1, 8):
            Er = max(r * Fraction(3), 2 * r * Fraction(3) - t_exp)
            Es = max(s * Fraction(3), 2 * s * Fraction(3) - t_exp)
            exp = Fraction(3) * (1 - Fraction(1, r)) + Fraction(3) * (1 - Fraction(1, s)) + (t_exp + Er + Es) / (2 * r * s)
            if best_int is None or exp < best_int[0]:
                best_int = (exp, r, s)
            assert exp > Fraction(5), "Must exceed 5"
    # Continuous optimum at r = s = 11/3:
    r_opt = Fraction(11, 3)
    cont_opt = 6 - Fraction(3, 1) / r_opt - Fraction(3, 1) / r_opt + (3 * t_exp) / (2 * r_opt * r_opt)
    assert cont_opt == Fraction(123, 22)
    assert best_int[0] == Fraction(101, 18) and best_int[1:] == (3, 3)
    print(f"  Best integer (r,s)={best_int[1:]}: exp = {best_int[0]} = {float(best_int[0]):.6f} (> 5)")
    print(f"  Continuous optimum r=s=11/3: exp = {cont_opt} = {float(cont_opt):.6f} (deficit {cont_opt - 5} = 13/22)")

    # 1D. Chart I q-vdC on a ~ T^4 shifting by p1 ~ T^kappa (need < 3)
    # Diag: (4 + kappa)/2 < 3 => kappa < 2
    # Off-diag: (4 + (6 - kappa)/2)/2 = 7/2 - kappa/4 < 3 => kappa > 2
    diag_k2 = (A + Fraction(2)) / 2
    off_k2 = (A + (H - Fraction(2)) / 2) / 2
    assert diag_k2 == 3 and off_k2 == 3
    print(f"[1D] Chart I a-shift q-vdC exact zero-overlap at kappa=2: diag={diag_k2}, off={off_k2} (target < 3)")

    # 1E. Chart I joint (a,k) u mod p1 grouping (p1=T^{3-theta}, p2=T^{3+theta})
    # Trivial S(h;n) = T^7, target < T^6.
    # Diag: sqrt(p1 * T^7) = T^5; m=0: sqrt(p1 * T^8) = T^{5.5};
    # Generic off-diag: sqrt(p1 * T^2 * T^{10} * p1^{-1/2}) = T^6 * p1^{1/4} = T^{27/4} at theta=0
    gen_u_exp = (Fraction(3) + Fraction(2) + Fraction(10) - Fraction(3, 2)) / 2
    assert gen_u_exp == Fraction(27, 4)
    print(f"[1E] Chart I joint (a,k) u-grouping at theta=0: diag=5, m=0 -> 11/2, generic={gen_u_exp} (loss 3/4 over 6)")

    # 1F. Chart I prime/rough-h 4th-moment completion bound on general box (alpha, beta, gamma, mu)
    # At general box: H = a+m-b, K = m-a, R0 = H-a = m-b.
    # Diag saving factor inside 4th root: H - K - 2*R0 = (a+m-b) - (m-a) - 2(m-b) = 2a + b - 2m
    # Off-diag saving factor inside 4th root: H/2 - K = (a+m-b)/2 - (m-a) = (3a - b - m)/2
    diag_4th = (2 * A + B - 2 * M) / 4
    off_4th = (3 * A - B - M) / 8
    assert diag_4th == Fraction(-1, 4)
    assert off_4th == Fraction(0)
    print(f"[1F] Chart I 4th-moment completion at (4,5,5,7): diag_delta={diag_4th} (<0, saves 1/4), off_delta={off_4th} (= -(B+M-3A)/8, saves on ENTIRE dense side BM > A^3!)")

    # 1G. Moments S_r at (A,B,C,M,Q) = (4,5,5,7,10), T0 = 2A+M-Q = 5
    T0 = 2 * A + M - Q
    assert T0 == 5
    print("[1G] Moments S_r targets vs true/proved bounds:")
    for r in [2, 3, 4, 5]:
        target_Sr = 12 * r - Q * (r - 1)
        true_rel = Q + r * (A + M - Q)
        true_SI = Q * (2 - r) + r * A + (r - 1) * M
        assert target_Sr == 2 * r + 10
        assert true_rel == 10 + r
        assert true_SI == 13 + r
        # Dot-C3-09 bound: max(true_rel, (A + (M-Q)/2)*(r-2) + (Q+A))
        pt_bound = A + (M - Q) / 2  # 5/2
        assert pt_bound == Fraction(5, 2)
        c309_bound = max(true_rel, Q + A + (r - 2) * pt_bound)
        N_from_SI = (Q * (r - 1) + true_SI) / r
        N_from_c309 = (Q * (r - 1) + c309_bound) / r
        print(f"  r={r}: target={target_Sr}, true_rel={true_rel}, true_SI={true_SI} (N->{N_from_SI}), C3-09_proved={c309_bound} (N->{N_from_c309})")

    # S_4 determinant count A^2 T0^3 and CRT modulus T0 * A^2
    s4_det = 2 * A + 3 * T0
    s4_crt_mod = T0 + 2 * A
    assert s4_det == 23 and s4_crt_mod == 13
    assert s4_det - (s4_crt_mod - M) == 17  # recovers true_SI = 17!
    print(f"  S_4 det count A^2*T0^3 = {s4_det}; CRT mod t12*a3*a4 = {s4_crt_mod}; sparsity {M - s4_crt_mod} -> {s4_det + M - s4_crt_mod}")

    # 1H. All 14 Cauchy-Schwarz splittings of S_HB3 = T^{-3} sum_{r(3), a(4), s(5), b(5)}
    print("[1H] All 14 Cauchy-Schwarz splittings of S_HB3 (prefactor -3, trivial 14, target < 12):")
    vars_hb = [("r", Fraction(3)), ("a", Fraction(4)), ("s", Fraction(5)), ("b", Fraction(5))]
    for mask in range(1, 15):
        out_names = [vars_hb[i][0] for i in range(4) if (mask >> i) & 1]
        in_names = [vars_hb[i][0] for i in range(4) if not ((mask >> i) & 1)]
        V_out = sum(vars_hb[i][1] for i in range(4) if (mask >> i) & 1)
        V_in = sum(vars_hb[i][1] for i in range(4) if not ((mask >> i) & 1))
        # |S|^2 <= T^{-6} * V_out * (V_out * V_in) -> sqrt = -3 + V_out + V_in/2
        diag_N = Fraction(-3) + V_out + V_in / 2
        status = "DIAG>=12 BARRIER" if diag_N >= 12 else "diag<12 (check off-diag)"
        print(f"  out={''.join(out_names):4s} ({V_out:2}) | in={''.join(in_names):4s} ({V_in:2}) -> diag_N = {str(diag_N):5s} [{status}]")

    # 1I. Dot-C3-47 middle-digit localization & unsigned barrier
    # Active frequencies |nu1| <= T^2: total T^10 out of T^12.
    # sum_{|nu1|<=T^2} |U_B|^2 = T^15; sum |V|^2 = a^3*H*K = T^21 => RMS |V| = T^{11/2}, max |V| = T^6.
    loc_ptwise_per_a = -3 * A + Fraction(6) + Fraction(15)  # 9
    loc_rms_per_a = -3 * A + Fraction(11, 2) + Fraction(15)  # 17/2
    assert loc_ptwise_per_a + A == 13
    assert loc_rms_per_a + A == Fraction(25, 2)
    print(f"[1I] Dot-C3-47 localized |nu1|<=T^2: pointwise unsigned={loc_ptwise_per_a + A} (improves 27/2 -> 13); RMS unsigned barrier={loc_rms_per_a + A} (= 12.5 > 12)")

    print("ALL EXACT RATIONAL EXPONENT ASSERTIONS PASSED!")


# ============================================================================
# 2. FINITE-FIELD VERIFICATION OF MELLIN IDENTITY & 4TH-MOMENT CORRELATIONS
# ============================================================================
def K_p(p: int, k: int, N: int, R: int) -> float:
    s = 0.0
    two_pi_over_p = 2.0 * math.pi / p
    for x in range(p):
        denom = (1 + k * x * x) % p
        if denom != 0:
            val = (N * x * pow(denom, -1, p) + R * x) % p
            s += math.cos(two_pi_over_p * val)  # strictly real by x -> -x
    return s / math.sqrt(p)


def check_mellin_and_correlations() -> None:
    sep("2. FINITE-FIELD VERIFICATION: MELLIN IDENTITY, SPECIAL CHI, 4TH MOMENT, CURVE C_p")

    # 2A. Exact Mellin identity across multiple primes + chi=1, chi=chi_2
    for p, N, R in [(31, 3, 5), (53, 7, 11), (71, 4, 9)]:
        assert (N * R * (N + R)) % p != 0
        for g in range(2, p):
            if len({pow(g, i, p) for i in range(p - 1)}) == p - 1:
                break
        dlog = {pow(g, i, p): i for i in range(p - 1)}
        Kvals = {k: K_p(p, k, N, R) for k in range(1, p)}

        # Check chi = 1: sum_{k=1}^{p-1} K_p(k; N, R)
        # Note: x=0 gives (p-1)/sqrt(p)! Wait: check exact formula!
        # For x=0: sum_{k=1}^{p-1} 1 = p-1.
        # For x!=0: z = 1+kx^2 runs over F_p \ {0, 1}, so sum_{z!=0,1} e_p(Nx/z) = -1 - e_p(Nx).
        # Summing e_p(Rx)*(-1 - e_p(Nx)) over x!=0 gives: -(-1) - (-1) = +2 (when R != 0 and N+R != 0)!
        # Total = ((p-1) + 2) / sqrt(p) = (p + 1) / sqrt(p)!!
        sum_chi0 = sum(Kvals.values())
        expected_chi0 = (p + 1) / math.sqrt(p)
        err_chi0 = abs(sum_chi0 - expected_chi0)
        assert err_chi0 < 1e-12, f"chi=1 mismatch: {sum_chi0} vs {expected_chi0}"

        # Check chi^2 != 1:
        max_err = 0.0
        max_H = 0.0
        xi = ((N + R) * pow(R, -1, p)) % p
        for e in range(1, p - 1):
            if (2 * e) % (p - 1) == 0:
                continue
            def chi(x: int, exp: int = e) -> complex:
                x %= p
                if x == 0:
                    return 0j
                return cmath.exp(2j * math.pi * ((exp * dlog[x]) % (p - 1)) / (p - 1))
            lhs = sum(Kvals[k] * chi(k, -e) for k in range(1, p))
            tau_m2 = sum(chi(x, -2 * e) * cmath.exp(2j * math.pi * x / p) for x in range(1, p))
            H_val = chi(-1, e) / tau_m2 * sum(chi(b, -2 * e) * chi(b + 1, e) * chi(b + xi, -e) for b in range(p))
            rhs = math.sqrt(p) * chi(R, -2 * e) * H_val
            max_err = max(max_err, abs(lhs - rhs))
            max_H = max(max_H, abs(H_val))
        assert max_err < 1e-11
        assert max_H <= 2.0 + 1e-12  # Weil bound |H_p(chi; xi)| <= 2!
        print(f"  p={p}, (N,R)=({N},{R}): chi=1 err={err_chi0:.2e} (exact (p+1)/sqrt(p)), chi^2!=1 max_err={max_err:.2e}, max|H_p|={max_H:.4f} <= 2")

    # 2B. Check 4th-moment complete sum Sigma_p(r1,r2,r3,r4) scaling across p = 47, 101, 151
    for p in [47, 101, 151]:
        N = 1
        Ktab = {}
        # Include positive AND negative r to test r1 = -r2 as well!
        for r in [1, 2, 3, 4, 5, 6, 7, -1, -2, -3]:
            r_mod = r % p
            if (N * r_mod * (r_mod - N) * (N + 8 * r_mod)) % p != 0:
                Ktab[r] = [K_p(p, k, -N, r_mod) for k in range(p)]
        rs = sorted(Ktab.keys())
        max_offdiag_norm = 0.0
        max_offdiag_tup = None
        max_opp_norm = 0.0
        min_diag_norm = 1e9
        for i, r1 in enumerate(rs):
            for j in range(i, len(rs)):
                r2 = rs[j]
                for a_idx in range(j, len(rs)):
                    r3 = rs[a_idx]
                    for b_idx in range(a_idx, len(rs)):
                        r4 = rs[b_idx]
                        val = sum(Ktab[r1][k] * Ktab[r2][k] * Ktab[r3][k] * Ktab[r4][k] for k in range(p))
                        is_paired = (r1 == r2 and r3 == r4)
                        if is_paired:
                            min_diag_norm = min(min_diag_norm, abs(val) / p)
                        else:
                            norm = abs(val) / math.sqrt(p)
                            if norm > max_offdiag_norm:
                                max_offdiag_norm = norm
                                max_offdiag_tup = (r1, r2, r3, r4)
                            if (r1 == -r4 and r2 == -r3) or (r1 == -r2 and r3 == -r4):
                                max_opp_norm = max(max_opp_norm, norm)
        print(f"  4th-moment Sigma_p at p={p:3d} ({len(rs)} r's incl negatives): min_diag/p={min_diag_norm:.3f}, max_nonpaired/sqrt(p)={max_offdiag_norm:.3f} at {max_offdiag_tup}, max(opp-pairs)/sqrt(p)={max_opp_norm:.3f}")

    # 2C. Check genus-1 curve correlation C_p(k1, m1; k2, m2) for k1 != k2 mod p
    p = 53
    max_curve_norm = 0.0
    for k1, k2 in [(1, 2), (2, 5), (3, 7), (4, 11)]:
        # Build lookup f(x) = x / (1 + k x^2) mod p
        by_u1 = {}
        by_u2 = {}
        for x in range(p):
            d1 = (1 + k1 * x * x) % p
            if d1 != 0:
                u1 = (x * pow(d1, -1, p)) % p
                by_u1.setdefault(u1, []).append(x)
            d2 = (1 + k2 * x * x) % p
            if d2 != 0:
                u2 = (x * pow(d2, -1, p)) % p
                by_u2.setdefault(u2, []).append(x)
        pts = []
        for u, xs in by_u1.items():
            for y in by_u2.get(u, []):
                for x in xs:
                    pts.append((x, y))
        for m1 in [1, 2, 5]:
            for m2 in [1, 3, 7]:
                s = sum(cmath.exp(2j * math.pi * ((m1 * x - m2 * y) % p) / p) for x, y in pts)
                norm = abs(s) / math.sqrt(p)
                if norm > max_curve_norm:
                    max_curve_norm = norm
    print(f"  Genus-1 curve correlation C_p at p={p}: max |sum e_p(m1 x - m2 y)| / sqrt(p) = {max_curve_norm:.3f}")


# ============================================================================
# 3. FINITE CHECK OF DOT-C3-47 MIDDLE-DIGIT LOCALIZATION & EXACT S_2 PAIR IDS
# ============================================================================
def check_c347_and_s2_identities() -> None:
    sep("3. FINITE CHECK: DOT-C3-47 LOCALIZATION & FULL-KORSELT S_2 / S_4 IDENTITIES")

    # 3A. Exact algebra of phi_a(h0 + a*v, k) mod a^3 for BOTH odd and even a!
    for a in [5, 7, 11, 15, 21]:
        mod = a ** 3
        inv2 = pow(2, -1, mod)
        for h0 in range(a):
            for v in range(3):
                for k in range(3):
                    h = h0 + a * v
                    lhs = (h + a * inv2 * h * h - a * a * k * h) % mod
                    rhs = (h0 + a * inv2 * h0 * h0 + a * v * (1 + a * h0) - a * a * k * h0) % mod
                    assert lhs == rhs
    for a in [4, 6, 10, 14, 18]:
        mod = a ** 3
        half = a // 2
        for h0 in range(a):
            for v in range(4):
                for k in range(3):
                    h = h0 + a * v
                    lhs = (h + half * h * h - a * a * k * h) % mod
                    rhs = (h0 + half * h0 * h0 + a * v * (1 + a * h0) + (mod // 2) * v - a * a * k * h0) % mod
                    assert lhs == rhs
    print("  Dot-C3-47/51 exact phi_a(h0 + av, k) mod a^3 expansion verified for odd a in {5,7,11,15,21} and even a in {4,6,10,14,18}!")

    # 3B. Verify numerical rapid decay of smooth V(nu) outside strip for BOTH odd a=31 and even a=30 (odd nu0 shifts by a/2!)
    for a, nu0_test in [(31, 7), (30, 7), (30, 8)]:
        mod = a ** 3
        half = (a // 2) if (a % 2 == 0) else (a * pow(2, -1, mod))
        V_len = 6
        K_len = 10
        w_v = [math.sin(math.pi * (v + 0.5) / V_len) ** 2 for v in range(V_len)]
        w_k = [math.sin(math.pi * (k + 0.5) / K_len) ** 2 for k in range(K_len)]
        center = (a // 2) if (a % 2 == 0 and nu0_test % 2 == 1) else 0

        def eval_V(nu0: int, nu1: int, nu2: int) -> complex:
            nu = (nu0 + a * nu1 + a * a * nu2) % mod
            total = 0j
            for h0 in range(a):
                ksum = sum(w_k[k] * cmath.exp(-2j * math.pi * ((nu0 * h0 * k) % a) / a) for k in range(K_len))
                # v-phase: nu * (a*(1+a*h0) + (a^3/2 if even)) * v / a^3
                v_coeff_mod_a2 = (nu * (1 + a * h0)) % (a * a)
                if a % 2 == 0 and (nu % 2 == 1):
                    v_coeff_mod_a2 = (v_coeff_mod_a2 + (a * a) // 2) % (a * a)
                vsum = sum(w_v[v] * cmath.exp(2j * math.pi * ((v_coeff_mod_a2 * v) % (a * a)) / (a * a)) for v in range(V_len))
                base = (nu * (h0 + half * h0 * h0)) % mod
                total += cmath.exp(2j * math.pi * base / mod) * ksum * vsum
            return total

        in_strip_max = 0.0
        out_strip_max = 0.0
        for nu1 in range(a):
            val = abs(eval_V(nu0_test, nu1, 3))
            dist = min((nu1 - center) % a, (center - nu1) % a)
            if dist <= 9:
                in_strip_max = max(in_strip_max, val)
            else:
                out_strip_max = max(out_strip_max, val)
        print(f"  Smooth V(nu) localization (a={a}, nu0={nu0_test}, center={center}): max|V| in dist<=9 is {in_strip_max:.2f}, outside is {out_strip_max:.4f} (ratio {in_strip_max/max(out_strip_max,1e-12):.1f}x)")

    # 3C. Verify exact S_2^full pair identities & S_4 Plucker/CRT identities on concrete solutions!
    # Find actual full Korselt pairs sharing (b, c)
    checked_pairs = 0
    for b in range(3, 45):
        for c in range(b + 1, 60):
            if math.gcd(b, c) != 1:
                continue
            q = b * c
            s = b + c
            sols = []
            for a in range(2, b):
                if math.gcd(a, q) != 1:
                    continue
                Q = q + a * s
                for k in range(1, 60):
                    t = 1 + k * a * a
                    num = t * s + a
                    if num % Q == 0:
                        h = num // Q
                        m = a * k - h
                        if m > 0:
                            sols.append((a, k, h, m, t))
            for i in range(len(sols)):
                for j in range(i + 1, len(sols)):
                    a1, k1, h1, m1, t1 = sols[i]
                    a2, k2, h2, m2, t2 = sols[j]
                    if a1 == a2:
                        continue
                    num12 = a1 * a2 * (m2 - m1) + a1 - a2
                    assert num12 % q == 0
                    t12 = num12 // q
                    assert t12 != 0
                    # Identity 1: t12 * s = h2 * a1 - h1 * a2
                    assert t12 * s == h2 * a1 - h1 * a2
                    # Identity 2: t12 = h1 * t2 - h2 * t1 + (a1 - a2) * h1 * h2
                    assert t12 == h1 * t2 - h2 * t1 + (a1 - a2) * h1 * h2
                    # Identity 3: Hyperbolic factorization
                    assert (t1 - (a1 - a2) * h1) * (t2 + (a1 - a2) * h2) == t1 * t2 - (a1 - a2) * t12
                    checked_pairs += 1
    assert checked_pairs > 20, f"Only {checked_pairs} pairs found"
    print(f"  Exact S_2^full pair identities (t12*s = h2*a1-h1*a2, det, hyperbola) verified on {checked_pairs} distinct off-diagonal full Korselt pairs!")

    # 3D. Verify S_4 Plucker + combined CRT congruence mod (t12 * a3 * a4) on concrete relaxed 4-tuples
    checked_quads = 0
    for q in [101, 151, 211]:
        # find all (a, m) with a in [2..25], m = (-inv(a)) mod q
        pts = [(a, (-pow(a, -1, q)) % q) for a in range(2, 20)]
        # pick quadruples
        for idx in range(0, 10):
            (a1, m1), (a2, m2), (a3, m3), (a4, m4) = pts[idx], pts[idx + 1], pts[idx + 2], pts[idx + 3]
            def get_t(ai, mi, aj, mj):
                num = ai * aj * (mj - mi) + ai - aj
                assert num % q == 0
                return num // q
            t12 = get_t(a1, m1, a2, m2)
            t13 = get_t(a1, m1, a3, m3)
            t14 = get_t(a1, m1, a4, m4)
            t23 = get_t(a2, m2, a3, m3)
            t24 = get_t(a2, m2, a4, m4)
            t34 = get_t(a3, m3, a4, m4)
            # Plucker / triple linear identities
            assert a3 * t12 + a1 * t23 - a2 * t13 == 0
            assert a4 * t12 + a1 * t24 - a2 * t14 == 0
            assert a4 * t13 + a1 * t34 - a3 * t14 == 0
            assert a4 * t23 + a2 * t34 - a3 * t24 == 0
            # Combined CRT congruences for d2 = m2 - m1
            d2, d3, d4 = m2 - m1, m3 - m1, m4 - m1
            l123 = t12 + t23 - t13
            l124 = t12 + t24 - t14
            assert a2 * t13 * d2 - a3 * t12 * d3 == l123
            assert a2 * t14 * d2 - a4 * t12 * d4 == l124
            # Check mod t12 consistency: (a1*a2*d2 + a1 - a2) == 0 mod t12
            assert (a1 * a2 * d2 + a1 - a2) % abs(t12) == 0
            # Check mod a3 and mod a4:
            assert (a2 * t13 * d2 - l123) % a3 == 0
            assert (a2 * t14 * d2 - l124) % a4 == 0
            checked_quads += 1
    assert checked_quads == 30
    print(f"  Exact S_4 Plucker + triple CRT congruences mod (t12, a3, a4) verified on {checked_quads} quadruples!")


if __name__ == "__main__":
    check_exact_exponents()
    check_mellin_and_correlations()
    check_c347_and_s2_identities()
    print("\nALL CHECKS COMPLETED SUCCESSFULLY.")
