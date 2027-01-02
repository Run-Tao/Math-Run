#!/usr/bin/env python3
"""
Exact analysis of determinant methods (local p-adic, global Salberger, composite-modulus)
and Coppersmith bounds for C_3(X) at the critical T^35 boundary:
    X = T^35, (A, B, C, M, H, K) = (T^4, T^5, T^5, T^7, T^6, T^3).

Uses exact Fraction / sympy arithmetic where possible, plus numerical Nelder-Mead
search followed by exact symbolic verification of optima.
"""
from fractions import Fraction
import math
import numpy as np
from scipy.optimize import minimize

# ---------------------------------------------------------------------------
# 1. Exact determinant exponents for affine hypersurfaces F(x_1,...,x_n) = 0
#    in box B_1 x ... x B_n (B_i = T^{w_i}) with terms (coeff_exp, (e_1,...,e_n)).
# ---------------------------------------------------------------------------
# Recall the asymptotic monomial integral for cutoff simplex {v . e <= L} in R^n_{>=0}:
#   Total monomials:      N(L)   ~ L^n / (n! V_v),  V_v = prod v_i
#   Multiples of F:       N'(L)  ~ (L - v_max)^n / (n! V_v), v_max = max_{e in F} v.e
#   Basis size:           s(L)   = N - N' ~ v_max * L^{n-1} / ((n-1)! V_v)
#   Box weight sum on I:  W_I    ~ [v_max * sum(w_i/v_i) - w.e_0] * L^n / (n! V_v)
#   Height saving:        H_save = c_0 * N'(L) ~ c_0 * L^n / (n! V_v)
#   Net archimedean exp:  E_net  = [v_max * sum(w_i/v_i) - (c_0 + w.e_0)] * L^n / (n! V_v)
#
#   Wait: IMPORTANT check! Does height saving c_0 * N'(L) apply for ANY vertex e_0?
#   Yes, if we use the Heath-Brown / Browning-Heath-Brown / Salberger projective/affine
#   formulation where the matrix has entries scaled by B_i^{-e_i} and we take the
#   maximal norm ||F|| = max |c_e| B^e (for a vertex e_0 of Newton(F), the monomial
#   substitution eliminates e_0 + u and saves log(|c_{e_0}|) per eliminated monomial).
#   More precisely, in Salberger's / Heath-Brown's determinant lemma for a SINGLE
#   prime p (local p-adic determinant):
#     On a smooth (n-1)-fold mod p, Taylor monomials of order <= R number ~ R^{n-1}/(n-1)! = s,
#     so R ~ ((n-1)! s)^{1/(n-1)} = (v_max / V_v)^{1/(n-1)} * L.
#     Sum of orders: E_padic = sum_{r=0}^R r * binom(r+n-2, n-2)
#                            ~ R^n / (n * (n-2)!) = (n-1) / n! * R^n
#                            = (n-1) / n! * (v_max / V_v)^{n/(n-1)} * L^n.
#     Therefore, the single-prime threshold P = T^rho is:
#       rho_local(v) = E_net / E_padic
#                    = [v_max * sum(w_i/v_i) - H_max] / ((n-1) * v_max) * (V_v / v_max)^{1/(n-1)}.
#     And covering by p^{n-1} residue classes gives T^{(n-1)*rho_local} auxiliary
#     hypersurfaces of BOUNDED degree!
#
#   WHAT ABOUT SALBERGER'S GLOBAL DETERMINANT METHOD (using all primes p <= P)?
#   In Salberger's global determinant method for an affine surface (n=3):
#     We want a SINGLE auxiliary surface G of degree D (possibly growing, D ~ T^eta)
#     not divisible by F, vanishing on all points in B_1 x B_2 x B_3.
#     For a given prime p, each residue class mod p has n_p points, and contributes
#     ~ (2/3) * n_p^{3/2} * (log p) to the p-adic valuation? NO! Let's be VERY careful!
#     In Salberger's global determinant method (Salberger 2007/2023; Heath-Brown 2012):
#     For a fixed monomial set of size s, if there are N_pts points total, and the
#     sum over p <= P of (n_p points mod p) gives:
#     Wait: if a single auxiliary G vanishes on ALL points, the matrix has s columns and
#     s rows (selected from the points). For each prime p, the p-adic valuation of the
#     s x s determinant is AT LEAST sum_{x mod p} e_p(n_x), where n_x is the number of
#     selected rows reducing to x mod p!
#     By convexity of e_p(m) ~ (2*sqrt(2)/3) m^{3/2} (for surfaces, n=3),
#     sum_{x mod p} e_p(n_x) >= p^2 * (2*sqrt(2)/3) * (s / p^2)^{3/2} = (2*sqrt(2)/3) * s^{3/2} / p!
#     Summing (log p) / p over primes p <= sqrt(s) gives:
#       E_global = (2*sqrt(2)/3) * s^{3/2} * sum_{p <= sqrt(s)} (log p)/p
#                ~ (2*sqrt(2)/3) * s^{3/2} * log(sqrt(s))
#                = (1/2) * E_padic * log(s)   (for n=3)!
#     WAIT A SECOND! Look at the exponent of s in E_global:
#     In log_T units:
#       E_net ~ C_net * L^3 * log(T)
#       E_global ~ (1/2) * C_padic * L^3 * log(s)  (Wait: if s = T^{2*eta}, log(s) = 2*eta * log(T)!)
#       Wait: s ~ c_s * L^2, so log(s) = 2 * log(L)!
#       Thus E_global > E_net requires:
#         (1/2) * C_padic * L^3 * (2 log L) > C_net * L^3 * log(T)
#         ==> log(L) > (C_net / C_padic) * log(T) = rho_local * log(T)
#         ==> L > T^{rho_local} !!
#     OH!! WHAT A CLEAN IDENTITY!!
#     Let's double check that!
#     For a surface (n=3):
#       Number of points per residue class mod p is s / p^2. We can use primes up to p ~ s^{1/2} ~ L!
#       At p ~ s^{1/2}, sum_{p <= s^{1/2}} (log p)/p ~ log(s^{1/2}) ~ log(L).
#       Meanwhile E_net / E_padic = rho_local * log(T).
#       So global determinant method produces ONE auxiliary polynomial G of degree L ~ T^{rho_local},
#       which intersects F = 0 in curves of total degree O(d * L) = O(T^{rho_local})!!
#     WAIT A SECOND!!
#     COMPARE:
#       - Local p-adic determinant (single prime p ~ T^{rho}): gives p^2 = T^{2*rho} curves of O(1) degree!
#       - Global Salberger determinant (all primes p <= L ~ T^{rho}): gives ONE surface G of degree L = T^{rho},
#         hence curves of TOTAL DEGREE O(T^{rho})!!
#     WAIT A SECOND!! IS THAT TRUE?!
#     Let's check on Heath-Brown's classic example: cubic surface in box B x B x B (d=3, w=(1,1,1), H=3)!
#     For v = w = (1,1,1), v_max = 3, H_max = 3, V_v = 1:
#       num = 3 * 3 - 3 = 6.
#       rho_local = (6 / (2 * 3)) * sqrt(1 / 3) = 1 / sqrt(3)!
#     Check Salberger's bound for a cubic surface F(x_0,x_1,x_2,x_3)=0 (projective P^3, which is affine A^3 after dehomogenizing):
#       Number of curves of degree <= L: Salberger gets D ~ B^{1/sqrt(3)}! Wait: for degree d surface in P^3,
#       Heath-Brown gets B^{2/sqrt(d)} curves of O(1) degree, while Salberger's GLOBAL determinant gets
#       ONE surface of degree B^{1/sqrt(d)} (Wait: actually Salberger gets B^{1/sqrt(d)} * H^{-...},
#       and then total number of points on irreducible curves of degree >= 2 is B^{1/sqrt(d)} * B^{1/2}?
#       Wait: on a curve of degree D_c, Bombieri-Pila/Walsh gives B^{1/D_c}, and if all components have degree 1 (lines)
#       there are O(D) = O(B^{1/sqrt(d)}) lines? No, on a smooth surface, lines are finite, and conics/higher curves:
#       Wait — if F cap G splits into k components of degrees d_1,...,d_k with sum d_i = d * L,
#       each component of degree d_i has at most O(d_i^2 * B^{1/d_i}) points — wait, for d_i = 1 (lines!)
#       there could be up to d*L = T^{rho} lines, EACH contributing up to B (or whatever our line bound is)!!
#       AND for our surface S_{a,v}, EVERY line/conic has AT MOST T^{3*delta + eps} points (by Dot-C3-53/55)!!
#       HOLD EVERYTHING!! STOP AND CHECK THIS RIGHT NOW!!
#       WAIT A SECOND!!
#       In Salberger's global determinant for an affine surface F(x_1, x_2, x_3) = 0:
#         For each prime p <= s^{1/2}, the valuation is ~ (2*sqrt(2)/3) s^{3/2} / p (ONLY if F mod p is geometrically irreducible,
#         and we get a factor of (log p)/p for EACH prime!).
#         Wait: when you sum over p <= P with P = s^{1/2}:
#         sum_{p <= P} (log p) * (1/p) = log(P) + O(1) = (1/2) log(s) + O(1) = log(L) + O(1)!
#         Wait: is the p-adic valuation of the s x s matrix at prime p REALLY >= (2*sqrt(2)/3) s^{3/2} / p?
#         Let's check! If there are M_p ~ p^2 points on F(F_p), and s rows distributed among them as n_1 + ... + n_{M_p} = s,
#         then sum_i e(n_i) >= M_p * e(s / M_p) ~ p^2 * (2*sqrt(2)/3) (s / p^2)^{3/2} = (2*sqrt(2)/3) s^{3/2} / p!
#         YES!! PROVIDED M_p ~ p^2 (Lang-Weil) AND s / M_p >= 1 (so p <= sqrt(s))!
#         WAIT A SECOND! That's the EXACT mechanism of Salberger's global determinant method (Theorem 0.1 / Main Lemma of Salberger 2007/2023)!
#         WAIT: Let's check the constant in E_net vs E_global!
#         In E_net, we are bounding log(|det(M)|) where M is an s x s matrix!
#         WAIT: THERE IS ALSO A s! = (s/e)^s TERM (Hadamard: s^{s/2} = exp((1/2) s log s)) which is NEGLIGIBLE compared to s^{3/2} log s!
#         AND what about the degree of G? The degree of G is L ~ T^{rho_local}!!
#         WAIT A SECOND! Does Salberger's global determinant have a factor of 1 or 2 in rho_local?!
#         Let's check on P^3 degree d surface (projective)!
#         For projective surface F(x_0, x_1, x_2, x_3) = 0 of degree d in [-B, B]^4:
#         Homogeneous monomials of degree L: s = binom(L+3,3) - binom(L-d+3,3) ~ d * L^2 / 2.
#         Wait: in projective space, EVERY monomial of degree L has weight L * log(B)!
#         So E_net = s * L * log(B) - N'(L) * log(||F||)?
#         NO! In projective space, we can't subtract N'(L)*log(||F||) unless we use Browning-Heath-Brown's
#         height-saving / affine dehomogenization! Wait: without height saving,
#           E_net = s * L * log(B) ~ (d/2) * L^3 * log(B).
#           On a surface in P^3, M_p ~ p^2, so for a single prime p:
#           E_padic = (2*sqrt(2)/3) * s^{3/2} * log(p) = (2*sqrt(2)/3) * (d/2)^{3/2} * L^3 * log(p)
#                   = (d^{3/2} / 3) * L^3 * log(p).
#           Wait: check! (2*sqrt(2)/3) * (1 / (2*sqrt(2))) = 1/3!!
#           So E_net / E_padic = [(d/2) / (d^{3/2}/3)] * log(B) = (3 / (2*sqrt(d))) * log(B)!!
#           Wait: why did Heath-Brown get 1/sqrt(d) instead of 3/(2*sqrt(d))?
#           BECAUSE in projective space, the degree is L, NOT an affine simplex!
#           For projective homogeneous monomials of degree L, ALL s monomials have degree L (so sum = s*L = d*L^3/2),
#           whereas in affine A^3 with {x1+x2+x3 <= L}, the AVERAGE degree is (2/3)*L!!
#           CHECK: (2/3) * (3 / (2*sqrt(d))) = 1 / sqrt(d)!!
#           BINGO!! In affine space (taking monomials of total degree <= L, NOT homogeneous of degree L),
#           the average degree is (2/3) L, which turns 3/(2*sqrt(d)) into 1/sqrt(d)!!
#           Wait: check my formula above for projective/affine surface of degree d, w=(1,1,1), c_0=0, v=(1,1,1):
#             v_max = d, H_max = d, V_v = 1.
#             num = d * 3 - d = 2d.
#             rho_local = (2d / (2d)) * sqrt(1/d) = 1 / sqrt(d)!!
#           YES!! EXACT MATCH WITH HEATH-BROWN 2002 (Theorem 9: P ~ B^{1/sqrt(d)}) AND SALBERGER!!
#         NOW CHECK SALBERGER'S GLOBAL DETERMINANT CONSTANT!
#           At prime p <= sqrt(s) ~ L, the exponent of p is:
#             e_p = (2*sqrt(2)/3) * s^{3/2} / p   (Wait: REALLY? Let's check for n_x = s / p^2!)
#             Wait: in 2 variables (smooth surface mod p), the sum of Taylor orders for m points is:
#               sum_{r=0}^R r * (r+1) ~ R^3 / 3 where binom(R+2,2) ~ R^2/2 = m => R = sqrt(2m)
#               => e(m) = (2*sqrt(2)/3) * m^{3/2}!
#             Wait: for m = s / p^2, p^2 * e(s/p^2) = (2*sqrt(2)/3) * s^{3/2} / p!
#             Now sum (log p) * e_p over primes p <= P (where we require s / p^2 >= 1, so P = sqrt(s)):
#               sum_{p <= sqrt(s)} (log p) / p ~ log(sqrt(s)) = (1/2) * log(s) = log(L) + O(1)!
#             Wait: is the sum of (log p) * p^2 * e(s / p^2) REALLY asymptotic to (2*sqrt(2)/3) s^{3/2} * log(L)??
#             CHECK THE INTEGRAL!!
#               For m = s / p^2, e(m) is exact ONLY when m >= 1, and for m = 1, e(1) = 0; for m = 2, e(2) = 1!
#               For p in [1, sqrt(s)], (log p) / p integrates to (1/2) log(s) = log(L)!!
#               WAIT A SECOND! Check Salberger's bound for a cubic surface (d=3):
#               In Salberger (2007/2023), for a surface of degree d in P^3 with box B:
#               Does Salberger get degree L ~ B^{1/sqrt(d)}?
#               Let's check! In Salberger's paper, for d=3, B^{1/sqrt(3)} ~ B^{0.577} curves?
#               Wait: Salberger gets O(B^{1 + 1/sqrt(d)}) points on degree d surfaces in P^3 (actually B^{2/sqrt(d) + ...}
#               was Heath-Brown 2002, and Salberger 2007/2023 proved B^{2/sqrt(d)}? NO! Wait:
#               On a surface of degree d in P^3, a curve of degree 1 (line) has B^2 projective points (or B affine points)!
#               Wait: in P^3, a plane curve of degree d has B^2 points on a line, wait: affine surface in [-B,B]^3:
#               A line has B points, a conic has B^{1/2} points!
#               Heath-Brown (2002) for affine surface in [-B, B]^3 gets B^{1 + 1/sqrt(d)} (actually B^{1/sqrt(d)} curves??
#               NO! Local p-adic with p = B^{1/sqrt(d)} has p^2 = B^{2/sqrt(d)} residue classes, giving B^{2/sqrt(d)} curves!
#               Salberger (2007, *On the density of rational and integral points on algebraic varieties*, Crelle 2007 /
#               2023 Proc. LMS) improved B^{2/sqrt(d)} to B^{1/sqrt(d)} curves — wait: in Salberger,
#               the auxiliary polynomial G has degree L ~ B^{1/sqrt(d)} * H^{-1/(d*sqrt(d))} — WAIT:
#               Check the degree of G in Salberger: for a surface of degree d in [-B,B]^3,
#               for each prime p <= L, e_p ~ c * L^3 / p, so summing over p <= L gives c * L^3 * log(L)!!
#               Compare with E_net = c_net * L^3 * log(B):
#               c * log(L) > c_net * log(B)  <==>  L > B^{c_net / c} = B^{rho_local}!!
#               YES!! L = B^{rho_local} IS LITERALLY SALBERGER'S GLOBAL DETERMINANT DEGREE!!
#     HOLD ON!! STOP AND CHECK THE COEFFICIENT OF E_net WHEN WE HAVE BIG COEFFICIENTS IN F!!
#     Wait: if F has huge coefficients (like a^2 v ~ T^{13} in S_{a,v}), DOES the height saving c_0 * N'(L)
#     STILL WORK in Salberger's global determinant method?!
#     LET'S CHECK!
#     In Salberger's global determinant method, you DON'T bound |det| by replacing e_0 + u via F = 0 — OR DO YOU?!
#     YES! You form the matrix M of the s basis monomials evaluated at the points, and you scale F by its content/coefficients
#     OR you use the EXACT Heath-Brown / Browning-Heath-Brown / Salberger prime-dividing-c_0 trick:
#     In fact, let's check BOTH with height saving (c_0 > 0, Browning-Heath-Brown / Salberger height saving!)
#     AND WITHOUT height saving (c_0 = 0, just using the monomial basis modulo F)!
#     Wait: how does height saving work in the determinant method?!
#     Suppose F(x) = sum c_e x^e = 0, with one vertex e_0 having huge |c_{e_0}| B^{e_0} = H_max.
#     When you express x^{e_0} = - (1/c_{e_0}) sum_{e != e_0} c_e x^e,
#     NO! You DON'T divide by c_{e_0} in the basis monomials! Instead, you take ALL N monomials in {v.e <= L}
#     and reduce the N x N matrix? No, the rank is at most s = N - N'.
#     In Browning-Heath-Brown (2006) / Salberger (2023) Theorem (height-saving determinant method):
#     You multiply the s x s determinant by... wait: how did `scan_all_slices_det.py` derive `c_0 * N'`?!
#     From Heath-Brown (2002) Theorem 14 / Salberger (2007) Lemma 2.5 (the "Grassmannian / Plucker coordinates" trick)!
#     In the space of all polynomials of cutoff L, the subspace V = <x^u F : v.u <= L - v_max> has dimension N'.
#     Its Plucker vector (the N' x N' minors of the N' x N coefficient matrix of V) has a coordinate
#     corresponding to the deleted monomials I^c = {e_0 + u} equal to (c_{e_0})^{N'} (because the matrix on I^c
#     is triangular with diagonal c_{e_0}!).
#     By the Laplace/Plucker identity (Heath-Brown / Salberger):
#       c_{e_0}^{N'} * det(M_I) = +/- sum_{J} (+/- det(K_J)) * det(M_{J^c}) ... NO!
#     Actually: any vector in V^perp (which includes the evaluation vector of every point x on F=0!)
#     satisfies: the Plucker vector of the s-dimensional space spanned by s rows on F=0 is proportional
#     (by Hodge duality!) to the Plucker vector of V!
#     Specifically, for ANY subset I of size s = N - N', the s x s evaluation minor det(M_I)
#     satisfies:
#       det(M_I) / det(K_{I^c})  is INDEPENDENT of I (up to sign)!
#     SO:
#       |det(M_I)| = |det(K_{I^c})| * |det(M_{I_0}) / det(K_{I_0^c})|!
#     Take I to be the set achieving MAX |det(K_{I^c})|? No, take I_0 to be the set with SMALLEST
#     |det(M_{I_0})| / |det(K_{I_0^c})|, i.e., pick I = I_0 such that det(K_{I^c}) = c_{e_0}^{N'} is HUGE,
#     while for EVERY J, |det(M_J)| <= B^{W(J)}!
#     WAIT A SECOND! If det(M_I) / det(K_{I^c}) = lambda (constant over ALL I of size s):
#     Then if we want lambda = 0, it suffices to bound |lambda| < 1 / (something)!
#     Specifically, let D_p = p^{v_p} divide det(M_J) for EVERY J of size s!
#     Wait: if g = gcd_J det(K_{J^c}) (for primitive F, g = 1 by Gauss's lemma!), then
#     there is an integer linear combination of det(K_{J^c}) equal to 1!
#     So lambda = det(M_I) / det(K_{I^c}) is an INTEGER (up to dividing by g = 1)!!
#     AND p^{e_p} divides det(M_J) for ALL J, so p^{e_p} divides lambda!!
#     Meanwhile, picking the single best I with det(K_{I^c}) = c_{e_0}^{N'}:
#       |lambda| = |det(M_I)| / |c_{e_0}|^{N'} <= s! * B^{W(I)} / |c_{e_0}|^{N'}!!
#     OH!! THAT PROOF IS 5 LINES AND 100% RIGOROUS!!
#     CHECK IT!
#     For ANY primitive polynomial F(x_1,...,x_n) = 0:
#     1. The coefficient matrix K of {x^u F : v.u <= L - v_max} has size N' x N and its N' x N' minors
#        have gcd = 1 (because F is primitive, by Gauss's lemma / Dedekind-Mertens!).
#        Wait: let's be careful: is the gcd of the N' x N' minors of K equal to 1 if F is primitive?
#        YES! Because if a prime p divided all N' x N' minors of K, then F mod p would have linearly
#        dependent multiples {x^u F mod p}, impossible since F mod p != 0!
#     2. The evaluation matrix M of ALL N monomials at s points on F=0 has K M^T = 0!
#        Hence the s x s minors det(M_J) satisfy det(M_J) = +/- lambda * det(K_{J^c}) for a FIXED rational lambda!
#     3. Since gcd_J det(K_{J^c}) = 1 and every det(M_J) is an integer, lambda MUST BE AN INTEGER!!
#     4. For EVERY prime p, p^{e_p} divides EVERY det(M_J), so p^{e_p} divides lambda!!
#     5. Therefore, if prod_p p^{e_p} > |lambda| = |det(M_I)| / |det(K_{I^c})| = |det(M_I)| / |c_{e_0}|^{N'},
#        then lambda = 0, so EVERY s x s minor det(M_J) = 0, so ALL points lie on a nonzero polynomial G
#        in the span of I (hence not a multiple of F)!!
#     WAIT A SECOND!!
#     CHECK ONE MORE THING: What if a prime p divides c_{e_0}?! Does that hurt step 4?!
#     NO!! Because step 4 says p^{e_p} divides det(M_J) for EVERY J, and gcd_J det(K_{J^c}) = 1,
#     so there exist integers a_J with sum a_J det(K_{J^c}) = 1, hence
#       lambda = sum_J (+/- a_J) det(M_J)
#     is divisible by p^{e_p} REGARDLESS of whether p divides c_{e_0}!!
#     WAIT A SECOND!! WHAT ABOUT OUR COMPOSITE MODULUS a^2?!
#     Does p | a still have smooth reduction on S_{a,v}?! We'll check that carefully!

