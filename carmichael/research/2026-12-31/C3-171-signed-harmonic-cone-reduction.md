# Signed stationary phase reduction for the exact harmonic graph

Status: deterministic analytic reduction to a signed dual near-cone estimate. The remaining estimate is **open**. This note makes no new endpoint claim. Two independent mathematical AI audits plus root review verified the reduction, including its phase, amplitudes and error control. External human review pending.

## 1. Positive Fejer majorant and scale

Take the adjacent balanced endpoint box X=T^21,
    A=T^(3-delta), B,C comparable to T^3, M=T^(4+delta/3),
    K~M/A=T^(1+4delta/3),
with fixed sufficiently small delta>0. Let lambda=A/B, gamma=A/C, so gamma~lambda<=O(1). Constants in dyadic boxes are harmless. Write
    f(a,b,c)=abc/(ab+bc+ca), g(a,b,c)=(a+b+c)/(ab+bc+ca).
The exact complete equation gives m=k f(a,b,c)-g(a,b,c) integer. Also k~K in this box, because a<=b,c and m~M. Use a nonnegative smooth compactly supported W(a/A,b/B,c/C), greater than or equal to 1 on the fixed dyadic box. All support coordinates stay a fixed positive distance from zero in normalized variables.

Choose J=floor(T^(3+sigma)) with sigma=delta/2. The Fejer kernel
    F_J(x)=sum_{|j|<J}(1-|j|/J)e(jx) >=0, F_J(0)=J
gives
    N <= (1/J) sum_{k~K} sum_{a,b,c in Z} W F_J(k f-g).
We may drop pairwise coprimality, primality, and the upper/lower m cutoffs in this upper bound; actual m is uniquely determined. The zero mode is O(KABC/J)=O(T^(7-delta/6)). For positive j put n=jk and define
    S_jk=sum_{a,b,c} W e(n f-j g), e(x)=exp(2 pi i x).
The negative mode is S_-j,k=conj(S_jk) and so the nonzero contribution is
    (2/J) sum_{k~K} sum_{1<=j<J}(1-j/J) Re S_jk.

## 2. Exact transverse dual phase

Apply Poisson in a,b,c. For dual integers r,s,t, put x=a,y=b/a,z=c/a, Jacobian x^2, and
    phi(y,z)=(1+1/y+1/z)^(-1), psi(y,z)=(1+y+z)/(y+z+yz).
Then f=x phi, g=psi/x, and the exact Poisson integral is
    I_rst = int x^2 W(x/A,xy/B,xz/C)
             e(x[n phi(y,z)-r-sy-tz] - j psi(y,z)/x) dx dy dz.
Here x~A, y~1/lambda, z~1/gamma. Treat the factor e(-j psi/x) as part of the transverse amplitude, without discarding or approximating it.

The unique transverse critical point of the leading phase, when in the relevant positive domain, is described by
    u=sqrt(s/n), v=sqrt(t/n), phi_*=1-u-v>0,
    y_*=phi_*/u, z_*=phi_*/v,
with s,t positive. Indeed phi_y=phi^2/y^2, phi_z=phi^2/z^2. On the relevant enlarged compact support, u~lambda, v~gamma, phi_*~1, with constants uniform even as lambda tends to zero. The exact critical value and correction are
    xi=(sqrt n-sqrt s-sqrt t)^2-r,
    n phi_*-r-s y_*-t z_*=xi,
    psi_* = u+v+uv/phi_*.
For the Hessian, direct differentiation gives
    phi_yy=-2 phi^2 y^(-3)(1-phi/y),
    phi_zz=-2 phi^2 z^(-3)(1-phi/z),
    phi_yz=2 phi^3/(y^2 z^2).
At the critical point the determinant is
    det Hess(phi)=4 phi^5/(y^3 z^3)=4u^3 v^3/phi_*,
and the Hessian is negative definite. Thus the two-dimensional stationary phase signature factor for our e convention is exp(-i pi/2)=-i.

## 3. Uniform leading term and negligible errors

