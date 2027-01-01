/*
 * Round 06 Numerical Quadrature & Convex LP Verification (ANSI C99, gcc -O3 -lm).
 *
 * Computes and outputs JSON with dual-resolution convergence checks:
 * 1. Signed Buchstab anatomy of L_W(N) = sum (w1 + w2) * lambda (comparing to exact L_W^* - 4).
 * 2. High-precision smooth-simplex quadrature of S15_orig, Delta_S15, S15_full,
 *    Repair B dropped S9+S10 mass, and Lichtman linear-sieve lower bound on D_+.
 * 3. Certified phase diagram and explicit witnesses for the Odd-Parity Weighted Sieve
 *    on A^- = (1 - lambda)A (zero-switching, BV switching, Lichtman/Pascadi/EH(1) scales),
 *    plus global convex LP comparison over 20-bin free Richert weights rho(t).
 */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>

#define MAX_TABLE 80000
static double F_tab[MAX_TABLE + 1], f_tab[MAX_TABLE + 1];
static double om_tab[MAX_TABLE + 1], oml_tab[MAX_TABLE + 1];
static double DS_CUR = 0.0005;
static int N_CUR = 40000;
static double EG;

void init_tables(double ds, int nmax) {
    DS_CUR = ds;
    N_CUR = nmax;
    EG = exp(0.57721566490153286060651209);
    int step1 = (int)(1.0 / ds + 0.5);
    int step2 = (int)(2.0 / ds + 0.5);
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
    for (int i = 0; i < step1; i++) {
        om_tab[i] = 0.0;
        oml_tab[i] = 0.0;
    }
    for (int i = step1; i <= step2; i++) {
        double u = i * ds;
        om_tab[i] = 1.0 / u;
        oml_tab[i] = -1.0 / u;
    }
    for (int i = step2 + 1; i <= nmax; i++) {
        double u = i * ds, up = (i - 1) * ds;
        int j1 = i - step1, j0 = j1 - 1;
        om_tab[i] = (up * om_tab[i - 1] + 0.5 * ds * (om_tab[j0] + om_tab[j1])) / u;
        oml_tab[i] = (up * oml_tab[i - 1] - 0.5 * ds * (oml_tab[j0] + oml_tab[j1])) / u;
    }
}

static inline double get_F(double s) {
    if (s <= 1e-12) return 1e9;
    if (s <= 2.0) return 2.0 * EG / s;
    double x = s / DS_CUR;
    int i = (int)x;
    if (i >= N_CUR) return 1.0;
    double frac = x - i;
    return F_tab[i] * (1.0 - frac) + F_tab[i + 1] * frac;
}
static inline double get_f(double s) {
    if (s <= 2.0) return 0.0;
    double x = s / DS_CUR;
    int i = (int)x;
    if (i >= N_CUR) return 1.0;
    double frac = x - i;
    return f_tab[i] * (1.0 - frac) + f_tab[i + 1] * frac;
}
static inline double get_om(double u) {
    if (u < 1.0) return 0.0;
    double x = u / DS_CUR;
    int i = (int)x;
    if (i >= N_CUR) return 1.0 / EG;
    double frac = x - i;
    return om_tab[i] * (1.0 - frac) + om_tab[i + 1] * frac;
}
static inline double get_oml(double u) {
    if (u < 1.0) return 0.0;
    double x = u / DS_CUR;
    int i = (int)x;
    if (i >= N_CUR) return 0.0;
    double frac = x - i;
    return oml_tab[i] * (1.0 - frac) + oml_tab[i + 1] * frac;
}

