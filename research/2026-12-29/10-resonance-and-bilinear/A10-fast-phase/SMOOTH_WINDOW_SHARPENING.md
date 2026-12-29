# A10 addendum: polynomial beat localization using an even convolution window

This strengthens (1) of **ANNULAR_BEAT_AND_HAAR.md**. Keep its hypotheses and notation, and choose $K$ so $q^K\le(2K+1)^{-J}/2$. Set $c_0=\beta_K^J$, $\Delta=c_0-q^K>0$, $D=\Delta/(1-c_0)$. If $D>1$, the hypotheses are inconsistent, since all averaged kernel values have magnitude at most one; assume $D\le1$. There is $0\ne k\in\mathbb Z^J$, $\|k\|_\infty\le K$, with $\nu=k\cdot g$ satisfying
\[
 \cos(s\nu)\le-D,\quad
 \frac{\pi}{2s}<\frac{\arccos(-D)}s\le|\nu|
 \le\frac{e}{h}\big(2+\log(1/D)\big)
 \le\frac e h\big(2+\log2+J\log(2K+1)\big).                 \tag{A10.2}
\]
In contrast to the rectangular-window bound $1/(hD)$, the frequency cutoff grows **logarithmically** in the inverse Fourier deficit. For fixed gap $q<1$, the positive height cutoff on the right is $O((1+J\log(2J))/h)$; the integer coefficients can also be taken of size $O_q(J\log(2J))$. These are distinct controls. The lower bound and the exclusion of exact or vanishing beat frequencies remain valid.

**Proof.** For even $m\ge2$, let $\mu_m$ be the distribution of $T=s+\sum_{\ell=1}^m U_\ell$, with independent $U_\ell$ uniform on $[-h/m,h/m]$. Its support is contained in $I$, so the pointwise upper bound $P_K(Tg)\le q^K$ from §1 is valid. Independence is only a device for building a deterministic convolution kernel, not a statistical hypothesis on zero ordinates. Integration of a character gives
\[
 \operatorname{Re}\int e^{i\nu t}\,d\mu_m(t)
 =\cos(s\nu)\operatorname{sinc}(h\nu/m)^m =:\mathcal K_m(\nu).
\]
The same finite nonnegative Fourier coefficients thus give some $k$ with $\mathcal K_m(k\cdot g)\le-D$. Since $m$ is even, its second factor lies in $[0,1]$; hence $\cos(s\nu)\le-D$ and $s|\nu|\ge\arccos(-D)>\pi/2$ (the first nonnegative argument satisfying the cosine inequality is $\arccos(-D)$). For $\nu\ne0$, $|\mathcal K_m(\nu)|\le\min(1,(m/(h|\nu|))^m)$. It follows that $|\nu|\le mD^{-1/m}/h$. Choose the smallest positive even integer $m\ge\log(1/D)$; then $m\le 2+\log(1/D)$ and $D^{-1/m}\le e$. Also $D\ge\Delta\ge (2K+1)^{-J}/2$ by the choice of $K$. These inequalities prove (A10.2). The witness need not be the same as for the rectangular window.

For an explicit economical integer radius, write $\lambda=-\log q\in(0,\log2)$, $T_0=4J/\lambda$, and take $K=\lceil T_0\log(2T_0)\rceil$. For $T_0>2$ one has $2K+1\le 2T_0\log(2T_0)+3\le(2T_0)^2$ (use $\log(2T_0)\le T_0$). Thus $J\log(2K+1)+\log 2\le4J\log(2T_0)\le\lambda K$, which gives the required deficit bound. ∎

**Weighted strengthening.** Set $m$ to the smallest positive even integer $\ge\log(2/\Delta)$. At least $\Delta/2$ of the coefficient mass $\sum_{k\ne0}c_k$ (absolute mass, not a count of distinct heights) lies on vectors satisfying
\[
 \cos(s\nu)<0,\qquad
 \pi/(2s)<|\nu|\le e(2+\log(2/\Delta))/h .
\]
Indeed the total negative contribution in the averaged Fourier expansion is at least $\Delta$. Outside that outer range the decay estimate makes every absolute kernel value at most $\Delta/2$; near zero or where $\cos(s\nu)\ge0$ there is no negative contribution. Inside, its magnitude is at most the associated coefficient mass.

**Scope.** This improvement makes the height window polynomial in effective dimension for fixed phase gap; it does not make the number of candidate integer combinations polynomial or prove any exclusion for actual zeros. The explicit $1/\log X$ rescaling of signed sums of ordinates in §3 of the main note still presupposes a legitimate finite positive packet. No random model, density conjecture or unexplained passage to limiting zero sums is used.

**Exact-rational version.** For any integer $r\ge1$ with $2^{-r}\le D$, let $m$ be the smallest positive even integer $\ge r$. Then $D^{-1/m}\le 2$, giving the simple cutoff $2m/h$ with no transcendental evaluation. The companion verify_window.mjs checks this power inequality on a finite range and checks the sign and normalization of a discrete analogue of the convolution multiplier on the cyclic group of order six. These finite checks do not substitute for the proof on the real line.
