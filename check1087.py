"""Brute-force check (evidence, not proof) for Erdos #1087 on small point sets.
For a point set P: D = #4-subsets with < 6 distinct distances,
T = #(apex, unordered base) isosceles configurations, Q = #ordered pairs (s1,s2) of
vertex-disjoint segments (unordered point pairs) with |s1|=|s2|.
Checks: D <= (n-3)*T + Q/2   and   D >= (n-3)*T/12."""
import itertools, random
from collections import Counter
from fractions import Fraction
def d2(p,q): return (p[0]-q[0])**2+(p[1]-q[1])**2   # squared distance (exact for integer points)
def stats(P):
    n=len(P); T=0
    for a in P:
        c=Counter(d2(a,b) for b in P if b!=a); T+=sum(m*(m-1)//2 for m in c.values())
    D=0
    for S in itertools.combinations(P,4):
        ds=[d2(x,y) for x,y in itertools.combinations(S,2)]
        if len(set(ds))<6: D+=1
    # disjoint equal pairs: ordered pairs of disjoint unordered segments with equal length
    segs=Counter(); Q=0
    pairs=list(itertools.combinations(range(n),2))
    byd={}
    for i,j in pairs: byd.setdefault(d2(P[i],P[j]),[]).append((i,j))
    for L in byd.values():
        for (i,j),(k,l) in itertools.permutations(L,2):
            if len({i,j,k,l})==4: Q+=1
    return n,D,T,Q
random.seed(0)
tests={'grid6':[(x,y) for x in range(6) for y in range(6)],
       'grid5x8':[(x,y) for x in range(5) for y in range(8)],
       'random30':random.sample([(x,y) for x in range(60) for y in range(60)],30),
       'tri-lattice-ish':[(x+y,  y) for x in range(6) for y in range(5)]}
for name,P in tests.items():
    n,D,T,Q=stats(P)
    up=(n-3)*T+Q//2; lo=(n-3)*T/12
    print(f"{name}: n={n} D={D} T={T} Q={Q}  lower={lo:.0f} <= D <= upper={up}  {'OK' if lo<=D<=up else 'FAIL'}")