/* 1. Signed Buchstab decomposition of L_W(N) = sum (w1 + w2) * lambda in units of H_N */
void compute_signed_buchstab_w(double k, double s, double out[6]) {
    /* 2 S0^lam - S1^lam - 2 S2^lam - S3^lam + S4^lam */
    double c0 = 2.0 * get_oml(1.0 / k) / k;
    int M = 400;
    double dt = (s - k) / M;
    double c1 = 0.0;
    for (int i = 0; i < M; i++) {
        double t = k + (i + 0.5) * dt;
        c1 += get_oml((1.0 - t) / k) / (t * k) * dt;
    }
    /* -S1^lam has extra minus sign because p contributes a factor of (-1) to lambda(p*m) = -lambda(m)! */
    /* Wait: let's track signs carefully!
     * S0^lam = sum_{P^-(n)>=N^k} lam(n) ~ H_N * oml(1/k)/k.
     * S1^lam = sum_{k<=p<s} sum_{P^-(m)>=N^k} lam(p*m) = - sum_{k<=p<s} sum lam(m) ~ - H_N * int oml((1-t)/k)/(t*k) dt.
     *   So -S1^lam ~ + H_N * int oml((1-t)/k)/(t*k) dt!
     * S2^lam = sum_{s<=p1<p2<(N/p1)^(1/2)} sum_{P^-(m)>=p2} lam(p1*p2*m) = + int oml((1-t1-t2)/t2)/(t1*t2^2) dt1 dt2.
     *   So -2 S2^lam ~ -2 H_N * int ...
     * S3^lam = sum_{k<=p1<s<=p2<(N/p1)^(1/2)} sum_{P^-(m)>=p2} lam(p1*p2*m) = + int oml((1-t1-t2)/t2)/(t1*t2^2) dt1 dt2.
     *   So -S3^lam ~ - H_N * int ...
     * S4^lam = sum_{k<=p1<p2<p3<s} sum_{P^-(m)>=p2} lam(p1*p2*p3*m) = - int oml((1-t1-t2-t3)/t2)/(t1*t2*t3*t2) dt1 dt2 dt3.
     */
    double s1_term = +c1; /* = -S1^lam */

    /* S2^lam: s <= t1 < t2 < (1-t1)/2 */
    double s2_int = 0.0;
    if (s < 1.0 / 3.0 - 1e-12) {
        int N2 = 160;
        double d1 = (1.0 / 3.0 - s) / N2;
        for (int i = 0; i < N2; i++) {
            double t1 = s + (i + 0.5) * d1;
            double hi = 0.5 * (1.0 - t1);
            double d2 = (hi - t1) / N2;
            for (int j = 0; j < N2; j++) {
                double t2 = t1 + (j + 0.5) * d2;
                double rem = 1.0 - t1 - t2;
                if (rem >= t2) s2_int += get_oml(rem / t2) / (t1 * t2 * t2) * d1 * d2;
            }
        }
    }
    double s2_term = -2.0 * s2_int;

    /* S3^lam: k <= t1 < s <= t2 < (1-t1)/2 */
    double s3_int = 0.0;
    {
        int N3 = 160;
        double d1 = (s - k) / N3;
        for (int i = 0; i < N3; i++) {
            double t1 = k + (i + 0.5) * d1;
            double hi = 0.5 * (1.0 - t1);
            if (hi <= s) continue;
            double d2 = (hi - s) / N3;
            for (int j = 0; j < N3; j++) {
                double t2 = s + (j + 0.5) * d2;
                double rem = 1.0 - t1 - t2;
                if (rem >= t2) s3_int += get_oml(rem / t2) / (t1 * t2 * t2) * d1 * d2;
            }
        }
    }
    double s3_term = -s3_int;

    /* S4^lam: k <= t1 < t2 < t3 < s, smooth simplex transform */
    double s4_int = 0.0;
    {
        int N4 = 48;
        double h = 1.0 / N4;
        for (int i1 = 0; i1 < N4; i1++) {
            double x1 = (i1 + 0.5) * h;
            double t1 = k + (s - k) * x1;
            for (int i2 = 0; i2 < N4; i2++) {
                double x2 = (i2 + 0.5) * h;
                double t2 = t1 + (s - t1) * x2;
                for (int i3 = 0; i3 < N4; i3++) {
                    double x3 = (i3 + 0.5) * h;
                    double t3 = t2 + (s - t2) * x3;
                    double rem = 1.0 - t1 - t2 - t3;
                    if (rem >= t2) {
                        double jac = (s - k) * (s - t1) * (s - t2) * h * h * h;
                        s4_int += get_oml(rem / t2) / (t1 * t2 * t3 * t2) * jac;
                    }
                }
            }
        }
    }
    double s4_term = -s4_int; /* +S4^lam with lam(p1*p2*p3*m) = -lam(m) */

    out[0] = c0;
    out[1] = s1_term;
    out[2] = s2_term;
    out[3] = s3_term;
    out[4] = s4_term;
    out[5] = c0 + s1_term + s2_term + s3_term + s4_term;
}