For clarity, detailed size control follows. Normalize the transverse variables by Y=lambda y,Z=gamma z. The phase n x (phi-sy/n-tz/n), divided by the large parameter Lambda=n A lambda, has uniformly bounded higher normalized derivatives in Y,Z on any fixed compact enlargement of the support, with x/A in a fixed compact interval. The scaled Hessian of phi divided by lambda has negative eigenvalues bounded away from zero: from the exact Hessian determinant, the normalized determinant is comparable to gamma/lambda, and its trace is bounded negative. All relevant normalized derivatives of psi are O(lambda); hence the transverse and radial derivatives of the correction amplitude of any fixed order N are bounded by O_N((1+j/B)^N). No oscillation from the correction is assumed negligible.

Peel off nonstationary frequencies first. In normalized original variables (a/A,b/B,c/C), the leading phase derivative scales are nA for a and nA lambda,nA gamma for b,c; all higher derivatives involving a transverse variable have its corresponding bound. The correction derivatives in these variables are O_N(j/B). For r outside a sufficiently large fixed multiple of n, or s,t outside sufficiently large fixed multiples of n lambda^2,n gamma^2, the corresponding linear Poisson term makes that coordinate's phase derivative bounded below by a fixed multiple of the frequency times its variable scale. Repeated integration by parts in every offending coordinate gives arbitrary inverse powers of these products (derivatives of the phase divided by the lower bound are uniformly bounded). Nonoffending frequencies have polynomially bounded count. Since the smallest relevant large parameter n A lambda >= T^(4-2delta/3) up to fixed constants, the total frequency tails are O(T^-100), taking sufficiently many fixed integrations. Within the frequency rectangle, if the transverse stationary point formula has no solution in an enlarged compact support, the gradient is bounded away from zero after normalization and transverse integration by parts gives the same negligible result. One can verify uniform separation directly by the displayed stationary point formula: choose a fixed compact enlargement of the normalized (Y,Z) support, and gradient values near those of the support give u,v comparable to lambda,gamma and phi bounded below, hence the critical point in that enlargement. The support is smooth and vanishes outside, so critical points in the enlargement but outside the true support cause no discontinuity.

Apply the standard two-dimensional stationary phase expansion through its first correction term, uniformly in the compact x/A variable and the stationary parameters. The precise uniform version used here is the usual nondegenerate stationary phase formula with remainder bounded by a fixed finite set of derivatives of the compactly supported amplitude and phase, and with the same bound for derivatives of each coefficient in an external compact parameter. It applies since the normalized Hessian is uniformly nonsingular negative definite and all normalized higher phase derivatives are bounded; it can equivalently be obtained by the parameter-dependent Morse lemma followed by the quadratic stationary phase expansion. The leading coefficient is explicit as above. In scaled volume the expansion has coefficients of orders Lambda^-1 and Lambda^-2 and remainder
    O(ABC Lambda^-3 (1+j/B)^C)
per frequency, for some fixed C. After factoring off e(x xi) each stationary coefficient is a smooth compactly supported function of x/A. Its derivatives of any needed fixed order are bounded by powers of (1+j/B), because y_*,z_* are independent of x, the phase parameter x/A merely multiplies the fixed transverse phase, and the correction is kept in amplitude. In particular the first correction coefficient has radial Fourier decay (1+A|xi|)^-2 at the expense of another fixed power of (1+j/B). Uniformity also holds when the stationary point lies just outside the amplitude support, by smooth zero extension.

There are O(n^2 lambda^4) relevant pairs (s,t), as gamma~lambda and n lambda^2>>1; r has O(n) possible values in the frequency rectangle. For each fixed (s,t),
    sum_{r in Z} (1 + A |(sqrt n-sqrt s-sqrt t)^2-r|)^-2 << 1.
Consequently the first correction, summed over (s,t,r), is
    O(ABC Lambda^-2 n^2 lambda^4 (1+j/B)^C)
      = O(A (1+j/B)^C).
The remainder, even summed absolutely over the full r rectangle, is
    O(ABC Lambda^-3 n^3 lambda^4 (1+j/B)^C)
      = O(lambda^-1 (1+j/B)^C).
