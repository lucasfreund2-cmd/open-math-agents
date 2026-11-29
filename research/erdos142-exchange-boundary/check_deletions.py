"""Exhaust the finite translation bound, including all forbidden sets."""


def progression_masks(n, k):
    return [sum(1 << (start + j * d) for j in range(k))
            for d in range(1, (n - 1) // (k - 1) + 1)
            for start in range(n - (k - 1) * d)]


def extremizers(n, k):
    patterns = progression_masks(n, k)
    free = [a for a in range(1 << n)
            if all((a & p) != p for p in patterns)]
    size = max(a.bit_count() for a in free)
    return size, [a for a in free if a.bit_count() == size]


def check(k, max_n):
    answers = [extremizers(n, k) for n in range(max_n + 1)]
    count = 0
    for n, (size, maxima) in enumerate(answers):
        full = (1 << n) - 1
        for m in range(1, n + 1):
            q = n // (2 * m)
            assert size >= answers[m][0] * answers[q][0]
        for a in maxima:
            for forbidden in range(1, full + 1):
                m = forbidden.bit_count()
                losses = [size - ((a << t) & (full ^ forbidden)).bit_count()
                          for t in range(m)]
                assert sum(losses) <= m * (answers[m - 1][0] + answers[m][0])
                count += 1
    return count


if __name__ == "__main__":
    for k in (3, 4, 5):
        print(f"k={k} verified {check(k, 12)} pairs of maximizers and forbidden sets")
