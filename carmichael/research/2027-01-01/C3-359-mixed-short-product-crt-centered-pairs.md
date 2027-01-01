# Exactly centered CRT pair trains for separated mixed short products

January 1, 2027. Structural refinement of the high separated product-y mixed moment and the distinct-shift trace formulation. It gives exact zero means for each fixed product-pair displacement before averaging any gcd or other moduli. No full mixed fourth moment is proved.

## 1. Fixed separated Fourier bands and physical pulses

Use T for the high Fourier dyad, Q=TK, J=TY/K, X_0=T²Y. In the two genuine product-root factors the supports in M and M' are strictly separated by fixed relative margins. After Poisson in the large integer factor, followed by the linear Poisson in the small factor, the centered short product factors have the exact form
    D_i(x)=sum_{q~Q} sum_{m in Z} widehat W_{i,x,q}((K/q)(q m-x)),
i=1,2, up to the already audited negligible stationary errors. The stationary point relation for the first Poisson transform is M=x b²/q² (x=xi²/4), so the physical frequency b/q=sqrt(M/x). On fixed sufficiently small product and x subdyads the two physical frequency bands therefore remain disjoint by ≫1/T. A finite partition of unity preserves this strict separation.

Write Phi_{i,x,q}(z)=widehat W_{i,x,q}(−(Q/q)z). Its Fourier transform in z is
    Phi_hat_{i,x,q}(eta)=(q/Q) W_{i,x,q}(eta q/Q),
with the convention widehat F(t)=integral F(z)e(−tz)dz. Thus its support belongs to a fixed compact band I_i separated from zero, with dist(I_1,I_2)>c>0, uniformly in the normalized x,q support of this subdyad. Here eta/T=b/q is the physical frequency, and eta~1.

Fourier expand only the smooth dependence on the normalized x variable, using a fixed enlarged smooth cutoff and periodic extension. For each mode the resulting kernel Phi_{i,q} is independent of x, uniformly Schwartz with rapid-decaying mode-dependent norms, and still has Fourier support in I_i: taking Fourier coefficients in x cannot enlarge its fixed eta support. Modulations in x outside the kernel have modulus one. For the estimates below it suffices to treat any one pair of these modes and sum by the L² triangle inequality in the mixed product. Retain bounded outer smooth q weights a_{i,q}. Principal m ranges can be enlarged to all integers, by the Schwartz tails in the physical x dyad. No arbitrary truncation of principal Fourier modes is introduced.

We may therefore study the mixed L² of
    D_1(x) overline(D_2(x)),
    D_i(x)=sum_{q~Q} a_{i,q} sum_m Phi_{i,q}((x-qm)/T).        (1)
The original mixed fourth is its squared L². All product factors remain integer labels.

## 2. Exact zero integral for each fixed pair displacement

Fix moduli q,s and integers m,n. Write r=qm-sn, and center the physical x variable at L=qm: z=(x-L)/T. Their pulse product is the single kernel
    P_{q,s,r}(z)=Phi_{1,q}(z) overline(Phi_{2,s}(z+r/T)).       (2)
Its Fourier transform belongs to I_1-I_2, a fixed band separated from zero. Translation of the second factor changes only its Fourier phase, not its support. In particular
    integral_R P_{q,s,r}(z) dz = 0                             (3)
for EVERY r (not just after averaging r). This is an exact consequence of spectral separation, stronger than the integral of each individual pulse being zero.

Moreover every fixed Schwartz seminorm of (2) decreases faster than any fixed power of |r|/T after allowing correspondingly more seminorms of the two original kernels. For example, the product of two rapid tails centered at 0 and −r/T has L¹ norm O_C((1+|r|/T)^(-C)), and the same applies to fixed z-derivatives and polynomial z weights with enough decay. Consequently
    |P_hat_{q,s,r}(eta)| <<_C (1+|r|/T)^(-C),
and its support is always the same fixed nonzero band. Fixed normalized q,s and r/T derivatives have corresponding bounds.

## 3. Exact CRT period and its prime-power local form

Let g=gcd(q,s), q=g a, s=g b, gcd(a,b)=1. The equation q m−s n=r has integer solutions exactly if g|r; write r=g d. Then
    a m−b n=d,    m ≡ d a_bar (mod b).
Thus the product center L=q m belongs to a single class
    L≡0 (mod q),    L≡r (mod s),
    L=L_0+l h,      l=lcm(q,s)=g a b,
    L_0/l ≡ d a_bar/b (mod 1).                               (4)
For b=1 the fractional residue on the right is understood as zero. This is exact over all integer m,n. The resulting CRT pulse train is
    B_{q,s,r}(x)=sum_{h in Z} P_{q,s,r}((x-L_0-l h)/T)
      =(T/l) sum_{j in Z} P_hat_{q,s,r}(Tj/l)
                     e(j(x-L_0)/l).                        (5)
Poisson gives the equality and (3) makes the zero mode vanish. The occupied nonzero j satisfy |j|~l/T with a fixed signed band. In particular the mean over the exact period l vanishes for EACH (q,s,r), independently of the gcd.