Any extension of the leading radially decaying sum to all r is negligible by the same support and integrations. These bounds prove, without requiring a delicate remainder-symbol derivative estimate,
    S_jk = -i sum_{s,t relevant} C_n(s,t) sum_{r in Z}
                  int x W(x/A,xy_*/B,xz_*/C)
                      e(x xi-j psi_*/x) dx
                  + O((A+lambda^-1)(1+j/B)^C),
    C_n(s,t)=sqrt(phi_*)/[2n(uv)^(3/2)].
Here the leading x amplitude follows from the Jacobian x^2 times (nx)^-1 times (det Hess(phi))^-1/2. The coefficient is positive. The absolute error over Fejer frequencies and k is
    O(K(A+lambda^-1)(1+J/B)^C) << T^(4+delta/3+C sigma)
up to harmless constants. Taking delta sufficiently small depending on the fixed stationary-phase constant C makes this strictly smaller than T^7. We do not require a quantified value of C. The diagonal bound also has a positive fixed margin when delta>0.

## 4. The remaining signed sum and its exact correction

Since Re(-i I)=Im I, the nonzero Fejer modes reduce to the real signed dual sum
    D_signed = (2/J) sum_{k~K} sum_{1<=j<J}(1-j/J)
                 sum_{s,t relevant} C_n(s,t) sum_{r in Z}
                   int x W(x/A,xy_*/B,xz_*/C)
                       sin(2 pi [x xi-j psi_*/x]) dx,
    n=jk, xi=(sqrt n-sqrt s-sqrt t)^2-r.
All weights and the arithmetic averaging over j,k are exactly those of the original upper majorant; there has been no absolute-value replacement. Thus
    N <= O(T^(7-delta/6)+T^(4+delta/3+C sigma)) + D_signed.
A uniform upper bound D_signed <<_epsilon T^(7+epsilon) on these rays would close this local endpoint problem. No such bound is proved here.

The radial kernel is Schwartz as a function of xi. Repeated radial integration by parts, treating e(-j psi_*/x) as amplitude, gives for each fixed N
    |kernel| <<_N A^2 (1 + A|xi|/(1+j/B))^(-N).
Thus the effective shell width is (1+j/B)/A. Its signed continuous integral in xi is zero: by Fourier inversion the complex kernel int x W e(x xi-j psi_*/x) dx integrates to the value of the smooth compactly supported x-amplitude at zero, which is zero since x~A>0. Without correction (j psi_*=0), the sine kernel is exactly odd in xi. With correction, it is not in general odd, and the near-cone stationary radial location moves to negative xi of size j/(AB), because the radial phase derivative is xi+j psi_*/x^2. At xi=0 the sine term is sin(-2 pi j psi_*/x), not identically zero. Thus the bare signature -i does not prove cancellation at the frequencies j~J; their correction j/B can be large. This is why it must be retained. Continuous mean zero alone also does not imply signed arithmetic cancellation in the discrete near-cone points.

For comparison, at delta=0 and J~B=T^3, an unsigned dyadic estimate with n~N0 bounds close dual points by
    O_epsilon(T^epsilon [N0^2+N0^3/A]).
Indeed the shell condition corresponds to |sqrt n-sqrt r-sqrt s-sqrt t|<<1/(A sqrt N0) up to T^epsilon. The [Robert–Sargos four-root spacing theorem](https://doi.org/10.1515/CRELLE.2006.012) for two plus/two minus signs gives this via Cauchy applied to near differences sqrt n-sqrt r and near sums sqrt s+sqrt t (both additive energies are of the two-plus/two-minus type); dyadic comparable ranges and divisor-many factorizations n=jk only change T^epsilon. Summing dyadic defect tails with the Schwartz radial bound is harmless. Since C_n~1/N0 and the kernel amplitude is O(A^2), the resulting contribution is at best
    O_epsilon(T^epsilon [A^2 N0/J + A N0^2/J]).
At N0~J K=T^4 this is T^8, one power of T larger than target. At N0<=T^(7/2) the same rough unsigned estimate is already <=T^(7+epsilon). This last calculation is only the limitation of the unsigned estimate, not a lower bound on the actual dual sum. A successful continuation must use signed equidistribution of the near-cone defect, the factorization n=jk, or another arithmetic mechanism. The exact leading term and correction here provide a precise target, not that proof.