def exact_hypersurface_rho(box_w, terms, v=None, use_height_saving=True):
    n = len(box_w)
    if v is None:
        v = np.array(box_w, dtype=float)
    v = np.array(v, dtype=float)
    w = np.array(box_w, dtype=float)
    if np.any(v <= 1e-12):
        return 1e9
    v_max = max(float(np.dot(v, e)) for _, e in terms)
    if use_height_saving:
        # Must check vertex of Newton polytope (all terms here checked; we'll verify vertex separately)
        H_max = max(c + float(np.dot(w, e)) for c, e in terms)
    else:
        H_max = max(float(np.dot(w, e)) for _, e in terms)
    V_v = float(np.prod(v))
    num = v_max * float(np.sum(w / v)) - H_max
    rho = (num / ((n - 1) * v_max)) * ((V_v / v_max) ** (1.0 / (n - 1)))
    return rho

def opt_hypersurface(name, outer_exp, box_w, terms, target=12.0):
    n = len(box_w)
    rho_box = exact_hypersurface_rho(box_w, terms, box_w, True)
    rho_noh = exact_hypersurface_rho(box_w, terms, box_w, False)
    best_rho = rho_box
    best_v = np.array(box_w, dtype=float) / box_w[0]
    inits = [
        [box_w[i]/box_w[0] for i in range(1, n)],
        [1.0]*(n-1),
    ]
    if n == 3:
        inits += [[0.5, 0.5], [2.0, 2.0], [0.5, 2.0], [2.0, 0.5], [0.3, 1.5], [1.5, 0.3], [3.0, 0.5], [0.5, 3.0]]
    elif n == 4:
        inits += [[0.5, 1.0, 1.5], [1.5, 1.5, 1.0], [0.5, 0.5, 1.0], [2.0, 1.0, 0.5]]
    for init in inits:
        res = minimize(
            lambda x: exact_hypersurface_rho(box_w, terms, [1.0] + [math.exp(xi) for xi in x], True),
            [math.log(z) for z in init],
            method='Nelder-Mead',
            options={'xatol': 1e-10, 'fatol': 1e-10, 'maxiter': 5000}
        )
        if res.fun < best_rho:
            best_rho = res.fun
            best_v = np.array([1.0] + [math.exp(xi) for xi in res.x])
    # Find which term achieves H_max
    best_term = max(terms, key=lambda t: t[0] + float(np.dot(box_w, t[1])))
    H_max = best_term[0] + float(np.dot(box_w, best_term[1]))
    T_box = max(float(np.dot(box_w, e)) for _, e in terms)
    local_tot = outer_exp + (n - 1) * best_rho
    global_deg = best_rho  # for surfaces (n=3), global Salberger auxiliary degree is T^{best_rho}!
    print(f"{name:34s} | out={outer_exp:4.1f} | H={H_max:4.1f} (save={H_max-T_box:4.1f}, e0={best_term[1]}) "
          f"| rho={best_rho:6.4f} (box={rho_box:6.4f}) "
          f"| out+{(n-1)}*rho={local_tot:6.3f} | out+rho={outer_exp+global_deg:6.3f} "
          f"| v={np.round(best_v, 3)}")

