"""Exact finite checks behind the N=22 example. Standard Python 3.10+."""
from functools import lru_cache

def maximum_avoiding(n, edges, required=0):
    @lru_cache(None)
    def visit(mask):
        edge = next((e for e in edges if mask & e == e), 0)
        if not edge:
            return mask
        candidates = edge & ~required
        if not candidates:
            raise ValueError("The required seed contains a forbidden progression")
        best = 0
        while candidates:
            bit = candidates & -candidates
            remaining = visit(mask ^ bit)
            if remaining.bit_count() > best.bit_count():
                best = remaining
            candidates ^= bit
        return best
    return visit((1 << n)-1)

def values(mask):
    return [i+1 for i in range(mask.bit_length()) if mask & (1 << i)]

n=22
seed=5224
triples=[(1<<x)|(1<<(x+d))|(1<<(x+2*d))
         for d in range(1,n//2) for x in range(n-2*d)]
global_best=maximum_avoiding(n, triples)
local_best=maximum_avoiding(n, [edge for edge in triples if edge & seed], seed)
print('seed', values(seed))
print('maximum unrestricted set',values(global_best),'size',global_best.bit_count())
print('largest anchored extension',values(local_best),'size',local_best.bit_count())
assert global_best.bit_count()==9 and local_best.bit_count()==6
# At N=22 every one of the ten common differences is indispensable for the exact upper bound.
for d in range(1,11):
    other=[e for e in triples if e.bit_length()-(e & -e).bit_length()!=2*d]
    assert maximum_avoiding(n,other).bit_count()>=10
# Exact bit construction: reflection leaves the chosen cells, as do both doubling successors.
for L in range(3,14,2):
    mask=(1<<L)-1
    def score(j):
        return sum((1 if (j>>(L-1-i)) & 1 else -1)*(-1)**i for i in range(L))
    kept={j for j in range(1<<L) if score(j)>=3}
    assert all(mask-j not in kept and (2*j & mask) not in kept and ((2*j+1) & mask) not in kept for j in kept)
print('ten common-difference tests and six dyadic checks passed')
