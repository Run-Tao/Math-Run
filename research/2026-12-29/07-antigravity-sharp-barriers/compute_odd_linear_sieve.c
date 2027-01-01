/*
 * Round 07 Numerical Quadrature Verification (ANSI C99, gcc -O3 -Wall -Wextra -lm).
 *
 * Computes high-precision dual-resolution quadrature for all three Route B sieve theorems:
 * 1. Theorem 2.2: Order-1 Pure Odd-Parity Linear Richert Sieve (ZERO switching, ZERO
 *    unsigned A input, single-prime S(B_p, N^U) only), breaking s = 2 (theta = 2/3)
 *    down to s = 1.60956 (theta = 0.53652), plus rational V = 1/2, U = 11/100 witnesses
 *    and convex power-law comparison p in [1.0, 2.0].
 * 2. Theorem 2.3: All-Order Odd von Mangoldt Sieve exact Buchstab-Dickman (omega, rho)
 *    evaluation LB(theta, U) and convergence to the exact closed-form universal scaling
 *    law Phi(c) (Phi(0) = -2 e^-gamma, root c* = 0.317844435, Phi(1) = +2 e^-gamma,
 *    Phi(c) -> 2 as c -> inf).
 * 3. Theorem 2.4: Strict 2-Well-Factorable BV_lambda^{wf}(theta_lambda) thresholds
 *    (using A^- ONLY on S(A^-, N^U) and S(A^-_p, N^U) for p <= N^{theta_lambda/2}, and
 *    purely unconditional unsigned A on p > N^{theta_lambda/2}), self-auditing and
 *    refining Round 06 PR #1.
 */
#include <stdio.h>
#include <math.h>

#define MAX_TABLE 120000
static double F_tab[MAX_TABLE + 1], f_tab[MAX_TABLE + 1];
static double om_tab[MAX_TABLE + 1], rho_tab[MAX_TABLE + 1], rhop_tab[MAX_TABLE + 1];
static double DS_CUR = 0.00025;
static int N_CUR = 120000; /* covers s up to 30.0 */
static double EG;

void init_tables(double ds, int nmax) {
    DS_CUR = ds;
    N_CUR = nmax;
    EG = exp(0.57721566490153286060651209);
    int step1 = (int)(1.0 / ds + 0.5);
    int step2 = (int)(2.0 / ds + 0.5);

    /* Linear sieve functions F(s), f(s) */
    for (int i = 1; i <= step2; i++) {
        double s = i * ds;
        F_tab[i] = 2.0 * EG / s;
        f_tab[i] = 0.0;
    }
    for (int i = step2 + 1; i <= nmax; i++) {
        double s = i * ds, sp = (i - 1) * ds;
        int j1 = i - step1, j0 = j1 - 1;
        F_tab[i] = (sp * F_tab[i - 1] + 0.5 * ds * (f_tab[j0] + f_tab[j1])) / s;
        f_tab[i] = (sp * f_tab[i - 1] + 0.5 * ds * (F_tab[j0] + F_tab[j1])) / s;
    }

    /* Buchstab omega(v): 0 on [0,1), 1/v on [1,2], (v omega(v))' = omega(v-1) for v > 2 */
    for (int i = 0; i < step1; i++) om_tab[i] = 0.0;
    for (int i = step1; i <= step2; i++) om_tab[i] = 1.0 / (i * ds);
    for (int i = step2 + 1; i <= nmax; i++) {
        double v = i * ds, vp = (i - 1) * ds;
        int j1 = i - step1, j0 = j1 - 1;
        om_tab[i] = (vp * om_tab[i - 1] + 0.5 * ds * (om_tab[j0] + om_tab[j1])) / v;
    }

    /* Dickman rho(v): 1 on [0,1], rho'(v) = -rho(v-1)/v for v > 1 */
    for (int i = 0; i <= step1; i++) {
        rho_tab[i] = 1.0;
        rhop_tab[i] = 0.0;
    }
    for (int i = step1 + 1; i <= nmax; i++) {
        double v = i * ds;
        int j1 = i - step1;
        double rp_prev = (i - 1 > step1) ? (-rho_tab[j1 - 1] / ((i - 1) * ds)) : -1.0;
        double rp_cur = -rho_tab[j1] / v;
        rho_tab[i] = rho_tab[i - 1] + 0.5 * ds * (rp_prev + rp_cur);
        rhop_tab[i] = rp_cur;
    }
}