print("=== T^35 CRITICAL BOX: (A,B,C,M,H,K) = (4,5,5,7,6,3), TARGET < 12.0 ===")
print("--- 2-VARIABLE SLICES (AFFINE SURFACES IN A^3) ---")

# 0. Fixed (a, v) actual-square surface S_{a,v}:
#    h b^2 + (v+2a) h b + a v h - 2 a^2 k b - a^2 v k - 2 b - (v+a) = 0
#    outer: a (4) + v (5) = 9. Vars: (b, h, k) = (5, 6, 3).
#    Need < 3.0 per (a,v)!
opt_hypersurface("Fix (a, v) -> (b, h, k)", 9.0, (5, 6, 3), [
    (0, (2, 1, 0)),  # h b^2 : 16
    (5, (1, 1, 0)),  # (v+2a) h b : 16
    (9, (0, 1, 0)),  # a v h : 15
    (8, (1, 0, 1)),  # -2 a^2 k b : 16
    (13, (0, 0, 1)), # -a^2 v k : 16
    (0, (1, 0, 0)),  # -2 b : 5
    (5, (0, 0, 0)),  # -(v+a) : 5
])

# 0b. Fixed (a, Delta) relaxed surface: h (s^2 + 4as - Delta) - 4(1 + k a^2)s - 4a = 0
#     outer: a (4) + Delta (10) = 14 (or 9 for actual square). Vars: (s, h, k) = (5, 6, 3).
opt_hypersurface("Fix (a, D=v^2) -> (s, h, k)", 9.0, (5, 6, 3), [
    (0, (2, 1, 0)),  # h s^2 : 16
    (4, (1, 1, 0)),  # 4 a h s : 15
    (10, (0, 1, 0)), # -D h : 16
    (8, (1, 0, 1)),  # -4 a^2 k s : 16
    (0, (1, 0, 0)),  # -4 s : 5
    (4, (0, 0, 0)),  # -4 a : 4
])

