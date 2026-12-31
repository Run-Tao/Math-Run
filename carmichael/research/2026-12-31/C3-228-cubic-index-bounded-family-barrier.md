Independent AI cross-audit: passed. Root independently reproduced all finite prime and Korselt checks with exact BigInt arithmetic. The infinite family has fixed shape and does not prove infinitude of actual three-prime Carmichael numbers or refute a hard-box estimate.

# Cubic field discriminant: exact local barriers and a bounded-index family

Internal structural research, 31 December 2026. This shows that the exact normalized Korselt equation does not by itself force a growing extra index in the real determinant cubic order. The infinite family below has fixed a,b,c and is not in the hard balanced or adjacent growing-factor boxes; it is not an infinitude statement for three-prime Carmichael numbers. There is also a single explicit actual Carmichael example. No endpoint or generic large-field count follows.

## 1. Exact fourth linear factor of the exhibited order discriminant

Let positive integers a,b,c,m,k satisfy the exact normalized equation kP=mQ+S, where P=abc, Q=ab+bc+ca, S=a+b+c. The identities below for H and the discriminant also apply without this exact equation. Write
    h_i=k a_i−m for a_i=a,b,c,
    H=h_a+h_b+h_c=kS−3m,
    P_h=h_a h_b h_c,
    J=S²−3Q, G=S³−27P.
For the irreducible cubic f(T)=T³+H T²−4P_h, expansion gives
    Disc(f)=16 P_h(H³−27P_h),
    H³−27P_h=k² W,
    W=kG−9mJ.
Indeed P_h=k³P−k²mQ+km²S−m³, so the quadratic and cubic terms in m cancel in the difference. Therefore the exhibited integral order of index 2k over Z[T mod f] from C3-214 has discriminant
    D_ord=4 P_h W.
Under the exact equation, one has the further identity
    Q W=S[k S(QS−9P)+9J].
For a corrected residual e, with kP−mQ=S+e, the corresponding identity is QW=k S²(QS−9P)+9(S+e)J, so the following S-divisibility is special to the exact equation.

## 2. Local lower constraints, not mandatory extra index

For each vertex i, put t_i=1+k a_i². On the exact equation,
    h_i Q=t_i(S−a_i)+a_i.
If a positive integer r divides both h_i and H and is coprime to k, then H−3h_i=k(S−3a_i) gives S≡3a_i mod r. The displayed vertex identity then implies
    r | a_i(2t_i+1).
Also h_j−h_i=k(a_j−a_i) for j≠i.

Consequently, for a prime p>3 such that v_p(h_i)=1 and
    p ∤ k a_i(2t_i+1) ∏_{j≠i}(a_j−a_i),
the other two h_j and H are units modulo p. Since p∤k, W=(H³−27P_h)/k² is a unit modulo p. Thus v_p(D_ord)=1. The discriminant of the maximal order differs from D_ord by an integral square, so p must divide the maximal field discriminant, with valuation one. In particular the product of all these good simple primes from the three h_i divides the field discriminant (they cannot overlap across i).

There is another exact S-sector: if p>3, p∥S and p∤kQabc, then J≡−3Q mod p and the identity QW=S[k S(QS−9P)+9J] gives v_p(W)=1. The formula for h_i Q reduces to −k a_i³ mod p, so all h_i are units. Again v_p(D_ord)=1 and p remains in the maximal discriminant.

These statements describe primes that must survive rather than primes furnishing extra order index. They do not assert that most h_i have simple prime factors with these restrictions in the hard boxes. A uniform upper estimate on the squareparts and exceptional gcds adequate to turn this into a generic count is not supplied.

## 3. Infinite relaxed family with bounded extra index

Take fixed pairwise coprime (a,b,c)=(1,2,5). Then P=10,Q=17,S=8. For every integer n≥0 put
    m=6+10n, k=11+17n.
These satisfy 10k=17m+8, the exact normalized equation. Their positive distinct diagonals and the fourth factor are
    h_a=5+7n, h_b=8(2+3n), h_c=49+75n,
    W=8(245+368n).
Indeed J=13,G=242, so W=242(11+17n)−117(6+10n)=1960+2944n. Hence
    D_ord=256 L1 L2 L3 L4,
    (L1,L2,L3,L4)=(5+7n,2+3n,49+75n,245+368n).
All four linear forms are primitive and pairwise nonproportional. Their pairwise resultants, with one fixed sign convention, are
    −1, −32, −125, −3, −1, 343.
Together with the leading coefficients, the only exceptional primes are 2,3,5,7,23.

Restrict to the arithmetic progression n≡9108 mod 9660. This corresponds to n≡0 mod 4,3,23; n≡3 mod 5; n≡1 mod 7. On this progression L2 has 2-adic valuation exactly one and the other three L_i are odd; all four are units at 3,5,7,23, as direct substitution shows. Thus v2(D_ord)=9 and those other bad-prime valuations are zero. Also gcd(k,m) divides S=8 and k is odd here, so gcd(k,m)=1. The cubic is irreducible: on n≡3 mod 5 its reduction is T³+3T²+2, whose values at 0,1,2,3,4 mod 5 are respectively 2,1,2,1,4, all nonzero.

