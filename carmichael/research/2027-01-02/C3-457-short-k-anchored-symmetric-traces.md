# Conic short-k anchor for the direct pair target: symmetric lifted local reciprocals

2027-01-02. DRAFT independent hybrid reduction, not a proof of the high signed mean. It uses the verified C3-448 direct low-pair target and the Energy universal frequency-gcd projection, together with the exact conic elimination from the distinct-pair note. Unlike the m or joint m anchor, the variable in the smooth window is the actual integral DeltaK, of width K=M/A; the leading local squares of both labels are reciprocals of q with opposite signs and no anchor selection.

## 1. Exact anchor and the direct target

Use C3-448 notation: actual full low-gcd pair a1=alpha, a2=beta with q=bc,s=b+c,L=lcm(alpha,beta), r=gcd(alpha,beta), actual t=(alpha beta(m2-m1)+alpha-beta)/q. Write P=alpha beta (product, not L), u=beta-alpha, d=m2-m1, DeltaK=k2-k1, K=M/A. The necessary difference set D_pair retains all actual necessary masks of C3-448 and has #D_pair(r)<<X^eps D0/r³ with D0=T_bound(A²+Q)~A²M. It does not presume the m anchor.

Exact conic identity from full pair:
 q | P t s²+[u(alpha+beta)-P² DeltaK]s+P u.
Since q is coprime to alpha,beta,s, this is equivalent to the modular congruence
 DeltaK == Phi := t s overline(P)_q + overline(alpha)_q² - overline(beta)_q²
                       + (overline(alpha)_q-overline(beta)_q) overline(s)_q mod q.   (1)
This is not a substitute sufficient full-equation condition if the other reconstructed congruences are dropped. It is necessary for each actual pair. Since |DeltaK|<<K, use a fixed smooth nonnegative even w>=1 on its normalized support interval. The window
 W_K=(K/q) sum_n w_hat(nK/q) e_q(n Phi)                         (2)
majorizes the actual pair count on D_pair. Each actual pair has its unique t and common (b,c), and each a fixes its m,k, so no hidden multiplicity. Periodic extra lifts only enlarge. K>0 is power scale, not required to be an integer; empty constant-sized boxes harmless. The target remains Sdir=X^(2/3)/Q, sufficient by C3-448 direct Cauchy transfer.

The relation u m1=s t+alpha d-P DeltaK shows that for unit u modulo q this is the affine transform of the old q-only m anchor, not an independent randomness condition. One may even use an adaptive shifted window centered at (s t+alpha d)/P and of width |u|M/P, with sign according to ordering, but this note uses the simpler uniform window (2). K is smaller than M by A; the tradeoff is the longer raw n range q/K.

## 2. Universal raw gcd projection transfers exactly

Put Fdir=X^(2/3)/D0, V=q L lcm(L,s), as in the reviewed Energy universal clip. V is positive polynomial height and contains q, alpha²,beta²,P,alpha s,beta s as actual divisors, including overlap. For exact r, select e_V=V/gcd(n,V) <=c Fdir V r²/Q. The elementary Fourier coefficient sampling on (2) gives absolute mass per tuple <<X^eps (K/q+c Fdir r²/Q). Thus summing #D_pair(r)<<X^eps D0/r³ costs <<X^eps Sdir, since K<=M and AM<=X^(1/3), and sum r^-1 logarithmic. The residual has
 gcd(n,V)<Q/(c Fdir r²).
As in Energy's reviewed calculation Q/Fdir<<A on surviving boxes; choose fixed c large. Hence e_i=a_i/gcd(n,a_i)>4r² and both excesses e_i/gcd(e_i,r)>4r. This raw conductor projection is on n only; it does not allow us to impose new gcd masks on positive conic labels independently.

## 3. Exact reciprocated symmetric quadratic phase

Apply standard exact integer reciprocity to each inverse in (1), treating overline(a)^2 as overline(a²). Obtain modulo 1
 Phi/q == -t s qbar_P/P
           - qbar_(alpha²)/alpha² + qbar_(beta²)/beta²
           - qbar_(alpha s)/(alpha s) + qbar_(beta s)/(beta s)
           + R,
 R=(1/q)[t s/P+1/alpha²-1/beta²+1/(alpha s)-1/(beta s)].    (3)
This is the ENTIRE modular phase, not multiplied by the old q/L terms. Retain the exact real factor e(nR). On n<<X^eps q/K after smooth tail deletion, |nR|<<X^O(eps)(A/B+1) by T_bound s/(P K)~A/B; the same holds for fixed-order normalized derivatives on the actual smooth dyads. No deletion of this phase is necessary.

