# Common H anchor for actual full off covariance: exact g-period factorial L²

January 2, 2027. Positive projection for a selected low common-q-gcd range, not a proved nonzero harmonic estimate. Unlike the independently reviewed full high-g translation result (g≫M), here H is NOT unique from the g congruence alone. We retain exact physical q=bc,s=b+c, coprime factor rows, r=1 coprime a labels, signed raw difference congruence; omit the weak lifts positively in the enlarged population. No use of free independence of local factors.

## 1. Exact actual H CRT condition

Fix \(a_1,a_2\) distinct coprime positive labels, \(L=a_1a_2,d=a_2-a_1,H_a=a_1+a_2\), a labels units q q'. Let g be the actual gcd(q,q') for the true distinct off tuple; in the positive raw enlargement fix a divisor g of both products and DO NOT require gcd exactly g, so that the raw row families factor. Write q=g u,q'=g v, P0=g u v in the algebra below. Even if gcd(u,v)>1 in the enlargement, P0 is an integer unit L and all formulas defining the CRT residues remain valid; the exact off tuples are its subset. Put
\[
 qt+d=L\delta,\quad q't'+d=L\delta',\quad
 \Delta=\delta-\delta'=g Z,\quad t,t'\ne0,\quad |t|,|t'|\lesssim T.
\]
Indeed Lδ≡Lδ'≡d modg (L is unit g), so Δ is divisible g. On actual full rows let \(H_i=m_i-m_i'\). Then the weak q-only residues give \(H_i\equiv\bar s'_g-\bar s_g\pmod g\), and the actual identity \(H_2-H_1=\Delta\).

Full local a_i integrality gives
\[
 a_i\mid qq' H_i+q's-q s',\qquad
 H_i\equiv (u s'-v s)\bar P_{0,L}\pmod{a_i}.
\]
Here division by g is valid modulo a_i, not as a simultaneous modulus assumption. Define \(\Delta_{\rm CRT}\) by residues 0 mod a1 and Δ mod a2. Thus H1 lies in the exact necessary CRT class
\[
 H_1\equiv\bar s'_g-\bar s_g\pmod g,\qquad
 H_1\equiv(u s'-v s)\bar P_{0,L}-\Delta_{\rm CRT}\pmod L.   \tag{1}
\]
As usual g,L are coprime. This holds with both true full lifts, not conversely asserted for the raw enlarged physical rows. The genuine signed H1 is bounded O(M).

## 2. Exact phase factorization as a physical L²

At fixed g and a pair choose the common residue \(\delta_0\bmod g\) with \(L\delta_0\equiv d\bmod g\) (use the representative in [0,g) for g>1). On every raw row define the integer \(j=(\delta-\delta_0)/g\), and \(J(j)\) by its CRT residues 0 mod a1 and j mod a2. Then \(\Delta_{\rm CRT}\equiv g[J(j)-J(j')]\bmod L\).

CRT of (1), with the factor \(\bar g_L\) and \(\bar L_g\) in the respective local numerator phases, and \(qbar_L=-t dbar_L\), gives exactly
\[
 e(n H_*/(gL))=F_g(R;n)\overline{F_g(R';n)},\quad
 F_g(R;n)=e_g(-n\bar L_g\bar s_g)
           e_L(n[\bar g_L\bar d_L s t-J(j)]) .                \tag{2}
\]
Indeed (u s'−v s)P0bar = s' q'bar−s qbar = dbar(s t−s' t') modulo L; the Δ term splits by row as just displayed. This is a genuine factorization across rows with the SAME fixed a pair,g. It does not separate the local factors inside a row or assume independent short lift parameters.

Let \(\mathscr R_g\) be the finite raw physical rows q multiple g (actual b,c and original dyads), signed t satisfying qt+d=Lδ, retaining a-units and relevant one-row physical masks if needed. Each q has at most one t in the short signed window up to fixed constants since T≪L. Given fixed a pair,g, a positive smooth majorant w(H/M) for the signed H1 interval yields exactly
\[
 \sum_{\substack{R,R'\in\mathscr R_g\\R\ne R'}}
      \sum_{H\equiv H_*(R,R')\ (gL)} w(H/M)
  =\frac{M}{gL}\sum_n\widehat w(nM/(gL))
        \left(\left|\sum_{R\in\mathscr R_g}F_g(R;n)\right|^2
                        -|\mathscr R_g|\right).               \tag{3}
\]
Here H_* is the CRT class defined in (1) for RAW rows (using the physical parameters and δ's); t,t' may have either sign. The subtracted diagonal is exact because R=R' gives H_*=0 and |F_g|=1, and no arbitrary cross mask has been inserted on the right. If true selected off pairs have additional masks or gcd exactly g, dropping those cross masks positively in the left-hand majorant is allowed; the resulting raw product and explicit identical-row subtraction on the right are what is factorized. Do not treat a retained arbitrary nonseparable signed cross mask as still a square. A smooth positive bump can be chosen compact with \(\widehat w\ge0\) if desired by a scaled self-convolution, but does not by itself bound the signed off difference in (3).

The harmonic length is \(N_g=gL/M\) (cap \(Z^{8+\gamma}\) for g~Z^gamma). Because the underlying physical q,s factors are genuine, the g-local component still has the actual inverse-square \(\bar s_g\) over a divisor of bc with s unit g. The L-local component is now linear in \(s t\) and the exact affine lift j, not the earlier full q-modulus inverse-square character. They remain coupled by the actual raw q,t congruence.

## 3. Raw population and genuine zero-mode ledger

For fixed a pair,g, raw δ values are \(\delta_0+g j\) in an O(M) range, so there are O(1+M/g) such integers. Given δ, the nonzero integer \(L\delta-d=g u t\) determines divisor-many u,t, and q=g u has divisor-many actual physical factorizations. Thus
\[
 |\mathscr R_g|\ll_\epsilon X^\epsilon(1+M/g).
\]
For each dyadic G, \(\sum_{g\sim G}|\mathscr R_g|\ll X^\epsilon M\), because the total number of raw (q,s,t) at fixed a pair is \(O_\epsilon(X^\epsilon T(1+Q/L))=O_\epsilon(X^\epsilon M)\) and each q has divisor-many g. Therefore
\[
 \sum_{a_1,a_2}\sum_{g\sim G} |\mathscr R_g|^2
 \ll X^\epsilon A^2 M(1+M/G).
\]
For G≲M, the zero mode of (3), bounded even if the diagonal is kept in that individual term, is at most
\[
 \frac{M}{G L}\,X^\epsilon A^2 M^2/G
   \ll X^\epsilon M^3/G^2.
\]
At cap the exponent is \(54-2\gamma\); hence this positive zero contribution is already ≤Z^42 for G≥Z^6. This is useful in the remaining generic low-g range up to Z^10 (the larger G0 self-consistent deletion covers true off tuples with g≥Z^10 because g|G0). For g<Z^6 the weaker raw zero population is itself too large for this target.

The complete nonzero signed factorial mean of (3) is OPEN. No estimate is inferred from separate g and L completions. In particular the g component can have all cofactor lengths larger than its local moduli in these boxes, but the actual L phase and t congruence are coupled, so a complete g mean cannot be inserted independently.

## 4. Exact relation to the original full joint-anchor residue

Let \(r_R\bmod qL\) be the raw full joint m-anchor residue for this physical q,s,t: \(r_R\equiv-\bar a_1-\bar s\pmod q\), \(r_R\equiv-s\bar q_L-\delta_{\rm CRT}\pmod L\) with \(\delta_{\rm CRT}=0\bmod a_1,\delta\bmod a_2\). It is defined even on raw rows without an actual m hit. The row phase (2) equals \(e_{gL}(n r_R)\) times a constant phase depending only on fixed a pair,g. To check, its combined numerator f has \(f\equiv-\bar s_g\equiv r_R+\bar a_{1,g}\pmod g\), and \(f\equiv \bar d_L s t-gJ(j)\equiv r_R+J_{\delta_0}\pmod L\) where \(J_{\delta_0}\) has residues 0 mod a1 and δ0 mod a2. We used \(qbar_L=-t dbar_L\) and \(\delta_{\rm CRT}=J_{\delta_0}+g J(j)\). The two constant shifts combine by CRT and cancel in a row-pair difference. Thus the H anchor is also the genuine difference of original full anchor residues projected to the common modulus gL. This exact transport shows why direct completion is not an independent density and why the required true cross-row phase spacing is still the main challenge.

Independent review requested for (1),(2),(3), diagonal subtraction and exact gcd enlargement, raw population and zero scales, and the projection relation in §4. No high bound or global endpoint claimed.
Internal independent mathematical AI review passed the stated scope; no full signed transfer or external peer review is claimed.