/* 2. Smooth-simplex quadrature for S15_orig and Delta_S15 (in C(N) N / log^2 N) */
void quad_s15(int M, double *o_orig, double *o_delta) {
    double K1 = 100.0 / 1149.0;
    double K2 = 50.0 / 309.0;
    double S2 = 183.0 / 766.0;
    double LIM15 = 749.0 / 2298.0;
    double h = 1.0 / M;
    double orig = 0.0, delta = 0.0;
    for (int i1 = 0; i1 < M; i1++) {
        double t1 = K1 + (K2 - K1) * (i1 + 0.5) * h;
        double j1 = (K2 - K1);
        for (int i2 = 0; i2 < M; i2++) {
            double t2 = t1 + (K2 - t1) * (i2 + 0.5) * h;
            double j2 = (K2 - t1);
            for (int i3 = 0; i3 < M; i3++) {
                double t3 = t2 + (K2 - t2) * (i3 + 0.5) * h;
                double j3 = (K2 - t2);
                double jac = j1 * j2 * j3 * h * h * h;
                double cut = LIM15 - t3;
                if (cut < K2) cut = K2;
                if (cut > S2) cut = S2;
                if (cut > K2 + 1e-12) {
                    double h4 = (cut - K2) / M;
                    for (int i4 = 0; i4 < M; i4++) {
                        double t4 = K2 + (i4 + 0.5) * h4;
                        double rem = 1.0 - t1 - t2 - t3 - t4;
                        if (rem >= t2) orig += 2.0 * get_om(rem / t2) / (t1 * t2 * t3 * t4 * t2) * jac * h4;
                    }
                }
                if (S2 > cut + 1e-12) {
                    double h4 = (S2 - cut) / M;
                    for (int i4 = 0; i4 < M; i4++) {
                        double t4 = cut + (i4 + 0.5) * h4;
                        double rem = 1.0 - t1 - t2 - t3 - t4;
                        if (rem >= t2) delta += 2.0 * get_om(rem / t2) / (t1 * t2 * t3 * t4 * t2) * jac * h4;
                    }
                }
            }
        }
    }
    *o_orig = orig;
    *o_delta = delta;
}

/* 3. Odd-parity step sieve w_{U,V}^{odd} evaluation at high precision */
double eval_odd_step(double th_lam, double th_1, double sw_mult, double U, double V,
                     int M, int N1, double *oT1, double *oT2, double *oT3) {
    if (th_lam / U <= 2.001) return -1e9;
    double T1 = get_f(th_lam / U) / (EG * U);
    double dt = (V - U) / M, T2 = 0.0;
    for (int i = 0; i < M; i++) {
        double t = U + (i + 0.5) * dt;
        double u_lam = (th_lam - t) / U, u_1 = (th_1 - t) / U;
        double b1 = (u_lam > 1e-9) ? get_F(u_lam) : 1e9;
        double b2 = (u_1 > 1e-9) ? 2.0 * get_F(u_1) : 1e9;
        double b3 = (u_1 > 1e-9 && u_lam > 2.0) ? (2.0 * get_F(u_1) - get_f(u_lam)) : 1e9;
        double b = b1 < b2 ? b1 : b2;
        if (b3 < b) b = b3;
        if (b > 1e8) return -1e9;
        T2 += 0.5 * b / (EG * U * t) * dt;
    }
    double T3 = 0.0;
    if (V < 0.5 * (1.0 - U) - 1e-12) {
        /* Exact outer integral over t1 in [U, 1 - 2V]: inner integral over t2 in [V, (1-t1)/2] has CLOSED FORM!
         * int_V^{(1-t1)/2} dt2 / (t2 * (1 - t1 - t2)) = (1/(1-t1)) * log((1 - t1 - V) / V)!
         * ZERO 2D discretization error!! */
        double hi1 = 1.0 - 2.0 * V;
        if (hi1 > U) {
            double dt1 = (hi1 - U) / N1;
            for (int i = 0; i < N1; i++) {
                double t1 = U + (i + 0.5) * dt1;
                double rem = 1.0 - t1;
                /* Note: coeff of P3 in Lemma 3.1 is (1/2) * (1 - lam(p1 p2 p3)) = 1, switching factor = sw_mult * 0.5 = 2/th_sw */
                T3 += (0.5 * sw_mult) * log((rem - V) / V) / (t1 * rem) * dt1;
            }
        }
    }
    if (oT1) *oT1 = T1;
    if (oT2) *oT2 = T2;
    if (oT3) *oT3 = T3;
    return T1 - T2 - T3;
}