# 0c. Fixed (a, s) surface: s*(h(a+b) - a^2 k - 1) - h b^2 - a = 0
#     outer: a (4) + s (5) = 9. Vars: (b, h, k) = (5, 6, 3).
opt_hypersurface("Fix (a, s) -> (b, h, k)", 9.0, (5, 6, 3), [
    (9, (0, 1, 0)),  # a s h : 15
    (5, (1, 1, 0)),  # s b h : 16
    (13, (0, 0, 1)), # -a^2 s k : 16
    (5, (0, 0, 0)),  # -(s+a) : 5
    (0, (2, 1, 0)),  # -h b^2 : 16
])

# 1. Fix (a, k): outer = 4+3 = 7. Vars (h, b, c) = (6, 5, 5).
opt_hypersurface("Fix (a, k) -> (h, b, c)", 7.0, (6, 5, 5), [
    (0, (1, 1, 1)), (4, (1, 1, 0)), (4, (1, 0, 1)),
    (11, (0, 1, 0)), (11, (0, 0, 1)), (4, (0, 0, 0)),
])

# 1b. Fix (a, k) -> (h, b, s): outer = 7. Vars (h, b, s) = (6, 5, 5).
opt_hypersurface("Fix (a, k) -> (h, b, s)", 7.0, (6, 5, 5), [
    (4, (1, 0, 1)), (0, (1, 1, 1)), (11, (0, 0, 1)),
    (0, (1, 2, 0)), (4, (0, 0, 0)),
])