static inline double get_tab(const double *tab, double s, double lim_val) {
    if (s <= 0.0) return 0.0;
    double x = s / DS_CUR;
    int i = (int)x;
    if (i >= N_CUR) return lim_val;
    double frac = x - i;
    return tab[i] * (1.0 - frac) + tab[i + 1] * frac;
}

static inline double get_F(double s) {
    if (s <= 1e-12) return 1e9;
    if (s <= 2.0) return 2.0 * EG / s;
    return get_tab(F_tab, s, 1.0);
}

static inline double get_f(double s) {
    if (s <= 2.0) return 0.0;
    return get_tab(f_tab, s, 1.0);
}

/* Theorem 2.2: Pure odd-parity convex power-law weight rho(t) = C * ((V - t)_+)^p */
double eval_pure_odd_power(double theta, double U, double V, double p, int M,
                           double *oT1, double *oT2, double *oC) {
    if (theta / U <= 2.0005 || V <= 1.0 / 3.0 + 1e-6 || V > theta + 1e-12) return -1e9;
    double c1 = 1.0 / (3.0 * pow(V - 1.0 / 3.0, p));
    double c2 = 1.0 / (2.0 * pow(0.5 * (3.0 * V - 1.0), p));
    double c3 = (2.0 * V + U < 1.0) ? (1.0 / pow(3.0 * V - 1.0, p)) : 0.0;
    double C = c1;
    if (c2 > C) C = c2;
    if (c3 > C) C = c3;
    double T1 = get_f(theta / U) / (EG * U);
    double dt = (V - U) / M, T2 = 0.0;
    for (int i = 0; i < M; i++) {
        double t = U + (i + 0.5) * dt;
        double r = C * pow(V - t, p);
        double u = (theta - t) / U;
        double term = (u <= 2.0) ? (r * 2.0 / ((theta - t) * t)) : (r * get_F(u) / (EG * U * t));
        T2 += term * dt;
    }
    if (oT1) *oT1 = T1;
    if (oT2) *oT2 = T2;
    if (oC) *oC = C;
    return T1 - T2;
}

double find_power_threshold(double p, int fixed_V_half, double *oU, double *oV) {
    double lo = 0.45, hi = 0.62;
    double bU = 0.11, bV = 0.50;
    for (int bs = 0; bs < 26; bs++) {
        double mid = 0.5 * (lo + hi);
        double best = -1e9;
        for (int ui = 70; ui <= 160; ui += 2) {
            double U = ui * 0.001;
            if (mid / U <= 2.02) continue;
            if (fixed_V_half) {
                double v = eval_pure_odd_power(mid, U, 0.50, p, 400, NULL, NULL, NULL);
                if (v > best) { best = v; bU = U; bV = 0.50; }
            } else {
                for (int vi = 1; vi <= 40; vi++) {
                    double V = 1.0 / 3.0 + vi * (mid - 1.0 / 3.0) / 40.0;
                    double v = eval_pure_odd_power(mid, U, V, p, 300, NULL, NULL, NULL);
                    if (v > best) { best = v; bU = U; bV = V; }
                }
            }
        }
        if (best > 0.0) hi = mid; else lo = mid;
    }
    *oU = bU;
    *oV = bV;
    return hi;
}