For prime-power clarity, if exponent of a prime p in q is alpha and in s is beta, compatibility requires v_p(r)≥min(alpha,beta). At this prime the center is uniquely specified modulo p^max(alpha,beta): if alpha≥beta, L_0≡0 modulo p^alpha; if beta>alpha, L_0≡r modulo p^beta. These local classes combine to (4), including nonsquarefree denominators and r=0. No primitive modulus assumption is hidden.

The mixed product in (1) is exactly the sum of these centered CRT pulse trains with coefficients a_{1,q} overline(a_{2,s}), over q,s and r with g|r. Effective r lie in |r|≤T X^zeta (fixed small zeta, with arbitrarily small tails). In particular for nonzero r they satisfy g≤T X^zeta. The r=0 train collection alone is harmless at the required mixed L² scale: for each integer common product L~X_0 there are only divisor-many actual q|L and s|L, the pulse product is bounded by a Schwartz tail in (x−L)/T, and summing over L gives a pointwise O_eps(X^eps T) bound. Its squared integral on the x dyad is at most X^eps X_0 T². Thus the opposite-pulse equal-center sector needs no generic signed estimate.

## 4. Relative CRT offsets and the signed bilinear correlation

For a second pair q',s',displacement r' with period l' and center L'_0, Put G=gcd(l,l'). The exact correlation against a smooth x-dyad W is, up to the outer bounded coefficients,
    integral W(x/X_0) B_{q,s,r}(x) overline(B_{q',s',r'}(x)) dx
       = X_0 T²/(l l') sum_{j,j'}
            P_hat_{q,s,r}(Tj/l)
            overline(P_hat_{q',s',r'}(Tj'/l'))
            e(−j L_0/l+j' L'_0/l')
            W_hat(X_0(j'/l'−j/l)).                           (6)
The zero-frequency j=0 or j'=0 is absent by (3). The signed offset phases are exact inverses from (4), not independent random phases. The kernel W_hat rapidly suppresses differences outside 1/X_0. A nonzero frequency difference is an integer multiple of G/(l l')=1/lcm(l,l'), so if lcm(l,l') is power-smaller than X_0, only exact frequency matches survive appreciably (these are covered by the established exact fourth-diagonal estimate in the same comb). For generic high lcm, (6) is not an absolute near-spacing bound.

In physical coordinates, an overlap requires centers L=L_0+l h, L'=L'_0+l' h' with displacement w=L−L' of size O(T X^zeta). Its exact necessary and sufficient congruence for integer centers (without the finite x-window condition) is
    w ≡ L_0−L'_0 (mod G).
For any such w, all center pairs solve one progression of period lcm(l,l'), and the finite dyad length restricts its progression parameter. The four physical product centers are
    L, L−r, L', L'−r'.
Their six differences are
    r, r', w, w+r', w−r, w−r+r'.
In the four-distinct-shift sector from the previous trace reduction all six are nonzero. The corresponding six pairwise gcds of q,s,q',s' divide these respective nonzero differences, so each is at most O(T X^zeta) on the effective support. This does NOT imply G is at most that size: prime-power by prime-power,
    gcd(l,l') = lcm(gcd(q,q'), gcd(q,s'), gcd(s,q'), gcd(s,s')).
Indeed its valuation is min(max(alpha,beta),max(alpha',beta')), equal to the maximum of the four cross-pair minima. The local congruences for L_0,L'_0 stated in §3 determine the relative w class modulo this lcm. These are necessary arithmetic constraints of the true four-center sample, not a relaxation to freely chosen shifts.

The remaining mixed fourth problem is the signed sum of (6) over these actual q,s,r and q',s',r' choices (or the equivalent physical relative-offset correlation with primitive local constraints). The exact centering (3) supplies cancellation on full pulse translations and excludes every constant pair mode. In the incomplete high-lcm sector one still needs a signed average of the inverse CRT offsets, jointly with the near relation j/l≈j'/l'. Individual large sieve on reduced j/l uses maximum denominator Q² and loses Q^4/X_0, too large at the top frequency. A complete mean over a pair period cannot be substituted for the checked finite relative CRT progression.

For example attempting to average a=a(q,g) modulo b in (4) with a Kloosterman bound does not directly solve (6), since the near-frequency kernel W_hat and the physical phase j x/l depend on that same a. The phase variation in a at fixed j is of order X_0/(T a), which is large on the critical support; it is not a harmless slowly-varying coefficient for an inverse-residue sum. A signed joint average, rather than completion of only this inverse, is needed.

## Scope

The exact per-displacement zero mean, CRT period/relative-offset arithmetic and prime-power constraints hold for the actual separated mixed product. They refine the conditional high-product-y correlation problem without a generic positive spacing estimate. The equal-center and previously complete/exact-frequency sectors are controlled. No bound for the generic incomplete four-distinct signed offset average is obtained here, hence no full mixed fourth moment or global endpoint follows.

Independent mathematical cross-check passed the frequency support separation, exact CRT period and signs, prime-power and relative offset conditions. Incomplete high-lcm signed correlations remain open.
