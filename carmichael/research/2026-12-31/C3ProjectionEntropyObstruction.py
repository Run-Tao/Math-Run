#!/usr/bin/env python3
"""Exact F5 rank certificate for an ABSTRACT projection/entropy model.
Not an arithmetic model of C3 tuples or a counterexample to the S3 conjecture.
Tensoring the model repeats these ranks componentwise.
"""
p = 5
n = 19

def eye_rows(start, d):
    return [[int(i == start + j) for i in range(n)] for j in range(d)]

def add(*Ms):
    return [[sum(M[i][j] for M in Ms) % p for j in range(len(Ms[0][0]))]
            for i in range(len(Ms[0]))]

def mulmat(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) % p
             for j in range(len(B[0]))] for i in range(len(A))]

def scalar(c, A):
    return [[c * x % p for x in row] for row in A]

def rank(M):
    M = [row[:] for row in M]
    nr, nc = len(M), len(M[0])
    i = 0
    for j in range(nc):
        t = next((k for k in range(i, nr) if M[k][j] % p), None)
        if t is None:
            continue
        M[i], M[t] = M[t], M[i]
        iv = pow(M[i][j], -1, p)
        M[i] = [x * iv % p for x in M[i]]
        for k in range(nr):
            if k != i:
                c = M[k][j]
                M[k] = [(x - c*y) % p for x,y in zip(M[k], M[i])]
        i += 1
        if i == nr:
            break
    return i

# Independent underlying vector (A,B,K) has dimensions 7+8+4.
A, B, K = eye_rows(0,7), eye_rows(7,8), eye_rows(15,4)
T = [[0]*8 for _ in range(8)]
for i in range(0,8,2):
    T[i][i+1] = 3
    T[i+1][i] = 1
J = A + [[0]*n]
N = K + [[0]*n for _ in range(4)]
L = J.copy()
L[-1] = K[-1]
C = add(mulmat(T,B), J, N)
m0 = add(B, scalar(2,N))
m = m0 + K[:3]
h = add(m0,L)
S = add(B,C)
b0 = B[:7]
D = {"a":A, "b":B, "c":C, "k":K, "m":m, "h":h, "S":S, "b0":b0}

caps = {"a":7,"b":8,"c":8,"k":4,"m":11,"h":8,"S":8,"b0":7}
for key, value in D.items():
    r=rank(value)
    print(key,r)
    assert r==caps[key]

checks=[
 ("a","b","k"),("a","c","k"),("b","c","k"),("a","b","c"),
 ("a","b","m"),("a","c","m"),("b","c","m"),
 ("a","k","m"),("a","k","h"),("a","b","h"),("a","c","h"),
 ("m","h"),("a","S","b0"),("a","k","b0"),("a","m")
]
for ck in checks:
    r=rank(sum([D[c] for c in ck],[]))
    print(ck,r)
    assert r==(18 if ck in [("a","k","b0"),("a","m")] else 19)
for q in range(p):
    for ell in range(p):
        if (q,ell)==(0,0):
            continue
        gap=add(scalar(q,C),scalar(-ell,B))
        r=rank(A+K+gap)
        assert r==19,(q,ell,r)
print("All 24 nonzero scalar gap ranks equal 19.")
