# C3-117: Near-rational full carry correlations and actual short-carry tuples

**Status:** independently AI-reviewed restricted estimates, 31 December 2026. A continuation of [C3-114](C3-114-dirichlet-averaged-high-gcd-energy.md), now involving subsets of the full carry-pair count rather than a normalized large-gcd spectral slice.

## Setup

Use \(a\asymp A,\ C=A^{5/4},\ b,c,s=b+c\asymp C\), with the same unit conditions and retention \(R(s)\le A^\rho,(a,s)\le A^\gamma\), \(t=s_\perp,w=s/t\le W=A^\omega,\ \omega=\gamma+\rho<1/4\). Let
\[
 D=bc,\quad B=[b^{-2}]_t,\quad H_0=[-aB]_t,\quad
 F=[(s+a)Q^{-1}]_{a^2t}=H_0+tz,\quad Q=D+as.
\]
Let \(V=A^v,E=A^{-e}\) for fixed \(v,e\ge0\) and \(v+\omega<5/2\).

## 1. Restricted full pair count

For primed and unprimed entries write \(\zeta=B/t-B'/t'\), \(\Delta=wD'-w'D\). Let \(P_{\rm full}^{\rm rat}(a)\) count ordered pairs across all \(s,s'\) at fixed \(a\) with \(z=z'\bmod a^2\), and some \(1\le q\le V,\ u\in\mathbb Z\) satisfying \(|q\zeta-u|\le E\). Then
\[
 \sum_{a\asymp A} P_{\rm full}^{\rm rat}(a)
 \ll_\varepsilon A^\varepsilon[(V+AE)(C^2W^2V^2+C^4EV)+AC^2W]. \tag{1}
\]
Equivalently the exponent is
\[
 \max\left\{\max(5/2+2\omega+2v,\ 5+v-e)+\max(v,1-e,0),\ 7/2+\omega\right\}.
\]
This is a restricted subset of the full cross-carry energy, with no Fourier normalization.

Proof. A full collision implies a low-digit collision. By C3-114 exactly,
\[
 |r-a\zeta|<1,\quad a\mid rDD'-\Delta
\]
for an integer \(r\). Fix \(b,c,b',c'\) and \(w\mid s,w'\mid s'\); then \(t,t',\zeta,\Delta,D,D'\) are fixed. For any chosen witnessing \(q,u\), \(n=qr-au\) is an integer with \(|n|\ll V+AE\), and \(a\mid nDD'-q\Delta\). For \(\Delta\ne0\) this dividend cannot vanish because \(|n|=q|w/D-w'/D'|\ll A^{v+\omega-5/2}<1\) would give \(n=\Delta=0\). Divisor counting gives \(O_\varepsilon((V+AE)A^\varepsilon)\) choices of \(a\) per group. If \(\Delta=0\), choose \(b,c,w\) in \(C^2A^\varepsilon\) ways and \(w'\le W\); then \(D'=Dw'/w\) permits only divisor-many \(b',c'\). Allowing every \(a\) costs \(AC^2WA^\varepsilon\).

Count near-rational groups. Choose first \(b,c,w\) in \(O_\varepsilon(C^2A^\varepsilon)\) ways. For \(q\le V\), \(u\) has \(O(q)\) possibilities since \(|\zeta|\le1\). Fixing \(q,u\) confines the reduced fraction \(B'/t'\) to an interval of length \(O(E/q)\). Dyadically \(t'\asymp D_t\), \(C/W\ll D_t\ll C\); distinct reduced fractions have spacing \(\gg D_t^{-2}\), hence \(O(1+D_t^2E/q)\) possible fractions. A fixed reduced fraction determines \(B',t'\). Each such fraction has \(O(C/D_t)\) choices of \(w'\) with \(w't'\asymp C\), and \(O_\varepsilon(A^\varepsilon C/D_t)\) choices of \(b'\): a unit inverse-square congruence has at most \(4\cdot2^{\omega(t')}\) residue roots, including the 2-primary case, then lift within the physical interval. Thus the group count per first entry and \(q,u\) is \(\ll_\varepsilon A^\varepsilon(W^2+C^2 E/q)\), including divisor and dyadic losses. Summing the \(O(q)\) numerators for all \(q\le V\), and first entries, yields \(A^\varepsilon(C^2W^2V^2+C^4EV)\). Multiplying by the divisor bound (and adding the exceptional groups) proves (1). Multiple witnesses merely overcount, never undercount.

Examples:
- \(v=\kappa,\ e=1-\kappa,\ 0<\kappa<1/4\) gives \(A^{4+3\kappa+\varepsilon}\). With \(\kappa=1/4-\xi\) the margin below \(19/4\) is \(3\xi\).
- For bounded denominator cutoffs (\(v=0\)), \(e>5/8\) also gives strict saving below \(A^{19/4}\).
- For exact rational \(\zeta\) with reduced denominator at most \(A^{3/4-\xi}\), use \(v=3/4-\xi\) and choose \(e\) arbitrarily large, in particular \(e\ge\max(1-v,1/4+2v+\xi)\). The exponent is at most \(19/4-\min(\xi,3\xi-2\omega)\) for \(\omega<3\xi/2\). The actual short-carry transfer has an additional small retention loss \(\omega\); any margin used there must exceed that loss.

## 2. Single-entry actual near-rational deletion

For an actual tuple \(hQ=(1+a^2k)s+a\), the short positive \(h\) equals \(F=H_0+tz\) canonically because \(h\ll A^{3/2}\ll a^2t\). Put \(J=A^{1/4+\omega}\), and consider those tuples for which \(1\le q\le V,\ |qB/t-u|\le E\). Then their total count satisfies
\[
 \ll_\varepsilon A^\varepsilon (W^2V^2+C^2EV)(VJ+AE). \tag{2}
\]
Indeed \(H_0=-aB+t\lceil aB/t\rceil\) exactly; set \(r=z+\lceil aB/t\rceil\). Then \(h=tr-aB\), \(|r-aB/t|=h/t\ll J\), and the same CRT identity gives \(r=wD^{-1}\bmod a\). Put \(n=qr-au\), so \(|n|\ll VJ+AE\) and \(a\mid nD-qw\). This dividend is nonzero since \(0<qw\ll A^{v+\omega}\ll D\asymp A^{5/2}\). Fixing \(b,c,w,q,u\) permits only \(O_\varepsilon((VJ+AE)A^\varepsilon)\) choices of \(a\) by divisor counting. Each actual \(h,k\) is then unique. The reduced Farey fraction/preimage count above, with no first-entry cost, gives \(\ll_\varepsilon A^\varepsilon(W^2V^2+C^2EV)\) entry groups. This proves (2).

In particular take \(v=3/8,\ e>1/2+\omega\). The exponent in (2) is
\[
 \max(2\omega+2v,\,5/2+v-e)+\max(v+1/4+\omega,\,1-e)
 =\max(11/8+3\omega,\,7/2+\omega-e)<3.
\]
This is a genuine actual-tuple deletion on those near-rational first entries, not just a normalized Fourier bound, since \(\omega<1/4\). Strict margins persist in a small open logarithmic neighborhood.

## Scope

The pairs/entries outside every listed small-denominator approximation remain uncontrolled. The elementary estimates above do not establish a saving for the generic full energy and do not improve the global candidate \(12/35\). Analytic proof checked independently; no complete Lean formalization or external human review is claimed.
