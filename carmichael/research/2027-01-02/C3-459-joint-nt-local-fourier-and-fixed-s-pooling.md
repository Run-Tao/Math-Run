# Prime-pair exact four-coordinate Fourier support, and true t-pooled fixed-s trace

January 2, 2027. Selected branch of the actual direct DISTINCT low-gcd pair problem: two different prime labels R=a1,E=a2, L=RE, with q=bc units at L, s=b+c unit at L, n unit at L. This is an exact local theorem and a t-pooling operation for the true modular factor. It does not estimate the full signed mean or assert that arbitrary external b,c-dependent weights are smooth.

## 1. Earlier exact local transform and its higher-digit dependence

Write e_d(x)=exp(2πix/d). For unit t mod L impose qt≡R−E mod L. Let q0 denote the unique prescribed unit residue, and d=(qt−R+E)/L. The reciprocity decomposition of the genuine joint anchor is the product of the shared inverse-square e_s(−n (Lb²)^−1 mod s), real correction factors, and the following local factor F=F_R F_E:
[
F_R=1_{qt\equiv R-E (R),,p\nmid bs c}\,e_{R^2}(n\overline E\overline q)\,
 e_R(n\overline E(\overline s\overline q-s\overline q^2)),
]
where p=R in the unit mask, and
[
F_E=1_{qt\equiv R-E (E),,p\nmid bs c}\,
 e_E(n\overline R(\overline R\overline q+\overline s\overline q-s\overline q^2-d\overline q)),
]
where p=E in the second mask. Bars are at the modulus of their character. These factors are periodic in b,c modulo R² and E² respectively. Set each factor to zero off the stated unit masks for b,c,s,t,n. In F_E the quotient d mod E is well defined from q,t modulo E²; it uses division by E followed by multiplication by the unit Rbar_E. In F_R no t-lift appears. Both are true factors of the full reciprocal modular expression, not extra factors.

Let C_R(k_R,l_R;n,t) and C_E(k_E,l_E;n,t) be the normalized two-variable Fourier transforms in b,c of these factors. The already independently reviewed flat support computation shows exact magnitude p^-2 on the single compatible base pair:
[
 k_R l_R\equiv n^2 \overline E^2\overline q_0^3\pmod R,
\qquad
 k_E l_E\equiv n^2t^2\overline R^4\overline q_0\pmod E,
]
with k_p,l_p,k_p+l_p units. All other coefficients vanish. At each p the base pair is b0≡−l_p/A_p,c0≡−k_p/A_p, where A_R=n\overline E\overline q_0², A_E=nt\overline R²\overline q_0.

The following higher-digit dependence is exact:
[
C_R(n+RN,t)=C_R(n,t)e_R(-N t\overline E^2),\quad C_R(n,t+R)=C_R(n,t),
]
[
C_E(n+E,t)=C_E(n,t),\quad C_E(n,t+ET)=C_E(n,t)e_E(-n T\overline R^2).
]
The k_p,l_p arguments are suppressed. At R, the n-lift changes only the leading reciprocal term, by e_R(N Ebar q0bar)=e_R(−N t Ebar²). At E, the t-lift changes d by qT Rbar modulo E, so its phase change is e_E(−n T Rbar²). Unit masks and the prescribed q0 do not change under these lifts.

## 2. Joint normalized complete Fourier transform in b,c,n,t

The complete periodic local factor F is periodic in b,c modulo D=L², in n modulo N0=R²E, and in t modulo T0=RE². Its normalized four-variable Fourier transform is at frequencies (k,l,h,j) with these four moduli and negative Fourier sign. By ordinary CRT:
[
k_R=k\overline{E^2}_{R^2},\ l_R=l\overline{E^2}_{R^2},\
h_R=h\overline E_{R^2},\ j_R=j\overline{E^2}_R,
]
[
k_E=k\overline{R^2}_{E^2},\ l_E=l\overline{R^2}_{E^2},\
h_E=h\overline{R^2}_E,\ j_E=j\overline R_{E^2}.
]
The R transform after completing b,c is
[
R^{-3}\sum_{n\bmod R^2,t\bmod R}C_R(k_R,l_R;n,t)
e_{R^2}(-h_R n)e_R(-j_R t).
]
Split n=n0+RN. Summing N forces h_R≡−t Ebar² mod R, so globally t≡−hE mod R and h must be a unit mod R. On this support the earlier cubic relation gives at most two n0 roots mod R, since t is now fixed and unit. Each root contributes a unit phase of magnitude R^{-3}·R·R^{-2}=R^{-4}; before combining the roots no hidden cancellation is used.