There are infinitely many n on this progression for which the odd part of L1 L2 L3 L4 is squarefree. Here is the elementary sieve proof. Write n=9108+9660 j and 1≤j≤Y. At each prime p outside the exceptional set, all leading coefficients are units and the four roots are distinct mod p by the recorded resultants. Thus p² divides the product only if it divides a single L_i, giving at most four excluded residue classes j mod p². For a fixed bound Z, CRT leaves a proportion
    ∏_{p≤Z, p outside exceptional}(1−r_p/p²),   0≤r_p≤4,
with an O_Z(1) counting error. This product is bounded below by a positive absolute constant as Z grows, since the allowed primes are at least 11 and ∑p^−2 converges. For p>Z, an excluded j requires p² dividing one L_i=O(Y), hence p=O(sqrt Y). Summing Y/p²+1 for at most four linear forms gives O(Y/Z+sqrt Y). Choose fixed sufficiently large Z and then let Y grow. A positive proportion survives.

For each surviving n, D_ord is 2^9 times an odd squarefree integer. Since f is irreducible and the displayed order has index 2k over the monogenic order, let I'=[O_L:R_ord] be its remaining index in the maximal order. The exact discriminant relation D_ord=I'^2 Disc(L) implies I'≤16, and therefore
    Disc(L)≥D_ord/256 ≍ n^4.
Thus the extra order index beyond 2k is uniformly bounded on an infinite exact normalized integer family with gcd(k,m)=1. We do not assert that the associated three linear prime candidates are simultaneously prime infinitely often, and the fixed a,b,c family does not settle the hard growing-factor regime. It does establish that the exact algebraic congruences alone admit arbitrarily large discriminants with no growing extra index.

## 4. Explicit actual example

Within that progression, take n=86388. Then
    m=863886, k=1468607,
    (am+1,bm+1,cm+1)=(863887,1727773,4319431).
All three are prime by trial division through their square roots; their product is 6447185447611772581. The exact normalized identity 10k=17m+8 verifies the three Korselt divisibilities, and the factors are distinct. Also gcd(k,m)=1.

The four linear forms factor as
    604721=13·181·257,
    259166=2·101·1283,
    6479149 is prime,
    31791029=37·59·14563.
All listed odd primes are distinct and can be verified by elementary trial division. The exact displayed order discriminant is
    D_ord=8264100582076209752480308736.
It has no odd square factor and 2-adic valuation nine. As above f is irreducible modulo 5 and the extra maximal-order index is at most 16, so
    Disc(L)≥32281642898735194345626206.
This is a finite actual example of a large field discriminant with bounded extra order index, not an asymptotic counterexample in the hard balanced region.

Finally, mere isotropy of the trace cone cannot restrict cubic field isomorphism classes: in any cubic field choose a nonzero trace-zero element beta; its inverse alpha has e2(alpha)=Norm(alpha) Tr(alpha^−1)=0, and multiplying by a positive integer makes alpha integral without changing that homogeneous equation. The near-integer root and height conditions in C3-214 therefore remain essential. These observations leave the generic large-field-discriminant complement open.


The following standalone JavaScript uses only exact BigInt arithmetic and trial division to reproduce all finite checks; it has been executed with all assertions true.

    const n=86388n, m=6n+10n*n, k=11n+17n*n;
    function isPrime(x) {
      if (x<2n) return false;
      if (x%2n===0n) return x===2n;
      for (let d=3n; d*d<=x; d+=2n) if (x%d===0n) return false;
      return true;
    }
    function check(v) { if (!v) throw new Error("failed check"); }
    const ps=[m+1n,2n*m+1n,5n*m+1n];
    const N=ps.reduce((a,b)=>a*b);
    for (const p of [...ps,13n,181n,257n,101n,1283n,6479149n,37n,59n,14563n])
      check(isPrime(p));
    for (const p of ps) check((N-1n)%(p-1n)===0n);
    check(N===6447185447611772581n);
    check(10n*k===17n*m+8n);
    const L=[5n+7n*n,2n+3n*n,49n+75n*n,245n+368n*n];
    check(L[0]===13n*181n*257n);
    check(L[1]===2n*101n*1283n);
    check(L[2]===6479149n);
    check(L[3]===37n*59n*14563n);
    const hs=[k-m,2n*k-m,5n*k-m];
    const H=hs.reduce((a,b)=>a+b), P=hs.reduce((a,b)=>a*b);
    const Dop=256n*L.reduce((a,b)=>a*b);
    check(Dop===8264100582076209752480308736n);
    check(16n*P*(H**3n-27n*P)===4n*k*k*Dop);
    for (let x=0n;x<5n;x++) check((x**3n+H*x*x-4n*P)%5n!==0n);
    check(Dop/256n===32281642898735194345626206n);