/* Theorem 2.3: Exact Buchstab-Dickman evaluation of All-Order Odd von Mangoldt Sieve LB(theta, U) */
double eval_all_order_odd_vm(double theta, double U, int M) {
    double L = 0.5 / U;
    double dv = (L - 1.0) / M;
    int lim = (int)(L / DS_CUR);
    if (lim > N_CUR) lim = N_CUR;
    double int_r = 0.0;
    for (int i = 0; i < lim; i++) {
        int_r += 0.5 * (rho_tab[i] + rho_tab[i + 1]) * DS_CUR;
    }
    double S_ex = (2.0 / EG) * int_r;
    double err = (1.0 - get_f(theta / U)) / (EG * U);
    for (int k = 0; k < M; k++) {
        double v = 1.0 + (k + 0.5) * dv;
        double u = theta / U - v;
        double om = get_tab(om_tab, v, 1.0 / EG);
        double rp = get_tab(rhop_tab, v, 0.0);
        double term;
        if (u <= 2.0) {
            double F_part = 2.0 * (1.0 - v / L) / (theta - v * U);
            double one_part = (1.0 - v / L) / (EG * U);
            term = 0.5 * om * F_part + 0.5 * rp * (F_part - 2.0 * one_part);
        } else {
            double Fv = get_F(u), fv = get_f(u);
            double w_scale = (1.0 - v / L) / (EG * U);
            term = w_scale * (0.5 * om * (Fv - fv) + 0.5 * rp * (Fv + fv - 2.0));
        }
        err += term * dv;
    }
    return S_ex - err;
}

/* Exact closed-form universal scaling function Phi(c) */
double exact_Phi(double c) {
    if (c <= 0.0) return -2.0 / EG;
    if (c <= 1.0) return (2.0 / EG) * (2.0 * c - 1.0 - c * log(c));
    double lim = c - 1.0;
    int nstep = (int)(lim / DS_CUR);
    if (nstep > N_CUR) nstep = N_CUR;
    double int_r = 0.0;
    for (int i = 0; i < nstep; i++) {
        int_r += 0.5 * (rho_tab[i] + rho_tab[i + 1]) * DS_CUR;
    }
    double rem = lim - nstep * DS_CUR;
    if (rem > 0.0 && nstep < N_CUR) {
        int_r += rem * 0.5 * (rho_tab[nstep] + get_tab(rho_tab, lim, 0.0));
    }
    double rc = get_tab(rho_tab, c, 0.0);
    return (2.0 / EG) * (int_r + c * rc);
}

/* Exact analytic inner integral of 1/(t2*(1-t1-t2)) over [a, b], splitting at t2=V and t3=V */
static double p3_inner_exact(double t1, double V, double step_w) {
    double a0 = t1, b0 = 0.5 * (1.0 - t1);
    if (b0 <= a0 + 1e-15) return 0.0;
    double pts[4];
    int n = 0;
    pts[n++] = a0;
    if (V > a0 + 1e-14 && V < b0 - 1e-14) pts[n++] = V;
    double c2 = 1.0 - t1 - V;
    if (c2 > a0 + 1e-14 && c2 < b0 - 1e-14) pts[n++] = c2;
    pts[n++] = b0;
    /* Bubble sort up to 4 elements */
    for (int i = 0; i < n; i++) {
        for (int j = i + 1; j < n; j++) {
            if (pts[j] < pts[i]) { double tmp = pts[i]; pts[i] = pts[j]; pts[j] = tmp; }
        }
    }
    double acc = 0.0;
    for (int r = 0; r + 1 < n; r++) {
        double x0 = pts[r], x1 = pts[r + 1];
        if (x1 <= x0 + 1e-15) continue;
        double tm = 0.5 * (x0 + x1);
        double t3m = 1.0 - t1 - tm;
        int cnt = (t1 < V ? 1 : 0) + (tm < V ? 1 : 0) + (t3m < V ? 1 : 0);
        double w = 1.0 - step_w * cnt;
        if (w > 0.0) {
            acc += w * log((x1 * (1.0 - t1 - x0)) / (x0 * (1.0 - t1 - x1))) / (1.0 - t1);
        }
    }
    return acc;
}