Likewise the E transform is
[
E^{-3}\sum_{n\bmod E,t\bmod E^2}C_E(k_E,l_E;n,t)
 e_E(-h_E n)e_{E^2}(-j_E t).
]
Split t=t0+ET. Summing T forces j_E≡−n Rbar² mod E, hence globally n≡−jR mod E and j must be a unit mod E. There are at most three unit t0 roots modulo E by the cubic relation with n fixed. Each root contributes a unit phase of magnitude E^{-4}. Thus the complete four-variable transform is zero unless
[
(k l(k+l),L)=1,\quad(h,R)=(j,E)=1.
]
On the remaining support its magnitude is at most **6/L⁴**, as an explicit sum of at most six packets of magnitude L^-4. Additional power-residue and unit base-mask tests can make it zero. This is valid also in small characteristic, with at most two and three roots respectively; empty s-unit supports give zero.

This conclusion is a local transform of the genuine modular factor on unit n,t. It excludes the moving-s inverse-square, physical interval masks, physical gcd(b,c), and the high universal raw gcd(V,n) cut. It cannot be interpreted as a completed estimate of the actual coupled signed mean.

## 3. The directly usable fixed-s t-pooling identity

Fix one actual positive s, unit modulo L, and put c=s−b. The local factors above restricted to this line are periodic modulo D=L² in b. For each fixed t,n, let C_s(m;n,t) be their normalized 1D Fourier coefficient. On the regular local branches, the roots of b(s−b)≡q0 mod p are at most two, distinct, and their lift characters force
[
m_p\equiv -A_p(s-2b_0)\pmod p,
]
where m_R=m Ebar² mod R² and m_E=m Rbar² mod E². The two classes are disjoint for regular roots, hence exact normalized magnitude 1/p per compatible root. On a singular root the two-variable lift still gives the stated derivative relation; there is only one base root, with the same magnitude 1/p on m_p≡0 mod p. (No odd-prime quadratic Gauss sum is needed here, because the local modulus is p² and the b lift is linear.) Thus on all roots the resulting global C_s has magnitude 1/L whenever its base-pair root tests hold, and is zero otherwise. The true s-unit mask is retained.

Squaring the necessary derivative relation gives
[
 m^2\equiv n^2 E^2\overline q_0^4(s^2-4q_0)\pmod R,
\qquad
 m^2\equiv n^2t^2\overline q_0^2(s^2-4q_0)\pmod E.
]
Substitute q0=(R−E)/t and combine:
[
\boxed{(R-E)^2m^2\equiv n^2t^3(s^2t-4(R-E))\pmod L.}
]
The coefficient of t^4 is n²s², a unit at both primes. Hence for fixed s,n,m the true t lies in at most sixteen residue classes modulo L, even on a singular discriminant branch. On |t|≪T≪L there are O(1) such t, uniformly; if the ratio T/L is merely bounded, the bound is O(1+T/L). For any bounded scalar t coefficient α_t,
[
\left|\sum_{0<|t|\ll T}\alpha_t C_s(m;n,t)\right|\ll L^{-1}.
]
This is a genuine fixed-s harmonic pooling rule. The actual shared factor e_s(−n (Lb²)^−1), small real corrections in the R-anchor chart, coefficient \hat w(nM/(qL)) and high raw gcd(V,n) cut depend on b,c=s−b,n,a-labels but not t. The t interval can be enlarged with a bounded positive cutoff on the original nonnegative primal anchor before splitting low/high Fourier modes; discard the optional |d|<M difference mask in that enlargement. Thus the exact local pooled t sum can actually be used inside the signed sum; it is not merely a support law for unrelated coefficients. The primal supports for different t modulo L are disjoint (qt uniquely fixes t), so no stronger global orthogonality is inferred merely from this fact. No arbitrary t-dependent arithmetic mask is removed at the signed stage.

The quartic pooling does NOT establish the required direct bound. The moving-s factor and raw gcd projection remain an arithmetic weight, and its Fourier transform does not have a known small enough L¹ norm. Completing b and n also requires retaining the coupled shared-s inverse-square phase; isolated local absolute completion cannot be multiplied into a claim of the missing cancellation.

Independent audit requested on §§1–3.


Independent internal mathematical examination completed, stated local scope FULL PASS. No full coupled signed estimate or endpoint proof; external human review pending.