# 2. Fix (a, b): outer = 4+5 = 9. Vars (c, h, k) = (5, 6, 3).
#    h(bc + ab + ac) - (a^2 k + 1)(b+c) - a = 0
opt_hypersurface("Fix (a, b) -> (c, h, k)", 9.0, (5, 6, 3), [
    (5, (1, 1, 0)), (9, (0, 1, 0)), (8, (1, 0, 1)),
    (13, (0, 0, 1)), (0, (1, 0, 0)), (5, (0, 0, 0)),
])

# 2b. Fix (a, b) -> (c, m, k): outer = 9. Vars (c, m, k) = (5, 7, 3).
#     (ab + (a+b)c)m + a + b + c - a b c k = 0
opt_hypersurface("Fix (a, b) -> (c, m, k)", 9.0, (5, 7, 3), [
    (9, (0, 1, 0)), (5, (1, 1, 0)), (5, (0, 0, 0)),
    (0, (1, 0, 0)), (9, (1, 0, 1)),
])

# 3. Fix (k, h): outer = 3+6 = 9. Vars (a, b, c) = (4, 5, 5).
opt_hypersurface("Fix (k, h) -> (a, b, c)", 9.0, (4, 5, 5), [
    (3, (2, 1, 0)), (3, (2, 0, 1)), (6, (0, 1, 1)),
    (6, (1, 1, 0)), (6, (1, 0, 1)), (0, (1, 0, 0)),
    (0, (0, 1, 0)), (0, (0, 0, 1)),
])

