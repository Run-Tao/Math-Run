# Wave16 first-residue center near-pair bound: Gemini handoff audited and strengthened

January 1, 2027. Gemini's Wave16 handoff proposed a restricted near-pair estimate using primitive h/(am) and the exact h/(am+1) center. The original conditional count is correct after orienting dyads by their larger gcd; the coordinating reviewer supplied a stronger denominator-congruence proof, independently checked here. Neither result is a bound on the whole center variance.

## Setup

Let 0 < rho=A/B <= 1, a~A, m~M, k~K=M/A and h=ak-m~H_c=M rho>0, with polynomial-height positive integer parameters in fixed dyadic boxes. The **unfiltered** center list consists of such (a,m,k), without any primality, b,c, or Korselt completion requirement. Drop any desired additional conditions: the estimates are upper bounds for nonnegative pair counts. Put

    n=am+1, d=gcd(h,am)=gcd(h,a^2 k), u=h/d, v=am/d,
    xi=h/n=du/(dv+1), L=M H_c.

Thus gcd(u,v)=1, xi~1/B. For a second center, use primed variables and define the signed primitive determinant and genuine center numerator

    e=u v'-u' v,
    tau=h n'-h' n.

Call a pair near if |xi-xi'| <= C/(B^2 M). Then

    |tau| <= C' rho^2 M,
    tau=dd'e+h-h',
    u(n'-n)=d'e n-v tau.                         (1)

All identities are exact, and the near bound follows from n,n'~AM. Signed e and tau are allowed, including zero.

The gcd-weighted list size satisfies

    sum_centers d <= X^epsilon L.                (2)

Indeed, fix a,k and use m=ak-h. The positive h lie in O(H_c); d=gcd(h,a^2k). Sum over divisors r of a^2 k, counting positive h multiples of r:

    sum_h gcd(h,a^2k) <= sum_{r|a^2 k} r * O(H_c/r)
                       <= X^epsilon H_c.

There are O(AK)=O(M) choices of a,k. The bound O(H_c/r) is valid without an added 1 because the multiples are positive and h<=C H_c; if r exceeds this bound there are none. All divisor factors and dyadic logarithms are absorbed into X^epsilon.

## Original Gemini near-pair estimate

For E0>=1, D0>=1, the number of ordered near pairs with 0<|e|<=E0 and min(d,d')<=D0 is

    <= X^epsilon L E0 (1+rho D0).               (3)

To complete the summation explicitly, dyadically orient the pair with the larger gcd as the first center: d~R>=D where d'~D, and D<=D0 up to constants. By (2) there are <=X^epsilon L/R such first centers. Fix one center, an integer e with 0<|e|<=E0, and a smaller d' in the dyad; there are O(D) choices of d'. Equation (1) implies

    v tau = d'e n (mod u).

Because gcd(u,v)=1, tau is in one residue class mod u. Since u~H_c/R and |tau|<<rho^2 M=rho H_c, there are O(1+rho R) values of tau. The same equation determines n'. Then a' divides n'-1, h'=(h n'-tau)/n, m'=(n'-1)/a', and k'=(h'+m')/a' are forced, leaving at most divisor-many actual triples. Reject nonintegral/nonpositive candidates; this only reduces the count.

Consequently each oriented dyadic pair contributes

    <= X^epsilon (L/R) E0 D(1+rho R)
     <= X^epsilon L E0(1+rho D)
     <= X^epsilon L E0(1+rho D0).

The reverse orientation changes the signs of e,tau but is otherwise the same. This supplies the precise larger-anchor Markov summation that must not be omitted.

## Stronger all-bounded-determinant estimate

For every E0>=0, **without any gcd cutoff**, the number of ordered near pairs with |e|<=E0 is

    <= X^epsilon L (1+E0).                      (4)

In fact, for the oriented dyads d~R>=D~d', the stronger dyadic contribution is

    <= X^epsilon L (1+E0)(D^{-1}+rho).         (5)

Proof. Again anchor the larger gcd center, using (2) to bound its number by X^epsilon L/R. Fix the base u,v and the signed integer e. The relation

    u v' - u' v = e

forces v' into one residue class modulo v. The interval v'~AM/D has length O(AM/D), while v~AM/R. Therefore there are O(1+R/D) choices of v' and each determines u'=(u v'-e)/v. Keep only positive primitive pairs.

For each such u',v', varying d' in its dyad gives centers

    xi'(d') = d' u'/(d' v'+1).

Any two candidates d'_1,d'_2 satisfying the near condition for the same base center obey the exact difference formula

    xi'(d'_1)-xi'(d'_2)
      = u'(d'_1-d'_2)/((d'_1 v'+1)(d'_2 v'+1)).

Their difference in xi' is O(1/(B^2 M)). Since u'~H_c/D and d'_j v'+1~AM, we obtain

    |d'_1-d'_2| << (AM)^2/(B^2 M) * D/H_c = rho D.

Hence O(1+rho D) integer d' are possible. For each, a' divides d'v' (=a'm'), and then m'=d'v'/a', h'=d'u', k'=(h'+m')/a' are determined. Divisor-many labels suffice; positivity, box, and integer filters only decrease the count.

Multiplying the bounds gives

    X^epsilon (L/R)(1+E0)(1+R/D)(1+rho D)
        <= X^epsilon L (1+E0)(D^{-1}+rho),

as R>=D (up to a fixed dyadic factor). There are polylogarithmically many R,D and two orientations. Since D>=1 and rho<=1, (4) follows.

In particular e=0 is included, with total O(X^epsilon L). This can also be seen directly: primitive positive u/v=u'/v' implies u=u',v=v', tau=u(d-d'), forcing |d-d'|<<rho d and invoking (2).

## Scope and endpoint comparison

The center variance target in the adjacent hard boxes is L rho^{-1/3}=M^2 rho^{2/3}. Thus (4) removes all near pairs with |e|<=O(rho^{-1/3}), including e=0, with no cutoff on d,d'. It is an absolute pair count, not a cancellation estimate, and does not control the generic large-|e| complement.

For 0<|e|, (1) also gives |e|<<H_c/(R D), since |h-h'|<<H_c and |tau|<<rho H_c. Combining this with (5) may prune large gcd dyads, but for generic R=D=1 the possible determinant range is H_c, far beyond rho^{-1/3}. No full variance bound, first-residue endpoint, or global C3 exponent is claimed.

Independent audit checked the signed identities, dyadic orientation, divisor reconstruction, exact xi' difference and all scales. The attribution is limited to Gemini's original determinant setup and proposed restricted bound; the larger-gcd summation and stronger all-gcd denominator-congruence count are separate reviewed improvements.