double p3_residual_step(double U, double V, double step_w, int Nq) {
    if (U >= 1.0 / 3.0) return 0.0;
    double bpts[4];
    int nb = 0;
    bpts[nb++] = U;
    if (V > U + 1e-14 && V < 1.0 / 3.0 - 1e-14) bpts[nb++] = V;
    double c1 = 1.0 - 2.0 * V;
    if (c1 > U + 1e-14 && c1 < 1.0 / 3.0 - 1e-14) bpts[nb++] = c1;
    bpts[nb++] = 1.0 / 3.0;
    for (int i = 0; i < nb; i++) {
        for (int j = i + 1; j < nb; j++) {
            if (bpts[j] < bpts[i]) { double tmp = bpts[i]; bpts[i] = bpts[j]; bpts[j] = tmp; }
        }
    }
    double total = 0.0;
    for (int s = 0; s + 1 < nb; s++) {
        double lo = bpts[s], hi = bpts[s + 1];
        if (hi <= lo + 1e-15) continue;
        double dt1 = (hi - lo) / Nq;
        for (int i = 0; i < Nq; i++) {
            double t1 = lo + (i + 0.5) * dt1;
            total += p3_inner_exact(t1, V, step_w) / t1 * dt1;
        }
    }
    return total;
}

double eval_strict_2wf(double th_lam, double th_1, double th_sw, double U, double V,
                       int use_lin, int M, int Nq) {
    if (th_lam / U <= 2.001 || V <= U + 1e-6) return -1e9;
    if (!use_lin && 4.0 * V <= 1.0 + 1e-9) return -1e9;
    if (use_lin && 3.0 * V <= 1.0 + 1e-9) return -1e9;
    if (V >= th_1 - 1e-6 && V > 0.5 * th_lam) return -1e9;

    double T1 = get_f(th_lam / U) / (EG * U);
    double t_split = 0.5 * th_lam;
    double T2 = 0.0;
    /* Part A: [U, min(V, th_lam/2)] (strictly 2-well-factorable on A^-) */
    double hiA = (V < t_split) ? V : t_split;
    if (hiA > U + 1e-14) {
        double dtA = (hiA - U) / M;
        for (int i = 0; i < M; i++) {
            double t = U + (i + 0.5) * dtA;
            double rho = use_lin ? ((V - t) / (3.0 * V - 1.0)) : 0.5;
            double b1 = get_F((th_lam - t) / U);
            double b2 = (th_1 - t > 1e-6) ? (2.0 * get_F((th_1 - t) / U)) : 1e9;
            double ub = (b1 < b2) ? b1 : b2;
            T2 += rho * ub / (EG * U * t) * dtA;
        }
    }
    /* Part B: [max(U, th_lam/2), V] (purely unconditional unsigned A: S(A^-_p, N^U) <= 2 S(A_p, N^U)) */
    double loB = (U > t_split) ? U : t_split;
    if (V > loB + 1e-14) {
        double dtB = (V - loB) / M;
        for (int i = 0; i < M; i++) {
            double t = loB + (i + 0.5) * dtB;
            double rho = use_lin ? ((V - t) / (3.0 * V - 1.0)) : 0.5;
            double ub = 2.0 * get_F((th_1 - t) / U);
            T2 += rho * ub / (EG * U * t) * dtB;
        }
    }
    if (use_lin) return T1 - T2;
    double T3 = (4.0 / th_sw) * p3_residual_step(U, V, 0.5, Nq);
    return T1 - T2 - T3;
}

