"""Reproduce the first 130 rounds of single-edge history 326."""

from fractions import Fraction
from itertools import combinations, count, islice, permutations, product

TOTAL = Fraction(7931, 64)
MASK = (1 << 64) - 1
RUN = 326


def mix(x):
    """SplitMix64 with unsigned 64-bit arithmetic."""
    x = (x + 0x9E3779B97F4A7C15) & MASK
    x = ((x ^ (x >> 30)) * 0xBF58476D1CE4E5B9) & MASK
    x = ((x ^ (x >> 27)) * 0x94D049BB133111EB) & MASK
    return x ^ (x >> 31)


def neighbours(m):
    adj = {}
    for i, j in m:
        adj.setdefault(i, set()).add(j)
    return adj


def edit(h, m, tick):
    adj = neighbours(m)
    unit = TOTAL / (2 * len(m))  # two directed transfers per edge
    hot = []
    for i in sorted(h):
        incoming = sum(m[j, i] for j in adj[i])
        if unit * (2 + (h[i] + incoming) / len(adj[i])) > 2:
            hot.append(i)
    if not hot:
        return

    seed = mix(0x9DAB153EE817D9F9 + (RUN << 25) + tick)
    i = hot[mix(seed) % len(hot)]
    choice = mix(seed + 1) % 8
    targets = sorted(adj[i])
    if 4 <= choice < 6:
        targets = [(j, k) for j, k in combinations(targets, 2) if k not in adj[j]]
    if not targets or (choice >= 6 and len(h) <= 2):
        return

    # Match the reference program's reservoir sampling order.
    for n, candidate in enumerate(targets, 1):
        if mix(seed + n + 1) % n == 0:
            target = candidate

    if choice < 4:  # Replace one edge by two paths of length two.
        j = target
        a, b = h[i] / (2 * len(adj[i])), h[j] / (2 * len(adj[j]))
        h[i] -= a
        h[j] -= b
        f, r = m.pop((i, j)) / 4, m.pop((j, i)) / 4
        for v in islice((k for k in count() if k not in h), 2):
            h[v] = (a + b) / 2
            m[i, v] = m[v, j] = f
            m[j, v] = m[v, i] = r
    elif choice < 6:  # Join two neighbours.
        j, k = target
        for a, b in ((j, k), (k, j)):
            m[a, b] = m[a, i] = m[a, i] / 2
    else:  # Merge i into j, combining parallel transfers.
        j = target
        h[j] += h.pop(i) + m.pop((i, j)) + m.pop((j, i))
        for v in adj[i] - {j}:
            for src, dst in (((i, v), (j, v)), ((v, i), (v, j))):
                m[dst] = m.get(dst, 0) + m.pop(src)


def balance(h, m):
    adj = neighbours(m)
    received = {i: sum(m[j, i] for j in adj[i]) for i in h}
    load = {i: (h[i] + received[i]) / len(adj[i]) for i in h}
    sent = {(i, j): load[i] - m[j, i] for i, j in m}
    if min(sent.values()) < -1 or any(received[i] < -len(adj[i]) for i in h):
        raise ValueError("Negative work")
    if sum(received.values()) + sum(sent.values()) != 0:
        raise ValueError("Work was not conserved")
    return received, sent


def spaxions(adj):
    """Find induced rings of four squares. Outside links are allowed."""
    poles = [v for v in adj if len(adj[v]) >= 4]
    for group in combinations(poles, 4):
        hubs = set(group)
        if any(adj[v] & hubs for v in hubs):
            continue
        for tail in permutations(group[1:]):
            if tail[0] > tail[-1]:
                continue  # same ring in reverse
            ring = (group[0],) + tail
            pairs = []
            for a, b in zip(ring, ring[1:] + ring[:1]):
                twins = [v for v in adj[a] & adj[b] if adj[v] & hubs == {a, b}]
                pairs.append(combinations(twins, 2))
            for sides in product(*pairs):
                middle = set().union(*sides)
                if not any(adj[v] & middle for v in middle):
                    yield frozenset(hubs | middle)


def main():
    # Deviations from equilibrium in units of TOTAL / (4 * edge count).
    q = Fraction(1, 64)
    h = {0: q, 1: -q}
    m = {(0, 1): q, (1, 0): -q}
    first = None
    original = None
    for tick in range(1, 131):
        edit(h, m, tick)
        h, m = balance(h, m)
        rings = set(spaxions(neighbours(m)))
        if first is None and rings:
            first = tick
            original = rings
            print(f"First spaxion at round {first}: {len(h)} vertices, {len(m)//2} edges in the graph")
        if original and rings != original:
            raise RuntimeError(f"Ring changed at round {tick}")
    if (first, len(h), len(m), len(rings)) != (29, 21, 64, 1):
        raise RuntimeError("Result differs from reference history 326")
    print("Verified: one spaxion on the same 12 vertices through round 130.")


if __name__ == "__main__":
    main()