On gcd(s,L)=1, the shared s factor in (3) has numerator (beta_bar_s-alpha_bar_s) qbar_s, i.e. with q=-b² mod s it is u overline(P)_s overline(b²)_s (up to consistent CRT sign). Its numerator is not necessarily a unit, since u can share primes with s. This is a disadvantage relative to the reviewed joint m anchor's s-unit factor; the advantage is complete symmetry of the two highest local-label square terms.

## 4. Both actual local prime-power traces are flat lifted hyperbolas

Restrict to the true coprime-s branch gcd(s,L)=1. Let p contribute to the excess of either of the two labels, with exponent a=v_p(chosen a_i)>g=v_p(other), nu=v_p(n)<a-g. All such p odd since b,c p-units and gcd(s,L)=1. The exact necessary difference congruence q t==alpha-beta mod P r gives v_p(t)=g and
 q==q0 mod d0=p^(a+g)
with q0 p-unit. Put D=p^(2a-nu), E=p^(a-g-nu)>1. In (3) the chosen square term gives unique highest p-primary denominator p^(2a), coefficient A' a p-unit after n and CRT, with sign minus for alpha and plus for beta. Important: the other square term may have exponent 2g>a, but q mod d0 is fixed and 2g<=a+g, so its p-primary contribution is a fixed constant on this actual q branch. The t s/P term has effective denominator at most p^(a-nu) because v_p(t)=g, with qbar fixed on the branch. The alpha s,beta s terms depend periodically on b,c mod p^(a-nu), since s is a p-unit. Consequently the exact local factor, absorbing constants, is
 F(b,c)=1_{bc==q0 mod d0} e_D(A' overline(bc)_D) B(b,c),      (4)
where B is the actual lower-modulus phase and the s-unit mask, periodic in b,c mod p^(a-nu), of absolute value one on allowed mask and zero outside. No arbitrary independent coefficient is inserted.

The lifted Fourier calculation is the genuine anchor inverse calculation of reviewed Energy note, but now at either label. For q=q0+d0 z mod D, inverse qbar=q0bar-d0 z q0bar² since d0² divisible D. For b p-unit, c=(q0+d0 z)bbar_D. B is independent of the z lift. The normalized transform is exactly
 Fhat(k,l)=(E/D²)e_D(A' q0bar)
  sum_{b mod D unit, l bbar == -A' q0bar² mod E}
       B(b,q0 bbar)e_D(-k b-l q0 bbar).                     (5)
It is zero unless l is a unit. Let h=floor(log_p D/2); E<=p^h and p^(a-nu)<=p^h. The stationary equation k b²==l q0 mod p^h requires k unit and, with b constrained to the prescribed nonzero class mod E,
  k l == A'^2 q0^(-3) mod E.                              (6)
For p odd there is exactly one stationary root lifting that nonzero class on each support pair (6). B is constant on the stationary lift class. The elementary linear lift for even log_p D and quadratic unit Gauss lift for odd exponent give normalized magnitude exactly E/D^(3/2) if the base mask (including s-unit) holds, and zero if it fails. This is precisely the same local inverse trace calculation for either chosen label; no non-anchor difference-quotient term is needed. The constant in (6) is from the actual reciprocal q phase, hence different from the old non-anchor carry constant. One must not multiply the isolated local gains to claim a global bound.

The fixed-s sparse harmonic support follows similarly by linearizing q=b(s-b) around a base root b0: k==-A' q0bar²(s-2b0) mod E and k²==A'^2 q0bar^4(s²-4q0) mod E. On regular roots p∤(s-2b0) the prior fixed-s L1<=2 calculation applies separately. No fixed-s mean is asserted.

## 5. Remaining gap

A bound O(X^eps Sdir) for the surviving signed short-DeltaK sum in (2) would prove the direct pair target and endpoint after C3-448. It now has the exact universal gcd clip, two symmetric genuine leading-square local reciprocal traces on coprime s,L, and a shared inverse-square s factor whose numerator can be nonunit. The individual local supports, however sharp, do not estimate the global signed coupling across varying actual b,c,T,a_i,n. The longer frequency q/K and the nonunit shared factor are real costs. This is an alternative anchor reduction, not an independent probability model or a proof of cancellation.


Independent internal mathematical examination completed, stated local scope FULL PASS. No full coupled signed estimate or endpoint proof; external human review pending.