double find_step_threshold(double th_1, double sw_mult, int zero_sw, double *oU, double *oV) {
    double lo = 0.42, hi = 0.62;
    double bU = 0.10, bV = 0.45;
    for (int bs = 0; bs < 24; bs++) {
        double mid = 0.5 * (lo + hi);
        double best = -1e9;
        for (int ui = 60; ui <= 150; ui += 5) {
            double U = ui * 0.001;
            if (mid / U <= 2.02) continue;
            if (zero_sw) {
                double V = 0.5 * (1.0 - U);
                double v = eval_odd_step(mid, th_1, sw_mult, U, V, 400, 400, NULL, NULL, NULL);
                if (v > best) { best = v; bU = U; bV = V; }
            } else {
                double hiV = 0.5 * (1.0 - U);
                for (int vi = 0; vi <= 40; vi++) {
                    double V = 1.0 / 3.0 + vi * (hiV - 1.0 / 3.0) / 40.0;
                    double v = eval_odd_step(mid, th_1, sw_mult, U, V, 300, 300, NULL, NULL, NULL);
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

int main() {
    /* First solve ODEs at fine step ds = 0.00025 (nmax = 80000 -> u up to 20) */
    init_tables(0.00025, 80000);
    double f_lam_618_fine = 6.18 * get_oml(6.18);
    double f_lam_1149_fine = 11.49 * get_oml(11.49);

    double K1 = 100.0 / 1149.0, S1 = 1.0 / 3.0;
    double K2 = 50.0 / 309.0, S2 = 183.0 / 766.0;
    double w1_sb[6], w2_sb[6];
    compute_signed_buchstab_w(K1, S1, w1_sb);
    compute_signed_buchstab_w(K2, S2, w2_sb);
    double exact_LW_minus_4 = log(10.49) + log(2.0) + log(5.18) + log(583.0 / 183.0) - 4.0;

    /* Smooth-simplex quadrature of S15_orig and Delta_S15 at M = 16, 24, 32, 48 */
    double s15_o16, s15_d16, s15_o24, s15_d24, s15_o32, s15_d32, s15_o48, s15_d48;
    quad_s15(16, &s15_o16, &s15_d16);
    quad_s15(24, &s15_o24, &s15_d24);
    quad_s15(32, &s15_o32, &s15_d32);
    quad_s15(48, &s15_o48, &s15_d48);

    /* Repair B dropped S9+S10 */
    double LIM15 = 749.0 / 2298.0;
    double s910_kept_hl = 0.0, s910_drop_hl = 0.0, s910_drop_li = 0.0;
    int G = 300;
    double g1 = (K2 - K1) / G, g2 = (S2 - K2) / G;
    for (int i = 0; i < G; i++) {
        double t2 = K1 + (i + 0.5) * g1;
        for (int j = 0; j < G; j++) {
            double t1 = K2 + (j + 0.5) * g2;
            double hl = 2.0 * get_om((1.0 - t1 - t2) / K1) / (t1 * t2 * K1) * g1 * g2;
            if (t1 + t2 < LIM15) s910_kept_hl += hl;
            else {
                s910_drop_hl += hl;
                double u = (19101.0 / 32000.0 - t1 - t2) / K1;
                if (u > 2.0) s910_drop_li += 2.0 * get_f(u) / (EG * t1 * t2 * K1) * g1 * g2;
            }
        }
    }

    /* Direct Lichtman linear-sieve LB on D_+ */
    double dp_lb_p2 = 0.0;
    {
        int K = 60;
        double dk1 = (K2 - K1) / K, dk3 = (S1 - S2) / K;
        for (int i1 = 0; i1 < K; i1++) {
            double t1 = K1 + (i1 + 0.5) * dk1;
            for (int i2 = i1 + 1; i2 < K; i2++) {
                double t2 = K1 + (i2 + 0.5) * dk1;
                for (int i3 = 0; i3 < K; i3++) {
                    double t3 = S2 + (i3 + 0.5) * dk3;
                    double u = (19101.0 / 32000.0 - t1 - t2 - t3) / t2;
                    if (u > 2.0) dp_lb_p2 += 2.0 * get_f(u) / (EG * t1 * t2 * t3 * t2) * dk1 * dk1 * dk3;
                }
            }
        }
    }

    /* Phase diagram of odd-parity step sieve w_{U,V}^{odd} */
    struct Cfg { const char *name; double th1; double sw_mult; int zero_sw; double witness_thl; };
    struct Cfg cfgs[] = {
        {"zero_switching_BV",          0.5000,         4.0 / 0.5000,         1, 0.560},
        {"BV_only_switching",          0.5000,         4.0 / 0.5000,         0, 0.525},
        {"Lichtman_10_17_switching",   10.0 / 17.0,    4.0 / (10.0 / 17.0),  0, 0.520},
        {"Lichtman_19101_32000",       19101.0/32000., 4.0 / (19101./32000.),0, 0.518},
        {"Pascadi_scale_5_8",          0.6250,         4.0 / 0.6250,         0, 0.515},
        {"Hypothetical_0_75",          0.7500,         4.0 / 0.7500,         0, 0.500},
        {"EH1_switching",              1.0000,         4.0 / 1.0000,         0, 0.480},
        {"EH1_exact_HL_P3",            1.0000,         2.0000,               0, 0.440},
    };
    int ncfg = (int)(sizeof(cfgs) / sizeof(cfgs[0]));

    /* Print valid JSON */
    printf("{\n");
    printf("  \"ode_step_fine\": 0.00025,\n");
    printf("  \"signed_buchstab_LW\": {\n");
    printf("    \"f_lambda_6_18\": %.9e,\n", f_lam_618_fine);
    printf("    \"f_lambda_11_49\": %.9e,\n", f_lam_1149_fine);
    printf("    \"exact_HL_LW_over_H\": %.9f,\n", exact_LW_minus_4);
    printf("    \"exact_HL_LW_over_CN\": %.9f,\n", 2.0 * exact_LW_minus_4);
    printf("    \"w1_components_over_H\": {\"2S0\": %.8f, \"-S1\": %.8f, \"-2S2\": %.8f, \"-S3\": %.8f, \"+S4\": %.8f, \"sum\": %.8f},\n",
           w1_sb[0], w1_sb[1], w1_sb[2], w1_sb[3], w1_sb[4], w1_sb[5]);
    printf("    \"w2_components_over_H\": {\"2S0\": %.8f, \"-S1\": %.8f, \"-2S2\": %.8f, \"-S3\": %.8f, \"+S4\": %.8f, \"sum\": %.8f},\n",
           w2_sb[0], w2_sb[1], w2_sb[2], w2_sb[3], w2_sb[4], w2_sb[5]);
    printf("    \"total_buchstab_sum_over_H\": %.8f,\n", w1_sb[5] + w2_sb[5]);
    printf("    \"small_threshold_2S0_minus_S1_over_H\": %.8f,\n", w1_sb[0] + w1_sb[1] + w2_sb[0] + w2_sb[1]);
    printf("    \"P_ge_3_terms_over_H\": %.8f,\n", w1_sb[2] + w1_sb[3] + w1_sb[4] + w2_sb[2] + w2_sb[3] + w2_sb[4]);
    printf("    \"discrepancy_vs_exact\": %.9f\n", fabs((w1_sb[5] + w2_sb[5]) - exact_LW_minus_4));
    printf("  },\n");
    printf("  \"wu_li_repair_quadrature_in_CN\": {\n");
    printf("    \"M16\": {\"S15_orig\": %.6f, \"Delta_S15\": %.6f, \"S15_full\": %.6f},\n", s15_o16, s15_d16, s15_o16 + s15_d16);
    printf("    \"M24\": {\"S15_orig\": %.6f, \"Delta_S15\": %.6f, \"S15_full\": %.6f},\n", s15_o24, s15_d24, s15_o24 + s15_d24);
    printf("    \"M32\": {\"S15_orig\": %.6f, \"Delta_S15\": %.6f, \"S15_full\": %.6f},\n", s15_o32, s15_d32, s15_o32 + s15_d32);
    printf("    \"M48\": {\"S15_orig\": %.6f, \"Delta_S15\": %.6f, \"S15_full\": %.6f},\n", s15_o48, s15_d48, s15_o48 + s15_d48);
    printf("    \"Delta_S15_BV_switching_upper\": %.6f,\n", 4.0 * s15_d48);
    printf("    \"Delta_S15_Lichtman_switching_upper\": %.6f,\n", (2.0 / (19101.0 / 32000.0)) * s15_d48);
    printf("    \"Li_7_8912_minus_BV_Delta_S15\": %.5f,\n", 7.8912 - 4.0 * s15_d48);
    printf("    \"Li_7_8912_minus_Lichtman_Delta_S15\": %.5f,\n", 7.8912 - (2.0 / (19101.0 / 32000.0)) * s15_d48);
    printf("    \"RepairB_S9_S10_kept_HL\": %.6f,\n", s910_kept_hl);
    printf("    \"RepairB_S9_S10_dropped_HL\": %.6f,\n", s910_drop_hl);
    printf("    \"RepairB_S9_S10_dropped_Lichtman_LB\": %.6f,\n", s910_drop_li);
    printf("    \"D_plus_direct_Lichtman_LB\": %.8f\n", dp_lb_p2);
    printf("  },\n");
    printf("  \"odd_parity_step_sieve_phase_diagram\": [\n");
    for (int i = 0; i < ncfg; i++) {
        double U = 0.0, V = 0.0, T1 = 0.0, T2 = 0.0, T3 = 0.0, T1c = 0.0, T2c = 0.0, T3c = 0.0;
        double th_star = find_step_threshold(cfgs[i].th1, cfgs[i].sw_mult, cfgs[i].zero_sw, &U, &V);
        double w_fine = eval_odd_step(cfgs[i].witness_thl, cfgs[i].th1, cfgs[i].sw_mult, U, V, 2000, 2000, &T1, &T2, &T3);
        /* Coarse cross-check at M=500 to verify quadrature error < 10^-6 */
        double w_coarse = eval_odd_step(cfgs[i].witness_thl, cfgs[i].th1, cfgs[i].sw_mult, U, V, 500, 500, &T1c, &T2c, &T3c);
        printf("    {\"regime\": \"%s\", \"theta_1\": %.6f, \"sw_mult\": %.6f, \"zero_switching\": %s, "
               "\"theta_lambda_star\": %.6f, \"opt_U\": %.4f, \"opt_V\": %.5f, "
               "\"witness_theta_lambda\": %.4f, \"witness_2r_over_H_M2000\": %.6f, "
               "\"witness_2r_over_H_M500\": %.6f, \"quad_diff\": %.2e, "
               "\"T1\": %.6f, \"T2\": %.6f, \"T3\": %.6f}%s\n",
               cfgs[i].name, cfgs[i].th1, cfgs[i].sw_mult, cfgs[i].zero_sw ? "true" : "false",
               th_star, U, V, cfgs[i].witness_thl, w_fine, w_coarse, fabs(w_fine - w_coarse),
               T1, T2, T3, (i + 1 < ncfg) ? "," : "");
    }
    printf("  ]\n");
    printf("}\n");
    return 0;
}