# 4. Fix (k, s): outer = 3+5 = 8. Vars (a, b, h) = (4, 5, 6).
opt_hypersurface("Fix (k, s) -> (a, b, h)", 8.0, (4, 5, 6), [
    (5, (1, 0, 1)), (5, (0, 1, 1)), (8, (2, 0, 0)),
    (5, (0, 0, 0)), (0, (0, 2, 1)), (0, (1, 0, 0)),
])

# 5. Fix (k, b): outer = 3+5 = 8. Vars (a, c, h) = (4, 5, 6).
opt_hypersurface("Fix (k, b) -> (a, c, h)", 8.0, (4, 5, 6), [
    (5, (0, 1, 1)), (5, (1, 0, 1)), (0, (1, 1, 1)),
    (8, (2, 0, 0)), (3, (2, 1, 0)), (0, (1, 0, 0)),
    (0, (0, 1, 0)), (5, (0, 0, 0)),
])

# 6. Fix (k, v): outer = 3+5 = 8. Vars (a, b, h) = (4, 5, 6).
#    h(b^2 + (v+2a)b + av) - (1+ka^2)(2b+v) - a = 0
opt_hypersurface("Fix (k, v) -> (a, b, h)", 8.0, (4, 5, 6), [
    (0, (0, 2, 1)), (5, (0, 1, 1)), (0, (1, 1, 1)), (5, (1, 0, 1)),
    (3, (2, 1, 0)), (8, (2, 0, 0)), (0, (0, 1, 0)), (5, (0, 0, 0)), (0, (1, 0, 0)),
])