double find_strict_2wf_threshold(double th_1, double th_sw, int use_lin,
                                 double *oU, double *oV) {
    double lo = 0.52, hi = 0.68;
    double bU = 0.12, bV = 0.35;
    for (int bs = 0; bs < 24; bs++) {
        double mid = 0.5 * (lo + hi);
        double best = -1e9;
        int u_lo = use_lin ? 85 : 90, u_hi = use_lin ? 175 : 210;
        int v_lo = use_lin ? 340 : 255;
        int v_hi = (int)(fmin(th_1 - 0.005, use_lin ? 0.56 : 0.48) * 1000.0);
        for (int ui = u_lo; ui <= u_hi; ui += 5) {
            double U = ui * 0.001;
            if (mid / U <= 2.03) continue;
            for (int vi = v_lo; vi <= v_hi; vi += 5) {
                double V = vi * 0.001;
                double v = eval_strict_2wf(mid, th_1, th_sw, U, V, use_lin, 400, 100);
                if (v > best) { best = v; bU = U; bV = V; }
            }
        }
        if (best > 0.0) hi = mid; else lo = mid;
    }
    *oU = bU;
    *oV = bV;
    return hi;
}

double find_raw_zero_T2_threshold(double th_sw, double *oU) {
    double best_th = 1.0, best_U = 0.25;
    for (int ui = 200; ui <= 332; ui++) {
        double U = ui * 0.001;
        double T3 = (4.0 / th_sw) * p3_residual_step(U, 0.0, 0.0, 400);
        double lo = 2.0 * U, hi = 0.70;
        for (int it = 0; it < 36; it++) {
            double mid = 0.5 * (lo + hi);
            if (get_f(mid / U) / (EG * U) > T3) hi = mid; else lo = mid;
        }
        if (hi < best_th) { best_th = hi; best_U = U; }
    }
    *oU = best_U;
    return best_th;
}

