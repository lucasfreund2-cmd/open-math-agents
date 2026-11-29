"""Exact maxima for ordinary and cyclic three-term progressions by bitset search."""
from itertools import combinations


def maximum(p, cyclic):
    third = [[0] * p for _ in range(p)]
    for x, y in combinations(range(p), 2):
        if cyclic:
            completions = ((2*x-y) % p, (2*y-x) % p, ((p+1)//2*(x+y)) % p)
        else:
            completions = [2*x-y, 2*y-x]
            if (x+y) % 2 == 0:
                completions.append((x+y)//2)
        for z in completions:
            if 0 <= z < p:
                third[x][y] |= 1 << z
        third[y][x] = third[x][y]

    # A largest interval set can be translated to start at zero. Over a prime
    # field an affine change can send any two selected points to zero and one.
    fixed = (0, 1) if cyclic else (0,)
    best = fixed
    remaining = ((1 << p)-1) ^ ((1 << len(fixed))-1)
    if cyclic:
        remaining &= ~third[0][1]

    def extend(chosen, allowed):
        nonlocal best
        if len(chosen) > len(best):
            best = chosen
        while len(chosen) + allowed.bit_count() > len(best):
            bit = allowed & -allowed
            allowed ^= bit
            point = bit.bit_length()-1
            next_allowed = allowed
            for previous in chosen:
                next_allowed &= ~third[point][previous]
            extend(chosen + (point,), next_allowed)

    extend(fixed, remaining)
    return best


if __name__ == "__main__":
    print("p   interval  cyclic")
    for p in (5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47):
        interval, cyclic = maximum(p, False), maximum(p, True)
        print(f"{p:2d}{len(interval):10d}{len(cyclic):8d}", flush=True)