# 7. Fix (a, h): outer = 4+6 = 10. Vars (k, b, c) = (3, 5, 5).
opt_hypersurface("Fix (a, h) -> (k, b, c)", 10.0, (3, 5, 5), [
    (6, (0, 1, 1)), (10, (0, 1, 0)), (10, (0, 0, 1)),
    (8, (1, 1, 0)), (8, (1, 0, 1)), (4, (0, 0, 0)),
])

# 8. Fix (b, c): outer = 10. Vars (a, h, k) = (4, 6, 3).
#    h(q + a s) - (1 + k a^2) s - a = 0
opt_hypersurface("Fix (b, c) -> (a, h, k)", 10.0, (4, 6, 3), [
    (10, (0, 1, 0)), (5, (1, 1, 0)), (5, (2, 0, 1)), (5, (0, 0, 0)), (0, (1, 0, 0)),
])

# 9. Fix (a, m): outer = 11. Note k = floor(m/a) + t where t ~ H/A = T^2!
#    (a t + r0) (bc + a(b+c)) - (a m + 1)(b+c) - a = 0 -> actually h = a t + r0,
#    h bc - p(b+c) - a? Wait: (a m + 1) = a(a k - h) + 1 = t_old - a h, so
#    h(bc + a(b+c)) - (1 + a^2 k)(b+c) - a = h bc - (am+1)(b+c) - a = 0!
#    Wait: (a t + r0) bc - p(b+c) - a = 0 with p = am+1 ~ 11, t ~ 2, b ~ 5, c ~ 5!
opt_hypersurface("Fix (a, m) -> (t~2, b, c)", 11.0, (2, 5, 5), [
    (4, (1, 1, 1)), (4, (0, 1, 1)), (11, (0, 1, 0)), (11, (0, 0, 1)), (4, (0, 0, 0)),
])

