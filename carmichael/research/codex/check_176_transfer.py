"""Independent vertex enumeration and comparison with C3-136's budgets.

The reference expression below is adapted from C3NoLattice175Certificate.py
at main 7944c68f. Only the (3,2) weight changes in that expression.
"""
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import contextlib
import io
import runpy

theta, rho = Q(21, 25), Q(163813, 250000)
loss = Q(3, 1000000)
z = Q(179, 528)
assert rho * ((1+theta)**2/2 - Q(1, 6)) > 1
assert Q(178, 525)-z == Q(1, 30800)


def determinant(matrix):
    if len(matrix) == 1:
        return matrix[0][0]
    return sum((-1)**j * v * determinant([row[:j]+row[j+1:] for row in matrix[1:]])
               for j, v in enumerate(matrix[0]) if v)


def vertices(rows):
    # Each affine form has nonnegative value on the closed polytope.
    found = set()
    for selected in combinations(rows, 4):
        matrix = [row[:4] for row in selected]
        det = determinant(matrix)
        if not det:
            continue
        point = tuple(determinant([row[:i]+[-row[4]]+row[i+1:4] for row in selected])/det
                      for i in range(4))
        if all(sum(a*b for a, b in zip(row, point))+row[4] >= 0 for row in rows):
            found.add(point)
    return found


def region(opt, raw, near):
    rows = [(1,0,0,0,0), (-1,1,0,0,0), (0,-1,1,0,0), (0,0,0,1,0),
            (-1,-1,-1,-3,1), (0,1,0,1,-z), (1,-1,0,2,-z)]
    rows.append((6,0,0,2,-3*z) if opt else (3,1,1,2,-3*z))
    if raw:
        rows.extend([(0,0,1,1,-z), (1,-3,-2,3,0)])
    else:
        rows.extend([(1,-3,4,9,-6*z), (-1,3,2,-3,0)])
    rows.append((0,1,-1,0,Q(1,125)) if near else (0,-1,1,0,-Q(1,125)))
    return [list(map(Q,row)) for row in rows]


def pj(i,j,t,Hx,J,u,W):
    assert i*t*t+(j-J)*t>=0
    return (i*W*t*t+j*u+(i*u+j*W-Hx-J*W)*t)/(i*t+j)**2
def baseline_bound(v,u,delta,near):
    a,b,c,m=v
    K=m-a; W=K+max(Q(0),u+2*a-2*c)
    # Alternate integral chart, universal factorial arch.
    Ealt=(theta*(theta+1)/2+Q(1,6))*u+(theta/2+Q(1,3))*K-theta*(b+c)/2+(a-c)/3
    r=rho*max(Q(0),Ealt)
    P=[Q(0),u/9,K/9,K/7,u/16+K/12,K/8,u/20+K/12,K-b,K/6,
       (6*u+2*K-b-c)/36,(5*u+2*K-2*a-b+c)/36,
       (2*u+2*K-4*a-2*b+2*c)/16,(4*u+2*K-2*a-2*b)/16,
       (3*u+2*K-4*a-3*b+c)/16]
    qb=[pj(3,2,Q(18,25),Hx,2,u,W) for Hx in (2*u+2*a+2*b-c,u+b+2*c)]
    if near:
        P.append(pj(3,2,Q(18,25),u+b+2*c+delta,2,u,W))
    else:
        P.extend(qb)
    for Hx in (2*(b+c),u+2*(a+b)):
        for i,j in ((4,1),(5,0)): P.append(pj(i,j,Q(3,4),Hx,2,u,W))
    # Singular d5,d6, and remaining smooth full top d6,j4.
    P.extend([(2*u+3*K-4*a-b+3*c)/25,
              (2*u+4*K-b-4*a+4*c)/36,(3*u+4*K-c)/36,
              (3*u+4*K-4*a-b+3*c)/36,
              pj(5,4,Q(3,4),2*u+3*(b+c),4,u,W)])
    # Smooth second projection, actual x-degree i and residual total degree dd.
    for d,j in ((5,2),(6,2),(6,3)):
        for i in range(d-j,d+1):
            tau=j if i==d-j else 0
            H=tau*K+(i-1)*(2*a+2*b+K)-i*(b+c-u)
            for dd in range(i,i+j): P.append((dd*(K+W)-H)/dd**2)
    # Smooth d5,j3 full and missing leading x2y3 terms.
    for Hx in (2*u+2*a+3*b,u+2*b+3*c):
        P.append(pj(4,3,Q(3,4),Hx,3,u,W))
    P.append((5*u+2*K-2*a-2*b)/25)
    for Hx in (3*(b+c),u+2*a+3*b+c):
        for i,j in ((5,2),(6,1),(7,0)):
            P.append(pj(i,j,Q(3,4),Hx,3,u,W))
    # Ordinary height bounds.
    for d in range(2,9):
        for j in range(2,d+1):
            if (d,j)==(4,2) or (d>=5 and j<d-1): continue
            H=min(b+c+j*K,2*a+2*b-(b+c-u)*(d-j)+j*K)
            P.append((d*(u+K)-H)/d**2)
    # d7,d8 with y-degree d-2: quadratic leading-coefficient congruence.
    for d in (7,8):
        P.extend([((d-2)*u+2*K-b-2*a+2*c)/d**2,
                  ((d-1)*u+2*K-c)/d**2,
                  (d*u+2*K-b-c)/d**2,
                  ((d-1)*u+2*K-2*a-b+c)/d**2])
    # Good-block and nonpersistent budget. Bad blocks count only smooth
    # p22-present quartic factors via the original full-content bound.
    val=a+b+c-u+r+max(r,max(P))
    if near:
        # For actual rare-block curves exponent qb, root factor count r per
        # exceptional block. A negative qb bound is safely clamped to zero.
        val=max(val,a+c+2*delta+r+max(Q(0),max(qb)))
    return val+loss

def main():
    with contextlib.redirect_stdout(io.StringIO()):
        result = runpy.run_path(str(Path(__file__).with_name("C3NoLattice176Certificate.py")))
    counts, scores, margins = [], [], []
    for opt in (True, False):
        for raw in (True, False):
            for near in (True, False):
                points = vertices(region(opt,raw,near))
                counts.append(len(points))
                for v in points:
                    a,b,c,m = v
                    value,u,delta = result["pick"](v,near)
                    assert value == baseline_bound(v,u,delta,near)
                    scores.append(value)
                    margins.extend((m-a,a+b+c-m,b-4*c/5,c-a,u,c-u))
                    if near:
                        margins.extend((delta,c-u-delta,b+2*a-3*c+u-delta))
    assert counts == [8,5,10,11,8,5,10,11]
    assert min(margins) == Q(111,11000000)
    assert z-max(scores) == Q(208513767126481,18299531250000000000)
    print("Cramer vertex counts:",counts)
    print("Matched budgets:",len(scores),"minimum margin:",min(margins))
    print("Slack to 179/528:",z-max(scores),"improvement over 178/525:",Q(178,525)-z)


if __name__ == "__main__":
    main()
