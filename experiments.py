"""Independent finite tests. No third-party packages. These are not universal proofs."""
from itertools import combinations, product
from math import isqrt

if not __debug__:
    raise SystemExit("Run without -O so assertions are active.")


def triples():
    # 2^15 labelled simple graphs on two disjoint triples.
    left, right = range(3), range(3, 6)
    edges = list(combinations(range(6), 2))
    good = 0
    for mask in range(1 << len(edges)):
        graph = [set() for _ in range(6)]
        for i, (x, y) in enumerate(edges):
            if mask >> i & 1:
                graph[x].add(y)
                graph[y].add(x)
        if any(graph[x].isdisjoint(right if x < 3 else left) for x in range(6)):
            continue
        if any(len(graph[x] & graph[y]) > 1 for x, y in edges):
            continue
        e, f = [sum(x in graph[y] for x, y in combinations(side, 2))
                for side in (left, right)]
        assert e + f <= 3
        good += 1
    print(f"Two triples: {good} of 32768 pass the assumptions, all pass the conclusion.")


def multiply(a, b, q, modulus):
    # Polynomial basis over F_2. The high bit of modulus represents q.
    out = 0
    while b:
        if b & 1:
            out ^= a
        b >>= 1
        a <<= 1
        if a & q:
            a ^= modulus
    return out


def polarity(q, modulus):
    table = [[multiply(a,b,q,modulus) for b in range(q)] for a in range(q)]
    assert all(1 in row for row in table[1:])
    points = [(1,i,j) for i,j in product(range(q),repeat=2)]
    points += [(0,1,i) for i in range(q)] + [(0,0,1)]
    absolute = [v for v,(i,j,k) in enumerate(points) if i ^ j ^ k == 0]
    assert len(absolute) == q+1
    left = set(range(len(points))) - set(absolute[:q-3])
    adj = {}
    for v in left:
        a,b,c = (table[t] for t in points[v])
        adj[v] = {w for w in left if v != w and
                  a[points[w][0]] ^ b[points[w][1]] ^ c[points[w][2]] == 0}
    anchor = absolute[-1]
    left -= adj[anchor] | {anchor}
    n = (q-1)**2+3
    assert len(left) == n+q-1
    # For each possible common neighbour, mark the unordered pairs it covers.
    # Bit sets avoid storing millions of Python tuples.
    seen = {v:0 for v in left}
    delta = len(left)
    for v in left:
        row = sorted(adj[v] & left)
        delta = min(delta,len(row))
        suffix = 0
        for w in reversed(row):
            assert not (seen[w] & suffix)
            seen[w] |= suffix
            suffix |= 1 << w
    assert delta >= q-1 and len(left)-1-delta < n
    print(f"q={q}: order {len(left)}, minimum degree {delta}, C4-free, f({n}) >= {len(left)+1}")


def density(limit):
    # Count selected parameters by integer comparisons, no floating-point endpoints.
    a = b = 0
    for d in range(2,limit+1,2):
        k = isqrt(d)
        a += d == 16 or (k >= 8 and k % 2 == 0 and d <= (k+1)**2-5)
        m = d
        j = isqrt(m)//4
        b += m >= 100 and (m-24)**2 > (4*j)**2*m and (m+24)**2 < (4*j+2)**2*m
    print(f"Through {limit}: Theorem 1 selects {a}/{limit//2}, Theorem 2 selects {b}/{limit//2}.")


if __name__ == "__main__":
    triples()
    for q, modulus in [(8,0b1011),(16,0b10011),(32,0b100101),(64,0b1000011)]:
        polarity(q, modulus)
    for limit in (10000, 1000000):
        density(limit)
