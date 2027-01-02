# A dyadic improvement of the odd-jet center count (internally cross-checked)

This strengthens the number of exceptional mesh intervals. It is not needed by the archived \(278/825\) certificate. Keep the notation and assumptions of [the preceding sparse-center proof](C3-sparse-odd-center-278-over-825.md); all estimates below concern a fixed \(a,b\)-fiber. In particular, the normalized jets satisfy \(F=v\zeta\ne0,\ E=\xi,\ M L^2=E+(n-1)F-p\). For each low-height polynomial put \(T\le |M|<2T\), on dyadic \(T\ge1\). There are \(O(1+\log X)\) such dyads, \(T\ll X^\kappa\), and \(|F|\asymp T L^2\). Constants depend only on degree and fixed dyad ratios subject to the margins below.

**Sharpened lemma.** Suppose \(\kappa>0,\ \gamma\ge\beta,\ \Delta=\gamma-\alpha>0,\ d-\kappa-\beta+\alpha>0\). Let a center be exceptional if it supports any admissible odd-degree polynomial with \(\eta\le 2\beta-n\Delta+\kappa\) and the two integer jets. At most \(O(X^{2\kappa})\) mesh centers per fiber are exceptional. (An \(X^\epsilon\) loss is harmless and is not needed at fixed strictly separated parameters.)

The initial bootstrap of the main note is unchanged: \(M L^2/F=n-1+o(1)\) follows from \(|F|\ge v\), the common value and derivative estimates, and the strict margins. For \(T\le |M|<2T\) this now yields
\[
  |A/F|\ll X^{\kappa-d}/T,\qquad
  E/F=-nV+O(VX^{\kappa-d}/T),\qquad
  p/F=-V^n+O(V^nX^{\kappa-d}/T).
\]
In particular \(|(n-1)v\zeta-ML^2|=|p-E|\ll T L^2 V\). Since \(L^2V/v\asymp X^{\beta-\gamma}\ll1\), for any of \(O(T)\) possible \(M\)'s there are \(O(1+T)=O(T)\) admissible integers \(\zeta\). For each pair \((M,\zeta)\), the normalized exact value is fixed and
\[
 ML^2/F=f(V)+O(VX^{\kappa-d}/T),\qquad f(V)=n-1-nV+V^n.
\]
By \(|f'(V)|\asymp1\) and \(|dc_0/dV|\asymp X^{\gamma+\Delta}\), the eligible centers are in an interval of length \(O(X^{u+\kappa}/T)\). At spacing \(\asymp X^u\), a pair therefore costs \(O(1+X^\kappa/T)\). The union over pairs is bounded by \(O(T^2+T X^\kappa)\) at scale \(T\). Summing a dyadic geometric progression up to \(O(X^\kappa)\) proves \(O(X^{2\kappa})\), uniformly across polynomial choices and including \(\gamma=\beta\). A truncated final interval or integer endpoint has no effect.

For an affordable concave design one may use
\[
 \kappa_2=\min\{3\Delta,\ 3(d-\beta+\alpha)/4,\ 9d/20\}.
\]
Thus \(\kappa_2>0\) guarantees \(\Delta\ge\kappa_2/3,\ d-\beta+\alpha-\kappa_2\ge\kappa_2/3\). For \(\kappa_2\le0\), fall back on the old height. For \(\kappa_2\) less than a chosen arbitrarily small tolerance, use the old height as in the main note so no uncontrolled nonuniform \(o(1)\) is necessary. The population savings \(d-2\kappa_2\ge(2/9)\kappa_2\) pay any curve coefficient \(c_p\le2/9\). More generally one only needs \(d-2\kappa\ge c_p\kappa\). Do not transfer this odd-degree bound to an even leading column without a separate proof.

## Fixed parameter check for \(281/834\)

For precisely the two types \((7,4,4,4)\) and \((9,5,5,5)\), strengthen the cap to \(\min\{4\Delta,\,9(d-\beta+\alpha)/10,\,49d/100\}\). The first two terms give uniform strict margins when the cap exceeds a tolerance; the third gives \(d-2\kappa\ge (2/49)\kappa\). Both allowed curve charts for these types have \(c_p<2/49\), explicitly checked in the code. For other types no strengthened cap is used. In the even type \((4,2,2)\), degree four and distinct value residue, additionally allow \(p=71/50>1\) as the Note 28 curve chart, still chosen uniformly over all vertices for this subcase. There is no new claim about even-degree integrality.

The resulting exact certificate `check_sparse_center_281_834.py` uses parameter width padding \(10^{-7}\), degree cutoff 34, 24,464 types, 18 distinct vertices for the four regions and 37 with the optional additional cut. The smallest parent margins are \(3/278\) at five vertices in each parent region; surface, large-degree and worst curve margins are \(5547/234470000000,\ 16118547594445871/129079852762140000000,\ 50224760070615429787/1807497585295731000000000\), respectively. This is a fixed bound \(281/834=1/3+1/278\) on the inherited analytic hypotheses, not a proven recurrence or uniform limiting argument.