int main() {
    init_tables(0.00025, 120000);

    double opt_U = 0.0, opt_V = 0.0;
    double th_opt = find_power_threshold(1.0, 0, &opt_U, &opt_V);
    double half_U = 0.0, half_V = 0.0;
    double th_half = find_power_threshold(1.0, 1, &half_U, &half_V);

    double test_thetas[] = {0.537, 0.540, 0.550, 0.560, 0.580, 0.600, 0.6666667};
    int nt = (int)(sizeof(test_thetas) / sizeof(test_thetas[0]));

    /* Solve exact zero-crossing c* of 2c - 1 - c log c = 0 */
    double clo = 0.2, chi = 0.5;
    for (int it = 0; it < 60; it++) {
        double cm = 0.5 * (clo + chi);
        if (2.0 * cm - 1.0 - cm * log(cm) > 0.0) chi = cm; else clo = cm;
    }
    double c_star = 0.5 * (clo + chi);

    /* Strict 2-well-factorable thresholds (Theorem 2.4) */
    double u_raw_bv, u_raw_li;
    double th_raw_bv = find_raw_zero_T2_threshold(0.50, &u_raw_bv);
    double th_raw_li = find_raw_zero_T2_threshold(0.5969, &u_raw_li);
    double u_bv_sw, v_bv_sw, u_li_sw, v_li_sw, u_li_ns, v_li_ns;
    double th_bv_sw = find_strict_2wf_threshold(0.50, 0.50, 0, &u_bv_sw, &v_bv_sw);
    double th_li_sw = find_strict_2wf_threshold(66.0 / 107.0, 0.5969, 0, &u_li_sw, &v_li_sw);
    double th_li_ns = find_strict_2wf_threshold(66.0 / 107.0, 0.5969, 1, &u_li_ns, &v_li_ns);

    printf("{\n");
    printf("  \"ode_step\": 0.00025,\n");
    printf("  \"pure_odd_linear_optimal\": {\n");
    printf("    \"theta_star\": %.6f,\n", th_opt);
    printf("    \"effective_s_3theta\": %.6f,\n", 3.0 * th_opt);
    printf("    \"opt_U\": %.4f,\n", opt_U);
    printf("    \"opt_V\": %.5f\n", opt_V);
    printf("  },\n");
    printf("  \"pure_odd_linear_V_half\": {\n");
    printf("    \"theta_star\": %.6f,\n", th_half);
    printf("    \"effective_s_3theta\": %.6f,\n", 3.0 * th_half);
    printf("    \"opt_U\": %.4f,\n", half_U);
    printf("    \"V\": 0.50000\n");
    printf("  },\n");
    printf("  \"rational_U011_V050_witnesses\": [\n");
    for (int i = 0; i < nt; i++) {
        double th = test_thetas[i];
        double T1 = 0.0, T2 = 0.0, C = 0.0, T1c = 0.0, T2c = 0.0, Cc = 0.0;
        double val_fine = eval_pure_odd_power(th, 0.11, 0.50, 1.0, 4000, &T1, &T2, &C);
        double val_coarse = eval_pure_odd_power(th, 0.11, 0.50, 1.0, 1000, &T1c, &T2c, &Cc);
        printf("    {\"theta\": %.7f, \"s_3theta\": %.5f, \"lb_M4000\": %.6f, \"lb_M1000\": %.6f, "
               "\"quad_diff\": %.2e, \"T1\": %.6f, \"T2\": %.6f}%s\n",
               th, 3.0 * th, val_fine, val_coarse, fabs(val_fine - val_coarse), T1, T2,
               (i + 1 < nt) ? "," : "");
    }
    printf("  ],\n");
    printf("  \"convex_power_law_comparison\": [\n");
    double powers[] = {1.0, 1.25, 1.5, 1.75, 2.0};
    int np = (int)(sizeof(powers) / sizeof(powers[0]));
    for (int i = 0; i < np; i++) {
        double p = powers[i], pU = 0.0, pV = 0.0;
        double pth = find_power_threshold(p, 0, &pU, &pV);
        double T1 = 0.0, T2 = 0.0, C = 0.0;
        double v_p5 = eval_pure_odd_power(pth + 0.005, pU, pV, p, 2000, &T1, &T2, &C);
        printf("    {\"p\": %.2f, \"theta_star\": %.6f, \"s_3theta\": %.5f, \"opt_U\": %.4f, "
               "\"opt_V\": %.5f, \"lb_at_plus_0_005\": %.6f}%s\n",
               p, pth, 3.0 * pth, pU, pV, v_p5, (i + 1 < np) ? "," : "");
    }
    printf("  ],\n");

    printf("  \"all_order_odd_vm_scaling\": {\n");
    printf("    \"exact_Phi_0_minus_2_exp_minus_gamma\": %.9f,\n", -2.0 / EG);
    printf("    \"exact_c_star\": %.9f,\n", c_star);
    printf("    \"exact_Phi_1_plus_2_exp_minus_gamma\": %.9f,\n", 2.0 / EG);
    printf("    \"scaling_witnesses\": [\n");
    double cs[] = {0.0, 0.2, 0.317844435, 0.5, 1.0, 2.0, 4.0};
    int nc = (int)(sizeof(cs) / sizeof(cs[0]));
    for (int i = 0; i < nc; i++) {
        double c = cs[i];
        double U = 0.005;
        double th = 0.5 + c * U;
        double lb_fine = eval_all_order_odd_vm(th, U, 8000);
        double lb_coarse = eval_all_order_odd_vm(th, U, 2000);
        double phi_ex = exact_Phi(c);
        printf("      {\"c\": %.9f, \"U\": %.4f, \"theta\": %.7f, \"LB_M8000\": %.6f, "
               "\"LB_M2000\": %.6f, \"exact_Phi_c\": %.6f, \"abs_diff_vs_Phi\": %.2e}%s\n",
               c, U, th, lb_fine, lb_coarse, phi_ex, fabs(lb_fine - phi_ex),
               (i + 1 < nc) ? "," : "");
    }
    printf("    ]\n");
    printf("  },\n");

    printf("  \"strict_2_well_factorable_audit\": [\n");
    double r1_f = get_f(0.601 / u_raw_bv) / (EG * u_raw_bv) - (4.0 / 0.50) * p3_residual_step(u_raw_bv, 0.0, 0.0, 2000);
    double r1_c = get_f(0.601 / u_raw_bv) / (EG * u_raw_bv) - (4.0 / 0.50) * p3_residual_step(u_raw_bv, 0.0, 0.0, 500);
    double r2_f = get_f(0.585 / u_raw_li) / (EG * u_raw_li) - (4.0 / 0.5969) * p3_residual_step(u_raw_li, 0.0, 0.0, 2000);
    double r2_c = get_f(0.585 / u_raw_li) / (EG * u_raw_li) - (4.0 / 0.5969) * p3_residual_step(u_raw_li, 0.0, 0.0, 500);
    double w1_fine = eval_strict_2wf(0.595, 0.50, 0.50, u_bv_sw, v_bv_sw, 0, 2000, 1000);
    double w1_coarse = eval_strict_2wf(0.595, 0.50, 0.50, u_bv_sw, v_bv_sw, 0, 500, 250);
    double w2_fine = eval_strict_2wf(0.578, 66.0 / 107.0, 0.5969, u_li_sw, v_li_sw, 0, 2000, 1000);
    double w2_coarse = eval_strict_2wf(0.578, 66.0 / 107.0, 0.5969, u_li_sw, v_li_sw, 0, 500, 250);
    double w3_fine = eval_strict_2wf(0.601, 66.0 / 107.0, 0.5969, u_li_ns, v_li_ns, 1, 2000, 200);
    double w3_coarse = eval_strict_2wf(0.601, 66.0 / 107.0, 0.5969, u_li_ns, v_li_ns, 1, 500, 100);
    printf("    {\"regime\": \"raw_zeroT2_BV050_ChenSwitch\", \"theta_star\": %.6f, \"opt_U\": %.3f, \"opt_V\": 0.000, "
           "\"witness_theta\": 0.601, \"lb_fine\": %.6f, \"lb_coarse\": %.6f, \"quad_diff\": %.2e},\n",
           th_raw_bv, u_raw_bv, r1_f, r1_c, fabs(r1_f - r1_c));
    printf("    {\"regime\": \"raw_zeroT2_Lichtman_ChenSwitch\", \"theta_star\": %.6f, \"opt_U\": %.3f, \"opt_V\": 0.000, "
           "\"witness_theta\": 0.585, \"lb_fine\": %.6f, \"lb_coarse\": %.6f, \"quad_diff\": %.2e},\n",
           th_raw_li, u_raw_li, r2_f, r2_c, fabs(r2_f - r2_c));
    printf("    {\"regime\": \"strict_2wf_BV050_ChenSwitch\", \"theta_star\": %.6f, \"opt_U\": %.3f, \"opt_V\": %.3f, "
           "\"witness_theta\": 0.595, \"lb_fine\": %.6f, \"lb_coarse\": %.6f, \"quad_diff\": %.2e},\n",
           th_bv_sw, u_bv_sw, v_bv_sw, w1_fine, w1_coarse, fabs(w1_fine - w1_coarse));
    printf("    {\"regime\": \"strict_2wf_Lichtman_ChenSwitch\", \"theta_star\": %.6f, \"opt_U\": %.3f, \"opt_V\": %.3f, "
           "\"witness_theta\": 0.578, \"lb_fine\": %.6f, \"lb_coarse\": %.6f, \"quad_diff\": %.2e},\n",
           th_li_sw, u_li_sw, v_li_sw, w2_fine, w2_coarse, fabs(w2_fine - w2_coarse));
    printf("    {\"regime\": \"strict_2wf_Lichtman_ZeroSwitch_wlin\", \"theta_star\": %.6f, \"opt_U\": %.3f, \"opt_V\": %.3f, "
           "\"witness_theta\": 0.601, \"lb_fine\": %.6f, \"lb_coarse\": %.6f, \"quad_diff\": %.2e}\n",
           th_li_ns, u_li_ns, v_li_ns, w3_fine, w3_coarse, fabs(w3_fine - w3_coarse));
    printf("  ]\n");
    printf("}\n");
    return 0;
}