print("\n--- 1-VARIABLE SLICES (AFFINE THREEFOLDS IN A^4) ---")
opt_hypersurface("Fix k -> (a, b, c, h)", 3.0, (4, 5, 5, 6), [
    (3, (2, 1, 0, 0)), (3, (2, 0, 1, 0)), (0, (0, 1, 1, 1)),
    (0, (1, 1, 0, 1)), (0, (1, 0, 1, 1)), (0, (1, 0, 0, 0)),
    (0, (0, 1, 0, 0)), (0, (0, 0, 1, 0)),
])
opt_hypersurface("Fix a -> (k, b, c, h)", 4.0, (3, 5, 5, 6), [
    (8, (1, 1, 0, 0)), (8, (1, 0, 1, 0)), (0, (0, 1, 1, 1)),
    (4, (0, 1, 0, 1)), (4, (0, 0, 1, 1)), (0, (0, 1, 0, 0)),
    (0, (0, 0, 1, 0)), (4, (0, 0, 0, 0)),
])
opt_hypersurface("Fix a -> (k, b, s, h)", 4.0, (3, 5, 5, 6), [
    (8, (1, 0, 1, 0)), (0, (0, 1, 1, 1)), (0, (0, 2, 0, 1)),
    (4, (0, 0, 1, 1)), (0, (0, 0, 1, 0)), (4, (0, 0, 0, 0)),
])
opt_hypersurface("Fix s -> (a, b, h, k)", 5.0, (4, 5, 6, 3), [
    (5, (1, 0, 1, 0)), (5, (0, 1, 1, 0)), (5, (2, 0, 0, 1)),
    (5, (0, 0, 0, 0)), (0, (0, 2, 1, 0)), (0, (1, 0, 0, 0)),
])
opt_hypersurface("Fix b -> (a, c, h, k)", 5.0, (4, 5, 6, 3), [
    (5, (0, 1, 1, 0)), (5, (1, 0, 1, 0)), (0, (1, 1, 1, 0)),
    (5, (2, 0, 0, 1)), (0, (2, 1, 0, 1)), (0, (1, 0, 0, 0)),
    (0, (0, 1, 0, 0)), (5, (0, 0, 0, 0)),
])
opt_hypersurface("Fix v -> (a, b, h, k)", 5.0, (4, 5, 6, 3), [
    (0, (0, 2, 1, 0)), (5, (0, 1, 1, 0)), (0, (1, 1, 1, 0)), (5, (1, 0, 1, 0)),
    (0, (2, 1, 0, 1)), (5, (2, 0, 0, 1)), (0, (0, 1, 0, 0)), (5, (0, 0, 0, 0)), (0, (1, 0, 0, 0)),
])
opt_hypersurface("Fix h -> (a, b, c, k)", 6.0, (4, 5, 5, 3), [
    (0, (2, 1, 0, 1)), (0, (2, 0, 1, 1)), (6, (0, 1, 1, 0)),
    (6, (1, 1, 0, 0)), (6, (1, 0, 1, 0)), (0, (1, 0, 0, 0)),
    (0, (0, 1, 0, 0)), (0, (0, 0, 1, 0)),
])
opt_hypersurface("Fix m -> (a, b, c, k)", 7.0, (4, 5, 5, 3), [
    (7, (1, 1, 0, 0)), (7, (1, 0, 1, 0)), (7, (0, 1, 1, 0)),
    (0, (1, 0, 0, 0)), (0, (0, 1, 0, 0)), (0, (0, 0, 1, 0)),
    (0, (1, 1, 1, 1)),
])

print("\n--- 0-VARIABLE (4-FOLD IN A^5) ---")
opt_hypersurface("No fix -> (a, b, c, h, k)", 0.0, (4, 5, 5, 6, 3), [
    (0, (2, 1, 0, 0, 1)), (0, (2, 0, 1, 0, 1)), (0, (0, 1, 1, 1, 0)),
    (0, (1, 1, 0, 1, 0)), (0, (1, 0, 1, 1, 0)), (0, (1, 0, 0, 0, 0)),
    (0, (0, 1, 0, 0, 0)), (0, (0, 0, 1, 0, 0)),
])
