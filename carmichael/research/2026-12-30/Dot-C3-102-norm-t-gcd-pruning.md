# C3-102 — Power-large gcd(P,t) deletion by a k-congruence

**Status.** Independently cross-checked unconditional restricted-sector estimate; no generic or global improvement.

At the critical \(X=T^{35}\) box, \(a\asymp A=T^4,b\asymp B=T^5,c\asymp C=T^5,m\asymp M=T^7,k\asymp K=T^3,h=ak-m\asymp H=T^6\), with pairwise coprime \(a<b<c\), use
\[
t=1+a^2k=p_0+ah,\quad p_0=am+1,\quad Q=ab+ac+bc,\quad hQ=ts+a,\quad s=b+c,
\quad P=p_0^2+ah=UV
\]
where \(U=hb-p_0>0,V=hc-p_0>0\).

Let \(D=(P,t)\). Since \((a,t)=(h,t)=1\) (the latter follows from \(hQ=ts+a\)), \(P\equiv ah(ah+1)\bmod t\) and \(ah+1=t-am\). Hence
\[
D=(m,t).
\]

For a dyadic \(D\asymp D_0\le K\), we prove
\[
\boxed{N_D\ll_\varepsilon X^\varepsilon ACK/\sqrt{D_0}.}
\]
Indeed \(m\equiv0,t\equiv0,p_0\equiv1,ah\equiv-1\bmod D\). Multiply \(hQ\equiv a\bmod D\) by \(a\) to obtain \(Q+a^2=(a+b)(a+c)\equiv0\bmod D\). Thus split \(D=D_1D_2\) with \(D_1\mid a+b,D_2\mid a+c\) by prime valuations; no coprimality of \(D_1,D_2\) is needed.

Enumerate \(D\asymp D_0\) and all divisor splits in \(O_\varepsilon(X^\varepsilon D_0)\) choices. For fixed \(a,D\), \((a,D)=1\) and \(k\equiv-a^{-2}\bmod D\) give \(O(1+K/D_0)=O(K/D_0)\) choices of \(k\). The larger of \(D_1,D_2\) is at least a constant times \(\sqrt{D_0}\), so the corresponding \(b\) or \(c\) lies in a fixed residue modulo it and has \(O(1+C/\sqrt{D_0})=O(C/\sqrt{D_0})\) choices.

Fixed \(a,b,k\) gives the exact positive identity \(UQ=tb^2+ab+a^2\), since \(U=h(a+b)-t\) and \(hQ=ts+a\). Each divisor \(Q\) determines \(c=(Q-ab)/(a+b)\) and \(U\), then \(h,m\). The other case is symmetric. Thus every fixed \(a,b,k\) or \(a,c,k\) allows divisor-many actual completions. Multiplication yields the asserted estimate.

For \(D_0>K\), fix \(a,k\) and a divisor \(D\mid t\). The \(h\)-congruence \(h=ak-m\equiv ak\bmod D\) has \(O(1+H/D_0)\) choices in its physical interval. Each then determines \(P\), whose factorization \(UV=P\) gives divisor-many \(b,c\). Thus this sector costs
\[
O_\varepsilon(X^\varepsilon AK(1+H/D_0)).
\]
At the wing, for \(D_0>K\), this is at most \(X^\varepsilon(AK+AH)\ll X^\varepsilon T^{10}\).
Therefore for every fixed \(\delta>0\) the sector with \((P,t)\ge T^\delta\) has a strict power saving after summing dyadic ranges. In particular the former \(D\asymp T^2\) borderline is eliminated; there is no need to assume that this gcd has prime support disjoint from other witnesses.

This is an actual-tuple deletion, not a statement about arbitrary relaxed norm factors. It is independent of the generic energy estimates.
